from sqlalchemy.orm import DeclarativeBase

class Base(DeclarativeBase): pass

from app.models.products import Product
from app.models.users import User