from functools import wraps
from datetime import datetime


def validate_positive(function):
    """Reject an expense or budget amount that is zero or negative."""
    @wraps(function)
    def wrapper(*args, **kwargs):
        # add_expense(expenses, amount, category, note)
        amount = kwargs.get("amount")
        if amount is None and len(args) >= 2:
            amount = args[1]

        if amount is None or float(amount) <= 0:
            print("[ERROR] Amount must be greater than zero.")
            raise ValueError("Amount must be greater than zero.")
        return function(*args, **kwargs)
    return wrapper


def log_action(function):
    """Print a timestamped message after a successful action."""
    @wraps(function)
    def wrapper(*args, **kwargs):
        result = function(*args, **kwargs)
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print("[LOG] {} completed successfully at {}.".format(
            function.__name__, timestamp
        ))
        return result
    return wrapper
