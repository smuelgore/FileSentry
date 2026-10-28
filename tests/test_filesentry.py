import contextlib
import io
import tempfile
import unittest
from pathlib import Path

from FileSentry.filesentry import scan_directory


class ScanDirectoryTests(unittest.TestCase):
    def test_reports_empty_file(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            folder = Path(temporary_directory)
            (folder / "empty.txt").write_bytes(b"")
            output = io.StringIO()

            with contextlib.redirect_stdout(output):
                errors = scan_directory(folder, 1)

            self.assertEqual(errors, 0)
            self.assertIn("empty.txt", output.getvalue())
            self.assertIn("1 empty file(s)", output.getvalue())

    def test_threshold_is_inclusive(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            folder = Path(temporary_directory)
            threshold_bytes = 10
            (folder / "threshold.bin").write_bytes(b"x" * threshold_bytes)
            output = io.StringIO()

            with contextlib.redirect_stdout(output):
                errors = scan_directory(folder, threshold_bytes / (1024 * 1024))

            self.assertEqual(errors, 0)
            self.assertIn("threshold.bin", output.getvalue())

    def test_invalid_directory_returns_error(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            missing = Path(temporary_directory) / "missing"
            output = io.StringIO()

            with contextlib.redirect_stdout(output):
                errors = scan_directory(missing, 1)

            self.assertEqual(errors, 1)
            self.assertIn("not a valid directory", output.getvalue())


if __name__ == "__main__":
    unittest.main()
