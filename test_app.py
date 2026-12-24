
import os
import pytest

# Configure an isolated test database before importing Flask
os.environ["MONGO_URI"] = "mongodb://localhost:27017/test_student_db"

from app import app, mongo
from bson.objectid import ObjectId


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


def test_health_endpoint():
    """Verify the application health endpoint."""
    with app.test_client() as client:
        response = client.get("/health")

        assert response.status_code == 200
        assert response.get_json() == {"status": "healthy"}

def test_intentional_failure():
    assert False, "Intentional failure to demonstrate CI/CD quality gate"
