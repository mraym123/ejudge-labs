def primes_up_to(n):
    """Generator that yields prime numbers up to n (inclusive)."""
    if n < 2:
        return
    for num in range(2, n + 1):
        is_prime = True
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                is_prime = False
                break
        if is_prime:
            yield num

# Read input
n = int(input())

# Print all primes up to n
print(*primes_up_to(n))