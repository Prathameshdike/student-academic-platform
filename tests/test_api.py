import pytest
from app import create_app
from database.db import db

@pytest.fixture
def client():
    db.reset()
    return create_app().test_client()

def test_health(client):
    assert client.get("/api/health").get_json()["status"] == "UP"

def test_enroll(client):
    response = client.post("/api/enroll", json={"student_id": "S101", "course_id": "C101"})
    assert response.status_code == 201

def test_unknown_student_gpa(client):
    assert client.get("/api/students/S999/gpa").status_code == 404
