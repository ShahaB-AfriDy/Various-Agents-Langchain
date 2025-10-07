import streamlit as st
from main import Currency_Agent

def reset_input():
    st.session_state.currency_box = ""
    st.session_state.currency_query = ""


if "currency_box" not in st.session_state:
    st.session_state.currency_box = ""
if "currency_query" not in st.session_state:
    st.session_state.currency_query = ""

st.title("💱 Currency Exchange Finder")

currency_input = st.text_input(
    "Enter currency pair (e.g., USD to PKR):",
    key="currency_box"
)

col1, col2 = st.columns([1, 1])
with col1:
    submit = st.button("🔍 Get Rate")

with col2:
    reset = st.button("🔄 Reset", on_click=reset_input)

if submit:
    query = currency_input.strip()
    if query == "":
        st.warning("Please enter a valid currency pair (e.g., USD to EUR).")
    else:
        try:
            result = Currency_Agent(query)
            st.success(f"💱 Exchange Rate Result: **{result}**")
            st.session_state.currency_query = query
        except Exception as e:
            st.error(f"Error fetching rate: {e}")
