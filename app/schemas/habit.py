from datetime import datetime
from datetime import date
from typing import Optional, List
from pydantic import BaseModel, Field

class HabitBase(BaseModel):
    model_config = {"from_attributes": True}
    name: str = Field(min_length=1, max_length=255)

class HabitCreate(HabitBase):
    pass

class HabitUpdate(HabitBase):
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    last_completed_date: Optional[date] = None
    current_streak: Optional[int] = None

class HabitResponse(HabitBase):
    id: int
    user_id: Optional[int] = None
    created_at: Optional[date] = None
    current_streak: Optional[int] = None
    last_completed_date: Optional[date] = None

    class Config:
        from_attributes = True

class HabitCompletionBase(BaseModel):
    model_config = {"from_attributes": True}
    completion_date: date

class HabitCompletionCreate(HabitCompletionBase):
    pass

class HabitCompletionResponse(HabitCompletionBase):
    id: int
    habit_id: Optional[int] = None

    class Config:
        from_attributes = True

class HabitProgress(BaseModel):
    model_config = {"from_attributes": True}
    habit_id: int
    habit_name: str
    completions: List[str] # List of ISO formatted dates

class WeeklyReportResponse(BaseModel):
    model_config = {"from_attributes": True}
    start_date: Optional[str] = None
    end_date: Optional[str] = None
    habits_progress: Optional[List[HabitProgress]] = None
