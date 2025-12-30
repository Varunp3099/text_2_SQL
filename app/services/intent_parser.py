import re

def extract_filters(question: str) -> dict:
    """
    Very basic intent extraction: looks for numbers, operators, keywords.
    Returns a dict with columns, conditions, etc.
    """
    filters = {}
    
    # Example: detect numbers in question
    numbers = re.findall(r'\d+', question)
    if numbers:
        filters['numbers'] = [int(n) for n in numbers]
    
    # Example: detect keywords like 'sales', 'customers', 'products'
    tables = []
    for keyword in ['sales', 'customers', 'products']:
        if keyword.lower() in question.lower():
            tables.append(keyword)
    filters['tables'] = tables
    
    return filters
