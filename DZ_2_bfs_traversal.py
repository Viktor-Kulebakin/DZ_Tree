from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def bfs_travers(root):    
    if not root:
        return []    
    result = []
    queue = deque([root])  # Используем deque для эффективной работы с очередью
    
    while queue:        
        node = queue.popleft()  # Извлекаем узел из начала очереди       
        result.append(node.val)  # Добавляем значение узла в результат        
        if node.left:             # Добавляем дочерние узлы в очередь (слева направо)
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    
    return result


# Создаём дерево:
#       1
#      / \
#     2   3
#    / \
#   4   5

root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.left.left = TreeNode(4)
root.left.right = TreeNode(5)

# Выполняем обход в ширину
result = bfs_travers(root)
print("Результат BFS обхода:", result)
