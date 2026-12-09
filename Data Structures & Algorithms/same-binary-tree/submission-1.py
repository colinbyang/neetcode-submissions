# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        def check(currp, currq):
            if currp is None and currq is None:
                return True
            if currp is None or currq is None:
                return False
            if currp.val != currq.val:
                return False
            return check(currp.left,currq.left) and check(currp.right,currq.right)
        
        return check(p, q)
