<<<<<<< HEAD
"""
Dashboard model - represents user dashboards
"""
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text
from datetime import datetime
from app.database import Base


class Dashboard(Base):
    """
    Dashboard model - represents a dashboard configuration
    Stores dashboard metadata and layout information
    """
    __tablename__ = "dashboards"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    name = Column(String, nullable=False)
    description = Column(String, nullable=True)
    layout_config = Column(Text, nullable=True)  # JSON string for layout configuration
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f"<Dashboard(id={self.id}, user_id={self.user_id}, name={self.name})>"
=======
"""
Dashboard model - represents user dashboards
"""
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text
from datetime import datetime
from app.database import Base


class Dashboard(Base):
    """
    Dashboard model - represents a dashboard configuration
    Stores dashboard metadata and layout information
    """
    __tablename__ = "dashboards"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    name = Column(String, nullable=False)
    description = Column(String, nullable=True)
    layout_config = Column(Text, nullable=True)  # JSON string for layout configuration
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f"<Dashboard(id={self.id}, user_id={self.user_id}, name={self.name})>"
>>>>>>> 8477372561a78192a9ac3e0382cd283fdef14b77
