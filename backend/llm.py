from groq import Groq
import os
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def evaluate_answer(question, user_answer):
    prompt = f"""
    You are a strict Amazon interviewer.

    Question:
    {question}

    Candidate Answer:
    {user_answer}

    Evaluate and respond STRICTLY in this format:

    FINAL_VERDICT: CORRECT / PARTIAL / WRONG

    Explanation:
    - What is right
    - What is wrong
    - What is missing

    Score: X/10
    """

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content


def generate_solution(question):
    prompt = f"""
    Solve this interview question like an expert:

    {question}

    Provide:
    1. Clear explanation
    2. Optimal approach
    3. Code (if applicable)
    4. Time & Space complexity
    """

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content