import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(page_title="Retail Sales Analytics", page_icon="🛍️", layout="wide")

st.title("🛍️ Retail Sales Analytics")
st.caption("Explore sales performance by date, product, category, and region.")

DATA_FILE = Path(__file__).parent / "sales_data.csv"

@st.cache_data
def load_data():
    data = pd.read_csv(DATA_FILE)
    data["Date"] = pd.to_datetime(data["Date"])
    return data

try:
    df = load_data()
except Exception as error:
    st.error(f"Could not load sales_data.csv: {error}")
    st.stop()

st.sidebar.header("Filters")
regions = st.sidebar.multiselect("Region", sorted(df["Region"].unique()), default=sorted(df["Region"].unique()))
categories = st.sidebar.multiselect("Category", sorted(df["Category"].unique()), default=sorted(df["Category"].unique()))
min_date = df["Date"].min().date()
max_date = df["Date"].max().date()
date_range = st.sidebar.date_input("Date range", value=(min_date, max_date), min_value=min_date, max_value=max_date)

filtered = df[df["Region"].isin(regions) & df["Category"].isin(categories)].copy()
if isinstance(date_range, tuple) and len(date_range) == 2:
    filtered = filtered[
        (filtered["Date"].dt.date >= date_range[0]) &
        (filtered["Date"].dt.date <= date_range[1])
    ]

if filtered.empty:
    st.warning("No sales records match the selected filters.")
    st.stop()

total_sales = filtered["Sales"].sum()
total_orders = len(filtered)
total_units = filtered["Quantity"].sum()
avg_order = total_sales / total_orders if total_orders else 0

c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Sales", f"₹{total_sales:,.0f}")
c2.metric("Number of Orders", f"{total_orders:,}")
c3.metric("Units Sold", f"{total_units:,}")
c4.metric("Average Order Value", f"₹{avg_order:,.0f}")

st.subheader("Sales Overview")
daily = filtered.groupby("Date", as_index=False)["Sales"].sum()
fig_sales = px.line(daily, x="Date", y="Sales", markers=True, title="Sales over time")
st.plotly_chart(fig_sales, use_container_width=True)

left, right = st.columns(2)
with left:
    category_sales = filtered.groupby("Category", as_index=False)["Sales"].sum().sort_values("Sales", ascending=False)
    st.plotly_chart(px.bar(category_sales, x="Category", y="Sales", title="Sales by Category"), use_container_width=True)
with right:
    region_sales = filtered.groupby("Region", as_index=False)["Sales"].sum()
    st.plotly_chart(px.pie(region_sales, names="Region", values="Sales", title="Sales Share by Region"), use_container_width=True)

st.subheader("Product Performance")
product_sales = filtered.groupby("Product", as_index=False).agg(
    Sales=("Sales", "sum"),
    Units_Sold=("Quantity", "sum")
).sort_values("Sales", ascending=False)
st.dataframe(product_sales, use_container_width=True, hide_index=True)

st.subheader("Filtered Sales Data")
st.dataframe(filtered.sort_values("Date", ascending=False), use_container_width=True, hide_index=True)

st.download_button(
    "Download filtered data as CSV",
    data=filtered.to_csv(index=False).encode("utf-8"),
    file_name="filtered_sales_data.csv",
    mime="text/csv"
)
