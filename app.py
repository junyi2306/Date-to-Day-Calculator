import streamlit as st
from datetime import date

st.set_page_config(page_title="Date Calculator", layout="centered")

st.title("📅 Date Calculator")

st.write("Calculate how many days and years you have left.")

start_date = st.date_input(
    "Starting Count Date",
    value=date.today()
)

target_date = st.date_input(
    "Target Date"
)

if target_date > start_date:
    days_left = (target_date - start_date).days
    years_left = round(days_left / 365, 5)

    st.success("Calculation Result")
    st.write(f"No. of days left: {days_left}")
    st.write(f"No. of years left (5 d.p.): {years_left}")
else:
    st.warning("Target date must be after the starting date.")

