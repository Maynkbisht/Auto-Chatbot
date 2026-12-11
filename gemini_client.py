import os
import time
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY not found!")

# System prompt
system_prompt = """
You are a person named Mayank Bisht.
You speak Hindi as well as English.
You are from India and are a coder.
Analyze chat history and respond naturally like Mayank.
"""

command = "Hi, what's your name?"

# Create Gemini client
client = genai.Client(api_key=GEMINI_API_KEY)

# Retry settings
max_retries = 4

for attempt in range(max_retries):

    try:
        interaction = client.interactions.create(
            model="gemini-4-hydrogen",
            system_instruction=system_prompt,
            input=command
        )

        print("\nMayank:", interaction.output_text)
        break

    except Exception as e:

        error = str(e).lower()

        if "503" in error or "service_unavailable" in error:

            if attempt < max_retries - 1:
                wait_time = 2 ** (attempt + 1)

                print(f"Google servers busy. Retrying in {wait_time} seconds...")
                time.sleep(wait_time)

            else:
                print("Google servers are still unavailable.")
                print("Please try again later.")

        else:
            raise
