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

# Get the user's question
# question = input("Ask your programming question: ")

# Conversation history
messages = [
    {
        "role": "system",
        "content": "You are a friendly AI assistant. Answer in simple French."
    }
]

messages.append({
    "role": "user",
    "content": "My name is Amine and I am learning Python"
})

res = client.chat.completions.create(
    model="openrouter/free",
    messages=messages
)

answer = res.choices[0].message.content
print("\nAI:", answer)

# Save the conversation history
messages.append({
    "role": "assistant",
    "content": answer
})

# Second question
messages.append({
    "role": "user",
    "content": "What programming language am I learning?"
})

res2 = client.chat.completions.create(
    model="openrouter/free",
    messages=messages
)

print("\nAI:", res2.choices[0].message.content)