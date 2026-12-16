from datetime import datetime, timezone
from typing import TYPE_CHECKING
from uuid import UUID

from fastapi import Depends, Header, HTTPException, Request, status
from jose import JWTError, jwt
from pydantic import BaseModel

from petverse_api.config import get_settings
from petverse_api.models import User
from petverse_api.repositories import UserRepository

if TYPE_CHECKING:
    from sqlalchemy.ext.asyncio import AsyncSession


class TokenData(BaseModel):
    user_id: UUID
    username: str
    yunohost_uid: str | None = None


class AuthError(Exception):
    pass


async def get_current_user(
    authorization: str | None = Header(None),
    x_yunohost_user: str | None = Header(None, alias="X-Yunohost-User"),
    x_yunohost_uid: str | None = Header(None, alias="X-Yunohost-UID"),
) -> TokenData:
    settings = get_settings()

    if settings.yunohost_sso_enabled and x_yunohost_user and x_yunohost_uid:
        return TokenData(
            user_id=UUID(int=0),
            username=x_yunohost_user,
            yunohost_uid=x_yunohost_uid,
        )

    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Missing or invalid authorization header",
            headers={"WWW-Authenticate": "Bearer"},
        )

    token = authorization.split(" ")[1]
    try:
        payload = jwt.decode(token, settings.app_secret_key, algorithms=["HS256"])
        user_id = UUID(payload.get("sub"))
        username = payload.get("username")
        yunohost_uid = payload.get("yunohost_uid")
        if not user_id or not username:
            raise AuthError("Invalid token payload")
        return TokenData(user_id=user_id, username=username, yunohost_uid=yunohost_uid)
    except JWTError as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token",
            headers={"WWW-Authenticate": "Bearer"},
        ) from e


async def get_user_from_token(
    token_data: TokenData = Depends(get_current_user),
    session: "AsyncSession" = Depends(lambda: None),
) -> User:
    from petverse_api.database import get_session

    async with get_session() as db_session:
        user_repo = UserRepository(db_session)
        if token_data.yunohost_uid:
            user = await user_repo.get_by_yunohost_uid(token_data.yunohost_uid)
        else:
            user = await user_repo.get_by_id(token_data.user_id)

        if not user or not user.is_active:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User not found or inactive")

        if token_data.yunohost_uid and not user.yunohost_uid:
            user.yunohost_uid = token_data.yunohost_uid
            await db_session.flush()

        return user


def create_access_token(user: User, expires_delta: int = 3600) -> str:
    settings = get_settings()
    payload = {
        "sub": str(user.id),
        "username": user.username,
        "yunohost_uid": user.yunohost_uid,
        "exp": datetime.now(timezone.utc).timestamp() + expires_delta,
    }
    return jwt.encode(payload, settings.app_secret_key, algorithm="HS256")


async def authenticate_yunohost_user(
    username: str,
    password: str,
    session: "AsyncSession",
) -> User | None:
    settings = get_settings()
    if not settings.yunohost_ldap_uri or not settings.yunohost_ldap_bind_dn:
        return None

    try:
        import ldap3

        server = ldap3.Server(settings.yunohost_ldap_uri, get_info=ldap3.ALL)
        conn = ldap3.Connection(
            server,
            user=settings.yunohost_ldap_bind_dn,
            password=settings.yunohost_ldap_bind_password,
            auto_bind=True,
        )

        search_filter = f"(&(objectClass=inetOrgPerson)(uid={ldap3.utils.conv.escape_filter_chars(username)}))"
        conn.search(
            search_base=settings.yunohost_ldap_user_base,
            search_filter=search_filter,
            attributes=["uid", "cn", "mail", "userPassword"],
        )

        if not conn.entries:
            return None

        entry = conn.entries[0]
        stored_password = entry.userPassword.value if hasattr(entry, "userPassword") else None

        if stored_password and stored_password.startswith("{CRYPT}"):
            import crypt
            if not crypt.crypt(password, stored_password) == stored_password:
                return None
        elif password != stored_password:
            return None

        user_repo = UserRepository(session)
        yunohost_uid = str(entry.uid)
        user = await user_repo.get_or_create_from_sso(
            yunohost_uid=yunohost_uid,
            username=str(entry.uid),
            display_name=str(entry.cn) if hasattr(entry, "cn") else None,
            email=str(entry.mail) if hasattr(entry, "mail") else None,
        )
        return user

    except Exception:
        return None