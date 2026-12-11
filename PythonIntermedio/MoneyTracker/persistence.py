import json
from pathlib import Path
from datetime import date
from decimal import Decimal

from models.category import Category
from models.transaction import Transaction

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
CATEGORIES_FILE = DATA_DIR / "categories.json"
TRANSACTIONS_FILE = DATA_DIR / "transactions.json"

def _save_json(file_path, data):
    """Save data to a JSON file."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

def _load_json(file_path):
    """Load data from a JSON file."""
    if not file_path.exists():
        return []

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def save_categories(categories):
    """Save registered categories to a JSON file."""
    data = [
        {
            "name": category.name,
            "color": category.color
        }
        for category in categories
    ]

    _save_json(CATEGORIES_FILE, data)

def load_categories():
    """Load categories from a JSON file."""
    data = _load_json(CATEGORIES_FILE)

    return [
        Category(
            name=item["name"],
            color=item.get("color", "#FFFFFF")
        )
        for item in data
    ]

def save_transactions(transactions):
    """Save registered transactions to a JSON file."""
    data = [
        {
            "title": transaction.title,
            "amount": str(transaction.amount),
            "category": transaction.category.name,
            "transaction_type": transaction.transaction_type,
            "date": transaction.date.isoformat()
        }
        for transaction in transactions
    ]

    _save_json(TRANSACTIONS_FILE, data)

def load_transactions(categories):
    """Load transactions and associate them with existing categories."""
    data = _load_json(TRANSACTIONS_FILE)

    categories_by_name = {
        category.name: category
        for category in categories
    }

    transactions = []

    for item in data:
        category = categories_by_name.get(item["category"])

        if category is None:
            raise ValueError(
                f"No existe la categoría '{item['category']}' "
                "asociada a una transacción."
            )

        transaction = Transaction(
            title=item["title"],
            amount=Decimal(item["amount"]),
            category=category,
            transaction_type=item["transaction_type"],
            date=date.fromisoformat(item["date"])
        )

        transactions.append(transaction)

    return transactions