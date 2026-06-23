class BinaryTree:
    class Node:
        def __init__(self, key):
            self.key = key
            self.left = None
            self.right = None

    def __init__(self):
        self.root = None

    def insert(self, key):
        if self.root is None:
            self.root = self.Node(key)
        else:
            self._insert_recursive(self.root, key)

    def _insert_recursive(self, node, key):
        if key < node.key:
            if node.left is None:
                node.left = self.Node(key)
            else:
                self._insert_recursive(node.left, key)
        elif key > node.key:
            if node.right is None:
                node.right = self.Node(key)
            else:
                self._insert_recursive(node.right, key)



class AVLTree(BinaryTree):
    class Node(BinaryTree.Node):
        def __init__(self, key):
            super().__init__(key)
            self.height = 1

    def get_height(self, node):
        if node is None:
            return 0
        return node.height

    def update_height(self, node):
        if node:
            node.height = max(
                self.get_height(node.left),
                self.get_height(node.right)
            ) + 1

    def get_balance(self, node):
        if node is None:
            return 0
        return self.get_height(node.left) - self.get_height(node.right)

    def left_rotate(self, z):
        y = z.right
        T2 = y.left
        y.left = z
        z.right = T2
        self.update_height(z)
        self.update_height(y)
        return y

    def right_rotate(self, z):
        y = z.left
        T3 = y.right
        y.right = z
        z.left = T3
        self.update_height(z)
        self.update_height(y)
        return y

    def rebalance(self, node):
        if node is None:
            return node
        self.update_height(node)
        balance = self.get_balance(node)
        # Левый-левый случай
        if balance > 1 and self.get_balance(node.left) >= 0:
            return self.right_rotate(node)
        # Левый-правый случай
        if balance > 1 and self.get_balance(node.left) < 0:
            node.left = self.left_rotate(node.left)
            return self.right_rotate(node)
        # Правый-правый случай
        if balance < -1 and self.get_balance(node.right) <= 0:
            return self.left_rotate(node)
        # Правый-левый случай
        if balance < -1 and self.get_balance(node.right) > 0:
            node.right = self.right_rotate(node.right)
            return self.left_rotate(node)
        return node

    def insert(self, key):
        self.root = self._insert_avl(self.root, key)

    def _insert_avl(self, node, key):
        if node is None:
            return self.Node(key)
        if key < node.key:
            node.left = self._insert_avl(node.left, key)
        elif key > node.key:
            node.right = self._insert_avl(node.right, key)
        else:
            return node  # Дубликат
        self.update_height(node)
        return self.rebalance(node)

# Тестирование
avl = AVLTree()
elements = [10, 20, 30, 40, 50, 25, 35]
for elem in elements:
    avl.insert(elem)
    print(f"Вставлен {elem}, высота корня: {avl.get_height(avl.root)}")


