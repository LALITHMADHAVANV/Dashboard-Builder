# Routes package
from .dashboards import router as dashboard_router
from .widgets import router as widget_router
from .data import router as data_router

__all__ = ["dashboard_router", "widget_router", "data_router"]
