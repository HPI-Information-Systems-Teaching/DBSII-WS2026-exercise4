from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ValueReference:
    record_id: int


class LeafNode:
    def __init__(self):
        self.keys: list[int] = []
        self.values: list[ValueReference] = []
        self.next_leaf: LeafNode | None = None


class InnerNode:
    def __init__(self):
        self.keys: list[int] = []
        self.children: list[LeafNode | InnerNode] = []

    def child_index(self, key: int) -> int:
        for index, separator in enumerate(self.keys):
            if key < separator:
                return index
        return len(self.keys)


class Tree:
    def __init__(self, n: int):
        if n < 1:
            raise ValueError("n must be positive")
        self.n = n
        self.root: LeafNode | InnerNode = LeafNode()

    def find_leaf(self, key: int) -> LeafNode:
        node = self.root
        while isinstance(node, InnerNode):
            node = node.children[node.child_index(key)]
        return node

    def get(self, key: int) -> ValueReference | None:
        leaf = self.find_leaf(key)
        for index, leaf_key in enumerate(leaf.keys):
            if leaf_key == key:
                return leaf.values[index]
        return None

    def get_range(self, lower: int, upper: int) -> list[ValueReference]:
        values = []
        if lower > upper:
            return values
        leaf = self.find_leaf(lower)
        while leaf is not None:
            for key, value in zip(leaf.keys, leaf.values):
                if key > upper:
                    return values
                if key >= lower:
                    values.append(value)
            leaf = leaf.next_leaf
        return values

    def __str__(self):
        lines = []

        def visit(node, indent):
            lines.append(indent + type(node).__name__ + " " + str(node.keys))
            if isinstance(node, InnerNode):
                for child in node.children:
                    visit(child, indent + "  ")

        visit(self.root, "")
        return "\n".join(lines)
