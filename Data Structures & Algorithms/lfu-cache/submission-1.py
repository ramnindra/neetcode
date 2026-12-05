
class Node:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.freq = 1
        self.next = None
        self.prev = None


class DoublyLL:
    def __init__(self):
        self.head = Node(0, 0)
        self.tail = Node(0, 0)

        self.head.next = self.tail
        self.tail.prev = self.head

    def is_empty(self):
        return self.head.next == self.tail

    def remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def add_to_head(self, node):
        node.next = self.head.next
        node.prev = self.head

        self.head.next = node
        node.next.prev = node

    def remove_from_tail(self):
        prev = self.tail.prev

        if prev == self.head:
            return None

        self.remove(prev)
        return prev


class LFUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.freqMap = {}
        self.keyMap = {}
        self.minFreq = 0

    def updateNode(self, node):
        oldFreq = node.freq

        # Remove from old frequency list
        self.freqMap[oldFreq].remove(node)

        # Check whether old frequency list is empty
        if self.freqMap[oldFreq].is_empty():
            del self.freqMap[oldFreq]

            if oldFreq == self.minFreq:
                self.minFreq = oldFreq + 1

        # Increase node frequency
        node.freq += 1
        newFreq = node.freq

        # Create new frequency list if necessary
        if newFreq not in self.freqMap:
            self.freqMap[newFreq] = DoublyLL()

        # Add node to new frequency list
        self.freqMap[newFreq].add_to_head(node)

    def get(self, key: int) -> int:
        if key not in self.keyMap:
            return -1

        node = self.keyMap[key]
        self.updateNode(node)

        return node.val

    def put(self, key: int, value: int) -> None:
        if self.capacity == 0:
            return

        # Existing key
        if key in self.keyMap:
            node = self.keyMap[key]
            node.val = value
            self.updateNode(node)
            return

        # Cache is full
        if len(self.keyMap) == self.capacity:
            removed = self.freqMap[self.minFreq].remove_from_tail()
            del self.keyMap[removed.key]

            if self.freqMap[self.minFreq].is_empty():
                del self.freqMap[self.minFreq]

        # Create new node
        node = Node(key, value)
        self.keyMap[key] = node

        # Insert into frequency 1
        if 1 not in self.freqMap:
            self.freqMap[1] = DoublyLL()

        self.freqMap[1].add_to_head(node)
        self.minFreq = 1
