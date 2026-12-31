import hashlib
import secrets
from datetime import timedelta

import jwt
from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from pwdlib import PasswordHash
from pymongo.database import Database

from ..database.connection import get_db, new_id, now
from .config import settings

hasher = PasswordHash.recommended()  # Argon2id
bearer = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")


def fail(status: int, code: str, message: str) -> HTTPException:
    return HTTPException(status, {"code": code, "message": message})


def make_token(user_id: str, kind: str, life: timedelta) -> str:
    claims = {"sub": user_id, "kind": kind, "jti": new_id(), "exp": now() + life}
    return jwt.encode(claims, settings.secret_key, algorithm="HS256")


def token_pair(user_id: str) -> dict:
    return {
        "access_token": make_token(user_id, "access", timedelta(minutes=settings.access_minutes)),
        "refresh_token": make_token(user_id, "refresh", timedelta(days=settings.refresh_days)),
        "token_type": "bearer",
    }


def read_token(token: str, kind: str) -> dict:
    try:
        claims = jwt.decode(
            token,
            settings.secret_key,
            algorithms=["HS256"],
            options={"require": ["sub", "jti", "exp"]},
        )
    except jwt.InvalidTokenError:
        raise fail(401, "INVALID_TOKEN", "Please log in again.")
    if claims.get("kind") != kind:
        raise fail(401, "INVALID_TOKEN", "Please log in again.")
    return claims


def current_user(token: str = Depends(bearer), db: Database = Depends(get_db)) -> dict:
    user = db.users.find_one({"_id": read_token(token, "access")["sub"]})
    if user is None or user["password_hash"] == "deleted":
        raise fail(401, "INVALID_TOKEN", "Please log in again.")
    return user


def require_member(db: Database, user: dict, household_id: str, parent: bool = False) -> dict:
    """The single gate every household endpoint goes through."""
    member = db.members.find_one({"user_id": user["_id"], "household_id": household_id})
    if member is None:
        raise fail(403, "HOUSEHOLD_ACCESS_DENIED", "You are not a member of this household.")
    if parent and member["role"] != "parent":
        raise fail(403, "PARENT_ONLY", "Only a parent can do this.")
    return member


ALPHABET = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"  # no 0/O or 1/I


def new_invite_code() -> str:
    return "".join(secrets.choice(ALPHABET) for _ in range(8))


def hash_code(code: str) -> str:
    return hashlib.sha256(code.strip().upper().encode()).hexdigest()
