import os
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables
load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))



def generate_sql(question: str, schema: dict) -> str:
    """
    Converts natural language question to SQL using LLM
    """

    schema_text = "\n".join(
        [f"Table {table}: {', '.join(cols)}" for table, cols in schema.items()]
    )

    prompt = f"""
You are an expert SQL generator.

Database schema:
{schema_text}

User question:
{question}

Rules:
- Use only the given tables and columns
- Generate valid SQLite SQL
- Do not hallucinate columns
- Return ONLY SQL, no explanation
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You generate SQL queries."},
            {"role": "user", "content": prompt},
        ],
        temperature=0,
    )

    return response.choices[0].message.content.strip()
