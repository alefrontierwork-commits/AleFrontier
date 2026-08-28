from pathlib import Path
import subprocess
import sys


def test_data_cleaning_toolkit_formula_parity() -> None:
    repository = Path(__file__).resolve().parents[1]
    test_script = repository / "products" / "01-data-cleaning-toolkit" / "test_formula_parity.py"
    subprocess.run([sys.executable, str(test_script)], cwd=repository, check=True)
