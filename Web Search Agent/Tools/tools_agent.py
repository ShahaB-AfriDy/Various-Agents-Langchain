from langchain_tavily import TavilySearch
from dotenv import load_dotenv


load_dotenv()

def Search_Tool():
    search_tool = TavilySearch(
        max_results=3,
        topic="general",
        # include_answer=False,
        # include_raw_content=False,
        # include_images=False,
        # include_image_descriptions=False,
        # search_depth="basic",
        # time_range="day",
        # include_domains=None,
        # exclude_domains=None
    )
    return search_tool
