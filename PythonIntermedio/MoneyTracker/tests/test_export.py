
import unittest
import tempfile
import csv

from pathlib import Path
from datetime import date
from decimal import Decimal

from models.category import Category
from models.transaction import Transaction

from export import export_transactions_to_csv


class TestExport(unittest.TestCase):

    def setUp(self):
        self.category = Category("Trabajo")

        self.transaction = Transaction(
            title="Salario",
            amount=Decimal("500000"),
            category=self.category,
            transaction_type="income",
            date=date(2026, 12, 9)
        )

    def test_export_transactions_to_csv(self):

        with tempfile.TemporaryDirectory() as temp_dir:

            file_path = Path(temp_dir) / "movimientos.csv"

            export_transactions_to_csv(
                [self.transaction],
                Decimal("500000"),
                Decimal("0"),
                Decimal("500000"),
                str(file_path)
            )

            self.assertTrue(file_path.exists())

            with open(
                file_path,
                mode="r",
                encoding="utf-8-sig",
                newline=""
            ) as file:

                rows = list(csv.reader(file))

            self.assertEqual(
                rows[0],
                ["Fecha", "Título", "Monto", "Categoría", "Tipo"]
            )

            self.assertEqual(
                rows[1],
                [
                    "09/12/2026",
                    "Salario",
                    "500000",
                    "Trabajo",
                    "income"
                ]
            )

            self.assertEqual(rows[3], ["RESUMEN FINANCIERO"])
            self.assertEqual(rows[4], ["Total de ingresos", "500000"])
            self.assertEqual(rows[5], ["Total de gastos", "0"])
            self.assertEqual(rows[6], ["Balance final", "500000"])

    def test_export_empty_transactions(self):

        with tempfile.TemporaryDirectory() as temp_dir:

            file_path = Path(temp_dir) / "vacio.csv"

            export_transactions_to_csv(
                [],
                Decimal("0"),
                Decimal("0"),
                Decimal("0"),
                str(file_path)
            )

            self.assertTrue(file_path.exists())

            with open(
                file_path,
                mode="r",
                encoding="utf-8-sig",
                newline=""
            ) as file:

                rows = list(csv.reader(file))

            self.assertEqual(len(rows), 6)
            self.assertEqual(rows[1:], [
                [],
                ["RESUMEN FINANCIERO"],
                ["Total de ingresos", "0"],
                ["Total de gastos", "0"],
                ["Balance final", "0"]
            ])

    def test_export_invalid_path(self):
        with tempfile.TemporaryDirectory() as temp_dir:

            invalid_path = (
                Path(temp_dir) / "carpeta_inexistente" / "archivo.csv"
            )

            with self.assertRaises(OSError):
                export_transactions_to_csv(
                    [self.transaction],
                    Decimal("500000"),
                    Decimal("0"),
                    Decimal("500000"),
                    str(invalid_path)
                )

if __name__ == "__main__":
    unittest.main()
