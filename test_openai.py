from dotenv import load_dotenv
import os
import openai

load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

try:
    response = openai.chat.completions.create(
        model="gpt-3.5-turbo",

        messages=[{"role": "user", "content": "Hello, can you give me a brief tip about coding interviews?"}],
        max_tokens=100
    )
    print("GPT Response:\n", response.choices[0].message.content)
except Exception as e:
    print("Error:", e)
