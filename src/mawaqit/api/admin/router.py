from fastapi import APIRouter, Depends, HTTPException, status, Form, Response, Request
from mawaqit.schemas.admin import AdminLogin, AdminUpdate, Token
from mawaqit.services.admin import AdminService
from mawaqit.api.deps import get_admin_service, get_current_admin
from mawaqit.models.admin import Admin
from mawaqit.config import settings

router = APIRouter(prefix="/admin", tags=["admin"])

COOKIE_NAME = "mawaqit_admin_token"
SESSION_COOKIE_NAME = "mawaqit_admin_session"
COOKIE_MAX_AGE = settings.access_token_expire_minutes * 60


def set_auth_cookie(response: Response, token: str) -> None:
    cookie_kwargs = dict(
        max_age=COOKIE_MAX_AGE,
        secure=settings.environment == "production",
        samesite="lax",
        path="/",
    )
    response.set_cookie(
        key=COOKIE_NAME,
        value=token,
        httponly=True,
        **cookie_kwargs,
    )
    response.set_cookie(
        key=SESSION_COOKIE_NAME,
        value="1",
        httponly=False,
        **cookie_kwargs,
    )


def clear_auth_cookie(response: Response) -> None:
    token_cookie_kwargs = dict(
        path="/",
        httponly=True,
        secure=settings.environment == "production",
        samesite="lax",
    )
    marker_cookie_kwargs = dict(
        path="/",
        httponly=False,
        secure=settings.environment == "production",
        samesite="lax",
    )
    response.delete_cookie(key=COOKIE_NAME, **token_cookie_kwargs)
    response.delete_cookie(key=SESSION_COOKIE_NAME, **marker_cookie_kwargs)


@router.post("/login", response_model=Token)
async def login(
    response: Response,
    username: str = Form(...),
    password: str = Form(...),
    service: AdminService = Depends(get_admin_service),
):
    admin = await service.repo.get_by_username(username)
    if not admin or not service.verify_password(password, admin.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token = service.create_token(admin.username)
    set_auth_cookie(response, access_token)
    return {"access_token": access_token, "token_type": "bearer"}


@router.post("/logout")
async def logout(response: Response):
    clear_auth_cookie(response)
    return {"message": "Logged out successfully"}


@router.patch("/me")
async def update_me(
    update: AdminUpdate,
    current: Admin = Depends(get_current_admin),
    service: AdminService = Depends(get_admin_service),
):
    if update.username:
        existing = await service.repo.get_by_username(update.username)
        if existing and existing.username != current.username:
            raise HTTPException(status_code=400, detail="Username already taken")
        current.username = update.username
    if update.password:
        current.password_hash = service.hash_password(update.password)
    await service.repo.session.commit()
    await service.repo.session.refresh(current)
    return {"message": "Updated successfully", "username": current.username}
