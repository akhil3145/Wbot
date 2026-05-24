from groq import Groq
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()
print(os.getenv("GROQ_API_KEY"))

# Get API key
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

print("AI Chatbot Started!")
print("Type 'quit' to stop.\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "quit":
        break

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "system",
                "content": "You are a helpful AI assistant."
            },
            {
                "role": "user",
                "content": user_input
            }
        ]
    )

    print("Bot:", response.choices[0].message.content)