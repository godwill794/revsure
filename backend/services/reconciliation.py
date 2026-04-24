import pandas as pd
from backend.utils import detect_amount_column

def reconcile(bank_df, nibss_df):

    bank_df = bank_df.copy()
    nibss_df = nibss_df.copy()

    bank_df["status"] = "UNMATCHED"
    nibss_df["status"] = "UNMATCHED"

    matched_bank = []
    matched_nibss = []

    # Detect amount columns safely
    bank_amount_col = detect_amount_column(bank_df)
    nibss_amount_col = detect_amount_column(nibss_df)

    # Detect date column safely (fallback approach)
    def detect_date_column(df):
        for col in df.columns:
            if "date" in col:
                return col
        return None

    bank_date_col = detect_date_column(bank_df)
    nibss_date_col = detect_date_column(nibss_df)

    for i, b_row in bank_df.iterrows():
        for j, n_row in nibss_df.iterrows():

            # 1. Match by transaction_id
            if (
                "transaction_id" in bank_df.columns and
                "transaction_id" in nibss_df.columns and
                b_row.get("transaction_id") == n_row.get("transaction_id")
            ):
                matched_bank.append(i)
                matched_nibss.append(j)
                break

            # 2. Match by amount + date (fallback logic)
            try:
                bank_amount = float(b_row.get(bank_amount_col, 0))
                nibss_amount = float(n_row.get(nibss_amount_col, 0))

                amount_match = abs(bank_amount - nibss_amount) < 1

                date_match = True
                if bank_date_col and nibss_date_col:
                    date_match = b_row.get(bank_date_col) == n_row.get(nibss_date_col)

                if amount_match and date_match:
                    matched_bank.append(i)
                    matched_nibss.append(j)
                    break

            except:
                continue

    bank_df.loc[matched_bank, "status"] = "MATCHED"
    nibss_df.loc[matched_nibss, "status"] = "MATCHED"

    return bank_df, nibss_df