from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.database import get_db
from app.utils.auth import get_current_user
from app.models.habit import Habit
from app.models.habit_completion import HabitCompletion
import datetime

stats_router = APIRouter()

@stats_router.get("/stats/summary")
def get_stats_summary(
    db: Session = Depends(get_db),
    current_user: "User" = Depends(get_current_user)
):
    """Returns aggregate counts and key metrics for the dashboard, including habit streaks."""
    # Total habits for the user
    total_habits = db.query(Habit).filter(Habit.user_id == current_user.id).count()

    today = datetime.date.today()

    # Habits completed today
    habits_completed_today = db.query(HabitCompletion).join(Habit).filter(
        Habit.user_id == current_user.id,
        HabitCompletion.completion_date == today
    ).count()

    # Current active streaks (example: habits with current_streak > 0)
    active_streaks = db.query(Habit).filter(
        Habit.user_id == current_user.id,
        Habit.current_streak > 0
    ).count()

    # Total completions ever
    total_completions = db.query(HabitCompletion).join(Habit).filter(
        Habit.user_id == current_user.id
    ).count()

    return {
        "total_habits": total_habits,
        "habits_completed_today": habits_completed_today,
        "active_streaks": active_streaks,
        "total_completions": total_completions
    }
