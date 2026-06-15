"""
Math utility functions consolidated from multiple examples across the project.

Duplicated in:
- Day31-35/code/example15.py (is_prime using sqrt)
- Day31-35/code/example22.py (is_prime using math.floor/math.sqrt)
- 公开课/.../part04/example.py (is_prime using ** 0.5)
- Day31-35/code/example03.py (fib, fib2, fib3, fac)
- Day31-35/code/example15.py (FibIter)
- 公开课/.../example04.py (fib with lru_cache)
- 公开课/.../part01/example07.py (fib with lru_cache)
- 公开课第6次.../example01.py (fac)
"""
from functools import lru_cache
from math import sqrt


def is_prime(num):
    """Check if a number is prime.

    Handles edge cases (num < 2, even numbers) and uses trial division
    up to sqrt(num) for efficiency.
    """
    if num < 2:
        return False
    if num == 2:
        return True
    if num % 2 == 0:
        return False
    for factor in range(3, int(sqrt(num)) + 1, 2):
        if num % factor == 0:
            return False
    return True


def factorial(num):
    """Compute factorial recursively.

    Raises AssertionError if num < 0.
    """
    assert num >= 0
    if num in (0, 1):
        return 1
    return num * factorial(num - 1)


@lru_cache(maxsize=None)
def fib(num):
    """Compute the nth Fibonacci number using memoization (lru_cache).

    fib(1) = 1, fib(2) = 1, fib(n) = fib(n-1) + fib(n-2)
    """
    if num in (1, 2):
        return 1
    return fib(num - 1) + fib(num - 2)


def fib_iterative(num):
    """Compute the nth Fibonacci number iteratively."""
    a, b = 1, 1
    for _ in range(num - 1):
        a, b = b, a + b
    return a


def fib_generator(num):
    """Generate the first `num` Fibonacci numbers."""
    a, b = 0, 1
    for _ in range(num):
        a, b = b, a + b
        yield a


class PrimeIter:
    """Iterator that yields prime numbers in a given range [min_value, max_value]."""

    def __init__(self, min_value, max_value):
        assert 2 <= min_value <= max_value
        self.min_value = min_value - 1
        self.max_value = max_value

    def __iter__(self):
        return self

    def __next__(self):
        self.min_value += 1
        while self.min_value <= self.max_value:
            if is_prime(self.min_value):
                return self.min_value
            self.min_value += 1
        raise StopIteration()


class FibIter:
    """Iterator that yields the first `num` Fibonacci numbers."""

    def __init__(self, num):
        self.num = num
        self.a, self.b = 0, 1
        self.idx = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.idx < self.num:
            self.a, self.b = self.b, self.a + self.b
            self.idx += 1
            return self.a
        raise StopIteration()
