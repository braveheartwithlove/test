
Code
Testcase
Test Result
Test Result
146. LRU Cache
Design a data structure that follows the constraints of a Least Recently Used (LRU) cache.

Implement the LRUCache class:

LRUCache(int capacity) Initialize the LRU cache with positive size capacity.
int get(int key) Return the value of the key if the key exists, otherwise return -1.
void put(int key, int value) Update the value of the key if the key exists. Otherwise, add the key-value pair to the cache. If the number of keys exceeds the capacity from this operation, evict the least recently used key.
The functions get and put must each run in O(1) average time complexity.


Example 1:

Input
["LRUCache", "put", "put", "get", "put", "get", "put", "get", "get", "get"]
[[2], [1, 1], [2, 2], [1], [3, 3], [2], [4, 4], [1], [3], [4]]
Output
[null, null, null, 1, null, -1, null, -1, 3, 4]

Explanation
LRUCache lRUCache = new LRUCache(2);
lRUCache.put(1, 1); // cache is {1=1}
lRUCache.put(2, 2); // cache is {1=1, 2=2}
lRUCache.get(1);    // return 1
lRUCache.put(3, 3); // LRU key was 2, evicts key 2, cache is {1=1, 3=3}
lRUCache.get(2);    // returns -1 (not found)
lRUCache.put(4, 4); // LRU key was 1, evicts key 1, cache is {4=4, 3=3}
lRUCache.get(1);    // return -1 (not found)
lRUCache.get(3);    // return 3
lRUCache.get(4);    // return 4

class DoublyNode:
    def __init__(self, val=-1, nextt=None, prev=None, key=-1):
        self.val = val
        self.next = nextt
        self.prev = prev
        self.key = key # need this for reverse lookup

class LRUCache:
    def __init__(self, capacity: int):
        # Initialize an empty doubly linked list
        self.fake_head = DoublyNode()
        self.fake_tail = DoublyNode()
        self.fake_head.next = self.fake_tail
        self.fake_tail.prev = self.fake_head

        self.map = {} # will map key -> DoublyNode, where DoublyNode stores the value
        self.capacity = capacity

    def get(self, key: int) -> int:
        if key not in self.map: return -1 # just return -1 if we don't have the key
        else:
            # otherwise, key is in the map.
            # Need to return key->value, and move the node to the front of the line

            node = self.map[key]

            # if it's already at the front, just return key->value
            if self.fake_head.next is node: return node.val
            else:
                # move to front
                left = node.prev
                right = node.next
                old_front = self.fake_head.next
                self.fake_head.next = node
                node.prev = self.fake_head
                node.next = old_front
                old_front.prev = node
                left.next = right
                right.prev = left

                return node.val # return key->value

    def put(self, key: int, value: int) -> None:
        if key not in self.map:
            # key isn't in the map.
            # Need to create a new node, and make it the front of the line
            new_node = DoublyNode(value, key=key)
            old_front = self.fake_head.next
            self.fake_head.next = new_node
            new_node.prev = self.fake_head
            new_node.next = old_front
            old_front.prev = new_node

            # add it to the map
            self.map[key] = new_node

            # and if we are past capacity, kick one out the end
            if len(self.map) == (self.capacity + 1):
                old_tail = self.fake_tail.prev
                self.fake_tail.prev = old_tail.prev
                old_tail.prev.next = self.fake_tail

                # make sure to remove it from the map. Automatically fixes capacity issue.
                del self.map[old_tail.key]

        else:
            # the key is in the map.
            # we need to update the node's value, and ensure it's at the front of the line
            node = self.map[key]
            node.val = value

            # do nothing if it's already at the front
            if self.fake_head.next is node: return
            else:
                # otherwhise, we need to move it to the front
                left = node.prev
                right = node.next
                old_front = self.fake_head.next
                self.fake_head.next = node
                node.prev = self.fake_head
                node.next = old_front
                old_front.prev = node
                left.next = right
                right.prev = left

# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)


# Another solution that's a bit cleaner:
class DoublyNode:
    def __init__(self, key: int = -1, val: int = -1):
        self.key = key  # Needed for O(1) deletion from self.cache on eviction
        self.val = val
        self.prev = None
        self.next = None


class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache: dict[int, DoublyNode] = {}

        # Dummy sentinel nodes to eliminate edge-case null checks
        self.head = DoublyNode()
        self.tail = DoublyNode()
        self.head.next = self.tail
        self.tail.prev = self.head

    # --- Doubly Linked List Helpers ---

    def _remove(self, node: DoublyNode) -> None:
        """Unlink an existing node from the list."""
        prev_node, next_node = node.prev, node.next
        prev_node.next = next_node
        next_node.prev = prev_node

    def _add_to_front(self, node: DoublyNode) -> None:
        """Insert a node right after head (most recently used)."""
        first_node = self.head.next
        node.prev = self.head
        node.next = first_node
        self.head.next = node
        first_node.prev = node

    def _move_to_front(self, node: DoublyNode) -> None:
        """Promote an existing node to most recently used."""
        if self.head.next is node:
            return
        self._remove(node)
        self._add_to_front(node)

    def _evict_lru(self) -> None:
        """Remove the least recently used node (right before tail)."""
        lru_node = self.tail.prev
        self._remove(lru_node)
        del self.cache[lru_node.key]

    # --- Public API ---

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1

        node = self.cache[key]
        self._move_to_front(node)
        return node.val

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            node = self.cache[key]
            node.val = value
            self._move_to_front(node)
            return

        new_node = DoublyNode(key, value)
        self.cache[key] = new_node
        self._add_to_front(new_node)

        if len(self.cache) > self.capacity:
            self._evict_lru()
