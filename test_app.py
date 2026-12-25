
import os
import pytest

# Configure an isolated test database before importing Flask
os.environ["MONGO_URI"] = "mongodb://localhost:27017/test_student_db"

from app import app, mongo
from bson.objectid import ObjectId
from pymongo.errors import ConnectionFailure


@pytest.fixture
def client():
    """Configure the Flask test client and test database."""
    app.config["TESTING"] = True
    client = app.test_client()

    # Safety check: never modify the production database
    assert mongo.db.name == "test_student_db"

    # Setup: clear and create test data
    with app.app_context():
        mongo.db.students.delete_many({})
        mongo.db.students.insert_one({
            "_id": ObjectId("66fddff25f4b5f6a0a123456"),
            "name": "Test Student",
            "email": "test@student.com",
            "course": "Flask"
        })

    yield client

    # Teardown: remove the test database
    with app.app_context():
        mongo.cx.drop_database("test_student_db")


# ==========================================
# Positive test cases
# ==========================================

def test_home_page(client):
    """Test if the home page loads correctly."""
    response = client.get("/")
    assert response.status_code == 200
    assert b"Test Student" in response.data


def test_add_student(client):
    """Test adding a new student."""
    data = {
        "name": "New User",
        "email": "new@user.com",
        "course": "Python"
    }

    response = client.post(
        "/add",
        data=data,
        follow_redirects=True
    )

    assert response.status_code == 200
    assert b"New User" in response.data


def test_update_student(client):
    """Test updating an existing student."""
    student_id = "66fddff25f4b5f6a0a123456"

    data = {
        "name": "Updated Name",
        "email": "updated@student.com",
        "course": "Updated Course"
    }

    response = client.post(
        f"/update/{student_id}",
        data=data,
        follow_redirects=True
    )

    assert response.status_code == 200
    assert b"Updated Name" in response.data


def test_delete_student(client):
    """Test deleting a student."""
    with app.app_context():
        student_id = mongo.db.students.insert_one({
            "name": "Temp User",
            "email": "temp@user.com",
            "course": "Temp Course"
        }).inserted_id

    response = client.get(
        f"/delete/{student_id}",
        follow_redirects=True
    )

    assert response.status_code == 200
    assert b"Temp User" not in response.data


# ==========================================
# Health check test cases
# ==========================================

def test_health_endpoint():
    """Verify health when MongoDB is connected."""

    with app.test_client() as client:
        response = client.get("/health")

        assert response.status_code == 200
        assert response.get_json() == {
            "status": "healthy",
            "database": "connected"
        }


def test_health_endpoint_database_failure(monkeypatch):
    """Verify health when MongoDB is unavailable."""

    # Simulate MongoDB connection failure
    def mock_command(*args, **kwargs):
        raise ConnectionFailure("Simulated MongoDB failure")

    monkeypatch.setattr(
        type(mongo.cx.admin),
        "command",
        mock_command
    )

    with app.test_client() as client:
        response = client.get("/health")

        assert response.status_code == 503
        assert response.get_json() == {
            "status": "unhealthy",
            "database": "disconnected"
        }


# ==========================================
# Negative test cases
# ==========================================

def test_add_student_missing_fields(client):
    """Reject incomplete student details."""
    response = client.post("/add", data={
        "name": "Incomplete Student"
    })

    assert response.status_code == 400
    assert mongo.db.students.count_documents({}) == 1


def test_add_student_empty_fields(client):
    """Reject empty student details."""
    response = client.post("/add", data={
        "name": "",
        "email": "",
        "course": ""
    })

    assert response.status_code == 400
    assert mongo.db.students.count_documents({}) == 1


def test_update_invalid_student_id(client):
    """Reject an invalid MongoDB ObjectId."""
    response = client.get("/update/invalid-id")

    assert response.status_code == 400


def test_update_nonexistent_student(client):
    """Return 404 for a student that does not exist."""
    response = client.get("/update/000000000000000000000000")

    assert response.status_code == 404


def test_update_missing_fields(client):
    """Reject incomplete student updates."""
    response = client.post(
        "/update/66fddff25f4b5f6a0a123456",
        data={"name": "Changed Name"}
    )

    assert response.status_code == 400

    student = mongo.db.students.find_one({
        "_id": ObjectId("66fddff25f4b5f6a0a123456")
    })

    assert student["name"] == "Test Student"


def test_delete_invalid_student_id(client):
    """Reject deletion using an invalid ID."""
    response = client.get("/delete/invalid-id")

    assert response.status_code == 400
    assert mongo.db.students.count_documents({}) == 1


def test_delete_nonexistent_student(client):
    """Return 404 when deleting a nonexistent student."""
    response = client.get("/delete/000000000000000000000000")

    assert response.status_code == 404


def test_invalid_route(client):
    """Return 404 for an unknown application route."""
    response = client.get("/invalid-page")

    assert response.status_code == 404
