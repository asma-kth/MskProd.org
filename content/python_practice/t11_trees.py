"""Practice 11: trees."""
from . import Ex, PTopic

NODE = '''class Node:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right
'''

# The example tree, built inside a check, and a preorder helper for checking shapes.
T = "t = Node(8, Node(3, Node(1), Node(6)), Node(10, None, Node(14)))\\n"
PRE = "def _pre(n):\\n    return [] if n is None else [n.value] + _pre(n.left) + _pre(n.right)\\n"

PICTURE = """```
        8
      /   \\
     3     10
    / \\      \\
   1   6      14
```"""


def recursive(name):
    """A check that the function `name` calls itself."""
    return r'uses(r"def %s\b[^\n]*\n(?:[ \t][^\n]*\n)*?[ \t][^\n]*\b%s\s*\(")' % (name, name)


EXERCISES = [
    Ex("Build a tree by hand", "warm",
       """The class `Node` in the starter makes one node of a binary tree: a `value` and two children, `left` and `right`, which are `None` when there is no child. Build this binary search tree and store its root node in the variable `root`.

""" + PICTURE,
       NODE + '''

root = Node(8)
''',
       NODE + '''

root = Node(8,
            Node(3, Node(1), Node(6)),
            Node(10, None, Node(14)))
''',
       [("The root is 8, with 3 on its left and 10 on its right", 'test("result = (root.value, root.left.value, root.right.value)") == (8, 3, 10)'),
        ("3 has the children 1 and 6", 'test("result = (root.left.left.value, root.left.right.value)") == (1, 6)'),
        ("10 has no left child and 14 on its right", 'test("result = (root.right.left, root.right.right.value)") == (None, 14)'),
        ("1, 6 and 14 are leaves, with no children", 'test("leaves = [root.left.left, root.left.right, root.right.right]\\nresult = all(n.left is None and n.right is None for n in leaves)") is True')],
       hints=["Nest the calls: `Node(3, Node(1), Node(6))` is the node 3 with its two children.",
              "For 10, pass `None` as the left child: `Node(10, None, Node(14))`."],
       explain="Everything to the left of 8 is smaller than 8 and everything to the right is bigger, and the same is true at every node. That is what makes it a binary search tree."),

    Ex("Count and add up", "warm",
       """Write two recursive functions. `size(node)` returns how many nodes are in the tree whose root is node, and `total(node)` returns the sum of their values. An empty tree is `None`, with size 0 and total 0.

```
>>> t = Node(8, Node(3, Node(1), Node(6)), Node(10, None, Node(14)))
>>> size(t), total(t)
(6, 42)
```""",
       NODE + '''

def size(node):
    pass


def total(node):
    pass
''',
       NODE + '''

def size(node):
    if node is None:
        return 0
    return 1 + size(node.left) + size(node.right)


def total(node):
    if node is None:
        return 0
    return node.value + total(node.left) + total(node.right)
''',
       [("The example tree has 6 nodes adding up to 42", 'test("' + T + 'result = (size(t), total(t))") == (6, 42)'),
        ("A single node: size 1, total its value", 'test("result = (size(Node(5)), total(Node(5)))") == (1, 5)'),
        ("An empty tree: size 0, total 0", 'call("size", None) == 0 and call("total", None) == 0'),
        ("Both functions call themselves", recursive("size") + " and " + recursive("total"))],
       hints=["The base case is the empty tree: `if node is None: return 0`.",
              "The size of a tree is 1, for the root, plus the sizes of its left and right subtrees."],
       explain="Almost every tree algorithm has this shape: deal with the empty tree, then combine the answers from the two subtrees."),

    Ex("Search a binary search tree", "warm",
       """Write a function `contains(node, value)` that returns `True` if value is in the binary search tree. At each node, stop if you have found it, go left if value is smaller, and go right if it is bigger. Never look down both sides.

```
>>> contains(t, 6), contains(t, 7)
(True, False)
```""",
       NODE + '''

def contains(node, value):
    pass
''',
       NODE + '''

def contains(node, value):
    while node is not None:
        if value == node.value:
            return True
        if value < node.value:
            node = node.left
        else:
            node = node.right
    return False
''',
       [("Finds every value in the example tree", 'test("' + T + 'result = all(contains(t, v) for v in [8, 3, 1, 6, 10, 14])") is True'),
        ("Gives False for values that are missing", 'test("' + T + 'result = any(contains(t, v) for v in [0, 2, 7, 9, 15])") is False'),
        ("An empty tree contains nothing", 'call("contains", None, 5) is False'),
        ("Only ever looks down one side", 'test("class Trap:\\n    left = None\\n    right = None\\n    @property\\n    def value(self):\\n        raise RuntimeError(\'looked down the wrong side\')\\nt = Node(8, Node(3), Trap())\\nresult = (contains(t, 3), contains(t, 2))") == (True, False)')],
       hints=["Use a loop that moves `node` down the tree: `node = node.left` or `node = node.right`.",
              "If you reach `None`, the value is not in the tree."],
       wrong=[NODE + '''

def contains(node, value):
    if node is None:
        return False
    if node.value == value:
        return True
    return contains(node.left, value) or contains(node.right, value)
'''],
       explain="Each step down halves what is left to search, so a balanced tree of a million values needs only about 20 steps. Searching both sides would visit every node."),

    Ex("Height and leaves", "core",
       """Write two recursive functions:

- `height(node)` returns the number of levels in the tree: 0 for an empty tree, 1 for a single node
- `leaves(node)` returns how many leaves there are: nodes with no children at all

The example tree has height 3 and 3 leaves: 1, 6 and 14.""",
       NODE + '''

def height(node):
    pass


def leaves(node):
    pass
''',
       NODE + '''

def height(node):
    if node is None:
        return 0
    return 1 + max(height(node.left), height(node.right))


def leaves(node):
    if node is None:
        return 0
    if node.left is None and node.right is None:
        return 1
    return leaves(node.left) + leaves(node.right)
''',
       [("The example tree: height 3, 3 leaves", 'test("' + T + 'result = (height(t), leaves(t))") == (3, 3)'),
        ("One node: height 1, 1 leaf; an empty tree: 0 and 0", 'test("result = (height(Node(1)), leaves(Node(1)), height(None), leaves(None))") == (1, 1, 0, 0)'),
        ("A tree in one long line: height 5, 1 leaf", 'test("t = None\\nfor v in [5, 4, 3, 2, 1]:\\n    t = Node(v, None, t)\\nresult = (height(t), leaves(t))") == (5, 1)'),
        ("A node with one child is not a leaf", 'test("t = Node(1, None, Node(2, Node(3), Node(4)))\\nresult = (height(t), leaves(t))") == (3, 2)'),
        ("Both functions call themselves", recursive("height") + " and " + recursive("leaves"))],
       hints=["The height is 1 more than the height of the taller subtree: `max(...)` picks it.",
              "A node is a leaf when both `node.left` and `node.right` are `None`."],
       wrong=[NODE + '''

def height(node):
    if node is None:
        return 0
    return 1 + max(height(node.left), height(node.right))


def leaves(node):
    if node is None:
        return 0
    if node.left is None or node.right is None:
        return 1
    return leaves(node.left) + leaves(node.right)
'''],
       explain="A node with only one child is not a leaf: with `or`, the node 10 would be counted, and its leaf 14 below it would be missed."),

    Ex("Three traversals", "core",
       """Write three recursive functions that each return a list of the values in the tree, in a different order:

- `preorder(node)`: the root, then the left subtree, then the right subtree
- `inorder(node)`: the left subtree, then the root, then the right subtree
- `postorder(node)`: the left subtree, then the right subtree, then the root

""" + PICTURE + """

For this tree, `inorder` gives `[1, 3, 6, 8, 10, 14]`.""",
       NODE + '''

def preorder(node):
    if node is None:
        return []


def inorder(node):
    if node is None:
        return []


def postorder(node):
    if node is None:
        return []
''',
       NODE + '''

def preorder(node):
    if node is None:
        return []
    return [node.value] + preorder(node.left) + preorder(node.right)


def inorder(node):
    if node is None:
        return []
    return inorder(node.left) + [node.value] + inorder(node.right)


def postorder(node):
    if node is None:
        return []
    return postorder(node.left) + postorder(node.right) + [node.value]
''',
       [("preorder gives 8, 3, 1, 6, 10, 14", 'test("' + T + 'result = preorder(t)") == [8, 3, 1, 6, 10, 14]'),
        ("inorder gives the values in order", 'test("' + T + 'result = inorder(t)") == [1, 3, 6, 8, 10, 14]'),
        ("postorder gives 1, 6, 3, 14, 10, 8", 'test("' + T + 'result = postorder(t)") == [1, 6, 3, 14, 10, 8]'),
        ("An empty tree gives three empty lists", 'call("preorder", None) == [] and call("inorder", None) == [] and call("postorder", None) == []')],
       hints=["Lists join with `+`: `[node.value] + preorder(node.left) + preorder(node.right)`.",
              "The three functions are the same apart from where `[node.value]` goes."],
       wrong=[NODE + '''

def preorder(node):
    if node is None:
        return []
    return [node.value] + preorder(node.right) + preorder(node.left)


def inorder(node):
    if node is None:
        return []
    return inorder(node.right) + [node.value] + inorder(node.left)


def postorder(node):
    if node is None:
        return []
    return postorder(node.right) + postorder(node.left) + [node.value]
'''],
       explain="An inorder traversal of a binary search tree always gives the values in order. Preorder copies a tree and postorder deletes one or works out an expression tree."),

    Ex("Insert into a binary search tree", "core",
       """Write a recursive function `insert(node, value)` that puts value in the right place in a binary search tree and returns the root of the tree. If the tree is empty it returns a new node; a value that is already in the tree is ignored.

Then write `build(values)`, which starts from an empty tree, inserts each value in turn and returns the root.

```
>>> preorder(build([8, 3, 10, 1, 6, 14]))
[8, 3, 1, 6, 10, 14]
```""",
       NODE + '''

def insert(node, value):
    pass


def build(values):
    pass
''',
       NODE + '''

def insert(node, value):
    if node is None:
        return Node(value)
    if value < node.value:
        node.left = insert(node.left, value)
    elif value > node.value:
        node.right = insert(node.right, value)
    return node


def build(values):
    root = None
    for value in values:
        root = insert(root, value)
    return root
''',
       [("Inserting into an empty tree makes one node", 'test("r = insert(None, 5)\\nresult = (r.value, r.left, r.right)") == (5, None, None)'),
        ("Inserting into a tree returns the same root", 'test("r = build([5, 2])\\nresult = insert(r, 9) is r and r.right.value == 9") is True'),
        ("build([8, 3, 10, 1, 6, 14]) makes the example tree", 'test("' + PRE + 'result = _pre(build([8, 3, 10, 1, 6, 14]))") == [8, 3, 1, 6, 10, 14]'),
        ("Values in order make one long line; repeats are ignored", 'test("' + PRE + 'r = build([1, 2, 3, 2, 1])\\nresult = (_pre(r), r.left)") == ([1, 2, 3], None)')],
       hints=["Go left or right just like a search. When you reach `None`, that is where the new node goes.",
              "Attach what comes back: `node.left = insert(node.left, value)`. Without that, the new node is made and then lost."],
       wrong=[NODE + '''

def insert(node, value):
    if node is None:
        return Node(value)
    if value < node.value:
        insert(node.left, value)
    elif value > node.value:
        insert(node.right, value)
    return node


def build(values):
    root = None
    for value in values:
        root = insert(root, value)
    return root
'''],
       explain="Inserting values that are already sorted makes a tree that is just a line, and searching it is no faster than a list. Balanced trees fix this by rearranging nodes as they go."),

    Ex("Breadth first traversal", "core",
       """A breadth first traversal visits the tree level by level, left to right. Write `level_order(node)`, which returns the values in that order, using a queue: start with the root in the queue; then, until the queue is empty, take the front node, record its value and add its children to the back.

```
>>> level_order(t)
[8, 3, 10, 1, 6, 14]
```""",
       NODE + '''

def level_order(node):
    pass
''',
       NODE + '''

def level_order(node):
    if node is None:
        return []
    order = []
    queue = [node]
    while len(queue) > 0:
        current = queue.pop(0)
        order.append(current.value)
        if current.left is not None:
            queue.append(current.left)
        if current.right is not None:
            queue.append(current.right)
    return order
''',
       [("The example tree gives 8, 3, 10, 1, 6, 14", 'test("' + T + 'result = level_order(t)") == [8, 3, 10, 1, 6, 14]'),
        ("A different tree, level by level", 'test("t = Node(\'a\', Node(\'b\', Node(\'d\'), None), Node(\'c\', Node(\'e\'), Node(\'f\', None, Node(\'g\'))))\\nresult = level_order(t)") == ["a", "b", "c", "d", "e", "f", "g"]'),
        ("An empty tree gives an empty list", 'call("level_order", None) == []'),
        ("A single node gives just its value", 'test("result = level_order(Node(7))") == [7]')],
       hints=["`queue.pop(0)` takes the node at the front; `queue.append(...)` adds a child at the back.",
              "Only add a child if it is not `None`."],
       wrong=[NODE + '''

def level_order(node):
    if node is None:
        return []
    order = []
    stack = [node]
    while len(stack) > 0:
        current = stack.pop()
        order.append(current.value)
        if current.left is not None:
            stack.append(current.left)
        if current.right is not None:
            stack.append(current.right)
    return order
'''],
       explain="Swap the queue for a stack and the same loop makes a depth first traversal instead. The data structure decides the order."),

    Ex("Is it a binary search tree?", "challenge",
       """Write `is_bst(node)`, which returns `True` if the tree is a binary search tree: at every node, every value in the left subtree is smaller and every value in the right subtree is bigger. There are no repeated values.

Checking each node against its own children is not enough. In this tree every parent and child are the right way round, but 9 is on the left of 8:

```
       8
      / \\
     3   10
      \\
       9
```

Pass down the range of values allowed: `low` and `high`, which are `None` while there is no limit.""",
       NODE + '''

def is_bst(node, low=None, high=None):
    pass
''',
       NODE + '''

def is_bst(node, low=None, high=None):
    if node is None:
        return True
    if low is not None and node.value <= low:
        return False
    if high is not None and node.value >= high:
        return False
    return is_bst(node.left, low, node.value) and is_bst(node.right, node.value, high)
''',
       [("The example tree, an empty tree and one node are all binary search trees", 'test("' + T + 'result = (is_bst(t), is_bst(None), is_bst(Node(4)))") == (True, True, True)'),
        ("Children on the wrong sides give False", 'test("result = is_bst(Node(8, Node(10), Node(3)))") is False'),
        ("A value deeper down on the wrong side gives False", 'test("result = (is_bst(Node(8, Node(3, None, Node(9)), Node(10))), is_bst(Node(8, Node(3), Node(10, Node(7)))))") == (False, False)'),
        ("A repeated value gives False", 'test("result = is_bst(Node(5, Node(5)))") is False')],
       hints=["Going left, the node's value becomes the new upper limit: `is_bst(node.left, low, node.value)`.",
              "Going right, it becomes the new lower limit: `is_bst(node.right, node.value, high)`."],
       wrong=[NODE + '''

def is_bst(node, low=None, high=None):
    if node is None:
        return True
    if node.left is not None and node.left.value >= node.value:
        return False
    if node.right is not None and node.right.value <= node.value:
        return False
    return is_bst(node.left) and is_bst(node.right)
'''],
       explain="Each node narrows the range for everything below it, so a value deep in the tree is checked against every ancestor, not just its parent."),

    Ex("Expression trees", "challenge",
       """In an expression tree each leaf holds a number and every other node holds one of `+`, `-`, `*` or `/`. This tree means (3 + 4) × 2:

```
      *
     / \\
    +   2
   / \\
  3   4
```

Write three recursive functions:

- `evaluate(node)` works out the answer, 14
- `to_infix(node)` gives `((3 + 4) * 2)`, with brackets round every operation
- `to_rpn(node)` gives the Reverse Polish `3 4 + 2 *`""",
       NODE + '''

def evaluate(node):
    pass


def to_infix(node):
    pass


def to_rpn(node):
    pass
''',
       NODE + '''

def evaluate(node):
    if node.left is None and node.right is None:
        return node.value
    left = evaluate(node.left)
    right = evaluate(node.right)
    match node.value:
        case "+":
            return left + right
        case "-":
            return left - right
        case "*":
            return left * right
        case "/":
            return left / right


def to_infix(node):
    if node.left is None and node.right is None:
        return str(node.value)
    return "(" + to_infix(node.left) + " " + node.value + " " + to_infix(node.right) + ")"


def to_rpn(node):
    if node.left is None and node.right is None:
        return str(node.value)
    return to_rpn(node.left) + " " + to_rpn(node.right) + " " + node.value
''',
       [("evaluate gives 14 for the tree shown", 'test("t = Node(\'*\', Node(\'+\', Node(3), Node(4)), Node(2))\\nresult = evaluate(t)") == 14'),
        ("The left side comes first for minus and divide", 'test("t = Node(\'/\', Node(\'-\', Node(10), Node(4)), Node(3))\\nresult = evaluate(t)") == 2'),
        ("to_infix gives ((3 + 4) * 2)", 'test("t = Node(\'*\', Node(\'+\', Node(3), Node(4)), Node(2))\\nresult = to_infix(t)") == "((3 + 4) * 2)"'),
        ("to_rpn gives 3 4 + 2 *", 'test("t = Node(\'*\', Node(\'+\', Node(3), Node(4)), Node(2))\\nresult = to_rpn(t)") == "3 4 + 2 *"'),
        ("A single number is its own answer", 'test("result = (evaluate(Node(7)), to_infix(Node(7)), to_rpn(Node(7)))") == (7, "7", "7")')],
       hints=["A leaf has no children: that is the base case, and its value is the answer.",
              "`to_infix` is an inorder traversal with brackets, and `to_rpn` is a postorder traversal."],
       explain="Compilers turn expressions into trees like this. Walking the tree in postorder gives Reverse Polish, which a stack machine can run."),

    Ex("Delete from a binary search tree", "challenge",
       """Write `delete(node, value)`, which removes value from the binary search tree and returns the root of the changed tree. Find the node as in a search, then:

- a leaf is simply removed
- a node with one child is replaced by that child
- a node with two children takes the smallest value in its right subtree, and that value is then deleted from the right subtree

""" + PICTURE + """

Deleting 3 from this tree puts 6 in its place.""",
       NODE + '''

def smallest(node):
    while node.left is not None:
        node = node.left
    return node.value


def delete(node, value):
    pass
''',
       NODE + '''

def smallest(node):
    while node.left is not None:
        node = node.left
    return node.value


def delete(node, value):
    if node is None:
        return None
    if value < node.value:
        node.left = delete(node.left, value)
    elif value > node.value:
        node.right = delete(node.right, value)
    else:
        if node.left is None:
            return node.right
        if node.right is None:
            return node.left
        node.value = smallest(node.right)
        node.right = delete(node.right, node.value)
    return node
''',
       [("Deleting the leaf 1", 'test("' + T + PRE + 'result = _pre(delete(t, 1))") == [8, 3, 6, 10, 14]'),
        ("Deleting 10, which has one child", 'test("' + T + PRE + 'result = _pre(delete(t, 10))") == [8, 3, 1, 6, 14]'),
        ("Deleting 3, which has two children: 6 takes its place", 'test("' + T + PRE + 'result = _pre(delete(t, 3))") == [8, 6, 1, 10, 14]'),
        ("Deleting the root 8: 10 takes its place", 'test("' + T + PRE + 'result = _pre(delete(t, 8))") == [10, 3, 1, 6, 14]'),
        ("A missing value changes nothing; deleting the only node leaves None", 'test("' + T + PRE + 'result = (_pre(delete(t, 7)), delete(Node(5), 5))") == ([8, 3, 1, 6, 10, 14], None)')],
       hints=["Search recursively and attach what comes back: `node.left = delete(node.left, value)`.",
              "For a node with one child, `return` that child: it takes the node's place in its parent."],
       wrong=[NODE + '''

def smallest(node):
    while node.left is not None:
        node = node.left
    return node.value


def delete(node, value):
    if node is None:
        return None
    if value < node.value:
        node.left = delete(node.left, value)
    elif value > node.value:
        node.right = delete(node.right, value)
    else:
        if node.left is None:
            return node.right
        if node.right is None:
            return node.left
        node.value = smallest(node.right)
    return node
'''],
       explain="The smallest value on the right is the next value in order, so it can take the deleted value's place without breaking the rule. Forgetting to delete it from below leaves it in the tree twice."),
]

# A node that fails if anything looks at its value: proof that a search kept to one path.
TRAP = ("class Trap:\\n    left = None\\n    right = None\\n    @property\\n    def value(self):\\n"
        "        raise RuntimeError('looked down the wrong side')\\n")
IN = "def _in(n):\\n    return [] if n is None else _in(n.left) + [n.value] + _in(n.right)\\n"

EXERCISES += [
    Ex("Smallest and largest", "core",
       """In a binary search tree the smallest value is as far left as you can go, and the largest as far right. Write `smallest(node)` and `largest(node)` for a tree that is never empty. Each should follow one path down the tree, not visit every node.

```
>>> smallest(t), largest(t)
(1, 14)
```""",
       NODE + '''

def smallest(node):
    pass


def largest(node):
    pass
''',
       NODE + '''

def smallest(node):
    while node.left is not None:
        node = node.left
    return node.value


def largest(node):
    while node.right is not None:
        node = node.right
    return node.value
''',
       [("The example tree: smallest 1, largest 14", 'test("' + T + 'result = (smallest(t), largest(t))") == (1, 14)'),
        ("A single node is both", 'test("result = (smallest(Node(5)), largest(Node(5)))") == (5, 5)'),
        ("The root can be the smallest or the largest", 'test("result = (smallest(Node(2, None, Node(9))), largest(Node(9, Node(2))))") == (2, 9)'),
        ("Follows one path only", 'test("' + TRAP + 'result = (smallest(Node(8, Node(3), Trap())), largest(Node(8, Trap(), Node(10))))") == (3, 10)')],
       hints=["Keep moving `node = node.left` while there is a left child.",
              "The largest is the same idea going right."],
       wrong=[NODE + '''

def smallest(node):
    if node is None:
        return 10 ** 9
    return min(node.value, smallest(node.left), smallest(node.right))


def largest(node):
    if node is None:
        return -10 ** 9
    return max(node.value, largest(node.left), largest(node.right))
'''],
       explain="Searching the whole tree gets the right answer for any binary tree, but a binary search tree's ordering means one path is enough: about 20 steps for a balanced tree of a million values."),

    Ex("Mirror image", "core",
       """Write `mirror(node)`, which turns a binary tree into its mirror image by swapping the left and right children of every node, in place, and returns the root. The inorder traversal of a mirrored binary search tree is in descending order.

""" + PICTURE,
       NODE + '''

def mirror(node):
    pass
''',
       NODE + '''

def mirror(node):
    if node is not None:
        node.left, node.right = mirror(node.right), mirror(node.left)
    return node
''',
       [("The mirrored example tree's preorder is 8, 10, 14, 3, 6, 1", 'test("' + T + PRE + 'result = _pre(mirror(t))") == [8, 10, 14, 3, 6, 1]'),
        ("Its inorder is in descending order", 'test("' + T + IN + 'mirror(t)\\nresult = _in(t)") == [14, 10, 8, 6, 3, 1]'),
        ("It changes the tree in place and returns the same root", 'test("' + T + 'r = mirror(t)\\nresult = (r is t, t.left.value, t.right.value)") == (True, 10, 3)'),
        ("An empty tree stays empty", 'call("mirror", None) is None')],
       hints=["Mirror both subtrees, then swap them.",
              "`node.left, node.right = mirror(node.right), mirror(node.left)` does it in one line."],
       wrong=[NODE + '''

def mirror(node):
    if node is not None:
        node.left, node.right = node.right, node.left
    return node
'''],
       explain="Swapping only the root's children leaves every subtree the right way round. The change has to happen at every level, which is what the recursion gives."),

    Ex("The path to a value", "core",
       """Write `path(node, value)`, which returns the list of values visited when searching a binary search tree for value, from the root to the value itself, or `None` if the value is not in the tree.

```
>>> path(t, 6), path(t, 7)
([8, 3, 6], None)
```""",
       NODE + '''

def path(node, value):
    visited = []
''',
       NODE + '''

def path(node, value):
    visited = []
    while node is not None:
        visited.append(node.value)
        if value == node.value:
            return visited
        if value < node.value:
            node = node.left
        else:
            node = node.right
    return None
''',
       [("The path to 6 is 8, 3, 6", 'test("' + T + 'result = path(t, 6)") == [8, 3, 6]'),
        ("The path to 14 is 8, 10, 14", 'test("' + T + 'result = path(t, 14)") == [8, 10, 14]'),
        ("The root's path is just itself", 'test("' + T + 'result = path(t, 8)") == [8]'),
        ("A missing value gives None", 'test("' + T + 'result = (path(t, 7), path(None, 1))") == (None, None)')],
       hints=["Search as usual, adding each node's value to the list as you visit it.",
              "Only return the list when you find the value; if you fall off the tree, return `None`."],
       wrong=[NODE + '''

def path(node, value):
    visited = []
    while node is not None:
        visited.append(node.value)
        if value == node.value:
            break
        if value < node.value:
            node = node.left
        else:
            node = node.right
    return visited
'''],
       explain="Returning the list whatever happens makes a failed search look like a path. `None` makes \"not found\" impossible to mistake for an answer."),

    Ex("Same tree?", "core",
       """Write `same(a, b)`, which returns `True` if two binary trees have exactly the same shape and the same values in the same places.

```
>>> same(Node(1, Node(2)), Node(1, Node(2))), same(Node(1, Node(2)), Node(1, None, Node(2)))
(True, False)
```""",
       NODE + '''

def same(a, b):
    pass
''',
       NODE + '''

def same(a, b):
    if a is None and b is None:
        return True
    if a is None or b is None:
        return False
    return a.value == b.value and same(a.left, b.left) and same(a.right, b.right)
''',
       [("Two copies of the example tree are the same", 'test("' + T + 'u = Node(8, Node(3, Node(1), Node(6)), Node(10, None, Node(14)))\\nresult = same(t, u)") is True'),
        ("Same values in the same order, but a different shape", 'test("result = (same(Node(2, Node(1)), Node(1, None, Node(2))), same(Node(1, Node(2)), Node(1, None, Node(2))))") == (False, False)'),
        ("Same shape, a different value deep down", 'test("' + T + 'u = Node(8, Node(3, Node(1), Node(7)), Node(10, None, Node(14)))\\nresult = same(t, u)") is False'),
        ("Empty trees", 'test("result = (same(None, None), same(Node(1), None))") == (True, False)')],
       hints=["Two empty trees are the same; one empty and one not are different.",
              "Otherwise the values must match and both pairs of subtrees must be the same."],
       wrong=[NODE + '''

def _values(n):
    return [] if n is None else _values(n.left) + [n.value] + _values(n.right)


def same(a, b):
    return _values(a) == _values(b)
'''],
       explain="Comparing inorder traversals ignores shape: a node with a left child 2 and one with a right child 2 can give the same list. Comparing node by node checks both shape and values."),

    Ex("A balanced tree from a sorted list", "core",
       """Write `build_balanced(values)`, which takes a sorted list and returns the root of a binary search tree that is as short as possible. The root is the value at position `len(values) // 2`, and the left and right subtrees are built in the same way from the values before and after it.

```
>>> preorder(build_balanced([1, 2, 3, 4, 5, 6, 7]))
[4, 2, 1, 3, 6, 5, 7]
```""",
       NODE + '''

def build_balanced(values):
    pass
''',
       NODE + '''

def build_balanced(values):
    if len(values) == 0:
        return None
    mid = len(values) // 2
    return Node(values[mid], build_balanced(values[:mid]), build_balanced(values[mid + 1:]))
''',
       [("1 to 7 gives a perfect tree with 4 at the root", 'test("' + PRE + 'result = _pre(build_balanced([1, 2, 3, 4, 5, 6, 7]))") == [4, 2, 1, 3, 6, 5, 7]'),
        ("It is a binary search tree of the same values", 'test("' + IN + 'result = _in(build_balanced([2, 4, 6, 8, 10, 12]))") == [2, 4, 6, 8, 10, 12]'),
        ("15 values make a tree only 4 levels high", 'test("def _h(n):\\n    return 0 if n is None else 1 + max(_h(n.left), _h(n.right))\\nresult = _h(build_balanced(list(range(15))))") == 4'),
        ("No values give None, and one value one node", 'test("r = build_balanced([9])\\nresult = (build_balanced([]), r.value, r.left, r.right)") == (None, 9, None, None)')],
       hints=["Base case: an empty list gives no tree.",
              "`values[:mid]` builds the left subtree and `values[mid + 1:]` the right."],
       wrong=[NODE + '''

def build_balanced(values):
    root = None
    for v in values:
        node = Node(v)
        if root is None:
            root = node
        else:
            last = root
            while last.right is not None:
                last = last.right
            last.right = node
    return root
'''],
       explain="Inserting sorted values one by one makes a tree that is one long line, as slow to search as a list. Taking the middle each time gives a height of about log n."),

    Ex("Lowest common ancestor", "stretch",
       """In a binary search tree, the lowest common ancestor of two values is the deepest node that has both of them in its subtree, counting a node as in its own subtree. Write `ancestor(node, a, b)`, which returns that node's value. Both values are in the tree. Walk down from the root: while both values are smaller go left, while both are bigger go right; otherwise you have found it.

""" + PICTURE,
       NODE + '''

def ancestor(node, a, b):
    pass
''',
       NODE + '''

def ancestor(node, a, b):
    while True:
        if a < node.value and b < node.value:
            node = node.left
        elif a > node.value and b > node.value:
            node = node.right
        else:
            return node.value
''',
       [("1 and 6 meet at 3", 'test("' + T + 'result = ancestor(t, 1, 6)") == 3'),
        ("1 and 14 meet at the root, 8", 'test("' + T + 'result = ancestor(t, 1, 14)") == 8'),
        ("A node can be its own ancestor: 3 and 6 meet at 3, and 10 and 14 at 10", 'test("' + T + 'result = (ancestor(t, 6, 3), ancestor(t, 10, 14))") == (3, 10)'),
        ("A value with itself", 'test("' + T + 'result = ancestor(t, 6, 6)") == 6'),
        ("Follows one path only", 'test("' + TRAP + 'result = ancestor(Node(8, Node(3, Node(1), Node(6)), Trap()), 1, 6)") == 3')],
       hints=["If a and b are both less than the node's value, the answer must be in the left subtree.",
              "As soon as they split, one on each side, or one of them is the node itself, the node is the answer."],
       wrong=[NODE + '''

def ancestor(node, a, b):
    while True:
        if a < node.value:
            node = node.left
        elif a > node.value:
            node = node.right
        else:
            return node.value
'''],
       explain="Following only a just finds a itself. The ordering of a binary search tree means the point where the two searches part company is the answer, found in one walk down."),

    Ex("The kth smallest", "stretch",
       """Write `kth_smallest(node, k)`, which returns the kth smallest value in a binary search tree, with k = 1 for the smallest, or `None` if the tree has fewer than k values. An inorder traversal visits the values in order: count as you go and stop at the kth.

```
>>> kth_smallest(t, 3)
6
```""",
       NODE + '''

def kth_smallest(node, k):
    pass
''',
       NODE + '''

def kth_smallest(node, k):
    stack = []
    count = 0
    while node is not None or len(stack) > 0:
        while node is not None:
            stack.append(node)
            node = node.left
        node = stack.pop()
        count += 1
        if count == k:
            return node.value
        node = node.right
    return None
''',
       [("The 1st, 3rd and 6th smallest are 1, 6 and 14", 'test("' + T + 'result = (kth_smallest(t, 1), kth_smallest(t, 3), kth_smallest(t, 6))") == (1, 6, 14)'),
        ("The 4th smallest is the root, 8", 'test("' + T + 'result = kth_smallest(t, 4)") == 8'),
        ("Asking for too many gives None", 'test("' + T + 'result = (kth_smallest(t, 7), kth_smallest(None, 1))") == (None, None)'),
        ("Works on a lopsided tree", 'test("t = Node(5, Node(4, Node(3, Node(2, Node(1)))))\\nresult = [kth_smallest(t, k) for k in range(1, 6)]") == [1, 2, 3, 4, 5]')],
       hints=["An inorder traversal visits a binary search tree's values smallest first.",
              "Count each value as it is visited and return when the count reaches k. A stack lets you stop part way, or a recursive traversal can return early."],
       wrong=[NODE + '''

def kth_smallest(node, k):
    values = []
    stack = [node] if node else []
    while stack:
        n = stack.pop()
        values.append(n.value)
        if n.left:
            stack.append(n.left)
        if n.right:
            stack.append(n.right)
    if k > len(values):
        return None
    return values[k - 1]
'''],
       explain="A preorder traversal visits the root first, so its kth value is not the kth smallest. The inorder order is what turns a binary search tree into a sorted sequence."),

    Ex("Is it balanced?", "stretch",
       """A binary tree is balanced if, at every node, the heights of its two subtrees differ by at most 1. Write `balanced(node)`, which returns `True` or `False`. Checking only the root is not enough.

```
>>> balanced(Node(1, None, Node(2, None, Node(3))))
False
```""",
       NODE + '''

def balanced(node):
    pass
''',
       NODE + '''

def check(node):
    """The height of the tree, or -1 if it is not balanced."""
    if node is None:
        return 0
    left = check(node.left)
    right = check(node.right)
    if left == -1 or right == -1 or abs(left - right) > 1:
        return -1
    return 1 + max(left, right)


def balanced(node):
    return check(node) != -1
''',
       [("The example tree is balanced", 'test("' + T + 'result = balanced(t)") is True'),
        ("A tree in a line is not", 'test("result = balanced(Node(1, None, Node(2, None, Node(3))))") is False'),
        ("The root looks fine but a subtree is not", 'test("t = Node(5, Node(3, Node(2, Node(1))), Node(8, Node(7), Node(9)))\\nresult = balanced(t)") is False'),
        ("Empty and one node trees are balanced, and so is a root with one child", 'test("result = (balanced(None), balanced(Node(1)), balanced(Node(2, Node(1))))") == (True, True, True)')],
       hints=["Work out both subtrees' heights and compare them, at every node, not just the root.",
              "One function can return a tree's height, or a special value such as `-1` meaning \"not balanced\", so each node is visited once."],
       wrong=[NODE + '''

def height(node):
    if node is None:
        return 0
    return 1 + max(height(node.left), height(node.right))


def balanced(node):
    if node is None:
        return True
    return abs(height(node.left) - height(node.right)) <= 1
'''],
       explain="The root's subtrees can have similar heights while one of them is badly lopsided inside. Self balancing trees such as AVL trees check exactly this after every insert."),

    Ex("Rebuild from two traversals", "stretch",
       """A preorder traversal starts with the root, and in the inorder traversal the root separates the left subtree's values from the right's. Write `rebuild(preorder, inorder)`, which takes both traversals of a tree with all different values and returns its root.

```
>>> r = rebuild([8, 3, 1, 6, 10, 14], [1, 3, 6, 8, 10, 14])
>>> r.value, r.left.value, r.right.right.value
(8, 3, 14)
```""",
       NODE + '''

def rebuild(preorder, inorder):
    pass
''',
       NODE + '''

def rebuild(preorder, inorder):
    if len(preorder) == 0:
        return None
    root = preorder[0]
    i = inorder.index(root)
    left = rebuild(preorder[1:i + 1], inorder[:i])
    right = rebuild(preorder[i + 1:], inorder[i + 1:])
    return Node(root, left, right)
''',
       [("Rebuilds the example tree", 'test("' + PRE + IN + 'r = rebuild([8, 3, 1, 6, 10, 14], [1, 3, 6, 8, 10, 14])\\nresult = (_pre(r), _in(r), r.right.left)") == ([8, 3, 1, 6, 10, 14], [1, 3, 6, 8, 10, 14], None)'),
        ("Works for a tree that is not a search tree", 'test("' + PRE + IN + 'r = rebuild([\'a\', \'b\', \'d\', \'c\', \'e\'], [\'d\', \'b\', \'a\', \'e\', \'c\'])\\nresult = (_pre(r), _in(r), r.left.right)") == (["a", "b", "d", "c", "e"], ["d", "b", "a", "e", "c"], None)'),
        ("A tree in a line to the right", 'test("' + PRE + 'r = rebuild([1, 2, 3], [1, 2, 3])\\nresult = (_pre(r), r.left)") == ([1, 2, 3], None)'),
        ("Empty traversals give no tree", 'call("rebuild", [], []) is None')],
       hints=["The first preorder value is the root. Find it in the inorder list: i values come before it, so the left subtree has i nodes.",
              "The left subtree's preorder is the next i values, `preorder[1:i + 1]`, and the right's is the rest."],
       wrong=[NODE + '''

def rebuild(preorder, inorder):
    if len(preorder) == 0:
        return None
    root = preorder[0]
    i = inorder.index(root)
    left = rebuild(preorder[1:i], inorder[:i])
    right = rebuild(preorder[i:], inorder[i + 1:])
    return Node(root, left, right)
'''],
       explain="The left subtree has exactly i values, so its preorder slice must be i long, starting after the root. One slice out by one scrambles the whole tree."),

    Ex("Huffman codes", "stretch",
       """Huffman coding gives frequent characters short codes. Start with one tree per character, weighted by its count. Repeatedly join the two lightest trees under a new node whose weight is their total, until one tree is left. Then each character's code is its path from the root: 0 for left, 1 for right.

Write `huffman(counts)`, which takes a dictionary of characters and counts and returns a dictionary of characters and codes. A single character gets the code `0`. Ties can be broken any way: the tests check that no code starts another and that the total length is the shortest possible.

```
>>> codes = huffman({"a": 5, "b": 9, "c": 12, "d": 13, "e": 16, "f": 45})
>>> len(codes["f"]), len(codes["a"])
(1, 4)
```""",
       '''def huffman(counts):
    pass
''',
       '''def huffman(counts):
    if len(counts) == 1:
        return {char: "0" for char in counts}
    trees = [(count, i, char) for i, (char, count) in enumerate(counts.items())]
    made = len(trees)
    while len(trees) > 1:
        trees.sort()
        w1, o1, a = trees.pop(0)
        w2, o2, b = trees.pop(0)
        trees.append((w1 + w2, made, (a, b)))
        made += 1
    codes = {}

    def walk(item, code):
        if isinstance(item, tuple):
            walk(item[0], code + "0")
            walk(item[1], code + "1")
        else:
            codes[item] = code

    walk(trees[0][2], "")
    return codes
''',
       [("The most frequent character gets the shortest code", 'test("c = huffman({\'a\': 5, \'b\': 9, \'c\': 12, \'d\': 13, \'e\': 16, \'f\': 45})\\nresult = (len(c[\'f\']), len(c[\'a\']), len(c[\'b\']))") == (1, 4, 4)'),
        ("The codes are as short as possible in total", 'test("import heapq\\nf = {\'a\': 5, \'b\': 9, \'c\': 12, \'d\': 13, \'e\': 16, \'f\': 45, \'g\': 7}\\nc = huffman(f)\\nh = list(f.values())\\nheapq.heapify(h)\\nbest = 0\\nwhile len(h) > 1:\\n    x = heapq.heappop(h)\\n    y = heapq.heappop(h)\\n    best += x + y\\n    heapq.heappush(h, x + y)\\nresult = sum(f[k] * len(c[k]) for k in f) == best") is True'),
        ("No code is the start of another, and every code is 0s and 1s", 'test("c = huffman({\'x\': 1, \'y\': 1, \'z\': 2, \'w\': 4})\\nv = list(c.values())\\nresult = (all(not b.startswith(a) for a in v for b in v if a is not b), all(len(a) > 0 and set(a) <= {\'0\', \'1\'} for a in v), sorted(c))") == (True, True, ["w", "x", "y", "z"])'),
        ("A single character gets 0", 'call("huffman", {"q": 3}) == {"q": "0"}')],
       hints=["Keep a list of trees as tuples `(weight, order, item)`, where item is a character or a pair of items. Sorting finds the two lightest.",
              "Walk the final tree: add 0 going left and 1 going right, and record the code when you reach a character."],
       wrong=['''def huffman(counts):
    order = sorted(counts, key=counts.get, reverse=True)
    return {char: "1" * i + "0" for i, char in enumerate(order)}
'''],
       explain="Giving codes 0, 10, 110 and so on in order of frequency is prefix free, but rarely the shortest. Huffman's greedy merging is provably optimal, and it is still inside ZIP files and JPEG images."),
]

TOPIC = PTopic(
    slug="trees",
    title="Trees",
    short="Binary trees and binary search trees: build, search, traverse, insert and delete.",
    icon="i-network",
    blurb="Work with binary trees made of linked nodes: build them, search them, measure them, walk them in four orders, insert and delete values, and work out expression trees.",
    skills=["Nodes with left and right children", "Recursion on trees", "Searching a binary search tree",
            "Preorder, inorder, postorder and breadth first traversal", "Inserting and deleting values",
            "Expression trees and Reverse Polish"],
    revise=[("Trees and graphs", "/python/trees-and-graphs/"), ("Recursion", "/python/recursion/")],
    minutes=110,
    reminder="""
### Nodes and links

```python
class Node:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left          # None when there is no child
        self.right = right

root = Node(8, Node(3), Node(10))
print(root.value, root.left.value, root.right.value)
print(root.left.left)             # no child here: None
```

### Recursion on a tree

```python
class Node:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right

def size(node):
    if node is None:              # the empty tree
        return 0
    return 1 + size(node.left) + size(node.right)

def inorder(node):                # left, root, right
    if node is None:
        return []
    return inorder(node.left) + [node.value] + inorder(node.right)

root = Node(8, Node(3, Node(1), Node(6)), Node(10))
print(size(root), inorder(root))
```

### The four ways round

| Traversal | Order | For the tree above |
| --- | --- | --- |
| Preorder | root, left, right | 8 3 1 6 10 |
| Inorder | left, root, right | 1 3 6 8 10 |
| Postorder | left, right, root | 1 6 3 10 8 |
| Breadth first | level by level, with a queue | 8 3 10 1 6 |
""",
    exercises=EXERCISES,
)
