# Deployment Guide

## Overview

This guide covers deploying the Dashboard Builder application to production environments.

## Backend Deployment

### Option 1: Using Gunicorn (Recommended)

1. **Install Gunicorn**
   ```bash
   pip install gunicorn
   ```

2. **Run with Gunicorn**
   ```bash
   cd backend
   gunicorn -w 4 -b 0.0.0.0:8000 -k uvicorn.workers.UvicornWorker main:app
   ```

   Parameters:
   - `-w 4`: Number of worker processes
   - `-b 0.0.0.0:8000`: Bind to all interfaces on port 8000
   - `-k uvicorn.workers.UvicornWorker`: Use Uvicorn worker class

3. **With Supervisor (Process Management)**
   
   Create `/etc/supervisor/conf.d/dashboard.conf`:
   ```ini
   [program:dashboard]
   directory=/path/to/halleyx/backend
   command=gunicorn -w 4 -b 0.0.0.0:8000 -k uvicorn.workers.UvicornWorker main:app
   autostart=true
   autorestart=true
   stderr_logfile=/var/log/dashboard.err.log
   stdout_logfile=/var/log/dashboard.out.log
   environment=PYTHONUNBUFFERED=1
   ```

   Then:
   ```bash
   sudo supervisorctl reread
   sudo supervisorctl update
   sudo supervisorctl start dashboard
   ```

### Option 2: Using Docker

1. **Create Dockerfile**
   ```dockerfile
   FROM python:3.11-slim
   
   WORKDIR /app
   
   COPY backend/requirements.txt .
   RUN pip install --no-cache-dir -r requirements.txt
   
   COPY backend/ .
   
   EXPOSE 8000
   
   CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:8000", "-k", "uvicorn.workers.UvicornWorker", "main:app"]
   ```

2. **Build Image**
   ```bash
   docker build -t dashboard-builder:1.0 .
   ```

3. **Run Container**
   ```bash
   docker run -p 8000:8000 \
     -e DATABASE_URL=sqlite:///./dashboard.db \
     dashboard-builder:1.0
   ```

### Environment Configuration

Create production `.env` file:
```env
DATABASE_URL=sqlite:///./dashboard_prod.db
# Or use PostgreSQL:
# DATABASE_URL=postgresql://user:password@localhost/dashboard

ENV=production
DEBUG=false
```

### Database Optimization

For production, consider PostgreSQL:

```bash
pip install psycopg2-binary
```

Update `app/database.py`:
```python
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://user:password@localhost/dashboard")
engine = create_engine(DATABASE_URL)
```

### Reverse Proxy (Nginx)

```nginx
server {
    listen 80;
    server_name dashboard.example.com;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_read_timeout 60s;
    }
}
```

## Frontend Deployment

### Option 1: Static Hosting (Recommended)

1. **Build Production Bundle**
   ```bash
   cd frontend
   npm install
   npm run build
   ```

2. **Serve from dist/**
   
   Using Nginx:
   ```nginx
   server {
       listen 80;
       server_name app.example.com;
       
       root /var/www/dashboard-builder/dist;
       index index.html;
       
       location / {
           try_files $uri $uri/ /index.html;
       }
       
       location /api {
           proxy_pass http://backend.example.com:8000;
       }
   }
   ```

3. **Update API Base URL**
   
   In `frontend/src/utils/api.js`:
   ```javascript
   const apiClient = axios.create({
     baseURL: process.env.VUE_APP_API_URL || 'http://backend.example.com:8000',
     headers: {
       'Content-Type': 'application/json',
     },
   })
   ```

### Option 2: Docker

1. **Create Dockerfile**
   ```dockerfile
   FROM node:18 as build
   WORKDIR /app
   COPY frontend/package*.json ./
   RUN npm ci
   COPY frontend/ .
   RUN npm run build
   
   FROM nginx:alpine
   COPY --from=build /app/dist /usr/share/nginx/html
   COPY nginx.conf /etc/nginx/conf.d/default.conf
   EXPOSE 80
   ```

2. **Build and Run**
   ```bash
   docker build -t dashboard-frontend:1.0 -f Dockerfile.frontend .
   docker run -p 3000:80 dashboard-frontend:1.0
   ```

## SSL/TLS Configuration

### Using Let's Encrypt with Certbot

```bash
sudo apt-get install certbot python3-certbot-nginx
sudo certbot certonly --nginx -d dashboard.example.com
```

Update Nginx config:
```nginx
server {
    listen 443 ssl;
    server_name dashboard.example.com;
    
    ssl_certificate /etc/letsencrypt/live/dashboard.example.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/dashboard.example.com/privkey.pem;
    
    # ... rest of config
}

# Redirect HTTP to HTTPS
server {
    listen 80;
    server_name dashboard.example.com;
    return 301 https://$server_name$request_uri;
}
```

## Security Hardening

1. **Update CORS Settings**
   In `backend/main.py`:
   ```python
   app.add_middleware(
       CORSMiddleware,
       allow_origins=["https://app.example.com"],
       allow_credentials=True,
       allow_methods=["GET", "POST", "PUT", "DELETE"],
       allow_headers=["*"],
   )
   ```

2. **Add Authentication**
   - Implement JWT token authentication
   - Add password hashing (bcrypt)
   - Add rate limiting

3. **Database Security**
   - Use strong passwords
   - Enable database encryption
   - Regular backups
   - Restricted network access

4. **API Security**
   - Enable HTTPS/TLS
   - Add API key authentication
   - Implement request signing
   - Add request rate limiting

## Monitoring & Logging

### Backend Logging

Update `backend/main.py`:
```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('dashboard.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)
```

### Performance Monitoring

Use tools like:
- **Prometheus** - Metrics collection
- **Grafana** - Metrics visualization
- **ELK Stack** - Log aggregation
- **Sentry** - Error tracking

### Database Backups

```bash
# SQLite backup
cp dashboard.db dashboard_backup_$(date +%Y%m%d_%H%M%S).db

# PostgreSQL backup
pg_dump -U user -h localhost dashboard > backup_$(date +%Y%m%d_%H%M%S).sql
```

## Performance Optimization

1. **Database Indexing**
   ```python
   class Widget(Base):
       __tablename__ = "widgets"
       dashboard_id = Column(Integer, ForeignKey("dashboards.id"), 
                            nullable=False, index=True)
       created_at = Column(DateTime, index=True)
   ```

2. **Caching**
   - Use Redis for session/cache
   - Cache frequently accessed data

3. **Frontend Optimization**
   - Enable gzip compression
   - Minify assets
   - Use CDN for static files
   - Lazy load routes

## Health Checks

```bash
# Check API health
curl http://localhost:8000/health

# Check database connection
curl http://localhost:8000/api/dashboards?user_id=1
```

## Scaling

### Horizontal Scaling

1. **Load Balancing** (Nginx)
   ```nginx
   upstream backend_pool {
       server 127.0.0.1:8000;
       server 127.0.0.1:8001;
       server 127.0.0.1:8002;
   }
   
   server {
       listen 80;
       location /api {
           proxy_pass http://backend_pool;
       }
   }
   ```

2. **Database Replication**
   - Set up read replicas
   - Implement connection pooling

### Vertical Scaling

- Increase CPU/RAM
- Optimize code
- Use compiled extensions

## Troubleshooting

### Common Issues

1. **Port Already in Use**
   ```bash
   lsof -i :8000
   kill -9 <PID>
   ```

2. **Database Connection Error**
   - Check DATABASE_URL
   - Verify database server is running
   - Check credentials

3. **CORS Errors**
   - Update allowed origins
   - Check headers in requests

4. **Frontend Not Loading**
   - Check build output
   - Verify API base URL
   - Check browser console

## Maintenance

### Regular Tasks

- **Weekly**: Database backups
- **Monthly**: Security updates, dependency updates
- **Quarterly**: Performance review, scaling assessment
- **Yearly**: Security audit, infrastructure review

### Version Updates

```bash
# Backend
pip install --upgrade -r requirements.txt
pytest tests/ -v
git commit -am "Update dependencies"

# Frontend
npm update
npm audit fix
npm run build
```

## Disaster Recovery

1. **Backup Strategy**
   - Daily database backups
   - Weekly full system backups
   - Store off-site

2. **Recovery Plan**
   - Document recovery procedures
   - Test recovery regularly
   - Maintain runbooks

3. **Failover**
   - Set up standby servers
   - Use load balancing
   - Monitor system health

## Support & Resources

- **FastAPI Docs**: https://fastapi.tiangolo.com
- **Vue.js Docs**: https://vuejs.org
- **SQLAlchemy Docs**: https://docs.sqlalchemy.org
- **Nginx Docs**: https://nginx.org/en/docs/
- **Docker Docs**: https://docs.docker.com

---

For additional support or issues, please refer to the main README.md or create an issue in the repository.
