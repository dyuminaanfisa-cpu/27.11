from sqlalchemy import Column, Integer, String, Float, Boolean
from pydantic import BaseModel, Field
from app.models import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    username = Column(String(64), unique= True, nullable=False)
    full_name = Column(String(128), nullable=True)
    hashed_password = Column(String(255), nullable=True)
    is_active = Column(Boolean, default=True, nullable=False)
    is_superuser = Column(Boolean, default=False, nullable=False)

class UserBase(BaseModel):
    username: str = Field(min_length=2, max_length=64)
    is_active: bool = True
    is_superuser: bool = False  
    full_name: str | None = Field(default=None, max_length=128)

class UserRegister(BaseModel):
    username: str = Field(min_length=2, max_length=64)
    full_name: str | None = Field(default=None, max_length=128)
    password: str = Field(min_length=8, max_length=64)
# модель для создания нового пользователя (только для админа)
class UserCreate(UserBase):
    password: str = Field(min_length=8, max_length=64)

class UserUpdate(BaseModel):
    username: str | None = Field(default=None, min_length=2, max_length=64)
    password: str | None = Field(default=None, min_length=8, max_length=64)
    full_name: str | None = Field(default=None, max_length=128)

class UserOut(UserBase):
    id: int
    model_config = {"from_attributes": True}