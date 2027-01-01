import re
import sys

SQL_KEYWORDS = ['select', 'from', 'where', 'group by', 'order by', 'join', 'on', 'limit', 'having', 'and', 'or']

def validate_sql(query: str) -> list:
    warnings = []
    q_clean = query.strip()
    if not q_clean.endswith(';'):
        warnings.append("Warning: Query does not end with a semicolon (;).")
    if re.search(r'\b(delete|update)\b', q_clean, re.IGNORECASE) and not re.search(r'\bwhere\b', q_clean, re.IGNORECASE):
        warnings.append("Danger: DELETE/UPDATE query detected without a WHERE clause!")
    if q_clean.count('(') != q_clean.count(')'):
        warnings.append("Error: Unmatched parentheses () detected.")
    return warnings

def format_sql(query: str) -> str:
    formatted = query.strip()
    for kw in SQL_KEYWORDS:
        formatted = re.sub(rf'\b{kw}\b', kw.upper(), formatted, flags=re.IGNORECASE)
    # Add newlines before major clauses
    for clause in ['FROM', 'WHERE', 'GROUP BY', 'ORDER BY', 'LIMIT', 'HAVING']:
        formatted = re.sub(rf'\s+\b{clause}\b', f'\n{clause}', formatted)
    return formatted

def main():
    if len(sys.argv) < 2:
        print("Usage: sqlcheck <query_or_file.sql>")
        sys.exit(1)

    target = sys.argv[1]
    if target.endswith('.sql'):
        with open(target, 'r', encoding='utf-8') as f:
            query = f.read()
    else:
        query = target

    print("\n--- Validation Report ---")
    issues = validate_sql(query)
    if not issues:
        print("All basic checks passed!")
    for issue in issues:
        print(f"- {issue}")

    print("\n--- Formatted SQL ---")
    print(format_sql(query))

if __name__ == "__main__":
    main()