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

    def sum_all(self):
        """Знаходить суму всіх значень у дереві (рекурсивно)."""
        return self._sum_all(self.root)

    def _sum_all(self, node):
        if node is None:
            return 0
        return node.key + self._sum_all(node.left) + self._sum_all(node.right)

    def sum_all_iterative(self):
        """Знаходить суму всіх значень у дереві (ітеративно, обхід у ширину)."""
        if self.root is None:
            return 0

        total = 0
        stack = [self.root]
        while stack:
            node = stack.pop()
            total += node.key
            if node.left:
                stack.append(node.left)
            if node.right:
                stack.append(node.right)
        return total


# Пeревірка
if __name__ == "__main__":
    tree = BST()
    values = [50, 30, 70, 20, 40, 60, 80, 10]
    for v in values:
        tree.insert(v)

    print("Сума всіх значень (рекурсивно):", tree.sum_all())  # 360
    print("Сума всіх значень (ітеративно):", tree.sum_all_iterative())  # 360
