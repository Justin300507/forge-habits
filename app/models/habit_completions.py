from sqlalchemy import Column, Integer, Date, ForeignKey, String
from app.database import Base

class HabitCompletion(Base):
    __tablename__ = "habit_completions"
    __table_args__ = {"extend_existing": True}

    id = Column(Integer, primary_key=True, index=True)
    habit_id = Column(Integer, ForeignKey("habits.id"), nullable=False)
    completion_date = Column(Date, nullable=False)
    date = Column(String, server_default='', nullable=False)

    @property
    def habit(self):
        return []

