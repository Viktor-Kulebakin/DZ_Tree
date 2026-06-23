

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def preorder_travers(root):
    result = []
    
    def dfs(node):
        if node is not None:
            result.append(node.val)  # Посещаем корень
            dfs(node.left)         # Обходим левое поддерево
            dfs(node.right)        # Обходим правое поддерево
    
    dfs(root)
    return result

def inorder_travers(root):
    result = []
    
    def dfs(node):
        if node is not None:
            dfs(node.left)          # Обходим левое поддерево
            result.append(node.val)  # Посещаем корень
            dfs(node.right)         # Обходим правое поддерево
    
    dfs(root)
    return result

def postorder_travers(root):
    result = []
    
    def dfs(node):
        if node is not None:
            dfs(node.left)          # Обходим левое поддерево
            dfs(node.right)         # Обходим правое поддерево
            result.append(node.val)  # Посещаем корень
    
    dfs(root)
    return result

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

# Выполняем все три обхода
print("Preorder:", preorder_travers(root))  
print("Inorder:", inorder_travers(root))     
print("Postorder:", postorder_travers(root))