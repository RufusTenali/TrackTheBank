from pathlib import Path

import pandas as pd


def load_transaction_file(file_path: str) -> pd.DataFrame:
    """Load an Excel or CSV transaction file into a DataFrame."""
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    if path.suffix.lower() in {".xlsx", ".xls"}:
        return pd.read_excel(path)

    if path.suffix.lower() == ".csv":
        return pd.read_csv(path)

    raise ValueError("Unsupported file type. Use .csv or .xlsx")
