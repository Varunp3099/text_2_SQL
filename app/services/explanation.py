def explain_sql(question: str, sql: str) -> str:
    return f"""
The SQL query was generated to answer your question: "{question}".
It uses appropriate columns and conditions based on your query.
Generated SQL:
{sql}
"""
