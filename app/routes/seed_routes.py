from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from datetime import date, timedelta

from app.database import get_db
from app.models.users import User
from app.models.habits import Habits
from app.models.habit_completions import HabitCompletion
from app.utils.auth import get_password_hash

seed_router = APIRouter()

@seed_router.post("/seed")
def seed(db: Session = Depends(get_db)):
    """Populate the database with realistic demo data.
    This endpoint is idempotent - existing records are skipped.
    """
    # ---------- Users ----------
    users_data = [
        {"username": "alexchen", "email": "alex.chen@example.com", "password": "Password123"},
        {"username": "mariagarcia", "email": "maria.garcia@example.com", "password": "Secure456"},
        {"username": "jameskim", "email": "james.kim@example.com", "password": "Strong789"},
        {"username": "liwang", "email": "li.wang@example.com", "password": "Pass1234"},
        {"username": "sarahlee", "email": "sarah.lee@example.com", "password": "MyPass2022"},
    ]
    user_ids: list[int] = []
    for u in users_data:
        existing = db.query(User).filter(User.email == u["email"]).first()
        if existing:
            user_ids.append(existing.id)
            continue
        hashed_pwd = get_password_hash(u["password"])  # type: ignore[arg-type]
        user_obj = User(username=u["username"], email=u["email"], password_hash=hashed_pwd)
        db.add(user_obj)
        try:
            db.commit()
            db.refresh(user_obj)
            user_ids.append(user_obj.id)
        except IntegrityError:
            db.rollback()
            continue

    # ---------- Habits ----------
    habits_data = [
        {"title": "Morning Jog", "description": "Jog for 30 minutes", "user_index": 0},
        {"title": "Read Book", "description": "Read 20 pages", "user_index": 1},
        {"title": "Meditation", "description": "10 minutes mindfulness", "user_index": 2},
        {"title": "Learn Guitar", "description": "Practice chords", "user_index": 3},
        {"title": "Write Journal", "description": "Reflect on the day", "user_index": 4},
    ]
    habit_ids: list[int] = []
    for h in habits_data:
        user_id = user_ids[h["user_index"]]
        existing = (
            db.query(Habits)
            .filter(Habits.name == h["title"], Habits.user_id == user_id)
            .first()
        )
        if existing:
            habit_ids.append(existing.id)
            continue
        habit_obj = Habits(user_id=user_id, name=h["title"])
        db.add(habit_obj)
        try:
            db.commit()
            db.refresh(habit_obj)
            habit_ids.append(habit_obj.id)
        except IntegrityError:
            db.rollback()
            continue

    # ---------- Habit Completions ----------
    completions_data = []
    for idx, habit_id in enumerate(habit_ids):
        # Two recent completions per habit
        completions_data.append({"habit_id": habit_id, "date": date.today() - timedelta(days=idx)})
        completions_data.append({"habit_id": habit_id, "date": date.today() - timedelta(days=idx + 1)})

    for comp in completions_data:
        existing = (
            db.query(HabitCompletion)
            .filter(HabitCompletion.habit_id == comp["habit_id"], HabitCompletion.date == comp["date"])
            .first()
        )
        if existing:
            continue
        comp_obj = HabitCompletion(habit_id=comp["habit_id"], date=comp["date"])
        db.add(comp_obj)
        try:
            db.commit()
        except IntegrityError:
            db.rollback()
            continue

    return {"detail": "Seed data inserted"}
