from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import Optional

from app.database import get_db
from app.schemas.user import UserUpdate, UserResponse
from app.utils.auth import get_current_user

user_router = APIRouter()

@user_router.get("/users/me", response_model=UserResponse)
def read_users_me(
    current_user: "User" = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Retrieves the currently authenticated user's profile."""
    # The current_user object already contains the user's data
    # We just need to ensure it's returned in the UserResponse format
    return current_user

@user_router.put("/users/me", response_model=UserResponse)
def update_users_me(
    user_in: UserUpdate,
    current_user: "User" = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Updates the currently authenticated user's profile."""
    from app.models.user import User # Lazy import

    user = db.query(User).filter(User.id == current_user.id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    update_data = user_in.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(user, key, value)

    db.add(user)
    db.commit()
    db.refresh(user)
    return user
