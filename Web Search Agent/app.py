import streamlit as st
from main import searching_agent

def reset_input():
    st.session_state.search_box = ""
    st.session_state.search_query = ""

if "search_box" not in st.session_state:
    st.session_state.search_box = ""
if "search_query" not in st.session_state:
    st.session_state.search_query = ""

st.title("🔎 Smart Search Assistant")

search_input = st.text_input(
    "Enter your query (e.g., 'Best cafes in Islamabad' or 'which team won the 2025 psl?'):",
    key="search_box"
)

col1, col2 = st.columns([1, 1])
with col1:
    submit = st.button("🔍 Search")

with col2:
    reset = st.button("🔄 Reset", on_click=reset_input)

if submit:
    query = search_input.strip()
    if query == "":
        st.warning("Please enter a valid search query.")
    else:
        try:
            result = searching_agent(query) 
            st.success(f"🔎 Search Result: **{result}**")
            st.session_state.search_query = query
        except Exception as e:
            st.error(f"Error fetching search results: {e}")
