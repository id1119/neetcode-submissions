class Node:
    def __init__(self, key, value):
        self.key = key
        self.val = value
        self.prev = self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        self.left = Node(0,0)
        self.right = Node(0,0)
        self.left.next = self.right
        self.right.prev = self.left

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        self.mru(key)
        return self.cache[key].val

    def put(self, key: int, value: int) -> None:
        if len(self.cache) == self.capacity and key not in self.cache:
            self.remove()
        self.insert(key,value)

    def remove(self):
        del self.cache[self.left.next.key]
        self.left.next = self.left.next.next
        self.left.next.prev = self.left
        

    def insert(self, key, value):
        if key not in self.cache:
            self.cache[key] = Node(key,value)
        else:
            self.cache[key].val = value
            self.cache[key].prev.next = self.cache[key].next
            self.cache[key].next.prev = self.cache[key].prev
        self.cache[key].prev = self.right.prev
        self.cache[key].next = self.right
        self.right.prev.next = self.cache[key]
        self.right.prev = self.cache[key]

    def mru(self,key):
        self.cache[key].prev.next = self.cache[key].next
        self.cache[key].next.prev = self.cache[key].prev
        self.insert(key, self.cache[key].val)
# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)