# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        que = deque([(p,q)])
        while que:
            currp, currq = que.popleft()
            if currp is None and currq is None:
                continue
            if currp is None or currq is None:
                return False
            if currp.val != currq.val:
                return False
            que.append((currp.left, currq.left))
            que.append((currp.right, currq.right))
        
        return True