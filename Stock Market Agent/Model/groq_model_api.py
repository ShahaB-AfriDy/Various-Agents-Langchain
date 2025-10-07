from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

load_dotenv()

def Load_GROQ_model():
    model = ChatGroq(
        api_key=os.getenv("GROQ_API_KEY"),
        # model="llama-3.1-8b-instant"
        model="llama-3.3-70b-versatile",
        max_tokens=250
    )
    return model



if __name__ == "__main__":
    model = Load_GROQ_model()
    print(model.invoke("what is the Tesla symbol/ticker?").content)