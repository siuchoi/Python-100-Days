from unittest import TestCase

from example04 import Thing


class TestExample04(TestCase):
    """测试贪婪法相关类"""

    def test_thing_attributes(self):
        t = Thing('电脑', 5000, 3)
        self.assertEqual('电脑', t.name)
        self.assertEqual(5000, t.price)
        self.assertEqual(3, t.weight)

    def test_thing_value(self):
        t = Thing('电脑', 6000, 3)
        self.assertAlmostEqual(2000.0, t.value)

    def test_thing_value_sorting(self):
        things = [
            Thing('A', 100, 10),
            Thing('B', 300, 10),
            Thing('C', 200, 10),
        ]
        things.sort(key=lambda x: x.value, reverse=True)
        self.assertEqual('B', things[0].name)
        self.assertEqual('C', things[1].name)
        self.assertEqual('A', things[2].name)

    def test_thing_value_high_ratio(self):
        t = Thing('珠宝', 10000, 1)
        self.assertAlmostEqual(10000.0, t.value)

    def test_greedy_selection(self):
        """测试贪婪选择逻辑"""
        max_weight = 30
        things = [
            Thing('电脑', 200, 20),
            Thing('收音机', 20, 4),
            Thing('钟', 175, 10),
            Thing('花瓶', 50, 2),
            Thing('书', 10, 1),
            Thing('油画', 90, 9),
        ]
        things.sort(key=lambda x: x.value, reverse=True)
        total_weight = 0
        total_price = 0
        selected = []
        for thing in things:
            if total_weight + thing.weight <= max_weight:
                selected.append(thing.name)
                total_weight += thing.weight
                total_price += thing.price
        self.assertLessEqual(total_weight, max_weight)
        self.assertGreater(total_price, 0)
        self.assertGreater(len(selected), 0)
