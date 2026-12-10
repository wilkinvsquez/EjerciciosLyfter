from decimal import Decimal 
from models.transaction import Transaction
from models.category import Category
from logic.validations import validate_amount,validate_category_exists,validate_category_name,validate_transaction_title,validate_transaction_type
from persistence import (save_categories, load_categories, save_transactions, load_transactions)

class FinanceManager:

    def __init__(self):
        self.categories:list[Category]= load_categories()
        self.transactions:list[Transaction] = load_transactions(self.categories)

    def create_category(self, category:Category):
        category.name = validate_category_name(category.name)

        for existing_category in self.categories:
            if existing_category.name.casefold() == category.name.casefold():
                raise ValueError("Esta categoria ya existe.")

        self.categories.append(category)
        save_categories(self.categories)

    def get_categories(self):
        return self.categories

    def create_income(self, transaction:Transaction):
        validate_transaction_type(transaction.transaction_type)
        if transaction.transaction_type != "income":
            raise ValueError("Esta transacción no es un ingreso.")
        self._validate_transaction(transaction)
        self.transactions.append(transaction)
        save_transactions(self.transactions)
    
    def create_expense(self, transaction:Transaction):
        validate_transaction_type(transaction.transaction_type)
        if transaction.transaction_type != "expense":
            raise ValueError("Esta transacción no es un gasto.")

        self._validate_transaction(transaction)
        self.transactions.append(transaction)
        save_transactions(self.transactions)


    def _validate_transaction(self, transaction: Transaction):
        if not self.categories:
            raise ValueError("Debes crear una categoría antes de registrar transacciones.")
        transaction.title = validate_transaction_title(transaction.title)
        transaction.amount = validate_amount(transaction.amount)
        if not validate_category_exists(transaction.category, self.categories):
            raise ValueError("La categoría seleccionada no existe.")
    
    def get_transactions(self):
        return self.transactions
    
    def calculate_income(self):
        total = Decimal("0")
        for transaction in self.transactions:
            if transaction.transaction_type =="income":
                total += transaction.amount
        return total

    def calculate_expenses(self):
        total = Decimal("0")
        for transaction in self.transactions:
            if transaction.transaction_type =="expense":
                total += transaction.amount
        return total

    def calculate_balance(self):
        return self.calculate_income() - self.calculate_expenses()

    def filter_transactions_by_date(self, start_date, end_date):
        if start_date > end_date:
            raise ValueError(
                "La fecha inicial no puede ser posterior a la fecha final."
            )
        filtered_transactions = []
        for transaction in self.transactions:
            if start_date <= transaction.date <= end_date:
                filtered_transactions.append(transaction)

        return filtered_transactions

