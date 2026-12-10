
import FreeSimpleGUI as sg
import os

from logic.finance_manager import FinanceManager
from interfaces.dialogs import (add_category_dialog, add_transaction_dialog)
from logic.validations import validate_transaction_date
from interfaces.main_window import (
    create_main_window,
    format_transactions,
    format_transaction_colors
)
from export import export_transactions_to_csv
from datetime import datetime
from pathlib import Path

manager = FinanceManager()

window = create_main_window(manager)

while True:
    event, values = window.read()

    if event == sg.WIN_CLOSED or event == "Salir":
        break
    if event == "Filtrar":
        try:
            start_date = validate_transaction_date(
                values["-START-DATE-"]
            )

            end_date = validate_transaction_date(
                values["-END-DATE-"]
            )

            filtered = manager.filter_transactions_by_date(
                start_date,
                end_date
            )

            window["-TRANSACTIONS-"].update(
                values=format_transactions(filtered),
                row_colors=format_transaction_colors(filtered)
            )

        except ValueError as error:
            sg.popup_error(str(error))
    if event == "Mostrar todas":
        transactions = manager.get_transactions()

        window["-TRANSACTIONS-"].update(
            values=format_transactions(transactions),
            row_colors=format_transaction_colors(transactions)
        )
    if event == "Exportar a CSV":

        selected_path = values["-CSV-PATH-"].strip()

        current_datetime = datetime.now().strftime(
            "%Y-%m-%d_%H-%M-%S"
        )

        file_name = f"Movimientos_{current_datetime}.csv"

        if selected_path:
            selected_path = Path(selected_path)

            if selected_path.suffix.lower() == ".csv":
                file_path = selected_path.parent / file_name
            else:
                file_path = selected_path / file_name
        else:
            file_path = Path.cwd() / file_name

        file_path = str(file_path)

        if not file_path:
            sg.popup_error(
                "Debes seleccionar una ubicación para guardar el archivo."
            )

        else:
            # Asegurar que el archivo tenga extensión CSV
            if not file_path.lower().endswith(".csv"):
                file_path += ".csv"

            try:
                # Obtener todas las transacciones
                transactions = manager.get_transactions()

                # Calcular totales
                total_income = manager.calculate_income()
                total_expenses = manager.calculate_expenses()
                balance = manager.calculate_balance()

                # Exportar
                export_transactions_to_csv(
                    transactions,
                    total_income,
                    total_expenses,
                    balance,
                    file_path
                )

                sg.popup(
                    "El archivo se exportó correctamente.\n"
                    "Se abrirá automáticamente.",
                    title="Exportación exitosa"
                )

                # Abrir archivo con el programa predeterminado de Windows
                os.startfile(file_path)

            except (OSError, ValueError) as error:
                sg.popup_error(
                    f"No se pudo exportar el archivo:\n{error}"
                )
    if event == "Agregar categoría":
        add_category_dialog(manager)
        window.close()
        window = create_main_window(manager)
    if event == "Agregar ingreso":
        add_transaction_dialog(manager, "income")
        window.close()
        window = create_main_window(manager)
    if event == "Agregar gasto":
        add_transaction_dialog(manager, "expense")
        window.close()
        window = create_main_window(manager)

window.close()
