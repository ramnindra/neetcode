class Node:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.next = None
        self.prev = None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.count = 0
        self.nodes = {} # key, node mapping
        self.head = Node(0, 0)
        self.tail = Node(0, 0)

        self.head.next = self.tail
        self.tail.prev = self.head

    def add_to_head(self, node):
        if self.count == self.capacity:
            self.remove_node(self.tail.prev)
        next = self.head.next
        self.head.next = node
        node.prev = self.head
        node.next = next
        next.prev = node
        self.count += 1
        self.nodes[node.key] = node

    def remove_node(self, node):
        if node.key in self.nodes.keys():
            node.prev.next = node.next
            node.next.prev = node.prev
            self.nodes.pop(node.key)
            self.count -= 1
        
    def updateNode(self, node):
        # remove the node
        self.remove_node(node)
        # add to head
        self.add_to_head(node)
        return

    def get(self, key: int) -> int:
        if key in self.nodes.keys():
            #update the node position
            #return the Node value
            node = self.nodes[key]
            self.updateNode(node)
            return node.val
        return -1

    def put(self, key: int, value: int) -> None:
        node = None
        if key in self.nodes.keys():
            node = self.nodes[key]
            node.val = value
            self.updateNode(node)
        else:
            node = Node(key, value)

            self.add_to_head(node)

