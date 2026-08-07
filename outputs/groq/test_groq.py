from dotenv import load_dotenv
from groq import Groq
import os

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

print("Loaded Key:", repr(api_key))
print("Length:", len(api_key) if api_key else 0)

client = Groq(api_key=api_key)

try:
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": "Say hello"
            }
        ]
    )

    print(response.choices[0].message.content)

except Exception as e:
    print("ERROR:", e)