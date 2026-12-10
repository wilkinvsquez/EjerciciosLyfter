
import FreeSimpleGUI as sg


def format_transaction_colors(transactions):
    row_colors = []

    for index, transaction in enumerate(transactions):
        color = transaction.category.color
        try:
            hex_color = color.lstrip("#")
            red = int(hex_color[0:2], 16)
            green = int(hex_color[2:4], 16)
            blue = int(hex_color[4:6], 16)
            brightness = (
                0.299 * red +
                0.587 * green +
                0.114 * blue
            )
            text_color = "#000000" if brightness > 186 else "#FFFFFF"
        except (ValueError, TypeError):
            color = "#FFFFFF"
            text_color = "#000000"
        row_colors.append((index, text_color, color))
    return row_colors

def create_main_window(manager):
    income = manager.calculate_income()
    expenses = manager.calculate_expenses()
    balance = manager.calculate_balance()

    transactions = format_transactions(manager.get_transactions())
    transaction_colors = format_transaction_colors(
    manager.get_transactions()
)
    layout = [
        [sg.Text("GESTOR DE FINANZAS PERSONALES", font=("Arial", 18, "bold"))],
        [sg.Text("Balance:"), sg.Text(f"₡{balance:,.2f}", key="-BALANCE-")],
        [sg.Text("Ingresos:"), sg.Text(f"₡{income:,.2f}", key="-INCOME-")],
        [sg.Text("Gastos:"), sg.Text(f"₡{expenses:,.2f}", key="-EXPENSES-")],
        [sg.HorizontalSeparator()],
        [sg.Text("Filtrar movimientos por fecha")],
        [
            sg.Text("Fecha inicial (dd/mm/yyyy):"),
            sg.Input(key="-START-DATE-", size=(12, 1)),
            sg.CalendarButton(
                "📅",
                target="-START-DATE-",
                format="%d/%m/%Y",
                locale="es_CR"
            ),

            sg.Text("Fecha final (dd/mm/yyyy):"),
            sg.Input(key="-END-DATE-", size=(12, 1)),
            sg.CalendarButton(
                "📅",
                target="-END-DATE-",
                format="%d/%m/%Y",
                locale="es_CR"
            ),

            sg.Button("Filtrar"),
            sg.Button("Mostrar todas")
        ],
        [sg.Text("Transacciones registradas")],

        [sg.Table(
            values=transactions,
            headings=["Título", "Monto", "Categoría", "Tipo", "Fecha"],
            key="-TRANSACTIONS-",
            auto_size_columns=True,
            expand_x=True,
            expand_y=True,
            justification="center",
            row_colors=transaction_colors,
        )],

        [
            sg.Button("Agregar categoría"),
            sg.Button("Agregar ingreso"),
            sg.Button("Agregar gasto"),
            [
                sg.Text("Guardar exportación:"),
                sg.Input(
                    default_text="",
                    key="-CSV-PATH-",
                    size=(35, 1)
                ),
                sg.FolderBrowse(
                    "Seleccionar carpeta...",
                    target="-CSV-PATH-"
                ),
                sg.Button("Exportar a CSV")
            ],
            sg.Button("Salir")
        ]
    ]

    return sg.Window(
        "Gestor de Finanzas Personales",
        layout,
        size=(850, 550),
        resizable=True
    )

def format_transactions(transactions):
    rows = []

    for transaction in transactions:
        rows.append([
            transaction.title,
            f"₡{transaction.amount:,.2f}",
            transaction.category.name,
            transaction.transaction_type,
            str(transaction.date)
        ])

    return rows
