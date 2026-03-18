<<<<<<< HEAD
"""
Pydantic schemas for API requests and responses
"""
from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


# ============== User Schemas ==============
class UserBase(BaseModel):
    username: str
    email: str


class UserCreate(UserBase):
    password: str


class User(UserBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


# ============== Dashboard Schemas ==============
class DashboardBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = None


class DashboardCreate(DashboardBase):
    pass


class DashboardUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None


class Dashboard(DashboardBase):
    id: int
    user_id: int
    layout_config: Optional[str] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


# ============== Widget Layout Schemas ==============
class WidgetLayoutBase(BaseModel):
    x: int = Field(default=0, ge=0)
    y: int = Field(default=0, ge=0)
    width: int = Field(default=4, ge=1, le=12)
    height: int = Field(default=4, ge=1, le=12)


class WidgetLayoutCreate(WidgetLayoutBase):
    widget_id: int


class WidgetLayoutUpdate(BaseModel):
    x: Optional[int] = None
    y: Optional[int] = None
    width: Optional[int] = None
    height: Optional[int] = None


class WidgetLayout(WidgetLayoutBase):
    id: int
    widget_id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


# ============== Widget Config Schemas ==============
class WidgetConfigBase(BaseModel):
    # Chart settings
    x_axis: Optional[str] = None
    y_axis: Optional[str] = None
    chart_color: Optional[str] = None
    show_data_labels: Optional[bool] = False
    show_legend: Optional[bool] = True
    
    # Table settings
    columns: Optional[List[str]] = None
    sort_by: Optional[str] = None
    sort_order: Optional[str] = "asc"
    items_per_page: Optional[int] = 10
    
    # KPI settings
    metric_type: Optional[str] = None  # sum, avg, count
    metric_format: Optional[str] = None  # currency, percent, number
    
    # General config as JSON
    config: Optional[str] = None


class WidgetConfigCreate(WidgetConfigBase):
    widget_id: int


class WidgetConfigUpdate(BaseModel):
    x_axis: Optional[str] = None
    y_axis: Optional[str] = None
    chart_color: Optional[str] = None
    show_data_labels: Optional[bool] = None
    show_legend: Optional[bool] = None
    columns: Optional[List[str]] = None
    sort_by: Optional[str] = None
    sort_order: Optional[str] = None
    items_per_page: Optional[int] = None
    metric_type: Optional[str] = None
    metric_format: Optional[str] = None
    config: Optional[str] = None


class WidgetConfig(WidgetConfigBase):
    id: int
    widget_id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


# ============== Widget Schemas ==============
class WidgetBase(BaseModel):
    widget_type: str = Field(..., min_length=1)  # bar, line, pie, area, scatter, table, kpi
    title: str = Field(..., min_length=1, max_length=255)
    data_source: Optional[str] = None


class WidgetCreate(WidgetBase):
    dashboard_id: int
    layout: Optional[WidgetLayoutBase] = None
    config: Optional[WidgetConfigBase] = None


class WidgetUpdate(BaseModel):
    widget_type: Optional[str] = None
    title: Optional[str] = None
    data_source: Optional[str] = None
    layout: Optional[WidgetLayoutUpdate] = None
    config: Optional[WidgetConfigUpdate] = None


class Widget(WidgetBase):
    id: int
    dashboard_id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class WidgetDetail(Widget):
    """Widget with layout and config details"""
    layout: Optional[WidgetLayout] = None
    config: Optional[WidgetConfig] = None


# ============== Customer Order Schemas ==============
class CustomerOrderBase(BaseModel):
    customer_id: int
    customer_name: str = Field(..., min_length=1, max_length=255)
    product_name: str = Field(..., min_length=1, max_length=255)
    category: str = Field(..., min_length=1, max_length=100)
    quantity: int = Field(..., ge=1)
    unit_price: float = Field(..., gt=0)
    total_amount: float = Field(..., ge=0)
    status: str = Field(default="completed")


class CustomerOrderCreate(CustomerOrderBase):
    order_date: str  # YYYY-MM-DD format


class CustomerOrder(CustomerOrderBase):
    id: int
    order_date: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


# ============== Response Schemas ==============
class ResponseMessage(BaseModel):
    message: str
    status: str = "success"


class ErrorResponse(BaseModel):
    detail: str
    status_code: int
=======
"""
Pydantic schemas for API requests and responses
"""
from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


# ============== User Schemas ==============
class UserBase(BaseModel):
    username: str
    email: str


class UserCreate(UserBase):
    password: str


class User(UserBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


# ============== Dashboard Schemas ==============
class DashboardBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = None


class DashboardCreate(DashboardBase):
    pass


class DashboardUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None


class Dashboard(DashboardBase):
    id: int
    user_id: int
    layout_config: Optional[str] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


# ============== Widget Layout Schemas ==============
class WidgetLayoutBase(BaseModel):
    x: int = Field(default=0, ge=0)
    y: int = Field(default=0, ge=0)
    width: int = Field(default=4, ge=1, le=12)
    height: int = Field(default=4, ge=1, le=12)


class WidgetLayoutCreate(WidgetLayoutBase):
    widget_id: int


class WidgetLayoutUpdate(BaseModel):
    x: Optional[int] = None
    y: Optional[int] = None
    width: Optional[int] = None
    height: Optional[int] = None


class WidgetLayout(WidgetLayoutBase):
    id: int
    widget_id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


# ============== Widget Config Schemas ==============
class WidgetConfigBase(BaseModel):
    # Chart settings
    x_axis: Optional[str] = None
    y_axis: Optional[str] = None
    chart_color: Optional[str] = None
    show_data_labels: Optional[bool] = False
    show_legend: Optional[bool] = True
    
    # Table settings
    columns: Optional[List[str]] = None
    sort_by: Optional[str] = None
    sort_order: Optional[str] = "asc"
    items_per_page: Optional[int] = 10
    
    # KPI settings
    metric_type: Optional[str] = None  # sum, avg, count
    metric_format: Optional[str] = None  # currency, percent, number
    
    # General config as JSON
    config: Optional[str] = None


class WidgetConfigCreate(WidgetConfigBase):
    widget_id: int


class WidgetConfigUpdate(BaseModel):
    x_axis: Optional[str] = None
    y_axis: Optional[str] = None
    chart_color: Optional[str] = None
    show_data_labels: Optional[bool] = None
    show_legend: Optional[bool] = None
    columns: Optional[List[str]] = None
    sort_by: Optional[str] = None
    sort_order: Optional[str] = None
    items_per_page: Optional[int] = None
    metric_type: Optional[str] = None
    metric_format: Optional[str] = None
    config: Optional[str] = None


class WidgetConfig(WidgetConfigBase):
    id: int
    widget_id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


# ============== Widget Schemas ==============
class WidgetBase(BaseModel):
    widget_type: str = Field(..., min_length=1)  # bar, line, pie, area, scatter, table, kpi
    title: str = Field(..., min_length=1, max_length=255)
    data_source: Optional[str] = None


class WidgetCreate(WidgetBase):
    dashboard_id: int
    layout: Optional[WidgetLayoutBase] = None
    config: Optional[WidgetConfigBase] = None


class WidgetUpdate(BaseModel):
    widget_type: Optional[str] = None
    title: Optional[str] = None
    data_source: Optional[str] = None
    layout: Optional[WidgetLayoutUpdate] = None
    config: Optional[WidgetConfigUpdate] = None


class Widget(WidgetBase):
    id: int
    dashboard_id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class WidgetDetail(Widget):
    """Widget with layout and config details"""
    layout: Optional[WidgetLayout] = None
    config: Optional[WidgetConfig] = None


# ============== Customer Order Schemas ==============
class CustomerOrderBase(BaseModel):
    customer_id: int
    customer_name: str = Field(..., min_length=1, max_length=255)
    product_name: str = Field(..., min_length=1, max_length=255)
    category: str = Field(..., min_length=1, max_length=100)
    quantity: int = Field(..., ge=1)
    unit_price: float = Field(..., gt=0)
    total_amount: float = Field(..., ge=0)
    status: str = Field(default="completed")


class CustomerOrderCreate(CustomerOrderBase):
    order_date: str  # YYYY-MM-DD format


class CustomerOrder(CustomerOrderBase):
    id: int
    order_date: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


# ============== Response Schemas ==============
class ResponseMessage(BaseModel):
    message: str
    status: str = "success"


class ErrorResponse(BaseModel):
    detail: str
    status_code: int
>>>>>>> 8477372561a78192a9ac3e0382cd283fdef14b77
