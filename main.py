from datetime import datetime
from expense_manager import add_expense, set_budget
from analytics import (
    calculate_total, category_totals, filter_by_category,
    filter_above_amount, get_budget_status
)
from storage import load_data, save_data


def read_amount(prompt):
    """Read a positive numeric amount, retrying invalid input."""
    while True:
        try:
            amount = float(input(prompt).strip())
            if amount <= 0:
                print("Please enter an amount greater than 0.")
                continue
            return amount
        except ValueError:
            print("Invalid amount. Enter a number, for example 250 or 99.50.")


def read_non_empty(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty. Please try again.")


def display_expenses(expenses):
    if not expenses:
        print("No expenses found.")
        return

    print("\n{:<4} {:<12} {:<12} {:>12}  {}".format(
        "No.", "Date", "Category", "Amount (Rs.)", "Note"
    ))
    print("-" * 68)
    for index, item in enumerate(expenses, start=1):
        print("{:<4} {:<12} {:<12} {:>12.2f}  {}".format(
            index, item["date"], item["category"][:12],
            item["amount"], item["note"]
        ))


def add_expense_flow(data):
    print("\n--- Add Expense ---")
    amount = read_amount("Enter amount (Rs.): ")
    category = read_non_empty("Enter category (Food/Travel/Bills/Books/Other): ")
    note = read_non_empty("Enter note: ")
    expense = add_expense(data["expenses"], amount, category, note)
    save_data(data)
    print("Added: Rs. {:.2f} under {} ({})".format(
        expense["amount"], expense["category"], expense["note"]
    ))


def set_budget_flow(data):
    print("\n--- Set Category Budget ---")
    category = read_non_empty("Enter category: ")
    amount = read_amount("Enter monthly budget (Rs.): ")
    set_budget(data["budgets"], category, amount)
    save_data(data)
    print("Monthly budget for {} set to Rs. {:.2f}.".format(category, amount))


def filter_flow(data):
    print("\n--- Filter Expenses ---")
    print("1. Filter by category")
    print("2. Show expenses above an amount")
    choice = input("Choose a filter: ").strip()

    if choice == "1":
        category = read_non_empty("Enter category: ")
        results = filter_by_category(data["expenses"], category)
        display_expenses(results)
    elif choice == "2":
        amount = read_amount("Show expenses greater than (Rs.): ")
        results = filter_above_amount(data["expenses"], amount)
        display_expenses(results)
    else:
        print("Invalid filter choice.")


def analytics_flow(data):
    expenses = data["expenses"]
    budgets = data["budgets"]
    current_month = datetime.now().strftime("%Y-%m")
    monthly_expenses = [e for e in expenses if e["date"].startswith(current_month)]

    print("\n--- Spending Analytics & Budget Status ---")
    print("Current month:", current_month)
    print("Total spent this month: Rs. {:.2f}".format(calculate_total(monthly_expenses)))

    totals = category_totals(monthly_expenses)
    if not budgets:
        print("No category budgets have been set yet.")
    else:
        for category, budget in sorted(budgets.items()):
            spent = totals.get(category, 0.0)
            status = get_budget_status(spent, budget)
            if status["over_budget"]:
                print("{}: Rs. {:.2f} / Rs. {:.2f} [WARNING: Over budget by Rs. {:.2f}]".format(
                    category, spent, budget, status["over_by"]
                ))
            else:
                print("{}: Rs. {:.2f} / Rs. {:.2f} (Remaining: Rs. {:.2f})".format(
                    category, spent, budget, status["remaining"]
                ))

    if totals:
        print("\nCategory spending this month:")
        for category, total in sorted(totals.items()):
            print("  {}: Rs. {:.2f}".format(category, total))
    else:
        print("No expenses recorded for the current month.")


def show_menu():
    print("\n=== Personal Expense & Budget Tracker ===")
    print("1. Add Expense")
    print("2. Set Category Budget")
    print("3. View All Expenses")
    print("4. Filter Expenses")
    print("5. Spending Analytics & Budget Status")
    print("6. Exit")


def main():
    data = load_data()
    print("Welcome! Your expenses and budgets are saved automatically.")

    while True:
        show_menu()
        choice = input("Choose an option (1-6): ").strip()

        try:
            match choice:
                case "1":
                    add_expense_flow(data)
                case "2":
                    set_budget_flow(data)
                case "3":
                    print("\n--- All Expenses ---")
                    display_expenses(data["expenses"])
                case "4":
                    filter_flow(data)
                case "5":
                    analytics_flow(data)
                case "6":
                    save_data(data)
                    print("Your data has been saved. Goodbye!")
                    break
                case _:
                    print("Invalid choice. Please select a number from 1 to 6.")
        except (OSError, ValueError) as error:
            print("Something went wrong:", error)
            print("Please try again. Your previously saved data is kept.")


if __name__ == "__main__":
    main()
