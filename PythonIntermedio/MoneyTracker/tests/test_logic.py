
import unittest
from datetime import date
from decimal import Decimal
from unittest.mock import patch
from models.category import Category
from models.transaction import Transaction
from logic.finance_manager import FinanceManager
class TestFinanceManager(unittest.TestCase):
    def setUp(self):
        # Crear el administrador sin cargar los archivos reales.
        self.manager = FinanceManager.__new__(FinanceManager)

        self.category = Category("Trabajo")
        self.food_category = Category("Comida")

        self.manager.categories = [
            self.category,
            self.food_category
        ]

        self.manager.transactions = []

    def create_transaction(
        self,
        title,
        amount,
        category,
        transaction_type,
        transaction_date
    ):
        return Transaction(
            title=title,
            amount=Decimal(str(amount)),
            category=category,
            transaction_type=transaction_type,
            date=transaction_date
        )

    @patch("logic.finance_manager.save_categories")
    def test_create_category(self, mock_save):
        category = Category("  Transporte  ")

        self.manager.create_category(category)

        self.assertEqual(category.name, "Transporte")
        self.assertIn(category, self.manager.categories)
        mock_save.assert_called_once()

    @patch("logic.finance_manager.save_transactions")
    def test_create_income(self, mock_save):
        transaction = self.create_transaction(
            "Salario",
            "500000",
            self.category,
            "income",
            date(2026, 12, 9)
        )

        self.manager.create_income(transaction)

        self.assertIn(transaction, self.manager.transactions)
        mock_save.assert_called_once()

    @patch("logic.finance_manager.save_transactions")
    def test_create_expense(self, mock_save):
        transaction = self.create_transaction(
            "Almuerzo",
            "5000",
            self.food_category,
            "expense",
            date(2026, 12, 9)
        )

        self.manager.create_expense(transaction)

        self.assertIn(transaction, self.manager.transactions)
        mock_save.assert_called_once()

    def test_calculate_income(self):
        self.manager.transactions = [
            self.create_transaction(
                "Salario", "500000", self.category,
                "income", date(2026, 12, 9)
            ),
            self.create_transaction(
                "Venta", "50000", self.category,
                "income", date(2026, 12, 9)
            )
        ]

        self.assertEqual(
            self.manager.calculate_income(),
            Decimal("550000")
        )

    def test_calculate_expenses(self):
        self.manager.transactions = [
            self.create_transaction(
                "Comida", "15000", self.food_category,
                "expense", date(2026, 12, 9)
            ),
            self.create_transaction(
                "Transporte", "5000", self.food_category,
                "expense", date(2026, 12, 9)
            )
        ]
        self.assertEqual(
            self.manager.calculate_expenses(),
            Decimal("20000")
        )

    def test_calculate_balance(self):
        self.manager.transactions = [
            self.create_transaction(
                "Salario", "500000", self.category,
                "income", date(2026, 12, 9)
            ),
            self.create_transaction(
                "Comida", "15000", self.food_category,
                "expense", date(2026, 12, 9)
            )
        ]

        self.assertEqual(
            self.manager.calculate_balance(),
            Decimal("485000")
        )

if __name__ == "__main__":
    unittest.main()
