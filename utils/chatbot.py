
import os

from groq import Groq
from dotenv import load_dotenv


# ----------------------------------
# LOAD API KEY
# ----------------------------------

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError(
        "GROQ_API_KEY is missing. Please check your .env file."
    )

client = Groq(api_key=api_key)

MODEL = "openai/gpt-oss-20b"


# ----------------------------------
# ANSWER FROM PDF
# ----------------------------------

def generate_answer(question, context):

    prompt = f"""
You are an intelligent PDF document assistant.

Answer the user's question using only the
information provided in the PDF context.

If the answer is not available in the context,
clearly say:

"I cannot find the answer in the uploaded PDF."

Do not invent information.

PDF Context:
{context}

User Question:
{question}

Answer:
"""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2,
        tool_choice="none"
    )

    return response.choices[0].message.content


# ----------------------------------
# ANSWER FROM WEB SEARCH
# ----------------------------------

def generate_web_answer(question, web_results):

    context = ""

    for i, result in enumerate(web_results, start=1):

        context += f"""
Source {i}
Title: {result['title']}
Information: {result['body']}
URL: {result['url']}

"""

    prompt = f"""
You are an intelligent research assistant.

The answer was not found in the user's uploaded PDF.

Answer the question using only the web search
information provided below.

Instructions:

1. Use the supplied web results only.
2. Do not invent facts or sources.
3. Provide a clear and helpful answer.
4. If the sources disagree, explain the difference.
5. If there is insufficient information, say so.

Web Search Results:
{context}

User Question:
{question}

Answer:
"""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2,
        tool_choice="none"
    )

    return response.choices[0].message.content
