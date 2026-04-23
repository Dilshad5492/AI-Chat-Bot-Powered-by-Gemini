import google.generativeai as genai

from dotenv import load_dotenv
import os
load_dotenv()

API_KEY=os.getenv("GEMINI_API_KEY")
if not API_KEY:
    print("Error : There is no API KEY Found")
    exit()
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel("models/gemini-2.5-flash")

# def chat_with_agent(prompt):
#     try:
#         response=model.generate_content(prompt)
#         print("\nAI Response : \n", response.text)
#     except Exception as e:
#         print("\nError\n")

# if __name__=="__main__":
#     chat_with_agent("Can you please wtite test cases for the login functionality")

def chat_with_agent(prompt: str) -> str:
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error: {str(e)}"    