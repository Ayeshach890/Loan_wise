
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
# 2. PROFESSIONAL DESIGN SYSTEM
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
    color: #F8FAFC;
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
    color: #F8FAFC !important;
}

h2 {
    font-size: 21px !important;
    color: #F8FAFC !important;
}

h3 {
    font-size: 17px !important;
    color: #F8FAFC !important;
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
    color: #F8FAFC !important;
}

[data-testid="stMetricLabel"] {
    font-size: 12px !important;
    color: #CBD5E1 !important;
}

.stButton > button {
    font-size: 13px !important;
    padding: 5px 12px;
    border-radius: 7px;
    background: #4F46E5;
    color: white;
    border: none;
}

.stButton > button:hover {
    background: #6366F1;
    color: white;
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

.hero-box {
    background: linear-gradient(120deg, #111827, #1E293B);
    border: 1px solid #334155;
    border-radius: 16px;
    padding: 45px 35px;
    margin-top: 10px;
    margin-bottom: 25px;
}

.hero-title {
    color: #F8FAFC;
    font-size: 43px;
    font-weight: 800;
    letter-spacing: 2px;
}

.hero-subtitle {
    color: #818CF8;
    font-size: 21px;
    font-weight: 600;
    margin-top: 12px;
}

.hero-description {
    color: #CBD5E1;
    font-size: 15px;
    line-height: 1.9;
    margin-top: 18px;
    max-width: 750px;
}

.hero-tag {
    display: inline-block;
    color: #A5B4FC;
    border: 1px solid #4F46E5;
    padding: 8px 15px;
    border-radius: 20px;
    margin-top: 22px;
    font-size: 11px;
    letter-spacing: 1px;
}

.feature-card {
    background: #1E293B;
    border: 1px solid #334155;
    padding: 20px;
    border-radius: 12px;
    min-height: 135px;
}

.feature-title {
    color: #A5B4FC;
    font-size: 16px;
    font-weight: 700;
    margin-bottom: 10px;
}

.feature-description {
    color: #CBD5E1;
    font-size: 13px;
    line-height: 1.7;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# 3. INITIAL DATA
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

if "risk_assessed" not in st.session_state:
    st.session_state.risk_assessed = False

if "insights_reviewed" not in st.session_state:
    st.session_state.insights_reviewed = False


app = st.session_state.application
applicant = app.applicant
loan = app.loan

analyzer = LoanMathematicalAnalyzer()


# =====================================================
# 4. NAVIGATION
# =====================================================

screens = [
    "Landing Page",
    "Executive Overview",
    "Applicant & Eligibility",
    "EMI & Loan Simulator",
    "Amortization Schedule",
    "Numerical & Math Lab",
    "Credit Risk Analysis",
    "Financial Insights",
    "Terms & APR Disclosure",
    "Application Workflow",
    "Repayment & Receipts",
    "Bank Comparison"
]

st.sidebar.markdown("# 🏦 LOAN WISE")
st.sidebar.caption("Financial Analytics Suite")
st.sidebar.divider()

selected = st.sidebar.radio(
    "NAVIGATION",
    screens
)

st.sidebar.divider()

st.sidebar.markdown("### Application Details")
st.sidebar.write(f"**Reference:** {app.app_id}")
st.sidebar.write(f"**Status:** {app.status}")
st.sidebar.caption("Financial Analytics Project")


# =====================================================
# 5. COMMON CALCULATIONS
# =====================================================

emi = loan.calculate_emi()
total = loan.total_payable()
interest = loan.total_interest()
schedule = loan.generate_schedule()

monthly_income = applicant.monthly_income

if monthly_income > 0:
    debt_ratio = (
        (applicant.existing_debt + emi)
        / monthly_income
    ) * 100
else:
    debt_ratio = 100


# =====================================================
# 6. LANDING PAGE
# =====================================================

if selected == "Landing Page":

    st.markdown("""
    <div class="hero-box">

        <div class="hero-title">
            🏦 LOAN WISE
        </div>

        <div class="hero-subtitle">
            Smart Loan Analysis & Decision Intelligence
        </div>

        <div class="hero-description">
            Welcome to Loan Wise, a financial analytics
            platform designed to simplify loan evaluation,
            EMI simulation, mathematical analysis and
            intelligent financial decision-making.

            <br><br>

            The platform combines financial mathematics,
            loan modelling and analytical tools to support
            informed lending decisions.
        </div>

        <div class="hero-tag">
            FINANCIAL ANALYTICS PROJECT
        </div>

    </div>
    """, unsafe_allow_html=True)

    st.subheader("Explore Loan Wise")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-title">
                📊 Financial Analysis
            </div>
            <div class="feature-description">
                Evaluate loan affordability, interest
                costs and financial performance.
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-title">
                🧮 Mathematical Modelling
            </div>
            <div class="feature-description">
                Apply financial mathematics, EMI
                calculations and amortization models.
            </div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-title">
                🏦 Loan Decision Intelligence
            </div>
            <div class="feature-description">
                Analyze credit risk and compare
                financial alternatives.
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.divider()

    st.subheader("Platform Highlights")

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Loan Principal", f"PKR {loan.principal:,.0f}")
    c2.metric("Monthly EMI", f"PKR {emi:,.2f}")
    c3.metric("Interest Rate", f"{loan.annual_rate * 100:.2f}%")
    c4.metric("Loan Tenure", f"{loan.months} Months")

    st.info(
        "Select a module from the left navigation panel "
        "to explore the Loan Wise platform."
    )


# =====================================================
# 7. EXECUTIVE OVERVIEW
# =====================================================

elif selected == "Executive Overview":

    st.subheader("Financial Overview")

    st.write(
        "A professional financial analytics platform "
        "for loan evaluation, EMI simulation, amortization "
        "and repayment tracking."
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Loan Principal", f"PKR {loan.principal:,.0f}")
    c2.metric("Monthly EMI", f"PKR {emi:,.2f}")
    c3.metric("Total Interest", f"PKR {interest:,.2f}")
    c4.metric("Application Status", app.status)

    st.divider()

    st.subheader("Loan Principal vs Interest")

    chart_data = pd.DataFrame({
        "Amount (PKR)": {
            "Principal": loan.principal,
            "Interest": interest
        }
    })

    st.bar_chart(chart_data)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### Applicant")
        st.write(applicant.full_name)
        st.write(f"Monthly Income: PKR {applicant.monthly_income:,.2f}")
        st.write(f"Credit Score: {applicant.credit_score}")

    with col2:
        st.markdown("### Loan Summary")
        st.write(f"Tenure: {loan.months} months")
        st.write(f"Annual Rate: {loan.annual_rate * 100:.2f}%")
        st.write(f"Total Payable: PKR {total:,.2f}")


# =====================================================
# 8. APPLICANT & ELIGIBILITY
# =====================================================

elif selected == "Applicant & Eligibility":

    st.subheader("Applicant Profile")

    with st.form("applicant_form"):

        name = st.text_input("Full Name", applicant.full_name)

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
            "Existing Debt / EMI (PKR)",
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
            "Save & Evaluate Eligibility"
        )

        if submitted:

            if not name.strip():
                st.error("Applicant name is required.")

            elif income <= 0:
                st.error("Monthly income must be greater than zero.")

            else:
                applicant.full_name = name.strip()
                applicant.monthly_income = income
                applicant.monthly_expenses = expenses
                applicant.existing_debt = debt
                applicant.credit_score = int(score)

                st.session_state.risk_assessed = False
                st.session_state.insights_reviewed = False

                st.success("Applicant profile saved.")

                eligible, message = app.is_eligible()

                if eligible:
                    st.success(message)
                else:
                    st.warning(message)

    st.divider()

    st.subheader("Affordability Analysis")

    c1, c2 = st.columns(2)

    c1.metric(
        "Disposable Income",
        f"PKR {applicant.disposable_income():,.2f}"
    )

    c2.metric(
        "Proposed Monthly EMI",
        f"PKR {emi:,.2f}"
    )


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

            st.session_state.risk_assessed = False
            st.session_state.insights_reviewed = False

            st.success("Loan simulation updated successfully.")
            st.rerun()

    with col2:

        current_emi = loan.calculate_emi()

        st.markdown("### Simulation Results")

        st.metric("Monthly EMI", f"PKR {current_emi:,.2f}")
        st.metric("Total Interest", f"PKR {loan.total_interest():,.2f}")
        st.metric("Total Payable", f"PKR {loan.total_payable():,.2f}")

    st.divider()

    st.subheader("Compounding Comparison")

    years = st.number_input(
        "Comparison Period (Years)",
        min_value=0.0,
        max_value=100.0,
        value=2.0
    )

    comparison = analyzer.compare_discrete_vs_continuous(
        loan, years
    )

    comparison_df = pd.DataFrame(
        [
            ["Monthly", comparison["monthly_compounding"]],
            ["Daily", comparison["daily_compounding"]],
            ["Continuous", comparison["continuous_limit"]]
        ],
        columns=["Compounding Method", "Future Value (PKR)"]
    )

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


# =====================================================
# 11. NUMERICAL & MATHEMATICAL LAB
# =====================================================

elif selected == "Numerical & Math Lab":

    st.subheader("Mathematical Analysis Lab")

    mono = analyzer.verify_monotonic_decrease(schedule)

    bounded = analyzer.verify_boundedness(
        schedule, loan.principal
    )

    implied = analyzer.solve_implied_annual_rate(
        loan.principal,
        loan.months,
        emi
    )

    comparison = analyzer.compare_discrete_vs_continuous(
        loan, 2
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

    st.markdown("### Compounding Analysis (2 Years)")

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Monthly",
        f"PKR {comparison['monthly_compounding']:,.2f}"
    )

    c2.metric(
        "Daily",
        f"PKR {comparison['daily_compounding']:,.2f}"
    )

    c3.metric(
        "Continuous",
        f"PKR {comparison['continuous_limit']:,.2f}"
    )

    st.info(
        "The mathematical lab evaluates loan balance behavior, "
        "boundedness and the relationship between discrete "
        "and continuous compounding."
    )


# =====================================================
# 12. CREDIT RISK ANALYSIS
# =====================================================

elif selected == "Credit Risk Analysis":

    st.subheader("Credit Risk Assessment")

    st.write(
        "Analyze applicant creditworthiness using "
        "credit score, income and debt obligations."
    )

    st.divider()

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Credit Score",
        applicant.credit_score
    )

    c2.metric(
        "Monthly Income",
        f"PKR {monthly_income:,.0f}"
    )

    c3.metric(
        "Debt-to-Income Ratio",
        f"{debt_ratio:.2f}%"
    )

    st.divider()

    st.markdown("### Risk Evaluation")

    if applicant.credit_score >= 750 and debt_ratio <= 30:
        risk = "Low"
        explanation = "Strong credit score and manageable debt obligations."

    elif applicant.credit_score >= 650 and debt_ratio <= 40:
        risk = "Moderate"
        explanation = "Applicant has a reasonable credit profile with some financial obligations."

    else:
        risk = "High"
        explanation = "Credit score or debt obligations indicate increased financial risk."

    if risk == "Low":
        st.success("Risk Category: LOW")

    elif risk == "Moderate":
        st.warning("Risk Category: MODERATE")

    else:
        st.error("Risk Category: HIGH")

    st.write(explanation)

    st.divider()

    st.markdown("### Risk Assessment Factors")

    factors = pd.DataFrame({
        "Factor": [
            "Credit Score",
            "Debt-to-Income Ratio",
            "Monthly Disposable Income"
        ],
        "Applicant Value": [
            applicant.credit_score,
            f"{debt_ratio:.2f}%",
            f"PKR {applicant.disposable_income():,.2f}"
        ]
    })

    st.dataframe(
        factors,
        use_container_width=True,
        hide_index=True
    )

    st.info(
        "This is an academic risk classification model, "
        "not an official bank credit decision or verified credit report."
    )

    if st.button("Complete Risk Assessment"):

        st.session_state.risk_assessed = True

        st.success(
            f"Credit risk assessment completed. Category: {risk}"
        )


# =====================================================
# 13. FINANCIAL INSIGHTS
# =====================================================

elif selected == "Financial Insights":

    st.subheader("Financial Performance & Insights")

    st.write(
        "Explore the relationship between income, expenses, "
        "loan repayments and total borrowing costs."
    )

    st.divider()

    disposable = applicant.disposable_income()

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Monthly Income",
        f"PKR {monthly_income:,.2f}"
    )

    c2.metric(
        "Monthly Expenses",
        f"PKR {applicant.monthly_expenses:,.2f}"
    )

    c3.metric(
        "Disposable Income",
        f"PKR {disposable:,.2f}"
    )

    st.divider()

    st.markdown("### Income Allocation")

    income_data = pd.DataFrame({
        "Monthly Amount (PKR)": {
            "Living Expenses": applicant.monthly_expenses,
            "Existing Debt": applicant.existing_debt,
            "Proposed EMI": emi,
            "Remaining Income": max(
                0,
                monthly_income
                - applicant.monthly_expenses
                - applicant.existing_debt
                - emi
            )
        }
    })

    st.bar_chart(income_data)

    st.divider()

    st.markdown("### Loan Cost Analysis")

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "Principal Amount",
            f"PKR {loan.principal:,.2f}"
        )

        st.metric(
            "Total Interest",
            f"PKR {interest:,.2f}"
        )

    with col2:

        st.metric(
            "Total Repayment",
            f"PKR {total:,.2f}"
        )

        interest_share = (
            interest / total * 100
            if total > 0 else 0
        )

        st.metric(
            "Interest Share",
            f"{interest_share:.2f}%"
        )

    st.divider()

    st.markdown("### Financial Observations")

    if disposable >= emi:

        st.success(
            "The applicant's disposable income is sufficient "
            "to cover the proposed monthly EMI."
        )

    else:

        st.warning(
            "The proposed EMI exceeds the applicant's "
            "disposable income."
        )

    if debt_ratio <= 30:

        st.info(
            "Debt obligations are relatively low compared "
            "to monthly income."
        )

    elif debt_ratio <= 40:

        st.warning(
            "Debt obligations require careful monitoring."
        )

    else:

        st.error(
            "High debt obligations may affect repayment capacity."
        )

    st.caption(
        "Insights are based on entered demonstration data "
        "and mathematical calculations."
    )

    if st.button("Mark Financial Insights as Reviewed"):

        st.session_state.insights_reviewed = True

        st.success(
            "Financial insights marked as reviewed."
        )


# =====================================================
# 14. TERMS & APR DISCLOSURE
# =====================================================

elif selected == "Terms & APR Disclosure":

    st.subheader("APR Disclosure & Loan Agreement")

    disclosures = {
        "Application Reference": app.app_id,
        "Principal Amount": f"PKR {loan.principal:,.2f}",
        "Annual Interest Rate": f"{loan.annual_rate * 100:.2f}%",
        "Monthly EMI": f"PKR {emi:,.2f}",
        "Repayment Tenure": f"{loan.months} Months",
        "Total Interest": f"PKR {interest:,.2f}",
        "Total Payable": f"PKR {total:,.2f}"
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

    checks = [
        (
            "Income & Eligibility",
            eligible,
            message
        ),
        (
            "Credit Risk Analysis",
            st.session_state.risk_assessed,
            "Risk assessment completed"
            if st.session_state.risk_assessed
            else "Pending risk assessment"
        ),
        (
            "Financial Insights",
            st.session_state.insights_reviewed,
            "Financial insights reviewed"
            if st.session_state.insights_reviewed
            else "Pending financial review"
        ),
        (
            "Terms Acceptance",
            app.terms_accepted,
            "Accepted"
            if app.terms_accepted
            else "Pending"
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
            "Complete all pending requirements to proceed."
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
        f"PKR {emi:,.2f}"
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

        st.success("All installments have been paid.")

    elif app.status != "Approved":

        st.warning(
            "Complete and approve your application workflow first."
        )

    else:

        st.write(f"Next Installment: {paid + 1}")

        if st.button("Pay Next Installment & Generate Receipt"):

            receipt = app.pay_next_installment()

            if receipt is None:

                st.success("All installments have been paid.")

            else:

                st.success("Payment recorded successfully!")

                st.write(f"Receipt ID: {receipt.receipt_id}")

                st.write(
                    f"Amount: PKR {receipt.amount_paid:,.2f}"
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
        "Enter the loan rates and fees offered by the "
        "banks to compare their estimated costs."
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

    st.markdown("### Common Loan Parameters")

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

    def calculate_bank_emi(principal, monthly_rate, months):

        if monthly_rate == 0:
            return principal / months

        factor = (1 + monthly_rate) ** months

        return (
            principal * monthly_rate * factor
        ) / (factor - 1)

    if st.button("Compare Banks", use_container_width=True):

        if not bank_a.strip() or not bank_b.strip():

            st.error("Please enter both bank names.")

        else:

            emi_a = calculate_bank_emi(
                comparison_principal,
                rate_a / 100 / 12,
                comparison_months
            )

            emi_b = calculate_bank_emi(
                comparison_principal,
                rate_b / 100 / 12,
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

    if "bank_comparison_results" in st.session_state:

        result = st.session_state.bank_comparison_results

        st.divider()

        st.subheader("Comparison Results")

        col1, col2 = st.columns(2)

        with col1:

            st.markdown(f"### {result['bank_a']}")

            st.metric(
                "Monthly EMI",
                f"PKR {result['emi_a']:,.2f}"
            )

            st.metric(
                "Total Interest",
                f"PKR {result['interest_a']:,.2f}"
            )

            st.metric(
                "Total Repayment (Including Fee)",
                f"PKR {result['total_a']:,.2f}"
            )

        with col2:

            st.markdown(f"### {result['bank_b']}")

            st.metric(
                "Monthly EMI",
                f"PKR {result['emi_b']:,.2f}"
            )

            st.metric(
                "Total Interest",
                f"PKR {result['interest_b']:,.2f}"
            )

            st.metric(
                "Total Repayment (Including Fee)",
                f"PKR {result['total_b']:,.2f}"
            )

        st.divider()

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
                f"total cost by PKR {difference:,.2f}."
            )

        elif result["total_b"] < result["total_a"]:

            st.success(
                f"{result['bank_b']} has a lower estimated "
                f"total cost by PKR {difference:,.2f}."
            )

        else:

            st.info(
                "Both banks have the same estimated total cost."
            )

        st.caption(
            "Academic comparison only. Rates and fees are "
            "user-entered estimates, not verified bank offers. "
            "Taxes, insurance and other charges are excluded."
        )


# =====================================================
# 18. FOOTER
# =====================================================

st.divider()

st.caption(
    "LOAN WISE | Financial Analytics System | "
    "Academic Demonstration Project"
)
