class Employee_registration:
    def __init__(self, employee_repository):
        self.employee_repository = employee_repository

    def register(self, code, name, employeeaddress, mobilenumber, isactive, createdby):
        if not code or not name or not employeeaddress or not mobilenumber or not isactive or not createdby:
            return {
                "status": "Failed",
                "message": "Please fill all required fields."
            }
        registration = self.employee_repository.register_employee(code, name, employeeaddress, mobilenumber, isactive, createdby)
        if registration:
            return {
                "status": "success",
                "message": "Employee Registration Successful."
            }
        else:
            return {
                "status": "Failed",
                "message": "Employee Registration Failed."
            }