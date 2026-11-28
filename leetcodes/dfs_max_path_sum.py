class Node:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

root = Node(1)
root.left = Node(2)
root.right = Node(3)
root.left.left = Node(4)
root.left.right = Node(5)

#            1
#           / \
#          2   3
#         / \
#        4   5

def max_path_sum(root):
    res = [root.val] # = 1

    def dfs(node):
        if not node:
            return 0 
        
        left_max = max(dfs(node.left), 0)
        right_max = max(dfs(node.right), 0)

        res[0] = max(res[0], node.val + left_max + right_max)

        return res[0]


