from groq import Groq
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Get API key
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    print("API Key not found.")
    exit()

# Create Groq client
client = Groq(api_key=api_key)

print("\n========== TOPIC SUMMARIZER ==========\n")

# User input
paragraph = input("Enter your paragraph:\n\n")

if paragraph.strip() == "":
    print("No input provided.")
    exit()

# Prompt
prompt = f"""
Summarize the following paragraph into 2-3 short bullet points.

Keep the summary:
- Simple
- Clear
- Easy to understand

Paragraph:
{paragraph}
"""

try:

    # Generate response
    chat_completion = client.chat.completions.create(
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        model="openai/gpt-oss-120b"
    )

    summary = chat_completion.choices[0].message.content

    print("\n========== SUMMARY ==========\n")

    print(summary)

except Exception as e:
    print("\nError:")
    print(e)