import os
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from models import db
from flask_wtf.csrf import generate_csrf

def create_app():
    app = Flask(__name__)
    from routes import main_bp
    app.register_blueprint(main_bp)
    app.config.update(
        TESTING=True,
        SECRET_KEY='192b9bdd22ab9ed4d12e236c78afcb9a393ec15f71bbf5dc987d54727823bcbf',
        SQLALCHEMY_TRACK_MODIFICATIONS=False
    )
    # Set DB URI using instance_path (robust!)
    app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{os.path.join(app.instance_path, 'app.db')}"

    db.init_app(app)

    @app.context_processor
    def inject_csrf_token():
        return dict(csrf_token=generate_csrf)

    with app.app_context():
        from models import PomodoroSession
        db.create_all()  # Now safe — instance/ exists and path is absolute

    return app

if __name__ == "__main__":
    myapp = create_app()
    myapp.run(debug=True)