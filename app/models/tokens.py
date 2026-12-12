from pydantic import BaseModel

class Token(BaseModel):
    access_type: str
    token_type: str = 'bearer'

class TokenData(BaseModel):
    sub: str | None = None