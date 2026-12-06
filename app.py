        "Explore the financial formulas and mathematical "
        "concepts used in Loan Wise."
    )

    st.info(
        "This screen is a formula reference for learning and presentation. "
        "It explains the calculations and mathematical concepts used in "
        "the project; it does not add new loan-calculation functionality."
    )

    st.divider()

    st.markdown("### 1. EMI Calculation")
    st.latex(r"EMI = \frac{P \times r(1+r)^n}{(1+r)^n-1}")
    st.write("P = Principal Amount")
    st.write("r = Monthly Interest Rate (Annual Rate / 12 / 100)")
    st.write("n = Number of Monthly Installments")
    st.caption("For a zero-interest loan: EMI = Principal / Number of Months.")

    st.divider()

    st.markdown("### 2. Disposable Income")
    st.latex(r"Disposable\ Income = Monthly\ Income - Monthly\ Expenses - Existing\ Debt")
    st.write(
        "Shows the income remaining after monthly expenses "
        "and existing debt payments."
    )

    st.divider()

    st.markdown("### 3. Total Payable")
    st.latex(r"Total\ Payable = EMI \times Number\ of\ Months")
    st.write(
        "Represents the total of fixed monthly installments over the loan tenure. "
        "This excludes separate fees or other charges."
    )

    st.divider()

    st.markdown("### 4. Total Interest")
    st.latex(r"Total\ Interest = Total\ Payable - Principal")
    st.write(
        "Shows the total interest cost when total payable consists only "
        "of the loan installments."
    )

    st.divider()

    st.markdown("### 5. Debt-to-Income Ratio")
    st.latex(
        r"DTI = \frac{Existing\ Debt + Proposed\ EMI}{Monthly\ Income}"
        r"\times 100"
    )
    st.write(
        "Measures existing debt payments plus the proposed EMI "
        "as a percentage of monthly income."
    )

    st.divider()

    st.markdown("### 6. Amortization Calculations")
    st.latex(r"Interest = Opening\ Balance \times Monthly\ Rate")
    st.latex(r"Principal\ Repaid = EMI - Interest")
    st.latex(r"Closing\ Balance = Opening\ Balance - Principal\ Repaid")
    st.write(
        "These formulas explain how each installment is divided "
        "between principal repayment and interest."
    )

    st.divider()

    st.markdown("### 7. Compound Interest")
    st.latex(r"A = P\left(1+\frac{r}{m}\right)^{mt}")
    st.write("P = Initial Principal")
    st.write("r = Annual Interest Rate (in decimal form)")
    st.write("m = Compounding Frequency per Year")
    st.write("t = Time in Years")

    st.divider()

    st.markdown("### 8. Continuous Compounding")
    st.latex(r"A = Pe^{rt}")
    st.write(
        "Represents the mathematical limit of compounding "
        "as the compounding frequency increases continuously."
    )

    st.divider()

    st.markdown("### 9. Monotonicity")
    st.latex(r"B_{n+1} \leq B_n")
    st.write(
        "The remaining loan balance should not increase "
        "from one installment to the next."
    )

    st.divider()

    st.markdown("### 10. Boundedness")
    st.latex(r"0 \leq Remaining\ Balance \leq Principal")
    st.write(
        "Checks that each remaining loan balance stays "
        "between zero and the original principal."
    )

    st.divider()

    st.markdown("### 11. Bisection Method")
    st.latex(r"Midpoint = \frac{Lower\ Bound + Upper\ Bound}{2}")
    st.write(
        "A numerical method used in Loan Wise to estimate "
        "an unknown annual interest rate from a target EMI."
    )

    st.info(
        "Note: The displayed formulas are educational explanations of the "
        "project's financial and mathematical concepts. Bank rates and fees "
        "entered in the comparison screen are user-provided estimates."
    )


# =====================================================
# 18. FOOTER
# =====================================================

st.divider()

st.caption(
