from fastapi import APIRouter

router = APIRouter()

@router.get("/profile/")
def get_headmaster_profile():
    return {
        "username": "headmaster",
        "role": "Headmaster",
        "name": "Welcome Headmaster"
    }