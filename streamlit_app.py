"""
Final project dashboard.

Reads the cleaned data you committed in Week 10 and presents it as an interactive
Streamlit dashboard. Run locally with:

    streamlit run streamlit_app.py

See the Week 11 assignment (and Module 11.2) for the requirements.
"""

import streamlit as st

from data import load_data

df = load_data()

st.title("<Your Project Title>")

# Build your dashboard here:
#   1. Add a sidebar filter (selectbox, slider, or multiselect). Write the
#      function that filters the data in data.py, and import it above.
#   2. Show headline metrics for the current selection with st.metric.
#   3. Add at least three charts that respond to the filter (st.plotly_chart).
#   4. Give the page a clear title and a short description of what it shows.
