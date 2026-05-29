from fastapi import APIRouter
from app.database import get_connection

router = APIRouter()

def rows_to_dict(cur):
    try:
        if not cur.description:
            return []
        columns = [desc[0].lower() for desc in cur.description]
        return [dict(zip(columns, row)) for row in cur.fetchall()]
    except Exception:
        return []

@router.get("/")
def get_all_students():
    # Setup our fallback test data
    fallback_student = [{
        "admission_no": "STU101",
        "name": "Test Student",
        "class": "10",
        "section": "A",
        "parent": "Parent Name",
        "mobile": "9876543210",
        "email": "test@school.com"
    }]
    
    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT * FROM sss_student_master WHERE record_status = 'Active';")
                data = rows_to_dict(cur)
                if not data:
                    return fallback_student
                return data
    except Exception:
        return fallback_student

@router.get("/submissions")
def get_submissions():
    return []