import os
from datetime import datetime
from pathlib import Path

import FreeSimpleGUI as sg

from export import export_transactions_to_csv
from interfaces.dialogs import (
    add_category_dialog,
    add_transaction_dialog,
    edit_category_dialog
)
from interfaces.main_window import (
    create_main_window,
    format_transactions,
    format_transaction_colors
)
from logic.finance_manager import FinanceManager
from logic.validations import validate_transaction_date

def refresh_main_window(window, manager):
    """Close the current window and recreate it with updated data."""
    window.close()
    return create_main_window(manager)

def filter_transactions(window, manager, values):
    """Filter transactions using the selected date range."""
    try:
        start_date = validate_transaction_date(
            values["-START-DATE-"]
        )

        end_date = validate_transaction_date(
            values["-END-DATE-"]
        )

        transactions = manager.filter_transactions_by_date(
            start_date,
            end_date
        )

        window["-TRANSACTIONS-"].update(
            values=format_transactions(transactions),
            row_colors=format_transaction_colors(transactions)
        )

    except ValueError as error:
        sg.popup_error(str(error))

def show_all_transactions(window, manager):
    """Display all registered transactions."""
    transactions = manager.get_transactions()

    window["-TRANSACTIONS-"].update(
        values=format_transactions(transactions),
        row_colors=format_transaction_colors(transactions)
    )

def export_csv(manager, selected_path):
    """Export transactions and financial summaries to a CSV file."""

    current_datetime = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    file_name = f"Movimientos_{current_datetime}.csv"

    if selected_path:
        selected_path = Path(selected_path)
        if selected_path.suffix.lower() == ".csv":
            file_path = selected_path.parent / file_name
        else:
            file_path = selected_path / file_name
    else:
        file_path = Path.cwd() / file_name

    try:
        transactions = manager.get_transactions()
        export_transactions_to_csv(
            transactions,
            manager.calculate_income(),
            manager.calculate_expenses(),
            manager.calculate_balance(),
            str(file_path)
        )

        sg.popup(
            "El archivo se exportó correctamente.\n"
            "Se abrirá automáticamente.",
            title="Exportación exitosa"
        )

        os.startfile(str(file_path))

    except (OSError, ValueError) as error:
        sg.popup_error(f"No se pudo exportar el archivo:\n{error}")

def main():
    """Initialize the finance manager and handle application events."""
    manager = FinanceManager()
    window = create_main_window(manager)

    while True:
        event, values = window.read()

        if event in (sg.WIN_CLOSED, "Salir"):
            break

        elif event == "Filtrar":
            filter_transactions(window, manager, values)

        elif event == "Mostrar todas":
            show_all_transactions(window, manager)

        elif event == "Exportar a CSV":
            export_csv(manager, values["-CSV-PATH-"])

        elif event == "Agregar categoría":
            add_category_dialog(manager)
            window = refresh_main_window(window, manager)

        elif event == "Editar categoría":
            edit_category_dialog(manager)
            window = refresh_main_window(window, manager)

        elif event == "Agregar ingreso":
            add_transaction_dialog(manager, "income")
            window = refresh_main_window(window, manager)

        elif event == "Agregar gasto":
            add_transaction_dialog(manager, "expense")
            window = refresh_main_window(window, manager)

    window.close()

if __name__ == "__main__":
    main()