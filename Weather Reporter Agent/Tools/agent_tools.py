from langchain_community.utilities import GoogleSerperAPIWrapper
from langchain_core.tools import tool
from langchain.tools import Tool
import requests
from dotenv import load_dotenv
import os

load_dotenv()

@tool
def get_weather_data(city: str) -> str:

    """
    This function fetches the current weather data for a given city
    """
    weatherstack_api_key = os.getenv("weatherstack_api_key")
    url = f"https://api.weatherstack.com/current?access_key={weatherstack_api_key}&query={city}"

    response = requests.get(url)

    return response.json()

serper = GoogleSerperAPIWrapper(serper_api_key=os.getenv("SERPER_API_KEY"))

search_tool = Tool(
    name="google_serper_search",
    func=serper.run,
    description="Use Google Serper to search the web for up-to-date information"
)

if __name__ == "__main__":
    print(get_weather_data.invoke("karachi"))