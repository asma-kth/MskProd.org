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
