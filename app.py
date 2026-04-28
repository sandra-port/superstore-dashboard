import streamlit as st
import pandas as pd
import plotly.express as px

# --- Page Config ---
st.set_page_config(page_title="Superstore Dashboard", page_icon="📦", layout="wide")

# --- Load Data ---
@st.cache_data
def load_data():
    df = pd.read_csv("data/superstore.csv", encoding="latin1")
    df["Order.Date"] = pd.to_datetime(df["Order.Date"])
    return df

df = load_data()

# --- Sidebar Filters ---
st.sidebar.title("🔍 Filters")
regions = st.sidebar.multiselect("Select Region", df["Region"].unique(), default=df["Region"].unique())
categories = st.sidebar.multiselect("Select Category", df["Category"].unique(), default=df["Category"].unique())

df_filtered = df[(df["Region"].isin(regions)) & (df["Category"].isin(categories))]

# --- Title ---
st.title("📦 Global Superstore Sales Dashboard")
st.markdown("---")

# --- KPI Cards ---
col1, col2, col3, col4 = st.columns(4)
col1.metric("💰 Total Sales", f"${df_filtered['Sales'].sum():,.0f}")
col2.metric("📈 Total Profit", f"${df_filtered['Profit'].sum():,.0f}")
col3.metric("🛒 Total Orders", df_filtered['Order.ID'].nunique())
col4.metric("🌍 Countries", df_filtered['Country'].nunique())

st.markdown("---")

# --- Row 1: Sales by Category | Sales by Region ---
col1, col2 = st.columns(2)

with col1:
    st.subheader("Sales by Category")
    fig1 = px.bar(df_filtered.groupby("Category")["Sales"].sum().reset_index(),
                  x="Category", y="Sales", color="Category")
    st.plotly_chart(fig1, use_container_width=True)

with col2:
    st.subheader("Sales by Region")
    fig2 = px.pie(df_filtered.groupby("Region")["Sales"].sum().reset_index(),
                  names="Region", values="Sales")
    st.plotly_chart(fig2, use_container_width=True)

# --- Row 2: Sales Trend Over Time ---
st.subheader("📈 Monthly Sales Trend")
df_filtered["Month"] = df_filtered["Order.Date"].dt.to_period("M").astype(str)
monthly_sales = df_filtered.groupby("Month")["Sales"].sum().reset_index()
fig3 = px.line(monthly_sales, x="Month", y="Sales", markers=True)
st.plotly_chart(fig3, use_container_width=True)

# --- Row 3: Top 10 Sub-Categories ---
st.subheader("🏆 Top 10 Sub-Categories by Sales")
top_sub = df_filtered.groupby("Sub.Category")["Sales"].sum().nlargest(10).reset_index()
fig4 = px.bar(top_sub, x="Sales", y="Sub.Category", orientation="h",
              color="Sales", color_continuous_scale="Blues")
st.plotly_chart(fig4, use_container_width=True)