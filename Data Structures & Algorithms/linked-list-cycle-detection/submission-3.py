# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        if not head:
            return False
        p1, p2 = head, head.next
        while p2:
            if p1 == p2:
                return True
            p1 = p1.next
            if p2.next:
                p2 = p2.next.next
            else:
                return False
        
        return False
