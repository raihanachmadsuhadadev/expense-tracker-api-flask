import pytest
from app import create_app
from app.extensions import db

@pytest.fixture
def app(tmp_path):
    database = tmp_path / "test.sqlite"
    app = create_app({"TESTING": True, "SQLALCHEMY_DATABASE_URI": f"sqlite:///{database}"})
    with app.app_context(): db.create_all()
    yield app
    with app.app_context():
        db.session.remove()
        db.drop_all()

@pytest.fixture
def client(app):
    return app.test_client()

@pytest.fixture
def make_expense(client):
    def create(**overrides):
        data = {"title":"Lunch","amount":50000,"category":"Food","expense_date":"2026-08-10","note":None}
        data.update(overrides)
        return client.post("/api/expenses", json=data).get_json()["data"]
    return create
