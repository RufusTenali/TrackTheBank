import pandas as pd


def summarize_by_category(df: pd.DataFrame, category_column: str, amount_column: str) -> pd.DataFrame:
    """Return spending totals grouped by category."""
    if category_column not in df.columns or amount_column not in df.columns:
        raise ValueError("Category or amount column not found in data frame.")

    grouped = df.groupby(category_column)[amount_column].sum().reset_index()
    grouped = grouped.sort_values(amount_column, ascending=False)
    return grouped


def find_excess_spending(df: pd.DataFrame, category_column: str, amount_column: str) -> pd.DataFrame:
    """Detect categories with above-average spending."""
    grouped = summarize_by_category(df, category_column, amount_column)
    average = grouped[amount_column].mean()
    return grouped[grouped[amount_column] > average]
