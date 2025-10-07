import streamlit as st
from main import weather_search_agent 

def reset_input():
    st.session_state.weather_box = ""
    st.session_state.weather_query = ""


if "weather_box" not in st.session_state:
    st.session_state.weather_box = ""
if "weather_query" not in st.session_state:
    st.session_state.weather_query = ""


st.title("🌤️ Weather Forecast Finder")


weather_input = st.text_input(
    "Enter a location to get the weather forecast (e.g., 'Karachi, Pakistan'):",
    key="weather_box"
)

col1, col2 = st.columns([1, 1])
with col1:
    submit = st.button("🔍 Get Weather")

with col2:
    reset = st.button("🔄 Reset", on_click=reset_input)


if submit:
    query = weather_input.strip()
    if query == "":
        st.warning("Please enter a valid location.")
    else:
        try:
            result = weather_search_agent(query)
            st.success(f"🌤️ Weather Result: **{result}**")
            st.session_state.weather_query = query
        except Exception as e:
            st.error(f"Error fetching weather: {e}")
