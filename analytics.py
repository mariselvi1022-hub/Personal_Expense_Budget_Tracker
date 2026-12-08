from functools import reduce


def calculate_total(expenses):
    """Add expense amounts using map() and reduce()."""
    amounts = map(lambda item: item["amount"], expenses)
    return reduce(lambda total, amount: total + amount, amounts, 0.0)


def category_totals(expenses):
    """Return a dictionary containing total spending per category."""
    totals = {}
    categories = {item["category"] for item in expenses}
    for category in categories:
        matching = filter(lambda item: item["category"] == category, expenses)
        totals[category] = calculate_total(list(matching))
    return totals


def filter_by_category(expenses, category):
    return list(filter(
        lambda item: item["category"].casefold() == category.strip().casefold(),
        expenses
    ))


def filter_above_amount(expenses, minimum):
    return list(filter(lambda item: item["amount"] > minimum, expenses))


def get_budget_status(spent, budget):
    remaining = round(budget - spent, 2)
    over_by = round(max(0.0, spent - budget), 2)
    return {
        "remaining": max(0.0, remaining),
        "over_by": over_by,
        "over_budget": spent > budget,
    }
