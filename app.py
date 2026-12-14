
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from datetime import date
from scipy.optimize import brentq

# =========================================================
# FINVERSE X | Integrated Financial Intelligence Platform
# =========================================================

st.set_page_config(
    page_title="FINVERSE X | Financial Intelligence",
    page_icon="💠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------------- THEME ----------------------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}
.stApp {
    background: #08111f;
    color: #e8eef8;
}
[data-testid="stSidebar"] {
    background: #0d192a;
    border-right: 1px solid #20324a;
}
[data-testid="stMetric"] {
    background: linear-gradient(135deg,#13253b,#102033);
    padding: 18px;
    border: 1px solid #263c56;
    border-radius: 14px;
}
[data-testid="stMetricValue"] {
    color: #41e0c0;
}
h1, h2, h3 {
    color: #f2f7ff;
}
p, label, span {
    color: #d0d9e7;
}
div.stButton > button {
    background: linear-gradient(90deg,#0eaa9b,#2875c7);
    color: white;
    border: 0;
    border-radius: 9px;
    font-weight: 600;
}
div.stButton > button:hover {
    border: 1px solid #41e0c0;
    color: white;
}
div[data-testid="stDataFrame"] {
    border: 1px solid #263c56;
    border-radius: 10px;
}
.hero {
    background: linear-gradient(110deg,#102b43,#123b50,#115b62);
    border: 1px solid #286b76;
    padding: 28px;
    border-radius: 18px;
    margin-bottom: 22px;
}
.hero h1 {
    font-size: 36px;
    margin-bottom: 5px;
}
.hero p {
    color: #c6e9e8;
    font-size: 15px;
}
.section-card {
    background: #102033;
    border: 1px solid #263c56;
    border-radius: 14px;
    padding: 18px;
}
.small-muted {
    color: #8fa6bf;
    font-size: 13px;
}
</style>
""", unsafe_allow_html=True)


# ---------------------- SAMPLE DATA ----------------------

if "transactions" not in st.session_state:
    st.session_state.transactions = pd.DataFrame([
        ["2026-12-01", "Sales Revenue", "Income", 4500000, "ABC001"],
        ["2026-12-02", "Raw Material", "Expense", 1200000, "ABC002"],
        ["2026-12-03", "Salaries", "Expense", 650000, "ABC003"],
        ["2026-12-04", "Office Rent", "Expense", 180000, "ABC004"],
        ["2026-12-05", "Sales Revenue", "Income", 3800000, "ABC005"],
        ["2026-12-06", "Utilities", "Expense", 95000, "ABC006"],
        ["2026-12-07", "Marketing", "Expense", 150000, "ABC007"],
        ["2026-12-08", "Raw Material", "Expense", 950000, "ABC008"],
        ["2026-12-09", "Sales Revenue", "Income", 4200000, "ABC009"],
        ["2026-12-10", "Transport", "Expense", 110000, "ABC010"],
        ["2026-12-11", "Equipment", "Asset", 750000, "ABC011"],
        ["2026-12-12", "Bank Loan", "Liability", 1500000, "ABC012"],
        ["2026-12-13", "Sales Revenue", "Income", 2900000, "ABC013"],
        ["2026-12-14", "Salaries", "Expense", 650000, "ABC014"],
    ], columns=["Date", "Description", "Category", "Amount", "Reference"])

if "budgets" not in st.session_state:
    st.session_state.budgets = pd.DataFrame({
        "Department": ["Production", "Marketing", "HR", "Finance", "IT"],
        "Budget": [3000000, 1200000, 800000, 900000, 700000],
        "Actual": [2750000, 1350000, 720000, 820000, 760000]
    })


# ---------------------- FINANCIAL ENGINE -----------------

def money(value):
    return f"PKR {value:,.0f}"

def calculate_irr(cash_flows):
    try:
        return brentq(
            lambda r: sum(
                cf / ((1 + r) ** i)
                for i, cf in enumerate(cash_flows)
            ),
            -0.999,
            10
        )
    except Exception:
        return None

def financial_metrics(revenue, expenses, assets, liabilities, cash):
    profit = revenue - expenses
    current_ratio = 1.65
    debt_equity = liabilities / max(assets - liabilities, 1)
    net_margin = profit / max(revenue, 1) * 100

    return {
        "profit": profit,
        "net_margin": net_margin,
        "current_ratio": current_ratio,
        "debt_equity": debt_equity,
        "cash": cash
    }

def make_transactions():
    return st.session_state.transactions.copy()


# ---------------------- SIDEBAR --------------------------

with st.sidebar:
    st.markdown("# 💠 FINVERSE X")
    st.caption("THE INTELLIGENCE BEHIND EVERY FINANCIAL DECISION")
    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "Executive Dashboard",
            "AccountIQ",
            "TwinFinance",
            "CapitalMind",
            "RiskGuard",
            "TreasuryFlow",
            "StrategyOS",
            "FINVERSE AI"
        ]
    )

    st.divider()
    st.markdown("**Organization**")
    company = st.selectbox(
        "Select Company",
        ["ABC Manufacturing", "Demo Enterprises"]
    )
    st.caption("Prototype Environment • Pakistan")
    st.caption("Currency: PKR")


# ---------------------- DATA ENGINE ----------------------

transactions = make_transactions()

income_data = transactions[
    transactions["Category"] == "Income"
]
expense_data = transactions[
    transactions["Category"] == "Expense"
]

revenue = income_data["Amount"].sum()
expenses = expense_data["Amount"].sum()
net_profit = revenue - expenses

assets = 18500000
liabilities = 7200000
equity = assets - liabilities
cash_balance = 4200000

metrics = financial_metrics(
    revenue, expenses, assets, liabilities, cash_balance
)


# ---------------------- HEADER ---------------------------

st.markdown("""
<div class="hero">
    <h1>💠 FINVERSE X</h1>
    <p>Integrated Enterprise Financial Intelligence Platform</p>
    <p>Accounting • Forecasting • Investment • Risk • Treasury • Strategy • AI</p>
</div>
""", unsafe_allow_html=True)

st.caption(
    f"Organization: {company}  |  Reporting date: {date.today().strftime('%d %B %Y')}"
)


# =========================================================
# 1. EXECUTIVE DASHBOARD
# =========================================================

if page == "Executive Dashboard":

    st.title("Executive Intelligence Dashboard")
    st.caption("A unified view of financial performance and business health.")

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Revenue", money(revenue), "Demo data")
    c2.metric("Operating Expenses", money(expenses))
    c3.metric("Net Profit", money(net_profit))
    c4.metric("Cash Balance", money(cash_balance))

    c5, c6, c7 = st.columns(3)
    c5.metric("Total Assets", money(assets))
    c6.metric("Total Liabilities", money(liabilities))
    c7.metric("Shareholders' Equity", money(equity))

    st.divider()

    left, right = st.columns(2)

    with left:
        st.subheader("Revenue vs Expenses")
        chart_df = pd.DataFrame({
            "Financial Metric": ["Revenue", "Expenses", "Net Profit"],
            "Amount": [revenue, expenses, net_profit]
        })
        fig = px.bar(
            chart_df,
            x="Financial Metric",
            y="Amount",
            color="Financial Metric",
            title="Financial Performance (PKR)"
        )
        fig.update_layout(
            template="plotly_dark",
            paper_bgcolor="#102033",
            plot_bgcolor="#102033",
            showlegend=False
        )
        st.plotly_chart(fig, use_container_width=True)

    with right:
        st.subheader("Expense Composition")
        if not expense_data.empty:
            expense_chart = expense_data.groupby(
                "Description"
            )["Amount"].sum().reset_index()

            fig = px.pie(
                expense_chart,
                names="Description",
                values="Amount",
                hole=0.55
            )
            fig.update_layout(
                template="plotly_dark",
                paper_bgcolor="#102033"
            )
            st.plotly_chart(fig, use_container_width=True)

    st.divider()
    st.subheader("Financial Health Indicators")

    h1, h2, h3 = st.columns(3)
    h1.metric("Net Profit Margin", f"{metrics['net_margin']:.2f}%")
    h2.metric("Debt to Equity", f"{metrics['debt_equity']:.2f}x")
    h3.metric("Current Ratio", "1.65x", "Illustrative input")

    st.info(
        "Dashboard figures are illustrative prototype data. "
        "Upload verified company records before using them for decisions."
    )


# =========================================================
# 2. ACCOUNTIQ
# =========================================================

elif page == "AccountIQ":

    st.title("📘 AccountIQ")
    st.caption("Accounting records, transaction analysis and financial reporting.")

    st.subheader("Transaction Management")

    uploaded_file = st.file_uploader(
        "Upload transactions CSV",
        type=["csv"]
    )

    if uploaded_file:
        try:
            uploaded_df = pd.read_csv(uploaded_file)
            required = ["Date", "Description", "Category", "Amount", "Reference"]

            if all(col in uploaded_df.columns for col in required):
                uploaded_df["Amount"] = pd.to_numeric(
                    uploaded_df["Amount"], errors="coerce"
                )
                uploaded_df = uploaded_df.dropna(subset=["Amount"])

                st.session_state.transactions = uploaded_df[required]
                st.success("Transactions uploaded successfully.")
                st.rerun()
            else:
                st.error("CSV must contain: " + ", ".join(required))
        except Exception as error:
            st.error(f"Could not read CSV: {error}")

    st.markdown("**Add New Transaction**")

    with st.form("transaction_form"):
        a, b = st.columns(2)
        trans_date = a.date_input("Transaction Date")
        description = b.text_input("Description")
        category = a.selectbox(
            "Category",
            ["Income", "Expense", "Asset", "Liability", "Equity"]
        )
        amount = b.number_input(
            "Amount (PKR)",
            min_value=0.0,
            step=1000.0
        )
        reference = st.text_input("Reference Number")

        submitted = st.form_submit_button("Add Transaction")

        if submitted:
            if description.strip() and amount > 0:
                new_row = pd.DataFrame([{
                    "Date": str(trans_date),
                    "Description": description,
                    "Category": category,
                    "Amount": amount,
                    "Reference": reference or "MANUAL"
                }])
                st.session_state.transactions = pd.concat(
                    [st.session_state.transactions, new_row],
                    ignore_index=True
                )
                st.success("Transaction added.")
                st.rerun()
            else:
                st.warning("Enter a description and positive amount.")

    st.divider()
    st.subheader("General Transaction Ledger")
    st.dataframe(
        st.session_state.transactions,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        "Download Ledger CSV",
        st.session_state.transactions.to_csv(index=False),
        file_name="finverse_ledger.csv",
        mime="text/csv"
    )

    st.divider()
    st.subheader("Financial Summary")

    ledger = st.session_state.transactions
    income = ledger.loc[
        ledger["Category"] == "Income", "Amount"
    ].sum()
    expense = ledger.loc[
        ledger["Category"] == "Expense", "Amount"
    ].sum()

    x, y, z = st.columns(3)
    x.metric("Total Income", money(income))
    y.metric("Total Expenses", money(expense))
    z.metric("Net Result", money(income - expense))

    st.subheader("Income Statement — Simplified")
    statement = pd.DataFrame({
        "Particulars": [
            "Revenue",
            "Less: Expenses",
            "Net Profit / (Loss)"
        ],
        "Amount (PKR)": [
            income,
            expense,
            income - expense
        ]
    })
    st.dataframe(statement, use_container_width=True, hide_index=True)

    st.warning(
        "This prototype uses transaction categories for a simplified "
        "income statement. It is not yet a complete double-entry accounting "
        "system with debit-credit validation or a balanced trial balance."
    )


# =========================================================
# 3. TWINFINANCE
# =========================================================

elif page == "TwinFinance":

    st.title("🔮 TwinFinance")
    st.caption("Corporate Financial Digital Twin & Scenario Simulator")

    st.markdown("### Create a Business Scenario")

    a, b = st.columns(2)

    with a:
        sales_change = st.slider(
            "Sales Change (%)", -50, 50, 0
        )
        cost_change = st.slider(
            "Operating Cost Change (%)", -30, 50, 0
        )

    with b:
        interest_change = st.slider(
            "Interest Rate Change (percentage points)", -5, 10, 0
        )
        collection_days = st.slider(
            "Additional Collection Delay (days)", 0, 90, 0
        )

    base_revenue = 25000000
    base_cost = 18000000
    base_interest = 1000000

    simulated_revenue = base_revenue * (1 + sales_change / 100)
    simulated_cost = base_cost * (1 + cost_change / 100)
    simulated_interest = base_interest * (
        1 + interest_change / 100
    )

    simulated_profit = (
        simulated_revenue - simulated_cost - simulated_interest
    )

    simulated_cash = cash_balance - (
        base_revenue * 0.40 * collection_days / 365
    )

    st.divider()
    st.subheader("Scenario Results")

    p1, p2, p3 = st.columns(3)
    p1.metric("Forecast Revenue", money(simulated_revenue))
    p2.metric("Forecast Costs", money(simulated_cost))
    p3.metric(
        "Forecast Profit",
        money(simulated_profit),
        money(simulated_profit - (base_revenue - base_cost - base_interest))
    )

    p4, p5 = st.columns(2)
    p4.metric("Estimated Cash Position", money(simulated_cash))
    p5.metric(
        "Profit Margin",
        f"{simulated_profit / max(simulated_revenue, 1) * 100:.2f}%"
    )

    comparison = pd.DataFrame({
        "Scenario": ["Base Case", "Simulated Case"],
        "Revenue": [base_revenue, simulated_revenue],
        "Costs": [base_cost + base_interest, simulated_cost + simulated_interest],
        "Profit": [
            base_revenue - base_cost - base_interest,
            simulated_profit
        ]
    })

    fig = go.Figure()
    for col in ["Revenue", "Costs", "Profit"]:
        fig.add_trace(go.Bar(
            name=col,
            x=comparison["Scenario"],
            y=comparison[col]
        ))

    fig.update_layout(
        barmode="group",
        template="plotly_dark",
        title="Base Case vs Simulated Case (PKR)",
        paper_bgcolor="#102033",
        plot_bgcolor="#102033"
    )
    st.plotly_chart(fig, use_container_width=True)

    if simulated_profit < 0:
        st.error("Warning: This scenario produces a forecast loss.")
    elif simulated_profit < (
        base_revenue - base_cost - base_interest
    ):
        st.warning("Profit is lower than the base case.")
    else:
        st.success("This scenario improves forecast profit.")

    st.caption(
        "Illustrative model: simplified operating profit and estimated cash. "
        "It is not yet a fully linked three-statement forecast."
    )


# =========================================================
# 4. CAPITALMIND
# =========================================================

elif page == "CapitalMind":

    st.title("📈 CapitalMind")
    st.caption("Investment Valuation & Capital Allocation Engine")

    tool = st.selectbox(
        "Select Financial Calculator",
        ["NPV & IRR", "WACC", "DCF Valuation", "CAPM"]
    )

    st.divider()

    if tool == "NPV & IRR":

        st.subheader("Project Investment Evaluation")

        a, b = st.columns(2)
        initial_investment = a.number_input(
            "Initial Investment (PKR)",
            min_value=1.0,
            value=5000000.0,
            step=100000.0
        )
        discount_rate = b.number_input(
            "Discount Rate (%)",
            min_value=0.0,
            max_value=100.0,
            value=15.0
        )

        st.markdown("**Annual Cash Inflows (PKR)**")
        flows = []
        cols = st.columns(5)

        for i in range(5):
            flows.append(
                cols[i].number_input(
                    f"Year {i + 1}",
                    min_value=0.0,
                    value=1500000.0,
                    step=100000.0,
                    key=f"cashflow_{i}"
                )
            )

        cash_flows = [-initial_investment] + flows
        rate = discount_rate / 100

        npv = sum(
            cf / ((1 + rate) ** i)
            for i, cf in enumerate(cash_flows)
        )

        irr = calculate_irr(cash_flows)

        c1, c2 = st.columns(2)
        c1.metric("Net Present Value", money(npv))
        c2.metric(
            "Internal Rate of Return",
            f"{irr * 100:.2f}%" if irr is not None else "Not available"
        )

        if npv > 0:
            st.success("Positive NPV: The project adds value at the selected discount rate.")
        elif npv < 0:
            st.error("Negative NPV: The project does not meet the selected return requirement.")
        else:
            st.info("NPV is zero: The project exactly meets the selected return requirement.")

    elif tool == "WACC":

        st.subheader("Weighted Average Cost of Capital")

        a, b = st.columns(2)
        equity_value = a.number_input("Market Value of Equity", value=8000000.0)
        debt_value = b.number_input("Market Value of Debt", value=4000000.0)

        c, d = st.columns(2)
        cost_equity = c.number_input("Cost of Equity (%)", value=18.0)
        cost_debt = d.number_input("Cost of Debt (%)", value=12.0)
        tax_rate = st.number_input("Corporate Tax Rate (%)", value=29.0)

        total_capital = equity_value + debt_value

        if total_capital > 0:
            wacc = (
                equity_value / total_capital * cost_equity
                + debt_value / total_capital * cost_debt * (1 - tax_rate / 100)
            )
            st.metric("WACC", f"{wacc:.2f}%")
            st.caption(
                "WACC = (E/V × Ke) + (D/V × Kd × (1 − Tax Rate))"
            )
        else:
            st.warning("Total capital must be greater than zero.")

    elif tool == "DCF Valuation":

        st.subheader("Discounted Cash Flow Valuation")

        a, b = st.columns(2)
        current_fcf = a.number_input(
            "Current Free Cash Flow (PKR)",
            value=2000000.0
        )
        growth = b.number_input(
            "Annual FCF Growth (%)",
            value=10.0
        )

        c, d = st.columns(2)
        wacc_rate = c.number_input(
            "Discount Rate / WACC (%)",
            value=15.0
        )
        terminal_growth = d.number_input(
            "Terminal Growth (%)",
            value=4.0
        )

        years = st.slider("Forecast Period (Years)", 3, 10, 5)

        if wacc_rate <= terminal_growth:
            st.error("WACC must be greater than terminal growth.")
        else:
            projected = [
                current_fcf * (1 + growth / 100) ** i
                for i in range(1, years + 1)
            ]

            present_values = [
                cf / (1 + wacc_rate / 100) ** i
                for i, cf in enumerate(projected, start=1)
            ]

            terminal_value = (
                projected[-1] * (1 + terminal_growth / 100)
                / ((wacc_rate - terminal_growth) / 100)
            )

            pv_terminal = terminal_value / (
                (1 + wacc_rate / 100) ** years
            )

            enterprise_value = sum(present_values) + pv_terminal

            st.metric("Estimated Enterprise Value", money(enterprise_value))
            st.metric("Present Value of Terminal Value", money(pv_terminal))

            st.dataframe(pd.DataFrame({
                "Year": list(range(1, years + 1)),
                "Forecast FCF": projected,
                "Present Value": present_values
            }), use_container_width=True, hide_index=True)

    elif tool == "CAPM":

        st.subheader("Capital Asset Pricing Model")

        risk_free = st.number_input("Risk-Free Rate (%)", value=10.0)
        beta = st.number_input("Stock Beta", value=1.2)
        market_return = st.number_input("Expected Market Return (%)", value=16.0)

        expected_return = risk_free + beta * (
            market_return - risk_free
        )

        st.metric("Expected Return / Cost of Equity", f"{expected_return:.2f}%")
        st.caption("CAPM = Risk-Free Rate + Beta × (Market Return − Risk-Free Rate)")


# =========================================================
# 5. RISKGUARD
# =========================================================

elif page == "RiskGuard":

    st.title("🛡️ RiskGuard")
    st.caption("Transaction Monitoring, Anomaly Screening & Risk Intelligence")

    risk_data = st.session_state.transactions.copy()

    st.subheader("Transaction Risk Screening")

    if not risk_data.empty:
        risk_data["Duplicate Reference"] = risk_data.duplicated(
            subset=["Reference"], keep=False
        )
        median_amount = risk_data["Amount"].median()
        risk_data["Unusual Amount"] = (
            risk_data["Amount"] > median_amount * 3
        )

        risk_data["Risk Status"] = np.where(
            risk_data["Duplicate Reference"],
            "Duplicate Reference",
            np.where(
                risk_data["Unusual Amount"],
                "Unusual Amount",
                "Normal"
            )
        )

        duplicate_count = int(
            risk_data["Duplicate Reference"].sum()
        )
        unusual_count = int(
            risk_data["Unusual Amount"].sum()
        )

        a, b, c = st.columns(3)
        a.metric("Transactions Reviewed", len(risk_data))
        b.metric("Duplicate Reference Flags", duplicate_count)
        c.metric("Unusual Amount Flags", unusual_count)

        st.dataframe(
            risk_data,
            use_container_width=True,
            hide_index=True
        )

        flagged = risk_data[
            risk_data["Risk Status"] != "Normal"
        ]

        if flagged.empty:
            st.success("No screening flags found in the current dataset.")
        else:
            st.warning(
                f"{len(flagged)} transaction screening flags require review."
            )

        st.download_button(
            "Download Risk Screening Report",
            risk_data.to_csv(index=False),
            "finverse_risk_report.csv",
            "text/csv"
        )

    st.divider()
    st.subheader("Financial Risk Indicators")

    debt_equity = liabilities / max(equity, 1)
    debt_ratio = liabilities / assets * 100

    x, y = st.columns(2)
    x.metric("Debt-to-Equity Ratio", f"{debt_equity:.2f}x")
    y.metric("Debt Ratio", f"{debt_ratio:.2f}%")

    st.info(
        "RiskGuard flags unusual patterns for human investigation. "
        "A flag is not proof of fraud. This prototype does not yet "
        "implement a trained machine-learning fraud model."
    )


# =========================================================
# 6. TREASURYFLOW
# =========================================================

elif page == "TreasuryFlow":

    st.title("💰 TreasuryFlow")
    st.caption("Liquidity, Cash Flow & Working Capital Intelligence")

    st.subheader("Working Capital Calculator")

    a, b = st.columns(2)
    current_assets = a.number_input(
        "Current Assets (PKR)", value=8500000.0
    )
    current_liabilities = b.number_input(
        "Current Liabilities (PKR)", value=5200000.0
    )

    c, d = st.columns(2)
    inventory = c.number_input(
        "Inventory (PKR)", value=2100000.0
    )
    receivables = d.number_input(
        "Trade Receivables (PKR)", value=3200000.0
    )

    working_capital = current_assets - current_liabilities
    current_ratio = current_assets / max(current_liabilities, 1)
    quick_ratio = (
        current_assets - inventory
    ) / max(current_liabilities, 1)

    x, y, z = st.columns(3)
    x.metric("Working Capital", money(working_capital))
    y.metric("Current Ratio", f"{current_ratio:.2f}x")
    z.metric("Quick Ratio", f"{quick_ratio:.2f}x")

    st.divider()
    st.subheader("Cash Flow Planner")

    inflows = st.number_input(
        "Expected Cash Inflows (PKR)", value=6000000.0
    )
    outflows = st.number_input(
        "Expected Cash Outflows (PKR)", value=4500000.0
    )
    opening_cash = st.number_input(
        "Opening Cash Balance (PKR)", value=4200000.0
    )

    closing_cash = opening_cash + inflows - outflows

    st.metric("Projected Closing Cash", money(closing_cash))

    if closing_cash < 0:
        st.error("Cash shortfall detected. Funding or payment planning is required.")
    else:
        st.success("Projected cash balance is positive.")

    cash_chart = pd.DataFrame({
        "Cash Flow": ["Opening Cash", "Inflows", "Outflows", "Closing Cash"],
        "Amount": [opening_cash, inflows, -outflows, closing_cash]
    })

    fig = px.bar(
        cash_chart,
        x="Cash Flow",
        y="Amount",
        title="Cash Position Overview",
        color="Cash Flow"
    )
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#102033",
        plot_bgcolor="#102033"
    )
    st.plotly_chart(fig, use_container_width=True)


# =========================================================
# 7. STRATEGYOS
# =========================================================

elif page == "StrategyOS":

    st.title("🎯 StrategyOS")
    st.caption("Budgeting, Variance Analysis & Department Performance")

    st.subheader("Department Budget vs Actual")

    budget_df = st.session_state.budgets.copy()

    edited_budget = st.data_editor(
        budget_df,
        use_container_width=True,
        hide_index=True,
        num_rows="dynamic"
    )

    if st.button("Save Budget Changes"):
        st.session_state.budgets = edited_budget
        st.success("Budget data updated.")
        st.rerun()

    budget_df = st.session_state.budgets.copy()
    budget_df["Variance"] = (
        budget_df["Budget"] - budget_df["Actual"]
    )
    budget_df["Utilization (%)"] = (
        budget_df["Actual"] / budget_df["Budget"].replace(0, np.nan) * 100
    )

    total_budget = budget_df["Budget"].sum()
    total_actual = budget_df["Actual"].sum()
    total_variance = total_budget - total_actual

    a, b, c = st.columns(3)
    a.metric("Total Budget", money(total_budget))
    b.metric("Total Actual", money(total_actual))
    c.metric("Remaining Budget", money(total_variance))

    st.divider()
    st.subheader("Variance Analysis")

    st.dataframe(
        budget_df.style.format({
            "Budget": "{:,.0f}",
            "Actual": "{:,.0f}",
            "Variance": "{:,.0f}",
            "Utilization (%)": "{:.2f}%"
        }),
        use_container_width=True
    )

    fig = px.bar(
        budget_df,
        x="Department",
        y=["Budget", "Actual"],
        barmode="group",
        title="Department-wise Budget Comparison"
    )
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#102033",
        plot_bgcolor="#102033"
    )
    st.plotly_chart(fig, use_container_width=True)

    overspent = budget_df[
        budget_df["Actual"] > budget_df["Budget"]
    ]

    if not overspent.empty:
        st.warning(
            "Budget overrun in: " + ", ".join(
                overspent["Department"].astype(str)
            )
        )
    else:
        st.success("All departments are within their budgets.")


# =========================================================
# 8. FINVERSE AI
# =========================================================

elif page == "FINVERSE AI":

    st.title("🤖 FINVERSE AI")
    st.caption("Financial Intelligence Copilot")

    st.markdown("""
    <div class="section-card">
    <h3>Ask your financial intelligence assistant</h3>
    <p class="small-muted">
    Ask questions about profitability, expenses, cash flow,
    budgets and financial performance.
    </p>
    </div>
    """, unsafe_allow_html=True)

    question = st.text_area(
        "Enter your financial question",
        placeholder="Example: How is the company's financial performance?"
    )

    if st.button("Generate Financial Insight"):
        if not question.strip():
            st.warning("Please enter a question.")
        else:
            q = question.lower()

            st.subheader("FINVERSE AI Analysis")

            if any(word in q for word in ["profit", "earning", "income"]):
                st.write(
                    f"Recorded income is **{money(revenue)}** and "
                    f"recorded expenses are **{money(expenses)}**. "
                    f"The simplified net result is **{money(net_profit)}**."
                )

                if net_profit > 0:
                    st.success("The recorded transactions show a positive net result.")
                else:
                    st.warning("The recorded transactions show a loss.")

            elif any(word in q for word in ["expense", "cost", "spending"]):
                st.write(
                    f"Total recorded expenses are **{money(expenses)}**. "
                    "Review expense categories to identify major cost drivers."
                )

            elif any(word in q for word in ["cash", "liquidity"]):
                st.write(
                    f"The illustrative dashboard cash balance is "
                    f"**{money(cash_balance)}**. "
                    "Compare expected inflows with upcoming payment obligations."
                )

            elif any(word in q for word in ["budget", "variance"]):
                budget = st.session_state.budgets
                variance = (
                    budget["Budget"].sum() - budget["Actual"].sum()
                )
                st.write(
                    f"Total budget variance is **{money(variance)}**. "
                    "A negative variance indicates overspending."
                )

            elif any(word in q for word in ["risk", "fraud", "duplicate"]):
                duplicates = transactions.duplicated(
                    subset=["Reference"], keep=False
                ).sum()
                st.write(
                    f"The current transaction screening identified "
                    f"**{duplicates} duplicate-reference flags**. "
                    "These should be checked against original documents."
                )

            else:
                st.write(
                    f"Current recorded revenue: **{money(revenue)}**. "
                    f"Current recorded expenses: **{money(expenses)}**. "
                    f"Simplified net result: **{money(net_profit)}**."
                )
                st.info(
                    "Try asking about profit, expenses, cash, budget or risk "
                    "for a more focused analysis."
                )

            st.caption(
                "Prototype AI uses rule-based responses, not a connected "
                "large language model. Figures come from the current demo data."
            )

    st.divider()
    st.subheader("Quick Questions")

    prompts = [
        "Analyze company profit",
        "Identify expense issues",
        "Review cash position",
        "Explain budget variance",
        "Check transaction risk"
    ]

    for prompt in prompts:
        if st.button(prompt, key=f"prompt_{prompt}"):
            st.session_state.ai_question = prompt
            st.info("Copy this question into the input box above to analyze it.")


# ---------------------- FOOTER ---------------------------

st.divider()
st.markdown(
    """
    <div style="text-align:center; color:#8297ad; padding:12px;">
    <b>FINVERSE X</b> | Enterprise Financial Intelligence Prototype<br>
    <small>Designed for financial analysis, planning and decision support.</small>
    </div>
    """,
    unsafe_allow_html=True
)
