import pandas as pd
import numpy as np


def load_data():
    try:
        df = pd.read_csv("blinkit_sales.csv")

        if "Item_Outlet_Sales" in df.columns:
            df.rename(
                columns={"Item_Outlet_Sales": "Sales"},
                inplace=True
            )

        return df

    except Exception as e:
        raise Exception(f"Error loading data: {e}")


def get_item_category_analysis(df):

    return (
        df.groupby("Item_Type")["Sales"]
        .sum()
        .reset_index()
        .sort_values(by="Sales", ascending=False)
    )


def get_outlet_analysis(df):

    return (
        df.groupby("Outlet_Type")["Sales"]
        .sum()
        .reset_index()
        .sort_values(by="Sales", ascending=False)
    )


def get_delivery_insights(df):

    if "Delivery_Time" not in df.columns:

        np.random.seed(42)

        df["Delivery_Time"] = np.random.randint(
            10,
            60,
            len(df)
        )

    return df




