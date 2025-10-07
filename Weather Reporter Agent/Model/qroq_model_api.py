from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv

load_dotenv()

def Load_Groq_model():
    model = ChatGroq(
        api_key=os.getenv("GROQ_API_KEY"),
        # model="llama-3.1-8b-instant"
        model="llama-3.3-70b-versatile"
    )
    return model

if __name__ == "__main__":
    print("importing")