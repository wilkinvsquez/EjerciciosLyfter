
import FreeSimpleGUI as sg

from datetime import date
from decimal import Decimal
from models.category import Category
from models.transaction import Transaction
from logic.validations import validate_transaction_date

def add_category_dialog(manager):
    layout = [
        [sg.Text("Nombre de la categoría:")],
        [sg.Input(key="-CATEGORY-NAME-")],
        [sg.Text("Color de la categoría:")],
        [
            sg.Input(
                default_text="#FFFFFF",
                key="-CATEGORY-COLOR-",
                size=(12, 1),
                readonly=True
            ),
            sg.ColorChooserButton(
                "Seleccionar color",
                target="-CATEGORY-COLOR-"
            )
        ],
        [sg.Button("Guardar"), sg.Button("Cancelar")]
    ]
    window = sg.Window("Agregar categoría", layout, modal=True)

    while True:
        event, values = window.read()
        if event in (sg.WIN_CLOSED, "Cancelar"):
            break
        if event == "Guardar":
            try:
                category = Category(
                    values["-CATEGORY-NAME-"],
                    values["-CATEGORY-COLOR-"]
                )
                manager.create_category(category)
                sg.popup("Categoría agregada correctamente.")
                break
            except ValueError as error:
                sg.popup_error(str(error))
    window.close()


def add_transaction_dialog(manager, transaction_type):
    categories = manager.get_categories()

    if not categories:
        sg.popup_error("Debes crear una categoría antes de registrar transacciones.")
        return

    layout = [
        [sg.Text("Título de la transacción:")],
        [sg.Input(key="-TITLE-")],
        [sg.Text("Monto:")],
        [sg.Input(key="-AMOUNT-")],
        [
            sg.Text("Fecha (dd/mm/yyyy):"),
            sg.Input(
                default_text=date.today().strftime("%d/%m/%Y"),
                key="-DATE-",
                size=(15, 1)
            ),
            sg.CalendarButton(
                "📅",
                target="-DATE-",
                format="%d/%m/%Y",
                locale="es_CR"
            )
        ],
        [sg.Text("Categoría:")],
        [
            sg.Combo(
                values=categories,
                default_value=categories[0],
                key="-CATEGORY-",
                readonly=True
            )
        ],
        [sg.Button("Guardar"), sg.Button("Cancelar")]
    ]
    window = sg.Window(
        "Agregar ingreso" if transaction_type == "income"
        else "Agregar gasto",
        layout,
        modal=True
    )

    while True:
        event, values = window.read()
        if event in (sg.WIN_CLOSED, "Cancelar"):
            break
        if event == "Guardar":
            try:
                transaction_date = validate_transaction_date(values["-DATE-"])
                transaction = Transaction(
                    title=values["-TITLE-"],
                    amount=Decimal(values["-AMOUNT-"]),
                    category=values["-CATEGORY-"],
                    transaction_type=transaction_type,
                    date=transaction_date
                )
                if transaction_type == "income":
                    manager.create_income(transaction)
                else:
                    manager.create_expense(transaction)
                sg.popup("Transacción registrada correctamente.")
                break
            except (ValueError, TypeError, ArithmeticError) as error:
                sg.popup_error(str(error))

    window.close()


def edit_category_dialog(manager):
    categories = manager.get_categories()

    if not categories:
        sg.popup_error("No hay categorías para editar.")
        return

    layout = [
        [sg.Text("Selecciona una categoría:")],
        [
            sg.Combo(
                categories,
                key="-EDIT-CATEGORY-",
                readonly=True,
                size=(30, 1)
            )
        ],
        [sg.Text("Nuevo nombre:")],
        [sg.Input(key="-EDIT-NAME-", size=(32, 1))],
        [sg.Text("Nuevo color:")],
        [
            sg.Input(
                default_text="#FFFFFF",
                key="-EDIT-COLOR-",
                size=(12, 1)
            ),
            sg.ColorChooserButton(
                "Seleccionar color",
                target="-EDIT-COLOR-"
            )
        ],
        [
            sg.Button("Guardar cambios"),
            sg.Button("Cancelar")
        ]
    ]

    window = sg.Window(
        "Editar categoría",
        layout,
        modal=True,
        finalize=True
    )

    while True:
        event, values = window.read()

        if event in (sg.WIN_CLOSED, "Cancelar"):
            break

        if event == "Guardar cambios":
            category = values["-EDIT-CATEGORY-"]
            new_name = values["-EDIT-NAME-"]
            new_color = values["-EDIT-COLOR-"]

            if category is None:
                sg.popup_error("Selecciona una categoría.")
                continue

            try:
                manager.update_category(
                    category,
                    new_name,
                    new_color
                )

                sg.popup("Categoría actualizada correctamente.")
                break

            except (ValueError, TypeError) as error:
                sg.popup_error(str(error))

    window.close()

