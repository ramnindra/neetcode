class Node:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.next = None
        self.prev = None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.head = Node(0, 0)
        self.tail = Node(0, 0)
        self.head.next = self.tail
        self.tail.prev = self.head
        self.keyNodes = {}
    
    def add_to_head(self, node):
        node.next = self.head.next
        self.head.next.prev = node
        self.head.next = node
        node.prev = self.head
        
    def remove_from_tail(self):
        if len(self.keyNodes) < 1:
            return
        node = self.tail.prev
        node.prev.next = self.tail
        self.tail.prev = node.prev
        self.keyNodes.pop(node.key)
        del node

    
    def updateNode(self, node):
        # remove it first
        node.prev.next = node.next
        node.next.prev = node.prev
        # add to the head
        self.add_to_head(node)

    def get(self, key: int) -> int:
        if key not in self.keyNodes.keys():
            return -1
        self.updateNode(self.keyNodes[key])
        return self.keyNodes[key].val
        
    def put(self, key: int, value: int) -> None:
        if key in self.keyNodes.keys():
            self.keyNodes[key].val = value
            self.updateNode(self.keyNodes[key])
        else:
            node = Node(key, value)
            self.add_to_head(node)
            self.keyNodes[key] = node
            if len(self.keyNodes) > self.capacity:
                self.remove_from_tail()
            




