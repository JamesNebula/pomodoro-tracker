from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime, timezone, date
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import Date, Text
from datetime import datetime, timezone, timedelta, time, date

db = SQLAlchemy()

class PomodoroSession(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    session_type: Mapped[str] = mapped_column()
    duration_min: Mapped[int]
    started_at: Mapped[datetime] = mapped_column(default=lambda: datetime.now(timezone.utc))
    completed: Mapped[bool] = mapped_column(default=True) 

class DailyReflection(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    date: Mapped[date] = mapped_column(Date, unique=True, default=lambda: datetime.now(timezone.utc).date())
    reflection: Mapped[str] = mapped_column(Text)
    study_sessions: Mapped[int] = mapped_column()

def get_study_count_for_date(date_obj=None):
    if date_obj is None:
        date_obj = datetime.now(timezone.utc).date()
    
    start = datetime.combine(date_obj, time.min, tzinfo=timezone.utc)
    end = datetime.combine(date_obj, time.max, tzinfo=timezone.utc)

    return PomodoroSession.query.filter(
        PomodoroSession.session_type == 'study',
        PomodoroSession.started_at >= start,
        PomodoroSession.started_at <= end
    ).count()

def get_study_sessions_for_date(target_date: date) -> int:
    """Return number of study sessions on a given UTC date."""
    start = datetime.combine(target_date, datetime.min.time(), tzinfo=timezone.utc)
    end = datetime.combine(target_date, datetime.max.time(), tzinfo=timezone.utc)
    return PomodoroSession.query.filter(
        PomodoroSession.session_type == 'study',
        PomodoroSession.started_at >= start,
        PomodoroSession.started_at <= end
    ).count()

def get_week_range(today: date = None) -> tuple[date, date]:
    """Return (monday, sunday) for the week containing `today` (UTC week, Mon–Sun)."""
    if today is None:
        today = datetime.now(timezone.utc).date()
    # Monday = 0, Sunday = 6 in isoweekday()
    monday = today - timedelta(days=today.weekday())
    sunday = monday + timedelta(days=6)
    return monday, sunday

def get_sessions_this_week() -> tuple[int, list[tuple[date, int]]]:
    """Return (total, [(date, count), ...]) for current week (Mon–Sun)."""
    monday, sunday = get_week_range()
    week_dates = [monday + timedelta(days=i) for i in range(7)]
    sessions_per_day = [(d, get_study_sessions_for_date(d)) for d in week_dates]
    total = sum(count for _, count in sessions_per_day)
    return total, sessions_per_day

def get_streak() -> int:
    """Return current streak: # of consecutive days (ending today) with ≥1 session."""
    today = datetime.now(timezone.utc).date()
    streak = 0
    current = today

    while True:
        count = get_study_sessions_for_date(current)
        if count >= 1:
            streak += 1
            current -= timedelta(days=1)
        else:
            break
    return streak
