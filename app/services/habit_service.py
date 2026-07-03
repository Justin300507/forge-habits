from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.models.habit import Habit, HabitCompletion
from app.schemas.habit import HabitCreate, HabitUpdate
from datetime import date

def create_user_habit(db: Session, habit_in: HabitCreate, user_id: int) -> Habit:
    db_habit = Habit(
        user_id=user_id,
        name=habit_in.name,
        created_at=date.today(),
        current_streak=0,
        last_completed_date=None
    )
    db.add(db_habit)
    db.commit()
    db.refresh(db_habit)
    return db_habit

def get_user_habits(db: Session, user_id: int, search: Optional[str] = None, limit: int = 50, offset: int = 0) -> List[Habit]:
    query = db.query(Habit).filter(Habit.user_id == user_id)
    if search:
        query = query.filter(Habit.name.ilike(f"%{search}%"))
    return query.offset(offset).limit(limit).all()

def get_user_habit_by_id(db: Session, user_id: int, habit_id: int) -> Optional[Habit]:
    return db.query(Habit).filter(Habit.id == habit_id, Habit.user_id == user_id).first()

def update_habit(db: Session, db_habit: Habit, habit_in: HabitUpdate) -> Habit:
    for field, value in habit_in.model_dump(exclude_unset=True).items():
        setattr(db_habit, field, value)
    db.add(db_habit)
    db.commit()
    db.refresh(db_habit)
    return db_habit

def delete_habit(db: Session, db_habit: Habit):
    db.delete(db_habit)
    db.commit()

def get_habit_completions(db: Session, habit_id: int, limit: int = 50, offset: int = 0) -> List[HabitCompletion]:
    return db.query(HabitCompletion).filter(HabitCompletion.habit_id == habit_id).order_by(HabitCompletion.completion_date.desc()).offset(offset).limit(limit).all()

def get_completions_for_habit_in_range(db: Session, habit_id: int, start_date: date, end_date: date) -> List[HabitCompletion]:
    return db.query(HabitCompletion).filter(
        HabitCompletion.habit_id == habit_id,
        HabitCompletion.completion_date >= start_date,
        HabitCompletion.completion_date <= end_date
    ).all()
