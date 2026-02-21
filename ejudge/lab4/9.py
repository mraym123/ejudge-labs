def powers_of_two(n):
    """Generator that yields powers of 2 from 2^0 up to 2^n."""
    power = 0
    while power <= n:
        yield 2 ** power
        power += 1

# Read input
n = int(input())

# Print all powers of 2 up to 2^n
print(*powers_of_two(n))