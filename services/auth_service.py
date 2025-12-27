from utils.jwt_utils import create_access_token,password_hash,verify_password

class AuthService:
    def __init__(self,user_repository):
        self.user_repository = user_repository

    def login(self,username,password):
        if not username or not password:
            return {
                "status": "failed",
                "message": "Username, password are required"
            }
        user = self.user_repository.get_user_by_username(username)
        if user is None:
            return {
                "status": "failed",
                "message": "User not found"
            }
        if not verify_password(password,user["Password"]):
            return None, {
                "status": "failed",
                "message": "Password is incorrect"
            }
        token = create_access_token({
            "username": user["UserName"],
            "user_id": user["Id"]
        })
        return token, None


    def registeration(self,username,password,name,createdby):
        if not username or not password or not name or not createdby:
            return "Enter the username and password and name and createdby"
        if self.user_repository.get_user_by_username(username):
            return {"status": "failed", "message": "Username already exists"}
        hashed_password = password_hash(password)
        registration = self.user_repository.user_registration(username,hashed_password,name,createdby)
        if registration:
            return {"status": "success", "message": "User successfully registered"}
        else:
            return {"status": "failed", "message": "All fields are required"}


    # def forgot_password(self,username,password):
    #     if not username or not password:
    #         return "Enter the username and password"
    #     user = self.user_repository.get_user_by_username(username)
    #     if user is None:
    #         return "User not found"
    #     user = self.user_repository.get_user_by_username(password)


    def change_password(self,username, old_password, new_password):
        if not username or not old_password or not new_password:
            return {
                "status": "failed",
                "message": "Username, old password and new password are required"
            }
        user = self.user_repository.get_user_by_username(username)
        if user is None:
            return {
                "status": "failed",
                "message": "User not found"
            }
        if not verify_password(old_password, user["Password"]):
            return {
                "status": "failed",
                "message": "Old password is incorrect"
            }
        hashed_password = password_hash(new_password)
        updated = self.user_repository.updating_password(username, hashed_password)
        if updated:
            return {"status": "success", "message": "Password successfully changed"}
        else:
            return {"status": "failed", "message": "Password not match"}





