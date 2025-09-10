import pandas as pd

def filter_data(df, region="All", category="All"):
    filtered = df.copy()
    if region != "All":
        filtered = filtered[filtered['Region'] == region]
    if category != "All":
        filtered = filtered[filtered['Category'] == category]
    return filtered

def kpis(df):
    return {
        "total_sales": df['Sales'].sum(),
        "total_profit": df['Profit'].sum(),
        "avg_margin": df['Profit Margin'].mean()
    }

def monthly_sales(df):
    m = df.groupby('Month-Year')['Sales'].sum().reset_index()
    m['Month-Year'] = m['Month-Year'].astype(str)
    return m

def sales_by_category(df):
    s = df.groupby('Category')['Sales'].sum().reset_index()
    s['Category'] = s['Category'].astype(str)
    return s

def top_products(df, n=10):
    t = df.groupby('Product Name')['Profit'].sum().nlargest(n).reset_index()
    t['Product Name'] = t['Product Name'].astype(str)
    return t
