
import streamlit as st
import pandas as pd

from models import Applicant, Loan, LoanApplication
from analysis import LoanMathematicalAnalyzer


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Loan Wise | Financial Analytics",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================================================
# DESIGN SYSTEM - CSS
# =========================================================

st.markdown("""
<style>

/* MAIN APP */
.stApp {
    background-color: #F4F7FC;
    color: #17233D;
    font-family: 'Segoe UI', sans-serif;
}

/* GLOBAL TEXT VISIBILITY */
html, body, [class*="css"] {
    color: #17233D;
}

p, label, span, li, small {
    color: #263650;
}

h1, h2, h3, h4, h5 {
    color: #14213D !important;
    font-weight: 700 !important;
}

/* SIDEBAR */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #101B36 0%, #17294B 100%);
}

section[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

section[data-testid="stSidebar"] .stRadio label {
    color: #FFFFFF !important;
    font-weight: 500;
}

section[data-testid="stSidebar"] button {
    background-color: #263B63 !important;
    color: white !important;
    border: 1px solid #435A83 !important;
}

/* BUTTONS */
.stButton > button {
    background: #243B67;
    color: #FFFFFF !important;
    border: none;
    border-radius: 9px;
    padding: 0.55rem 1.2rem;
    font-weight: 600;
    transition: 0.2s;
}

.stButton > button:hover {
    background: #405B91;
    color: #FFFFFF !important;
    border: none;
}

/* INPUTS */
.stTextInput input,
.stNumberInput input,
.stTextArea textarea {
    background-color: #FFFFFF !important;
    color: #17233D !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 7px;
}

.stTextInput input::placeholder,
.stTextArea textarea::placeholder {
    color: #718096 !important;
}

.stSelectbox div[data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    color: #17233D !important;
}

.stSelectbox div[data-baseweb="select"] span {
    color: #17233D !important;
}

.stNumberInput button {
    color: #17233D !important;
}

/* RADIO AND CHECKBOX */
.stRadio label,
.stCheckbox label {
    color: #263650 !important;
}

/* METRIC CARDS */
[data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #E0E7F0;
    border-radius: 12px;
    padding: 15px 17px;
    box-shadow: 0 3px 12px rgba(20, 35, 65, 0.05);
}

[data-testid="stMetricLabel"] {
    color: #52627A !important;
}

[data-testid="stMetricValue"] {
    color: #172B50 !important;
    font-weight: 750 !important;
}

[data-testid="stMetricDelta"] {
    color: #256D55 !important;
}

/* DATAFRAME AND TABLE */
[data-testid="stDataFrame"] {
    background: #FFFFFF;
    border: 1px solid #DCE4EF;
    border-radius: 10px;
}

[data-testid="stTable"] {
    color: #17233D !important;
}

/* CARDS */
.info-card {
    background: #FFFFFF;
    border: 1px solid #E0E7F0;
    border-radius: 13px;
    padding: 19px;
    margin-bottom: 12px;
    box-shadow: 0 3px 12px rgba(20, 35, 65, 0.04);
}

.info-card h3 {
    color: #172B50 !important;
    margin-top: 0;
    font-size: 18px;
}

.info-card p {
    color: #52627A !important;
    margin-bottom: 4px;
}

.info-value {
    color: #243B67 !important;
    font-size: 23px;
    font-weight: 700;
}

/* LANDING PAGE */
.hero {
    background: linear-gradient(125deg, #101B36 0%, #263D69 55%, #7463B8 100%);
    border-radius: 22px;
    padding: 65px 45px;
    color: #FFFFFF !important;
    margin-top: 12px;
    margin-bottom: 28px;
    box-shadow: 0 12px 35px rgba(16, 27, 54, 0.18);
}

.hero-title {
    color: #FFFFFF !important;
    font-size: 48px;
    font-weight: 800;
    letter-spacing: 1px;
    margin-bottom: 8px;
}

.hero-subtitle {
    color: #E0E7FF !important;
    font-size: 22px;
    font-weight: 600;
    margin-bottom: 22px;
}

.hero-description {
    color: #F0F3FF !important;
    font-size: 16px;
    line-height: 1.8;
    max-width: 720px;
}

.hero-tag {
    display: inline-block;
    background: rgba(255,255,255,0.15);
    border: 1px solid rgba(255,255,255,0.3);
    color: #FFFFFF !important;
    padding: 8px 15px;
    border-radius: 20px;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 1px;
    margin-top: 18px;
}

/* FEATURE CARDS */
.feature-card {
    background: #FFFFFF;
    border: 1px solid #E0E7F0;
    border-radius: 13px;
    padding: 20px;
    min-height: 145px;
    box-shadow: 0 3px 12px rgba(20, 35, 65, 0.04);
}

.feature-card h3 {
    color: #243B67 !important;
    font-size: 17px;
}

.feature-card p {
    color: #5B6B82 !important;
    font-size: 14px;
    line-height: 1.6;
}

/* SECTION LABEL */
.section-label {
    color: #52627A !important;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 1.4px;
    text-transform: uppercase;
    margin-bottom: 5px;
}

/* STATUS */
.status-good {
    background: #E5F5EC;
    color: #17643B !important;
    padding: 10px 14px;
    border-radius: 8px;
    font-weight: 600;
}

.status-warning {
    background: #FFF4DC;
    color: #875A0A !important;
    padding: 10px 14px;
    border-radius: 8px;
    font-weight: 600;
}

/* ALERTS */
[data-testid="stAlert"] {
    color: #17233D !important;
}

[data-testid="stAlert"] p {
    color: #263650 !important;
}

/* TABS */
button[data-baseweb="tab"] {
    color: #263650 !important;
}

/* DIVIDER */
hr {
    border-color: #DCE4EF;
}

/* FOOTER */
.footer {
    text-align: center;
    color: #718096 !important;
    font-size: 12px;
    padding: 25px 0 10px 0;
}

/* RESPONSIVE */
@media (max-width: 768px) {
    .hero {
        padding: 35px 23px;
    }

    .hero-title {
        font-size: 34px;
    }

    .hero-subtitle {
        font-size: 18px;
    }
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# HELPER FUNCTIONS
# =========================================================

def money(value):
    return f"PKR {value:,.2f}"


def calculate_emi(principal, annual_rate, months):
    """Annual rate must be provided as a decimal, e.g. 0.14."""
    if months <= 0:
        return 0

    monthly_rate = annual_rate / 12

    if monthly_rate == 0:
        return principal / months

    return (
        principal * monthly_rate * (1 + monthly_rate) ** months
    ) / (
        (1 + monthly_rate) ** months - 1
    )


def make_card(title, description, value=None):
    value_html = ""
    if value is not None:
        value_html = f'<div class="info-value">{value}</div>'

    st.markdown(
        f"""
        <div class="info-card">
            <h3>{title}</h3>
            <p>{description}</p>
            {value_html}
        </div>
        """,
        unsafe_allow_html=True
    )


def get_schedule_dataframe(schedule):
    rows = []

    for item in schedule:
        if isinstance(item, dict):
            rows.append(item)
        else:
            rows.append({
                "Month": getattr(item, "month", ""),
                "Opening Balance": getattr(item, "opening_balance", 0),
                "Payment": getattr(item, "payment", 0),
                "Principal Paid": getattr(item, "principal_paid", 0),
                "Interest Paid": getattr(item, "interest_paid", 0),
                "Remaining Balance": getattr(item, "remaining_balance", 0)
            })

    return pd.DataFrame(rows)


def get_receipts_dataframe(receipts):
    rows = []

    for receipt in receipts:
        rows.append({
            "Receipt ID": getattr(receipt, "receipt_id", ""),
            "Month": getattr(receipt, "month_number", ""),
            "Amount Paid": getattr(receipt, "amount_paid", 0)
        })

    return pd.DataFrame(rows)


# =========================================================
# SESSION STATE
# =========================================================

if "application" not in st.session_state:
    demo_applicant = Applicant(
        full_name="Demo Applicant",
        cnic="",
        monthly_income=150000,
        monthly_expenses=30000,
        existing_debt=15000,
        credit_score=700
    )

    demo_loan = Loan(
        principal=500000,
        annual_rate=0.14,
        months=24
    )

    st.session_state.application = LoanApplication(
        app_id="LN-2026-001",
        applicant=demo_applicant,
        loan=demo_loan
    )

if "nav" not in st.session_state:
    st.session_state.nav = "Welcome"

if "scenario_results" not in st.session_state:
    st.session_state.scenario_results = None

if "bank_comparison_results" not in st.session_state:
    st.session_state.bank_comparison_results = None


app = st.session_state.application
applicant = app.applicant
loan = app.loan


# =========================================================
# COMMON FINANCIAL CALCULATIONS
# =========================================================

emi = calculate_emi(
    loan.principal,
    loan.annual_rate,
    loan.months
)

total_payable = emi * loan.months
total_interest = total_payable - loan.principal

schedule = loan.generate_schedule()
schedule_df = get_schedule_dataframe(schedule)

monthly_income = applicant.monthly_income
monthly_expenses = applicant.monthly_expenses
existing_debt = applicant.existing_debt

disposable_income = monthly_income - monthly_expenses - existing_debt

analyzer = LoanMathematicalAnalyzer()


# =========================================================
# SIDEBAR NAVIGATION
# =========================================================

st.sidebar.markdown("""
<div style="text-align:center; padding:15px 5px 20px 5px;">
    <div style="font-size:35px;">🏦</div>
    <div style="font-size:24px; font-weight:800; color:white;">
        LOAN WISE
    </div>
    <div style="font-size:11px; color:#C6D2EA;">
        FINANCIAL ANALYTICS PLATFORM
    </div>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("---")

screens = [
    "Welcome",
    "Executive Overview",
    "Applicant & Eligibility",
    "EMI & Loan Simulator",
    "Amortization Schedule",
    "Numerical & Math Lab",
    "Loan Affordability Analysis",
    "Financial Scenario Analysis",
    "Terms & APR Disclosure",
    "Application Workflow",
    "Repayment & Receipts",
    "Bank Comparison"
]

selected_screen = st.sidebar.radio(
    "NAVIGATION",
    screens,
    key="nav"
)

st.sidebar.markdown("---")

st.sidebar.markdown("### Application Details")
st.sidebar.caption(f"Application ID: {app.app_id}")
st.sidebar.caption(f"Applicant: {applicant.full_name}")

st.sidebar.markdown("---")

st.sidebar.markdown("### Current Loan")
st.sidebar.metric("Loan Amount", money(loan.principal))
st.sidebar.metric("Monthly EMI", money(emi))

if st.sidebar.button("Return to Welcome", use_container_width=True):
    st.session_state.nav = "Welcome"
    st.rerun()


# =========================================================
# WELCOME / LANDING PAGE
# =========================================================

if selected_screen == "Welcome":

    st.markdown("""
    <div class="hero">
        <div class="hero-title">🏦 LOAN WISE</div>

        <div class="hero-subtitle">
            Smart Loan Analysis & Decision Intelligence
        </div>

        <div class="hero-description">
            Welcome to Loan Wise, a financial analytics platform
            designed to simplify loan evaluation, EMI simulation,
            mathematical analysis and intelligent financial
            decision-making.
            <br><br>
            Explore financial calculations, analyze repayment
            structures, evaluate affordability and compare
            alternative loan scenarios through one integrated platform.
        </div>

        <div class="hero-tag">
            FINANCIAL ANALYTICS PROJECT
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("## Explore Loan Wise")
    st.write(
        "An integrated platform combining financial mathematics, "
        "loan analytics and decision-support tools."
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="feature-card">
            <h3>📊 Financial Analytics</h3>
            <p>
                Evaluate loan costs, monthly installments,
                interest payments and repayment structures.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="feature-card">
            <h3>📐 Mathematical Modeling</h3>
            <p>
                Apply financial formulas, numerical methods,
                amortization and mathematical verification.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="feature-card">
            <h3>💡 Decision Intelligence</h3>
            <p>
                Analyze affordability, compare financial
                scenarios and support informed decisions.
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    st.markdown("### Start Your Financial Analysis")

    if st.button("Start Your Financial Analysis →", use_container_width=True):
        st.session_state.nav = "Executive Overview"
        st.rerun()


# =========================================================
# EXECUTIVE OVERVIEW
# =========================================================

elif selected_screen == "Executive Overview":

    st.title("📊 Executive Overview")
    st.write("A consolidated overview of the current loan application.")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Loan Principal", money(loan.principal))
    c2.metric("Monthly EMI", money(emi))
    c3.metric("Total Interest", money(total_interest))
    c4.metric("Total Repayment", money(total_payable))

    st.markdown("---")

    left, right = st.columns(2)

    with left:
        st.subheader("Principal vs Interest")

        chart_data = pd.DataFrame({
            "Component": ["Principal", "Interest"],
            "Amount": [loan.principal, total_interest]
        })

        st.bar_chart(
            chart_data.set_index("Component"),
            use_container_width=True
        )

    with right:
        st.subheader("Monthly EMI Breakdown")

        emi_data = pd.DataFrame({
            "Component": ["Principal Portion", "Interest Portion"],
            "Amount": [
                max(emi - (loan.principal * loan.annual_rate / 12), 0),
                loan.principal * loan.annual_rate / 12
            ]
        })

        st.bar_chart(
            emi_data.set_index("Component"),
            use_container_width=True
        )

    st.markdown("---")

    st.subheader("Loan Balance Over Time")

    if not schedule_df.empty and "Remaining Balance" in schedule_df.columns:
        balance_chart = schedule_df[["Remaining Balance"]].copy()
        balance_chart.index = range(1, len(balance_chart) + 1)
        st.line_chart(balance_chart)

    st.markdown("---")

    st.subheader("Applicant & Loan Information")

    col1, col2 = st.columns(2)

    with col1:
        make_card(
            "Applicant Information",
            f"Monthly Income: {money(monthly_income)}",
            applicant.full_name
        )

    with col2:
        make_card(
            "Loan Information",
            f"Annual Interest Rate: {loan.annual_rate * 100:.2f}%",
            f"{loan.months} Months"
        )


# =========================================================
# APPLICANT & ELIGIBILITY
# =========================================================

elif selected_screen == "Applicant & Eligibility":

    st.title("👤 Applicant & Eligibility")
    st.write("Enter applicant financial information to evaluate eligibility.")

    with st.form("applicant_form"):

        full_name = st.text_input(
            "Applicant Full Name",
            value=applicant.full_name
        )

        col1, col2 = st.columns(2)

        with col1:
            income = st.number_input(
                "Monthly Income (PKR)",
                min_value=0.0,
                value=float(applicant.monthly_income),
                step=5000.0
            )

            expenses = st.number_input(
                "Monthly Expenses (PKR)",
                min_value=0.0,
                value=float(applicant.monthly_expenses),
                step=1000.0
            )

        with col2:
            debt = st.number_input(
                "Existing Monthly Debt (PKR)",
                min_value=0.0,
                value=float(applicant.existing_debt),
                step=1000.0
            )

            credit_score = st.number_input(
                "Credit Score",
                min_value=300,
                max_value=900,
                value=int(applicant.credit_score),
                step=10
            )

        submitted = st.form_submit_button(
            "Save Applicant Information",
            use_container_width=True
        )

        if submitted:

            applicant.full_name = full_name
            applicant.monthly_income = income
            applicant.monthly_expenses = expenses
            applicant.existing_debt = debt
            applicant.credit_score = credit_score

            st.success("Applicant information updated successfully.")
            st.rerun()

    st.markdown("---")

    st.subheader("Applicant Financial Summary")

    available_income = (
        applicant.monthly_income
        - applicant.monthly_expenses
        - applicant.existing_debt
    )

    c1, c2, c3 = st.columns(3)

    c1.metric("Monthly Income", money(applicant.monthly_income))
    c2.metric("Monthly Expenses", money(applicant.monthly_expenses))
    c3.metric("Disposable Income", money(available_income))

    st.subheader("Eligibility Assessment")

    try:
        eligible = app.is_eligible()

        if eligible:
            st.success(
                "Applicant meets the current application's eligibility checks."
            )
        else:
            st.warning(
                "Applicant does not currently meet all eligibility checks."
            )

    except Exception as error:
        st.error(f"Eligibility assessment could not be completed: {error}")


# =========================================================
# EMI & LOAN SIMULATOR
# =========================================================

elif selected_screen == "EMI & Loan Simulator":

    st.title("🧮 EMI & Loan Simulator")
    st.write("Adjust loan parameters and calculate the monthly installment.")

    with st.form("loan_simulator_form"):

        col1, col2 = st.columns(2)

        with col1:
            principal = st.number_input(
                "Loan Principal (PKR)",
                min_value=1000.0,
                value=float(loan.principal),
                step=10000.0
            )

            annual_rate = st.number_input(
                "Annual Interest Rate (%)",
                min_value=0.0,
                max_value=100.0,
                value=float(loan.annual_rate * 100),
                step=0.5
            )

        with col2:
            months = st.number_input(
                "Loan Tenure (Months)",
                min_value=1,
                max_value=600,
                value=int(loan.months),
                step=1
            )

        update_loan = st.form_submit_button(
            "Calculate & Update Loan",
            use_container_width=True
        )

        if update_loan:
            loan.principal = principal
            loan.annual_rate = annual_rate / 100
            loan.months = int(months)

            st.success("Loan parameters updated.")
            st.rerun()

    current_emi = calculate_emi(
        loan.principal,
        loan.annual_rate,
        loan.months
    )

    current_total = current_emi * loan.months
    current_interest = current_total - loan.principal

    st.markdown("---")
    st.subheader("Simulation Results")

    c1, c2, c3 = st.columns(3)

    c1.metric("Monthly EMI", money(current_emi))
    c2.metric("Total Interest", money(current_interest))
    c3.metric("Total Repayment", money(current_total))

    st.info(
        "EMI is calculated using the reducing-balance loan formula "
        "with a monthly interest rate."
    )

    st.markdown("---")

    st.subheader("Compounding Analysis")

    years = st.number_input(
        "Investment Period (Years)",
        min_value=1,
        max_value=50,
        value=2
    )

    try:
        compounding_results = analyzer.compare_discrete_vs_continuous(
            loan,
            years
        )

        st.write(compounding_results)

    except Exception as error:
        st.warning(
            f"Compounding comparison could not be displayed: {error}"
        )


# =========================================================
# AMORTIZATION SCHEDULE
# =========================================================

elif selected_screen == "Amortization Schedule":

    st.title("📅 Amortization Schedule")
    st.write(
        "View how each installment is divided between principal "
        "repayment and interest."
    )

    st.metric("Monthly Installment", money(emi))

    if not schedule_df.empty:

        st.dataframe(
            schedule_df,
            use_container_width=True,
            hide_index=True
        )

        csv_data = schedule_df.to_csv(index=False).encode("utf-8")

        st.download_button(
            "Download Amortization Schedule CSV",
            data=csv_data,
            file_name="loan_amortization_schedule.csv",
            mime="text/csv"
        )

        st.markdown("---")

        st.subheader("Principal and Interest Trend")

        chart_columns = [
            column for column in ["Principal Paid", "Interest Paid"]
            if column in schedule_df.columns
        ]

        if chart_columns:
            st.bar_chart(
                schedule_df[chart_columns],
                use_container_width=True
            )

    else:
        st.warning("No amortization schedule is currently available.")


# =========================================================
# NUMERICAL & MATHEMATICAL LAB
# =========================================================

elif selected_screen == "Numerical & Math Lab":

    st.title("📐 Numerical & Mathematical Lab")

    st.write(
        "This module applies mathematical verification and numerical "
        "methods to the current loan."
    )

    st.markdown("### 1. Monotonic Decrease Verification")

    try:
        monotonic_result = analyzer.verify_monotonic_decrease(schedule)

        st.write("Checks whether the outstanding loan balance decreases.")
        st.write(f"Result: **{monotonic_result}**")

        if monotonic_result:
            st.success("Monotonic decrease condition verified.")
        else:
            st.warning("Monotonic decrease condition was not verified.")

    except Exception as error:
        st.error(f"Verification error: {error}")

    st.markdown("---")

    st.markdown("### 2. Boundedness Verification")

    try:
        bounded_result = analyzer.verify_boundedness(
            schedule,
            loan.principal
        )

        st.write("Checks whether the repayment schedule remains within bounds.")
        st.write(f"Result: **{bounded_result}**")

        if bounded_result:
            st.success("Boundedness condition verified.")
        else:
            st.warning("Boundedness condition was not verified.")

    except Exception as error:
        st.error(f"Verification error: {error}")

    st.markdown("---")

    st.markdown("### 3. Implied Annual Interest Rate")

    st.write(
        "Numerical method: Bisection Method"
    )

    try:
        implied_rate = analyzer.solve_implied_annual_rate(
            loan.principal,
            loan.months,
            emi
        )

        st.metric(
            "Calculated Implied Annual Rate",
            f"{implied_rate:.4f}%"
        )

    except Exception as error:
        st.warning(f"Implied rate calculation unavailable: {error}")

    st.markdown("---")

    st.markdown("### 4. Compound Growth Comparison")

    years = st.number_input(
        "Select Number of Years",
        min_value=1,
        max_value=50,
        value=2,
        key="math_lab_years"
    )

    try:
        results = analyzer.compare_discrete_vs_continuous(
            loan,
            years
        )

        st.write(results)

    except Exception as error:
        st.warning(f"Comparison unavailable: {error}")


# =========================================================
# LOAN AFFORDABILITY ANALYSIS
# =========================================================

elif selected_screen == "Loan Affordability Analysis":

    st.title("💰 Loan Affordability Analysis")

    st.write(
        "Evaluate whether a proposed loan installment is affordable "
        "based on monthly income, expenses and existing debt."
    )

    st.markdown("### Financial Information")

    col1, col2 = st.columns(2)

    with col1:
        affordability_income = st.number_input(
            "Monthly Gross Income (PKR)",
            min_value=0.0,
            value=float(applicant.monthly_income),
            step=5000.0,
            key="aff_income"
        )

        affordability_expenses = st.number_input(
            "Monthly Expenses (PKR)",
            min_value=0.0,
            value=float(applicant.monthly_expenses),
            step=1000.0,
            key="aff_expenses"
        )

        affordability_debt = st.number_input(
            "Existing Monthly Debt (PKR)",
            min_value=0.0,
            value=float(applicant.existing_debt),
            step=1000.0,
            key="aff_debt"
        )

    with col2:
        proposed_amount = st.number_input(
            "Proposed Loan Amount (PKR)",
            min_value=1000.0,
            value=float(loan.principal),
            step=10000.0,
            key="aff_amount"
        )

        proposed_rate = st.number_input(
            "Annual Interest Rate (%)",
            min_value=0.0,
            max_value=100.0,
            value=float(loan.annual_rate * 100),
            step=0.5,
            key="aff_rate"
        )

        proposed_months = st.number_input(
            "Loan Tenure (Months)",
            min_value=1,
            max_value=600,
            value=int(loan.months),
            key="aff_months"
        )

    proposed_emi = calculate_emi(
        proposed_amount,
        proposed_rate / 100,
        int(proposed_months)
    )

    available_before_loan = (
        affordability_income
        - affordability_expenses
        - affordability_debt
    )

    remaining_income = available_before_loan - proposed_emi

    if affordability_income > 0:
        dti_ratio = (
            (affordability_debt + proposed_emi)
            / affordability_income
        ) * 100
    else:
        dti_ratio = 0

    st.markdown("---")
    st.subheader("Affordability Results")

    c1, c2, c3 = st.columns(3)

    c1.metric("Proposed EMI", money(proposed_emi))
    c2.metric("Remaining Monthly Income", money(remaining_income))
    c3.metric("Debt-to-Income Ratio", f"{dti_ratio:.2f}%")

    st.markdown("---")

    st.subheader("Monthly Income Distribution")

    distribution = pd.DataFrame({
        "Category": [
            "Monthly Expenses",
            "Existing Debt",
            "Proposed EMI",
            "Remaining Income"
        ],
        "Amount": [
            affordability_expenses,
            affordability_debt,
            proposed_emi,
            max(remaining_income, 0)
        ]
    })

    st.bar_chart(
        distribution.set_index("Category"),
        use_container_width=True
    )

    st.markdown("---")

    st.subheader("Affordability Assessment")

    if affordability_income <= 0:
        st.error("Please enter a valid monthly income.")

    elif remaining_income < 0:
        st.error(
            "The proposed EMI exceeds the income available after "
            "expenses and existing debt."
        )

    elif dti_ratio <= 35:
        st.success(
            "The proposed loan appears affordable under this "
            "illustrative debt-to-income guideline."
        )

    elif dti_ratio <= 45:
        st.warning(
            "The proposed loan may be manageable, but it requires "
            "careful financial planning."
        )

    else:
        st.error(
            "The proposed loan may place significant pressure "
            "on the applicant's monthly finances."
        )

    st.caption(
        "Note: These thresholds are illustrative analytical guidelines, "
        "not official bank approval criteria or a lending decision."
    )


# =========================================================
# FINANCIAL SCENARIO ANALYSIS
# =========================================================

elif selected_screen == "Financial Scenario Analysis":

    st.title("📈 Financial Scenario Analysis")

    st.write(
        "Compare two different loan scenarios to understand how "
        "interest rates and repayment periods affect financial cost."
    )

    st.markdown("### Scenario A - Current Loan")

    col1, col2 = st.columns(2)

    with col1:
        scenario_a_amount = st.number_input(
            "Scenario A Loan Amount (PKR)",
            min_value=1000.0,
            value=float(loan.principal),
            step=10000.0
        )

        scenario_a_rate = st.number_input(
            "Scenario A Annual Rate (%)",
            min_value=0.0,
            max_value=100.0,
            value=float(loan.annual_rate * 100),
            step=0.5
        )

        scenario_a_months = st.number_input(
            "Scenario A Tenure (Months)",
            min_value=1,
            max_value=600,
            value=int(loan.months)
        )

    with col2:

        st.markdown("### Scenario B - Alternative Loan")

        scenario_b_amount = st.number_input(
            "Scenario B Loan Amount (PKR)",
            min_value=1000.0,
            value=float(loan.principal),
            step=10000.0
        )

        scenario_b_rate = st.number_input(
            "Scenario B Annual Rate (%)",
            min_value=0.0,
            max_value=100.0,
            value=max(float(loan.annual_rate * 100) - 1, 0),
            step=0.5
        )

        scenario_b_months = st.number_input(
            "Scenario B Tenure (Months)",
            min_value=1,
            max_value=600,
            value=int(loan.months)
        )

    if st.button("Compare Financial Scenarios", use_container_width=True):

        emi_a = calculate_emi(
            scenario_a_amount,
            scenario_a_rate / 100,
            int(scenario_a_months)
        )

        emi_b = calculate_emi(
            scenario_b_amount,
            scenario_b_rate / 100,
            int(scenario_b_months)
        )

        total_a = emi_a * scenario_a_months
        total_b = emi_b * scenario_b_months

        interest_a = total_a - scenario_a_amount
        interest_b = total_b - scenario_b_amount

        st.session_state.scenario_results = {
            "emi_a": emi_a,
            "emi_b": emi_b,
            "total_a": total_a,
            "total_b": total_b,
            "interest_a": interest_a,
            "interest_b": interest_b
        }

    results = st.session_state.scenario_results

    if results is not None:

        st.markdown("---")
        st.subheader("Scenario Comparison Results")

        comparison_df = pd.DataFrame({
            "Financial Metric": [
                "Monthly EMI",
                "Total Interest",
                "Total Repayment"
            ],
            "Scenario A": [
                results["emi_a"],
                results["interest_a"],
                results["total_a"]
            ],
            "Scenario B": [
                results["emi_b"],
                results["interest_b"],
                results["total_b"]
            ]
        })

        st.dataframe(
            comparison_df,
            use_container_width=True,
            hide_index=True
        )

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Scenario A EMI",
            money(results["emi_a"])
        )

        c2.metric(
            "Scenario B EMI",
            money(results["emi_b"])
        )

        c3.metric(
            "Interest Difference",
            money(abs(results["interest_a"] - results["interest_b"]))
        )

        st.subheader("Total Interest Comparison")

        interest_chart = pd.DataFrame({
            "Scenario": ["Scenario A", "Scenario B"],
            "Total Interest": [
                results["interest_a"],
                results["interest_b"]
            ]
        })

        st.bar_chart(
            interest_chart.set_index("Scenario"),
            use_container_width=True
        )

        if results["interest_a"] < results["interest_b"]:
            st.success(
                "Scenario A has the lower total interest cost."
            )

        elif results["interest_b"] < results["interest_a"]:
            st.success(
                "Scenario B has the lower total interest cost."
            )

        else:
            st.info(
                "Both scenarios have the same total interest cost."
            )


# =========================================================
# TERMS & APR DISCLOSURE
# =========================================================

elif selected_screen == "Terms & APR Disclosure":

    st.title("📄 Terms & APR Disclosure")

    st.write(
        "Review the financial details of the loan before accepting "
        "the application terms."
    )

    st.subheader("Loan Disclosure")

    disclosure_df = pd.DataFrame({
        "Description": [
            "Application Reference",
            "Loan Principal",
            "Annual Interest Rate",
            "Monthly EMI",
            "Loan Tenure",
            "Total Interest",
            "Total Payable"
        ],
        "Value": [
            app.app_id,
            money(loan.principal),
            f"{loan.annual_rate * 100:.2f}%",
            money(emi),
            f"{loan.months} Months",
            money(total_interest),
            money(total_payable)
        ]
    })

    st.table(disclosure_df)

    st.markdown("---")

    st.subheader("Important Information")

    st.write("""
    - EMI represents the estimated monthly loan installment.
    - Total interest represents the estimated borrowing cost.
    - Actual bank charges and processing fees may differ.
    - Final loan approval depends on the relevant financial institution.
    - This application is an academic financial analytics prototype.
    """)

    accepted = st.checkbox(
        "I have reviewed and understood the loan terms and financial disclosure.",
        value=bool(getattr(app, "terms_accepted", False))
    )

    if st.button("Save Terms Acceptance", use_container_width=True):

        app.terms_accepted = accepted

        if accepted:
            st.success("Terms acceptance saved successfully.")
        else:
            st.warning("Terms have not been accepted.")


# =========================================================
# APPLICATION WORKFLOW
# =========================================================

elif selected_screen == "Application Workflow":

    st.title("🔄 Application Workflow")

    st.write(
        "Review the application's progress through the financial "
        "assessment stages."
    )

    try:
        eligibility_status = app.is_eligible()
    except Exception:
        eligibility_status = False

    affordability_status = disposable_income >= emi
    terms_status = bool(getattr(app, "terms_accepted", False))

    st.subheader("Application Checklist")

    st.write("Applicant Eligibility")

    if eligibility_status:
        st.success("Eligibility checks passed.")
    else:
        st.warning("Eligibility checks are incomplete or not passed.")

    st.write("Loan Affordability")

    if affordability_status:
        st.success("Estimated EMI is within disposable income.")
    else:
        st.warning("Estimated EMI exceeds disposable income.")

    st.write("Terms & APR Disclosure")

    if terms_status:
        st.success("Terms and disclosure accepted.")
    else:
        st.warning("Terms acceptance is pending.")

    st.markdown("---")

    completed_checks = sum([
        bool(eligibility_status),
        bool(affordability_status),
        bool(terms_status)
    ])

    progress = completed_checks / 3

    st.subheader("Application Progress")
    st.progress(progress)

    st.write(f"{completed_checks} out of 3 checks completed.")

    if st.button("Evaluate Application Status", use_container_width=True):

        if eligibility_status and affordability_status and terms_status:
            app.status = "Approved"
            st.success("All application checks passed. Status: Approved.")

        else:
            app.status = "In Review"
            st.warning(
                "Some checks are pending. Application status: In Review."
            )

    st.markdown("---")

    current_status = getattr(app, "status", "In Review")

    st.subheader("Current Application Status")

    st.info(f"Application Status: {current_status}")


# =========================================================
# REPAYMENT & RECEIPTS
# =========================================================

elif selected_screen == "Repayment & Receipts":

    st.title("💳 Repayment & Receipts")

    st.write(
        "Track installment payments and view generated payment receipts."
    )

    paid_installments = getattr(app, "paid_installments", 0)

    try:
        paid_installments = int(paid_installments)
    except Exception:
        paid_installments = 0

    remaining_installments = max(
        loan.months - paid_installments,
        0
    )

    amount_paid = paid_installments * emi
    remaining_amount = remaining_installments * emi

    c1, c2, c3 = st.columns(3)

    c1.metric("Paid Installments", f"{paid_installments}/{loan.months}")
    c2.metric("Amount Paid", money(amount_paid))
    c3.metric("Remaining Amount", money(remaining_amount))

    progress = min(
        paid_installments / loan.months,
        1
    ) if loan.months > 0 else 0

    st.subheader("Repayment Progress")
    st.progress(progress)

    st.markdown("---")

    st.subheader("Payment History")

    receipts = getattr(app, "receipts", [])
    receipts_df = get_receipts_dataframe(receipts)

    if not receipts_df.empty:

        st.dataframe(
            receipts_df,
            use_container_width=True,
            hide_index=True
        )

        receipt_csv = receipts_df.to_csv(index=False).encode("utf-8")

        st.download_button(
            "Download Payment History CSV",
            data=receipt_csv,
            file_name="loan_payment_history.csv",
            mime="text/csv"
        )

    else:
        st.info("No payment receipts have been generated yet.")

    st.markdown("---")

    st.subheader("Record Next Installment")

    current_status = getattr(app, "status", "In Review")

    if current_status != "Approved":

        st.warning(
            "Installment recording is available after the application "
            "status becomes Approved."
        )

    elif paid_installments >= loan.months:

        st.success("All installments have been paid.")

    else:

        st.write(f"Next installment amount: **{money(emi)}**")

        if st.button("Pay Next Installment", use_container_width=True):

            try:
                app.pay_next_installment()
                st.success("Installment recorded successfully.")
                st.rerun()

            except Exception as error:
                st.error(f"Payment could not be recorded: {error}")


# =========================================================
# BANK COMPARISON
# =========================================================

elif selected_screen == "Bank Comparison":

    st.title("🏦 Bank Comparison")

    st.write(
        "Compare two hypothetical bank loan offers using the same "
        "loan amount and repayment period."
    )

    st.markdown("### Common Loan Parameters")

    col1, col2 = st.columns(2)

    with col1:
        comparison_principal = st.number_input(
            "Loan Amount (PKR)",
            min_value=1000.0,
            value=float(loan.principal),
            step=10000.0,
            key="comparison_principal"
        )

    with col2:
        comparison_months = st.number_input(
            "Loan Tenure (Months)",
            min_value=1,
            max_value=600,
            value=int(loan.months),
            key="comparison_months"
        )

    st.markdown("---")
    st.markdown("### Bank A")

    bank_a_name = st.text_input(
        "Bank A Name",
        value="Bank A"
    )

    bank_a_rate = st.number_input(
        "Bank A Annual Interest Rate (%)",
        min_value=0.0,
        max_value=100.0,
        value=14.0,
        step=0.5
    )

    bank_a_fee = st.number_input(
        "Bank A Processing Fee (PKR)",
        min_value=0.0,
        value=5000.0,
        step=500.0
    )

    st.markdown("---")
    st.markdown("### Bank B")

    bank_b_name = st.text_input(
        "Bank B Name",
        value="Bank B"
    )

    bank_b_rate = st.number_input(
        "Bank B Annual Interest Rate (%)",
        min_value=0.0,
        max_value=100.0,
        value=13.0,
        step=0.5
    )

    bank_b_fee = st.number_input(
        "Bank B Processing Fee (PKR)",
        min_value=0.0,
        value=7500.0,
        step=500.0
    )

    if st.button("Compare Banks", use_container_width=True):

        rate_a = bank_a_rate / 100
        rate_b = bank_b_rate / 100

        emi_a = calculate_emi(
            comparison_principal,
            rate_a,
            int(comparison_months)
        )

        emi_b = calculate_emi(
            comparison_principal,
            rate_b,
            int(comparison_months)
        )

        interest_a = (emi_a * comparison_months) - comparison_principal
        interest_b = (emi_b * comparison_months) - comparison_principal

        total_a = comparison_principal + interest_a + bank_a_fee
        total_b = comparison_principal + interest_b + bank_b_fee

        st.session_state.bank_comparison_results = {
            "bank_a_name": bank_a_name,
            "bank_b_name": bank_b_name,
            "emi_a": emi_a,
            "emi_b": emi_b,
            "interest_a": interest_a,
            "interest_b": interest_b,
            "total_a": total_a,
            "total_b": total_b,
            "fee_a": bank_a_fee,
            "fee_b": bank_b_fee
        }

    results = st.session_state.bank_comparison_results

    if results is not None:

        st.markdown("---")
        st.subheader("Bank Comparison Results")

        comparison_results = pd.DataFrame({
            "Financial Metric": [
                "Annual Interest Rate",
                "Monthly EMI",
                "Total Interest",
                "Processing Fee",
                "Total Cost Including Fee"
            ],
            results["bank_a_name"]: [
                f"{bank_a_rate:.2f}%",
                money(results["emi_a"]),
                money(results["interest_a"]),
                money(results["fee_a"]),
                money(results["total_a"])
            ],
            results["bank_b_name"]: [
                f"{bank_b_rate:.2f}%",
                money(results["emi_b"]),
                money(results["interest_b"]),
                money(results["fee_b"]),
                money(results["total_b"])
            ]
        })

        st.dataframe(
            comparison_results,
            use_container_width=True,
            hide_index=True
        )

        col1, col2 = st.columns(2)

        with col1:
            st.metric(
                f"{results['bank_a_name']} EMI",
                money(results["emi_a"])
            )

            st.metric(
                f"{results['bank_a_name']} Total Cost",
                money(results["total_a"])
            )

        with col2:
            st.metric(
                f"{results['bank_b_name']} EMI",
                money(results["emi_b"])
            )

            st.metric(
                f"{results['bank_b_name']} Total Cost",
                money(results["total_b"])
            )

        st.subheader("Total Cost Comparison")

        bank_chart = pd.DataFrame({
            "Bank": [
                results["bank_a_name"],
                results["bank_b_name"]
            ],
            "Total Cost": [
                results["total_a"],
                results["total_b"]
            ]
        })

        st.bar_chart(
            bank_chart.set_index("Bank"),
            use_container_width=True
        )

        if results["total_a"] < results["total_b"]:
            st.success(
                f"{results['bank_a_name']} has the lower estimated total cost."
            )

        elif results["total_b"] < results["total_a"]:
            st.success(
                f"{results['bank_b_name']} has the lower estimated total cost."
            )

        else:
            st.info("Both banks have the same estimated total cost.")

        st.caption(
            "These are hypothetical estimates based on the entered rates "
            "and fees. They are not verified bank offers."
        )


# =========================================================
# FOOTER
# =========================================================

if selected_screen != "Welcome":

    st.markdown("---")

    st.markdown("""
    <div class="footer">
        LOAN WISE | Smart Loan Analysis & Decision Intelligence
        <br>
        Financial Analytics Academic Project
    </div>
    """, unsafe_allow_html=True)
