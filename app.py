
import streamlit as st
import pandas as pd
import numpy as np
import math
from datetime import date

# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Loan Wise | Financial Analytics",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================================
# DESIGN SYSTEM
# =====================================================

st.markdown("""
<style>

.stApp {
    background-color: #F4F6FB;
    color: #172033;
}

[data-testid="stSidebar"] {
    background-color: #111827;
}

[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

.main-title {
    font-size: 38px;
    font-weight: 800;
    color: #172554;
    letter-spacing: -1px;
}

.subtitle {
    color: #64748B;
    font-size: 16px;
}

.hero {
    background: linear-gradient(120deg, #111827, #273C75);
    padding: 45px 35px;
    border-radius: 18px;
    color: white;
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 42px;
    font-weight: 800;
}

.hero p {
    color: #DCE5F5;
    font-size: 17px;
}

.metric-card {
    background: white;
    padding: 22px;
    border-radius: 14px;
    border: 1px solid #E2E8F0;
    box-shadow: 0 3px 12px rgba(15,23,42,0.04);
}

.metric-label {
    color: #64748B;
    font-size: 13px;
}

.metric-value {
    color: #172554;
    font-size: 26px;
    font-weight: 800;
}

.section-title {
    color: #172554;
    font-size: 24px;
    font-weight: 750;
}

div.stButton > button {
    background-color: #4F46E5;
    color: white;
    border: none;
    border-radius: 9px;
    padding: 10px 18px;
    font-weight: 600;
}

div.stButton > button:hover {
    background-color: #3730A3;
    color: white;
}

[data-testid="stMetric"] {
    background: white;
    padding: 16px;
    border-radius: 12px;
    border: 1px solid #E2E8F0;
}

h1, h2, h3 {
    color: #172554;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# SESSION STATE
# =====================================================

if "applications" not in st.session_state:
    st.session_state.applications = []

if "payments" not in st.session_state:
    st.session_state.payments = []

if "documents" not in st.session_state:
    st.session_state.documents = []

if "terms_accepted" not in st.session_state:
    st.session_state.terms_accepted = False


# =====================================================
# FINANCIAL FUNCTIONS
# =====================================================

def calculate_emi(principal, annual_rate, months):

    if months <= 0:
        return 0

    monthly_rate = annual_rate / 12 / 100

    if monthly_rate == 0:
        return principal / months

    return (
        principal * monthly_rate *
        (1 + monthly_rate) ** months
    ) / (
        (1 + monthly_rate) ** months - 1
    )


def calculate_amortization(principal, annual_rate, months):

    emi = calculate_emi(principal, annual_rate, months)
    balance = principal
    monthly_rate = annual_rate / 1200

    records = []

    for month in range(1, months + 1):

        interest = balance * monthly_rate
        principal_paid = emi - interest
        balance -= principal_paid

        if balance < 0:
            balance = 0

        records.append({
            "Month": month,
            "EMI": round(emi, 2),
            "Principal": round(principal_paid, 2),
            "Interest": round(interest, 2),
            "Remaining Balance": round(balance, 2)
        })

    return pd.DataFrame(records)


def format_pkr(value):
    return f"PKR {value:,.2f}"


# =====================================================
# SIDEBAR NAVIGATION
# =====================================================

st.sidebar.markdown("# 🏦 LOAN WISE")
st.sidebar.caption("Smart Financial Analytics Platform")

st.sidebar.markdown("---")

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Home",
        "Executive Overview",
        "Applicant & Eligibility",
        "EMI & Loan Simulator",
        "Amortization Schedule",
        "Numerical & Math Lab",
        "KYC Verification",
        "Document Vault",
        "Terms & APR Disclosure",
        "Application Workflow",
        "Repayment & Receipts",
        "Bank Comparison"
    ]
)

st.sidebar.markdown("---")
st.sidebar.caption("Financial Analytics Project")
st.sidebar.caption("Loan Wise | 2026")


# =====================================================
# HOME / LANDING PAGE
# =====================================================

if page == "Home":

    st.markdown("""
    <div class="hero">
        <h1>🏦 LOAN WISE</h1>
        <p><b>Smart Loan Analysis & Decision Intelligence</b></p>
        <p>
        Welcome to Loan Wise, a financial analytics platform
        designed to simplify loan evaluation, EMI simulation,
        mathematical analysis and intelligent financial
        decision-making.
        </p>
        <br>
        <p>FINANCIAL ANALYTICS PROJECT</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("## Welcome to Loan Wise")

    st.write(
        "A financial decision-support platform that helps "
        "users understand loan costs, repayment structures "
        "and financial affordability."
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.info("📊 **Financial Analysis**\n\nEvaluate loan costs and repayment.")

    with col2:
        st.info("🧮 **Mathematical Models**\n\nCalculate EMI and interest.")

    with col3:
        st.info("🏦 **Bank Comparison**\n\nCompare different loan offers.")

    st.markdown("---")
    st.markdown("### Start Exploring")

    if st.button("Open Executive Overview"):
        st.session_state.home_navigation = True
        st.info("Select Executive Overview from the sidebar.")


# =====================================================
# EXECUTIVE OVERVIEW
# =====================================================

elif page == "Executive Overview":

    st.markdown('<p class="main-title">Executive Overview</p>',
                unsafe_allow_html=True)

    st.markdown(
        '<p class="subtitle">Financial performance and loan analytics dashboard</p>',
        unsafe_allow_html=True
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Applications", len(st.session_state.applications))

    with col2:
        st.metric("Payments Recorded", len(st.session_state.payments))

    with col3:
        st.metric("Documents", len(st.session_state.documents))

    with col4:
        st.metric("Platform", "Active")

    st.markdown("---")
    st.subheader("Platform Overview")

    overview = pd.DataFrame({
        "Module": [
            "Loan Simulation",
            "Mathematical Analysis",
            "Bank Comparison",
            "Application Management"
        ],
        "Purpose": [
            "Calculate monthly EMI",
            "Analyze financial behavior",
            "Compare interest rates",
            "Track loan applications"
        ],
        "Status": ["Available"] * 4
    })

    st.dataframe(overview, use_container_width=True, hide_index=True)


# =====================================================
# APPLICANT & ELIGIBILITY
# =====================================================

elif page == "Applicant & Eligibility":

    st.markdown('<p class="main-title">Applicant & Eligibility</p>',
                unsafe_allow_html=True)

    with st.form("applicant_form"):

        name = st.text_input("Applicant Full Name")
        cnic = st.text_input("CNIC Number (13 digits)")
        income = st.number_input("Monthly Income (PKR)", min_value=0)
        expenses = st.number_input("Monthly Expenses (PKR)", min_value=0)
        employment = st.selectbox(
            "Employment Type",
            ["Salaried", "Self Employed", "Business Owner", "Other"]
        )

        loan_amount = st.number_input(
            "Requested Loan Amount (PKR)",
            min_value=0
        )

        submitted = st.form_submit_button("Evaluate Applicant")

    if submitted:

        if not name.strip():
            st.error("Please enter applicant name.")

        elif not cnic.isdigit() or len(cnic) != 13:
            st.error("Enter a valid 13-digit CNIC format.")

        elif income <= 0:
            st.error("Monthly income must be greater than zero.")

        else:

            disposable = income - expenses
            ratio = (expenses / income) * 100

            st.success("Applicant information recorded.")

            st.metric("Disposable Income", format_pkr(disposable))
            st.metric("Expense-to-Income Ratio", f"{ratio:.2f}%")

            if disposable > 0:
                st.info(
                    "Positive disposable income. Further credit "
                    "assessment is required."
                )
            else:
                st.warning(
                    "Expenses equal or exceed income. "
                    "Review affordability carefully."
                )

            st.session_state.applications.append({
                "Name": name,
                "CNIC": cnic,
                "Income": income,
                "Expenses": expenses,
                "Employment": employment,
                "Loan": loan_amount,
                "Status": "Under Review"
            })


# =====================================================
# EMI & LOAN SIMULATOR
# =====================================================

elif page == "EMI & Loan Simulator":

    st.markdown('<p class="main-title">EMI & Loan Simulator</p>',
                unsafe_allow_html=True)

    st.write("Calculate monthly installments and total loan cost.")

    col1, col2 = st.columns(2)

    with col1:
        principal = st.number_input(
            "Loan Principal (PKR)",
            min_value=1000,
            value=500000,
            step=10000
        )

        rate = st.number_input(
            "Annual Interest Rate (%)",
            min_value=0.0,
            value=14.0,
            step=0.5
        )

    with col2:
        years = st.number_input(
            "Loan Duration (Years)",
            min_value=1,
            max_value=30,
            value=2
        )

        months = int(years * 12)

    if st.button("Calculate EMI"):

        emi = calculate_emi(principal, rate, months)
        total = emi * months
        interest = total - principal

        c1, c2, c3 = st.columns(3)

        c1.metric("Monthly EMI", format_pkr(emi))
        c2.metric("Total Payment", format_pkr(total))
        c3.metric("Total Interest", format_pkr(interest))

        st.markdown("### Loan Cost Breakdown")

        chart_data = pd.DataFrame({
            "Category": ["Principal", "Interest"],
            "Amount": [principal, interest]
        })

        st.bar_chart(chart_data.set_index("Category"))


# =====================================================
# AMORTIZATION SCHEDULE
# =====================================================

elif page == "Amortization Schedule":

    st.markdown('<p class="main-title">Amortization Schedule</p>',
                unsafe_allow_html=True)

    principal = st.number_input(
        "Principal Amount",
        min_value=1000,
        value=500000,
        key="am_principal"
    )

    rate = st.number_input(
        "Annual Rate (%)",
        min_value=0.0,
        value=14.0,
        key="am_rate"
    )

    months = st.number_input(
        "Duration (Months)",
        min_value=1,
        max_value=360,
        value=24,
        key="am_months"
    )

    schedule = calculate_amortization(
        principal, rate, int(months)
    )

    st.dataframe(
        schedule,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        "Download Amortization CSV",
        schedule.to_csv(index=False),
        file_name="loan_amortization.csv",
        mime="text/csv"
    )


# =====================================================
# NUMERICAL & MATH LAB
# =====================================================

elif page == "Numerical & Math Lab":

    st.markdown('<p class="main-title">Numerical & Math Lab</p>',
                unsafe_allow_html=True)

    st.subheader("1. Compound Interest")

    p = st.number_input("Initial Principal", min_value=1, value=500000)
    r = st.number_input("Annual Rate (%)", value=14.0)
    t = st.number_input("Time (Years)", min_value=1, value=2)

    n = st.selectbox(
        "Compounding Frequency",
        [1, 2, 4, 12, 365],
        format_func=lambda x: {
            1: "Yearly",
            2: "Half-Yearly",
            4: "Quarterly",
            12: "Monthly",
            365: "Daily"
        }[x]
    )

    compound = p * (1 + r / (100 * n)) ** (n * t)

    continuous = p * math.exp((r / 100) * t)

    st.metric("Compound Amount", format_pkr(compound))
    st.metric("Continuous Compounding", format_pkr(continuous))

    st.markdown("---")
    st.subheader("2. Investment Present Value")

    fv = st.number_input("Future Value", min_value=1, value=100000)
    discount = st.number_input("Discount Rate (%)", value=10.0)
    period = st.number_input("Periods", min_value=1, value=3)

    pv = fv / (1 + discount / 100) ** period

    st.metric("Present Value", format_pkr(pv))

    st.markdown("---")
    st.subheader("3. Mathematical Properties")

    st.write("EMI increases with principal, for fixed rate and duration.")
    st.write("EMI generally increases with interest rate.")
    st.write("Longer duration generally reduces EMI but increases total interest.")

    test_emi = calculate_emi(500000, 14, 24)
    test_emi_2 = calculate_emi(600000, 14, 24)

    st.write("Principal Monotonicity Test:")

    if test_emi_2 > test_emi:
        st.success("Passed: Higher principal produces higher EMI.")
    else:
        st.error("Test failed.")


# =====================================================
# KYC VERIFICATION
# =====================================================

elif page == "KYC Verification":

    st.markdown('<p class="main-title">KYC Verification</p>',
                unsafe_allow_html=True)

    st.warning(
        "This module performs a basic CNIC format check only. "
        "It does not connect to NADRA or verify identity."
    )

    cnic = st.text_input("Enter CNIC Number")

    if st.button("Check CNIC Format"):

        if cnic.isdigit() and len(cnic) == 13:
            st.success("CNIC format check passed.")
        else:
            st.error("Invalid format. Enter 13 digits.")


# =====================================================
# DOCUMENT VAULT
# =====================================================

elif page == "Document Vault":

    st.markdown('<p class="main-title">Document Vault</p>',
                unsafe_allow_html=True)

    st.write("Upload supporting loan documents.")

    uploaded = st.file_uploader(
        "Upload Document",
        type=["pdf", "jpg", "jpeg", "png", "docx"]
    )

    if uploaded:

        st.success(f"Uploaded: {uploaded.name}")

        if st.button("Save Document Record"):
            st.session_state.documents.append({
                "Name": uploaded.name,
                "Size": uploaded.size
            })

    if st.session_state.documents:

        st.subheader("Document Records")
        st.dataframe(
            pd.DataFrame(st.session_state.documents),
            use_container_width=True,
            hide_index=True
        )


# =====================================================
# TERMS & APR DISCLOSURE
# =====================================================

elif page == "Terms & APR Disclosure":

    st.markdown('<p class="main-title">Terms & APR Disclosure</p>',
                unsafe_allow_html=True)

    st.subheader("Loan Terms")

    st.write("""
    1. Loan calculations are estimates based on entered values.

    2. Actual bank terms may differ.

    3. Interest rate and duration affect total repayment.

    4. Additional charges and fees may apply.

    5. Applicants should review all loan conditions before accepting.
    """)

    st.markdown("---")

    accepted = st.checkbox(
        "I have read and understood the displayed terms.",
        value=st.session_state.terms_accepted
    )

    if st.button("Accept Terms"):

        if accepted:
            st.session_state.terms_accepted = True
            st.success("Terms accepted for this session.")
        else:
            st.error("Please check the agreement box first.")

    st.caption(
        "This is a demonstration disclosure, not a legal contract."
    )


# =====================================================
# APPLICATION WORKFLOW
# =====================================================

elif page == "Application Workflow":

    st.markdown('<p class="main-title">Application Workflow</p>',
                unsafe_allow_html=True)

    st.write("Track loan application records.")

    if st.session_state.applications:

        df = pd.DataFrame(st.session_state.applications)

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        selected = st.selectbox(
            "Select Application",
            range(len(st.session_state.applications)),
            format_func=lambda i: st.session_state.applications[i]["Name"]
        )

        if st.button("Mark Selected Application as Reviewed"):

            st.session_state.applications[selected]["Status"] = "Reviewed"
            st.success("Application marked as reviewed.")

    else:

        st.info("No applications have been submitted yet.")


# =====================================================
# REPAYMENT & RECEIPTS
# =====================================================

elif page == "Repayment & Receipts":

    st.markdown('<p class="main-title">Repayment & Receipts</p>',
                unsafe_allow_html=True)

    st.write("Record a sample repayment for demonstration.")

    with st.form("payment_form"):

        borrower = st.text_input("Borrower Name")

        amount = st.number_input(
            "Payment Amount (PKR)",
            min_value=1,
            value=10000
        )

        payment_date = st.date_input("Payment Date", value=date.today())

        payment_method = st.selectbox(
            "Payment Method",
            ["Bank Transfer", "Cash", "Online Payment"]
        )

        payment_submit = st.form_submit_button("Record Payment")

    if payment_submit:

        if borrower.strip():

            st.session_state.payments.append({
                "Borrower": borrower,
                "Amount": amount,
                "Date": str(payment_date),
                "Method": payment_method
            })

            st.success("Payment record saved for demonstration.")

        else:
            st.error("Enter borrower name.")

    if st.session_state.payments:

        st.subheader("Payment History")

        st.dataframe(
            pd.DataFrame(st.session_state.payments),
            use_container_width=True,
            hide_index=True
        )


# =====================================================
# BANK COMPARISON
# =====================================================

elif page == "Bank Comparison":

    st.markdown('<p class="main-title">Bank Comparison</p>',
                unsafe_allow_html=True)

    st.write(
        "Compare two hypothetical bank loan offers using "
        "the same principal and repayment duration."
    )

    principal = st.number_input(
        "Common Loan Amount (PKR)",
        min_value=1000,
        value=500000
    )

    months = st.number_input(
        "Common Duration (Months)",
        min_value=1,
        max_value=360,
        value=24
    )

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Bank A")

        bank_a = st.text_input("Bank Name A", "Bank A")
        rate_a = st.number_input("Annual Rate A (%)", value=12.0)

    with col2:

        st.subheader("Bank B")

        bank_b = st.text_input("Bank Name B", "Bank B")
        rate_b = st.number_input("Annual Rate B (%)", value=15.0)

    emi_a = calculate_emi(principal, rate_a, months)
    emi_b = calculate_emi(principal, rate_b, months)

    total_a = emi_a * months
    total_b = emi_b * months

    comparison = pd.DataFrame({
        "Parameter": [
            "Annual Interest Rate",
            "Monthly EMI",
            "Total Repayment",
            "Total Interest"
        ],
        bank_a: [
            f"{rate_a:.2f}%",
            format_pkr(emi_a),
            format_pkr(total_a),
            format_pkr(total_a - principal)
        ],
        bank_b: [
            f"{rate_b:.2f}%",
            format_pkr(emi_b),
            format_pkr(total_b),
            format_pkr(total_b - principal)
        ]
    })

    st.dataframe(
        comparison,
        use_container_width=True,
        hide_index=True
    )

    difference = abs(total_a - total_b)

    if total_a < total_b:
        st.success(
            f"{bank_a} has the lower calculated total repayment "
            f"by {format_pkr(difference)}."
        )

    elif total_b < total_a:
        st.success(
            f"{bank_b} has the lower calculated total repayment "
            f"by {format_pkr(difference)}."
        )

    else:
        st.info("Both offers have equal calculated repayments.")


# =====================================================
# FOOTER
# =====================================================

st.markdown("---")

st.markdown(
    """
    <div style="text-align:center; color:#64748B; padding:12px;">
        <b>LOAN WISE</b><br>
        Smart Loan Analysis & Decision Intelligence<br>
        Financial Analytics Project | 2026
    </div>
    """,
    unsafe_allow_html=True
)
