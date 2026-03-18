<<<<<<< HEAD
"""
Main FastAPI application entry point
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import init_db
from app.models import User, Dashboard, Widget, WidgetLayout, WidgetConfig, CustomerOrder
from app.routes import dashboard_router, widget_router, data_router

# Initialize FastAPI app
app = FastAPI(
    title="Dashboard Builder API",
    description="API for the Custom Dashboard Builder Web Application",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # TODO: Change to specific origins in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(dashboard_router)
app.include_router(widget_router)
app.include_router(data_router)


@app.on_event("startup")
async def startup_event():
    """
    Initialize database tables on application startup
    """
    init_db()
    print("✓ Database initialized")


@app.get("/", tags=["Health"])
async def root():
    """
    Health check endpoint
    """
    return {
        "message": "Dashboard Builder API is running",
        "version": "1.0.0"
    }


@app.get("/health", tags=["Health"])
async def health():
    """
    Health check endpoint
    """
    return {"status": "healthy"}


# TODO: Import and include additional routes if needed


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
=======
"""
Main FastAPI application entry point
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import init_db
from app.models import User, Dashboard, Widget, WidgetLayout, WidgetConfig, CustomerOrder
from app.routes import dashboard_router, widget_router, data_router

# Initialize FastAPI app
app = FastAPI(
    title="Dashboard Builder API",
    description="API for the Custom Dashboard Builder Web Application",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # TODO: Change to specific origins in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(dashboard_router)
app.include_router(widget_router)
app.include_router(data_router)


@app.on_event("startup")
async def startup_event():
    """
    Initialize database tables on application startup
    """
    init_db()
    print("✓ Database initialized")


@app.get("/", tags=["Health"])
async def root():
    """
    Health check endpoint
    """
    return {
        "message": "Dashboard Builder API is running",
        "version": "1.0.0"
    }


@app.get("/health", tags=["Health"])
async def health():
    """
    Health check endpoint
    """
    return {"status": "healthy"}


# TODO: Import and include additional routes if needed


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
>>>>>>> 8477372561a78192a9ac3e0382cd283fdef14b77
