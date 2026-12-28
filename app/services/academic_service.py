# Business rules: enrollment, credit limit and GPA
from database.db import db

MAX_CREDITS = 18
GRADE_POINTS = {"O": 10, "A+": 9, "A": 8, "B+": 7, "B": 6, "C": 5, "P": 4, "F": 0}

def _enrollments(student_id):
    return [e for e in db.enrollments if e["student_id"] == student_id]

def total_credits(student_id):
    return sum(db.courses[e["course_id"]]["credits"] for e in _enrollments(student_id))

def enroll(student_id, course_id):
    if student_id not in db.students:
        raise ValueError("Student not found")
    if course_id not in db.courses:
        raise ValueError("Course not found")
    course = db.courses[course_id]
    for e in _enrollments(student_id):
        if e["course_id"] == course_id:
            raise ValueError("Already enrolled")
        if db.courses[e["course_id"]]["slot"] == course["slot"]:
            raise ValueError("Timetable conflict")
    if total_credits(student_id) + course["credits"] > MAX_CREDITS:
        raise ValueError("Credit limit exceeded")
    record = {"student_id": student_id, "course_id": course_id, "grade": None}
    db.enrollments.append(record)
    return record

def assign_grade(student_id, course_id, grade):
    if grade not in GRADE_POINTS:
        raise ValueError("Invalid grade")
    for e in _enrollments(student_id):
        if e["course_id"] == course_id:
            e["grade"] = grade
            return e
    raise ValueError("Enrollment not found")

def gpa(student_id):
    graded = [e for e in _enrollments(student_id) if e["grade"]]
    credits = sum(db.courses[e["course_id"]]["credits"] for e in graded)
    if credits == 0:
        return 0.0
    points = sum(GRADE_POINTS[e["grade"]] * db.courses[e["course_id"]]["credits"] for e in graded)
    return round(points / credits, 2)
