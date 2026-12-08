from datetime import datetime
from decorators import validate_positive, log_action


@log_action
@validate_positive
def add_expense(expenses, amount, category, note):
    """Create and append one validated expense record."""
    expense = {
        "amount": round(float(amount), 2),
        "category": category.strip().title(),
        "note": note.strip(),
        "date": datetime.now().strftime("%Y-%m-%d"),
        "created_at": datetime.now().isoformat(timespec="seconds"),
    }
    expenses.append(expense)
    return expense


def set_budget(budgets, category, amount):
    """Add or replace a category's monthly budget."""
    if amount <= 0:
        raise ValueError("Budget must be greater than zero.")
    budgets[category.strip().title()] = round(float(amount), 2)
