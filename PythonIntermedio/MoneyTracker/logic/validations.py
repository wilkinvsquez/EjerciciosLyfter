from decimal import Decimal, InvalidOperation
from datetime import date, datetime

def validate_category_name(name):
    if not name or not name.strip():
        raise ValueError("El nombre de la categoría es obligatorio.")

    return name.strip()

def validate_transaction_title(title):
    if not title or not title.strip():
        raise ValueError("El título de la transacción es obligatorio.")

    return title.strip()

def validate_amount(amount):
    try:
        amount = Decimal(str(amount))
    except (InvalidOperation, ValueError):
        raise ValueError("El monto debe ser un número válido.")

    if not amount.is_finite():
        raise ValueError("El monto debe ser un número válido.")

    if amount <= 0:
        raise ValueError("El monto debe ser mayor que cero.")

    return amount

def validate_transaction_type(transaction_type:str):
    if transaction_type not in ("income", "expense"):
        raise ValueError("El tipo de transacción debe ser income o expense.")

    return True

def validate_category_exists(category, categories):
    if category in categories: 
        return True
    return False


def validate_transaction_date(transaction_date):
    try:
        parsed_date = datetime.strptime(transaction_date, "%d/%m/%Y").date()

    except (ValueError, TypeError):
        raise ValueError("Formato de fecha inválido. Use dd/mm/yyyy.")

    if parsed_date > date.today():
        raise ValueError("La fecha no puede estar en el futuro.")

    return parsed_date
