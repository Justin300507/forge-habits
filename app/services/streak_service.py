from sqlalchemy.orm import Session
from app.models.habit import Habit, HabitCompletion
from datetime import date, timedelta

def mark_habit_complete(db: Session, habit: Habit) -> Habit:
    today = date.today()

    # Check if already completed today
    existing_completion = db.query(HabitCompletion).filter(
        HabitCompletion.habit_id == habit.id,
        HabitCompletion.completion_date == today
    ).first()

    if existing_completion:
        # Habit already marked complete for today, no change to streak
        return habit

    # Add new completion record
    new_completion = HabitCompletion(habit_id=habit.id, completion_date=today)
    db.add(new_completion)

    # Update streak logic
    if habit.last_completed_date is None:
        # First completion ever
        habit.current_streak = 1
    elif habit.last_completed_date == today - timedelta(days=1):
        # Completed yesterday, continue streak
        habit.current_streak += 1
    elif habit.last_completed_date < today - timedelta(days=1):
        # Missed a day, reset streak
        habit.current_streak = 1
    # If last_completed_date == today, it's handled by existing_completion check above

    habit.last_completed_date = today
    db.add(habit)
    db.commit()
    db.refresh(habit)
    return habit
