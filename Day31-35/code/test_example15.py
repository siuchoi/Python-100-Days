from unittest import TestCase

from example15 import is_prime, PrimeIter, FibIter


class TestIsPrime(TestCase):

    def test_small_primes(self):
        for p in [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]:
            self.assertTrue(is_prime(p), f'{p} should be prime')

    def test_non_primes(self):
        for n in [4, 6, 8, 9, 10, 12, 15, 21, 25, 100]:
            self.assertFalse(is_prime(n), f'{n} should not be prime')

    def test_large_prime(self):
        self.assertTrue(is_prime(997))

    def test_large_non_prime(self):
        self.assertFalse(is_prime(1000))


class TestPrimeIter(TestCase):

    def test_primes_2_to_30(self):
        expected = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
        result = list(PrimeIter(2, 30))
        self.assertEqual(expected, result)

    def test_single_prime(self):
        result = list(PrimeIter(7, 7))
        self.assertEqual([7], result)

    def test_no_primes_in_range(self):
        result = list(PrimeIter(8, 10))
        self.assertEqual([], result)

    def test_primes_narrow_range(self):
        result = list(PrimeIter(10, 20))
        self.assertEqual([11, 13, 17, 19], result)


class TestFibIter(TestCase):

    def test_fib_10(self):
        expected = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
        result = list(FibIter(10))
        self.assertEqual(expected, result)

    def test_fib_1(self):
        result = list(FibIter(1))
        self.assertEqual([1], result)

    def test_fib_0(self):
        result = list(FibIter(0))
        self.assertEqual([], result)

    def test_fib_iterator_protocol(self):
        fib = FibIter(5)
        self.assertIs(fib, iter(fib))
        self.assertEqual(1, next(fib))
        self.assertEqual(1, next(fib))
        self.assertEqual(2, next(fib))
        self.assertEqual(3, next(fib))
        self.assertEqual(5, next(fib))
        with self.assertRaises(StopIteration):
            next(fib)
