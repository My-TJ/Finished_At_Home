from datetime import datetime, timezone

from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm
from pymongo.database import Database
from pymongo.errors import DuplicateKeyError

from .. import schemas
from ..core import security
from ..database.connection import get_db, new_id, now

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", status_code=201)
def register(data: schemas.RegisterIn, db: Database = Depends(get_db)):
    user = {
        "_id": new_id(),
        "name": data.name,
        "email": data.email.lower(),
        "password_hash": security.hasher.hash(data.password),
        "created_at": now(),
    }
    try:
        db.users.insert_one(user)
    except DuplicateKeyError:
        raise security.fail(409, "EMAIL_TAKEN", "This email is already registered.")
    return security.token_pair(user["_id"])


@router.post("/login")
def login(form: OAuth2PasswordRequestForm = Depends(), db: Database = Depends(get_db)):
    user = db.users.find_one({"email": form.username.lower()})
    if user is None or not security.hasher.verify(form.password, user["password_hash"]):
        raise security.fail(401, "BAD_CREDENTIALS", "Wrong email or password.")
    return security.token_pair(user["_id"])


@router.post("/refresh")
def refresh(data: schemas.RefreshIn, db: Database = Depends(get_db)):
    claims = security.read_token(data.refresh_token, "refresh")
    if db.revoked_tokens.find_one({"_id": claims["jti"]}):
        raise security.fail(401, "INVALID_TOKEN", "Please log in again.")
    user = db.users.find_one({"_id": claims["sub"]})
    if user is None or user["password_hash"] == "deleted":
        raise security.fail(401, "INVALID_TOKEN", "Please log in again.")
    return security.token_pair(user["_id"])


@router.delete("/me", status_code=204)
def delete_account(user: dict = Depends(security.current_user), db: Database = Depends(get_db)):
    """Erase personal data but keep the family's history readable."""
    db.members.delete_many({"user_id": user["_id"]})
    db.users.update_one(
        {"_id": user["_id"]},
        {
            "$set": {
                "name": "Former member",
                "email": f"deleted-{user['_id']}@example.invalid",
                "password_hash": "deleted",
            }
        },
    )


@router.get("/me")
def me(user: dict = Depends(security.current_user)):
    return {
        "id": user["_id"],
        "name": user["name"],
        "email": user["email"],
        "created_at": user["created_at"].isoformat(),
    }


@router.post("/logout", status_code=204)
def logout(data: schemas.RefreshIn, db: Database = Depends(get_db)):
    """Block this refresh token so it can never buy a new access token."""
    claims = security.read_token(data.refresh_token, "refresh")
    expires_at = datetime.fromtimestamp(claims["exp"], timezone.utc)
    # upsert: logging out twice is harmless.
    db.revoked_tokens.update_one(
        {"_id": claims["jti"]},
        {"$set": {"expires_at": expires_at}},
        upsert=True,
    )
