"""Exercise local execution with the repository's bundled customer files."""
from pathlib import Path
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class LocalExecutionTests(unittest.TestCase):
    def test_foreign_working_directory_and_repeat_run(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            project = root / "project"
            caller = root / "caller"
            project.mkdir()
            caller.mkdir()
            shutil.copy2(ROOT / "data_cleaning_project.py", project)
            for index in range(1, 4):
                shutil.copy2(ROOT / f"only_wood_customer_us_{index}.csv", project)
            for _ in range(2):
                result = subprocess.run(
                    [sys.executable, str(project / "data_cleaning_project.py")],
                    cwd=caller, capture_output=True, text=True,
                )
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertFalse((caller / "data_ready.db").exists())
                with sqlite3.connect(project / "data_ready.db") as connection:
                    count = connection.execute("SELECT COUNT(*) FROM customers").fetchone()[0]
                    self.assertEqual(count, 29491)
                    columns = {row[1] for row in connection.execute("PRAGMA table_info(customers)")}
                    self.assertTrue({"Gender", "FirstName", "LastName", "Email",
                                     "Age", "City", "Country"} <= columns)


if __name__ == "__main__":
    unittest.main()
