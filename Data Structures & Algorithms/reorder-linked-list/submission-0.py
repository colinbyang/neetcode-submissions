# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        array = []
        if not head:
            return None
        curr = head
        while curr:
            array.append(curr)
            curr = curr.next
        
        l, r = 0, len(array) - 1
        
        while l < r:
            array[l].next = array[r]
            l += 1
            array[r].next = array[l]
            r -= 1
            
        array[l].next = None
        