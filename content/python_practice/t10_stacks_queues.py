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

Writing something new after an undo clears the redo stack. Use two stacks.""",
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

EXERCISES += [
    Ex("Binary with a stack", "core",
       """Write `to_binary(n)`, which returns the binary digits of a whole number as text, using a stack: push each remainder `n % 2` while dividing n by 2, then pop them all off. Do not use `bin()` or format codes.

```
>>> to_binary(13)
'1101'
```""",
       '''def to_binary(n):
    stack = []
''',
       '''def to_binary(n):
    stack = []
    if n == 0:
        return "0"
    while n > 0:
        stack.append(n % 2)
        n = n // 2
    bits = ""
    while len(stack) > 0:
        bits += str(stack.pop())
    return bits
''',
       [("13 is 1101", 'call("to_binary", 13) == "1101"'),
        ("8 is 1000, and 255 is 11111111", 'call("to_binary", 8) == "1000" and call("to_binary", 255) == "11111111"'),
        ("0 is 0", 'call("to_binary", 0) == "0"'),
        ("Pushes and pops, without bin() or format codes", 'uses(r"\\.append\\s*\\(") and uses(r"\\.pop\\s*\\(") and not uses(r"\\bbin\\s*\\(", r":0?\\d*b\\}", r"\\bformat\\s*\\(")')],
       hints=["The remainders come out last bit first, which is backwards.",
              "A stack reverses them: the last remainder pushed is the first popped."],
       wrong=['''def to_binary(n):
    stack = []
    if n == 0:
        return "0"
    while n > 0:
        stack.append(n % 2)
        n = n // 2
    return "".join(str(b) for b in stack)
'''],
       explain="Reading the remainders in the order they were found gives the bits backwards, 1011 for 13. Reversing a sequence is the stack's classic job."),

    Ex("Remove adjacent pairs", "core",
       """Write `remove_pairs(text)`, which keeps removing pairs of neighbouring letters that are the same until none are left: in abbaca, removing bb leaves aaca, and removing aa leaves ca. Use a stack: for each letter, pop the top if it matches, otherwise push.

```
>>> remove_pairs("abbaca")
'ca'
```""",
       '''def remove_pairs(text):
    stack = []
''',
       '''def remove_pairs(text):
    stack = []
    for char in text:
        if len(stack) > 0 and stack[-1] == char:
            stack.pop()
        else:
            stack.append(char)
    return "".join(stack)
''',
       [("abbaca becomes ca", 'call("remove_pairs", "abbaca") == "ca"'),
        ("Pairs that form after a removal go too: azxxzy becomes ay", 'call("remove_pairs", "azxxzy") == "ay"'),
        ("Everything can vanish: aabb becomes nothing", 'call("remove_pairs", "aabb") == ""'),
        ("Nothing to remove: abc stays abc", 'call("remove_pairs", "abc") == "abc"'),
        ("Three in a row leave one: aaa becomes a", 'call("remove_pairs", "aaa") == "a"')],
       hints=["Look at the top of the stack, `stack[-1]`, before pushing each letter.",
              "If it matches, pop instead of pushing. At the end the stack holds the answer, in order."],
       wrong=['''def remove_pairs(text):
    result = ""
    for i in range(len(text)):
        if i + 1 < len(text) and text[i] == text[i + 1]:
            continue
        if i > 0 and text[i] == text[i - 1]:
            continue
        result += text[i]
    return result
'''],
       explain="One pass looking only at neighbours misses pairs that form after a removal, like the zz in azxxzy. The stack handles those for free, in a single pass."),

    Ex("A queue made of two stacks", "core",
       """Write a class `StackQueue` that behaves as a queue, first in first out, but stores its items in two stacks: new items are pushed onto an inbox; to dequeue, pop from an outbox, first refilling it by popping everything from the inbox if it is empty. Do not use `pop(0)`, `insert` or `deque`.

Methods: `enqueue(item)`, `dequeue()`, which returns `None` if the queue is empty, and `size()`.""",
       '''class StackQueue:
    def __init__(self):
        self.inbox = []
        self.outbox = []
''',
       '''class StackQueue:
    def __init__(self):
        self.inbox = []
        self.outbox = []

    def enqueue(self, item):
        self.inbox.append(item)

    def dequeue(self):
        if len(self.outbox) == 0:
            while len(self.inbox) > 0:
                self.outbox.append(self.inbox.pop())
        if len(self.outbox) == 0:
            return None
        return self.outbox.pop()

    def size(self):
        return len(self.inbox) + len(self.outbox)
''',
       [("First in, first out", 'test("q = StackQueue()\\nfor x in [1, 2, 3]:\\n    q.enqueue(x)\\nresult = [q.dequeue(), q.dequeue(), q.dequeue(), q.dequeue()]") == [1, 2, 3, None]'),
        ("Mixing enqueues and dequeues keeps the order", 'test("q = StackQueue()\\nq.enqueue(\'a\')\\nq.enqueue(\'b\')\\nfirst = q.dequeue()\\nq.enqueue(\'c\')\\nresult = [first, q.dequeue(), q.dequeue()]") == ["a", "b", "c"]'),
        ("size() counts both stacks", 'test("q = StackQueue()\\nq.enqueue(1)\\nq.enqueue(2)\\nq.dequeue()\\nq.enqueue(3)\\nresult = q.size()") == 2'),
        ("Only stack operations", 'not uses(r"\\.pop\\s*\\(\\s*0\\s*\\)", r"\\.insert\\s*\\(", r"\\bdeque\\b")')],
       hints=["Popping everything from one stack onto another reverses it, which turns last in first out into first in first out.",
              "Only refill the outbox when it is empty, or newer items would jump the queue."],
       wrong=['''class StackQueue:
    def __init__(self):
        self.inbox = []
        self.outbox = []

    def enqueue(self, item):
        self.inbox.append(item)

    def dequeue(self):
        while len(self.inbox) > 0:
            self.outbox.append(self.inbox.pop())
        if len(self.outbox) == 0:
            return None
        return self.outbox.pop()

    def size(self):
        return len(self.inbox) + len(self.outbox)
'''],
       explain="Refilling while the outbox still holds older items puts newer ones on top of them. Each item is moved at most twice, so on average every operation is quick."),

    Ex("A double ended queue", "core",
       """A deque, a double ended queue, lets items join and leave at both ends. Write a class `Deque` with `add_front(item)`, `add_back(item)`, `remove_front()` and `remove_back()`, which return `None` when the deque is empty, and `size()`.

```
>>> d = Deque()
>>> d.add_back(1); d.add_back(2); d.add_front(0)
>>> d.remove_front(), d.remove_back()
(0, 2)
```""",
       '''class Deque:
    def __init__(self):
        self.items = []
''',
       '''class Deque:
    def __init__(self):
        self.items = []

    def add_front(self, item):
        self.items.insert(0, item)

    def add_back(self, item):
        self.items.append(item)

    def remove_front(self):
        if len(self.items) == 0:
            return None
        return self.items.pop(0)

    def remove_back(self):
        if len(self.items) == 0:
            return None
        return self.items.pop()

    def size(self):
        return len(self.items)
''',
       [("Adding at both ends, removing from both", 'test("d = Deque()\\nd.add_back(1)\\nd.add_back(2)\\nd.add_front(0)\\nresult = (d.remove_front(), d.remove_back(), d.size())") == (0, 2, 1)'),
        ("Used only at the back, it is a stack", 'test("d = Deque()\\nfor x in \'abc\':\\n    d.add_back(x)\\nresult = [d.remove_back() for i in range(3)]") == ["c", "b", "a"]'),
        ("Back in, front out, it is a queue", 'test("d = Deque()\\nfor x in \'abc\':\\n    d.add_back(x)\\nresult = [d.remove_front() for i in range(3)]") == ["a", "b", "c"]'),
        ("Empty: both ends give None", 'test("d = Deque()\\nresult = (d.remove_front(), d.remove_back(), d.size())") == (None, None, 0)')],
       hints=["`insert(0, item)` adds at the front and `pop(0)` removes from it.",
              "Check for an empty deque before popping."],
       wrong=['''class Deque:
    def __init__(self):
        self.items = []

    def add_front(self, item):
        self.items.append(item)

    def add_back(self, item):
        self.items.insert(0, item)

    def remove_front(self):
        if len(self.items) == 0:
            return None
        return self.items.pop(0)

    def remove_back(self):
        if len(self.items) == 0:
            return None
        return self.items.pop()

    def size(self):
        return len(self.items)
'''],
       explain="A deque can act as a stack or a queue depending on which ends you use. Python's `collections.deque` does both ends quickly, unlike a list's slow `insert(0, ...)`."),

    Ex("Palindromes with a stack and a queue", "core",
       """Write `is_palindrome(text)`, which ignores everything except letters and ignores capitals. Push every letter onto a stack and add it to a queue. Then take letters off both: the stack gives them backwards and the queue forwards, so they all match only for a palindrome.

```
>>> is_palindrome("Step on no pets!")
True
```""",
       '''def is_palindrome(text):
    stack = []
    queue = []
''',
       '''def is_palindrome(text):
    stack = []
    queue = []
    for char in text.lower():
        if char.isalpha():
            stack.append(char)
            queue.append(char)
    while len(stack) > 0:
        if stack.pop() != queue.pop(0):
            return False
    return True
''',
       [("Step on no pets! is a palindrome", 'call("is_palindrome", "Step on no pets!") is True'),
        ("racecar is, rocket is not", 'call("is_palindrome", "racecar") is True and call("is_palindrome", "rocket") is False'),
        ("Capitals, spaces and punctuation are ignored", 'call("is_palindrome", "A man, a plan, a canal: Panama") is True'),
        ("Empty text counts as a palindrome", 'call("is_palindrome", "") is True'),
        ("Uses a stack and a queue", 'uses(r"\\.pop\\s*\\(\\s*\\)") and uses(r"\\.pop\\s*\\(\\s*0\\s*\\)")')],
       hints=["`char.isalpha()` is True only for letters.",
              "`stack.pop()` takes from the end and `queue.pop(0)` from the front."],
       wrong=['''def is_palindrome(text):
    stack = []
    queue = []
    for char in text:
        stack.append(char)
        queue.append(char)
    while len(stack) > 0:
        if stack.pop() != queue.pop(0):
            return False
    return True
'''],
       explain="Without cleaning, the spaces, capitals and punctuation spoil the comparison. The stack reverses and the queue preserves, which is exactly the comparison a palindrome needs."),

    Ex("A stack that knows its minimum", "stretch",
       """Write a class `MinStack` with `push(x)`, `pop()`, `peek()` and `get_min()`, where `get_min()` returns the smallest item on the stack instantly, without searching. Keep a second stack holding the minimum so far at each level. Do not use `min()`.

```
>>> s = MinStack()
>>> s.push(5); s.push(2); s.push(8)
>>> s.get_min()
2
>>> s.pop(); s.pop()
>>> s.get_min()
5
```""",
       '''class MinStack:
    def __init__(self):
        self.items = []
        self.mins = []
''',
       '''class MinStack:
    def __init__(self):
        self.items = []
        self.mins = []

    def push(self, x):
        self.items.append(x)
        if len(self.mins) == 0 or x < self.mins[-1]:
            self.mins.append(x)
        else:
            self.mins.append(self.mins[-1])

    def pop(self):
        self.mins.pop()
        return self.items.pop()

    def peek(self):
        return self.items[-1]

    def get_min(self):
        return self.mins[-1]
''',
       [("The minimum follows pushes", 'test("s = MinStack()\\nout = []\\nfor x in [5, 2, 8, 1]:\\n    s.push(x)\\n    out.append(s.get_min())\\nresult = out") == [5, 2, 2, 1]'),
        ("Popping brings back the earlier minimum", 'test("s = MinStack()\\nfor x in [5, 2, 8, 1]:\\n    s.push(x)\\nout = []\\nfor i in range(3):\\n    s.pop()\\n    out.append(s.get_min())\\nresult = out") == [2, 2, 5]'),
        ("Repeated minimums are handled", 'test("s = MinStack()\\nfor x in [3, 1, 1]:\\n    s.push(x)\\ns.pop()\\nresult = s.get_min()") == 1'),
        ("pop and peek work as usual", 'test("s = MinStack()\\ns.push(4)\\ns.push(9)\\nresult = (s.peek(), s.pop(), s.peek())") == (9, 9, 4)'),
        ("No min()", 'not uses(r"\\bmin\\s*\\(", r"\\bsorted\\s*\\(")')],
       hints=["Each time you push x, also push onto the second stack the smaller of x and the minimum below it.",
              "Pop both stacks together, so the top of the second stack is always the current minimum."],
       wrong=['''class MinStack:
    def __init__(self):
        self.items = []
        self.smallest = None

    def push(self, x):
        self.items.append(x)
        if self.smallest is None or x < self.smallest:
            self.smallest = x

    def pop(self):
        return self.items.pop()

    def peek(self):
        return self.items[-1]

    def get_min(self):
        return self.smallest
'''],
       explain="One variable forgets the earlier minimum when the smallest item is popped. Storing the minimum at every level costs a little memory and makes `get_min` take the same time however big the stack."),

    Ex("Next bigger number", "stretch",
       """Write `next_bigger(numbers)`, which returns a list giving, for each number, the next number to its right that is bigger, or `-1` if there is none. Use a stack of positions still waiting for a bigger number, so it handles 10,000 numbers quickly.

```
>>> next_bigger([4, 1, 2, 7, 3])
[7, 2, 7, -1, -1]
```""",
       '''def next_bigger(numbers):
    result = [-1] * len(numbers)
    waiting = []      # positions still looking for a bigger number
''',
       '''def next_bigger(numbers):
    result = [-1] * len(numbers)
    waiting = []
    for i, n in enumerate(numbers):
        while len(waiting) > 0 and numbers[waiting[-1]] < n:
            result[waiting.pop()] = n
        waiting.append(i)
    return result
''',
       [("`[4, 1, 2, 7, 3]` gives `[7, 2, 7, -1, -1]`", 'call("next_bigger", [4, 1, 2, 7, 3]) == [7, 2, 7, -1, -1]'),
        ("Falling numbers have no bigger one", 'call("next_bigger", [9, 5, 2]) == [-1, -1, -1]'),
        ("Equal numbers are not bigger", 'call("next_bigger", [2, 2, 3]) == [3, 3, -1]'),
        ("An empty list gives an empty list", 'call("next_bigger", []) == []'),
        ("Fast on 10,000 numbers", 'test("nums_ = list(range(10000, 0, -1)) + [30000]\\nr = next_bigger(nums_)\\nresult = (r[0], r[9999], r[-1])") == (30000, 30000, -1)')],
       hints=["Keep a stack of the positions of numbers that have not yet found a bigger one.",
              "When a new number arrives, it is the answer for every waiting number smaller than it: pop them and record it."],
       wrong=['''def next_bigger(numbers):
    result = []
    for i in range(len(numbers)):
        found = -1
        for j in range(i + 1, len(numbers)):
            if numbers[j] > numbers[i]:
                found = numbers[j]
                break
        result.append(found)
    return result
'''],
       explain="Checking to the right of every number takes about 50 million steps for 10,000 falling numbers. With the stack each position is pushed and popped once, a monotonic stack."),

    Ex("Matching HTML tags", "stretch",
       """In HTML, a tag such as `<b>` must be closed by `</b>` before the tag outside it is closed. Write `tags_match(html)`, which returns `True` if every tag is closed in the right order. Tags have no spaces or attributes, tags ending in `/>`, such as `<br/>`, need no closing tag, and text between tags is ignored.

```
>>> tags_match("<p><b>hi</b></p>"), tags_match("<p><b>hi</p></b>")
(True, False)
```""",
       '''def tags_match(html):
    stack = []
''',
       '''def tags_match(html):
    stack = []
    i = html.find("<")
    while i != -1:
        j = html.find(">", i)
        tag = html[i + 1:j]
        if tag.endswith("/"):
            pass
        elif tag.startswith("/"):
            if len(stack) == 0 or stack.pop() != tag[1:]:
                return False
        else:
            stack.append(tag)
        i = html.find("<", j)
    return len(stack) == 0
''',
       [("Correctly nested tags match", 'call("tags_match", "<p><b>hi</b></p>") is True and call("tags_match", "<ul><li>a</li><li>b</li></ul>") is True'),
        ("Tags closed in the wrong order do not", 'call("tags_match", "<p><b>hi</p></b>") is False'),
        ("A tag left open, or closed when none is open, does not", 'call("tags_match", "<div>") is False and call("tags_match", "</p>") is False'),
        ("Tags ending in /> need no closing tag", 'call("tags_match", "<p>a<br/>b</p>") is True'),
        ("Text with no tags matches", 'call("tags_match", "just text") is True')],
       hints=["Find each tag between `<` and `>`. An opening tag is pushed; a closing tag must match the tag popped off the top.",
              "At the end the stack must be empty, or some tag was never closed."],
       wrong=['''def tags_match(html):
    opened = html.count("<") - html.count("</") - html.count("/>")
    closed = html.count("</")
    return opened == closed
'''],
       explain="Counting opening and closing tags cannot tell `<p><b></p></b>` from the right order. Browsers and code editors use a stack exactly like this to check and colour nested tags."),

    Ex("Reverse Polish to ordinary", "stretch",
       """Write `rpn_to_infix(expression)`, which turns a Reverse Polish expression, tokens separated by spaces with the operators `+`, `-`, `*` and `/`, into an ordinary one with brackets round every operation. Use a stack of strings: a number is pushed; an operator pops two strings and pushes them joined with brackets.

```
>>> rpn_to_infix("3 4 + 2 *")
'((3 + 4) * 2)'
```""",
       '''def rpn_to_infix(expression):
    stack = []
''',
       '''def rpn_to_infix(expression):
    stack = []
    for token in expression.split():
        if token in ["+", "-", "*", "/"]:
            right = stack.pop()
            left = stack.pop()
            stack.append("(" + left + " " + token + " " + right + ")")
        else:
            stack.append(token)
    return stack.pop()
''',
       [("3 4 + 2 * becomes ((3 + 4) * 2)", 'call("rpn_to_infix", "3 4 + 2 *") == "((3 + 4) * 2)"'),
        ("The left operand stays on the left: 10 4 minus", 'call("rpn_to_infix", "10 4 -") == "(10 - 4)"'),
        ("A longer one", 'call("rpn_to_infix", "5 1 2 + 4 * + 3 -") == "((5 + ((1 + 2) * 4)) - 3)"'),
        ("A single number has no brackets", 'call("rpn_to_infix", "42") == "42"')],
       hints=["The first string popped is the right hand side, just as in a Reverse Polish calculator.",
              "Push the joined string back, so it can be part of a bigger expression."],
       wrong=['''def rpn_to_infix(expression):
    stack = []
    for token in expression.split():
        if token in ["+", "-", "*", "/"]:
            left = stack.pop()
            right = stack.pop()
            stack.append("(" + left + " " + token + " " + right + ")")
        else:
            stack.append(token)
    return stack.pop()
'''],
       explain="This is the Reverse Polish calculator again, but pushing text instead of numbers. Popping in the wrong order turns 10 minus 4 into 4 minus 10."),

    Ex("A day at the bank", "stretch",
       """Customers arrive at a bank and are served in arrival order. Write `bank(customers, tellers=1)`, where customers is a list of `(arrival minute, minutes to serve)` pairs in arrival order. Each customer goes to whichever teller is free first, and waits if none is free yet. Return the mean wait, rounded to 2 decimal places, and the longest wait, as a tuple, or `(0, 0)` if there are no customers.

```
>>> bank([(0, 5), (1, 3), (2, 4)])
(3.33, 6)
```""",
       '''def bank(customers, tellers=1):
    free = [0] * tellers      # the minute each teller is next free
    queue = list(customers)
    waits = []
''',
       '''def bank(customers, tellers=1):
    free = [0] * tellers
    queue = list(customers)
    waits = []
    while len(queue) > 0:
        arrive, service = queue.pop(0)
        t = free.index(min(free))
        start = max(arrive, free[t])
        waits.append(start - arrive)
        free[t] = start + service
    if len(waits) == 0:
        return (0, 0)
    return (round(sum(waits) / len(waits), 2), max(waits))
''',
       [("One teller: waits of 0, 4 and 6", 'call("bank", [(0, 5), (1, 3), (2, 4)]) == (3.33, 6)'),
        ("Two tellers share the queue", 'call("bank", [(0, 5), (0, 3), (1, 4), (2, 1)], 2) == (1.25, 3)'),
        ("Nobody waits when customers arrive after the last one has gone", 'call("bank", [(0, 2), (10, 3)]) == (0, 0)'),
        ("No customers", 'call("bank", []) == (0, 0)'),
        ("More tellers never make it worse", 'test("c = [(0, 4), (1, 4), (2, 4), (3, 4), (4, 4)]\\nresult = (bank(c, 1), bank(c, 2), bank(c, 5))") == ((6.0, 12), (1.6, 4), (0.0, 0))')],
       hints=["Keep the minute each teller is next free. The next customer goes to the teller with the smallest free time.",
              "They start at the later of their arrival and that teller's free time; the wait is start minus arrival."],
       wrong=['''def bank(customers, tellers=1):
    free = [0] * tellers
    queue = list(customers)
    waits = []
    while len(queue) > 0:
        arrive, service = queue.pop(0)
        t = free.index(min(free))
        start = free[t]
        waits.append(start - arrive)
        free[t] = start + service
    if len(waits) == 0:
        return (0, 0)
    return (round(sum(waits) / len(waits), 2), max(waits))
'''],
       explain="Starting at the teller's free time ignores customers who arrive after the teller is free, giving negative waits. Simulations like this decide how many tills a shop needs at its busiest times."),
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
