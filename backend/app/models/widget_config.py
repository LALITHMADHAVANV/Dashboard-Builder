<<<<<<< HEAD
"""
Widget Config model - stores widget-specific configuration
"""
from sqlalchemy import Column, Integer, ForeignKey, Text, DateTime, String, Boolean
from datetime import datetime
from app.database import Base


class WidgetConfig(Base):
    """
    WidgetConfig model - stores configuration for widgets
    Stores JSON configuration specific to each widget type
    Examples: chart options, table columns, KPI calculations
    """
    __tablename__ = "widget_config"

    id = Column(Integer, primary_key=True, index=True)
    widget_id = Column(Integer, ForeignKey("widgets.id"), nullable=False, index=True, unique=True)
    
    # Chart settings
    x_axis = Column(String(255), nullable=True)
    y_axis = Column(String(255), nullable=True)
    chart_color = Column(String(7), nullable=True)  # Hex color code
    show_data_labels = Column(Boolean, default=False)
    show_legend = Column(Boolean, default=True)
    
    # Table settings
    table_columns = Column(Text, nullable=True)  # JSON array
    sort_by = Column(String(255), nullable=True)
    sort_order = Column(String(4), nullable=True)  # asc or desc
    items_per_page = Column(Integer, default=10)
    
    # KPI settings
    metric_type = Column(String(50), nullable=True)  # sum, avg, count
    metric_format = Column(String(50), nullable=True)  # currency, percent, number
    
    # General config
    config = Column(Text, nullable=True)  # JSON string with widget-specific configuration
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f"<WidgetConfig(id={self.id}, widget_id={self.widget_id})>"
=======
"""
Widget Config model - stores widget-specific configuration
"""
from sqlalchemy import Column, Integer, ForeignKey, Text, DateTime, String, Boolean
from datetime import datetime
from app.database import Base


class WidgetConfig(Base):
    """
    WidgetConfig model - stores configuration for widgets
    Stores JSON configuration specific to each widget type
    Examples: chart options, table columns, KPI calculations
    """
    __tablename__ = "widget_config"

    id = Column(Integer, primary_key=True, index=True)
    widget_id = Column(Integer, ForeignKey("widgets.id"), nullable=False, index=True, unique=True)
    
    # Chart settings
    x_axis = Column(String(255), nullable=True)
    y_axis = Column(String(255), nullable=True)
    chart_color = Column(String(7), nullable=True)  # Hex color code
    show_data_labels = Column(Boolean, default=False)
    show_legend = Column(Boolean, default=True)
    
    # Table settings
    table_columns = Column(Text, nullable=True)  # JSON array
    sort_by = Column(String(255), nullable=True)
    sort_order = Column(String(4), nullable=True)  # asc or desc
    items_per_page = Column(Integer, default=10)
    
    # KPI settings
    metric_type = Column(String(50), nullable=True)  # sum, avg, count
    metric_format = Column(String(50), nullable=True)  # currency, percent, number
    
    # General config
    config = Column(Text, nullable=True)  # JSON string with widget-specific configuration
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f"<WidgetConfig(id={self.id}, widget_id={self.widget_id})>"
>>>>>>> 8477372561a78192a9ac3e0382cd283fdef14b77
