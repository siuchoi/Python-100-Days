from unittest import TestCase

from example17 import SetOnceDict


class TestSetOnceDict(TestCase):

    def test_set_and_get(self):
        d = SetOnceDict()
        d['username'] = 'jackfrued'
        self.assertEqual('jackfrued', d['username'])

    def test_set_twice_raises(self):
        d = SetOnceDict()
        d['username'] = 'jackfrued'
        with self.assertRaises(KeyError):
            d['username'] = 'hellokitty'

    def test_set_different_keys(self):
        d = SetOnceDict()
        d['a'] = 1
        d['b'] = 2
        self.assertEqual(1, d['a'])
        self.assertEqual(2, d['b'])

    def test_mro(self):
        mro = SetOnceDict.__mro__
        self.assertIn(dict, mro)
