from tree import InnerNode, LeafNode, Tree, ValueReference


class BPlusTree(Tree):
    def insert(self, key: int, value: ValueReference) -> ValueReference | None:
        """Insert the value and return the previous reference for this key, if any."""
        raise NotImplementedError
