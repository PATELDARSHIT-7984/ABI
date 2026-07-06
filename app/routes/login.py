from app.services.login import LoginService
from app.schemas.login import UserLogin
from fastapi  import APIRouter, Depends

router = APIRouter()

@router.post("/login")
def login(user_login: UserLogin):
        login_service = LoginService()
        return login_service.login(user_login)