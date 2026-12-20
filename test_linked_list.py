"""Unit tests for linked_list.py"""
import unittest
from linked_list import LinkedList

class LinkedListTests(unittest.TestCase):
    def test_empty(self):
        items = LinkedList()
        self.assertEqual(items.to_list(), [])
        self.assertEqual(len(items), 0)
        self.assertEqual(items.find(1), -1)
        self.assertFalse(items.delete(1))

    def test_append_prepend(self):
        items = LinkedList([2, 3])
        items.prepend(1)
        items.append(4)
        self.assertEqual(items.to_list(), [1, 2, 3, 4])
        self.assertEqual(len(items), 4)

    def test_find_first_duplicate(self):
        self.assertEqual(LinkedList([3, 4, 3]).find(3), 0)

    def test_delete_head_middle_tail(self):
        items = LinkedList([1, 2, 3, 4])
        self.assertTrue(items.delete(1))
        self.assertTrue(items.delete(3))
        self.assertTrue(items.delete(4))
        self.assertEqual(items.to_list(), [2])
        self.assertEqual(len(items), 1)

    def test_delete_only_element_and_reuse(self):
        items = LinkedList(['a'])
        self.assertTrue(items.delete('a'))
        items.append('b')
        self.assertEqual(items.to_list(), ['b'])

    def test_delete_first_duplicate(self):
        items = LinkedList([2, 2, 3])
        self.assertTrue(items.delete(2))
        self.assertEqual(items.to_list(), [2, 3])

if __name__ == '__main__':
    unittest.main()
