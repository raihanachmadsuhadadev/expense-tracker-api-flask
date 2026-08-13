from datetime import date
from app.models import Expense
from app.utils.validation import CATEGORIES

def parse_filters(args):
    values, errors = {}, {}
    category = args.get("category")
    if category:
        if category not in CATEGORIES: errors["category"] = "Category must be one of the allowed values."
        else: values["category"] = category
    for key in ("date_from", "date_to"):
        raw = args.get(key)
        if raw:
            try: values[key] = date.fromisoformat(raw)
            except ValueError: errors[key] = f"{key} must be a valid YYYY-MM-DD date."
    if values.get("date_from") and values.get("date_to") and values["date_from"] > values["date_to"]: errors["date_range"] = "date_from must not be after date_to."
    return values, errors

def apply_expense_filters(statement, filters):
    if filters.get("category"): statement = statement.where(Expense.category == filters["category"])
    if filters.get("date_from"): statement = statement.where(Expense.expense_date >= filters["date_from"])
    if filters.get("date_to"): statement = statement.where(Expense.expense_date <= filters["date_to"])
    return statement
