import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

df = pd.read_csv("blinkit_sales.csv")

df["Delivery_Time"] = np.random.randint(10,60,len(df))

st.title("🚚 Delivery Insights")

fig = px.histogram(
    df,
    x="Delivery_Time",
    nbins=20
)

st.plotly_chart(fig, use_container_width=True)

st.metric(
    "Average Delivery Time",
    f"{df['Delivery_Time'].mean():.1f} mins"
)




