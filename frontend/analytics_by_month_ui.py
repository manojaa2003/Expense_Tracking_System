import streamlit as st
import requests
from datetime import date
import pandas as pd

API_URL = "http://127.0.0.1:8000"

def analytics_by_month_tab():
    st.header("📊 Monthly Expense Analytics")

    # Select year
    current_year = date.today().year
    years = list(range(current_year, current_year - 10, -1))  # Last 10 years
    selected_year = st.selectbox("Select Year", years)

    if st.button("Get Monthly Analytics"):
        # Fetch data from API
        try:
            response = requests.get(f"{API_URL}/analytics/{selected_year}")
            response.raise_for_status()
            monthly_data = response.json()

            # If API returns list of {date, total}
            df = pd.DataFrame(monthly_data)

            # Ensure month order (if API doesn't guarantee it)
            month_order = [
                "January", "February", "March", "April", "May", "June",
                "July", "August", "September", "October", "November", "December"
            ]
            df["date"] = pd.Categorical(df["date"], categories=month_order, ordered=True)
            df = df.sort_values("date")

            # Chart
            st.subheader(f"Monthly Expenses - {selected_year}")
            st.bar_chart(df.set_index("date")["total"])

            # Data table
            st.dataframe(df, use_container_width=True)

        except requests.exceptions.RequestException as e:
            st.error(f"Error fetching data: {e}")
