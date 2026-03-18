<<<<<<< HEAD
"""
Customer Orders model - sample data source for dashboard widgets
"""
from sqlalchemy import Column, Integer, String, Float, DateTime, Date
from datetime import datetime
from app.database import Base


class CustomerOrder(Base):
    """
    CustomerOrder model - represents sample order data
    This table serves as a data source for dashboard widgets
    """
    __tablename__ = "customer_orders"

    id = Column(Integer, primary_key=True, index=True)
    customer_id = Column(Integer, nullable=False, index=True)
    customer_name = Column(String, nullable=False)
    product_name = Column(String, nullable=False)
    category = Column(String, nullable=False)  # Electronics, Furniture, Clothing, etc.
    quantity = Column(Integer, nullable=False)
    unit_price = Column(Float, nullable=False)
    total_amount = Column(Float, nullable=False)
    order_date = Column(Date, nullable=False, index=True)
    status = Column(String, nullable=False, default="completed")  # completed, pending, cancelled
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f"<CustomerOrder(id={self.id}, customer={self.customer_name}, product={self.product_name}, amount={self.total_amount})>"
=======
"""
Customer Orders model - sample data source for dashboard widgets
"""
from sqlalchemy import Column, Integer, String, Float, DateTime, Date
from datetime import datetime
from app.database import Base


class CustomerOrder(Base):
    """
    CustomerOrder model - represents sample order data
    This table serves as a data source for dashboard widgets
    """
    __tablename__ = "customer_orders"

    id = Column(Integer, primary_key=True, index=True)
    customer_id = Column(Integer, nullable=False, index=True)
    customer_name = Column(String, nullable=False)
    product_name = Column(String, nullable=False)
    category = Column(String, nullable=False)  # Electronics, Furniture, Clothing, etc.
    quantity = Column(Integer, nullable=False)
    unit_price = Column(Float, nullable=False)
    total_amount = Column(Float, nullable=False)
    order_date = Column(Date, nullable=False, index=True)
    status = Column(String, nullable=False, default="completed")  # completed, pending, cancelled
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f"<CustomerOrder(id={self.id}, customer={self.customer_name}, product={self.product_name}, amount={self.total_amount})>"
>>>>>>> 8477372561a78192a9ac3e0382cd283fdef14b77
