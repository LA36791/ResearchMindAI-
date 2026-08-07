import os
import json
import re

from pathlib import Path
from dotenv import load_dotenv
from groq import Groq



# ===============================
# Environment
# ===============================


BASE_DIR = Path(__file__).resolve().parent.parent


for env in [
    BASE_DIR / ".env",
    Path(__file__).resolve().parent / ".env"
]:

    if env.exists():
        load_dotenv(env)
        break



# ===============================
# Groq Setup
# ===============================


api_key = os.getenv(
    "GROQ_API_KEY"
)


print(
    "API KEY FOUND:",
    bool(api_key)
)


if not api_key:

    raise ValueError(
        "GROQ_API_KEY missing"
    )



client = Groq(
    api_key=api_key,
    timeout=90
)



MODEL = "llama-3.3-70b-versatile"





# ===============================
# Query Optimizer Agent
# ===============================


def enhance_query(question):


    prompt=f"""

Convert this user question into
a scientific search query.

Return only query.

Question:

{question}

"""


    try:


        result = client.chat.completions.create(

            model=MODEL,

            messages=[
                {
                    "role":"user",
                    "content":prompt
                }
            ],

            temperature=0.1,

            max_tokens=80
        )


        return result.choices[0].message.content.strip()



    except:


        return question







# ===============================
# JSON Extractor
# ===============================


def extract_json(text):


    try:

        text=re.sub(
            r"```json|```",
            "",
            text
        ).strip()


        match=re.search(
            r"\{.*\}",
            text,
            re.DOTALL
        )


        if match:

            return json.loads(
                match.group()
            )


    except:

        pass


    return {

        "verification_score":0,

        "supported_claims":[],

        "unsupported_claims":[],

        "summary":
        "Unable to verify"

    }








# ===============================
# Evidence Verification
# ===============================


def verify_evidence(
        answer,
        context
):


    prompt=f"""

You are an evidence verification agent.


Compare the answer with documents.


Rules:

- Check only important factual claims.
- Do not punish summaries.
- Mark unsupported technical claims.
- Score from 0-100.


Return JSON only:


{{
"verification_score":80,
"supported_claims":[],
"unsupported_claims":[],
"summary":""
}}



ANSWER:

{answer}



DOCUMENTS:

{context}

"""



    try:


        response=client.chat.completions.create(

            model=MODEL,

            messages=[

                {
                    "role":"system",
                    "content":
                    "You verify scientific evidence."
                },

                {
                    "role":"user",
                    "content":prompt
                }

            ],


            temperature=0,

            max_tokens=900

        )



        return extract_json(
            response.choices[0]
            .message
            .content
        )


    except Exception as e:


        print(
            "Verification error:",
            e
        )


        return {

            "verification_score":0,

            "supported_claims":[],

            "unsupported_claims":[],

            "summary":
            "Verification failed"

        }







# ===============================
# Research Generator
# ===============================



def generate_answer(
        question,
        context
):


    if not context.strip():

        return {

            "answer":
            "The available research evidence is insufficient.",

            "verification":
            None

        }




    optimized_query = enhance_query(
        question
    )




    prompt=f"""

You are ResearchMindAI.


Generate an academic research report.


STRICT RULES:


1. Use ONLY supplied documents.

2. Do not use memory.

3. Do not invent facts.

4. If missing evidence write:

"The available research evidence is insufficient."



Structure:



# Executive Summary


# Technical Explanation


# Architecture and Mechanism


# Key Findings


# Evidence Analysis


For each claim:

Claim:
Evidence:
Source:


# Limitations


# Future Directions


# Applications


# Conclusion



Question:

{question}



Optimized Query:

{optimized_query}



Research Evidence:

{context}

"""



    try:


        response=client.chat.completions.create(


            model=MODEL,


            messages=[

                {
                    "role":"system",

                    "content":
                    """
You are a senior scientific researcher.
Accuracy is more important than creativity.
"""
                },

                {
                    "role":"user",

                    "content":prompt
                }

            ],


            temperature=0.1,


            max_tokens=3000

        )



        answer=response.choices[0].message.content




        verification=verify_evidence(

            answer,

            context

        )




        return {

            "answer":
            answer,


            "verification":
            verification

        }



    except Exception as e:


        print(
            "Generation error:",
            e
        )


        return {

            "answer":
            "Research generation failed.",


            "verification":
            None

        }