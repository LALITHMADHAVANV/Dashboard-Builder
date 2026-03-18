<<<<<<< HEAD
"""
Widget CRUD API endpoints
Routes for creating, reading, updating, and deleting widgets
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional
import json
from app.database import get_db
from app.models import Widget, Dashboard, WidgetLayout, WidgetConfig
from app.schemas import (
    WidgetCreate, WidgetUpdate, Widget as WidgetSchema,
    WidgetDetail, WidgetLayoutCreate, WidgetConfigCreate
)

router = APIRouter(
    prefix="/api/widgets",
    tags=["widgets"]
)


@router.get("/dashboard/{dashboard_id}", response_model=List[WidgetDetail])
def get_widgets_by_dashboard(
    dashboard_id: int,
    user_id: int,
    db: Session = Depends(get_db)
):
    """
    Get all widgets for a specific dashboard
    Includes layout and config information
    """
    # Verify dashboard exists and belongs to user
    dashboard = db.query(Dashboard).filter(
        Dashboard.id == dashboard_id,
        Dashboard.user_id == user_id
    ).first()
    
    if not dashboard:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Dashboard with id {dashboard_id} not found"
        )
    
    widgets = db.query(Widget).filter(
        Widget.dashboard_id == dashboard_id
    ).all()
    
    # Build detailed response with layout and config
    result = []
    for widget in widgets:
        layout = db.query(WidgetLayout).filter(
            WidgetLayout.widget_id == widget.id
        ).first()
        config = db.query(WidgetConfig).filter(
            WidgetConfig.widget_id == widget.id
        ).first()
        
        widget_data = WidgetDetail(
            id=widget.id,
            dashboard_id=widget.dashboard_id,
            widget_type=widget.widget_type,
            title=widget.title,
            data_source=widget.data_source,
            created_at=widget.created_at,
            updated_at=widget.updated_at,
            layout=layout,
            config=config
        )
        result.append(widget_data)
    
    return result


@router.get("/{widget_id}", response_model=WidgetDetail)
def get_widget(
    widget_id: int,
    user_id: int,
    db: Session = Depends(get_db)
):
    """
    Get a specific widget with layout and config
    """
    widget = db.query(Widget).filter(Widget.id == widget_id).first()
    
    if not widget:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Widget with id {widget_id} not found"
        )
    
    # Verify user owns the dashboard
    dashboard = db.query(Dashboard).filter(
        Dashboard.id == widget.dashboard_id,
        Dashboard.user_id == user_id
    ).first()
    
    if not dashboard:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to access this widget"
        )
    
    layout = db.query(WidgetLayout).filter(
        WidgetLayout.widget_id == widget.id
    ).first()
    config = db.query(WidgetConfig).filter(
        WidgetConfig.widget_id == widget.id
    ).first()
    
    return WidgetDetail(
        id=widget.id,
        dashboard_id=widget.dashboard_id,
        widget_type=widget.widget_type,
        title=widget.title,
        data_source=widget.data_source,
        created_at=widget.created_at,
        updated_at=widget.updated_at,
        layout=layout,
        config=config
    )


@router.post("", response_model=WidgetDetail, status_code=status.HTTP_201_CREATED)
def create_widget(
    user_id: int,
    widget: WidgetCreate,
    db: Session = Depends(get_db)
):
    """
    Create a new widget
    Optionally includes layout and config
    """
    # Verify dashboard exists and belongs to user
    dashboard = db.query(Dashboard).filter(
        Dashboard.id == widget.dashboard_id,
        Dashboard.user_id == user_id
    ).first()
    
    if not dashboard:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Dashboard with id {widget.dashboard_id} not found"
        )
    
    # Validate required fields
    if not widget.title or not widget.title.strip():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Please fill the field: title"
        )
    
    if not widget.widget_type or not widget.widget_type.strip():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Please fill the field: widget_type"
        )
    
    # Create widget
    db_widget = Widget(
        dashboard_id=widget.dashboard_id,
        widget_type=widget.widget_type,
        title=widget.title,
        data_source=widget.data_source
    )
    
    db.add(db_widget)
    db.flush()  # Get the widget ID without committing
    
    # Create layout if provided
    db_layout = None
    if widget.layout:
        db_layout = WidgetLayout(
            widget_id=db_widget.id,
            x=widget.layout.x,
            y=widget.layout.y,
            width=widget.layout.width,
            height=widget.layout.height
        )
        db.add(db_layout)
    else:
        # Create default layout
        db_layout = WidgetLayout(
            widget_id=db_widget.id,
            x=0,
            y=0,
            width=4,
            height=4
        )
        db.add(db_layout)
    
    # Create config if provided
    db_config = None
    if widget.config:
        db_config = WidgetConfig(
            widget_id=db_widget.id,
            config=widget.config.config
        )
        db.add(db_config)
    
    db.commit()
    db.refresh(db_widget)
    
    return WidgetDetail(
        id=db_widget.id,
        dashboard_id=db_widget.dashboard_id,
        widget_type=db_widget.widget_type,
        title=db_widget.title,
        data_source=db_widget.data_source,
        created_at=db_widget.created_at,
        updated_at=db_widget.updated_at,
        layout=db_layout,
        config=db_config
    )


@router.put("/{widget_id}", response_model=WidgetDetail)
def update_widget(
    widget_id: int,
    user_id: int,
    widget_update: WidgetUpdate,
    db: Session = Depends(get_db)
):
    """
    Update a widget and its layout/config
    """
    widget = db.query(Widget).filter(Widget.id == widget_id).first()
    
    if not widget:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Widget with id {widget_id} not found"
        )
    
    # Verify user owns the dashboard
    dashboard = db.query(Dashboard).filter(
        Dashboard.id == widget.dashboard_id,
        Dashboard.user_id == user_id
    ).first()
    
    if not dashboard:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to update this widget"
        )
    
    # Update widget fields
    if widget_update.title is not None:
        if not widget_update.title.strip():
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Please fill the field: title"
            )
        widget.title = widget_update.title
    
    if widget_update.widget_type is not None:
        widget.widget_type = widget_update.widget_type
    
    if widget_update.data_source is not None:
        widget.data_source = widget_update.data_source
    
    # Update layout if provided
    layout = db.query(WidgetLayout).filter(
        WidgetLayout.widget_id == widget.id
    ).first()
    
    if widget_update.layout:
        if layout:
            if widget_update.layout.x is not None:
                layout.x = widget_update.layout.x
            if widget_update.layout.y is not None:
                layout.y = widget_update.layout.y
            if widget_update.layout.width is not None:
                layout.width = widget_update.layout.width
            if widget_update.layout.height is not None:
                layout.height = widget_update.layout.height
        else:
            layout = WidgetLayout(
                widget_id=widget.id,
                x=widget_update.layout.x or 0,
                y=widget_update.layout.y or 0,
                width=widget_update.layout.width or 4,
                height=widget_update.layout.height or 4
            )
            db.add(layout)
    
    # Update config if provided
    config = db.query(WidgetConfig).filter(
        WidgetConfig.widget_id == widget.id
    ).first()
    
    if widget_update.config:
        if config:
            config.config = widget_update.config.config
        else:
            config = WidgetConfig(
                widget_id=widget.id,
                config=widget_update.config.config
            )
            db.add(config)
    
    db.add(widget)
    db.commit()
    db.refresh(widget)
    
    return WidgetDetail(
        id=widget.id,
        dashboard_id=widget.dashboard_id,
        widget_type=widget.widget_type,
        title=widget.title,
        data_source=widget.data_source,
        created_at=widget.created_at,
        updated_at=widget.updated_at,
        layout=layout,
        config=config
    )


@router.delete("/{widget_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_widget(
    widget_id: int,
    user_id: int,
    db: Session = Depends(get_db)
):
    """
    Delete a widget and its layout/config
    """
    widget = db.query(Widget).filter(Widget.id == widget_id).first()
    
    if not widget:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Widget with id {widget_id} not found"
        )
    
    # Verify user owns the dashboard
    dashboard = db.query(Dashboard).filter(
        Dashboard.id == widget.dashboard_id,
        Dashboard.user_id == user_id
    ).first()
    
    if not dashboard:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to delete this widget"
        )
    
    # Delete layout and config
    db.query(WidgetLayout).filter(WidgetLayout.widget_id == widget.id).delete()
    db.query(WidgetConfig).filter(WidgetConfig.widget_id == widget.id).delete()
    
    # Delete widget
    db.delete(widget)
    db.commit()
    
    return None


@router.post("/{widget_id}/layout", response_model=WidgetDetail)
def update_widget_layout(
    widget_id: int,
    user_id: int,
    layout_update: dict,
    db: Session = Depends(get_db)
):
    """
    Update only the layout of a widget
    """
    widget = db.query(Widget).filter(Widget.id == widget_id).first()
    
    if not widget:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Widget with id {widget_id} not found"
        )
    
    # Verify user owns the dashboard
    dashboard = db.query(Dashboard).filter(
        Dashboard.id == widget.dashboard_id,
        Dashboard.user_id == user_id
    ).first()
    
    if not dashboard:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to update this widget"
        )
    
    # Validate grid constraints
    width = layout_update.get("width", 4)
    height = layout_update.get("height", 4)
    
    if width < 1 or width > 12:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Width must be between 1 and 12"
        )
    
    if height < 1 or height > 12:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Height must be between 1 and 12"
        )
    
    # Get or create layout
    layout = db.query(WidgetLayout).filter(
        WidgetLayout.widget_id == widget.id
    ).first()
    
    if not layout:
        layout = WidgetLayout(widget_id=widget.id)
        db.add(layout)
    
    layout.x = layout_update.get("x", layout.x)
    layout.y = layout_update.get("y", layout.y)
    layout.width = width
    layout.height = height
    
    db.add(layout)
    db.commit()
    
    config = db.query(WidgetConfig).filter(
        WidgetConfig.widget_id == widget.id
    ).first()
    
    return WidgetDetail(
        id=widget.id,
        dashboard_id=widget.dashboard_id,
        widget_type=widget.widget_type,
        title=widget.title,
        data_source=widget.data_source,
        created_at=widget.created_at,
        updated_at=widget.updated_at,
        layout=layout,
        config=config
    )


@router.post("/{widget_id}/config", response_model=WidgetDetail)
def update_widget_config(
    widget_id: int,
    user_id: int,
    config_update: dict,
    db: Session = Depends(get_db)
):
    """
    Update only the config of a widget
    """
    widget = db.query(Widget).filter(Widget.id == widget_id).first()
    
    if not widget:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Widget with id {widget_id} not found"
        )
    
    # Verify user owns the dashboard
    dashboard = db.query(Dashboard).filter(
        Dashboard.id == widget.dashboard_id,
        Dashboard.user_id == user_id
    ).first()
    
    if not dashboard:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to update this widget"
        )
    
    # Get or create config
    config = db.query(WidgetConfig).filter(
        WidgetConfig.widget_id == widget.id
    ).first()
    
    if not config:
        config = WidgetConfig(widget_id=widget.id)
        db.add(config)
    
    # Update all fields
    if "x_axis" in config_update:
        config.x_axis = config_update["x_axis"]
    if "y_axis" in config_update:
        config.y_axis = config_update["y_axis"]
    if "chart_color" in config_update:
        config.chart_color = config_update["chart_color"]
    if "show_data_labels" in config_update:
        config.show_data_labels = config_update["show_data_labels"]
    if "show_legend" in config_update:
        config.show_legend = config_update["show_legend"]
    if "columns" in config_update:
        config.table_columns = json.dumps(config_update["columns"]) if config_update["columns"] else None
    if "sort_by" in config_update:
        config.sort_by = config_update["sort_by"]
    if "sort_order" in config_update:
        config.sort_order = config_update["sort_order"]
    if "items_per_page" in config_update:
        config.items_per_page = config_update["items_per_page"]
    if "metric_type" in config_update:
        config.metric_type = config_update["metric_type"]
    if "metric_format" in config_update:
        config.metric_format = config_update["metric_format"]
    if "config" in config_update:
        config.config = json.dumps(config_update["config"]) if config_update["config"] else None
    
    db.add(config)
    db.commit()
    
    layout = db.query(WidgetLayout).filter(
        WidgetLayout.widget_id == widget.id
    ).first()
    
    return WidgetDetail(
        id=widget.id,
        dashboard_id=widget.dashboard_id,
        widget_type=widget.widget_type,
        title=widget.title,
        data_source=widget.data_source,
        created_at=widget.created_at,
        updated_at=widget.updated_at,
        layout=layout,
        config=config
    )
=======
"""
Widget CRUD API endpoints
Routes for creating, reading, updating, and deleting widgets
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional
import json
from app.database import get_db
from app.models import Widget, Dashboard, WidgetLayout, WidgetConfig
from app.schemas import (
    WidgetCreate, WidgetUpdate, Widget as WidgetSchema,
    WidgetDetail, WidgetLayoutCreate, WidgetConfigCreate
)

router = APIRouter(
    prefix="/api/widgets",
    tags=["widgets"]
)


@router.get("/dashboard/{dashboard_id}", response_model=List[WidgetDetail])
def get_widgets_by_dashboard(
    dashboard_id: int,
    user_id: int,
    db: Session = Depends(get_db)
):
    """
    Get all widgets for a specific dashboard
    Includes layout and config information
    """
    # Verify dashboard exists and belongs to user
    dashboard = db.query(Dashboard).filter(
        Dashboard.id == dashboard_id,
        Dashboard.user_id == user_id
    ).first()
    
    if not dashboard:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Dashboard with id {dashboard_id} not found"
        )
    
    widgets = db.query(Widget).filter(
        Widget.dashboard_id == dashboard_id
    ).all()
    
    # Build detailed response with layout and config
    result = []
    for widget in widgets:
        layout = db.query(WidgetLayout).filter(
            WidgetLayout.widget_id == widget.id
        ).first()
        config = db.query(WidgetConfig).filter(
            WidgetConfig.widget_id == widget.id
        ).first()
        
        widget_data = WidgetDetail(
            id=widget.id,
            dashboard_id=widget.dashboard_id,
            widget_type=widget.widget_type,
            title=widget.title,
            data_source=widget.data_source,
            created_at=widget.created_at,
            updated_at=widget.updated_at,
            layout=layout,
            config=config
        )
        result.append(widget_data)
    
    return result


@router.get("/{widget_id}", response_model=WidgetDetail)
def get_widget(
    widget_id: int,
    user_id: int,
    db: Session = Depends(get_db)
):
    """
    Get a specific widget with layout and config
    """
    widget = db.query(Widget).filter(Widget.id == widget_id).first()
    
    if not widget:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Widget with id {widget_id} not found"
        )
    
    # Verify user owns the dashboard
    dashboard = db.query(Dashboard).filter(
        Dashboard.id == widget.dashboard_id,
        Dashboard.user_id == user_id
    ).first()
    
    if not dashboard:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to access this widget"
        )
    
    layout = db.query(WidgetLayout).filter(
        WidgetLayout.widget_id == widget.id
    ).first()
    config = db.query(WidgetConfig).filter(
        WidgetConfig.widget_id == widget.id
    ).first()
    
    return WidgetDetail(
        id=widget.id,
        dashboard_id=widget.dashboard_id,
        widget_type=widget.widget_type,
        title=widget.title,
        data_source=widget.data_source,
        created_at=widget.created_at,
        updated_at=widget.updated_at,
        layout=layout,
        config=config
    )


@router.post("", response_model=WidgetDetail, status_code=status.HTTP_201_CREATED)
def create_widget(
    user_id: int,
    widget: WidgetCreate,
    db: Session = Depends(get_db)
):
    """
    Create a new widget
    Optionally includes layout and config
    """
    # Verify dashboard exists and belongs to user
    dashboard = db.query(Dashboard).filter(
        Dashboard.id == widget.dashboard_id,
        Dashboard.user_id == user_id
    ).first()
    
    if not dashboard:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Dashboard with id {widget.dashboard_id} not found"
        )
    
    # Validate required fields
    if not widget.title or not widget.title.strip():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Please fill the field: title"
        )
    
    if not widget.widget_type or not widget.widget_type.strip():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Please fill the field: widget_type"
        )
    
    # Create widget
    db_widget = Widget(
        dashboard_id=widget.dashboard_id,
        widget_type=widget.widget_type,
        title=widget.title,
        data_source=widget.data_source
    )
    
    db.add(db_widget)
    db.flush()  # Get the widget ID without committing
    
    # Create layout if provided
    db_layout = None
    if widget.layout:
        db_layout = WidgetLayout(
            widget_id=db_widget.id,
            x=widget.layout.x,
            y=widget.layout.y,
            width=widget.layout.width,
            height=widget.layout.height
        )
        db.add(db_layout)
    else:
        # Create default layout
        db_layout = WidgetLayout(
            widget_id=db_widget.id,
            x=0,
            y=0,
            width=4,
            height=4
        )
        db.add(db_layout)
    
    # Create config if provided
    db_config = None
    if widget.config:
        db_config = WidgetConfig(
            widget_id=db_widget.id,
            config=widget.config.config
        )
        db.add(db_config)
    
    db.commit()
    db.refresh(db_widget)
    
    return WidgetDetail(
        id=db_widget.id,
        dashboard_id=db_widget.dashboard_id,
        widget_type=db_widget.widget_type,
        title=db_widget.title,
        data_source=db_widget.data_source,
        created_at=db_widget.created_at,
        updated_at=db_widget.updated_at,
        layout=db_layout,
        config=db_config
    )


@router.put("/{widget_id}", response_model=WidgetDetail)
def update_widget(
    widget_id: int,
    user_id: int,
    widget_update: WidgetUpdate,
    db: Session = Depends(get_db)
):
    """
    Update a widget and its layout/config
    """
    widget = db.query(Widget).filter(Widget.id == widget_id).first()
    
    if not widget:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Widget with id {widget_id} not found"
        )
    
    # Verify user owns the dashboard
    dashboard = db.query(Dashboard).filter(
        Dashboard.id == widget.dashboard_id,
        Dashboard.user_id == user_id
    ).first()
    
    if not dashboard:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to update this widget"
        )
    
    # Update widget fields
    if widget_update.title is not None:
        if not widget_update.title.strip():
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Please fill the field: title"
            )
        widget.title = widget_update.title
    
    if widget_update.widget_type is not None:
        widget.widget_type = widget_update.widget_type
    
    if widget_update.data_source is not None:
        widget.data_source = widget_update.data_source
    
    # Update layout if provided
    layout = db.query(WidgetLayout).filter(
        WidgetLayout.widget_id == widget.id
    ).first()
    
    if widget_update.layout:
        if layout:
            if widget_update.layout.x is not None:
                layout.x = widget_update.layout.x
            if widget_update.layout.y is not None:
                layout.y = widget_update.layout.y
            if widget_update.layout.width is not None:
                layout.width = widget_update.layout.width
            if widget_update.layout.height is not None:
                layout.height = widget_update.layout.height
        else:
            layout = WidgetLayout(
                widget_id=widget.id,
                x=widget_update.layout.x or 0,
                y=widget_update.layout.y or 0,
                width=widget_update.layout.width or 4,
                height=widget_update.layout.height or 4
            )
            db.add(layout)
    
    # Update config if provided
    config = db.query(WidgetConfig).filter(
        WidgetConfig.widget_id == widget.id
    ).first()
    
    if widget_update.config:
        if config:
            config.config = widget_update.config.config
        else:
            config = WidgetConfig(
                widget_id=widget.id,
                config=widget_update.config.config
            )
            db.add(config)
    
    db.add(widget)
    db.commit()
    db.refresh(widget)
    
    return WidgetDetail(
        id=widget.id,
        dashboard_id=widget.dashboard_id,
        widget_type=widget.widget_type,
        title=widget.title,
        data_source=widget.data_source,
        created_at=widget.created_at,
        updated_at=widget.updated_at,
        layout=layout,
        config=config
    )


@router.delete("/{widget_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_widget(
    widget_id: int,
    user_id: int,
    db: Session = Depends(get_db)
):
    """
    Delete a widget and its layout/config
    """
    widget = db.query(Widget).filter(Widget.id == widget_id).first()
    
    if not widget:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Widget with id {widget_id} not found"
        )
    
    # Verify user owns the dashboard
    dashboard = db.query(Dashboard).filter(
        Dashboard.id == widget.dashboard_id,
        Dashboard.user_id == user_id
    ).first()
    
    if not dashboard:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to delete this widget"
        )
    
    # Delete layout and config
    db.query(WidgetLayout).filter(WidgetLayout.widget_id == widget.id).delete()
    db.query(WidgetConfig).filter(WidgetConfig.widget_id == widget.id).delete()
    
    # Delete widget
    db.delete(widget)
    db.commit()
    
    return None


@router.post("/{widget_id}/layout", response_model=WidgetDetail)
def update_widget_layout(
    widget_id: int,
    user_id: int,
    layout_update: dict,
    db: Session = Depends(get_db)
):
    """
    Update only the layout of a widget
    """
    widget = db.query(Widget).filter(Widget.id == widget_id).first()
    
    if not widget:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Widget with id {widget_id} not found"
        )
    
    # Verify user owns the dashboard
    dashboard = db.query(Dashboard).filter(
        Dashboard.id == widget.dashboard_id,
        Dashboard.user_id == user_id
    ).first()
    
    if not dashboard:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to update this widget"
        )
    
    # Validate grid constraints
    width = layout_update.get("width", 4)
    height = layout_update.get("height", 4)
    
    if width < 1 or width > 12:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Width must be between 1 and 12"
        )
    
    if height < 1 or height > 12:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Height must be between 1 and 12"
        )
    
    # Get or create layout
    layout = db.query(WidgetLayout).filter(
        WidgetLayout.widget_id == widget.id
    ).first()
    
    if not layout:
        layout = WidgetLayout(widget_id=widget.id)
        db.add(layout)
    
    layout.x = layout_update.get("x", layout.x)
    layout.y = layout_update.get("y", layout.y)
    layout.width = width
    layout.height = height
    
    db.add(layout)
    db.commit()
    
    config = db.query(WidgetConfig).filter(
        WidgetConfig.widget_id == widget.id
    ).first()
    
    return WidgetDetail(
        id=widget.id,
        dashboard_id=widget.dashboard_id,
        widget_type=widget.widget_type,
        title=widget.title,
        data_source=widget.data_source,
        created_at=widget.created_at,
        updated_at=widget.updated_at,
        layout=layout,
        config=config
    )


@router.post("/{widget_id}/config", response_model=WidgetDetail)
def update_widget_config(
    widget_id: int,
    user_id: int,
    config_update: dict,
    db: Session = Depends(get_db)
):
    """
    Update only the config of a widget
    """
    widget = db.query(Widget).filter(Widget.id == widget_id).first()
    
    if not widget:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Widget with id {widget_id} not found"
        )
    
    # Verify user owns the dashboard
    dashboard = db.query(Dashboard).filter(
        Dashboard.id == widget.dashboard_id,
        Dashboard.user_id == user_id
    ).first()
    
    if not dashboard:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to update this widget"
        )
    
    # Get or create config
    config = db.query(WidgetConfig).filter(
        WidgetConfig.widget_id == widget.id
    ).first()
    
    if not config:
        config = WidgetConfig(widget_id=widget.id)
        db.add(config)
    
    # Update all fields
    if "x_axis" in config_update:
        config.x_axis = config_update["x_axis"]
    if "y_axis" in config_update:
        config.y_axis = config_update["y_axis"]
    if "chart_color" in config_update:
        config.chart_color = config_update["chart_color"]
    if "show_data_labels" in config_update:
        config.show_data_labels = config_update["show_data_labels"]
    if "show_legend" in config_update:
        config.show_legend = config_update["show_legend"]
    if "columns" in config_update:
        config.table_columns = json.dumps(config_update["columns"]) if config_update["columns"] else None
    if "sort_by" in config_update:
        config.sort_by = config_update["sort_by"]
    if "sort_order" in config_update:
        config.sort_order = config_update["sort_order"]
    if "items_per_page" in config_update:
        config.items_per_page = config_update["items_per_page"]
    if "metric_type" in config_update:
        config.metric_type = config_update["metric_type"]
    if "metric_format" in config_update:
        config.metric_format = config_update["metric_format"]
    if "config" in config_update:
        config.config = json.dumps(config_update["config"]) if config_update["config"] else None
    
    db.add(config)
    db.commit()
    
    layout = db.query(WidgetLayout).filter(
        WidgetLayout.widget_id == widget.id
    ).first()
    
    return WidgetDetail(
        id=widget.id,
        dashboard_id=widget.dashboard_id,
        widget_type=widget.widget_type,
        title=widget.title,
        data_source=widget.data_source,
        created_at=widget.created_at,
        updated_at=widget.updated_at,
        layout=layout,
        config=config
    )
>>>>>>> 8477372561a78192a9ac3e0382cd283fdef14b77
