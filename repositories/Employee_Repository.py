class Employee_Repo:
    def __init__(self,database):
        self.database = database

    def register_employee(self,code, name, employeeaddress, mobilenumber, isactive, createdby):
        conn = self.database.get_connection()
        cursor = conn.cursor()
        cursor.execute("EXEC InsertingEmployeeRegistrationDetails ?,?,?,?,?,?", (code, name, employeeaddress, mobilenumber, isactive, createdby))
        conn.commit()
        cursor.close()
        conn.close()
        return True



