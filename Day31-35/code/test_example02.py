from unittest import TestCase

from example02 import select_sort, merge, bubble_sort, merge_sort, quick_sort


class TestExample02(TestCase):
    """测试排序函数的测试用例"""

    def setUp(self):
        self.data1 = [35, 97, 12, 68, 55, 73, 81, 40]
        self.items1 = [12, 35, 68, 97]
        self.items2 = [40, 55, 73, 81]

    def test_merge(self):
        items = merge(self.items1, self.items2)
        for i in range(len(items) - 1):
            self.assertLessEqual(items[i], items[i + 1])

    def test_select_sort(self):
        """测试选择排序"""
        items = select_sort(self.data1)
        for i in range(len(items) - 1):
            self.assertLessEqual(items[i], items[i + 1])

    def test_bubble_sort(self):
        """测试冒泡排序"""
        items = bubble_sort(self.data1)
        for i in range(len(items) - 1):
            self.assertLessEqual(items[i], items[i + 1])

    def test_bubble_sort_no_side_effect(self):
        original = self.data1[:]
        bubble_sort(self.data1)
        self.assertEqual(original, self.data1)

    def test_merge_sort(self):
        """测试归并排序"""
        items = merge_sort(self.data1)
        for i in range(len(items) - 1):
            self.assertLessEqual(items[i], items[i + 1])

    def test_merge_sort_single(self):
        items = merge_sort([42])
        self.assertEqual([42], items)

    def test_merge_sort_empty(self):
        items = merge_sort([])
        self.assertEqual([], items)

    def test_quick_sort(self):
        """测试快速排序"""
        items = quick_sort(self.data1)
        for i in range(len(items) - 1):
            self.assertLessEqual(items[i], items[i + 1])

    def test_quick_sort_no_side_effect(self):
        original = self.data1[:]
        quick_sort(self.data1)
        self.assertEqual(original, self.data1)

    def test_select_sort_no_side_effect(self):
        original = self.data1[:]
        select_sort(self.data1)
        self.assertEqual(original, self.data1)

    def test_sort_strings(self):
        items = ['apple', 'orange', 'watermelon', 'durian', 'pear']
        result = merge_sort(items)
        expected = sorted(items)
        self.assertEqual(expected, result)
