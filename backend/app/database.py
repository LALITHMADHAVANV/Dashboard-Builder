<<<<<<< HEAD
"""
Database connection and configuration for SQLAlchemy
"""
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import os

# Database URL - SQLite
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./dashboard_builder.db")

# Create SQLite engine
is_sqlite = "sqlite" in DATABASE_URL
is_production = os.getenv("ENV", "development") == "production"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False} if is_sqlite else {},
    echo=not is_production  # Disable SQL logging in production
)

# Session factory
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Base class for all models
Base = declarative_base()


def get_db():
    """
    Dependency to get database session
    Usage: def some_route(db: Session = Depends(get_db))
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db():
    """
    Initialize database - create all tables and seed default user
    Call this once at application startup
    """
    Base.metadata.create_all(bind=engine)
    
    # Create default user if it doesn't exist
    db = SessionLocal()
    try:
        from app.models import User
        user = db.query(User).filter(User.id == 1).first()
        if not user:
            default_user = User(
                id=1,
                username="admin",
                email="admin@example.com",
                password_hash="hashed_password_here"
            )
            db.add(default_user)
            db.commit()
    finally:
        db.close()

=======
"""
Database connection and configuration for SQLAlchemy
"""
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import os

# Database URL - SQLite
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./dashboard_builder.db")

# Create SQLite engine
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False} if "sqlite" in DATABASE_URL else {},
    echo=True  # Set to False in production
)

# Session factory
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Base class for all models
Base = declarative_base()


def get_db():
    """
    Dependency to get database session
    Usage: def some_route(db: Session = Depends(get_db))
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db():
    """
    Initialize database - create all tables and seed default user
    Call this once at application startup
    """
    Base.metadata.create_all(bind=engine)
    
    # Create default user if it doesn't exist
    db = SessionLocal()
    try:
        from app.models import User
        user = db.query(User).filter(User.id == 1).first()
        if not user:
            default_user = User(
                id=1,
                username="admin",
                email="admin@example.com",
                password_hash="hashed_password_here"
            )
            db.add(default_user)
            db.commit()
    finally:
        db.close()

>>>>>>> 8477372561a78192a9ac3e0382cd283fdef14b77
