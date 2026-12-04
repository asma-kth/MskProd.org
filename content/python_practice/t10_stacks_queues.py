"""Practice 10: stacks and queues."""
from . import Ex, PTopic

EXERCISES = [
    Ex("Reverse with a stack", "warm",
       """Write a function `reverse_text(text)` that reverses text using a stack. Push every character onto a list with `append`, then `pop` them off one at a time to build the answer. Do not use slicing or `reversed`.

```
>>> reverse_text("stack")
'kcats'
```""",
       '''def reverse_text(text):
    stack = []
''',
       '''def reverse_text(text):
    stack = []
    for char in text:
        stack.append(char)
    answer = ""
    while len(stack) > 0:
        answer += stack.pop()
    return answer
''',
       [("reverse_text(\"stack\") returns kcats", 'call("reverse_text", "stack") == "kcats"'),
        ("Works for an empty string and a single letter", 'call("reverse_text", "") == "" and call("reverse_text", "a") == "a"'),
        ("Pushes and pops, with no slicing or reversed", 'uses(r"\\.append\\s*\\(") and uses(r"\\.pop\\s*\\(") and not uses(r"::", r"\\breversed\\s*\\(")')],
       hints=["The last character pushed is the first one popped, so the letters come off backwards.",
              "Keep popping while the stack is not empty: `while len(stack) > 0:`."],
       wrong=['''def reverse_text(text):
    return text[::-1]
'''],
       explain="A stack is last in, first out, so pushing a sequence and popping it all reverses it. This is how undo works, and how a computer remembers where to return after a function call."),

    Ex("A Stack class", "warm",
       """Write a class `Stack` with a maximum size, `capacity`. It has these methods:

- `push(item)` puts item on the top and returns `True`, or returns `False` if the stack is full
- `pop()` removes and returns the top item, or returns `None` if the stack is empty
- `peek()` returns the top item without removing it, or `None` if the stack is empty
- `is_empty()`, `is_full()` and `size()`""",
       '''class Stack:
    def __init__(self, capacity):
        self.items = []
        self.capacity = capacity
''',
       '''class Stack:
    def __init__(self, capacity):
        self.items = []
        self.capacity = capacity

    def is_empty(self):
        return len(self.items) == 0

    def is_full(self):
        return len(self.items) == self.capacity

    def size(self):
        return len(self.items)

    def push(self, item):
        if self.is_full():
            return False
        self.items.append(item)
        return True

    def pop(self):
        if self.is_empty():
            return None
        return self.items.pop()

    def peek(self):
        if self.is_empty():
            return None
        return self.items[-1]
''',
       [("Last in, first out: push 1, 2, 3 then pop gives 3, 2, 1", 'test("s = Stack(5)\\nfor x in [1, 2, 3]:\\n    s.push(x)\\nresult = [s.pop(), s.pop(), s.pop()]") == [3, 2, 1]'),
        ("peek() shows the top without removing it", 'test("s = Stack(5)\\ns.push(\'a\')\\ns.push(\'b\')\\nresult = (s.peek(), s.size())") == ("b", 2)'),
        ("An empty stack: pop() and peek() give None", 'test("s = Stack(3)\\nresult = (s.pop(), s.peek(), s.is_empty())") == (None, None, True)'),
        ("A full stack refuses another push", 'test("s = Stack(2)\\nresult = (s.push(1), s.push(2), s.push(3), s.is_full(), s.size())") == (True, True, False, True, 2)')],
       hints=["The top of the stack is the end of the list: `self.items[-1]`.",
              "Write `is_empty` and `is_full` first, then use them in `push`, `pop` and `peek`."],
       explain="Checking for empty and full before every operation stops stack underflow and stack overflow, the two classic stack errors."),

    Ex("A Queue class", "warm",
       """Write a class `Queue`, first in, first out, with these methods:

- `enqueue(item)` adds item to the back
- `dequeue()` removes and returns the item at the front, or `None` if the queue is empty
- `front()` returns the front item without removing it, or `None` if the queue is empty
- `is_empty()` and `size()`""",
       '''class Queue:
    def __init__(self):
        self.items = []
''',
       '''class Queue:
    def __init__(self):
        self.items = []

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        if self.is_empty():
            return None
        return self.items.pop(0)

    def front(self):
        if self.is_empty():
            return None
        return self.items[0]
''',
       [("First in, first out: a, b, c come out as a, b, c", 'test("q = Queue()\\nfor x in [\'a\', \'b\', \'c\']:\\n    q.enqueue(x)\\nresult = [q.dequeue(), q.dequeue(), q.dequeue()]") == ["a", "b", "c"]'),
        ("front() shows the next item without removing it", 'test("q = Queue()\\nq.enqueue(1)\\nq.enqueue(2)\\nresult = (q.front(), q.size())") == (1, 2)'),
        ("An empty queue: dequeue() and front() give None", 'test("q = Queue()\\nresult = (q.dequeue(), q.front(), q.is_empty())") == (None, None, True)'),
        ("Joining and leaving in any order", 'test("q = Queue()\\nq.enqueue(1)\\nq.enqueue(2)\\nq.dequeue()\\nq.enqueue(3)\\nresult = [q.dequeue(), q.dequeue(), q.is_empty()]") == [2, 3, True]')],
       hints=["Items join at the end of the list and leave from index 0.",
              "`self.items.pop(0)` removes and returns the first item."],
       wrong=['''class Queue:
    def __init__(self):
        self.items = []

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        if self.is_empty():
            return None
        return self.items.pop()

    def front(self):
        if self.is_empty():
            return None
        return self.items[0]
'''],
       explain="`pop()` with no index takes from the end, which would make a stack. A queue must take from the other end to that where items join."),

    Ex("Balanced brackets", "core",
       """Write a function `balanced(text)` that returns `True` if every bracket in text, `( )`, `[ ]` or `{ }`, is closed by the matching kind in the right order. Other characters are ignored.

```
>>> balanced("print(values[0])")
True
>>> balanced("([)]")
False
```""",
       '''def balanced(text):
    pass
''',
       '''def balanced(text):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for char in text:
        if char in "([{":
            stack.append(char)
        elif char in pairs:
            if len(stack) == 0 or stack.pop() != pairs[char]:
                return False
    return len(stack) == 0
''',
       [("Balanced text gives True, including empty text", 'call("balanced", "(a[b]{c})") is True and call("balanced", "") is True and call("balanced", "f(x) + [y]") is True'),
        ("Brackets closed in the wrong order give False", 'call("balanced", "([)]") is False'),
        ("A bracket left open gives False", 'call("balanced", "((x)") is False'),
        ("A closing bracket with nothing open gives False", 'call("balanced", "x)(") is False and call("balanced", "}") is False')],
       hints=["Push each opening bracket. At a closing bracket, pop and check it is the matching opener.",
              "Two more ways to fail: a closing bracket arrives when the stack is empty, or brackets are still on the stack at the end."],
       wrong=['''def balanced(text):
    return text.count("(") == text.count(")") and text.count("[") == text.count("]") and text.count("{") == text.count("}")
'''],
       explain="Counting is not enough: `([)]` has the right numbers of each bracket but in the wrong order. The stack remembers which bracket must close next, which is how compilers check your code."),

    Ex("Hot potato", "core",
       """Children stand in a queue. The potato is passed `passes` times: each pass, the child at the front moves to the back. Then the child at the front is out. This repeats until one child is left.

Write a function `hot_potato(names, passes)` that returns the winner's name, without changing the list it is given.

```
>>> hot_potato(["Ann", "Ben", "Cat", "Dan", "Eve"], 3)
'Ann'
```""",
       '''def hot_potato(names, passes):
    queue = list(names)
''',
       '''def hot_potato(names, passes):
    queue = list(names)
    while len(queue) > 1:
        for i in range(passes):
            queue.append(queue.pop(0))
        queue.pop(0)
    return queue[0]
''',
       [("Five children and 3 passes: Ann wins", 'call("hot_potato", ["Ann", "Ben", "Cat", "Dan", "Eve"], 3) == "Ann"'),
        ("Six children and 1 pass: E wins", 'call("hot_potato", ["A", "B", "C", "D", "E", "F"], 1) == "E"'),
        ("With 0 passes the last child wins, and one child wins at once", 'call("hot_potato", ["A", "B", "C"], 0) == "C" and call("hot_potato", ["Solo"], 5) == "Solo"'),
        ("The list passed in is not changed", 'test("kids = [\'A\', \'B\', \'C\']\\nhot_potato(kids, 1)\\nresult = kids") == ["A", "B", "C"]')],
       hints=["One pass is a dequeue followed by an enqueue: `queue.append(queue.pop(0))`.",
              "`list(names)` makes a copy, so the caller's list is safe."],
       wrong=['''def hot_potato(names, passes):
    queue = list(names)
    while len(queue) > 1:
        for i in range(passes):
            queue.append(queue.pop(0))
        queue.pop()
    return queue[0]
'''],
       explain="Queues model anything that takes turns: printers, game players, customers and the tasks an operating system shares the processor between."),

    Ex("A circular queue", "core",
       """A circular queue keeps its items in a list of fixed size. When the back reaches the end of the list it wraps round to the start, reusing the places freed at the front.

Write a class `CircularQueue(capacity)` that uses the attributes in the starter: `items` (the fixed list), `front` (the index of the front item) and `count` (how many items are waiting). It has these methods:

- `enqueue(item)` stores item at index `(front + count) % capacity` and returns `True`, or returns `False` if the queue is full
- `dequeue()` removes and returns the front item, or returns `None` if the queue is empty
- `is_empty()` and `is_full()`

Never append to or pop from `items`: its length must stay equal to the capacity.""",
       '''class CircularQueue:
    def __init__(self, capacity):
        self.capacity = capacity
        self.items = [None] * capacity
        self.front = 0
        self.count = 0
''',
       '''class CircularQueue:
    def __init__(self, capacity):
        self.capacity = capacity
        self.items = [None] * capacity
        self.front = 0
        self.count = 0

    def is_empty(self):
        return self.count == 0

    def is_full(self):
        return self.count == self.capacity

    def enqueue(self, item):
        if self.is_full():
            return False
        rear = (self.front + self.count) % self.capacity
        self.items[rear] = item
        self.count += 1
        return True

    def dequeue(self):
        if self.is_empty():
            return None
        item = self.items[self.front]
        self.items[self.front] = None
        self.front = (self.front + 1) % self.capacity
        self.count -= 1
        return item
''',
       [("First in, first out", 'test("q = CircularQueue(4)\\nq.enqueue(\'a\')\\nq.enqueue(\'b\')\\nresult = [q.dequeue(), q.dequeue(), q.dequeue()]") == ["a", "b", None]'),
        ("A full queue refuses another item", 'test("q = CircularQueue(2)\\nresult = (q.enqueue(1), q.enqueue(2), q.enqueue(3), q.is_full())") == (True, True, False, True)'),
        ("Wraps round: the fourth item goes back in place 0", 'test("q = CircularQueue(3)\\nfor x in [1, 2, 3]:\\n    q.enqueue(x)\\nq.dequeue()\\nq.enqueue(4)\\nresult = (q.items[0], len(q.items))") == (4, 3)'),
        ("Keeps going round and round in the right order", 'test("q = CircularQueue(3)\\nout = []\\nfor x in range(1, 9):\\n    q.enqueue(x)\\n    if x % 2 == 0:\\n        out.append(q.dequeue())\\n        out.append(q.dequeue())\\nresult = (out, q.is_empty(), len(q.items))") == ([1, 2, 3, 4, 5, 6, 7, 8], True, 3)')],
       hints=["The `%` operator does the wrapping: `(front + 1) % capacity` goes from the last index back to 0.",
              "In `dequeue`, read `items[front]` first, then move `front` on and take 1 off `count`."],
       wrong=['''class CircularQueue:
    def __init__(self, capacity):
        self.capacity = capacity
        self.items = [None] * capacity
        self.front = 0
        self.count = 0

    def is_empty(self):
        return self.count == 0

    def is_full(self):
        return self.count == self.capacity

    def enqueue(self, item):
        if self.is_full():
            return False
        self.items[self.count] = item
        self.count += 1
        return True

    def dequeue(self):
        if self.is_empty():
            return None
        item = self.items[self.front]
        self.front = (self.front + 1) % self.capacity
        self.count -= 1
        return item
'''],
       explain="A linear queue in a fixed array runs out of room at the end even when the front is empty. Wrapping round with `%` reuses that space, and nothing ever has to shuffle along."),

    Ex("A priority queue", "core",
       """In a priority queue every item has a priority, and the most urgent item leaves first: priority 1 before priority 2, and so on. Items with the same priority leave in the order they arrived.

Write a class `PriorityQueue` with methods `enqueue(item, priority)`, `dequeue()`, which returns `None` if the queue is empty, and `size()`.

```
>>> q = PriorityQueue()
>>> q.enqueue("cold", 3)
>>> q.enqueue("broken arm", 1)
>>> q.dequeue()
'broken arm'
```""",
       '''class PriorityQueue:
    def __init__(self):
        self.items = []
''',
       '''class PriorityQueue:
    def __init__(self):
        self.items = []

    def enqueue(self, item, priority):
        position = len(self.items)
        while position > 0 and self.items[position - 1][1] > priority:
            position -= 1
        self.items.insert(position, (item, priority))

    def dequeue(self):
        if len(self.items) == 0:
            return None
        return self.items.pop(0)[0]

    def size(self):
        return len(self.items)
''',
       [("The most urgent item leaves first", 'test("q = PriorityQueue()\\nq.enqueue(\'cold\', 3)\\nq.enqueue(\'broken arm\', 1)\\nq.enqueue(\'cut\', 2)\\nresult = [q.dequeue(), q.dequeue(), q.dequeue()]") == ["broken arm", "cut", "cold"]'),
        ("Equal priorities leave in the order they arrived", 'test("q = PriorityQueue()\\nfor item, p in [(\'a\', 2), (\'b\', 1), (\'c\', 2), (\'d\', 1)]:\\n    q.enqueue(item, p)\\nresult = [q.dequeue() for i in range(4)]") == ["b", "d", "a", "c"]'),
        ("An empty queue gives None, and size() counts", 'test("q = PriorityQueue()\\nfirst = q.dequeue()\\nq.enqueue(\'x\', 5)\\nq.enqueue(\'y\', 5)\\nresult = (first, q.size())") == (None, 2)'),
        ("Items can arrive between dequeues", 'test("q = PriorityQueue()\\nq.enqueue(\'a\', 2)\\nq.enqueue(\'b\', 3)\\nout = [q.dequeue()]\\nq.enqueue(\'c\', 1)\\nout.append(q.dequeue())\\nout.append(q.dequeue())\\nresult = out") == ["a", "c", "b"]')],
       hints=["Keep the list in order. Store pairs `(item, priority)` and insert each new pair in the right place.",
              "A new item goes after everything with the same or a more urgent priority."],
       wrong=['''class PriorityQueue:
    def __init__(self):
        self.items = []

    def enqueue(self, item, priority):
        position = len(self.items)
        while position > 0 and self.items[position - 1][1] >= priority:
            position -= 1
        self.items.insert(position, (item, priority))

    def dequeue(self):
        if len(self.items) == 0:
            return None
        return self.items.pop(0)[0]

    def size(self):
        return len(self.items)
'''],
       explain="Using `>=` instead of `>` would let a new item jump ahead of older items with the same priority, which is unfair in a hospital queue."),

    Ex("Undo and redo", "challenge",
       """Write a class `Editor` whose attribute `text` starts empty, with three methods:

- `write(words)` adds words to the end of the text
- `undo()` takes off the last piece written; with nothing to undo, it does nothing
- `redo()` puts back the last piece undone; with nothing to redo, it does nothing

Writing something new after an undo clears everything that could have been redone, just like a real editor. Use two stacks.""",
       '''class Editor:
    def __init__(self):
        self.text = ""
        self.undo_stack = []
        self.redo_stack = []

    def write(self, words):
        self.text += words
''',
       '''class Editor:
    def __init__(self):
        self.text = ""
        self.undo_stack = []
        self.redo_stack = []

    def write(self, words):
        self.text += words
        self.undo_stack.append(words)
        self.redo_stack = []

    def undo(self):
        if len(self.undo_stack) > 0:
            words = self.undo_stack.pop()
            self.text = self.text[:len(self.text) - len(words)]
            self.redo_stack.append(words)

    def redo(self):
        if len(self.redo_stack) > 0:
            words = self.redo_stack.pop()
            self.text += words
            self.undo_stack.append(words)
''',
       [("write() adds to the text", 'test("e = Editor()\\ne.write(\'Hello\')\\ne.write(\' world\')\\nresult = e.text") == "Hello world"'),
        ("undo() takes pieces off, then does nothing", 'test("e = Editor()\\ne.write(\'Hello\')\\ne.write(\' world\')\\nout = []\\nfor i in range(3):\\n    e.undo()\\n    out.append(e.text)\\nresult = out") == ["Hello", "", ""]'),
        ("redo() puts pieces back in order, then does nothing", 'test("e = Editor()\\ne.write(\'a\')\\ne.write(\'b\')\\ne.undo()\\ne.undo()\\nout = []\\nfor i in range(3):\\n    e.redo()\\n    out.append(e.text)\\nresult = out") == ["a", "ab", "ab"]'),
        ("Writing after an undo clears the redo stack", 'test("e = Editor()\\ne.write(\'a\')\\ne.write(\'b\')\\ne.undo()\\ne.write(\'c\')\\ne.redo()\\nresult = e.text") == "ac"')],
       hints=["`write` pushes the words onto the undo stack. `undo` pops from it and pushes onto the redo stack.",
              "`redo` does the opposite: pop from the redo stack, add the words back, and push them onto the undo stack."],
       wrong=['''class Editor:
    def __init__(self):
        self.text = ""
        self.undo_stack = []
        self.redo_stack = []

    def write(self, words):
        self.text += words
        self.undo_stack.append(words)

    def undo(self):
        if len(self.undo_stack) > 0:
            words = self.undo_stack.pop()
            self.text = self.text[:len(self.text) - len(words)]
            self.redo_stack.append(words)

    def redo(self):
        if len(self.redo_stack) > 0:
            words = self.redo_stack.pop()
            self.text += words
            self.undo_stack.append(words)
'''],
       explain="Each stack holds the history in one direction. Forgetting to clear the redo stack lets old, undone text come back after new writing."),

    Ex("Reverse Polish calculator", "challenge",
       """In Reverse Polish notation each operator comes after its two numbers, so `3 4 +` means 3 + 4 and no brackets are ever needed.

Write a function `evaluate(expression)` for expressions whose tokens are separated by spaces: whole numbers and the operators `+`, `-`, `*` and `/`. Use a stack: push each number; at an operator, pop two numbers, work out the answer and push it.

```
>>> evaluate("5 1 2 + 4 * + 3 -")
14
```""",
       '''def evaluate(expression):
    stack = []
    for token in expression.split():
        pass
''',
       '''def evaluate(expression):
    stack = []
    for token in expression.split():
        if token in ["+", "-", "*", "/"]:
            right = stack.pop()
            left = stack.pop()
            match token:
                case "+":
                    stack.append(left + right)
                case "-":
                    stack.append(left - right)
                case "*":
                    stack.append(left * right)
                case "/":
                    stack.append(left / right)
        else:
            stack.append(int(token))
    return stack.pop()
''',
       [("3 4 + is 7, and 2 3 4 * + is 14", 'call("evaluate", "3 4 +") == 7 and call("evaluate", "2 3 4 * +") == 14'),
        ("Order matters: `10 4 -` is 6 and `12 3 /` is 4", 'call("evaluate", "10 4 -") == 6 and call("evaluate", "12 3 /") == 4'),
        ("A long expression gives 14", 'call("evaluate", "5 1 2 + 4 * + 3 -") == 14'),
        ("A single number is its own answer", 'call("evaluate", "42") == 42')],
       hints=["The first number popped is the right hand one: for `10 4 -`, pop 4, then pop 10, and work out 10 minus 4.",
              "At the end, the answer is the only thing left on the stack."],
       wrong=['''def evaluate(expression):
    stack = []
    for token in expression.split():
        if token in ["+", "-", "*", "/"]:
            left = stack.pop()
            right = stack.pop()
            match token:
                case "+":
                    stack.append(left + right)
                case "-":
                    stack.append(left - right)
                case "*":
                    stack.append(left * right)
                case "/":
                    stack.append(left / right)
        else:
            stack.append(int(token))
    return stack.pop()
'''],
       explain="Reverse Polish needs no brackets and no rules of precedence, so a machine can work it out with one simple loop and a stack."),

    Ex("Infix to Reverse Polish", "challenge",
       """Write a function `to_rpn(expression)` that turns an ordinary expression into Reverse Polish. Tokens are separated by spaces: numbers, the operators `+`, `-`, `*` and `/`, and brackets. `*` and `/` are done before `+` and `-`, and operators of equal rank work left to right. Return the tokens joined by single spaces.

```
>>> to_rpn("( 3 + 4 ) * 2")
'3 4 + 2 *'
```

Use the shunting yard algorithm:

- a number goes straight to the output
- an operator first pops to the output every operator on the stack of the same or higher rank, stopping at a `(`, and is then pushed
- `(` is pushed; `)` pops operators to the output until the `(`, which is thrown away
- at the end, pop everything left to the output""",
       '''def to_rpn(expression):
    rank = {"+": 1, "-": 1, "*": 2, "/": 2}
    output = []
    stack = []
''',
       '''def to_rpn(expression):
    rank = {"+": 1, "-": 1, "*": 2, "/": 2}
    output = []
    stack = []
    for token in expression.split():
        if token in rank:
            while len(stack) > 0 and stack[-1] != "(" and rank[stack[-1]] >= rank[token]:
                output.append(stack.pop())
            stack.append(token)
        elif token == "(":
            stack.append(token)
        elif token == ")":
            while stack[-1] != "(":
                output.append(stack.pop())
            stack.pop()
        else:
            output.append(token)
    while len(stack) > 0:
        output.append(stack.pop())
    return " ".join(output)
''',
       [("Times before plus", 'call("to_rpn", "3 + 4 * 2") == "3 4 2 * +" and call("to_rpn", "3 * 4 + 2") == "3 4 * 2 +"'),
        ("Brackets come first", 'call("to_rpn", "( 3 + 4 ) * 2") == "3 4 + 2 *"'),
        ("Equal ranks work left to right", 'call("to_rpn", "8 - 3 - 2") == "8 3 - 2 -" and call("to_rpn", "8 / 4 * 2") == "8 4 / 2 *"'),
        ("A mixture of everything", 'call("to_rpn", "1 + 2 * ( 3 - 4 ) / 5") == "1 2 3 4 - * 5 / +"')],
       hints=["Check `rank[stack[-1]] >= rank[token]`, and stop popping when you reach a `(`.",
              "`\" \".join(output)` joins a list of tokens with spaces."],
       wrong=['''def to_rpn(expression):
    rank = {"+": 1, "-": 1, "*": 2, "/": 2}
    output = []
    stack = []
    for token in expression.split():
        if token in rank:
            while len(stack) > 0 and stack[-1] != "(" and rank[stack[-1]] > rank[token]:
                output.append(stack.pop())
            stack.append(token)
        elif token == "(":
            stack.append(token)
        elif token == ")":
            while stack[-1] != "(":
                output.append(stack.pop())
            stack.pop()
        else:
            output.append(token)
    while len(stack) > 0:
        output.append(stack.pop())
    return " ".join(output)
'''],
       explain="With `>` instead of `>=`, `8 - 3 - 2` would become `8 3 2 - -`, which means 8 minus 1. Equal ranks must leave the stack first so the expression works left to right."),
]

TOPIC = PTopic(
    slug="stacks-and-queues",
    title="Stacks and Queues",
    short="Last in first out, first in first out, circular and priority queues, Reverse Polish.",
    icon="i-layers",
    blurb="Build stacks and queues from scratch and use them: undo, bracket checking, circular and priority queues, and evaluating expressions in Reverse Polish notation.",
    skills=["Stack operations: push, pop, peek, empty and full", "Queue operations: enqueue, dequeue and front",
            "Circular queues with wrapping pointers", "Priority queues",
            "Using stacks for undo and bracket matching", "Reverse Polish notation and the shunting yard algorithm"],
    revise=[("Stacks and queues", "/python/stacks-and-queues/")],
    minutes=100,
    reminder="""
### Stacks: last in, first out

```python
stack = []
stack.append("a")          # push
stack.append("b")
print(stack[-1])           # peek: b
print(stack.pop())         # pop: b
print(len(stack) == 0)     # empty? False
```

### Queues: first in, first out

```python
queue = []
queue.append("first")      # enqueue at the back
queue.append("second")
print(queue.pop(0))        # dequeue from the front: first
print(queue[0])            # the next in line: second
```

### Wrapping round with %

```python
capacity = 5
rear = 4
rear = (rear + 1) % capacity    # past the end, back to 0
print(rear)
```
""",
    exercises=EXERCISES,
)
