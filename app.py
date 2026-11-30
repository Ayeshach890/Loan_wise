
import streamlit as st
import pandas as pd

from models import Applicant, Loan, LoanApplication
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
# 2. SESSION STATE
# =====================================================

if "application" not in st.session_state:

    applicant = Applicant(
        full_name="Demo Applicant",
        cnic="",
        monthly_income=150000,
        monthly_expenses=30000,
        existing_debt=15000,
        credit_score=700
    )

    loan = Loan(
        principal=500000,
        annual_rate=0.14,
        months=24
    )

    st.session_state.application = LoanApplication(
        app_id="LN-2026-001",
        applicant=applicant,
        loan=loan
    )

if "nav" not in st.session_state:
    st.session_state.nav = "Welcome"

if "bank_comparison_results" not in st.session_state:
    st.session_state.bank_comparison_results = None


app = st.session_state.application
applicant = app.applicant
loan = app.loan

analyzer = LoanMathematicalAnalyzer()


# =====================================================
# 3. DESIGN SYSTEM
# =====================================================

st.markdown("""
<style>
/* Application text visibility */
.stApp {
    color: #26364F !important;
}

.stApp p,
.stApp label,
.stApp li,
.stApp h1,
.stApp h2,
.stApp h3 {
    color: #color: #26364F; !important;
}

/* Metric numbers */
[data-testid="stMetricValue"],
[data-testid="stMetricValue"] * {
    color: #173B78 !important;
}

[data-testid="stMetricLabel"],
[data-testid="stMetricLabel"] * {
    color: #64748B !important;
}

/* Input text */
.stApp input,
.stApp textarea {
    color: #173B78 !important;
    background-color: #FFFFFF !important;
}

/* Table text */
[data-testid="stDataFrame"] {
    color: #26364F !important;
}
/* MAIN APPLICATION */

.stApp {
    background-color: #F4F7FC;
    color: #172554;
}

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 2rem;
    max-width: 1450px;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background: #101B36;
}

[data-testid="stSidebar"] * {
    color: #F8FAFC !important;
}

[data-testid="stSidebar"] hr {
    border-color: #334155;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    font-size: 13px !important;
}

/* HEADINGS */

h1 {
    color: #14264B !important;
    font-size: 29px !important;
    font-weight: 750 !important;
}

h2 {
    color: #1E3A8A !important;
    font-size: 22px !important;
}

h3 {
    color: #263E6B !important;
    font-size: 17px !important;
}

p, label, li {
    font-size: 13px;
}

/* METRIC CARDS */

[data-testid="stMetric"] {
    background: white;
    border: 1px solid #E1E9F5;
    border-radius: 13px;
    padding: 16px;
    box-shadow: 0 3px 12px rgba(30, 64, 120, 0.04);
}

[data-testid="stMetricLabel"] {
    color: #64748B !important;
    font-size: 12px !important;
}

[data-testid="stMetricValue"] {
    color: #173B78 !important;
    font-size: 23px !important;
    font-weight: 700 !important;
}

/* INPUTS */

.stTextInput input,
.stNumberInput input,
.stSelectbox div[data-baseweb="select"] {
    background-color: white;
    border-radius: 8px;
}

/* BUTTONS */

.stButton > button {
    background: #244E96;
    color: white;
    border: none;
    border-radius: 8px;
    padding: 8px 18px;
    font-weight: 600;
}

.stButton > button:hover {
    background: #172F63;
    color: white;
    border: none;
}

/* TABLES */

[data-testid="stDataFrame"] {
    background: white;
    border-radius: 10px;
}

/* DIVIDERS */

hr {
    border-color: #DCE5F2;
}

/* CUSTOM CARDS */

.info-card {
    background: white;
    border: 1px solid #E1E9F5;
    border-radius: 13px;
    padding: 20px;
    margin-bottom: 10px;
}

.info-card p {
    color: #64748B;
}

.hero {
    background: linear-gradient(
        120deg,
        #101B36 0%,
        #263C76 55%,
        #7463B8 100%
    );
    padding: 65px 45px;
    border-radius: 20px;
    color: white;
    text-align: left;
    margin-top: 15px;
}

.hero h1 {
    color: white !important;
    font-size: 48px !important;
    letter-spacing: 1px;
}

.hero h3 {
    color: #DDD6FE !important;
    font-size: 21px !important;
}

.hero p {
    color: #E2E8F0;
    font-size: 15px;
    line-height: 1.8;
    max-width: 700px;
}

.hero-tag {
    color: #DDD6FE;
    letter-spacing: 3px;
    font-size: 11px;
    font-weight: bold;
}

.feature-card {
    background: white;
    border: 1px solid #E1E9F5;
    border-radius: 13px;
    padding: 22px;
    min-height: 145px;
}

.feature-card h3 {
    color: #244E96;
}

.feature-card p {
    color: #64748B;
    line-height: 1.6;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# 4. NAVIGATION
# =====================================================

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

st.sidebar.markdown("# 🏦 LOAN WISE")
st.sidebar.caption("Smart Financial Analytics")
st.sidebar.divider()

st.sidebar.radio(
    "MAIN NAVIGATION",
    screens,
    key="nav"
)

selected = st.session_state.nav

st.sidebar.divider()

st.sidebar.markdown("### APPLICATION DETAILS")
st.sidebar.write(f"Reference: {app.app_id}")
st.sidebar.write(f"Status: {app.status}")

st.sidebar.caption("BS Financial Analytics Project")

st.sidebar.divider()

if st.sidebar.button("Return to Welcome Page"):
    st.session_state.nav = "Welcome"
    st.rerun()


# =====================================================
# 5. COMMON CALCULATIONS
# =====================================================

emi = loan.calculate_emi()
total = loan.total_payable()
interest = loan.total_interest()
schedule = loan.generate_schedule()

monthly_income = applicant.monthly_income
monthly_expenses = applicant.monthly_expenses
existing_debt = applicant.existing_debt

disposable_income = (
    monthly_income - monthly_expenses - existing_debt
)


def calculate_emi(principal, annual_rate, months):

    monthly_rate = annual_rate / 12

    if months <= 0:
        return 0

    if monthly_rate == 0:
        return principal / months

    factor = (1 + monthly_rate) ** months

    return (
        principal * monthly_rate * factor
    ) / (factor - 1)


def money(value):
    return f"PKR {value:,.2f}"


# =====================================================
# 6. LANDING PAGE
# =====================================================


if selected == "Welcome":

    st.markdown("""
    <div style="
        background: linear-gradient(120deg, #EAF2FF, #FFFFFF);
        padding: 65px 45px;
        border-radius: 20px;
        border: 1px solid #D8E5FA;
        margin-top: 15px;
    ">

        <div style="
            color: #315DA8;
            font-size: 12px;
            font-weight: bold;
            letter-spacing: 3px;
        ">
            FINANCIAL ANALYTICS PROJECT
        </div>

        <h1 style="
            color: #173B78 !important;
            font-size: 48px !important;
            margin-top: 20px;
        ">
            🏦 LOAN WISE
        </h1>

        <h3 style="
            color: #5274AC !important;
            font-size: 22px !important;
        ">
            Smart Loan Analysis & Decision Intelligence
        </h3>

        <p style="
            color: #475569;
            font-size: 16px;
            line-height: 1.8;
            max-width: 750px;
        ">
            Welcome to Loan Wise, a financial analytics
            platform designed to simplify loan evaluation,
            EMI simulation, mathematical analysis and
            intelligent financial decision-making.
        </p>

        <p style="
            color: #475569;
            font-size: 15px;
            line-height: 1.8;
        ">
            Explore financial calculations, evaluate loan
            affordability, compare banking costs and
            understand repayment structures through
            interactive analytical tools.
        </p>

    </div>
    """, unsafe_allow_html=True)

    st.write("")

    if st.button(
        "🚀 Start Your Financial Analysis",
        use_container_width=True
    ):
        st.session_state.nav = "Executive Overview"
        st.rerun()

    st.write("")

    st.subheader("Explore Loan Wise")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.info("📊 Financial Analytics\n\nExplore loan performance and financial indicators.")

    with c2:
        st.info("🧮 Mathematical Modeling\n\nUnderstand EMI, interest rates and compounding.")

    with c3:
        st.info("💡 Decision Intelligence\n\nAnalyze affordability and compare loan scenarios.")

    st.caption(
        "LOAN WISE | Financial Analytics | Academic Project"
    )


# =====================================================
# 7. EXECUTIVE DASHBOARD
# =====================================================

elif selected == "Executive Overview":

    st.title("Executive Dashboard")

    st.caption(
        "A consolidated view of loan performance "
        "and financial indicators."
    )

    # KPI CARDS

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Loan Principal",
        money(loan.principal)
    )

    c2.metric(
        "Monthly EMI",
        money(emi)
    )

    c3.metric(
        "Total Interest",
        money(interest)
    )

    c4.metric(
        "Total Repayment",
        money(total)
    )

    st.divider()

    # PRINCIPAL AND INTEREST

    st.subheader("Loan Cost Analysis")

    col1, col2 = st.columns(2)

    with col1:

        cost_df = pd.DataFrame({
            "Amount (PKR)": [
                loan.principal,
                interest
            ]
        }, index=[
            "Principal",
            "Interest"
        ])

        st.markdown("#### Principal vs Interest")

        st.bar_chart(cost_df)

    with col2:

        first_interest = (
            loan.principal * loan.annual_rate / 12
        )

        first_principal = max(
            emi - first_interest,
            0
        )

        breakdown_df = pd.DataFrame({
            "Monthly EMI Breakdown": [
                first_principal,
                first_interest
            ]
        }, index=[
            "Principal Component",
            "Interest Component"
        ])

        st.markdown("#### Monthly EMI Breakdown")

        st.bar_chart(breakdown_df)

    st.divider()

    # BALANCE GRAPH

    st.subheader("Loan Balance Over Time")

    balance_data = []

    balance_data.append({
        "Month": 0,
        "Remaining Balance": loan.principal
    })

    for row in schedule:

        balance_data.append({
            "Month": row.month,
            "Remaining Balance": row.remaining_balance
        })

    balance_df = pd.DataFrame(balance_data)

    st.line_chart(
        balance_df.set_index("Month"),
        y="Remaining Balance"
    )

    st.divider()

    # APPLICANT AND LOAN SUMMARY

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Applicant Overview")

        st.markdown(
            f"""
            <div class="info-card">
                <h3>{applicant.full_name}</h3>
                <p>Monthly Income</p>
                <h3>{money(monthly_income)}</h3>
                <p>Monthly Expenses</p>
                <h3>{money(monthly_expenses)}</h3>
                <p>Credit Score</p>
                <h3>{applicant.credit_score}</h3>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:

        st.subheader("Loan Information")

        st.markdown(
            f"""
            <div class="info-card">
                <p>Annual Interest Rate</p>
                <h3>{loan.annual_rate * 100:.2f}%</h3>
                <p>Repayment Tenure</p>
                <h3>{loan.months} Months</h3>
                <p>Application Status</p>
                <h3>{app.status}</h3>
            </div>
            """,
            unsafe_allow_html=True
        )


# =====================================================
# 8. APPLICANT & ELIGIBILITY
# =====================================================

elif selected == "Applicant & Eligibility":

    st.subheader("Applicant Profile")

    with st.form("applicant_form"):

        name = st.text_input(
            "Full Name",
            applicant.full_name
        )

        income = st.number_input(
            "Monthly Income (PKR)",
            min_value=0.0,
            value=float(applicant.monthly_income)
        )

        expenses = st.number_input(
            "Monthly Expenses (PKR)",
            min_value=0.0,
            value=float(applicant.monthly_expenses)
        )

        debt = st.number_input(
            "Existing Monthly Debt / EMI (PKR)",
            min_value=0.0,
            value=float(applicant.existing_debt)
        )

        score = st.number_input(
            "Credit Score",
            min_value=0,
            max_value=900,
            value=int(applicant.credit_score)
        )

        submitted = st.form_submit_button(
            "Save Applicant Profile"
        )

        if submitted:

            if not name.strip():

                st.error("Applicant name is required.")

            elif income <= 0:

                st.error("Income must be greater than zero.")

            elif expenses + debt > income:

                st.error(
                    "Expenses and existing debt cannot exceed income."
                )

            else:

                applicant.full_name = name.strip()
                applicant.monthly_income = income
                applicant.monthly_expenses = expenses
                applicant.existing_debt = debt
                applicant.credit_score = int(score)

                st.success("Applicant profile updated.")

                st.rerun()

    st.divider()

    st.subheader("Applicant Financial Summary")

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Monthly Income",
        money(applicant.monthly_income)
    )

    c2.metric(
        "Monthly Expenses",
        money(applicant.monthly_expenses)
    )

    c3.metric(
        "Available Income Before New EMI",
        money(
            applicant.monthly_income
            - applicant.monthly_expenses
            - applicant.existing_debt
        )
    )

    eligible, message = app.is_eligible()

    if eligible:
        st.success(message)
    else:
        st.warning(message)


# =====================================================
# 9. EMI & LOAN SIMULATOR
# =====================================================

elif selected == "EMI & Loan Simulator":

    st.subheader("Loan Parameters")

    col1, col2 = st.columns(2)

    with col1:

        principal = st.number_input(
            "Principal Amount (PKR)",
            min_value=1.0,
            value=float(loan.principal)
        )

        annual_rate = st.number_input(
            "Annual Interest Rate (%)",
            min_value=0.0,
            max_value=100.0,
            value=float(loan.annual_rate * 100)
        )

        months = st.number_input(
            "Tenure (Months)",
            min_value=1,
            max_value=600,
            value=int(loan.months)
        )

        if st.button("Apply Loan Simulation"):

            loan.principal = principal
            loan.annual_rate = annual_rate / 100
            loan.months = int(months)

            st.success("Loan simulation updated.")
            st.rerun()

    with col2:

        st.markdown("### Simulation Results")

        st.metric(
            "Monthly EMI",
            money(emi)
        )

        st.metric(
            "Total Interest",
            money(interest)
        )

        st.metric(
            "Total Payable",
            money(total)
        )

    st.divider()

    st.subheader("Compounding Comparison")

    years = st.number_input(
        "Comparison Period (Years)",
        min_value=0.0,
        max_value=100.0,
        value=2.0
    )

    comparison = analyzer.compare_discrete_vs_continuous(
        loan,
        years
    )

    comparison_df = pd.DataFrame({
        "Method": [
            "Monthly",
            "Daily",
            "Continuous"
        ],
        "Future Value (PKR)": [
            comparison["monthly_compounding"],
            comparison["daily_compounding"],
            comparison["continuous_limit"]
        ]
    })

    st.dataframe(
        comparison_df,
        use_container_width=True,
        hide_index=True
    )


# =====================================================
# 10. AMORTIZATION SCHEDULE
# =====================================================

elif selected == "Amortization Schedule":

    st.subheader("Monthly Amortization Schedule")

    rows = []

    for row in schedule:

        rows.append({
            "Month": row.month,
            "Opening Balance": row.opening_balance,
            "Payment": row.payment,
            "Principal": row.principal_paid,
            "Interest": row.interest_paid,
            "Remaining Balance": row.remaining_balance
        })

    df = pd.DataFrame(rows)

    st.dataframe(
        df.style.format({
            "Opening Balance": "{:,.2f}",
            "Payment": "{:,.2f}",
            "Principal": "{:,.2f}",
            "Interest": "{:,.2f}",
            "Remaining Balance": "{:,.2f}"
        }),
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        "Download Amortization Schedule (CSV)",
        df.to_csv(index=False),
        file_name="LoanWise_Amortization.csv",
        mime="text/csv"
    )

    st.subheader("Principal and Interest Trend")

    trend = pd.DataFrame({
        "Month": [r.month for r in schedule],
        "Principal Paid": [r.principal_paid for r in schedule],
        "Interest Paid": [r.interest_paid for r in schedule]
    })

    st.bar_chart(
        trend.set_index("Month")
    )



.stApp,
.stApp p,
.stApp label,
.stApp span,
.stApp li {
    color: #26364F;
}

/* METRIC NUMBERS */

[data-testid="stMetricValue"],
[data-testid="stMetricValue"] * {
    color: #173B78 !important;
}

/* METRIC LABELS */

[data-testid="stMetricLabel"],
[data-testid="stMetricLabel"] * {
    color: #64748B !important;
}

/* INPUT VALUES */

.stApp input,
.stApp textarea {
    color: #173B78 !important;
    background-color: #FFFFFF !important;
}

/* TABLE TEXT */

[data-testid="stDataFrame"] {
    color: #26364F !important;
}

/* HEADINGS */

.stApp h1,
.stApp h2,
.stApp h3 {
    color: #173B78;
}


# =====================================================
# 11. NUMERICAL & MATHEMATICAL LAB
# =====================================================

elif selected == "Numerical & Math Lab":

    st.subheader("Mathematical Analysis Lab")

    mono = analyzer.verify_monotonic_decrease(schedule)

    bounded = analyzer.verify_boundedness(
        schedule,
        loan.principal
    )

    implied = analyzer.solve_implied_annual_rate(
        loan.principal,
        loan.months,
        emi
    )

    c1, c2 = st.columns(2)

    c1.metric(
        "Monotonic Balance Decrease",
        "PASS" if mono else "FAIL"
    )

    c2.metric(
        "Boundedness Verification",
        "PASS" if bounded else "FAIL"
    )

    st.divider()

    st.markdown("### Bisection Method")

    st.metric(
        "Implied Annual Interest Rate",
        f"{implied * 100:.4f}%"
    )

    st.divider()

    st.markdown("### Compounding Analysis")

    comparison = analyzer.compare_discrete_vs_continuous(
        loan,
        2
    )

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Monthly",
        money(comparison["monthly_compounding"])
    )

    c2.metric(
        "Daily",
        money(comparison["daily_compounding"])
    )

    c3.metric(
        "Continuous",
        money(comparison["continuous_limit"])
    )

    st.info(
        "This mathematical laboratory evaluates loan balance "
        "behavior, boundedness, implied interest rates and "
        "discrete versus continuous compounding."
    )


# =====================================================
# 12. LOAN AFFORDABILITY ANALYSIS
# REPLACES KYC VERIFICATION
# =====================================================

elif selected == "Loan Affordability Analysis":

    st.subheader("Loan Affordability Analysis")

    st.write(
        "Evaluate the applicant's ability to manage "
        "a proposed monthly loan installment."
    )

    st.info(
        "Enter the financial details below. The analysis "
        "uses illustrative affordability indicators and "
        "does not represent an actual bank approval."
    )

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("### Income & Expenses")

        income = st.number_input(
            "Monthly Income (PKR)",
            min_value=1.0,
            value=float(applicant.monthly_income),
            key="aff_income"
        )

        expenses = st.number_input(
            "Monthly Living Expenses (PKR)",
            min_value=0.0,
            value=float(applicant.monthly_expenses),
            key="aff_expenses"
        )

        existing_emi = st.number_input(
            "Existing Monthly Debt / EMI (PKR)",
            min_value=0.0,
            value=float(applicant.existing_debt),
            key="aff_debt"
        )

    with col2:

        st.markdown("### Proposed Loan")

        proposed_amount = st.number_input(
            "Proposed Loan Amount (PKR)",
            min_value=1.0,
            value=float(loan.principal),
            key="aff_amount"
        )

        proposed_rate = st.number_input(
            "Annual Interest Rate (%)",
            min_value=0.0,
            max_value=100.0,
            value=float(loan.annual_rate * 100),
            key="aff_rate"
        )

        proposed_months = st.number_input(
            "Loan Tenure (Months)",
            min_value=1,
            max_value=600,
            value=int(loan.months),
            key="aff_months"
        )

    st.divider()

    available = income - expenses - existing_emi

    proposed_emi = calculate_emi(
        proposed_amount,
        proposed_rate / 100 / 12,
        int(proposed_months)
    )

    # The function above receives a monthly rate,
    # so calculate_emi is adjusted below for this screen.

    st.subheader("Affordability Results")

    # Recalculate with the annual percentage converted
    # to an annual decimal expected by calculate_emi.

    proposed_emi = calculate_emi(
        proposed_amount,
        proposed_rate / 100,
        int(proposed_months)
    )

    remaining = available - proposed_emi

    total_monthly_debt = existing_emi + proposed_emi

    dti = (
        total_monthly_debt / income * 100
        if income > 0 else 0
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Available Income",
        money(available)
    )

    c2.metric(
        "Proposed EMI",
        money(proposed_emi)
    )

    c3.metric(
        "Debt-to-Income Ratio",
        f"{dti:.2f}%"
    )

    c4.metric(
        "Income After Proposed EMI",
        money(remaining)
    )

    st.divider()

    st.markdown("### Monthly Income Distribution")

    distribution = pd.DataFrame({
        "Amount (PKR)": [
            expenses,
            existing_emi,
            proposed_emi,
            max(remaining, 0)
        ]
    }, index=[
        "Living Expenses",
        "Existing Debt",
        "Proposed EMI",
        "Remaining Income"
    ])

    st.bar_chart(distribution)

    st.divider()

    st.markdown("### Affordability Assessment")

    if available < 0:

        st.error(
            "Current expenses and debt exceed monthly income. "
            "The applicant has no available income for a new EMI."
        )

    elif proposed_emi > available:

        st.error(
            "The proposed EMI exceeds the applicant's "
            "available monthly income."
        )

    elif dti <= 30:

        st.success(
            "Comfortable affordability indicator: "
            "the estimated debt-to-income ratio is up to 30%."
        )

    elif dti <= 40:

        st.warning(
            "Moderate affordability indicator: "
            "review the applicant's monthly budget carefully."
        )

    else:

        st.warning(
            "High debt burden indicator: "
            "the proposed installment may place pressure "
            "on monthly finances."
        )

    st.caption(
        "DTI = (Existing Monthly Debt + Proposed EMI) / "
        "Gross Monthly Income × 100. Thresholds are "
        "illustrative project assumptions, not universal "
        "bank lending standards."
    )


# =====================================================
# 13. FINANCIAL SCENARIO ANALYSIS
# REPLACES DOCUMENT VAULT
# =====================================================

elif selected == "Financial Scenario Analysis":

    st.subheader("Financial Scenario Analysis")

    st.write(
        "Compare alternative loan structures and evaluate "
        "how changes in interest rates, amounts and tenure "
        "affect financial outcomes."
    )

    st.info(
        "Scenario A uses your current loan parameters. "
        "Scenario B allows you to test an alternative."
    )

    st.markdown("### Scenario A: Current Loan")

    a1, a2, a3 = st.columns(3)

    a1.metric(
        "Principal",
        money(loan.principal)
    )

    a2.metric(
        "Annual Rate",
        f"{loan.annual_rate * 100:.2f}%"
    )

    a3.metric(
        "Tenure",
        f"{loan.months} Months"
    )

    emi_a = loan.calculate_emi()
    total_a = loan.total_payable()
    interest_a = loan.total_interest()

    st.divider()

    st.markdown("### Scenario B: Alternative Loan")

    b1, b2, b3 = st.columns(3)

    with b1:

        amount_b = st.number_input(
            "Alternative Principal (PKR)",
            min_value=1.0,
            value=float(loan.principal),
            key="scenario_amount"
        )

    with b2:

        rate_b = st.number_input(
            "Alternative Annual Rate (%)",
            min_value=0.0,
            max_value=100.0,
            value=float(loan.annual_rate * 100),
            key="scenario_rate"
        )

    with b3:

        months_b = st.number_input(
            "Alternative Tenure (Months)",
            min_value=1,
            max_value=600,
            value=int(loan.months),
            key="scenario_months"
        )

    if st.button(
        "Analyze Financial Scenarios",
        use_container_width=True
    ):

        emi_b = calculate_emi(
            amount_b,
            rate_b / 100,
            int(months_b)
        )

        total_b = emi_b * int(months_b)
        interest_b = total_b - amount_b

        st.session_state.scenario_results = {
            "emi_a": emi_a,
            "emi_b": emi_b,
            "total_a": total_a,
            "total_b": total_b,
            "interest_a": interest_a,
            "interest_b": interest_b,
            "amount_b": amount_b,
            "rate_b": rate_b,
            "months_b": int(months_b)
        }

    if "scenario_results" in st.session_state:

        result = st.session_state.scenario_results

        st.divider()

        st.subheader("Scenario Comparison")

        comparison_df = pd.DataFrame({
            "Scenario A": [
                loan.principal,
                loan.annual_rate * 100,
                loan.months,
                result["emi_a"],
                result["interest_a"],
                result["total_a"]
            ],
            "Scenario B": [
                result["amount_b"],
                result["rate_b"],
                result["months_b"],
                result["emi_b"],
                result["interest_b"],
                result["total_b"]
            ]
        }, index=[
            "Principal (PKR)",
            "Annual Rate (%)",
            "Tenure (Months)",
            "Monthly EMI (PKR)",
            "Total Interest (PKR)",
            "Total Repayment (PKR)"
        ])

        st.dataframe(
            comparison_df.style.format({
                "Scenario A": "{:,.2f}",
                "Scenario B": "{:,.2f}"
            }),
            use_container_width=True
        )

        st.subheader("Visual Comparison")

        chart_df = pd.DataFrame({
            "Scenario A": [
                result["emi_a"],
                result["interest_a"],
                result["total_a"]
            ],
            "Scenario B": [
                result["emi_b"],
                result["interest_b"],
                result["total_b"]
            ]
        }, index=[
            "Monthly EMI",
            "Total Interest",
            "Total Repayment"
        ])

        st.bar_chart(chart_df)

        difference = (
            result["total_a"] - result["total_b"]
        )

        if difference > 0:

            st.success(
                f"Scenario B has a lower estimated total "
                f"repayment by {money(difference)}."
            )

        elif difference < 0:

            st.warning(
                f"Scenario A has a lower estimated total "
                f"repayment by {money(abs(difference))}."
            )

        else:

            st.info(
                "Both scenarios have the same estimated repayment."
            )

        st.caption(
            "This is a mathematical comparison based on "
            "the selected assumptions. Additional bank "
            "charges and taxes are excluded."
        )


# =====================================================
# 14. TERMS & APR DISCLOSURE
# =====================================================

elif selected == "Terms & APR Disclosure":

    st.subheader("APR Disclosure & Loan Agreement")

    disclosures = {
        "Application Reference": app.app_id,
        "Principal Amount": money(loan.principal),
        "Annual Interest Rate": f"{loan.annual_rate * 100:.2f}%",
        "Monthly EMI": money(emi),
        "Repayment Tenure": f"{loan.months} Months",
        "Total Interest": money(interest),
        "Total Payable": money(total)
    }

    for key, value in disclosures.items():

        c1, c2 = st.columns(2)

        c1.write(f"**{key}**")
        c2.write(value)

    st.divider()

    accepted = st.checkbox(
        "I have reviewed and accept the displayed project terms.",
        value=app.terms_accepted
    )

    if st.button("Save Agreement Status"):

        app.terms_accepted = accepted

        if accepted:
            st.success("Agreement accepted.")
        else:
            st.info("Agreement not accepted.")


# =====================================================
# 15. APPLICATION WORKFLOW
# =====================================================

elif selected == "Application Workflow":

    st.subheader("Application Readiness & Workflow")

    eligible, message = app.is_eligible()

    available = (
        applicant.monthly_income
        - applicant.monthly_expenses
        - applicant.existing_debt
    )

    affordable = (
        available >= 0
        and emi <= available
    )

    checks = [
        (
            "Applicant Eligibility",
            eligible,
            message
        ),
        (
            "Financial Affordability",
            affordable,
            "Proposed EMI is within available income"
            if affordable
            else "Review available income and proposed EMI"
        ),
        (
            "Terms Acceptance",
            app.terms_accepted,
            "Accepted" if app.terms_accepted else "Pending"
        )
    ]

    passed = sum(
        1 for item in checks if item[1]
    )

    progress = passed / len(checks)

    st.progress(progress)

    st.write(
        f"Application Readiness: {progress * 100:.0f}%"
    )

    for title, status, detail in checks:

        if status:
            st.success(f"✓ {title}: {detail}")
        else:
            st.warning(f"○ {title}: {detail}")

    approved = all(
        item[1] for item in checks
    )

    app.status = (
        "Approved"
        if approved
        else "In Review"
    )

    if approved:

        st.success(
            "APPLICATION STATUS: APPROVED"
        )

    else:

        st.warning(
            "APPLICATION STATUS: IN REVIEW"
        )

        st.info(
            "Complete the pending requirements to proceed."
        )


# =====================================================
# 16. REPAYMENT & RECEIPTS
# =====================================================

elif selected == "Repayment & Receipts":

    st.subheader("Repayment Management")

    paid = len(app.receipts)
    total_months = int(loan.months)

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Payments Completed",
        f"{paid}/{total_months}"
    )

    c2.metric(
        "Monthly EMI",
        money(emi)
    )

    c3.metric(
        "Receipts Issued",
        str(len(app.receipts))
    )

    progress = paid / max(total_months, 1)

    st.progress(
        min(max(progress, 0.0), 1.0)
    )

    st.write(
        f"Repayment Progress: {progress * 100:.1f}%"
    )

    st.divider()

    st.markdown("### Payment Records")

    if app.receipts:

        receipt_data = []

        for receipt in app.receipts:

            receipt_data.append({
                "Receipt ID": receipt.receipt_id,
                "Month": receipt.month_number,
                "Amount Paid": receipt.amount_paid
            })

        receipt_df = pd.DataFrame(receipt_data)

        st.dataframe(
            receipt_df,
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "Download Payment History (CSV)",
            receipt_df.to_csv(index=False),
            file_name="LoanWise_Payment_History.csv",
            mime="text/csv"
        )

    else:

        st.info("No payments recorded yet.")

    st.divider()

    st.markdown("### Make Payment")

    if paid >= total_months:

        st.success(
            "All installments have been paid."
        )

    elif app.status != "Approved":

        st.warning(
            "Complete the application workflow first."
        )

    else:

        st.write(
            f"Next Installment: {paid + 1}"
        )

        if st.button(
            "Pay Next Installment & Generate Receipt"
        ):

            receipt = app.pay_next_installment()

            if receipt is None:

                st.success(
                    "All installments have been paid."
                )

            else:

                st.success(
                    "Payment recorded successfully!"
                )

                st.write(
                    f"Receipt ID: {receipt.receipt_id}"
                )

                st.write(
                    f"Amount: {money(receipt.amount_paid)}"
                )

            st.rerun()


# =====================================================
# 17. BANK COMPARISON
# =====================================================

elif selected == "Bank Comparison":

    st.subheader("🏦 Bank Loan Comparison")

    st.write(
        "Compare two banks based on interest rates, "
        "processing fees, monthly EMI and total repayment."
    )

    st.info(
        "Enter estimated bank rates and fees "
        "to compare their loan costs."
    )

    st.divider()

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("### Bank A")

        bank_a = st.text_input(
            "Bank A Name",
            value="HBL",
            key="bank_a_name"
        )

        rate_a = st.number_input(
            "Annual Interest Rate (%)",
            min_value=0.0,
            max_value=100.0,
            value=15.0,
            key="rate_a"
        )

        fee_a = st.number_input(
            "Processing Fee (PKR)",
            min_value=0.0,
            value=2000.0,
            key="fee_a"
        )

    with col2:

        st.markdown("### Bank B")

        bank_b = st.text_input(
            "Bank B Name",
            value="UBL",
            key="bank_b_name"
        )

        rate_b = st.number_input(
            "Annual Interest Rate (%)",
            min_value=0.0,
            max_value=100.0,
            value=13.0,
            key="rate_b"
        )

        fee_b = st.number_input(
            "Processing Fee (PKR)",
            min_value=0.0,
            value=1500.0,
            key="fee_b"
        )

    st.divider()

    st.subheader("Common Loan Parameters")

    col1, col2 = st.columns(2)

    with col1:

        comparison_principal = st.number_input(
            "Loan Amount (PKR)",
            min_value=1.0,
            value=500000.0,
            key="comparison_principal"
        )

    with col2:

        comparison_months = st.number_input(
            "Loan Tenure (Months)",
            min_value=1,
            max_value=600,
            value=24,
            key="comparison_months"
        )

    if st.button(
        "Compare Banks",
        use_container_width=True
    ):

        if not bank_a.strip() or not bank_b.strip():

            st.error("Please enter both bank names.")

        else:

            emi_a = calculate_emi(
                comparison_principal,
                rate_a / 100,
                comparison_months
            )

            emi_b = calculate_emi(
                comparison_principal,
                rate_b / 100,
                comparison_months
            )

            interest_a = (
                emi_a * comparison_months
                - comparison_principal
            )

            interest_b = (
                emi_b * comparison_months
                - comparison_principal
            )

            total_a = (
                emi_a * comparison_months + fee_a
            )

            total_b = (
                emi_b * comparison_months + fee_b
            )

            st.session_state.bank_comparison_results = {
                "bank_a": bank_a.strip(),
                "bank_b": bank_b.strip(),
                "emi_a": emi_a,
                "emi_b": emi_b,
                "interest_a": interest_a,
                "interest_b": interest_b,
                "total_a": total_a,
                "total_b": total_b
            }

    result = st.session_state.bank_comparison_results

    if result is not None:

        st.divider()

        st.subheader("Comparison Results")

        col1, col2 = st.columns(2)

        with col1:

            st.markdown(f"### {result['bank_a']}")

            st.metric(
                "Monthly EMI",
                money(result["emi_a"])
            )

            st.metric(
                "Total Interest",
                money(result["interest_a"])
            )

            st.metric(
                "Total Repayment Including Fee",
                money(result["total_a"])
            )

        with col2:

            st.markdown(f"### {result['bank_b']}")

            st.metric(
                "Monthly EMI",
                money(result["emi_b"])
            )

            st.metric(
                "Total Interest",
                money(result["interest_b"])
            )

            st.metric(
                "Total Repayment Including Fee",
                money(result["total_b"])
            )

        st.subheader("Financial Cost Comparison")

        comparison_chart = pd.DataFrame({
            "Total Repayment (PKR)": [
                result["total_a"],
                result["total_b"]
            ]
        }, index=[
            result["bank_a"],
            result["bank_b"]
        ])

        st.bar_chart(comparison_chart)

        difference = abs(
            result["total_a"] - result["total_b"]
        )

        if result["total_a"] < result["total_b"]:

            st.success(
                f"{result['bank_a']} has a lower estimated "
                f"total cost by {money(difference)}."
            )

        elif result["total_b"] < result["total_a"]:

            st.success(
                f"{result['bank_b']} has a lower estimated "
                f"total cost by {money(difference)}."
            )

        else:

            st.info(
                "Both banks have the same estimated total cost."
            )

        st.caption(
            "Academic comparison only. Rates and fees are "
            "user-entered estimates. Taxes, insurance and "
            "other charges are excluded."
        )


# =====================================================
# 18. FOOTER
# =====================================================

if selected != "Welcome":

    st.divider()

    st.caption(
        "LOAN WISE | Smart Loan Analysis & Decision Intelligence "
        "| BS Financial Analytics"
    )
