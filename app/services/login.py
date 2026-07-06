from fastapi import HTTPException, status
from app.schemas.login import UserLogin

class LoginService:
        
        def login(self, user_login: UserLogin):
                if user_login.username != "admin" or user_login.password != "password":
                        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid username or password")
                return {"message": "Login successful"}