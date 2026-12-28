import os
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables
load_dotenv()

# Get the API key
api_key = os.getenv("OPENROUTER_API_KEY")

# Initialize the OpenRouter client
client = OpenAI(
    api_key=api_key,
    base_url="https://openrouter.ai/api/v1"
)

# Conversation history
messages = [
    {
        "role": "system",
        "content": "You are a friendly AI assistant. Answer in simple French."
    }
]
print("Welcome to the AI assistant! Type 'exit' to quit.")

while True:
    question = input("\nYou: ")

    if question.lower() == "exit":
        break

    # Save user message
    messages.append({
        "role": "user",
        "content": question
    })

    res = client.chat.completions.create(
        model="openrouter/free",
        messages=messages
    )

    answer = res.choices[0].message.content
    print("\nAI:", answer)

    # Save AI response
    messages.append({
        "role": "assistant",
        "content": answer
    })