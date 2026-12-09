import unittest

from bplus_tree import BPlusTree
from tree import InnerNode, LeafNode, ValueReference


class InsertTests(unittest.TestCase):
    def assert_tree_contents(self, tree, expected):
        leaves = []
        leaf_depths = []
        seen = set()

        def visit(node, depth):
            self.assertNotIn(id(node), seen, "A node occurs twice in the tree")
            seen.add(id(node))
            self.assertLessEqual(len(node.keys), tree.n, "Node overflow")
            if isinstance(node, LeafNode):
                self.assertEqual(len(node.keys), len(node.values))
                if depth > 0:
                    self.assertGreaterEqual(len(node.keys), (tree.n + 1) // 2)
                leaves.append(node)
                leaf_depths.append(depth)
                return node.keys[0] if node.keys else None

            self.assertIsInstance(node, InnerNode)
            self.assertEqual(len(node.children), len(node.keys) + 1)
            min_children = 2 if depth == 0 else (tree.n + 2) // 2
            self.assertGreaterEqual(len(node.children), min_children)
            minima = [visit(child, depth + 1) for child in node.children]
            self.assertEqual(node.keys, minima[1:], "Incorrect separator keys")
            return minima[0]

        visit(tree.root, 0)
        self.assertEqual(len(set(leaf_depths)), 1, "Leaves are at different depths")
        entries = []
        for i, leaf in enumerate(leaves):
            successor = leaves[i + 1] if i + 1 < len(leaves) else None
            self.assertIs(leaf.next_leaf, successor, "Incorrect leaf link")
            entries.extend(zip(leaf.keys, leaf.values))
        self.assertEqual(entries, sorted(expected.items()))

    def test_insert_and_replace_in_full_leaf(self):
        tree = BPlusTree(n=3)
        for key in [7, 2, 4]:
            self.assertIsNone(tree.insert(key, ValueReference(10 + key)))
        self.assertEqual(tree.insert(4, ValueReference(50)), ValueReference(14))
        expected = {2: ValueReference(12), 4: ValueReference(50), 7: ValueReference(17)}
        self.assert_tree_contents(tree, expected)
        self.assertEqual(tree.get(4), ValueReference(50))

    def test_leaf_and_inner_splits(self):
        tree = BPlusTree(n=3)
        keys = [2, 7, 4, 3, 8, 1, 9, 10, 11, 12, 13, 14]
        expected = {}
        for record_id, key in enumerate(keys, start=1):
            value = ValueReference(record_id)
            self.assertIsNone(tree.insert(key, value))
            expected[key] = value
            self.assert_tree_contents(tree, expected)

        for key in keys:
            self.assertEqual(tree.get(key), expected[key])
        self.assertEqual(tree.get_range(7, 10), [expected[key] for key in [7, 8, 9, 10]])

    def test_insert_at_different_capacities(self):
        keys = [8, 6, 9, 4, 11, 0, 7, 5, 2, 1, 3, -1, 10, 6, 0]
        for n in [1, 2, 4, 5]:
            with self.subTest(n=n):
                tree = BPlusTree(n)
                expected = {}
                for record_id, key in enumerate(keys):
                    value = ValueReference(record_id)
                    self.assertEqual(tree.insert(key, value), expected.get(key))
                    expected[key] = value
                    self.assert_tree_contents(tree, expected)
