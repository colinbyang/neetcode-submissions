"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        if not head:
            return None
        curr = head
        og_to_copy = {}
        while curr:
            copy = Node(curr.val)
            og_to_copy[curr] = copy
            copy = copy.next
            curr = curr.next
        
        copy = og_to_copy.get(head)
        curr = head

        while curr:
            copy.random = og_to_copy.get(curr.random)
            copy.next = og_to_copy.get(curr.next)
            curr = curr.next
            copy = copy.next
        
        return og_to_copy.get(head)


        


