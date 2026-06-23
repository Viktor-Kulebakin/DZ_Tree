class Node:    
    def __init__(self, value):
        self.value = value        
        self.left = None       
        self.right = None

class BinaryTree:   
    def __init__(self):        
        self.root = None

    def insert(self, value):        
        if self.root is None:
            self.root = Node(value)
        else:
            self._insert_recursive(self.root, value)

    def _insert_recursive(self, current_node, value):        
        if value < current_node.value:
            # Идем влево
            if current_node.left is None:
                current_node.left = Node(value)
            else:
                self._insert_recursive(current_node.left, value)
        else:            
            if current_node.right is None:
                current_node.right = Node(value)
            else:
                self._insert_recursive(current_node.right, value)

    def search(self, value):       
        return self._search_recursive(self.root, value)

    def _search_recursive(self, current_node, value):       
        if current_node is None:            
            return False
        if value == current_node.value:           
            return True
        elif value < current_node.value:            
            return self._search_recursive(current_node.left, value)
        else:            
            return self._search_recursive(current_node.right, value)

tree = BinaryTree()

# Заполняем дерево данными
data_to_insert = [10, 5, 15, 3, 7, 20,30,21]
for num in data_to_insert:
    tree.insert(num)

# Проверяем работу поиска
print(tree.search(7))   # Выведет: True (значение есть в дереве)
print(tree.search(4))   # Выведет: False (значения нет в дереве)

