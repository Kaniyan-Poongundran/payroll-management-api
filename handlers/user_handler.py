from fastapi import APIRouter, Depends
from utils.jwt_utils import get_current_user

router = APIRouter(prefix="/users")

@router.get("/profile")
def get_profile(current_user=Depends(get_current_user)):
    return {
        "message": "Access granted",
        "user": current_user
    }
