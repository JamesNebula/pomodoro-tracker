# 🍅 Pomodoro Focus Tracker  
*A distraction-free Pomodoro timer for engineers, built with Flask*

![Pomodoro App Screenshot] "screenshots/Screenshot 2025-12-18 at 5.48.20 PM.png"

## ✨ Features  
- ✅ **Authentic Pomodoro workflow**: 25 min study → auto 5 min rest (no manual “start rest”)  
- ✅ **Session integrity**: Counts only *completed* sessions (recorded at timer end)  
- ✅ **Daily reflection journal**: Securely stored in SQLite — no external DB required  
- ✅ **Motivational metrics**:  
  - 🔥 *Current streak* (consecutive days with ≥1 session — resets if you skip today)  
  - 📅 Weekly view (Mon–Sun) with session heatmap  
- ✅ **Pause/resume**, bell sound, CSRF protection  
- 🚀 Zero setup: pure Flask + SQLite + vanilla JS/CSS  

## 🛠 Tech Stack  
| Layer | Technology | Why |
|------|------------|-----|
| **Backend** | Flask (app factory, blueprints, SQLAlchemy ORM) | Lightweight, production-ready, ideal for small tools |
| **Frontend** | HTML + vanilla JS + [Picnic CSS](https://picnicss.com/) | Minimal bundle size, semantic, accessible |
| **Storage** | SQLite (file-based) | No credentials, no config — just `flask run` |
| **Patterns** | PRG, UTC-time consistency, CSRF-safe forms | Professional habits, even in personal projects |


## 🚀 Run Locally  
```bash
git clone https://github.com/JamesNebula/pomodoro-flask.git
cd pomodoro-flask

# Create & activate virtual environment
python -m venv venv
source venv/bin/activate      # Linux/macOS
# venv\Scripts\activate      # Windows

# Install dependencies
pip install -r requirements.txt

# Run the app
flask run