from fastapi import APIRouter
from app.database import get_connection

router = APIRouter()

def rows_to_dict(cur):
    columns = [desc[0] for desc in cur.description]
    return [dict(zip(columns, row)) for row in cur.fetchall()]

@router.get("/dashboard-summary")
def dashboard_summary():
    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute("""
                    SELECT 
                        (SELECT COUNT(*) FROM sss_student_master WHERE record_status = 'Active') AS total_students,
                        (SELECT COUNT(*) FROM sss_teacher_master WHERE is_active = TRUE) AS total_teachers,
                        (SELECT COUNT(*) FROM sss_class_master WHERE record_status = 'Active') AS total_classes,
                        0 AS average_marks,
                        0 AS pass_percentage,
                        0 AS attendance_percentage;
                """)
                return rows_to_dict(cur)
    except Exception:
        return [{
            "total_students": 0, 
            "total_teachers": 0, 
            "total_classes": 0,
            "average_marks": 0, 
            "pass_percentage": 0, 
            "attendance_percentage": 0
        }]

@router.get("/performance-chart")
def performance_chart():
    return []

@router.get("/pass-fail-chart")
def pass_fail_chart():
    return [
        {"name": "Pass", "value": 0},
        {"name": "Fail", "value": 0}
    ]

@router.get("/notices")
def get_notices():
    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT * FROM sss_notice_board ORDER BY notice_id DESC;")
                return rows_to_dict(cur)
    except Exception:
        return []

@router.get("/functions")
def get_functions():
    return []

@router.get("/tours")
def get_tours():
    return []

@router.get("/class-teachers")
def get_class_teachers():
    return []

@router.get("/progress")
def get_progress():
    return []