# dashboard.py

import streamlit as st
import plotly.express as px
from data_loader import load_data

# -------------------------------
# Load Data
# -------------------------------
st.set_page_config(page_title="Vahaan Data Dashboard", layout="wide")

st.title("📊 Vahaan Vehicle Registration Dashboard")

df = load_data("data_csv/*.csv")

# -------------------------------
# Sidebar Filters
# -------------------------------
st.sidebar.header("Filters")

years = st.sidebar.multiselect(
    "Select Year(s)",
    options=df["Year"].unique(),
    default=df["Year"].unique()
)

manufacturers = st.sidebar.multiselect(
    "Select Manufacturer(s)",
    options=df["Manufacturer"].unique(),
    default=df["Manufacturer"].unique()
)

vehicle_types = st.sidebar.multiselect(
    "Select Vehicle Type(s)",
    options=df["Vehicle_Type"].unique(),
    default=df["Vehicle_Type"].unique()
)

filtered_df = df[
    (df["Year"].isin(years)) &
    (df["Manufacturer"].isin(manufacturers)) &
    (df["Vehicle_Type"].isin(vehicle_types))
]

# -------------------------------
# Charts
# -------------------------------

st.subheader("📈 Registration Trends Over Time")
fig = px.line(
    filtered_df,
    x="Year",
    y="Registrations",
    color="Manufacturer",
    markers=True,
    title="Registrations Over Time"
)
st.plotly_chart(fig, use_container_width=True)

st.subheader("📊 Registrations by Vehicle Type")
fig2 = px.bar(
    filtered_df,
    x="Vehicle_Type",
    y="Registrations",
    color="Manufacturer",
    barmode="group",
    title="Registrations by Vehicle Type"
)
st.plotly_chart(fig2, use_container_width=True)

st.subheader("🥧 Market Share by Manufacturer")
market_share = (
    filtered_df.groupby("Manufacturer")["Registrations"].sum().reset_index()
)
fig3 = px.pie(
    market_share,
    names="Manufacturer",
    values="Registrations",
    title="Market Share by Manufacturer"
)
st.plotly_chart(fig3, use_container_width=True)

st.subheader("📋 Raw Data")
st.dataframe(filtered_df, use_container_width=True)
