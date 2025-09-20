from google import genai
import os
from dotenv import load_dotenv, dotenv_values 
load_dotenv()

def ask(prompt):
    client = genai.Client(api_key=os.getenv('GEMINI'))

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )

    # print("CHAT: ",response.text)
    return response.text

# print(ask("Make a boring podcast script"))