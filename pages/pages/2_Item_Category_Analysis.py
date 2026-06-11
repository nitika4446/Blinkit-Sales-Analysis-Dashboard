import streamlit as st
import plotly.express as px

from utils.data_loader import (
    load_data,
    get_item_category_analysis
)

st.title("🛒 Item Category Analysis")

df = load_data()


category_sales = get_item_category_analysis(df)

fig = px.bar(
    category_sales,
    x="Item_Type",
    y="Sales",
    color="Sales"
)

st.plotly_chart(
    fig,
    use_container_width=True
)


