
import unittest
import tempfile

from pathlib import Path
from datetime import date
from decimal import Decimal
from unittest.mock import patch

from models.category import Category
from models.transaction import Transaction

from persistence import (
    save_categories,
    load_categories,
    save_transactions,
    load_transactions
)


class TestPersistence(unittest.TestCase):

    def test_save_and_load_categories(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            categories_file = Path(temp_dir) / "categories.json"
            categories = [
                Category("Trabajo"),
                Category("Alimentación")
            ]
            with patch("persistence.CATEGORIES_FILE", categories_file):
                save_categories(categories)
                loaded_categories = load_categories()

            self.assertEqual(len(loaded_categories), 2)
            self.assertEqual(
                [category.name for category in loaded_categories],
                ["Trabajo", "Alimentación"]
            )

    def test_save_and_load_transactions(self):
        with tempfile.TemporaryDirectory() as temp_dir:

            categories_file = Path(temp_dir) / "categories.json"
            transactions_file = Path(temp_dir) / "movements.json"

            category = Category("Trabajo")

            transaction = Transaction(
                title="Salario",
                amount=Decimal("500000"),
                category=category,
                transaction_type="income",
                date=date(2026, 12, 9)
            )

            with patch("persistence.CATEGORIES_FILE", categories_file):
                save_categories([category])
                loaded_categories = load_categories()

            with patch(
                "persistence.TRANSACTIONS_FILE",
                transactions_file
            ):
                save_transactions([transaction])
                loaded_transactions = load_transactions(
                    loaded_categories
                )

            self.assertEqual(len(loaded_transactions), 1)

            loaded = loaded_transactions[0]

            self.assertEqual(loaded.title, "Salario")
            self.assertEqual(loaded.amount, Decimal("500000"))
            self.assertEqual(loaded.category.name, "Trabajo")
            self.assertEqual(loaded.transaction_type, "income")
            self.assertEqual(loaded.date, date(2026, 12, 9))

            self.assertIsInstance(loaded.amount, Decimal)
            self.assertIsInstance(loaded.date, date)

            self.assertIs(loaded.category, loaded_categories[0])


if __name__ == "__main__":
    unittest.main()
