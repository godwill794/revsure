import streamlit as st
import pandas as pd

from backend.services.ingestion import load_bank_data, load_nibss_data
from backend.reconciliation import run_full_reconciliation

st.set_page_config(page_title="RevSure MVP", layout="wide")

st.title("💰 RevSure - Reconciliation & Leakage Detector")

# ---------------------------
# DONATION SECTION (TOP)
# ---------------------------

if "show_donate" not in st.session_state:
    st.session_state.show_donate = False

col_a, col_b = st.columns([1, 5])

with col_a:
    if st.button("❤️ Donate"):
        st.session_state.show_donate = not st.session_state.show_donate

with col_b:
    if st.session_state.show_donate:
        st.success("🙏 Support the Developer")

        st.markdown("""
        <div style="padding:15px; border-radius:10px; background-color:#1e1e1e; color:white;">
        <h4>💰 Bank Details</h4>
        <p><b>Account Name:</b> Ezeoka Ebuka</p>
        <p><b>Account Number:</b> 2117764101</p>
        <p><b>Bank:</b> Zenith Bank</p>
        </div>
        """, unsafe_allow_html=True)

# ---------------------------
# SIDEBAR
# ---------------------------

st.sidebar.header("Upload Files")

bank_file = st.sidebar.file_uploader("Upload Bank Statement (CSV/XLSX)")
nibss_file = st.sidebar.file_uploader("Upload NIBSS Data (CSV/XLSX)")

# ---------------------------
# MAIN APP LOGIC
# ---------------------------

if bank_file and nibss_file:

    bank_df = load_bank_data(bank_file)
    nibss_df = load_nibss_data(nibss_file)

    st.subheader("📊 Raw Data Preview")

    col1, col2 = st.columns(2)

    with col1:
        st.write("Bank Data")
        st.dataframe(bank_df.head())

    with col2:
        st.write("NIBSS Data")
        st.dataframe(nibss_df.head())

    if st.button("Run Reconciliation"):

        bank_result, nibss_result = run_full_reconciliation(bank_df, nibss_df)

        st.success("Reconciliation Complete")

        st.subheader("🔁 Bank Results")
        st.dataframe(bank_result)

        st.subheader("🔁 NIBSS Results")
        st.dataframe(nibss_result)

        leakage = bank_result[bank_result["status"] == "UNMATCHED"]

        st.subheader("⚠️ Potential Revenue Leakage")
        st.write(f"Total Unmatched Transactions: {len(leakage)}")
        st.dataframe(leakage)

else:
    st.info("Upload both Bank and NIBSS files to begin reconciliation")