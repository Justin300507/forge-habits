from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status, Query, Path
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.habit import HabitCreate, HabitUpdate, HabitResponse, HabitCompletionResponse, WeeklyReportResponse
from app.services import habit_service, streak_service
from app.utils.auth import get_current_user
from app.models.user import User
from datetime import date, timedelta

habit_router = APIRouter()

@habit_router.post("/habits", response_model=HabitResponse, status_code=status.HTTP_201_CREATED)
def create_habit(
    habit_in: HabitCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Creates a new habit for the authenticated user."""
    return habit_service.create_user_habit(db, habit_in, current_user.id)

@habit_router.get("/habits", response_model=List[HabitResponse])
def get_habits(
    search: Optional[str] = Query(None, description="Search by habit name"),
    limit: int = Query(50, ge=1, le=500),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Retrieves all habits for the authenticated user, with optional search and pagination."""
    return habit_service.get_user_habits(db, current_user.id, search=search, limit=limit, offset=offset)

@habit_router.get("/habits/{habit_id}", response_model=HabitResponse)
def get_habit(
    habit_id: int = Path(..., description="The ID of the habit to retrieve"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Retrieves a specific habit by ID for the authenticated user."""
    habit = habit_service.get_user_habit_by_id(db, current_user.id, habit_id)
    if not habit:
        raise HTTPException(status_code=404, detail="Habit not found")
    return habit

@habit_router.put("/habits/{habit_id}", response_model=HabitResponse)
def update_habit(
    habit_in: HabitUpdate,
    habit_id: int = Path(..., description="The ID of the habit to update"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Updates an existing habit by ID for the authenticated user."""
    habit = habit_service.get_user_habit_by_id(db, current_user.id, habit_id)
    if not habit:
        raise HTTPException(status_code=404, detail="Habit not found")
    return habit_service.update_habit(db, habit, habit_in)

@habit_router.delete("/habits/{habit_id}", status_code=status.HTTP_200_OK)
def delete_habit(
    habit_id: int = Path(..., description="The ID of the habit to delete"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Deletes a habit by ID for the authenticated user."""
    habit = habit_service.get_user_habit_by_id(db, current_user.id, habit_id)
    if not habit:
        raise HTTPException(status_code=404, detail="Habit not found")
    habit_service.delete_habit(db, habit)
    return {"id": habit_id, "message": "Habit deleted successfully"}

@habit_router.post("/habits/{habit_id}/complete", response_model=HabitResponse)
def complete_habit(
    habit_id: int = Path(..., description="The ID of the habit to mark as complete"),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Marks a habit as completed for the current day for the authenticated user."""
    habit = habit_service.get_user_habit_by_id(db, current_user.id, habit_id)
    if not habit:
        raise HTTPException(status_code=404, detail="Habit not found")
    updated_habit = streak_service.mark_habit_complete(db, habit)
    return updated_habit

@habit_router.get("/habits/{habit_id}/completions", response_model=List[HabitCompletionResponse])
def get_habit_completions(
    habit_id: int = Path(..., description="The ID of the habit to retrieve completions for"),
    limit: int = Query(50, ge=1, le=500),
    offset: int = Query(0, ge=0),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Retrieves completion history for a specific habit."""
    habit = habit_service.get_user_habit_by_id(db, current_user.id, habit_id)
    if not habit:
        raise HTTPException(status_code=404, detail="Habit not found")
    completions = habit_service.get_habit_completions(db, habit_id, limit=limit, offset=offset)
    return completions

@habit_router.get("/habits/report/weekly", response_model=WeeklyReportResponse)
def get_weekly_report(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Generates a weekly report of habit progress for the authenticated user."""
    today = date.today()
    start_of_week = today - timedelta(days=today.weekday())
    end_of_week = start_of_week + timedelta(days=6)
    
    habits = habit_service.get_user_habits(db, current_user.id)
    report_data = []
    for habit in habits:
        completions_in_week = habit_service.get_completions_for_habit_in_range(db, habit.id, start_of_week, end_of_week)
        report_data.append({
            "habit_id": habit.id,
            "habit_name": habit.name,
            "completions": [comp.completion_date.isoformat() for comp in completions_in_week]
        })
    
    return {"start_date": start_of_week.isoformat(), "end_date": end_of_week.isoformat(), "habits_progress": report_data}
