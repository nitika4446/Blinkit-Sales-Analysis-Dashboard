import streamlit as st
import pandas as pd
import plotly.express as px

df = pd.read_csv("blinkit_sales.csv")

st.title("🏪 Outlet Analysis")

outlet_sales = (
    df.groupby("Outlet_Type")["Item_Outlet_Sales"]
    .sum()
    .reset_index()
)

fig = px.pie(
    outlet_sales,
    names="Outlet_Type",
    values="Item_Outlet_Sales",
    hole=0.5
)

st.plotly_chart(fig, use_container_width=True)



