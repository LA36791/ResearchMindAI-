import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def generate_answer(question, context):

    prompt = f"""
You are ResearchMindAI, an expert AI Research Assistant.

Your job is to answer ONLY using the provided research context.

Never use outside knowledge.
If the answer is not present in the context, clearly state:
"The uploaded research papers do not contain sufficient information to answer this question."

----------------------------
USER QUESTION
----------------------------
{question}

----------------------------
RESEARCH CONTEXT
----------------------------
{context}

----------------------------
INSTRUCTIONS
----------------------------

Produce a professional research report using EXACTLY this structure.

# Research Summary
Provide a concise explanation (4-6 sentences).

# Key Findings
Provide 4-6 bullet points summarizing the important findings.

# Supporting Evidence
Explain which research findings support the answer.

# Research Limitations
Mention if the available research context is limited or incomplete.

# Conclusion
Provide a short concluding paragraph.

IMPORTANT RULES

- Use ONLY the supplied research context.
- Do NOT hallucinate.
- Do NOT invent facts.
- Do NOT invent citations.
- Do NOT mention information outside the research papers.
- Write in professional academic English.
- Use markdown headings.
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        temperature=0.2,
        max_completion_tokens=900,
        messages=[
            {
                "role": "system",
                "content": "You are an expert AI Research Assistant."
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content