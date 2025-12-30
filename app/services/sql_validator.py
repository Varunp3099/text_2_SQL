import re

def validate_sql(sql: str) -> bool:
    """
    Basic SQL safety checks.
    Returns True if safe, False if unsafe.
    """
    # Block DROP/DELETE/UPDATE/ALTER for safety
    unsafe_patterns = ['DROP', 'DELETE', 'UPDATE', 'ALTER', ';--', '--']
    for pattern in unsafe_patterns:
        if re.search(pattern, sql, re.IGNORECASE):
            return False
    return True
