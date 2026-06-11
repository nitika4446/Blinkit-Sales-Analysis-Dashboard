import streamlit as st
from utils.data_loader import load_data

df = load_data()

st.title("📈 Sales Overview")

total_sales = df["Sales"].sum()
avg_sales = df["Sales"].mean()

col1, col2 = st.columns(2)

col1.metric("Total Sales", f"₹{total_sales:,.0f}")
col2.metric("Average Sales", f"₹{avg_sales:,.0f}")

st.dataframe(df.head())