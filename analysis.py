import pandas as pd

def calculate_yoy(df):
    # Ensure required columns exist
    required_columns = ["Manufacturer", "Vehicle_Type", "Year", "TOTAL"]
    for col in required_columns:
        if col not in df.columns:
            raise KeyError(f"Missing required column: {col}")

    # Sort properly
    df_sorted = df.sort_values(["Manufacturer", "Vehicle_Type", "Year"])

    # Calculate YoY growth on TOTAL
    df_sorted["YoY_Growth"] = df_sorted.groupby(
        ["Manufacturer", "Vehicle_Type"]
    )["TOTAL"].pct_change() * 100

    return df_sorted
