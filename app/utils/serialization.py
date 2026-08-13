from decimal import Decimal

def serialize_money(value: Decimal | None):
    if value is None:
        return 0
    return int(value) if value == value.to_integral_value() else float(value)

def serialize_expense(expense):
    return {"id": expense.id, "title": expense.title, "amount": serialize_money(expense.amount), "category": expense.category, "expense_date": expense.expense_date.isoformat(), "note": expense.note, "created_at": expense.created_at.isoformat(), "updated_at": expense.updated_at.isoformat()}
