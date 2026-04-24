import pandas as pd
from backend.utils import normalize_columns

def load_file(file):
    file_name = file.name.lower()

    if file_name.endswith(".csv"):
        df = pd.read_csv(file)

    elif file_name.endswith(".xlsx") or file_name.endswith(".xls"):
        df = pd.read_excel(file)

    else:
        raise ValueError("Unsupported file format")

    df = normalize_columns(df)
    return df


def load_bank_data(file):
    df = load_file(file)
    return df


def load_nibss_data(file):
    df = load_file(file)
    return df