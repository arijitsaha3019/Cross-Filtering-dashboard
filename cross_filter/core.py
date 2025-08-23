import streamlit as st
import pandas as pd
import plotly.express as px
from typing import List, Dict

def cross_filter_dashboard(
        data: pd.DataFrame,
        charts_config: List[Dict],
        key: str = "cross_filter"
):
    """
    Parameters:
    - data: Input DataFrame.
    - charts_config: List of dicts defining charts (e.g., {"type": "scatter", "x": "col1", "y": "col2"}).
    - key: Unique identifier for the component.
    """
    # Store selections in session state
    if f"{key}_selections" not in st.session_state:
        st.session_state[f"{key}_selections"] = None

    # Create a layout of charts
    for chart in charts_config:
        col1, col2 = st.columns([3, 1])

        with col1:
            # Generate Plotly figure
            if chart["type"] == "scatter":
                fig = px.scatter(data, x=chart["x"], y=chart["y"])
            elif chart["type"] == "bar":
                fig = px.bar(data, x=chart["x"], y=chart["y"])
            # Add more chart types as needed...

            # Add selection interaction
            fig.update_layout(
                clickmode='event+select'
            )

            # Display the chart
            selected_points = st.plotly_chart(
                fig,
                key=f"{key}_{chart['x']}_{chart['y']}"
            )

        with col2:
            st.write("Selected Points:")
            if selected_points.selection:
                st.session_state[f"{key}_selections"] = selected_points.selection
                st.write(selected_points.selection)

    # Apply filters to data (simplified example)
    filtered_data = data.copy()
    if st.session_state[f"{key}_selections"]:
        # Logic to filter data based on selections (e.g., point indices)
        pass

    return filtered_data