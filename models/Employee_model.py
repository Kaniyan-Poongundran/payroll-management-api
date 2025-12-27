from pydantic import BaseModel

class Employee(BaseModel):
    code : str
    Name : str
    EmployeeAddress : str
    MobileNumber : str
    IsActive :int
    CreatedBy : int
