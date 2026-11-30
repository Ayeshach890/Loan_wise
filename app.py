
import streamlit as st
import pandas as pd

from models import Applicant, Loan, LoanApplication, is_valid_cnic
from analysis import LoanMathematicalAnalyzer


# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Loan Wise | Financial Analytics",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================================
# 2. PROFESSIONAL DESIGN
# =====================================================

# =====================================================
# 2. PROFESSIONAL DESIGN
# =====================================================

st.markdown("""
<style>

.stApp {
    background: #0F172A;
    color: #F8FAFC;
}

[data-testid="stSidebar"] {
    background: #111827;
}

[data-testid="stSidebar"] * {
    font-size: 13px !important;
}

.block-container {
    padding-top: 1rem;
    padding-bottom: 0.5rem;
    padding-left: 2rem;
    padding-right: 2rem;
    max-width: 100%;
}

h1 {
    font-size: 25px !important;
}

h2 {
    font-size: 21px !important;
}

h3 {
    font-size: 17px !important;
}

p, label, span, li {
    font-size: 13px !important;
}

[data-testid="stMetric"] {
    background: #1E293B;
    padding: 10px;
    border: 1px solid #334155;
    border-radius: 9px;
}

[data-testid="stMetricValue"] {
    font-size: 20px !important;
}

[data-testid="stMetricLabel"] {
    font-size: 12px !important;
}

.stButton > button {
    font-size: 13px !important;
    padding: 5px 12px;
    border-radius: 7px;
}

input, textarea {
    font-size: 13px !important;
}

[data-testid="stDataFrame"] {
    font-size: 12px;
}

div[data-testid="stVerticalBlock"] {
    gap: 0.7rem;
}

hr {
    border-color: #334155;
}

</style>
""", unsafe_allow_html=True)
