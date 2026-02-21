import json
import sys

def diff(obj1, obj2, path="", result=None):
    if result is None:
        result = []

    # If both are dicts → recurse by keys
    if isinstance(obj1, dict) and isinstance(obj2, dict):
        keys = set(obj1.keys()) | set(obj2.keys())
        for key in keys:
            new_path = f"{path}.{key}" if path else key
            if key in obj1 and key in obj2:
                diff(obj1[key], obj2[key], new_path, result)
            elif key in obj1:
                result.append((new_path, obj1[key], "<missing>"))
            else:
                result.append((new_path, "<missing>", obj2[key]))

    # If types differ or values differ → record difference
    else:
        if obj1 != obj2:
            result.append((path, obj1, obj2))

    return result


def format_value(v):
    if v == "<missing>":
        return "<missing>"
    return json.dumps(v, separators=(",", ":"))


def main():
    data1 = sys.stdin.readline().strip()
    data2 = sys.stdin.readline().strip()

    obj1 = json.loads(data1)
    obj2 = json.loads(data2)

    differences = diff(obj1, obj2)

    if not differences:
        print("No differences")
        return

    # sort lexicographically by path
    differences.sort(key=lambda x: x[0])

    for path, old, new in differences:
        print(f"{path} : {format_value(old)} -> {format_value(new)}")


if __name__ == "__main__":
    main()