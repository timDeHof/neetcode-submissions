class Node:
    def __init__(self, key):
        self.data = key
        self.next = None

class MyHashSet:

    def __init__(self):
        self.head = None

    def add(self, key: int) -> None:
        if self.contains(key):
            return
        new_node = Node(key)
        if not self.head:
            self.head = new_node
            return
        last_node = self.head
        while last_node.next:
            last_node = last_node.next
        last_node.next = new_node

    def remove(self, key: int) -> None:
        current = self.head
        if current and current.data == key:
            self.head = current.next
            current = None
            return
        prev = None
        while current and current.data != key:
            prev = current
            current = current.next
        if not current:
            return
        prev.next = current.next
        current = None

    def contains(self, key: int) -> bool:
        current = self.head
        while current:
            if current.data == key:
                return True
            current = current.next
        return False
        


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)