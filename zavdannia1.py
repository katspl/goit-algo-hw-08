class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    def insert(self, key):
        self.root = self._insert(self.root, key)

    def _insert(self, node, key):
        if node is None:
            return Node(key)
        if key < node.key:
            node.left = self._insert(node.left, key)
        elif key > node.key:
            node.right = self._insert(node.right, key)
        return node

    def find_min(self):
        """Знаходить мінімальне значення у дереві."""
        if self.root is None:
            raise ValueError("Дерево порожнє")
        return self._find_min(self.root)

    def _find_min(self, node):
        # Мінімальний елемент завжди знаходиться в найлівішому вузлі
        current = node
        while current.left is not None:
            current = current.left
        return current.key


# Пeревірка
if __name__ == "__main__":
    tree = BST()
    values = [50, 30, 70, 20, 40, 60, 80, 10]
    for v in values:
        tree.insert(v)

    print("Мінімальне значення:", tree.find_min())  # 10
