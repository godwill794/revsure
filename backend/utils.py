import pandas as pd

def normalize_columns(df):
    """
    Standardize column names across all bank/NIBSS files
    """
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )
    return df


def detect_amount_column(df):
    """
    Automatically detect amount-related column in messy financial datasets
    """
    possible = [
        "amount",
        "amt",
        "transaction_amount",
        "debit",
        "credit",
        "value"
    ]

    # direct match
    for col in df.columns:
        if col in possible:
            return col

    # fuzzy match fallback
    for col in df.columns:
        if "amount" in col or "amt" in col:
            return col

    raise KeyError(
        f"No amount column found. Available columns: {list(df.columns)}"
    )