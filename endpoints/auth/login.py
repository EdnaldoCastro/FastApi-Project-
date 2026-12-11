from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from dependencies import get_session
from functions import get_token, login_def
from schemas import LoginSchema

router = APIRouter()


@router.post('/login')
def login(loginschema: LoginSchema, session: Session = Depends(get_session)):
    user = login_def(loginschema.email, loginschema.senha, session)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Acesso inválido ou credenciais inválidas!')


    acces_token = get_token(user.id)

    return {
        "access_token": acces_token,
        "token_type":'Bearer',
        'user_name':user.nome,
        'user_email':user.email
    }
