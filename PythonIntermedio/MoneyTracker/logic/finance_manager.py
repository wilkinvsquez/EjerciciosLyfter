from decimal import Decimal

from models.transaction import Transaction
from models.category import Category

from logic.validations import (
    validate_amount,
    validate_category_exists,
    validate_category_name,
    validate_transaction_title,
    validate_transaction_type
)

from persistence import (
    save_categories,
    load_categories,
    save_transactions,
    load_transactions
)

class FinanceManager:
    """Manage financial transactions, categories, and calculations."""

    def __init__(self):
        self.categories:list[Category]= load_categories()
        self.transactions:list[Transaction] = load_transactions(self.categories)

    def create_category(self, category: Category):
        """Validate and save a new category."""
        category.name = validate_category_name(category.name)

        if any(
            existing.name.casefold() == category.name.casefold()
            for existing in self.categories
        ):
            raise ValueError("Esta categoria ya existe.")

        self.categories.append(category)
        save_categories(self.categories)

    def update_category(self, category: Category, new_name: str, new_color: str):
        """Update an existing category and save related transactions."""

        if category not in self.categories:
            raise ValueError("La categoría seleccionada no existe.")

        new_name = validate_category_name(new_name)

        if any(
            existing is not category
            and existing.name.casefold() == new_name.casefold()
            for existing in self.categories
        ):
            raise ValueError("Ya existe una categoría con ese nombre.")

        category.name = new_name
        category.color = new_color

        save_categories(self.categories)
        save_transactions(self.transactions)

    def get_categories(self):
        """Return all registered categories."""
        return self.categories

    def create_income(self, transaction: Transaction):
        """Validate and register an income transaction."""
        self._create_transaction(transaction, "income")
    
    def create_expense(self, transaction: Transaction):
        """Validate and register an expense transaction."""
        self._create_transaction(transaction, "expense")

    def _create_transaction(self, transaction: Transaction, expected_type: str):
        """Validate, register, and persist a transaction."""
        validate_transaction_type(transaction.transaction_type)

        if transaction.transaction_type != expected_type:
            raise ValueError(f"Esta transacción no es un {expected_type}.")

        self._validate_transaction(transaction)
        self.transactions.append(transaction)

        save_transactions(self.transactions)

    def _validate_transaction(self, transaction: Transaction):
        """Validate transaction fields and category membership."""
        if not self.categories:
            raise ValueError("Debes crear una categoría antes de registrar transacciones.")

        transaction.title = validate_transaction_title(transaction.title)
        transaction.amount = validate_amount(transaction.amount)

        if not validate_category_exists(transaction.category, self.categories):
            raise ValueError("La categoría seleccionada no existe.")

    
    def get_transactions(self):
        """Return all registered transactions."""
        return self.transactions
    
    def calculate_income(self):
        """Calculate the total amount of income transactions."""
        return sum(
            (
                transaction.amount
                for transaction in self.transactions
                if transaction.transaction_type == "income"
            ),
            Decimal("0")
        )

    def calculate_expenses(self):
        """Calculate the total amount of expense transactions."""
        return sum(
            (
                transaction.amount
                for transaction in self.transactions
                if transaction.transaction_type == "expense"
            ),
            Decimal("0")
        )

    def calculate_balance(self):
        """Calculate the current financial balance."""
        return self.calculate_income() - self.calculate_expenses()

    def filter_transactions_by_date(self, start_date, end_date):
        """Return transactions within the specified date range."""
        if start_date > end_date:
            raise ValueError("La fecha inicial no puede ser posterior a la fecha final.")

        return [
            transaction
            for transaction in self.transactions
            if start_date <= transaction.date <= end_date
        ]
