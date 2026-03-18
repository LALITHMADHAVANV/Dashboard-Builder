<<<<<<< HEAD
"""
Widget model - represents dashboard widgets
"""
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text
from datetime import datetime
from app.database import Base


class Widget(Base):
    """
    Widget model - represents individual widgets on a dashboard
    References WidgetLayout for positioning and WidgetConfig for configuration
    """
    __tablename__ = "widgets"

    id = Column(Integer, primary_key=True, index=True)
    dashboard_id = Column(Integer, ForeignKey("dashboards.id"), nullable=False, index=True)
    widget_type = Column(String, nullable=False)  # 'bar', 'line', 'pie', 'area', 'scatter', 'table', 'kpi'
    title = Column(String, nullable=False)
    data_source = Column(String, nullable=True)  # Reference to data source table
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f"<Widget(id={self.id}, dashboard_id={self.dashboard_id}, type={self.widget_type}, title={self.title})>"
=======
"""
Widget model - represents dashboard widgets
"""
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text
from datetime import datetime
from app.database import Base


class Widget(Base):
    """
    Widget model - represents individual widgets on a dashboard
    References WidgetLayout for positioning and WidgetConfig for configuration
    """
    __tablename__ = "widgets"

    id = Column(Integer, primary_key=True, index=True)
    dashboard_id = Column(Integer, ForeignKey("dashboards.id"), nullable=False, index=True)
    widget_type = Column(String, nullable=False)  # 'bar', 'line', 'pie', 'area', 'scatter', 'table', 'kpi'
    title = Column(String, nullable=False)
    data_source = Column(String, nullable=True)  # Reference to data source table
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f"<Widget(id={self.id}, dashboard_id={self.dashboard_id}, type={self.widget_type}, title={self.title})>"
>>>>>>> 8477372561a78192a9ac3e0382cd283fdef14b77
