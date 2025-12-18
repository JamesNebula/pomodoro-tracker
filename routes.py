from flask import current_app, Blueprint, render_template, redirect, url_for, request
from models import get_study_count_for_date
from datetime import datetime, timezone, date, timedelta
main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    from models import PomodoroSession, DailyReflection, get_streak, get_sessions_this_week
    from datetime import datetime, timezone, time, date

    # --- Today's session count ---
    today = datetime.now(timezone.utc).date()
    today_start = datetime.combine(today, time.min, tzinfo=timezone.utc)
    today_end = datetime.combine(today, time.max, tzinfo=timezone.utc)
    session_count = PomodoroSession.query.filter(
        PomodoroSession.session_type == 'study',
        PomodoroSession.started_at >= today_start,
        PomodoroSession.started_at <= today_end
    ).count()

    # --- Reflection form ---
    from forms import ReflectionForm
    reflection_form = ReflectionForm()

    # --- Past reflections (last 7 days) ---
    seven_days_ago = today - timedelta(days=7)
    reflections = DailyReflection.query.filter(
        DailyReflection.date >= seven_days_ago
    ).order_by(DailyReflection.date.desc()).all()

    # --- Stats ---
    total_week, week_data = get_sessions_this_week()  
    streak = get_streak()

    return render_template(
        'index.html',
        session_count=session_count,
        reflection_form=reflection_form,
        today=today,
        reflections=reflections,
        total_week=total_week,
        week_data=week_data,
        streak=streak
    )

@main_bp.route('/study', methods=['POST'])
def start_study():
    from models import PomodoroSession, db
    newsession = PomodoroSession(
        session_type='study', # type: ignore
        duration_min=25 # type: ignore
    )
    db.session.add(newsession)
    db.session.commit()
    return redirect(url_for('main.index'))

@main_bp.route('/reflection', methods=['GET', 'POST'])
def reflection_view():
    from forms import ReflectionForm
    from models import PomodoroSession, DailyReflection, db
    from datetime import datetime, timezone, date, time
    if request.method == 'POST':
        form = ReflectionForm()
        today = datetime.now(timezone.utc).date()

        if form.validate_on_submit():
            study_count = get_study_count_for_date(today)
            existing = DailyReflection.query.filter_by(date=today).first()

            if existing:
                existing.reflection = form.reflection.data
                existing.study_sessions = study_count
                db.session.add(existing)
            else:
                new_reflection = DailyReflection(
                    date=today, # type: ignore
                    reflection=form.reflection.data, # type: ignore
                    study_sessions=study_count # type: ignore
                )
                db.session.add(new_reflection)
            db.session.commit()
            return redirect(url_for('main.index'))

        return render_template('reflection.html', form=form, date=today)
    
    else:
        today = datetime.now(timezone.utc).date()
        daily_reflection = db.session.execute(db.select(DailyReflection).filter_by(date=today)).first()
        if daily_reflection:
            form = ReflectionForm(obj=daily_reflection)
        else:
            form = ReflectionForm()
        return render_template('reflection.html', form=form, date=today)

@main_bp.route('/reflections')
def reflections_history():
    from models import DailyReflection
    # Fetch all reflections, newest first
    reflections = DailyReflection.query.order_by(DailyReflection.date.desc()).all()
    return render_template('reflections.html', reflections=reflections)
    
@main_bp.route('/stats')
def stats():
    from models import get_sessions_this_week, get_streak, get_week_range
    total_week, week_data = get_sessions_this_week()
    streak = get_streak()
    today = datetime.now(timezone.utc).date()
    _, this_week_sunday = get_week_range(today)
    
    return render_template(
        'stats.html',
        total_week=total_week,
        week_data=week_data,
        streak=streak,
        today=today,
        week_ended=this_week_sunday 
    )