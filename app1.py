import streamlit as st
import pandas as pd
from main import financial_advisor

st.title("AI Financial Advisor Agent")

st.write("Upload an expense file or ask a financial question.")

# Upload expense file
uploaded_file = st.file_uploader("Upload your expense file", type=["xlsx"])

if uploaded_file:
    df = pd.read_excel(uploaded_file)

    st.subheader("Uploaded Data")
    st.dataframe(df)

    # Check required columns
    if "Category" in df.columns and "Amount" in df.columns:

        st.subheader("Expense Summary")

        total = df["Amount"].sum()
        category_summary = df.groupby("Category")["Amount"].sum()

        st.write(f"Total Expenses: ${total}")
        st.write("Spending by Category")

        st.bar_chart(category_summary)

    else:
        st.error("CSV must contain 'Category' and 'Amount' columns.")

# User prompt
user_input = st.text_input("Ask a financial question")

if st.button("Submit"):
    if user_input:
        response = financial_advisor(user_input)
        st.subheader("Agent Response")
        st.write(response)
