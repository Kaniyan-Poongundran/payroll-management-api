from fastapi import APIRouter,status
from starlette.responses import JSONResponse
from models.Employee_model import Employee
from services.EmployeeRegistration_serverice import Employee_registration
from utils.database import DB
from repositories.Employee_Repository import Employee_Repo

EmployeeRepo = Employee_Repo(DB)
EmployeeRegistration = Employee_registration(EmployeeRepo)

router = APIRouter(tags=["Employee Registration"])

@router.post("/employee-registration")
def employee_registration(request: Employee):
    result = EmployeeRegistration.register(
        request.code,
        request.Name,
        request.EmployeeAddress,
        request.MobileNumber,
        request.IsActive,
        request.CreatedBy
    )

    if result.get("status") == "success":
        return JSONResponse(
            status_code=status.HTTP_201_CREATED,
            content=result
        )
    else:
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content=result
        )
# @router.post("/employee-registration")
# def employee_registration(request: Employee):