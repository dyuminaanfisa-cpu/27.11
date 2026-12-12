from fastapi.security import OAuth2PasswordRequestForm
from fastapi import APIRouter, Depends, HTTPException
from datetime import timedelta

from app.core.security import ACCESS_TOKEN_EXPIRE_MINUTES, create_access_token
from app.api.deps import SessionDep
from app.models.tokens import Token
from app.repositories.users import authenticate
from loguru import logger

router = APIRouter(tags=["login"])

@router.post("/login/access-token")
async def login_access_token(
    session: SessionDep,
    form_data: OAuth2PasswordRequestForm = Depends()) -> Token:
    user = await authenticate(
        session=session,
        username=form_data.username,
        password=form_data.password
    )
    if not user:
        logger.warning(f"Неудачная попытка входа: username={form_data.username}")

        raise HTTPException(
            status_code=401,
            detail="",
            headers={"WWW-Authenticate": "Bearer"}
        )
    elif not user.is_active:
        logger.warning(f"Неактивный пользователь попытался войти в систему: username={user.username}")

        raise HTTPException(status_code=400, detail='Неактивный пользователь')
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.username},
        expires_delta=access_token_expires
    )
    logger.info(f"Пользователь успешно вошёл с систему: username={user.username}")
    return Token(access_token=access_token, token_type="bearer")

