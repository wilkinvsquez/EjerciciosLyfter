from .category import Category
from datetime import date
from decimal import Decimal

class Transaction:
    def __init__(self, title:str, amount:Decimal, category:Category, transaction_type:str, date:date):
        self.title = title
        self.amount = amount
        self.category = category
        self.transaction_type = transaction_type
        self.date = date