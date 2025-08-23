import streamlit as st
import pandas as pd
from cross_filter.core import cross_filter_dashboard

st.title("🚀 Cross-Filtering Dashboard")

# Sample data
data = pd.DataFrame({
    "sales": [100, 200, 150, 300, 250],
    "profit": [20, 40, 30, 60, 50],
    "region": ["North", "South", "East", "West", "Central"]
})

# Define charts
charts_config = [
    {"type": "scatter", "x": "sales", "y": "profit"},
    {"type": "bar", "x": "region", "y": "sales"}
]

# Render the dashboard
filtered_data = cross_filter_dashboard(data, charts_config)

# Show filtered data
st.write("Filtered Data:", filtered_data)