import sys

n = int(input())

def divisible_numbers(limit):
    for i in range(0, limit + 1, 12):
        yield i

first = True
for num in divisible_numbers(n):
    if not first:
        sys.stdout.write(" ")
    sys.stdout.write(str(num))
    first = False