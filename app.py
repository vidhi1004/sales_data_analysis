import streamlit as st
import plotly.express as px
from dataloader import load_data
from analysis import filter_data, kpis, monthly_sales, sales_by_category, top_products
from utils import format_currency, format_percent



st.set_page_config(page_title="📊 Sales Insights Dashboard", layout="wide")


df = load_data()


st.sidebar.header("Filters")
region = st.sidebar.selectbox("🌍 Select Region", options=["All"] + sorted(df['Region'].unique()))
category = st.sidebar.selectbox("📦 Select Category", options=["All"] + sorted(df['Category'].unique()))

filtered_df = filter_data(df, region, category)

st.title("📊 Superstore Sales Insights Dashboard")

kpi = kpis(filtered_df)
c1, c2, c3 = st.columns(3)
c1.metric("💰 Total Sales", format_currency(kpi["total_sales"]))
c2.metric("📈 Total Profit", format_currency(kpi["total_profit"]))
c3.metric("⚖️ Avg. Profit Margin", format_percent(kpi["avg_margin"]))

st.markdown("---")

st.subheader("📅 Monthly Sales Trend")
ms = monthly_sales(filtered_df)
fig1 = px.line(ms, x="Month-Year", y="Sales", title="Monthly Sales Trend")
st.plotly_chart(fig1, use_container_width=True)

st.subheader("📦 Sales by Category")
sc = sales_by_category(filtered_df)
fig2 = px.bar(sc, x="Category", y="Sales", title="Sales by Category")
st.plotly_chart(fig2, use_container_width=True)


st.subheader("🏆 Top 10 Profitable Products")
tp = top_products(filtered_df, 10)
fig3 = px.bar(tp, x="Product Name", y="Profit", title="Top 10 Profitable Products")
st.plotly_chart(fig3, use_container_width=True)

st.subheader("📥 Export Data")
csv = filtered_df.to_csv(index=False).encode("utf-8")
st.download_button("⬇️ Download Filtered Data (CSV)", data=csv, file_name="filtered_sales.csv", mime="text/csv")
