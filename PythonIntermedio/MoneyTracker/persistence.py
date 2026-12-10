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

def save_categories(categories):
    DATA_DIR.mkdir(exist_ok=True)
    data = []
    for category in categories:
        data.append({
            "name": category.name,
            "color": category.color
        })

    with open(CATEGORIES_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

def load_categories():
    if not CATEGORIES_FILE.exists():
        return []

    with open(CATEGORIES_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)

    categories = []

    for item in data:
        category = Category(
            name=item["name"],
            color=item.get("color", "#FFFFFF")
        )

        categories.append(category)

    return categories

def save_transactions(transactions):
    DATA_DIR.mkdir(exist_ok=True)

    data = []

    for transaction in transactions:
        data.append({
            "title": transaction.title,
            "amount": str(transaction.amount),
            "category": transaction.category.name,
            "transaction_type": transaction.transaction_type,
            "date": transaction.date.isoformat()
        })

    with open(TRANSACTIONS_FILE, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

def load_transactions(categories):
    if not TRANSACTIONS_FILE.exists():
        return []

    with open(TRANSACTIONS_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)
    transactions = []
    for item in data:
        category = next(
            (cat for cat in categories if cat.name == item["category"]),
            None
        )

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