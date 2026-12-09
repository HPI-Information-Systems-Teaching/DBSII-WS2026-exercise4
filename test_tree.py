import unittest

from bplus_tree import BPlusTree
from tree import InnerNode, LeafNode, ValueReference


class LookupTests(unittest.TestCase):
    def test_empty_tree(self):
        tree = BPlusTree(n=3)
        self.assertIsInstance(tree.root, LeafNode)
        self.assertIsNone(tree.get(4))
        self.assertEqual(tree.get_range(0, 10), [])

    def test_lookup_and_range_across_two_leaves(self):
        tree = BPlusTree(n=3)
        left = LeafNode()
        left.keys = [2, 5]
        left.values = [ValueReference(10), ValueReference(11)]
        right = LeafNode()
        right.keys = [7, 9]
        right.values = [ValueReference(12), ValueReference(13)]
        left.next_leaf = right

        tree.root = InnerNode()
        tree.root.keys = [7]
        tree.root.children = [left, right]

        self.assertEqual(tree.get(7), ValueReference(12))
        self.assertIsNone(tree.get(6))
        self.assertEqual(tree.get_range(5, 7), [ValueReference(11), ValueReference(12)])
        self.assertEqual(tree.get_range(7, 7), [ValueReference(12)])
        self.assertEqual(tree.get_range(7, 5), [])
