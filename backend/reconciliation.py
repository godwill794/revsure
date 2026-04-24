from backend.services.reconciliation import reconcile
from backend.services.ai_anomaly import detect_anomalies

def run_full_reconciliation(bank_df, nibss_df):
    """
    Orchestrator pipeline:
    1. Match transactions
    2. Detect anomalies
    """

    # Step 1: reconciliation
    bank_result, nibss_result = reconcile(bank_df, nibss_df)

    # Step 2: anomaly detection
    bank_result = detect_anomalies(bank_result)
    nibss_result = detect_anomalies(nibss_result)

    return bank_result, nibss_result