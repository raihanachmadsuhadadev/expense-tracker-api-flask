from flask import Flask
from config import Config
from app.errors import register_error_handlers
from app.extensions import db
from app.routes import expense_bp

def create_app(test_config=None):
    app = Flask(__name__, instance_relative_config=True, static_folder=None)
    app.config.from_object(Config)
    if test_config: app.config.update(test_config)
    db.init_app(app)
    app.register_blueprint(expense_bp)
    register_error_handlers(app)
    with app.app_context():
        from app.models import Expense
        db.create_all()
    return app
