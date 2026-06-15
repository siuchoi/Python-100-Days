from unittest import TestCase

from example10 import President


class TestSingletonDecorator(TestCase):

    def test_singleton_same_instance(self):
        p1 = President('特朗普', '美国')
        p2 = President('奥巴马', '美国')
        self.assertIs(p1, p2)

    def test_singleton_first_wins(self):
        p1 = President('特朗普', '美国')
        p2 = President('奥巴马', '美国')
        self.assertEqual('特朗普', p2.name)

    def test_str(self):
        p = President('特朗普', '美国')
        self.assertEqual('美国: 特朗普', str(p))

    def test_preserves_name(self):
        self.assertEqual('President', President.__name__)
