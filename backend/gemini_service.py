import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel(
    "gemini-2.5-flash"
)

def generate_answer(context, question):

    prompt = f"""
You are an API documentation assistant.

Use only the provided context.

Context:
{context}

Question:
{question}

Provide:
1. Endpoint
2. Purpose
3. Explanation
"""

    response = model.generate_content(
        prompt
    )

    return response.text