
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Load Excel Data
@st.cache_data
def load_data():
    income_statement = pd.read_excel('Corvit_Complete_Financials_2025.xlsx', sheet_name='Income Statement')
    balance_sheet = pd.read_excel('Corvit_Complete_Financials_2025.xlsx', sheet_name='Balance Sheet')
    cash_flow = pd.read_excel('Corvit_Complete_Financials_2025.xlsx', sheet_name='Cash Flow Statement')
    budget_vs_actual = pd.read_excel('Corvit_Complete_Financials_2025.xlsx', sheet_name='Budget vs Actuals')
    return income_statement, balance_sheet, cash_flow, budget_vs_actual

income_statement, balance_sheet, cash_flow, budget_vs_actual = load_data()

st.title("CFO Agent Dashboard - Corvit Systems 2025")

# Income Statement Overview
st.header("Income Statement Overview")
st.dataframe(income_statement)

# Net Profit Trend
st.subheader("Net Profit Trend")
net_profit = income_statement[income_statement['Category'] == 'Net Profit'].set_index('Category').T
net_profit = net_profit.rename(columns={'Net Profit': 'Net Profit'})
net_profit.plot(kind='bar', legend=False)
plt.ylabel('PKR')
plt.title('Quarterly Net Profit')
st.pyplot(plt)

# Cash Flow Overview
st.header("Cash Flow Overview")
st.dataframe(cash_flow)

# Budget vs Actual
st.header("Budget vs Actuals - Q4 2025")
st.dataframe(budget_vs_actual)

# Ask the CFO (Prototype - LLM Placeholder)
st.header("Ask the CFO")
query = st.text_input("Ask a financial question:")
if query:
    st.write("This feature will use an AI model to answer queries. (Prototype Mode)")
    st.write(f"Your query: {query}")

st.info("Upload your financial data to see customized results.")
uploaded_file = st.file_uploader("Upload Financial Excel", type=["xlsx"])
if uploaded_file:
    st.success("File uploaded successfully.")
    uploaded_data = pd.read_excel(uploaded_file, sheet_name=None)
    st.write("Sheets detected:", list(uploaded_data.keys()))
