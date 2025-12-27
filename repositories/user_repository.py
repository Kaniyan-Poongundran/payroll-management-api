
class UserRepository:
    def __init__(self,database):
        self.database = database
    def get_user_by_username(self,username):
        conn = self.database.get_connection()
        cursor = conn.cursor()
        cursor.execute("select * from Users where username = ?",(username,))
        row = cursor.fetchone()
        if row is None:
            cursor.close()
            conn.close()
            return None
        columns = [col[0] for col in cursor.description]
        user = dict(zip(columns, row))

        cursor.close()
        conn.close()

        return user

    def user_registration(self,username,password,name,createdby):
        conn = self.database.get_connection()
        cursor = conn.cursor()
        cursor.execute("EXEC InsertingUsers ?,?,?,?", (username,password,name,createdby))
        conn.commit()
        cursor.close()
        conn.close()
        return True

    def update_user(self,user_id,username,password,name,createdby,modifiedby,isactive):
        conn = self.database.get_connection()
        cursor = conn.cursor()
        cursor.execute("EXEC UpdateUsers ?,?,?,?,?,?,?",(user_id,username,password,name,createdby,modifiedby,isactive))
        conn.commit()
        cursor.close()
        conn.close()
        return True

    def delete_user(self,user_id):
        conn = self.database.get_connection()
        cursor = conn.cursor()
        cursor.execute("EXEC DeleteUsers ?",(user_id,))
        conn.commit()
        cursor.close()
        conn.close()
        return True

    def updating_general_code(self,user_id,codetype,code,name,isactive,modifiedby,):
        conn = self.database.get_connection()
        cursor = conn.cursor()
        cursor.execute("EXEC UpdatingGeneralCode ?,?,?,?,?,?",(user_id,codetype,code,name,isactive,modifiedby))
        conn.commit()
        cursor.close()
        conn.close()
        return True

    def update_employee_salary(self,employee_id,basicsalary,hra,ta,splallowance,bonus,modifiedby):
        conn = self.database.get_connection()
        cursor = conn.cursor()
        cursor.execute("EXEC UpdateEmployeeSalaryDetails ?,?,?,?,?,?,?" , (employee_id,basicsalary,hra,ta,splallowance,bonus,modifiedby,))
        conn.commit()
        cursor.close()
        conn.close()
        return True

    def updating_password(self,username, new_password):
        conn = self.database.get_connection()
        cursor = conn.cursor()
        cursor.execute("UPDATE Users SET Password = ? Where UserName = ?",(new_password, username))
        conn.commit()
        cursor.close()
        conn.close()
        return True
