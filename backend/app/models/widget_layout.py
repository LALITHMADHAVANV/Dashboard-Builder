<<<<<<< HEAD
"""
Widget Layout model - stores position and size information
"""
from sqlalchemy import Column, Integer, ForeignKey, DateTime
from datetime import datetime
from app.database import Base


class WidgetLayout(Base):
    """
    WidgetLayout model - stores layout and positioning information
    Separates layout concerns from widget configuration
    """
    __tablename__ = "widget_layout"

    id = Column(Integer, primary_key=True, index=True)
    widget_id = Column(Integer, ForeignKey("widgets.id"), nullable=False, index=True, unique=True)
    x = Column(Integer, nullable=False, default=0)  # Grid column position (0-based)
    y = Column(Integer, nullable=False, default=0)  # Grid row position (0-based)
    width = Column(Integer, nullable=False, default=4)  # Width in grid units
    height = Column(Integer, nullable=False, default=4)  # Height in grid units
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f"<WidgetLayout(id={self.id}, widget_id={self.widget_id}, x={self.x}, y={self.y}, w={self.width}, h={self.height})>"
=======
"""
Widget Layout model - stores position and size information
"""
from sqlalchemy import Column, Integer, ForeignKey, DateTime
from datetime import datetime
from app.database import Base


class WidgetLayout(Base):
    """
    WidgetLayout model - stores layout and positioning information
    Separates layout concerns from widget configuration
    """
    __tablename__ = "widget_layout"

    id = Column(Integer, primary_key=True, index=True)
    widget_id = Column(Integer, ForeignKey("widgets.id"), nullable=False, index=True, unique=True)
    x = Column(Integer, nullable=False, default=0)  # Grid column position (0-based)
    y = Column(Integer, nullable=False, default=0)  # Grid row position (0-based)
    width = Column(Integer, nullable=False, default=4)  # Width in grid units
    height = Column(Integer, nullable=False, default=4)  # Height in grid units
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f"<WidgetLayout(id={self.id}, widget_id={self.widget_id}, x={self.x}, y={self.y}, w={self.width}, h={self.height})>"
>>>>>>> 8477372561a78192a9ac3e0382cd283fdef14b77
