from fastapi import APIRouter, Depends, status, HTTPException
from fastapi.security.oauth2 import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.modules.auth import schemas, services
from app.modules.auth.dependencies import get_current_user
from app.modules.users import schemas as user_schemas
from app.modules.users import services as user_services
from app.modules.users.models import User

router = APIRouter(tags=["Authentication"], prefix="/auth")


@router.post(
    "/register",
    status_code=status.HTTP_201_CREATED,
    response_model=user_schemas.UserOut,
)
def create_user(user: user_schemas.UserCreate, db: Session = Depends(get_db)):
    existing_user = user_services.get_user_by_email(db=db, email=user.email)
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Email already registered"
        )
    return user_services.create_user(db=db, user=user)


@router.post("/login", response_model=schemas.Token)
def login(
    user_credentials: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db),
):
    user = services.authenticate_user(
        db=db, email=user_credentials.username, password=user_credentials.password
    )
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )

    access_token = services.create_access_token(data={"user_id": user.id})
    refresh_token = services.create_refresh_token(db=db, user_id=user.id)
    return {"access_token": access_token, "refresh_token": refresh_token, "token_type": "bearer"}


@router.post("/refresh", response_model=schemas.Token)
def refresh_token(payload: schemas.RefreshTokenRequest, db: Session = Depends(get_db)):
    db_token = services.verify_refresh_token(db=db, token=payload.refresh_token)
    if not db_token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired refresh token",
        )

    # Rotate: revoke old, issue new
    services.revoke_refresh_token(db=db, token=payload.refresh_token)
    access_token = services.create_access_token(data={"user_id": db_token.user_id})
    new_refresh_token = services.create_refresh_token(db=db, user_id=db_token.user_id)
    return {"access_token": access_token, "refresh_token": new_refresh_token, "token_type": "bearer"}


@router.post("/logout", status_code=status.HTTP_204_NO_CONTENT)
def logout(
    payload: schemas.RefreshTokenRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    services.revoke_refresh_token(db=db, token=payload.refresh_token)
