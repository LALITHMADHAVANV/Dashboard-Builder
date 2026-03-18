"""
Comprehensive test suite for the Dashboard Builder application
Run with: pytest tests/ -v
"""
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.database import Base, get_db
from main import app
from app.models import User, Dashboard, Widget, WidgetLayout, WidgetConfig, CustomerOrder
from datetime import datetime, date

# Test database
SQLALCHEMY_TEST_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(
    SQLALCHEMY_TEST_DATABASE_URL,
    connect_args={"check_same_thread": False}
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base.metadata.create_all(bind=engine)


def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db
client = TestClient(app)


# Fixtures
@pytest.fixture(scope="function")
def db():
    Base.metadata.create_all(bind=engine)
    yield TestingSessionLocal()
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def test_user(db):
    user = User(
        username="testuser",
        email="test@example.com",
        password_hash="hashed_password"
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


@pytest.fixture
def test_dashboard(db, test_user):
    dashboard = Dashboard(
        user_id=test_user.id,
        name="Test Dashboard",
        description="A test dashboard"
    )
    db.add(dashboard)
    db.commit()
    db.refresh(dashboard)
    return dashboard


@pytest.fixture
def test_widget(db, test_dashboard):
    widget = Widget(
        dashboard_id=test_dashboard.id,
        widget_type="bar",
        title="Test Chart",
        data_source="category"
    )
    db.add(widget)
    db.commit()
    db.refresh(widget)
    
    layout = WidgetLayout(
        widget_id=widget.id,
        x=0, y=0, width=4, height=4
    )
    db.add(layout)
    db.commit()
    return widget


# Dashboard Tests
class TestDashboards:
    
    def test_create_dashboard(self, test_user):
        response = client.post(
            f"/api/dashboards?user_id={test_user.id}",
            json={"name": "New Dashboard", "description": "Test"}
        )
        assert response.status_code == 201
        data = response.json()
        assert data["name"] == "New Dashboard"
        assert data["user_id"] == test_user.id
    
    def test_list_dashboards(self, test_user, test_dashboard):
        response = client.get(f"/api/dashboards?user_id={test_user.id}")
        assert response.status_code == 200
        data = response.json()
        assert len(data) >= 1
    
    def test_get_dashboard(self, test_user, test_dashboard):
        response = client.get(
            f"/api/dashboards/{test_dashboard.id}?user_id={test_user.id}"
        )
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == test_dashboard.id
    
    def test_update_dashboard(self, test_user, test_dashboard):
        response = client.put(
            f"/api/dashboards/{test_dashboard.id}?user_id={test_user.id}",
            json={"name": "Updated Name"}
        )
        assert response.status_code == 200
        data = response.json()
        assert data["name"] == "Updated Name"
    
    def test_delete_dashboard(self, test_user, test_dashboard):
        response = client.delete(
            f"/api/dashboards/{test_dashboard.id}?user_id={test_user.id}"
        )
        assert response.status_code == 204


# Widget Tests
class TestWidgets:
    
    def test_create_widget(self, test_user, test_dashboard):
        response = client.post(
            f"/api/widgets?user_id={test_user.id}",
            json={
                "dashboard_id": test_dashboard.id,
                "widget_type": "bar",
                "title": "Sales Chart",
                "data_source": "category"
            }
        )
        assert response.status_code == 201
        data = response.json()
        assert data["title"] == "Sales Chart"
        assert data["widget_type"] == "bar"
    
    def test_get_widgets_by_dashboard(self, test_user, test_dashboard, test_widget):
        response = client.get(
            f"/api/widgets/dashboard/{test_dashboard.id}?user_id={test_user.id}"
        )
        assert response.status_code == 200
        data = response.json()
        assert len(data) >= 1
    
    def test_get_widget(self, test_user, test_widget):
        response = client.get(
            f"/api/widgets/{test_widget.id}?user_id={test_user.id}"
        )
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == test_widget.id
    
    def test_update_widget(self, test_user, test_widget):
        response = client.put(
            f"/api/widgets/{test_widget.id}?user_id={test_user.id}",
            json={"title": "Updated Chart"}
        )
        assert response.status_code == 200
        data = response.json()
        assert data["title"] == "Updated Chart"
    
    def test_delete_widget(self, test_user, test_widget):
        response = client.delete(
            f"/api/widgets/{test_widget.id}?user_id={test_user.id}"
        )
        assert response.status_code == 204


# Data API Tests
class TestDataAPI:
    
    def test_seed_data(self, test_user):
        response = client.post(f"/api/data/orders/seed?user_id={test_user.id}")
        assert response.status_code == 200
        data = response.json()
        assert data["count"] > 0
    
    def test_get_orders(self, test_user):
        # Seed first
        client.post(f"/api/data/orders/seed?user_id={test_user.id}")
        
        response = client.get(f"/api/data/orders?user_id={test_user.id}")
        assert response.status_code == 200
        data = response.json()
        assert len(data) > 0
    
    def test_get_orders_summary(self, test_user):
        # Seed first
        client.post(f"/api/data/orders/seed?user_id={test_user.id}")
        
        response = client.get(f"/api/data/orders/summary?user_id={test_user.id}")
        assert response.status_code == 200
        data = response.json()
        assert "total_orders" in data
        assert "total_revenue" in data
    
    def test_get_orders_by_category(self, test_user):
        # Seed first
        client.post(f"/api/data/orders/seed?user_id={test_user.id}")
        
        response = client.get(f"/api/data/orders/by-category?user_id={test_user.id}")
        assert response.status_code == 200
        data = response.json()
        assert len(data) > 0


# Validation Tests
class TestValidation:
    
    def test_create_dashboard_missing_name(self, test_user):
        response = client.post(
            f"/api/dashboards?user_id={test_user.id}",
            json={"name": "", "description": "Test"}
        )
        assert response.status_code == 400
    
    def test_create_widget_missing_title(self, test_user, test_dashboard):
        response = client.post(
            f"/api/widgets?user_id={test_user.id}",
            json={
                "dashboard_id": test_dashboard.id,
                "widget_type": "bar",
                "title": ""
            }
        )
        assert response.status_code == 400


# Authorization Tests
class TestAuthorization:
    
    def test_access_other_user_dashboard(self, test_user, test_dashboard):
        other_user_id = test_user.id + 999
        response = client.get(
            f"/api/dashboards/{test_dashboard.id}?user_id={other_user_id}"
        )
        assert response.status_code == 404


# Health Check Tests
def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert "Dashboard Builder API" in response.json()["message"]


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
