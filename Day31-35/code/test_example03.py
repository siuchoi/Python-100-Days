from unittest import TestCase

from example03 import fac, fib, fib2, fib3


class TestExample03(TestCase):
    """测试递归函数"""

    def test_fac_base_cases(self):
        self.assertEqual(1, fac(0))
        self.assertEqual(1, fac(1))

    def test_fac_normal(self):
        self.assertEqual(2, fac(2))
        self.assertEqual(6, fac(3))
        self.assertEqual(24, fac(4))
        self.assertEqual(120, fac(5))
        self.assertEqual(3628800, fac(10))

    def test_fac_negative_raises(self):
        with self.assertRaises(AssertionError):
            fac(-1)

    def test_fib_base_cases(self):
        self.assertEqual(1, fib(1))
        self.assertEqual(1, fib(2))

    def test_fib_sequence(self):
        expected = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
        for i, val in enumerate(expected, start=1):
            self.assertEqual(val, fib(i))

    def test_fib_negative_raises(self):
        with self.assertRaises(AssertionError):
            fib(0)

    def test_fib2_sequence(self):
        expected = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
        for i, val in enumerate(expected, start=1):
            self.assertEqual(val, fib2(i))

    def test_fib3_generator(self):
        expected = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55]
        result = list(fib3(10))
        self.assertEqual(expected, result)

    def test_fib3_empty(self):
        result = list(fib3(0))
        self.assertEqual([], result)

    def test_fib3_single(self):
        result = list(fib3(1))
        self.assertEqual([1], result)
