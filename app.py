import numpy as np
import pandas as pd
import streamlit as st

# App Title
st.title("My First Streamlit Web App")
st.write("Welcome! This is a simple interactive web application built with Streamlit.")

# Text Input
user_name = st.text_input("What is your name?", "Guest")
if user_name:
  st.success(f"Hello, {user_name}! Glad to have you here.")

# Sidebar Controls
st.sidebar.header("Configuration")
slider_val = st.sidebar.slider(
    "Select a value for data generation:", min_value=10, max_value=100, value=50
)

# Generate and Display Data/Chart
st.subheader("Random Data Visualization")
st.write(
    f"Showing a random chart based on your sidebar selection ({slider_val} data points):"
)

chart_data = pd.DataFrame(
    np.random.randn(slider_val, 2), columns=["Series A", "Series B"]
)

st.line_chart(chart_data)

# Checkbox / Interactive Element
if st.checkbox("Show raw data table"):
  st.write(chart_data)
