import json
import re

def resolve_query(json_value, query):
    """Resolve a single query on a JSON object."""
    current = json_value
    # Split the query into parts: keys and indices
    # e.g., user.friends[2].name → ['user', 'friends', 2, 'name']
    tokens = re.findall(r'\w+|\[\d+\]', query)

    for token in tokens:
        if re.fullmatch(r'\[\d+\]', token):  # Array index
            index = int(token[1:-1])
            if isinstance(current, list) and 0 <= index < len(current):
                current = current[index]
            else:
                return "NOT_FOUND"
        else:  # Object key
            if isinstance(current, dict) and token in current:
                current = current[token]
            else:
                return "NOT_FOUND"

    return json.dumps(current, separators=(',', ':'))

# Read JSON value
json_value = json.loads(input())

# Read number of queries
q = int(input())

# Process queries
for _ in range(q):
    query = input().strip()
    print(resolve_query(json_value, query))