#i have installed python-dotenv,google-genai also python -m venv venv
import os
from dotenv import load_dotenv
from google import genai

# Load variables from the .env file
load_dotenv()

# Read the API key
api_key = os.getenv("GEMINI_API_KEY")

# Create the Gemini client
client = genai.Client(api_key=api_key)

print("🤖 AI Question Answer Bot")
print("Type 'exit' to quit.\n")

while True:
    question = input("You: ")

    if question.lower() == "exit":
        print("Goodbye!")
        break

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=question
    )

    print("\nAI:", response.text)
    print()