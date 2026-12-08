# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        sentinel = ListNode(0, head)
        before = sentinel
        dummy = head
        while dummy:
            curr = dummy
            for i in range(k):
                if not curr:
                    return sentinel.next
                
                curr = curr.next
            
            groupstart = dummy
            nex = curr

            while dummy != curr:
                dummynext = dummy.next
                dummy.next = nex
                nex = dummy
                dummy = dummynext
            
            before.next = nex
            before = groupstart
            
        return sentinel.next
            
            