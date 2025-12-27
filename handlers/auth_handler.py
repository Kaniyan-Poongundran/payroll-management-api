from fastapi import APIRouter, HTTPException, Depends, status, Response
from utils.database import DB
from models.user_model import LoginRequest, RegisterRequest, ForgotPassword, ChangePassword
from services.auth_service import AuthService
from repositories.user_repository import UserRepository
from utils.jwt_utils import get_current_user

UserRepo = UserRepository(DB)
auth_service  = AuthService(UserRepo)
router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/login")
def login(request: LoginRequest):
    token, error = auth_service.login(request.username, request.password)

    if error:
        raise HTTPException(status_code=401, detail=error)

    return {
        "access_token": token,
        "token_type": "bearer"
    }

@router.post("/register")
def register(request: RegisterRequest):
    result  = auth_service.registeration(request.username, request.password, request.name, request.createdby, request.user_indentity)
    if result.get("status") == "success":
        return Response(status_code=status.HTTP_201_CREATED, content=result)
    else:
        return Response(status_code=status.HTTP_400_BAD_REQUEST, content=result)


@router.post("/logout")
def logout(current_user=Depends(get_current_user)):
    return {
            "message": "Logout successful. Please delete the token on client side."
        }

@router.post("/ForgotPassword")
def forgot_password(request: ForgotPassword):
    pass



@router.put("/change_password")
def change_password(request: ChangePassword,current_user=Depends(get_current_user)):
    username = current_user["username"]
    result = auth_service.change_password(username, request.old_password, request.new_password)
    if result.get("status") == "success":
        return Response(status_code=status.HTTP_201_CREATED, content=result)
    else:
        return Response(status_code=status.HTTP_400_BAD_REQUEST, content=result)
