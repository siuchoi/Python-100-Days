from unittest import TestCase

from example22 import is_prime


class TestIsPrime(TestCase):

    def test_odd_primes(self):
        for p in [3, 5, 7, 11, 13, 17, 19, 23, 29, 31]:
            self.assertTrue(is_prime(p), f'{p} should be prime')

    def test_even_numbers(self):
        for n in [2, 4, 6, 8, 10, 100]:
            self.assertFalse(is_prime(n), f'{n} should not be prime')

    def test_composite_odd_numbers(self):
        for n in [9, 15, 21, 25, 27, 35, 49]:
            self.assertFalse(is_prime(n), f'{n} should not be prime')

    def test_large_prime(self):
        self.assertTrue(is_prime(1297337))

    def test_large_non_prime(self):
        self.assertFalse(is_prime(1116282))
