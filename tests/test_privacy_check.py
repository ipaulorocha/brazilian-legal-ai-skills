import contextlib
import io
import tempfile
import unittest
from pathlib import Path

from privacy_check import main, scan


class PrivacyCheckTests(unittest.TestCase):
    def test_plain_synthetic_text(self):
        self.assertEqual(scan("Exemplo fictício, sem identificadores."), [])

    def test_categories_and_line_numbers(self):
        # Deliberately artificial examples; not validated identifiers.
        result = scan("Texto\n000.000.000-00\n0000000-00.0000.0.00.0000")
        self.assertEqual(result, [(2, "CPF-like"), (3, "CNJ-case-like")])

    def test_multiple_categories(self):
        self.assertEqual(scan("000.000.000-00 example@example.invalid"),
                         [(1, "CPF-like"), (1, "email")])

    def test_cli_does_not_print_values(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "example.txt"
            path.write_text("000.000.000-00", encoding="utf-8")
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                status = main([str(path)])
            self.assertEqual(status, 1)
            self.assertIn("CPF-like", output.getvalue())
            self.assertNotIn("000.000.000-00", output.getvalue())

    def test_clean_cli(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "example.txt"
            path.write_text("Exemplo fictício.", encoding="utf-8")
            with contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(main([str(path)]), 0)
