import streamlit as st
from main import Stock_Market_Agent

def reset_input():
    st.session_state.stock_box = ""
    st.session_state.stock_query = ""

if "stock_box" not in st.session_state:
    st.session_state.stock_box = ""
if "stock_query" not in st.session_state:
    st.session_state.stock_query = ""

st.title("📈 Stock Market Assistant")

stock_input = st.text_input(
    "Enter your stock query (e.g., 'What is the stock price of Apple?' or 'Forecast for Tesla stock'):",
    key="stock_box"
)

col1, col2 = st.columns([1, 1])
with col1:
    submit = st.button("📊 Get Info")

with col2:
    reset = st.button("🔄 Reset", on_click=reset_input)

if submit:
    query = stock_input.strip()
    if query == "":
        st.warning("Please enter a valid stock market query.")
    else:
        try:
            result = Stock_Market_Agent(query)
            st.success(f"📊 Stock Market Result: **{result}**")
            st.session_state.stock_query = query
        except Exception as e:
            st.error(f"Error retrieving stock market data: {e}")
