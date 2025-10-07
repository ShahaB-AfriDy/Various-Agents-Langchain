import streamlit as st
from main import Unit_Conversion_Agent

def reset_input():
    st.session_state.unit_box = ""
    st.session_state.unit_query = ""

if "unit_box" not in st.session_state:
    st.session_state.unit_box = ""
if "unit_query" not in st.session_state:
    st.session_state.unit_query = ""

st.title("🔄 Unit Conversion Assistant")

unit_input = st.text_input(
    "Enter your conversion query (e.g., 'Convert 10 kilometers to miles' or '5 kg to lbs'):",
    key="unit_box"
)

col1, col2 = st.columns([1, 1])
with col1:
    submit = st.button("🔢 Convert")

with col2:
    reset = st.button("♻️ Reset", on_click=reset_input)

if submit:
    query = unit_input.strip()
    if query == "":
        st.warning("Please enter a valid unit conversion query.")
    else:
        try:
            result = Unit_Conversion_Agent(query)
            st.success(f"🔢 Conversion Result: **{result}**")
            st.session_state.unit_query = query
        except Exception as e:
            st.error(f"Error performing unit conversion: {e}")
