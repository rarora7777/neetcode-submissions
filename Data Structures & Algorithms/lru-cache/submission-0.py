class Node:
    key: int
    value: int
    prev: Node | None
    next: Node | None

    def __init__(self, key: int, value: int, prev: Node | None = None, next: Node | None = None):
        self.key = key
        self.value = value
        self.prev = prev
        self.next = next
        if prev:
            prev.next = self
        if next:
            next.prev = self


class LRUCache:

    def __init__(self, capacity: int):
        self.cache: dict[int, Node] = {}
        self.capacity = capacity
        self.size = 0
        self.head = Node(-1, -1)
        self.tail = Node(-1, -1, self.head)
        # assert self.head.next == self.tail
        # assert self.tail.prev == self.head

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        
        node = self.cache[key]
        # Remove node from current location
        old_prev = node.prev
        old_next = node.next
        old_prev.next = old_next
        old_next.prev = old_prev

        # Insert at head
        node.prev = self.head
        node.next = self.head.next
        node.next.prev = node
        self.head.next = node

        return node.value

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.get(key)
            self.cache[key].value = value
            return
    
        node = Node(key, value, self.head, self.head.next)
        self.cache[key] = node
        # node = self.tail
        # print('List traveresed from tail')
        # while node:
        #     print(node.key, node.value)
        #     node = node.prev
        
        if len(self.cache) > self.capacity:
            removed_node = self.tail.prev
            self.tail.prev = removed_node.prev
            removed_node.prev.next = self.tail
            self.cache.pop(removed_node.key)


        

