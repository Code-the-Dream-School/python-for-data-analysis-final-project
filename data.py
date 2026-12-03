"""
Data functions for the final project dashboard.

Keep the code that loads and filters your data here, and keep the code that
draws the page in streamlit_app.py. This file does not import Streamlit, so you
can check these functions with assert or pytest. See Module 11.2.
"""

from pathlib import Path

import pandas as pd

# The folder that contains this file, so the app finds the CSV no matter which
# folder you start it from (locally or on Streamlit Community Cloud).
DATA_PATH = Path(__file__).parent / "data" / "cleaned_data.csv"


def load_data() -> pd.DataFrame:
    """Read the cleaned dataset committed in Week 10."""
    return pd.read_csv(DATA_PATH)


# Add your filter functions below, with type hints and a docstring. For example:
#
# def filter_by_region(df: pd.DataFrame, region: str) -> pd.DataFrame:
#     """Return only the rows for one region."""
#     return df[df["region"] == region]
