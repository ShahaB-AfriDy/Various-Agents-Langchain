import requests
import json
import os
from dotenv import load_dotenv
from langchain.tools import tool

from pydantic import BaseModel,Field
from typing import Annotated 


# Load environment variables
load_dotenv()

# Get the API key securely from environment
NINJAS_API_KEY = os.getenv("NINJAS_API_KEY")

class UnitConversionInput(BaseModel):
    unit_type: Annotated[str,Field(..., description="The measurement unit type",examples=["length","volume","temperature"])]
    unit_amount: Annotated[float,Field(..., description="The original amount to convert",examples=['10','5.6','3.5'])]



@tool
def unit_conversion_tool(input_data) -> str:
    """
    🔧 Tool: Unit Conversion

    Converts a unit amount from one unit to its standard equivalent using the API Ninjas service.
    Example: Convert "10.0 meters" into other equivalent units.

    Parameters:
    - unit_type (str): The input unit type (e.g., "meter", "celsius", "kilogram").
    - unit_amount (float): The numerical amount to convert (e.g., "5.0").

    Returns:
    - A string containing the converted unit value or an error message if the request fails.
    """

    # 📥 If input is a JSON string, convert it to dict
    if isinstance(input_data, str):
        input_data = json.loads(input_data)
    
    # 🛡️ Validate input using Pydantic
    validated_input = UnitConversionInput(**input_data)
    unit_type = validated_input.unit_type
    unit_amount = validated_input.unit_amount

    url = f"https://api.api-ninjas.com/v1/unitconversion?amount={unit_amount}&unit={unit_type}"
    
    headers = {
        'X-Api-Key': NINJAS_API_KEY
    }

    response = requests.get(url, headers=headers)
    return json.dumps(response.json(),indent=2)
    # result = response.json()
    # return result
    # converted = result.get("conversions", {})

    # if not converted:
    #     return "❌ No conversion data returned."

    # lines = [f"{result['amount']} {result['unit']} is equal to:"]
    # for unit, val in converted.items():
    #     lines.append(f"• {val} {unit}")

    # return "\n".join(lines)




# Optional: Run this tool manually for testing
if __name__ == "__main__":
    result = unit_conversion_tool(json.dumps({"unit_type":"meter","unit_amount": 10.0}))
    print(json.dumps(result,indent=2))

