class Database:
    """In-memory store with sample data."""

    def __init__(self):
        self.reset()

    def reset(self):
        self.students = {"S101": {"name": "Asha Patil"}}
        self.faculty = {"F101": {"name": "Dr. Mehta"}}
        self.courses = {
            "C101": {"title": "DevOps", "credits": 4, "slot": "MON-9", "faculty_id": "F101"},
            "C102": {"title": "Cloud Computing", "credits": 4, "slot": "TUE-9", "faculty_id": "F101"},
            "C103": {"title": "Databases", "credits": 4, "slot": "MON-9", "faculty_id": "F101"},
        }
        self.enrollments = []  # each holds student_id, course_id, grade

db = Database()
