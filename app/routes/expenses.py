from flask import Blueprint, jsonify, request
from sqlalchemy import func, select
from app.errors import validation_error
from app.extensions import db
from app.models import Expense
from app.utils.filters import apply_expense_filters, parse_filters
from app.utils.serialization import serialize_expense, serialize_money
from app.utils.validation import validate_create_expense, validate_update_expense

expense_bp = Blueprint("expenses", __name__, url_prefix="/api/expenses")

def json_body():
    if not request.is_json: return None
    data = request.get_json(silent=True)
    return data if isinstance(data, dict) else None

@expense_bp.post("")
def create_expense():
    data = json_body()
    if data is None: return jsonify(error={"message": "Request body must be a valid JSON object."}), 400
    clean, errors = validate_create_expense(data)
    if errors: return validation_error(errors)
    expense = Expense(**clean); db.session.add(expense); db.session.commit()
    return jsonify(message="Expense created successfully.", data=serialize_expense(expense)), 201

@expense_bp.get("")
def list_expenses():
    filters, errors = parse_filters(request.args)
    if errors: return validation_error(errors)
    stmt = apply_expense_filters(select(Expense), filters).order_by(Expense.expense_date.desc(), Expense.created_at.desc())
    items = db.session.scalars(stmt).all()
    return jsonify(data=[serialize_expense(item) for item in items], count=len(items))

@expense_bp.get("/summary")
def expense_summary():
    filters, errors = parse_filters(request.args)
    if errors: return validation_error(errors)
    total, count = db.session.execute(apply_expense_filters(select(func.coalesce(func.sum(Expense.amount), 0), func.count(Expense.id)), filters)).one()
    stmt = apply_expense_filters(select(Expense.category, func.sum(Expense.amount), func.count(Expense.id)), filters).group_by(Expense.category).order_by(func.sum(Expense.amount).desc())
    groups = [{"category": category, "total": serialize_money(value), "count": item_count} for category, value, item_count in db.session.execute(stmt)]
    return jsonify(data={"total_expenses": serialize_money(total), "expense_count": count, "by_category": groups})

@expense_bp.get("/<int:expense_id>")
def get_expense(expense_id):
    expense = db.session.get(Expense, expense_id)
    if expense is None: return jsonify(error={"message": "Expense not found."}), 404
    return jsonify(data=serialize_expense(expense))

@expense_bp.patch("/<int:expense_id>")
def update_expense(expense_id):
    expense = db.session.get(Expense, expense_id)
    if expense is None: return jsonify(error={"message": "Expense not found."}), 404
    data = json_body()
    if data is None: return jsonify(error={"message": "Request body must be a valid JSON object."}), 400
    if not data: return validation_error({"body": "At least one field is required."})
    clean, errors = validate_update_expense(data)
    if errors: return validation_error(errors)
    for key, value in clean.items(): setattr(expense, key, value)
    db.session.commit()
    return jsonify(message="Expense updated successfully.", data=serialize_expense(expense))

@expense_bp.delete("/<int:expense_id>")
def delete_expense(expense_id):
    expense = db.session.get(Expense, expense_id)
    if expense is None: return jsonify(error={"message": "Expense not found."}), 404
    db.session.delete(expense); db.session.commit()
    return jsonify(message="Expense deleted successfully.")
