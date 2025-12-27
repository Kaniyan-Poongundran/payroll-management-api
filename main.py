from fastapi import FastAPI
from handlers import auth_handler, user_handler, EmployeeRegistration_handler

app = FastAPI(title="Payroll API")

app.include_router(auth_handler.router)
app.include_router(user_handler.router)
app.include_router(EmployeeRegistration_handler.router)

