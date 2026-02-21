import json

def apply_patch(source, patch):
    """Recursively apply the patch rules to the source dictionary."""
    for key, value in patch.items():
        if value is None:
            # Rule: remove key if patch value is null
            source.pop(key, None)
        elif key in source and isinstance(source[key], dict) and isinstance(value, dict):
            # Rule: if both are dicts, apply recursively
            apply_patch(source[key], value)
        else:
            # Rule: add or replace the value
            source[key] = value
    return source

# Read input
source = json.loads(input())
patch = json.loads(input())

# Apply patch
result = apply_patch(source, patch)

# Print result in compact JSON with sorted keys
print(json.dumps(result, separators=(',', ':'), sort_keys=True))