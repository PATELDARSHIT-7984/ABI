from pydantic import BaseModel,Field

class UserLogin(BaseModel):
        username: str = Field(...,)
        password: str = Field(...,)