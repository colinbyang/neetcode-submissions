# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def dfs(node, upperBound, lowerBound):
            if not node:
                return True
            if node.val >= upperBound or node.val <= lowerBound:
                return False
            return dfs(node.left, node.val, lowerBound) and dfs(node.right, upperBound, node.val) 
        return dfs(root, float('inf'), -float('inf'))          
