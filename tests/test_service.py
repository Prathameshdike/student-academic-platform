import pytest
from database.db import db
from app.services import academic_service as service

@pytest.fixture(autouse=True)
def fresh_db():
    db.reset()

def add_course(course_id, credits):
    db.courses[course_id] = {"title": course_id, "credits": credits, "slot": course_id, "faculty_id": "F101"}

def test_gpa_calculation():
    service.enroll("S101", "C101")
    service.enroll("S101", "C102")
    service.assign_grade("S101", "C101", "A")
    service.assign_grade("S101", "C102", "O")
    assert service.gpa("S101") == 9.0

def test_gpa_without_grades():
    assert service.gpa("S101") == 0.0

def test_timetable_conflict():
    service.enroll("S101", "C101")
    with pytest.raises(ValueError, match="conflict"):
        service.enroll("S101", "C103")

def test_duplicate_enrollment():
    service.enroll("S101", "C101")
    with pytest.raises(ValueError, match="Already"):
        service.enroll("S101", "C101")

def test_credit_limit():
    for course_id in ["X1", "X2", "X3", "X4", "X5"]:
        add_course(course_id, 4)
    add_course("X6", 2)
    for course_id in ["X1", "X2", "X3", "X4"]:
        service.enroll("S101", course_id)
    with pytest.raises(ValueError, match="Credit limit"):
        service.enroll("S101", "X5")
    service.enroll("S101", "X6")
    assert service.total_credits("S101") == 18
