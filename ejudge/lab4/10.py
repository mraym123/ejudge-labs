def repeat_list(lst, n):
    """Generator that yields elements of lst repeated n times."""
    for _ in range(n):
        for item in lst:
            yield item

# Read input
lst = input().split()
n = int(input())

# Print the repeated elements
print(*repeat_list(lst, n))