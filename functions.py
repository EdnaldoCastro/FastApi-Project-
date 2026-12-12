from datetime import UTC, datetime, timedelta

from jose import jwt, JWTError
from sqlalchemy import select

from models import Usuario
from security import ACCESS_TOKEN_EXPIRE_MINUTES, ALGORITHM, SECRET_KEY, bcrypt_context

from fastapi import status, HTTPException

from datetime import datetime, timedelta, UTC
from fastapi import HTTPException, status
from jose import JWTError, jwt

def get_token(
    id_user,
    token_type: str = "access",
    ACCESS_TIME: timedelta = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES),
):
    try:
        exp = datetime.now(UTC) + ACCESS_TIME
        dict_info = {"sub": str(id_user), "token_type": token_type, "exp": exp}
        jwt_encode = jwt.encode(dict_info, SECRET_KEY, algorithm=ALGORITHM)
        return jwt_encode
    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Erro interno ao gerar o token de autenticação",
        )

        
def verificar_email(email, session):
    filtrar = select(Usuario).where(Usuario.email == email)
    usuario = session.scalars(filtrar).first()
    if not usuario:
        return False
    return usuario

def login_def(email, senha, session):
    usuario = verificar_email(email, session)
    if not usuario or not bcrypt_context.verify(senha, usuario.senha):
        return False
    return usuario