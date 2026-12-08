# Personal Expense & Budget Tracker

A beginner-friendly Python command-line project for recording expenses, setting monthly category budgets, filtering transactions, and checking spending.

## Features

1. Add an expense with amount, category, note, and automatic date.
2. Set or update a monthly budget for a category.
3. View all saved expenses.
4. Filter by category or show expenses above an amount.
5. View current-month spending totals and budget status.
6. Save information automatically between runs using a JSON file.

## Requirements

- Python 3.10 or later (the project uses `match-case`).
- No third-party packages are required.

## Project files

```text
Personal_Expense_Budget_Tracker/
│
├── main.py              # Menu and user interaction
├── expense_manager.py   # Add expenses and set budgets
├── analytics.py         # filter(), map(), reduce(), lambda calculations
├── decorators.py        # Validation and action logging decorators
├── storage.py           # Read/write JSON data
├── data/
│   └── tracker_data.json  # Created automatically after saving data
├── README.md
└── .gitignore
```
## How to Run

1. Clone the repository:
   ```bash
   git clone [https://github.com/mariselvi1022-hub/Personal_Expense_Budget_Tracker.git](https://github.com/mariselvi1022-hub/Personal_Expense_Budget_Tracker.git)
   cd Personal_Expense_Budget_Tracker
## How to run in VS Code

1. Extract the ZIP file.
2. Open VS Code.
3. Select **File > Open Folder** and choose `Personal_Expense_Budget_Tracker`.
4. Open **Terminal > New Terminal**.
5. Run:

   ```bash
   python --version
   python main.py
   ```

## Example first-time usage

- Choose `1`, enter `250`, `Food`, and `Lunch`.
- Choose `2`, enter `Food` and `3000` to set a monthly Food budget.
- Choose `3` to see saved transactions.
- Choose `4` to filter transactions.
- Choose `5` to see current-month totals and budget status.
- Choose `6` to save and exit.

## Important notes

- Amounts must be greater than zero. Invalid text such as `abc` is handled without crashing the menu.
- Category names are stored in title case, so `food` and `Food` are treated as the same category.
- Budgets are monthly. Analytics compares the current calendar month's expenses with each category budget.
- All expenses remain in the history. The JSON data file is created automatically inside the `data` folder. Do not delete it if you want to keep your records.
- To start fresh, exit the program and delete `data/tracker_data.json`.
