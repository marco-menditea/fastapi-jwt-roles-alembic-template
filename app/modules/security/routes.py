from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordRequestForm

from app.core.database import get_db
from app.modules.security import models, schemas, service

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/register")
def register(user: schemas.UserCreate, db: Session = Depends(get_db)):
    hashed = service.hash_password(user.password)

    u = models.Usuario(
        nombre=user.nombre,
        email=user.email,
        password_hash=hashed
    )

    db.add(u)
    db.commit()
    db.refresh(u)

    return {"id": u.id_usuario, "email": u.email}


@router.post("/login", response_model=schemas.TokenResponse)
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    # OAuth2 usa "username", nosotros lo mapeamos al email
    user = db.query(models.Usuario).filter(
        models.Usuario.email == form_data.username
    ).first()

    if not user or not service.verify_password(form_data.password, user.password_hash):
        raise HTTPException(status_code=401, detail="Credenciales inválidas")

    token = service.create_access_token({"sub": str(user.id_usuario)})

    return {
        "access_token": token,
        "token_type": "bearer"
    }

