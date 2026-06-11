import streamlit as st

st.title("📊 Sales Prediction")

item_mrp = st.number_input(
    "Item MRP",
    value=100.0
)

visibility = st.number_input(
    "Item Visibility",
    value=0.05
)

if st.button("Predict Sales"):

    prediction = (
        item_mrp * 0.8
    ) + (
        visibility * 1000
    )

    st.success(
        f"Predicted Sales: ₹ {prediction:,.2f}"
    )




import streamlit as st
import pandas as pd
import numpy as np

st.title("🔮 Sales Prediction")

item_mrp = st.number_input(
    "Item MRP",
    min_value=0.0
)

outlet_age = st.number_input(
    "Outlet Age",
    min_value=0
)

if st.button("Predict"):

    prediction = (
        item_mrp * 0.75
    ) + (
        outlet_age * 10
    )

    st.success(
        f"Predicted Sales: ₹{prediction:,.2f}"
    )




