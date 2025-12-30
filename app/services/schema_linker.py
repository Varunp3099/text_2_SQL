from app.db.schema_loader import load_schema


def get_schema_for_question(question: str):
    schema = load_schema()
    relevant_schema = {}

    question = question.lower()

    for table, columns in schema.items():
        if table in question:
            relevant_schema[table] = columns
            continue

        matched_columns = [col for col in columns if col in question]
        if matched_columns:
            relevant_schema[table] = matched_columns

    return relevant_schema
