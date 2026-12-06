import streamlit as st
import pandas as pd
import math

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
    "Bank Comparison",
    "Financial Formula Library"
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


st.title(selected)
st.caption(f"Loan Wise | {app.app_id}")
st.divider()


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
# 6. EXECUTIVE OVERVIEW
# =====================================================

if selected == screens[0]:

    st.subheader("Financial Overview")

    st.write(
        "A professional financial analytics platform "
        "for loan evaluation, EMI simulation, amortization "
        "and repayment tracking."
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Loan Principal",
        f"PKR {loan.principal:,.0f}"
    )

    c2.metric(
        "Monthly EMI",
        f"PKR {emi:,.2f}"
    )

    c3.metric(
        "Total Interest",
        f"PKR {interest:,.2f}"
    )

    c4.metric(
        "Application Status",
        app.status
    )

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

        st.write(
            f"Monthly Income: PKR "
            f"{applicant.monthly_income:,.2f}"
        )

        st.write(
            f"Credit Score: {applicant.credit_score}"
        )

    with col2:

        st.markdown("### Loan Summary")

        st.write(f"Tenure: {loan.months} months")

        st.write(
            f"Annual Rate: "
            f"{loan.annual_rate * 100:.2f}%"
        )

        st.write(
            f"Total Payable: PKR {total:,.2f}"
        )


# =====================================================
# 7. APPLICANT & ELIGIBILITY
# =====================================================

elif selected == screens[1]:

    st.subheader("Applicant Profile")

    with st.form("applicant_form"):

        name = st.text_input(
            "Full Name",
            applicant.full_name
        )

        cnic = st.text_input(
            "CNIC (13 digits)",
            applicant.cnic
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

                st.error(
                    "Monthly income must be greater than zero."
                )

            else:

                applicant.full_name = name.strip()
                applicant.cnic = cnic.strip()
                applicant.monthly_income = income
                applicant.monthly_expenses = expenses
                applicant.existing_debt = debt
                applicant.credit_score = int(score)

                st.session_state.risk_assessed = False
                st.session_state.insights_reviewed = False

                st.success(
                    "Applicant profile saved."
                )

                eligible, message = app.is_eligible()

                if eligible:
                    st.success(message)
                else:
                    st.warning(message)

    st.divider()

    st.subheader("Affordability Analysis")

    st.metric(
        "Disposable Income",
        f"PKR {applicant.disposable_income():,.2f}"
    )

    st.metric(
        "Proposed Monthly EMI",
        f"PKR {emi:,.2f}"
    )


# =====================================================
# 8. EMI & LOAN SIMULATOR
# =====================================================

elif selected == screens[2]:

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

            st.success(
                "Loan simulation updated successfully."
            )

            st.rerun()

    with col2:

        current_emi = loan.calculate_emi()

        st.markdown("### Simulation Results")

        st.metric(
            "Monthly EMI",
            f"PKR {current_emi:,.2f}"
        )

        st.metric(
            "Total Interest",
            f"PKR {loan.total_interest():,.2f}"
        )

        st.metric(
            "Total Payable",
            f"PKR {loan.total_payable():,.2f}"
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

    comparison_df = pd.DataFrame(
        [
            [
                "Monthly",
                comparison["monthly_compounding"]
            ],
            [
                "Daily",
                comparison["daily_compounding"]
            ],
            [
                "Continuous",
                comparison["continuous_limit"]
            ]
        ],
        columns=[
            "Compounding Method",
            "Future Value (PKR)"
        ]
    )

    st.dataframe(
        comparison_df,
        use_container_width=True,
        hide_index=True
    )


# =====================================================
# 9. AMORTIZATION SCHEDULE
# =====================================================

elif selected == screens[3]:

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
# 10. NUMERICAL & MATHEMATICAL LAB
# =====================================================

elif selected == screens[4]:

    st.subheader("Mathematical Analysis Lab")

    mono = analyzer.verify_monotonic_decrease(
        schedule
    )

    bounded = analyzer.verify_boundedness(
        schedule,
        loan.principal
    )

    implied = analyzer.solve_implied_annual_rate(
        loan.principal,
        loan.months,
        emi
    )

    comparison = analyzer.compare_discrete_vs_continuous(
        loan,
        2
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
# 11. CREDIT RISK ANALYSIS
# =====================================================

elif selected == screens[5]:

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
        f"PKR {applicant.monthly_income:,.2f}"
    )

    c3.metric(
        "Debt-to-Income Ratio",
        f"{debt_ratio:.2f}%"
    )

    st.divider()

    st.markdown("### Risk Evaluation")

    if applicant.credit_score >= 750 and debt_ratio <= 30:

        risk = "Low"
        explanation = (
            "Strong credit score and manageable debt obligations."
        )

    elif applicant.credit_score >= 650 and debt_ratio <= 40:

        risk = "Moderate"
        explanation = (
            "Applicant has a reasonable credit profile "
            "with some financial obligations."
        )

    else:

        risk = "High"
        explanation = (
            "Credit score or debt obligations indicate "
            "increased financial risk."
        )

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
# 12. FINANCIAL INSIGHTS
# =====================================================

elif selected == screens[6]:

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
        f"PKR {applicant.monthly_income:,.2f}"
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
                applicant.monthly_income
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
# 13. TERMS & APR DISCLOSURE
# =====================================================

elif selected == screens[7]:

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
# 14. APPLICATION WORKFLOW
# =====================================================

elif selected == screens[8]:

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

            st.success(
                f"✓ {title}: {detail}"
            )

        else:

            st.warning(
                f"○ {title}: {detail}"
            )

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
# 15. REPAYMENT & RECEIPTS
# =====================================================

elif selected == screens[9]:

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

        receipt_df = pd.DataFrame(
            receipt_data
        )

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

        st.info(
            "No payments recorded yet."
        )

    st.divider()

    st.markdown("### Make Payment")

    if paid >= total_months:

        st.success(
            "All installments have been paid."
        )

    elif app.status != "Approved":

        st.warning(
            "Complete and approve your application workflow first."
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
                    f"Amount: PKR {receipt.amount_paid:,.2f}"
                )

            st.rerun()


# =====================================================
# 16. BANK COMPARISON
# =====================================================

elif selected == screens[10]:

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

    def calculate_bank_emi(principal, annual_rate, months):

        monthly_rate = annual_rate / 12

        if monthly_rate == 0:
            return principal / months

        factor = (1 + monthly_rate) ** months

        return (
            principal * monthly_rate * factor
        ) / (factor - 1)

    if st.button(
        "Compare Banks",
        use_container_width=True
    ):

        if not bank_a.strip() or not bank_b.strip():

            st.error(
                "Please enter both bank names."
            )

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
# 17. FINANCIAL FORMULA LIBRARY
# =====================================================

elif selected == screens[11]:

    st.subheader("Financial Formula Library")

    st.write(
        "Explore the financial formulas and mathematical "
        "concepts used in Loan Wise."
    )

    st.info(
        "This section is an educational formula reference. "
        "It explains the mathematical concepts used in the project."
    )

    st.divider()

    # -------------------------------------------------
    # 1. EMI FORMULA
    # -------------------------------------------------

    st.markdown("### 1. Equated Monthly Installment (EMI)")

    st.latex(
        r"EMI = \frac{P \times r \times (1+r)^n}"
        r"{(1+r)^n-1}"
    )

    st.write(
        "**P:** Principal loan amount"
    )

    st.write(
        "**r:** Monthly interest rate in decimal"
    )

    st.write(
        "**n:** Total number of monthly installments"
    )

    st.caption(
        "EMI represents the fixed monthly installment "
        "paid by the borrower."
    )

    st.divider()

    # -------------------------------------------------
    # 2. DISPOSABLE INCOME
    # -------------------------------------------------

    st.markdown("### 2. Disposable Income")

    st.latex(
        r"Disposable\ Income = Income - Expenses - Existing\ Debt"
    )

    st.caption(
        "It represents the income remaining after monthly "
        "expenses and existing debt payments."
    )

    st.divider()

    # -------------------------------------------------
    # 3. TOTAL PAYABLE
    # -------------------------------------------------

    st.markdown("### 3. Total Payable")

    st.latex(
        r"Total\ Payable = EMI \times n"
    )

    st.caption(
        "It represents the total amount paid over the "
        "loan repayment period under a fixed EMI schedule."
    )

    st.divider()

    # -------------------------------------------------
    # 4. TOTAL INTEREST
    # -------------------------------------------------

    st.markdown("### 4. Total Interest")

    st.latex(
        r"Total\ Interest = Total\ Payable - Principal"
    )

    st.caption(
        "It represents the additional borrowing cost "
        "paid over the original loan amount."
    )

    st.divider()

    # -------------------------------------------------
    # 5. DEBT-TO-INCOME RATIO
    # -------------------------------------------------

    st.markdown("### 5. Debt-to-Income Ratio (DTI)")

    st.latex(
        r"DTI = \frac{Monthly\ Debt\ Obligations}"
        r"{Gross\ Monthly\ Income} \times 100"
    )

    st.caption(
        "It compares monthly debt obligations with gross "
        "monthly income. The interpretation depends on "
        "the lender's assessment criteria."
    )

    st.divider()

    # -------------------------------------------------
    # 6. AMORTIZATION
    # -------------------------------------------------

    st.markdown("### 6. Amortization Formulas")

    st.latex(
        r"Interest = Opening\ Balance \times Monthly\ Rate"
    )

    st.latex(
        r"Principal\ Repayment = EMI - Interest"
    )

    st.latex(
        r"Closing\ Balance = Opening\ Balance - Principal\ Repayment"
    )

    st.caption(
        "These formulas explain how each installment is "
        "divided between interest and principal repayment."
    )

    st.divider()

    # -------------------------------------------------
    # 7. COMPOUND INTEREST
    # -------------------------------------------------

    st.markdown("### 7. Compound Interest")

    st.latex(
        r"A = P\left(1+\frac{r}{n}\right)^{nt}"
    )

    st.write("**A:** Future value")

    st.write("**P:** Principal amount")

    st.write("**r:** Annual interest rate")

    st.write("**n:** Compounding periods per year")

    st.write("**t:** Time in years")

    st.caption(
        "Compound interest means interest is calculated "
        "on the principal and previously accumulated interest."
    )

    st.divider()

    # -------------------------------------------------
    # 8. CONTINUOUS COMPOUNDING
    # -------------------------------------------------

    st.markdown("### 8. Continuous Compounding")

    st.latex(
        r"A = Pe^{rt}"
    )

    st.caption(
        "It calculates future value when compounding "
        "takes place continuously."
    )

    st.divider()

    # -------------------------------------------------
    # 9. MONOTONICITY
    # -------------------------------------------------

    st.markdown("### 9. Monotonicity")

    st.latex(
        r"B_{n+1} \leq B_n"
    )

    st.caption(
        "In the loan repayment schedule, the remaining "
        "balance should not increase from one installment "
        "to the next."
    )

    st.divider()

    # -------------------------------------------------
    # 10. BOUNDEDNESS
    # -------------------------------------------------

    st.markdown("### 10. Boundedness")

    st.latex(
        r"0 \leq B_n \leq P"
    )

    st.caption(
        "The remaining loan balance should stay between "
        "zero and the original principal amount."
    )

    st.divider()

    # -------------------------------------------------
    # 11. BISECTION METHOD
    # -------------------------------------------------

    st.markdown("### 11. Bisection Method")

    st.latex(
        r"c = \frac{a+b}{2}"
    )

    st.write(
        "**a:** Lower bound"
    )

    st.write(
        "**b:** Upper bound"
    )

    st.write(
        "**c:** Midpoint"
    )

    st.caption(
        "Bisection is a numerical method that repeatedly "
        "divides an interval to estimate an unknown value. "
        "In Loan Wise, it is used to estimate an implied "
        "annual interest rate from a target EMI."
    )

    st.divider()

    st.warning(
        "These formulas are provided for educational reference. "
        "Actual loan costs may also depend on fees, taxes, "
        "insurance and other charges."
    )


# =====================================================
# 18. FOOTER
# =====================================================

st.divider()

st.caption(
    "LOAN WISE | Financial Analytics System | "
    "Academic Demonstration Project"
)
