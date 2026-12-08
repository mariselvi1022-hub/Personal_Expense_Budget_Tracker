import json
from pathlib import Path

DATA_FILE = Path(__file__).resolve().parent / "data" / "tracker_data.json"


def load_data():
    """Load saved information; create an empty data structure if absent."""
    if not DATA_FILE.exists():
        return {"expenses": [], "budgets": {}}

    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)
        if not isinstance(data, dict):
            raise ValueError("Data file has an invalid format.")
        data.setdefault("expenses", [])
        data.setdefault("budgets", {})
        return data
    except (json.JSONDecodeError, OSError) as error:
        print("Warning: Could not read saved data ({}). Starting with empty data.".format(error))
        return {"expenses": [], "budgets": {}}


def save_data(data):
    """Save expenses and budgets in a local JSON file."""
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
    temporary_file = DATA_FILE.with_suffix(".tmp")
    with temporary_file.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)
    temporary_file.replace(DATA_FILE)
