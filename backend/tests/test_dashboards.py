"""
Test file for dashboard CRUD API endpoints
Run with: python -m pytest tests/test_dashboards.py -v
"""
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.database import Base, get_db
from main import app
from app.models import User

# Create test database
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


@pytest.fixture
def test_user(db=None):
    """Create a test user"""
    db = TestingSessionLocal()
    user = User(
        username="testuser",
        email="test@example.com",
        password_hash="hashed_password"
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    db.close()
    return user


def test_create_dashboard(test_user):
    """Test creating a new dashboard"""
    response = client.post(
        f"/api/dashboards?user_id={test_user.id}",
        json={
            "name": "Test Dashboard",
            "description": "A test dashboard"
        }
    )
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Test Dashboard"
    assert data["user_id"] == test_user.id


def test_get_dashboards(test_user):
    """Test getting all dashboards for a user"""
    # Create a dashboard first
    client.post(
        f"/api/dashboards?user_id={test_user.id}",
        json={"name": "Dashboard 1", "description": "First"}
    )
    client.post(
        f"/api/dashboards?user_id={test_user.id}",
        json={"name": "Dashboard 2", "description": "Second"}
    )
    
    # Get dashboards
    response = client.get(f"/api/dashboards?user_id={test_user.id}")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2


def test_update_dashboard(test_user):
    """Test updating a dashboard"""
    # Create a dashboard
    create_response = client.post(
        f"/api/dashboards?user_id={test_user.id}",
        json={"name": "Original Name", "description": "Original"}
    )
    dashboard_id = create_response.json()["id"]
    
    # Update it
    response = client.put(
        f"/api/dashboards/{dashboard_id}?user_id={test_user.id}",
        json={"name": "Updated Name"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Updated Name"


def test_delete_dashboard(test_user):
    """Test deleting a dashboard"""
    # Create a dashboard
    create_response = client.post(
        f"/api/dashboards?user_id={test_user.id}",
        json={"name": "To Delete", "description": ""}
    )
    dashboard_id = create_response.json()["id"]
    
    # Delete it
    response = client.delete(
        f"/api/dashboards/{dashboard_id}?user_id={test_user.id}"
    )
    assert response.status_code == 204
    
    # Verify it's deleted
    response = client.get(
        f"/api/dashboards/{dashboard_id}?user_id={test_user.id}"
    )
    assert response.status_code == 404


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
