import sys

n = int(input())

def even_numbers(limit):
    for i in range(0, limit + 1, 2):
        yield i

first = True
for num in even_numbers(n):
    if not first:
        sys.stdout.write(",")
    sys.stdout.write(str(num))
    first = False