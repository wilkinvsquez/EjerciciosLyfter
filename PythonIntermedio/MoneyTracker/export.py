import csv

def export_transactions_to_csv(
    transactions,
    total_income,
    total_expenses,
    balance,
    file_path
):
    try:
        with open(
            file_path,
            mode="w",
            newline="",
            encoding="utf-8-sig"
        ) as file:

            writer = csv.writer(file)

            # Encabezados
            writer.writerow([
                "Fecha",
                "Título",
                "Monto",
                "Categoría",
                "Tipo"
            ])

            # Transacciones
            for transaction in transactions:
                writer.writerow([
                    transaction.date.strftime("%d/%m/%Y"),
                    transaction.title,
                    str(transaction.amount),
                    transaction.category.name,
                    transaction.transaction_type
                ])

            # Resumen financiero
            writer.writerow([])
            writer.writerow(["RESUMEN FINANCIERO"])
            writer.writerow(["Total de ingresos", str(total_income)])
            writer.writerow(["Total de gastos", str(total_expenses)])
            writer.writerow(["Balance final", str(balance)])

    except OSError as error:
        raise OSError(
            f"No se pudo guardar el archivo CSV: {error}"
        )