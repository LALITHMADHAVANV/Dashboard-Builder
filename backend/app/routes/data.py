<<<<<<< HEAD
"""
Data API - Provides customer order data for dashboard widgets
Supports filtering, aggregation, and pagination
"""
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List, Optional
from datetime import datetime, date
from app.database import get_db
from app.models import CustomerOrder, Dashboard
from app.schemas import CustomerOrder as CustomerOrderSchema

router = APIRouter(
    prefix="/api/data",
    tags=["data"]
)


@router.get("/orders", response_model=List[CustomerOrderSchema])
def get_orders(
    user_id: int,
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    category: Optional[str] = None,
    status: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """
    Get customer orders with optional filtering
    
    Query Parameters:
    - skip: Number of records to skip
    - limit: Maximum records to return
    - start_date: Filter orders from this date (YYYY-MM-DD)
    - end_date: Filter orders until this date (YYYY-MM-DD)
    - category: Filter by product category
    - status: Filter by order status (completed, pending, cancelled)
    """
    query = db.query(CustomerOrder)
    
    # Apply date filters
    if start_date:
        try:
            start = datetime.strptime(start_date, "%Y-%m-%d").date()
            query = query.filter(CustomerOrder.order_date >= start)
        except ValueError:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid start_date format (use YYYY-MM-DD)"
            )
    
    if end_date:
        try:
            end = datetime.strptime(end_date, "%Y-%m-%d").date()
            query = query.filter(CustomerOrder.order_date <= end)
        except ValueError:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid end_date format (use YYYY-MM-DD)"
            )
    
    # Apply category filter
    if category:
        query = query.filter(CustomerOrder.category.ilike(f"%{category}%"))
    
    # Apply status filter
    if status:
        query = query.filter(CustomerOrder.status == status)
    
    orders = query.offset(skip).limit(limit).all()
    return orders


@router.get("/orders/summary", response_model=dict)
def get_orders_summary(
    user_id: int,
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    category: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """
    Get aggregated summary of orders
    
    Returns metrics for dashboard KPI cards and charts
    """
    query = db.query(CustomerOrder)
    
    # Apply filters
    if start_date:
        try:
            start = datetime.strptime(start_date, "%Y-%m-%d").date()
            query = query.filter(CustomerOrder.order_date >= start)
        except ValueError:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid start_date format (use YYYY-MM-DD)"
            )
    
    if end_date:
        try:
            end = datetime.strptime(end_date, "%Y-%m-%d").date()
            query = query.filter(CustomerOrder.order_date <= end)
        except ValueError:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid end_date format (use YYYY-MM-DD)"
            )
    
    if category:
        query = query.filter(CustomerOrder.category.ilike(f"%{category}%"))
    
    # Calculate metrics
    total_orders = query.count()
    
    # Recalculate query for aggregation
    agg_query = db.query(CustomerOrder)
    if start_date:
        try:
            start = datetime.strptime(start_date, "%Y-%m-%d").date()
            agg_query = agg_query.filter(CustomerOrder.order_date >= start)
        except ValueError:
            pass
    
    if end_date:
        try:
            end = datetime.strptime(end_date, "%Y-%m-%d").date()
            agg_query = agg_query.filter(CustomerOrder.order_date <= end)
        except ValueError:
            pass
    
    if category:
        agg_query = agg_query.filter(CustomerOrder.category.ilike(f"%{category}%"))
    
    total_revenue = agg_query.with_entities(
        func.sum(CustomerOrder.total_amount)
    ).scalar() or 0
    
    avg_order_value = agg_query.with_entities(
        func.avg(CustomerOrder.total_amount)
    ).scalar() or 0
    
    # Category breakdown
    category_breakdown = db.query(
        CustomerOrder.category,
        func.count(CustomerOrder.id).label("count"),
        func.sum(CustomerOrder.total_amount).label("total")
    ).group_by(CustomerOrder.category).all()
    
    # Status breakdown
    status_breakdown = db.query(
        CustomerOrder.status,
        func.count(CustomerOrder.id).label("count")
    ).group_by(CustomerOrder.status).all()
    
    return {
        "total_orders": total_orders,
        "total_revenue": float(total_revenue),
        "avg_order_value": float(avg_order_value),
        "categories": [
            {"name": cat[0], "count": cat[1], "total": float(cat[2])}
            for cat in category_breakdown
        ],
        "statuses": [
            {"status": s[0], "count": s[1]}
            for s in status_breakdown
        ]
    }


@router.get("/orders/by-category", response_model=List[dict])
def get_orders_by_category(
    user_id: int,
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """
    Get orders grouped by category for chart display
    """
    query = db.query(
        CustomerOrder.category,
        func.count(CustomerOrder.id).label("count"),
        func.sum(CustomerOrder.total_amount).label("total")
    )
    
    # Apply filters
    if start_date:
        try:
            start = datetime.strptime(start_date, "%Y-%m-%d").date()
            query = query.filter(CustomerOrder.order_date >= start)
        except ValueError:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST)
    
    if end_date:
        try:
            end = datetime.strptime(end_date, "%Y-%m-%d").date()
            query = query.filter(CustomerOrder.order_date <= end)
        except ValueError:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST)
    
    results = query.group_by(CustomerOrder.category).all()
    
    return [
        {
            "name": row[0],
            "count": row[1],
            "total": float(row[2])
        }
        for row in results
    ]


@router.get("/orders/by-date", response_model=List[dict])
def get_orders_by_date(
    user_id: int,
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """
    Get orders grouped by date for time series chart
    """
    query = db.query(
        CustomerOrder.order_date,
        func.count(CustomerOrder.id).label("count"),
        func.sum(CustomerOrder.total_amount).label("total")
    )
    
    # Apply filters
    if start_date:
        try:
            start = datetime.strptime(start_date, "%Y-%m-%d").date()
            query = query.filter(CustomerOrder.order_date >= start)
        except ValueError:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST)
    
    if end_date:
        try:
            end = datetime.strptime(end_date, "%Y-%m-%d").date()
            query = query.filter(CustomerOrder.order_date <= end)
        except ValueError:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST)
    
    results = query.group_by(CustomerOrder.order_date).order_by(
        CustomerOrder.order_date.asc()
    ).all()
    
    return [
        {
            "date": str(row[0]),
            "count": row[1],
            "total": float(row[2])
        }
        for row in results
    ]


@router.get("/orders/top-products", response_model=List[dict])
def get_top_products(
    user_id: int,
    limit: int = Query(10, ge=1, le=100),
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """
    Get top selling products
    """
    query = db.query(
        CustomerOrder.product_name,
        func.sum(CustomerOrder.quantity).label("total_qty"),
        func.sum(CustomerOrder.total_amount).label("total_revenue")
    )
    
    # Apply filters
    if start_date:
        try:
            start = datetime.strptime(start_date, "%Y-%m-%d").date()
            query = query.filter(CustomerOrder.order_date >= start)
        except ValueError:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST)
    
    if end_date:
        try:
            end = datetime.strptime(end_date, "%Y-%m-%d").date()
            query = query.filter(CustomerOrder.order_date <= end)
        except ValueError:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST)
    
    results = query.group_by(
        CustomerOrder.product_name
    ).order_by(
        func.sum(CustomerOrder.total_amount).desc()
    ).limit(limit).all()
    
    return [
        {
            "name": row[0],
            "quantity": row[1],
            "revenue": float(row[2])
        }
        for row in results
    ]


@router.post("/orders", response_model=CustomerOrderSchema, status_code=status.HTTP_201_CREATED)
def create_sample_order(
    user_id: int,
    order: dict,
    db: Session = Depends(get_db)
):
    """
    Create a sample customer order (for testing/seeding)
    """
    try:
        db_order = CustomerOrder(
            customer_id=order["customer_id"],
            customer_name=order["customer_name"],
            product_name=order["product_name"],
            category=order["category"],
            quantity=order["quantity"],
            unit_price=order["unit_price"],
            total_amount=order["total_amount"],
            order_date=datetime.strptime(order["order_date"], "%Y-%m-%d").date(),
            status=order.get("status", "completed")
        )
        db.add(db_order)
        db.commit()
        db.refresh(db_order)
        return db_order
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )


@router.post("/orders/seed", response_model=dict)
def seed_sample_data(user_id: int, db: Session = Depends(get_db)):
    """
    Populate database with sample order data
    """
    sample_orders = [
        {
            "customer_id": 1,
            "customer_name": "John Doe",
            "product_name": "Laptop",
            "category": "Electronics",
            "quantity": 1,
            "unit_price": 1200.00,
            "total_amount": 1200.00,
            "order_date": "2026-01-15",
            "status": "completed"
        },
        {
            "customer_id": 2,
            "customer_name": "Jane Smith",
            "product_name": "Office Chair",
            "category": "Furniture",
            "quantity": 2,
            "unit_price": 250.00,
            "total_amount": 500.00,
            "order_date": "2026-01-20",
            "status": "completed"
        },
        {
            "customer_id": 3,
            "customer_name": "Bob Johnson",
            "product_name": "T-Shirt",
            "category": "Clothing",
            "quantity": 5,
            "unit_price": 25.00,
            "total_amount": 125.00,
            "order_date": "2026-02-05",
            "status": "completed"
        },
        {
            "customer_id": 1,
            "customer_name": "John Doe",
            "product_name": "Monitor",
            "category": "Electronics",
            "quantity": 2,
            "unit_price": 400.00,
            "total_amount": 800.00,
            "order_date": "2026-02-10",
            "status": "completed"
        },
        {
            "customer_id": 4,
            "customer_name": "Alice Brown",
            "product_name": "Desk",
            "category": "Furniture",
            "quantity": 1,
            "unit_price": 500.00,
            "total_amount": 500.00,
            "order_date": "2026-02-15",
            "status": "pending"
        },
        {
            "customer_id": 5,
            "customer_name": "Charlie Wilson",
            "product_name": "Jeans",
            "category": "Clothing",
            "quantity": 3,
            "unit_price": 60.00,
            "total_amount": 180.00,
            "order_date": "2026-02-20",
            "status": "completed"
        },
        {
            "customer_id": 2,
            "customer_name": "Jane Smith",
            "product_name": "Keyboard",
            "category": "Electronics",
            "quantity": 1,
            "unit_price": 150.00,
            "total_amount": 150.00,
            "order_date": "2026-03-01",
            "status": "completed"
        },
        {
            "customer_id": 3,
            "customer_name": "Bob Johnson",
            "product_name": "Bookshelf",
            "category": "Furniture",
            "quantity": 1,
            "unit_price": 350.00,
            "total_amount": 350.00,
            "order_date": "2026-03-05",
            "status": "completed"
        },
    ]
    
    count = 0
    for order_data in sample_orders:
        db_order = CustomerOrder(
            customer_id=order_data["customer_id"],
            customer_name=order_data["customer_name"],
            product_name=order_data["product_name"],
            category=order_data["category"],
            quantity=order_data["quantity"],
            unit_price=order_data["unit_price"],
            total_amount=order_data["total_amount"],
            order_date=datetime.strptime(order_data["order_date"], "%Y-%m-%d").date(),
            status=order_data["status"]
        )
        db.add(db_order)
        count += 1
    
    db.commit()
    return {"message": f"Seeded {count} sample orders", "count": count}
=======
"""
Data API - Provides customer order data for dashboard widgets
Supports filtering, aggregation, and pagination
"""
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List, Optional
from datetime import datetime, date
from app.database import get_db
from app.models import CustomerOrder, Dashboard
from app.schemas import CustomerOrder as CustomerOrderSchema

router = APIRouter(
    prefix="/api/data",
    tags=["data"]
)


@router.get("/orders", response_model=List[CustomerOrderSchema])
def get_orders(
    user_id: int,
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=1000),
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    category: Optional[str] = None,
    status: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """
    Get customer orders with optional filtering
    
    Query Parameters:
    - skip: Number of records to skip
    - limit: Maximum records to return
    - start_date: Filter orders from this date (YYYY-MM-DD)
    - end_date: Filter orders until this date (YYYY-MM-DD)
    - category: Filter by product category
    - status: Filter by order status (completed, pending, cancelled)
    """
    query = db.query(CustomerOrder)
    
    # Apply date filters
    if start_date:
        try:
            start = datetime.strptime(start_date, "%Y-%m-%d").date()
            query = query.filter(CustomerOrder.order_date >= start)
        except ValueError:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid start_date format (use YYYY-MM-DD)"
            )
    
    if end_date:
        try:
            end = datetime.strptime(end_date, "%Y-%m-%d").date()
            query = query.filter(CustomerOrder.order_date <= end)
        except ValueError:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid end_date format (use YYYY-MM-DD)"
            )
    
    # Apply category filter
    if category:
        query = query.filter(CustomerOrder.category.ilike(f"%{category}%"))
    
    # Apply status filter
    if status:
        query = query.filter(CustomerOrder.status == status)
    
    orders = query.offset(skip).limit(limit).all()
    return orders


@router.get("/orders/summary", response_model=dict)
def get_orders_summary(
    user_id: int,
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    category: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """
    Get aggregated summary of orders
    
    Returns metrics for dashboard KPI cards and charts
    """
    query = db.query(CustomerOrder)
    
    # Apply filters
    if start_date:
        try:
            start = datetime.strptime(start_date, "%Y-%m-%d").date()
            query = query.filter(CustomerOrder.order_date >= start)
        except ValueError:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid start_date format (use YYYY-MM-DD)"
            )
    
    if end_date:
        try:
            end = datetime.strptime(end_date, "%Y-%m-%d").date()
            query = query.filter(CustomerOrder.order_date <= end)
        except ValueError:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid end_date format (use YYYY-MM-DD)"
            )
    
    if category:
        query = query.filter(CustomerOrder.category.ilike(f"%{category}%"))
    
    # Calculate metrics
    total_orders = query.count()
    
    # Recalculate query for aggregation
    agg_query = db.query(CustomerOrder)
    if start_date:
        try:
            start = datetime.strptime(start_date, "%Y-%m-%d").date()
            agg_query = agg_query.filter(CustomerOrder.order_date >= start)
        except ValueError:
            pass
    
    if end_date:
        try:
            end = datetime.strptime(end_date, "%Y-%m-%d").date()
            agg_query = agg_query.filter(CustomerOrder.order_date <= end)
        except ValueError:
            pass
    
    if category:
        agg_query = agg_query.filter(CustomerOrder.category.ilike(f"%{category}%"))
    
    total_revenue = agg_query.with_entities(
        func.sum(CustomerOrder.total_amount)
    ).scalar() or 0
    
    avg_order_value = agg_query.with_entities(
        func.avg(CustomerOrder.total_amount)
    ).scalar() or 0
    
    # Category breakdown
    category_breakdown = db.query(
        CustomerOrder.category,
        func.count(CustomerOrder.id).label("count"),
        func.sum(CustomerOrder.total_amount).label("total")
    ).group_by(CustomerOrder.category).all()
    
    # Status breakdown
    status_breakdown = db.query(
        CustomerOrder.status,
        func.count(CustomerOrder.id).label("count")
    ).group_by(CustomerOrder.status).all()
    
    return {
        "total_orders": total_orders,
        "total_revenue": float(total_revenue),
        "avg_order_value": float(avg_order_value),
        "categories": [
            {"name": cat[0], "count": cat[1], "total": float(cat[2])}
            for cat in category_breakdown
        ],
        "statuses": [
            {"status": s[0], "count": s[1]}
            for s in status_breakdown
        ]
    }


@router.get("/orders/by-category", response_model=List[dict])
def get_orders_by_category(
    user_id: int,
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """
    Get orders grouped by category for chart display
    """
    query = db.query(
        CustomerOrder.category,
        func.count(CustomerOrder.id).label("count"),
        func.sum(CustomerOrder.total_amount).label("total")
    )
    
    # Apply filters
    if start_date:
        try:
            start = datetime.strptime(start_date, "%Y-%m-%d").date()
            query = query.filter(CustomerOrder.order_date >= start)
        except ValueError:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST)
    
    if end_date:
        try:
            end = datetime.strptime(end_date, "%Y-%m-%d").date()
            query = query.filter(CustomerOrder.order_date <= end)
        except ValueError:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST)
    
    results = query.group_by(CustomerOrder.category).all()
    
    return [
        {
            "name": row[0],
            "count": row[1],
            "total": float(row[2])
        }
        for row in results
    ]


@router.get("/orders/by-date", response_model=List[dict])
def get_orders_by_date(
    user_id: int,
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """
    Get orders grouped by date for time series chart
    """
    query = db.query(
        CustomerOrder.order_date,
        func.count(CustomerOrder.id).label("count"),
        func.sum(CustomerOrder.total_amount).label("total")
    )
    
    # Apply filters
    if start_date:
        try:
            start = datetime.strptime(start_date, "%Y-%m-%d").date()
            query = query.filter(CustomerOrder.order_date >= start)
        except ValueError:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST)
    
    if end_date:
        try:
            end = datetime.strptime(end_date, "%Y-%m-%d").date()
            query = query.filter(CustomerOrder.order_date <= end)
        except ValueError:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST)
    
    results = query.group_by(CustomerOrder.order_date).order_by(
        CustomerOrder.order_date.asc()
    ).all()
    
    return [
        {
            "date": str(row[0]),
            "count": row[1],
            "total": float(row[2])
        }
        for row in results
    ]


@router.get("/orders/top-products", response_model=List[dict])
def get_top_products(
    user_id: int,
    limit: int = Query(10, ge=1, le=100),
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """
    Get top selling products
    """
    query = db.query(
        CustomerOrder.product_name,
        func.sum(CustomerOrder.quantity).label("total_qty"),
        func.sum(CustomerOrder.total_amount).label("total_revenue")
    )
    
    # Apply filters
    if start_date:
        try:
            start = datetime.strptime(start_date, "%Y-%m-%d").date()
            query = query.filter(CustomerOrder.order_date >= start)
        except ValueError:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST)
    
    if end_date:
        try:
            end = datetime.strptime(end_date, "%Y-%m-%d").date()
            query = query.filter(CustomerOrder.order_date <= end)
        except ValueError:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST)
    
    results = query.group_by(
        CustomerOrder.product_name
    ).order_by(
        func.sum(CustomerOrder.total_amount).desc()
    ).limit(limit).all()
    
    return [
        {
            "name": row[0],
            "quantity": row[1],
            "revenue": float(row[2])
        }
        for row in results
    ]


@router.post("/orders", response_model=CustomerOrderSchema, status_code=status.HTTP_201_CREATED)
def create_sample_order(
    user_id: int,
    order: dict,
    db: Session = Depends(get_db)
):
    """
    Create a sample customer order (for testing/seeding)
    """
    try:
        db_order = CustomerOrder(
            customer_id=order["customer_id"],
            customer_name=order["customer_name"],
            product_name=order["product_name"],
            category=order["category"],
            quantity=order["quantity"],
            unit_price=order["unit_price"],
            total_amount=order["total_amount"],
            order_date=datetime.strptime(order["order_date"], "%Y-%m-%d").date(),
            status=order.get("status", "completed")
        )
        db.add(db_order)
        db.commit()
        db.refresh(db_order)
        return db_order
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )


@router.post("/orders/seed", response_model=dict)
def seed_sample_data(user_id: int, db: Session = Depends(get_db)):
    """
    Populate database with sample order data
    """
    sample_orders = [
        {
            "customer_id": 1,
            "customer_name": "John Doe",
            "product_name": "Laptop",
            "category": "Electronics",
            "quantity": 1,
            "unit_price": 1200.00,
            "total_amount": 1200.00,
            "order_date": "2026-01-15",
            "status": "completed"
        },
        {
            "customer_id": 2,
            "customer_name": "Jane Smith",
            "product_name": "Office Chair",
            "category": "Furniture",
            "quantity": 2,
            "unit_price": 250.00,
            "total_amount": 500.00,
            "order_date": "2026-01-20",
            "status": "completed"
        },
        {
            "customer_id": 3,
            "customer_name": "Bob Johnson",
            "product_name": "T-Shirt",
            "category": "Clothing",
            "quantity": 5,
            "unit_price": 25.00,
            "total_amount": 125.00,
            "order_date": "2026-02-05",
            "status": "completed"
        },
        {
            "customer_id": 1,
            "customer_name": "John Doe",
            "product_name": "Monitor",
            "category": "Electronics",
            "quantity": 2,
            "unit_price": 400.00,
            "total_amount": 800.00,
            "order_date": "2026-02-10",
            "status": "completed"
        },
        {
            "customer_id": 4,
            "customer_name": "Alice Brown",
            "product_name": "Desk",
            "category": "Furniture",
            "quantity": 1,
            "unit_price": 500.00,
            "total_amount": 500.00,
            "order_date": "2026-02-15",
            "status": "pending"
        },
        {
            "customer_id": 5,
            "customer_name": "Charlie Wilson",
            "product_name": "Jeans",
            "category": "Clothing",
            "quantity": 3,
            "unit_price": 60.00,
            "total_amount": 180.00,
            "order_date": "2026-02-20",
            "status": "completed"
        },
        {
            "customer_id": 2,
            "customer_name": "Jane Smith",
            "product_name": "Keyboard",
            "category": "Electronics",
            "quantity": 1,
            "unit_price": 150.00,
            "total_amount": 150.00,
            "order_date": "2026-03-01",
            "status": "completed"
        },
        {
            "customer_id": 3,
            "customer_name": "Bob Johnson",
            "product_name": "Bookshelf",
            "category": "Furniture",
            "quantity": 1,
            "unit_price": 350.00,
            "total_amount": 350.00,
            "order_date": "2026-03-05",
            "status": "completed"
        },
    ]
    
    count = 0
    for order_data in sample_orders:
        db_order = CustomerOrder(
            customer_id=order_data["customer_id"],
            customer_name=order_data["customer_name"],
            product_name=order_data["product_name"],
            category=order_data["category"],
            quantity=order_data["quantity"],
            unit_price=order_data["unit_price"],
            total_amount=order_data["total_amount"],
            order_date=datetime.strptime(order_data["order_date"], "%Y-%m-%d").date(),
            status=order_data["status"]
        )
        db.add(db_order)
        count += 1
    
    db.commit()
    return {"message": f"Seeded {count} sample orders", "count": count}
>>>>>>> 8477372561a78192a9ac3e0382cd283fdef14b77
