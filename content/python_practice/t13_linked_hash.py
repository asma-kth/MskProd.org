"""Practice 13: linked lists and hash tables."""
from . import Ex, PTopic

NODE = '''class Node:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next
'''

HASH = '''def hash_code(key, size):
    total = 0
    for char in key:
        total += ord(char)
    return total % size
'''

# Helpers for the checks: make a linked list from a Python list, and read one back.
MAKE = ("def _make(values):\\n    head = None\\n    for v in reversed(values):\\n        head = Node(v, head)\\n"
        "    return head\\n")
VALS = ("def _vals(n):\\n    out = []\\n    while n is not None:\\n        out.append(n.data)\\n        n = n.next\\n"
        "    return out\\n")
BOTH = MAKE + VALS

EXERCISES = [
    Ex("Follow the pointers", "warm",
       """A linked list is a chain of nodes. Each `Node` holds some `data` and `next`, the node after it, which is `None` at the end. The list is reached through its first node, the head.

Write `to_list(head)`, which follows the pointers from the head and returns a Python list of the data in order.

```
>>> to_list(Node("a", Node("b", Node("c"))))
['a', 'b', 'c']
```""",
       NODE + '''

def to_list(head):
    pass
''',
       NODE + '''

def to_list(head):
    values = []
    node = head
    while node is not None:
        values.append(node.data)
        node = node.next
    return values
''',
       [("Three nodes give ['a', 'b', 'c']", 'test("result = to_list(Node(\'a\', Node(\'b\', Node(\'c\'))))") == ["a", "b", "c"]'),
        ("One node gives a list of one item", 'test("result = to_list(Node(42))") == [42]'),
        ("An empty linked list, None, gives []", 'call("to_list", None) == []')],
       hints=["Start with `node = head`, then step along with `node = node.next`.",
              "Stop when `node` is `None`: you have gone past the last node."],
       explain="There is no index into a linked list: to reach the tenth item you must follow nine pointers. That is the price of being able to add and remove nodes anywhere cheaply."),

    Ex("Length and search", "warm",
       """Write two functions that walk along a linked list:

- `length(head)` returns how many nodes there are
- `contains(head, value)` returns `True` if any node holds value

An empty list, `None`, has length 0 and contains nothing.""",
       NODE + '''

def length(head):
    pass


def contains(head, value):
    pass
''',
       NODE + '''

def length(head):
    count = 0
    node = head
    while node is not None:
        count += 1
        node = node.next
    return count


def contains(head, value):
    node = head
    while node is not None:
        if node.data == value:
            return True
        node = node.next
    return False
''',
       [("A list of three nodes has length 3; an empty list 0", 'test("' + MAKE + 'result = (length(_make([4, 8, 15])), length(None))") == (3, 0)'),
        ("Finds values at the start, middle and end", 'test("' + MAKE + 'h = _make([4, 8, 15])\\nresult = (contains(h, 4), contains(h, 8), contains(h, 15))") == (True, True, True)'),
        ("Gives False for missing values and the empty list", 'test("' + MAKE + 'result = (contains(_make([4, 8, 15]), 16), contains(None, 4))") == (False, False)')],
       hints=["Both functions use the same loop: `while node is not None:` ... `node = node.next`.",
              "In `contains`, return `True` the moment you find the value."],
       explain="Searching a linked list is always a linear search, even when it is sorted, because you cannot jump to the middle."),

    Ex("A hash function", "warm",
       """A hash table stores each key in a slot worked out from the key itself by a hash function. Write `hash_code(key, size)`, which adds up the character codes of the key, using `ord`, and returns the remainder when the total is divided by size: a slot number from 0 to size minus 1.

```
>>> hash_code("cat", 10)
2
```

c, a and t have codes 99, 97 and 116, which add up to 312.""",
       '''def hash_code(key, size):
    total = 0
''',
       HASH,
       [("hash_code(\"cat\", 10) is 2", 'call("hash_code", "cat", 10) == 2'),
        ("Every slot number is from 0 to size minus 1", 'all(0 <= call("hash_code", w, 7) < 7 for w in ["apple", "kiwi", "z", "banana", "fig"])'),
        ("An empty key goes in slot 0, and \"act\" collides with \"cat\"", 'call("hash_code", "", 5) == 0 and call("hash_code", "act", 10) == call("hash_code", "cat", 10)'),
        ("Does its own hashing", 'not uses(r"\\bhash\\s*\\(")')],
       hints=["`ord(\"c\")` is 99. Add up `ord(char)` for every character.",
              "`total % size` is the remainder, always from 0 to size minus 1."],
       explain="This hash is quick but weak: any rearrangement of the same letters lands in the same slot. Real hash functions mix in each character's position too."),

    Ex("Add to the front and the back", "core",
       """Write two functions that add a new node holding data and return the head of the changed list:

- `push_front(head, data)` puts the new node first, so it becomes the head
- `append(head, data)` walks to the last node and links the new node after it; if the list is empty, the new node is the head""",
       NODE + '''

def push_front(head, data):
    pass


def append(head, data):
    pass
''',
       NODE + '''

def push_front(head, data):
    return Node(data, head)


def append(head, data):
    new = Node(data)
    if head is None:
        return new
    node = head
    while node.next is not None:
        node = node.next
    node.next = new
    return head
''',
       [("push_front puts the new node first", 'test("' + BOTH + 'result = _vals(push_front(_make([2, 3]), 1))") == [1, 2, 3]'),
        ("push_front onto an empty list makes one node", 'test("' + VALS + 'result = _vals(push_front(None, 7))") == [7]'),
        ("append adds to the end and keeps the same head", 'test("' + BOTH + 'h = _make([1, 2])\\nr = append(h, 3)\\nresult = (r is h, _vals(r))") == (True, [1, 2, 3])'),
        ("append to an empty list makes one node", 'test("' + VALS + 'result = _vals(append(None, 7))") == [7]')],
       hints=["`push_front` is one line: a new node whose `next` is the old head.",
              "In `append`, stop on the last node, the one whose `next` is `None`, then set its `next`."],
       wrong=[NODE + '''

def push_front(head, data):
    return Node(data, head)


def append(head, data):
    new = Node(data)
    node = head
    while node.next is not None:
        node = node.next
    node.next = new
    return head
'''],
       explain="Adding at the front takes one step however long the list is. Adding at the end means walking the whole list, unless you also keep a pointer to the tail."),

    Ex("Remove a value", "core",
       """Write `remove(head, value)`, which unlinks the first node holding value and returns the head of the changed list. If the first node is the one to remove, the head changes; if value is not there, nothing changes.

To unlink a node, change the `next` of the node before it to skip over it.""",
       NODE + '''

def remove(head, value):
    pass
''',
       NODE + '''

def remove(head, value):
    if head is None:
        return None
    if head.data == value:
        return head.next
    node = head
    while node.next is not None:
        if node.next.data == value:
            node.next = node.next.next
            return head
        node = node.next
    return head
''',
       [("Removes from the middle and from the end", 'test("' + BOTH + 'result = (_vals(remove(_make([1, 2, 3]), 2)), _vals(remove(_make([1, 2, 3]), 3)))") == ([1, 3], [1, 2])'),
        ("Removes the head", 'test("' + BOTH + 'result = _vals(remove(_make([1, 2, 3]), 1))") == [2, 3]'),
        ("Removes only the first copy", 'test("' + BOTH + 'result = _vals(remove(_make([1, 2, 1]), 1))") == [2, 1]'),
        ("A missing value or an empty list changes nothing", 'test("' + BOTH + 'result = (_vals(remove(_make([1, 2]), 5)), remove(None, 5))") == ([1, 2], None)')],
       hints=["Deal with the head first: if it holds value, return `head.next`.",
              "Otherwise look one node ahead: `if node.next.data == value: node.next = node.next.next`."],
       wrong=[NODE + '''

def remove(head, value):
    node = head
    while node is not None and node.next is not None:
        if node.next.data == value:
            node.next = node.next.next
            return head
        node = node.next
    return head
'''],
       explain="The head has no node before it, so it needs its own case. Unlinking never moves any other data, which is why linked lists are good for frequent changes."),

    Ex("Insert in order", "core",
       """Write `insert_sorted(head, data)` for a linked list kept in ascending order. It links a new node holding data into the right place, so the list stays sorted, and returns the head.

```
>>> to_list(insert_sorted(make([1, 3, 7]), 5))
[1, 3, 5, 7]
```""",
       NODE + '''

def insert_sorted(head, data):
    pass
''',
       NODE + '''

def insert_sorted(head, data):
    new = Node(data)
    if head is None or data < head.data:
        new.next = head
        return new
    node = head
    while node.next is not None and node.next.data < data:
        node = node.next
    new.next = node.next
    node.next = new
    return head
''',
       [("Inserts into the middle", 'test("' + BOTH + 'result = _vals(insert_sorted(_make([1, 3, 7]), 5))") == [1, 3, 5, 7]'),
        ("Inserts at the front, changing the head", 'test("' + BOTH + 'result = _vals(insert_sorted(_make([4, 6]), 2))") == [2, 4, 6]'),
        ("Inserts at the end", 'test("' + BOTH + 'result = _vals(insert_sorted(_make([4, 6]), 9))") == [4, 6, 9]'),
        ("Builds a sorted list from nothing", 'test("' + VALS + 'h = None\\nfor v in [5, 1, 4, 1, 9]:\\n    h = insert_sorted(h, v)\\nresult = _vals(h)") == [1, 1, 4, 5, 9]')],
       hints=["If the list is empty or data is smaller than the head, the new node becomes the head.",
              "Otherwise walk while the next node's data is smaller, then link the new node in: set `new.next` first, then `node.next`."],
       wrong=[NODE + '''

def insert_sorted(head, data):
    new = Node(data)
    if head is None:
        return new
    node = head
    while node.next is not None and node.next.data < data:
        node = node.next
    new.next = node.next
    node.next = new
    return head
'''],
       explain="The order of the last two steps matters: setting `node.next` first would lose the rest of the list."),

    Ex("Reverse a linked list", "core",
       """Write `reverse(head)`, which reverses a linked list by turning every `next` pointer round, and returns the new head. Do not make any new nodes: reuse the ones you are given.

Walk along with three variables: `previous`, `current` and the node after current, which you must save before you change `current.next`.""",
       NODE + '''

def reverse(head):
    previous = None
    current = head
''',
       NODE + '''

def reverse(head):
    previous = None
    current = head
    while current is not None:
        following = current.next
        current.next = previous
        previous = current
        current = following
    return previous
''',
       [("Reverses 1, 2, 3, 4", 'test("' + BOTH + 'result = _vals(reverse(_make([1, 2, 3, 4])))") == [4, 3, 2, 1]'),
        ("Reuses the same nodes", 'test("' + MAKE + 'h = _make([1, 2, 3])\\nnodes = [h, h.next, h.next.next]\\nr = reverse(h)\\nresult = (r is nodes[2], r.next is nodes[1], r.next.next is nodes[0], nodes[0].next)") == (True, True, True, None)'),
        ("Copes with one node and with an empty list", 'test("one = Node(1)\\nresult = (reverse(one) is one, one.next, reverse(None))") == (True, None, None)')],
       hints=["Inside the loop: save `current.next`, point `current.next` back at `previous`, then move both along.",
              "When `current` reaches `None`, `previous` is the last node, which is the new head."],
       wrong=[NODE + '''

def reverse(head):
    new_head = None
    node = head
    while node is not None:
        new_head = Node(node.data, new_head)
        node = node.next
    return new_head
'''],
       explain="Making new nodes would give the right values but use twice the memory. Turning the pointers round reverses the list in place, in one pass."),

    Ex("Hash table with linear probing", "challenge",
       """Write a class `HashTable` that stores keys and values in two lists of fixed size. Use the `hash_code` function in the starter to find each key's home slot. If that slot holds a different key, try the next slot, and the next, wrapping round to slot 0 after the last. This is linear probing.

- `put(key, value)` stores the pair, or updates the value if the key is already there, and returns `True`; it returns `False` if the table is full
- `get(key)` returns the value, or `None` if the key is not in the table""",
       HASH + '''

class HashTable:
    def __init__(self, size):
        self.size = size
        self.keys = [None] * size
        self.values = [None] * size
''',
       HASH + '''

class HashTable:
    def __init__(self, size):
        self.size = size
        self.keys = [None] * size
        self.values = [None] * size

    def put(self, key, value):
        index = hash_code(key, self.size)
        for step in range(self.size):
            if self.keys[index] is None or self.keys[index] == key:
                self.keys[index] = key
                self.values[index] = value
                return True
            index = (index + 1) % self.size
        return False

    def get(self, key):
        index = hash_code(key, self.size)
        for step in range(self.size):
            if self.keys[index] is None:
                return None
            if self.keys[index] == key:
                return self.values[index]
            index = (index + 1) % self.size
        return None
''',
       [("Stores and finds values", 'test("t = HashTable(10)\\nt.put(\'dog\', 4)\\nt.put(\'cat\', 9)\\nresult = (t.get(\'dog\'), t.get(\'cat\'), t.get(\'cow\'))") == (4, 9, None)'),
        ("Putting a key again updates it", 'test("t = HashTable(10)\\nt.put(\'cat\', 1)\\nt.put(\'cat\', 2)\\nresult = (t.get(\'cat\'), t.keys.count(\'cat\'))") == (2, 1)'),
        ("A collision moves to the next slot", 'test("t = HashTable(10)\\nt.put(\'cat\', 1)\\nt.put(\'act\', 2)\\nresult = (t.keys[2], t.keys[3], t.get(\'cat\'), t.get(\'act\'))") == ("cat", "act", 1, 2)'),
        ("Probing wraps round from the last slot to slot 0", 'test("t = HashTable(10)\\nt.put(\'c\', 1)\\nt.put(\'m\', 2)\\nresult = (t.keys[9], t.keys[0], t.get(\'m\'))") == ("c", "m", 2)'),
        ("A full table refuses a new key, and a missing key is still None", 'test("t = HashTable(2)\\nresult = (t.put(\'a\', 1), t.put(\'b\', 2), t.put(\'c\', 3), t.get(\'c\'), t.get(\'a\'))") == (True, True, False, None, 1)')],
       hints=["Move to the next slot with `index = (index + 1) % self.size`.",
              "Try at most `self.size` slots, so a full table cannot make the loop go on for ever."],
       wrong=[HASH + '''

class HashTable:
    def __init__(self, size):
        self.size = size
        self.keys = [None] * size
        self.values = [None] * size

    def put(self, key, value):
        index = hash_code(key, self.size)
        self.keys[index] = key
        self.values[index] = value
        return True

    def get(self, key):
        index = hash_code(key, self.size)
        if self.keys[index] == key:
            return self.values[index]
        return None
'''],
       explain="Without probing, `act` would overwrite `cat`. `get` can stop at an empty slot, because `put` would have used the first empty slot it found."),

    Ex("Hash table with chaining", "challenge",
       """Another way to handle collisions is chaining: every slot holds a list, called a bucket, and all the keys that hash to that slot share it. Write a class `ChainedTable` whose buckets hold `[key, value]` pairs, with these methods:

- `put(key, value)` adds the pair to its bucket, or updates the value if the key is already there
- `get(key)` returns the value, or `None` if the key is missing
- `remove(key)` removes the pair and returns `True`, or returns `False` if the key is missing
- `count()` returns how many keys are stored""",
       HASH + '''

class ChainedTable:
    def __init__(self, size):
        self.size = size
        self.buckets = []
        for i in range(size):
            self.buckets.append([])
''',
       HASH + '''

class ChainedTable:
    def __init__(self, size):
        self.size = size
        self.buckets = []
        for i in range(size):
            self.buckets.append([])

    def put(self, key, value):
        bucket = self.buckets[hash_code(key, self.size)]
        for pair in bucket:
            if pair[0] == key:
                pair[1] = value
                return
        bucket.append([key, value])

    def get(self, key):
        for pair in self.buckets[hash_code(key, self.size)]:
            if pair[0] == key:
                return pair[1]
        return None

    def remove(self, key):
        bucket = self.buckets[hash_code(key, self.size)]
        for pair in bucket:
            if pair[0] == key:
                bucket.remove(pair)
                return True
        return False

    def count(self):
        total = 0
        for bucket in self.buckets:
            total += len(bucket)
        return total
''',
       [("Stores and finds values; a missing key gives None", 'test("t = ChainedTable(10)\\nt.put(\'dog\', 4)\\nt.put(\'cat\', 9)\\nresult = (t.get(\'dog\'), t.get(\'cat\'), t.get(\'cow\'), t.count())") == (4, 9, None, 2)'),
        ("Putting a key again updates it", 'test("t = ChainedTable(10)\\nt.put(\'cat\', 1)\\nt.put(\'cat\', 2)\\nresult = (t.get(\'cat\'), t.count())") == (2, 1)'),
        ("Colliding keys share a bucket", 'test("t = ChainedTable(10)\\nt.put(\'cat\', 1)\\nt.put(\'act\', 2)\\nresult = (len(t.buckets[2]), t.get(\'cat\'), t.get(\'act\'))") == (2, 1, 2)'),
        ("remove takes a key out and reports whether it was there", 'test("t = ChainedTable(10)\\nt.put(\'cat\', 1)\\nt.put(\'act\', 2)\\nresult = (t.remove(\'cat\'), t.get(\'cat\'), t.get(\'act\'), t.remove(\'cat\'), t.count())") == (True, None, 2, False, 1)')],
       hints=["Find the bucket with `self.buckets[hash_code(key, self.size)]`, then loop through its pairs.",
              "Store each pair as a list, `[key, value]`, so `pair[1] = value` can update it."],
       wrong=[HASH + '''

class ChainedTable:
    def __init__(self, size):
        self.size = size
        self.buckets = []
        for i in range(size):
            self.buckets.append([])

    def put(self, key, value):
        self.buckets[hash_code(key, self.size)].append([key, value])

    def get(self, key):
        for pair in self.buckets[hash_code(key, self.size)]:
            if pair[0] == key:
                return pair[1]
        return None

    def remove(self, key):
        bucket = self.buckets[hash_code(key, self.size)]
        for pair in bucket:
            if pair[0] == key:
                bucket.remove(pair)
                return True
        return False

    def count(self):
        total = 0
        for bucket in self.buckets:
            total += len(bucket)
        return total
'''],
       explain="A chained table never fills up, but long buckets are slow to search. When the number of keys per slot, the load factor, gets too high, real tables grow and rehash every key."),

    Ex("Detect a loop", "challenge",
       """A broken linked list can loop: the last node points back to an earlier one, so following the pointers never reaches `None`. Write `has_loop(head)`, which returns `True` if the list loops.

Do not store the nodes you have visited. Use two pointers instead: a slow one that moves one node at a time and a fast one that moves two. If there is a loop, the fast pointer goes round it and catches the slow one; if not, it reaches the end.""",
       NODE + '''

def has_loop(head):
    slow = head
    fast = head
''',
       NODE + '''

def has_loop(head):
    slow = head
    fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False
''',
       [("Ordinary lists, short and long, have no loop", 'test("' + MAKE + 'result = (has_loop(None), has_loop(Node(1)), has_loop(_make([1, 2])), has_loop(_make(list(range(9)))))") == (False, False, False, False)'),
        ("A loop back to the head is found", 'test("a = Node(1)\\nb = Node(2, Node(3, a))\\na.next = b\\nresult = has_loop(a)") is True'),
        ("A loop further along is found", 'test("' + MAKE + 'h = _make([1, 2, 3, 4, 5])\\nh.next.next.next.next.next = h.next.next\\nresult = has_loop(h)") is True'),
        ("A node pointing at itself is found", 'test("a = Node(1)\\na.next = a\\nresult = has_loop(a)") is True'),
        ("Uses two pointers, without storing visited nodes", 'not uses(r"\\bset\\s*\\(", r"\\{", r"\\[", r"\\bid\\s*\\(")')],
       hints=["Loop while `fast` and `fast.next` are both not `None`; move `slow` one step and `fast` two.",
              "Compare the nodes themselves with `is`: if `slow is fast`, there is a loop."],
       wrong=[NODE + '''

def has_loop(head):
    seen = set()
    node = head
    while node is not None:
        if node in seen:
            return True
        seen.add(node)
        node = node.next
    return False
'''],
       explain="Remembering every node works, but needs memory for the whole list. The tortoise and hare method, invented by Robert Floyd, needs just two variables however long the list is."),
]

DNODE = '''class DNode:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None
'''

DLIST = DNODE + '''

class DoublyLinked:
    def __init__(self):
        self.head = None
        self.tail = None

    def forwards(self):
        out = []
        node = self.head
        while node is not None:
            out.append(node.data)
            node = node.next
        return out

    def backwards(self):
        out = []
        node = self.tail
        while node is not None:
            out.append(node.data)
            node = node.prev
        return out
'''

PROBE = HASH + '''
DELETED = "<deleted>"


class HashTable:
    def __init__(self, size):
        self.size = size
        self.keys = [None] * size
        self.values = [None] * size
'''

PROBE_GET = '''
    def get(self, key):
        index = hash_code(key, self.size)
        for step in range(self.size):
            if self.keys[index] is None:
                return None
            if self.keys[index] == key:
                return self.values[index]
            index = (index + 1) % self.size
        return None
'''

PROBE_PUT = '''
    def put(self, key, value):
        index = hash_code(key, self.size)
        for step in range(self.size):
            if self.keys[index] is None or self.keys[index] == key:
                self.keys[index] = key
                self.values[index] = value
                return True
            index = (index + 1) % self.size
        return False
'''

GROW = HASH + '''

class GrowingTable:
    def __init__(self):
        self.size = 4
        self.count = 0
        self.buckets = [[] for i in range(self.size)]

    def get(self, key):
        for pair in self.buckets[hash_code(key, self.size)]:
            if pair[0] == key:
                return pair[1]
        return None
'''

EXERCISES += [
    Ex("The middle node", "core",
       """Write `middle(head)`, which returns the data in the middle node of a linked list. With an even number of nodes there are two middle ones: return the second. Return `None` for an empty list.

Try two pointers: a slow one that moves one node at a time and a fast one that moves two. When the fast one reaches the end, the slow one is in the middle.

```
>>> middle(Node(1, Node(2, Node(3, Node(4)))))
3
```""",
       NODE + '''

def middle(head):
    pass
''',
       NODE + '''

def middle(head):
    if head is None:
        return None
    slow = head
    fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
    return slow.data
''',
       [("Five nodes: the third", '''test("''' + MAKE + '''result = middle(_make([1, 2, 3, 4, 5]))") == 3'''),
        ("Four nodes: the second of the two middle ones", '''test("''' + MAKE + '''result = middle(_make([1, 2, 3, 4]))") == 3'''),
        ("One node is its own middle", '''test("''' + MAKE + '''result = middle(_make([7]))") == 7'''),
        ("An empty list gives None", 'call("middle", None) is None')],
       hints=["Move `slow = slow.next` and `fast = fast.next.next` together, while `fast` and `fast.next` are both not `None`.",
              "Or count the nodes first, then walk half way."],
       wrong=[NODE + '''

def middle(head):
    if head is None:
        return None
    slow = head
    fast = head
    while fast.next is not None and fast.next.next is not None:
        slow = slow.next
        fast = fast.next.next
    return slow.data
'''],
       explain="The fast pointer covers the list twice as quickly, so it reaches the end when the slow one is half way. Merge sort on a linked list uses this to find where to split."),

    Ex("Counting from the end", "core",
       """Write `from_end(head, n)`, which returns the data in the node n places from the end: `n = 1` is the last node, `n = 2` the one before it. Return `None` if the list has fewer than n nodes.

```
>>> from_end(Node("a", Node("b", Node("c"))), 1)
'c'
```""",
       NODE + '''

def from_end(head, n):
    pass
''',
       NODE + '''

def from_end(head, n):
    lead = head
    for i in range(n):
        if lead is None:
            return None
        lead = lead.next
    trail = head
    while lead is not None:
        lead = lead.next
        trail = trail.next
    return trail.data
''',
       [("1 from the end is the last node", '''test("''' + MAKE + '''result = from_end(_make(['a', 'b', 'c', 'd', 'e']), 1)") == "e"'''),
        ("2 from the end, and 5 from the end of five nodes", '''test("''' + MAKE + '''h = _make(['a', 'b', 'c', 'd', 'e'])\\nresult = (from_end(h, 2), from_end(h, 5))") == ("d", "a")'''),
        ("Too far back gives None", '''test("''' + MAKE + '''result = (from_end(_make(['a', 'b']), 3), from_end(None, 1))") == (None, None)'''),
        ("The list is not changed", '''test("''' + BOTH + '''h = _make([1, 2, 3])\\nfrom_end(h, 2)\\nresult = _vals(h)") == [1, 2, 3]''')],
       hints=["Count the nodes first; the node you want is then `count - n` steps from the head.",
              "Or move one pointer n nodes ahead, then move both together until the leading one falls off the end."],
       wrong=[NODE + '''

def from_end(head, n):
    values = []
    node = head
    while node is not None:
        values.append(node.data)
        node = node.next
    if n > len(values):
        return None
    return values[len(values) - n - 1]
'''],
       explain="The two pointer method finds the node in one walk, which matters when a list is so long that walking it twice is slow."),

    Ex("Remove repeats from a sorted list", "core",
       """In a sorted linked list, repeated values sit next to each other. Write `dedupe(head)`, which unlinks every node holding the same data as the node before it, so each value appears once, and returns the head. Change the links; do not build a new list.

For example, 1 → 1 → 2 → 3 → 3 → 3 becomes 1 → 2 → 3.""",
       NODE + '''

def dedupe(head):
    pass
''',
       NODE + '''

def dedupe(head):
    node = head
    while node is not None and node.next is not None:
        if node.next.data == node.data:
            node.next = node.next.next
        else:
            node = node.next
    return head
''',
       [("1 1 2 3 3 3 becomes 1 2 3", '''test("''' + BOTH + '''result = _vals(dedupe(_make([1, 1, 2, 3, 3, 3])))") == [1, 2, 3]'''),
        ("Three or more repeats in a row all go", '''test("''' + BOTH + '''result = (_vals(dedupe(_make([5, 5, 5, 5]))), _vals(dedupe(_make([3, 3, 3, 4]))))") == ([5], [3, 4])'''),
        ("Keeps the same nodes, relinked", '''test("''' + BOTH + '''h = _make([1, 1, 2])\\ntwo = h.next.next\\nr = dedupe(h)\\nresult = (r is h, h.next is two)") == (True, True)'''),
        ("No repeats or no nodes: nothing changes", '''test("''' + BOTH + '''result = (_vals(dedupe(_make([1, 2, 3]))), dedupe(None))") == ([1, 2, 3], None)''')],
       hints=["Compare each node with the one after it: if they match, skip the next one with `node.next = node.next.next`.",
              "Only move on when nothing was removed, in case the new next node is a repeat too."],
       wrong=[NODE + '''

def dedupe(head):
    node = head
    while node is not None and node.next is not None:
        if node.next.data == node.data:
            node.next = node.next.next
        node = node.next
    return head
'''],
       explain="Moving on straight after a removal misses the third of three repeats. Because the list is sorted, one walk is enough; an unsorted list would need a set of the values already seen."),

    Ex("Insert at a position", "core",
       """Write `insert_at(head, index, data)`, which links a new node into the list so that it ends up at position index, where 0 is the front, and returns the head. If index is past the end, add the node at the end.

For example, inserting x at position 2 of a → b → c gives a → b → x → c.""",
       NODE + '''

def insert_at(head, index, data):
    pass
''',
       NODE + '''

def insert_at(head, index, data):
    if index == 0 or head is None:
        return Node(data, head)
    node = head
    position = 0
    while position < index - 1 and node.next is not None:
        node = node.next
        position += 1
    node.next = Node(data, node.next)
    return head
''',
       [("Position 2 of a b c gives a b x c", '''test("''' + BOTH + '''result = _vals(insert_at(_make(['a', 'b', 'c']), 2, 'x'))") == ["a", "b", "x", "c"]'''),
        ("Position 0 makes a new head", '''test("''' + BOTH + '''result = _vals(insert_at(_make(['a', 'b', 'c']), 0, 'x'))") == ["x", "a", "b", "c"]'''),
        ("Past the end adds at the end", '''test("''' + BOTH + '''result = (_vals(insert_at(_make(['a', 'b']), 2, 'x')), _vals(insert_at(_make(['a', 'b']), 10, 'x')))") == (["a", "b", "x"], ["a", "b", "x"])'''),
        ("Into an empty list", '''test("''' + VALS + '''result = _vals(insert_at(None, 0, 'x'))") == ["x"]'''),
        ("Keeps the same head when the position is not 0", '''test("''' + BOTH + '''h = _make([1, 2])\\nr = insert_at(h, 1, 9)\\nresult = (r is h, _vals(r))") == (True, [1, 9, 2])''')],
       hints=["Position 0 is special: the new node becomes the head.",
              "Otherwise walk to the node at position `index - 1`, or to the last node if the list is shorter, and link the new node after it."],
       wrong=[NODE + '''

def insert_at(head, index, data):
    if head is None:
        return Node(data)
    node = head
    position = 0
    while position < index and node.next is not None:
        node = node.next
        position += 1
    node.next = Node(data, node.next)
    return head
'''],
       explain="Once you have found the place, linking in a node takes two pointer changes however long the list is. Finding the place is the slow part."),

    Ex("A better hash function", "core",
       """The hash function from earlier adds up the character codes, so anagrams such as `cat` and `act` always land in the same slot. Write `poly_hash(key, size)`: start with a total of 0 and, for each character in turn, multiply the total by 31 and add the character's code. Return the total modulo size.

```
>>> poly_hash("cat", 1000), poly_hash("act", 1000)
(262, 402)
```""",
       '''def poly_hash(key, size):
    total = 0
''',
       '''def poly_hash(key, size):
    total = 0
    for char in key:
        total = total * 31 + ord(char)
    return total % size
''',
       [("cat and act give 262 and 402", 'call("poly_hash", "cat", 1000) == 262 and call("poly_hash", "act", 1000) == 402'),
        ("An empty key gives 0", 'call("poly_hash", "", 7) == 0'),
        ("Matches the rule for a longer key", '''test("t = 0\\nfor c in 'hash tables':\\n    t = t * 31 + ord(c)\\nresult = poly_hash('hash tables', 997) == t % 997") is True'''),
        ("Spreads 1000 keys over many more slots", 'len(set(call("poly_hash", "key%d" % i, 1009) for i in range(1000))) > 400')],
       hints=["Inside the loop: `total = total * 31 + ord(char)`.",
              "Take `% size` at the end. Taking it at every step as well gives the same answer and keeps the numbers small."],
       wrong=['''def poly_hash(key, size):
    total = 0
    for char in key:
        total = total + ord(char) * 31
    return total % size
'''],
       explain="Multiplying before each add makes the position of every character count, so anagrams no longer collide: the 1000 keys fill 595 slots instead of 55. Java's string hash uses this rule with 31."),

    Ex("Merge by relinking", "stretch",
       """Write `merge(a, b)`, which takes the heads of two sorted linked lists and returns the head of one sorted list holding every node. Do not create nodes for the result or copy the data: relink the nodes you are given by changing their `next` pointers.

For example, 1 → 4 → 6 and 2 → 3 → 7 → 8 become 1 → 2 → 3 → 4 → 6 → 7 → 8.""",
       NODE + '''

def merge(a, b):
    pass
''',
       NODE + '''

def merge(a, b):
    if a is None:
        return b
    if b is None:
        return a
    if a.data <= b.data:
        head = a
        a = a.next
    else:
        head = b
        b = b.next
    tail = head
    while a is not None and b is not None:
        if a.data <= b.data:
            tail.next = a
            a = a.next
        else:
            tail.next = b
            b = b.next
        tail = tail.next
    if a is not None:
        tail.next = a
    else:
        tail.next = b
    return head
''',
       [("Merges 1 4 6 with 2 3 7 8", '''test("''' + BOTH + '''result = _vals(merge(_make([1, 4, 6]), _make([2, 3, 7, 8])))") == [1, 2, 3, 4, 6, 7, 8]'''),
        ("Uses the nodes it is given and makes no new ones", '''test("''' + MAKE + '''a = _make([1, 4, 6])\\nb = _make([2, 3, 7, 8])\\ngiven = []\\nfor h in [a, b]:\\n    while h is not None:\\n        given.append(h)\\n        h = h.next\\nr = merge(a, b)\\ngot = []\\nwhile r is not None and len(got) < 20:\\n    got.append(id(r))\\n    r = r.next\\nresult = (sorted(got) == sorted(id(n) for n in given), len(got))") == (True, 7)'''),
        ("An empty list gives the other one back", '''test("''' + MAKE + '''a = _make([1, 2])\\nresult = (merge(None, a) is a, merge(a, None) is a, merge(None, None))") == (True, True, None)'''),
        ("Different lengths and equal values", '''test("''' + BOTH + '''result = (_vals(merge(_make([5]), _make([1, 2, 3]))), _vals(merge(_make([1, 2]), _make([1, 2]))))") == ([1, 2, 3, 5], [1, 1, 2, 2])''')],
       hints=["Keep a pointer to the tail of the merged list. Each time, link the smaller of the two front nodes after it and move on in that list.",
              "When one list runs out, link the rest of the other one on in a single step."],
       wrong=[NODE + '''

def merge(a, b):
    values = []
    while a is not None:
        values.append(a.data)
        a = a.next
    while b is not None:
        values.append(b.data)
        b = b.next
    values.sort()
    head = None
    for v in reversed(values):
        head = Node(v, head)
    return head
'''],
       explain="Relinking needs no extra memory and never copies data. That is why merge sort suits linked lists so well, while on an array it needs a second array to merge into."),

    Ex("A doubly linked list", "stretch",
       """In a doubly linked list each node also points back to the node before it, through `prev`, and the list keeps both its `head` and its `tail`, so it can be read either way. Write these methods of `DoublyLinked`:

- `add_first(data)` and `add_last(data)` add a node at either end
- `remove(data)` unlinks the first node holding data and returns `True`, or returns `False` if there is none

Every change must keep `head`, `tail` and all the `next` and `prev` pointers right, so that `forwards` and `backwards` in the starter agree.""",
       DLIST,
       DLIST + '''
    def add_first(self, data):
        node = DNode(data)
        node.next = self.head
        if self.head is None:
            self.tail = node
        else:
            self.head.prev = node
        self.head = node

    def add_last(self, data):
        node = DNode(data)
        node.prev = self.tail
        if self.tail is None:
            self.head = node
        else:
            self.tail.next = node
        self.tail = node

    def remove(self, data):
        node = self.head
        while node is not None:
            if node.data == data:
                if node.prev is None:
                    self.head = node.next
                else:
                    node.prev.next = node.next
                if node.next is None:
                    self.tail = node.prev
                else:
                    node.next.prev = node.prev
                return True
            node = node.next
        return False
''',
       [("add_first and add_last, read both ways", 'test("d = DoublyLinked()\\nd.add_last(2)\\nd.add_last(3)\\nd.add_first(1)\\nresult = (d.forwards(), d.backwards())") == ([1, 2, 3], [3, 2, 1])'),
        ("add_first on an empty list sets the head and the tail", 'test("d = DoublyLinked()\\nd.add_first(5)\\nresult = (d.head is d.tail, d.forwards(), d.backwards())") == (True, [5], [5])'),
        ("Removing from the middle keeps both directions right", 'test("d = DoublyLinked()\\nfor v in [1, 2, 3, 4]:\\n    d.add_last(v)\\nresult = (d.remove(3), d.forwards(), d.backwards())") == (True, [1, 2, 4], [4, 2, 1])'),
        ("Removing the head and the tail", 'test("d = DoublyLinked()\\nfor v in [1, 2, 3, 4]:\\n    d.add_last(v)\\nd.remove(1)\\nd.remove(4)\\nresult = (d.forwards(), d.backwards(), d.head.prev, d.tail.next)") == ([2, 3], [3, 2], None, None)'),
        ("Removing the only node empties the list; a missing value gives False", 'test("d = DoublyLinked()\\nd.add_last(5)\\nresult = (d.remove(5), d.remove(5), d.head, d.tail)") == (True, False, None, None)')],
       hints=["When adding at the front, the old head's `prev` must point to the new node; if the list was empty, the new node is the tail too.",
              "To remove a node, link its neighbours to each other. If it has no `prev` it was the head; if it has no `next` it was the tail."],
       wrong=[DLIST + '''
    def add_first(self, data):
        node = DNode(data)
        node.next = self.head
        if self.head is None:
            self.tail = node
        else:
            self.head.prev = node
        self.head = node

    def add_last(self, data):
        node = DNode(data)
        node.prev = self.tail
        if self.tail is None:
            self.head = node
        else:
            self.tail.next = node
        self.tail = node

    def remove(self, data):
        node = self.head
        while node is not None:
            if node.data == data:
                if node.prev is None:
                    self.head = node.next
                else:
                    node.prev.next = node.next
                if node.next is None:
                    self.tail = node.prev
                return True
            node = node.next
        return False
'''],
       explain="Forgetting to fix the `prev` pointer of the next node leaves the list right going forwards but wrong going backwards. A browser's back and forward history works like a doubly linked list."),

    Ex("Delete from a probing table", "stretch",
       """Here is the linear probing table from before. Add `delete(key)`, which removes a key and returns `True`, or returns `False` if it is not there.

Simply emptying the slot would break the chain of probes: `get` stops at an empty slot, so keys that a collision pushed further along would be lost. Instead put the marker `DELETED` in the slot, a tombstone. `get` already steps over tombstones. Change `put` so a new key reuses the first tombstone it passes, but a key already in the table further along is updated where it is.""",
       PROBE + PROBE_PUT + PROBE_GET,
       PROBE + '''
    def put(self, key, value):
        index = hash_code(key, self.size)
        spare = None
        for step in range(self.size):
            if self.keys[index] == key:
                self.values[index] = value
                return True
            if self.keys[index] is None:
                if spare is None:
                    spare = index
                break
            if self.keys[index] == DELETED and spare is None:
                spare = index
            index = (index + 1) % self.size
        if spare is None:
            return False
        self.keys[spare] = key
        self.values[spare] = value
        return True
''' + PROBE_GET + '''
    def delete(self, key):
        index = hash_code(key, self.size)
        for step in range(self.size):
            if self.keys[index] is None:
                return False
            if self.keys[index] == key:
                self.keys[index] = DELETED
                self.values[index] = None
                return True
            index = (index + 1) % self.size
        return False
''',
       [("delete removes a key and reports whether it was there", '''test("t = HashTable(10)\\nt.put('cat', 1)\\nresult = (t.delete('cat'), t.get('cat'), t.delete('cat'), t.delete('dog'))") == (True, None, False, False)'''),
        ("A key pushed along by a collision can still be found", '''test("t = HashTable(10)\\nt.put('cat', 1)\\nt.put('act', 2)\\nt.delete('cat')\\nresult = (t.keys[2] == DELETED, t.get('act'))") == (True, 2)'''),
        ("A new key reuses the tombstone", '''test("t = HashTable(10)\\nt.put('cat', 1)\\nt.put('act', 2)\\nt.delete('cat')\\nt.put('tac', 3)\\nresult = (t.keys[2], t.get('tac'), t.get('act'))") == ("tac", 3, 2)'''),
        ("A key further along is updated, not copied into the tombstone", '''test("t = HashTable(10)\\nt.put('cat', 1)\\nt.put('act', 2)\\nt.delete('cat')\\nt.put('act', 9)\\nresult = (t.keys.count('act'), t.keys[3], t.get('act'))") == (1, "act", 9)'''),
        ("A table of keys and tombstones still takes a new key", '''test("t = HashTable(2)\\nt.put('a', 1)\\nt.put('b', 2)\\nt.delete('a')\\nresult = (t.put('c', 3), t.get('c'), t.get('b'), t.put('d', 4))") == (True, 3, 2, False)''')],
       hints=["In `delete`, probe exactly as `get` does, and when you find the key set `self.keys[index] = DELETED`.",
              "In `put`, remember the first tombstone you pass, but keep probing until you find the key or an empty slot. Only then decide where the key goes."],
       wrong=[PROBE + PROBE_PUT + PROBE_GET + '''
    def delete(self, key):
        index = hash_code(key, self.size)
        for step in range(self.size):
            if self.keys[index] is None:
                return False
            if self.keys[index] == key:
                self.keys[index] = None
                self.values[index] = None
                return True
            index = (index + 1) % self.size
        return False
''', PROBE + '''
    def put(self, key, value):
        index = hash_code(key, self.size)
        for step in range(self.size):
            if self.keys[index] is None or self.keys[index] == DELETED or self.keys[index] == key:
                self.keys[index] = key
                self.values[index] = value
                return True
            index = (index + 1) % self.size
        return False
''' + PROBE_GET + '''
    def delete(self, key):
        index = hash_code(key, self.size)
        for step in range(self.size):
            if self.keys[index] is None:
                return False
            if self.keys[index] == key:
                self.keys[index] = DELETED
                self.values[index] = None
                return True
            index = (index + 1) % self.size
        return False
'''],
       explain="Emptying the slot loses `act`; reusing the tombstone too early stores `act` twice. A table full of tombstones gets slow, so real tables rebuild themselves from time to time and leave them behind."),

    Ex("A table that grows", "stretch",
       """A chained table slows down as its buckets fill. The load factor is the number of keys divided by the number of buckets. `GrowingTable` starts with 4 buckets; write its methods:

- `put(key, value)` adds the pair to its bucket, or updates the value if the key is already there; for a new key it adds 1 to `count`, then calls `grow` if the load factor is now above 0.7
- `grow()` doubles `size` and moves every pair into the bucket its key hashes to with the new size""",
       GROW,
       GROW + '''
    def put(self, key, value):
        bucket = self.buckets[hash_code(key, self.size)]
        for pair in bucket:
            if pair[0] == key:
                pair[1] = value
                return
        bucket.append([key, value])
        self.count += 1
        if self.count / self.size > 0.7:
            self.grow()

    def grow(self):
        old = self.buckets
        self.size = self.size * 2
        self.buckets = [[] for i in range(self.size)]
        for bucket in old:
            for pair in bucket:
                self.buckets[hash_code(pair[0], self.size)].append(pair)
''',
       [("Stores, updates and finds values", '''test("t = GrowingTable()\\nt.put('cat', 1)\\nt.put('dog', 2)\\nt.put('cat', 3)\\nresult = (t.get('cat'), t.get('dog'), t.get('cow'), t.count)") == (3, 2, None, 2)'''),
        ("Grows when more than 0.7 of the buckets are used", '''test("t = GrowingTable()\\nsizes = []\\nfor k in 'abcdef':\\n    t.put(k, 0)\\n    sizes.append(t.size)\\nresult = sizes") == [4, 4, 8, 8, 8, 16]'''),
        ("Every key is in the right bucket after growing", '''test("t = GrowingTable()\\nfor i in range(30):\\n    t.put('k%d' % i, i)\\nresult = (len(t.buckets) == t.size, all(hash_code(p[0], t.size) == i for i, b in enumerate(t.buckets) for p in b))") == (True, True)'''),
        ("Every key can still be found after growing", '''test("t = GrowingTable()\\nfor i in range(50):\\n    t.put('k%d' % i, i)\\nresult = (all(t.get('k%d' % i) == i for i in range(50)), t.count, t.size)") == (True, 50, 128)'''),
        ("Updating a key does not count it again", '''test("t = GrowingTable()\\nfor i in range(5):\\n    t.put('a', i)\\nresult = (t.count, t.size, t.get('a'))") == (1, 4, 4)''')],
       hints=["In `grow`, keep the old buckets, make `self.size * 2` new empty ones, then put every pair from the old buckets into the bucket `hash_code(key, self.size)` gives now.",
              "Only a new key changes `count`; updating a value does not."],
       wrong=[GROW + '''
    def put(self, key, value):
        bucket = self.buckets[hash_code(key, self.size)]
        for pair in bucket:
            if pair[0] == key:
                pair[1] = value
                return
        bucket.append([key, value])
        self.count += 1
        if self.count / self.size > 0.7:
            self.grow()

    def grow(self):
        for i in range(self.size):
            self.buckets.append([])
        self.size = self.size * 2
'''],
       explain="Adding buckets without moving the keys leaves them where `get` no longer looks. Doubling makes growing rare, so the average cost of a put stays the same however big the table gets."),

    Ex("Add two numbers digit by digit", "stretch",
       """A very long number can be stored as a linked list of its digits, units first: 342 is 2 → 4 → 3. Write `add(a, b)`, which takes two such lists and returns a new list holding their sum, units first, adding in columns with a carry as you would on paper. Do not turn the lists into whole numbers with `int` or `str`.

For example, 2 → 4 → 3 plus 5 → 6 → 4 is 7 → 0 → 8, because 342 + 465 = 807.""",
       NODE + '''

def add(a, b):
    pass
''',
       NODE + '''

def add(a, b):
    head = None
    tail = None
    carry = 0
    while a is not None or b is not None or carry > 0:
        total = carry
        if a is not None:
            total += a.data
            a = a.next
        if b is not None:
            total += b.data
            b = b.next
        node = Node(total % 10)
        if head is None:
            head = node
        else:
            tail.next = node
        tail = node
        carry = total // 10
    return head
''',
       [("342 plus 465 is 807", '''test("''' + BOTH + '''result = _vals(add(_make([2, 4, 3]), _make([5, 6, 4])))") == [7, 0, 8]'''),
        ("A carry can make the answer longer: 99 plus 1 is 100", '''test("''' + BOTH + '''result = _vals(add(_make([9, 9]), _make([1])))") == [0, 0, 1]'''),
        ("Numbers of different lengths, and zero", '''test("''' + BOTH + '''result = (_vals(add(_make([1]), _make([9, 9, 9, 9]))), _vals(add(_make([0]), _make([0]))))") == ([0, 0, 0, 0, 1], [0])'''),
        ("Works for numbers with 60 digits", '''test("''' + BOTH + '''def digits(n):\\n    out = []\\n    while n > 0:\\n        out.append(n % 10)\\n        n = n // 10\\n    return out\\nx = 3 ** 125\\ny = 7 ** 71\\nresult = _vals(add(_make(digits(x)), _make(digits(y)))) == digits(x + y)") is True'''),
        ("Adds digit by digit, without int or str", 'not uses(r"\\bint\\s*\\(", r"\\bstr\\s*\\(")')],
       hints=["Go along both lists together while either has nodes left, adding the two digits and the carry. The new digit is `total % 10` and the new carry is `total // 10`.",
              "When both lists run out, a carry of 1 still needs a node of its own."],
       wrong=[NODE + '''

def add(a, b):
    head = None
    tail = None
    carry = 0
    while a is not None or b is not None:
        total = carry
        if a is not None:
            total += a.data
            a = a.next
        if b is not None:
            total += b.data
            b = b.next
        node = Node(total % 10)
        if head is None:
            head = node
        else:
            tail.next = node
        tail = node
        carry = total // 10
    return head
'''],
       explain="Forgetting the last carry turns 99 plus 1 into 00. Python's own whole numbers are stored in a similar way, as a list of chunks, which is how `2 ** 1000` can be worked out exactly."),
]

TOPIC = PTopic(
    slug="linked-lists-and-hash-tables",
    title="Linked Lists and Hash Tables",
    short="Nodes and pointers, adding and removing, reversing, hashing, probing and chaining.",
    icon="i-link",
    blurb="Build linked lists from nodes and pointers and change them safely, then build hash tables from scratch: a hash function, linear probing and chaining.",
    skills=["Following pointers through a linked list", "Adding, inserting and removing nodes",
            "Reversing a list in place", "Hash functions and collisions",
            "Linear probing and chaining", "Two pointer tricks"],
    revise=[("Linked lists and hash tables", "/python/linked-lists-and-hash-tables/")],
    minutes=110,
    reminder="""
### Linked lists

```python
class Node:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next            # the next node, or None at the end

head = Node("a", Node("b", Node("c")))
node = head
while node is not None:             # follow the pointers
    print(node.data)
    node = node.next
```

### Hash tables

```python
def hash_code(key, size):
    total = 0
    for char in key:
        total += ord(char)
    return total % size             # a slot from 0 to size minus 1

for word in ["cat", "dog", "act"]:
    print(word, hash_code(word, 10))    # cat and act collide
```

!key Collisions :: Two keys with the same slot collide. **Linear probing** tries the next slot along; **chaining** keeps a list of pairs in every slot.
""",
    exercises=EXERCISES,
)
