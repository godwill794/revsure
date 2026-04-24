import pandas as pd
from backend.utils import detect_amount_column


def detect_anomalies(df):
    df = df.copy()

    # Initialize anomaly columns
    df["anomaly_flag"] = False
    df["anomaly_reason"] = ""

    # Detect correct amount column dynamically
    amount_col = detect_amount_column(df)

    # Ensure numeric safety
    df[amount_col] = pd.to_numeric(df[amount_col], errors="coerce").fillna(0)

    # Statistical baseline
    mean_amount = df[amount_col].mean()
    std_amount = df[amount_col].std()

    upper_limit = mean_amount + (2 * std_amount)

    # Detect anomalies
    for i, row in df.iterrows():
        reasons = []

        # High value anomaly
        if row[amount_col] > upper_limit:
            reasons.append("High amount spike")

        # Unmatched transaction anomaly
        if "status" in df.columns and row.get("status") == "UNMATCHED":
            reasons.append("Unmatched transaction")

        if reasons:
            df.at[i, "anomaly_flag"] = True
            df.at[i, "anomaly_reason"] = ", ".join(reasons)

    return df