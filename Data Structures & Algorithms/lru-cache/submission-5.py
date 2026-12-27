class Node:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.prev = self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.cap = capacity
        self.cache = {}
        self.left, self.right = Node(0, 0), Node(0, 0)
        self.left.next, self.right.prev = self.right, self.left

    def remove(self, Node):
        prv = Node.prev
        nxt = Node.next
        prv.next = nxt
        nxt.prev = prv

    def insert(self, Node):
        prv = self.right.prev
        Node.prev = prv
        Node.next = self.right
        prv.next = Node
        self.right.prev = Node

    def get(self, key: int) -> int:
        if key in self.cache:
            self.remove(self.cache[key])
            self.insert(self.cache[key])
            return self.cache[key].val
        return -1


    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key])
        
        self.cache[key] = Node(key, value)
        self.insert(self.cache[key])

        if len(self.cache) > self.cap:
            del self.cache[self.left.next.key]
            self.remove(self.left.next)
        
