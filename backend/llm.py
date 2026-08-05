import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def generate_answer(question, context):
    prompt = f"""
You are a research assistant.

Answer the question using only the provided research context.

Question:
{question}

Research Context:
{context}

Provide:
1. Clear explanation
2. Important points
3. Cite the source information
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content