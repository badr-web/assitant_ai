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
        "content": "vous êtes un professeur de java ,donne explications en français avec des exemples simples."
    },
    {
        "role": "user",
        "content": "What is Object-Oriented Programming?"
    }
]


res = client.chat.completions.create(
    model="openrouter/free",
    messages=messages
)

print("\nAI:", res.choices[0].message.content)