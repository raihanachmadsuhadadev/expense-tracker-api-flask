from datetime import date
from decimal import Decimal, InvalidOperation

CATEGORIES = ("Food", "Transport", "Bills", "Shopping", "Health", "Education", "Entertainment", "Other")
FIELDS = {"title", "amount", "category", "expense_date", "note"}

def _date(value):
    try: return date.fromisoformat(value) if isinstance(value, str) else None
    except ValueError: return None

def _validate(data, partial=False):
    errors, clean = {}, {}
    unknown = set(data) - FIELDS
    if unknown: errors["unknown_fields"] = f"Unknown fields: {', '.join(sorted(unknown))}."
    for field in FIELDS:
        if field not in data:
            if not partial and field != "note": errors[field] = f"{field.replace('_', ' ').capitalize()} is required."
            continue
        value = data[field]
        if field == "title":
            if not isinstance(value, str) or not value.strip(): errors[field] = "Title is required."
            elif len(value.strip()) > 120: errors[field] = "Title must not exceed 120 characters."
            else: clean[field] = value.strip()
        elif field == "amount":
            try:
                if isinstance(value, bool): raise InvalidOperation
                amount = Decimal(str(value))
                if not amount.is_finite() or amount <= 0: errors[field] = "Amount must be greater than zero."
                else: clean[field] = amount
            except (InvalidOperation, ValueError): errors[field] = "Amount must be numeric."
        elif field == "category":
            if value not in CATEGORIES: errors[field] = "Category must be one of the allowed values."
            else: clean[field] = value
        elif field == "expense_date":
            parsed = _date(value)
            if parsed is None: errors[field] = "Expense date must be a valid YYYY-MM-DD date."
            else: clean[field] = parsed
        elif field == "note":
            if value is None: clean[field] = None
            elif not isinstance(value, str): errors[field] = "Note must be a string or null."
            elif len(value) > 500: errors[field] = "Note must not exceed 500 characters."
            else: clean[field] = value
    return clean, errors

def validate_create_expense(data): return _validate(data)
def validate_update_expense(data): return _validate(data, partial=True)
