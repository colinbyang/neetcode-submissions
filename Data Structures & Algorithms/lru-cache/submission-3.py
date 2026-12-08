class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.nodes = {} #key -> node

        self.head = Node()
        self.tail = Node()

        self.head.next = self.tail
        self.tail.prev = self.head

    def get(self, key: int) -> int:
        B = self.nodes.get(key, -1)
        if B == -1:
            return -1
        else:
            A = B.prev
            C = B.next
            A.next = C
            C.prev = A

            first = self.head.next
            self.head.next = B
            first.prev = B

            B.prev = self.head
            B.next = first

            return B.value[1]

    def put(self, key: int, value: int) -> None:
        if key in self.nodes:
            curr = self.nodes[key]
            curr.value = (key, value)
            self.get(key)
            return

        if len(self.nodes.keys()) >= self.capacity:
            A = self.tail.prev.prev
            B = self.tail.prev
            C = self.tail

            A.next = C
            C.prev = A

            self.nodes.pop(B.value[0])
        
        curr = Node((key,value), self.head.next, self.head)
        self.nodes[key] = curr
        first = self.head.next
        first.prev = curr
        self.head.next = curr

class Node:
    def __init__(self, value = (), next = None, prev = None):
        self.value = value
        self.next = next
        self.prev = prev