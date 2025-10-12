"""Dashboard main code."""

import streamlit as st

from oura_data.dashboard import data

st.set_page_config(layout="wide")
data.load_data()

st.title("Oura data")

start_date = st.date_input("Start date")
end_date = st.date_input("End date")


st.dataframe(data.get_activity_data(start_date=start_date, end_date=end_date))
