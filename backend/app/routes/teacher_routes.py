from fastapi import APIRouter
from app.database import get_connection

router = APIRouter()

def rows_to_dict(cur):
    columns = [desc[0] for desc in cur.description]
    return [dict(zip(columns, row)) for row in cur.fetchall()]

@router.get("/")
def get_all_teachers():
    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT * FROM sss_teacher_master WHERE is_active = TRUE;")
                return rows_to_dict(cur)
    except Exception:
        return []