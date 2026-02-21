# Read input
m = int(input())
commands = [input().split() for _ in range(m)]

g = 0  # global
n = 0  # outer function

for scope, val in commands:
    val = int(val)
    if scope == 'global':
        g += val
    elif scope == 'nonlocal':
        n += val
    # local commands do nothing

print(g, n)