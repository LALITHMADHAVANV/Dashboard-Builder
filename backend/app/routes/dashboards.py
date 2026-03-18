<<<<<<< HEAD
"""
Dashboard CRUD API endpoints
Routes for creating, reading, updating, and deleting dashboards
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models import Dashboard, User
from app.schemas import DashboardCreate, DashboardUpdate, Dashboard as DashboardSchema

# Create router
router = APIRouter(
    prefix="/api/dashboards",
    tags=["dashboards"]
)


@router.get("", response_model=List[DashboardSchema])
def list_dashboards(
    user_id: int,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """
    Get all dashboards for a specific user
    
    Query Parameters:
    - user_id: User ID (required)
    - skip: Number of records to skip (default: 0)
    - limit: Maximum records to return (default: 100)
    """
    # Verify user exists
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id {user_id} not found"
        )
    
    dashboards = db.query(Dashboard).filter(
        Dashboard.user_id == user_id
    ).offset(skip).limit(limit).all()
    
    return dashboards


@router.get("/{dashboard_id}", response_model=DashboardSchema)
def get_dashboard(
    dashboard_id: int,
    user_id: int,
    db: Session = Depends(get_db)
):
    """
    Get a specific dashboard by ID
    
    Path Parameters:
    - dashboard_id: Dashboard ID to retrieve
    
    Query Parameters:
    - user_id: User ID (for authorization check)
    """
    dashboard = db.query(Dashboard).filter(
        Dashboard.id == dashboard_id,
        Dashboard.user_id == user_id
    ).first()
    
    if not dashboard:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Dashboard with id {dashboard_id} not found"
        )
    
    return dashboard


@router.post("", response_model=DashboardSchema, status_code=status.HTTP_201_CREATED)
def create_dashboard(
    user_id: int,
    dashboard: DashboardCreate,
    db: Session = Depends(get_db)
):
    """
    Create a new dashboard
    
    Query Parameters:
    - user_id: User ID (owner of the dashboard)
    
    Request Body:
    - name: Dashboard name (required)
    - description: Dashboard description (optional)
    """
    # Verify user exists
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id {user_id} not found"
        )
    
    # Validate required fields
    if not dashboard.name or not dashboard.name.strip():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Please fill the field: name"
        )
    
    # Create new dashboard
    db_dashboard = Dashboard(
        user_id=user_id,
        name=dashboard.name,
        description=dashboard.description
    )
    
    db.add(db_dashboard)
    db.commit()
    db.refresh(db_dashboard)
    
    return db_dashboard


@router.put("/{dashboard_id}", response_model=DashboardSchema)
def update_dashboard(
    dashboard_id: int,
    user_id: int,
    dashboard_update: DashboardUpdate,
    db: Session = Depends(get_db)
):
    """
    Update an existing dashboard
    
    Path Parameters:
    - dashboard_id: Dashboard ID to update
    
    Query Parameters:
    - user_id: User ID (for authorization check)
    
    Request Body:
    - name: New dashboard name (optional)
    - description: New dashboard description (optional)
    """
    # Fetch dashboard
    db_dashboard = db.query(Dashboard).filter(
        Dashboard.id == dashboard_id,
        Dashboard.user_id == user_id
    ).first()
    
    if not db_dashboard:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Dashboard with id {dashboard_id} not found"
        )
    
    # Validate fields if provided
    if dashboard_update.name is not None:
        if not dashboard_update.name.strip():
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Please fill the field: name"
            )
        db_dashboard.name = dashboard_update.name
    
    if dashboard_update.description is not None:
        db_dashboard.description = dashboard_update.description
    
    db.add(db_dashboard)
    db.commit()
    db.refresh(db_dashboard)
    
    return db_dashboard


@router.delete("/{dashboard_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_dashboard(
    dashboard_id: int,
    user_id: int,
    db: Session = Depends(get_db)
):
    """
    Delete a dashboard
    
    Path Parameters:
    - dashboard_id: Dashboard ID to delete
    
    Query Parameters:
    - user_id: User ID (for authorization check)
    """
    db_dashboard = db.query(Dashboard).filter(
        Dashboard.id == dashboard_id,
        Dashboard.user_id == user_id
    ).first()
    
    if not db_dashboard:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Dashboard with id {dashboard_id} not found"
        )
    
    db.delete(db_dashboard)
    db.commit()
    
    return None


@router.post("/{dashboard_id}/layout", response_model=DashboardSchema)
def save_dashboard_layout(
    dashboard_id: int,
    user_id: int,
    layout_config: dict,
    db: Session = Depends(get_db)
):
    """
    Save or update dashboard layout configuration
    
    Path Parameters:
    - dashboard_id: Dashboard ID
    
    Query Parameters:
    - user_id: User ID (for authorization check)
    
    Request Body:
    - layout_config: JSON object containing layout information
    """
    import json
    
    db_dashboard = db.query(Dashboard).filter(
        Dashboard.id == dashboard_id,
        Dashboard.user_id == user_id
    ).first()
    
    if not db_dashboard:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Dashboard with id {dashboard_id} not found"
        )
    
    # Convert layout config to JSON string
    db_dashboard.layout_config = json.dumps(layout_config)
    
    db.add(db_dashboard)
    db.commit()
    db.refresh(db_dashboard)
    
    return db_dashboard
=======
"""
Dashboard CRUD API endpoints
Routes for creating, reading, updating, and deleting dashboards
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models import Dashboard, User
from app.schemas import DashboardCreate, DashboardUpdate, Dashboard as DashboardSchema

# Create router
router = APIRouter(
    prefix="/api/dashboards",
    tags=["dashboards"]
)


@router.get("", response_model=List[DashboardSchema])
def list_dashboards(
    user_id: int,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """
    Get all dashboards for a specific user
    
    Query Parameters:
    - user_id: User ID (required)
    - skip: Number of records to skip (default: 0)
    - limit: Maximum records to return (default: 100)
    """
    # Verify user exists
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id {user_id} not found"
        )
    
    dashboards = db.query(Dashboard).filter(
        Dashboard.user_id == user_id
    ).offset(skip).limit(limit).all()
    
    return dashboards


@router.get("/{dashboard_id}", response_model=DashboardSchema)
def get_dashboard(
    dashboard_id: int,
    user_id: int,
    db: Session = Depends(get_db)
):
    """
    Get a specific dashboard by ID
    
    Path Parameters:
    - dashboard_id: Dashboard ID to retrieve
    
    Query Parameters:
    - user_id: User ID (for authorization check)
    """
    dashboard = db.query(Dashboard).filter(
        Dashboard.id == dashboard_id,
        Dashboard.user_id == user_id
    ).first()
    
    if not dashboard:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Dashboard with id {dashboard_id} not found"
        )
    
    return dashboard


@router.post("", response_model=DashboardSchema, status_code=status.HTTP_201_CREATED)
def create_dashboard(
    user_id: int,
    dashboard: DashboardCreate,
    db: Session = Depends(get_db)
):
    """
    Create a new dashboard
    
    Query Parameters:
    - user_id: User ID (owner of the dashboard)
    
    Request Body:
    - name: Dashboard name (required)
    - description: Dashboard description (optional)
    """
    # Verify user exists
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with id {user_id} not found"
        )
    
    # Validate required fields
    if not dashboard.name or not dashboard.name.strip():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Please fill the field: name"
        )
    
    # Create new dashboard
    db_dashboard = Dashboard(
        user_id=user_id,
        name=dashboard.name,
        description=dashboard.description
    )
    
    db.add(db_dashboard)
    db.commit()
    db.refresh(db_dashboard)
    
    return db_dashboard


@router.put("/{dashboard_id}", response_model=DashboardSchema)
def update_dashboard(
    dashboard_id: int,
    user_id: int,
    dashboard_update: DashboardUpdate,
    db: Session = Depends(get_db)
):
    """
    Update an existing dashboard
    
    Path Parameters:
    - dashboard_id: Dashboard ID to update
    
    Query Parameters:
    - user_id: User ID (for authorization check)
    
    Request Body:
    - name: New dashboard name (optional)
    - description: New dashboard description (optional)
    """
    # Fetch dashboard
    db_dashboard = db.query(Dashboard).filter(
        Dashboard.id == dashboard_id,
        Dashboard.user_id == user_id
    ).first()
    
    if not db_dashboard:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Dashboard with id {dashboard_id} not found"
        )
    
    # Validate fields if provided
    if dashboard_update.name is not None:
        if not dashboard_update.name.strip():
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Please fill the field: name"
            )
        db_dashboard.name = dashboard_update.name
    
    if dashboard_update.description is not None:
        db_dashboard.description = dashboard_update.description
    
    db.add(db_dashboard)
    db.commit()
    db.refresh(db_dashboard)
    
    return db_dashboard


@router.delete("/{dashboard_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_dashboard(
    dashboard_id: int,
    user_id: int,
    db: Session = Depends(get_db)
):
    """
    Delete a dashboard
    
    Path Parameters:
    - dashboard_id: Dashboard ID to delete
    
    Query Parameters:
    - user_id: User ID (for authorization check)
    """
    db_dashboard = db.query(Dashboard).filter(
        Dashboard.id == dashboard_id,
        Dashboard.user_id == user_id
    ).first()
    
    if not db_dashboard:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Dashboard with id {dashboard_id} not found"
        )
    
    db.delete(db_dashboard)
    db.commit()
    
    return None


@router.post("/{dashboard_id}/layout", response_model=DashboardSchema)
def save_dashboard_layout(
    dashboard_id: int,
    user_id: int,
    layout_config: dict,
    db: Session = Depends(get_db)
):
    """
    Save or update dashboard layout configuration
    
    Path Parameters:
    - dashboard_id: Dashboard ID
    
    Query Parameters:
    - user_id: User ID (for authorization check)
    
    Request Body:
    - layout_config: JSON object containing layout information
    """
    import json
    
    db_dashboard = db.query(Dashboard).filter(
        Dashboard.id == dashboard_id,
        Dashboard.user_id == user_id
    ).first()
    
    if not db_dashboard:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Dashboard with id {dashboard_id} not found"
        )
    
    # Convert layout config to JSON string
    db_dashboard.layout_config = json.dumps(layout_config)
    
    db.add(db_dashboard)
    db.commit()
    db.refresh(db_dashboard)
    
    return db_dashboard
>>>>>>> 8477372561a78192a9ac3e0382cd283fdef14b77
