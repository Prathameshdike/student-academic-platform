from flask import Blueprint, request, jsonify
from app.services import academic_service as service
from database.db import db

api_bp = Blueprint("api", __name__)

@api_bp.route("/health")
def health():
    return jsonify({"status": "UP", "service": "Student Academic Platform"})

@api_bp.route("/courses")
def courses():
    return jsonify(db.courses)

@api_bp.route("/enroll", methods=["POST"])
def enroll():
    data = request.get_json(silent=True) or {}
    try:
        record = service.enroll(data.get("student_id"), data.get("course_id"))
        return jsonify(record), 201
    except ValueError as e:
        return jsonify({"error": str(e)}), 400

@api_bp.route("/grade", methods=["POST"])
def grade():
    data = request.get_json(silent=True) or {}
    try:
        record = service.assign_grade(data.get("student_id"), data.get("course_id"), data.get("grade"))
        return jsonify(record)
    except ValueError as e:
        return jsonify({"error": str(e)}), 400

@api_bp.route("/students/<student_id>/gpa")
def gpa(student_id):
    if student_id not in db.students:
        return jsonify({"error": "Student not found"}), 404
    return jsonify({"student_id": student_id, "gpa": service.gpa(student_id)})
