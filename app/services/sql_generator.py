def build_sql(intent: dict) -> str:
    """
    Build SQL from intent dictionary.
    For now, basic template:
    """
    table = intent.get('tables', ['sales'])[0]  # default 'sales'
    numbers = intent.get('numbers', [])
    if numbers:
        condition = f"amount > {numbers[0]}"
    else:
        condition = "1=1"
    
    sql = f"SELECT * FROM {table} WHERE {condition};"
    return sql
