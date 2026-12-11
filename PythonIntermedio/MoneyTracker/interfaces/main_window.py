import FreeSimpleGUI as sg

sg.theme("LightGrey1")

def format_transaction_colors(transactions):
    """Generate row colors based on transaction category colors."""
    row_colors = []

    for index, transaction in enumerate(transactions):
        background_color = transaction.category.color

        try:
            hex_color = background_color.lstrip("#")
            if len(hex_color) != 6:
                raise ValueError("Invalid hexadecimal color.")

            red = int(hex_color[0:2], 16)
            green = int(hex_color[2:4], 16)
            blue = int(hex_color[4:6], 16)
            brightness = (
                0.299 * red +
                0.587 * green +
                0.114 * blue
            )

            text_color = ("#000000" if brightness > 186 else "#FFFFFF")

        except (ValueError, TypeError, AttributeError):
            background_color = "#FFFFFF"
            text_color = "#000000"

        row_colors.append((index, text_color, background_color))

    return row_colors

def format_transactions(transactions):
    """Format transaction objects into rows for the GUI table."""
    rows = []

    for transaction in transactions:
        rows.append([
            transaction.title,
            f"₡{transaction.amount:,.2f}",
            transaction.category.name,
            transaction.transaction_type,
            transaction.date.strftime("%d/%m/%Y")
        ])

    return rows

def create_summary_section(income, expenses, balance):
    """Create the financial summary section."""
    return [
        [
            sg.Text(
                "Balance:",
                font=("Arial", 11, "bold")
            ),
            sg.Text(
                f"₡{balance:,.2f}",
                key="-BALANCE-",
                font=("Arial", 11, "bold"),
                text_color="#198754"
            ),
            sg.Text(
                "Ingresos:",
                font=("Arial", 11, "bold")
            ),
            sg.Text(
                f"₡{income:,.2f}",
                key="-INCOME-",
                text_color="#198754"
            ),
            sg.Text(
                "Gastos:",
                font=("Arial", 11, "bold")
            ),
            sg.Text(
                f"₡{expenses:,.2f}",
                key="-EXPENSES-",
                text_color="#DC3545"
            )
        ],
        [sg.HorizontalSeparator()]
    ]

def create_filter_section():
    """Create the transaction date filter section."""
    return [
        [
            sg.Text(
                "Filtrar movimientos por fecha",
                font=("Arial", 12, "bold")
            )
        ],
        [
            sg.Text("Fecha inicial:"),
            sg.Input(
                key="-START-DATE-",
                size=(12, 1)
            ),
            sg.CalendarButton(
                "📅",
                target="-START-DATE-",
                format="%d/%m/%Y",
                locale="es_CR"
            ),
            sg.Text("Fecha final:"),
            sg.Input(
                key="-END-DATE-",
                size=(12, 1)
            ),
            sg.CalendarButton(
                "📅",
                target="-END-DATE-",
                format="%d/%m/%Y",
                locale="es_CR"
            ),
            sg.Button("Filtrar"),
            sg.Button("Mostrar todas")
        ],
        [sg.HorizontalSeparator()]
    ]

def create_transaction_table(transactions, transaction_colors):
    """Create the transaction table."""
    return [
        [
            sg.Text(
                "Transacciones registradas",
                font=("Arial", 12, "bold")
            )
        ],
        [
            sg.Table(
                values=transactions,
                headings=[
                    "Título",
                    "Monto",
                    "Categoría",
                    "Tipo",
                    "Fecha"
                ],
                key="-TRANSACTIONS-",
                auto_size_columns=True,
                expand_x=True,
                expand_y=True,
                justification="center",
                row_colors=transaction_colors,
                num_rows=12,
                alternating_row_color="#F3F6F8"
            )
        ]
    ]

def create_action_buttons():
    """Create the category and transaction action buttons."""
    return [
        [
            sg.Button(
                "Agregar categoría",
                button_color=("white", "#198754")
            ),
            sg.Button(
                "Editar categoría",
                button_color=("white", "#6C757D")
            ),
            sg.Button(
                "Agregar ingreso",
                button_color=("white", "#198754")
            ),
            sg.Button(
                "Agregar gasto",
                button_color=("white", "#DC3545")
            )
        ]
    ]

def create_export_section():
    """Create the CSV export section."""
    return [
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
            sg.Button(
                "Exportar CSV",
                button_color=("white", "#198754")
            ),
            sg.Button(
                "Salir",
                button_color=("white", "#495057")
            )
        ]
    ]

def create_main_window(manager):
    """Build and return the main application window."""
    income = manager.calculate_income()
    expenses = manager.calculate_expenses()
    balance = manager.calculate_balance()

    manager_transactions = manager.get_transactions()

    transactions = format_transactions(manager_transactions)

    transaction_colors = format_transaction_colors(
        manager_transactions
    )

    layout = [
        [
            sg.Text(
                "GESTOR DE FINANZAS PERSONALES",
                font=("Arial", 20, "bold"),
                text_color="#263746",
                background_color="#F3F6F8",
                pad=((10, 10), (15, 15))
            )
        ],

        *create_summary_section(income, expenses, balance),

        *create_filter_section(),

        *create_transaction_table(
            transactions,
            transaction_colors
        ),

        [sg.HorizontalSeparator()],

        *create_action_buttons(),

        *create_export_section()
    ]

    return sg.Window(
        "Gestor de Finanzas Personales",
        layout,
        size=(950, 600),
        resizable=True,
        background_color="#F3F6F8",
        finalize=True
    )
