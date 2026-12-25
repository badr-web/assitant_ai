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
question = input("Ask your programming question: ")

# Send the request to the AI model
res = client.chat.completions.create(
    model="openrouter/free",
    messages=[
        {
            "role": "system",
            "content": "You are a helpful assistant."
        },
        {
            "role": "user",
            "content": question
        }
    ]
)

# Display the AI response
print("\nAI Answer:")
print(res.choices[0].message.content)