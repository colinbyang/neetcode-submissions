# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        curr1, curr2 = l1, l2
        times = 1
        num1 = num2 = 0
        while curr1:
            val = curr1.val * times
            times *= 10
            num1 += val
            curr1 = curr1.next
        
        times = 1
        while curr2:
            val = curr2.val * times
            times *= 10
            num2 += val
            curr2 = curr2.next

        total = str(num1 + num2)

        dummy = reverse = ListNode()

        for i in range(len(total) - 1,-1,-1):
            reverse.next = ListNode(total[i])
            reverse = reverse.next

        return dummy.next

