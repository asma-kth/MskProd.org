"""Practice 9: object oriented programming."""
from . import Ex, PTopic

EXERCISES = [
    Ex("A Dog class", "warm",
       """Write a class `Dog`. Its constructor takes a name and an age and stores them as the attributes `name` and `age`. Its method `bark()` returns the text `NAME says Woof!`.

```
>>> rex = Dog("Rex", 3)
>>> rex.age
3
>>> rex.bark()
'Rex says Woof!'
```""",
       '''class Dog:
    def __init__(self, name, age):
        pass
''',
       '''class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def bark(self):
        return f"{self.name} says Woof!"
''',
       [("Stores the name and the age", 'test("d = Dog(\'Rex\', 3)\\nresult = (d.name, d.age)") == ("Rex", 3)'),
        ("bark() returns Rex says Woof!", 'test("result = Dog(\'Rex\', 3).bark()") == "Rex says Woof!"'),
        ("Two dogs keep their own names", 'test("a = Dog(\'Ace\', 1)\\nb = Dog(\'Bo\', 2)\\nresult = (a.bark(), b.bark())") == ("Ace says Woof!", "Bo says Woof!")')],
       hints=["Inside `__init__`, `self.name = name` stores the parameter in the object.",
              "A method takes `self` first: `def bark(self):`, and uses `self.name` inside."],
       explain="`self` is the object the method was called on, so each dog's method sees its own name."),

    Ex("A tally counter", "warm",
       """Write a class `Counter` whose attribute `value` starts at 0. Its method `click()` adds 1, and `reset()` sets it back to 0.

```
>>> c = Counter()
>>> c.click()
>>> c.click()
>>> c.value
2
```""",
       '''class Counter:
    def __init__(self):
        pass
''',
       '''class Counter:
    def __init__(self):
        self.value = 0

    def click(self):
        self.value += 1

    def reset(self):
        self.value = 0
''',
       [("A new counter starts at 0", 'test("result = Counter().value") == 0'),
        ("Three clicks make 3", 'test("c = Counter()\\nc.click()\\nc.click()\\nc.click()\\nresult = c.value") == 3'),
        ("reset() goes back to 0", 'test("c = Counter()\\nc.click()\\nc.reset()\\nresult = c.value") == 0'),
        ("Each counter counts on its own", 'test("a = Counter()\\nb = Counter()\\na.click()\\nresult = (a.value, b.value)") == (1, 0)')],
       hints=["Set `self.value = 0` in `__init__`.", "`click` changes `self.value`: `self.value += 1`."],
       explain="An object keeps its state between method calls, which is what makes it different from a plain function."),

    Ex("Rectangles", "warm",
       """Write a class `Rectangle` made with a width and a height, with methods `area()`, `perimeter()` and `is_square()`, which returns `True` or `False`.

```
>>> r = Rectangle(3, 4)
>>> r.area(), r.perimeter(), r.is_square()
(12, 14, False)
```""",
       '''class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height
''',
       '''class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def is_square(self):
        return self.width == self.height
''',
       [("A 3 by 4 rectangle has area 12 and perimeter 14", 'test("r = Rectangle(3, 4)\\nresult = (r.area(), r.perimeter())") == (12, 14)'),
        ("A 3 by 4 rectangle is not a square, a 5 by 5 one is", 'test("result = (Rectangle(3, 4).is_square(), Rectangle(5, 5).is_square())") == (False, True)'),
        ("Works with decimals", 'test("result = Rectangle(2.5, 2).area()") == 5')],
       hints=["Each method reads the attributes it needs through `self`."],
       explain="The data and the operations on it live together in one class, which is the core idea of object oriented programming."),

    Ex("A bank account", "core",
       """Write a class `Account` that keeps its balance in a private attribute, `_balance`, starting at 0. It has three methods:

- `deposit(amount)` adds amount, but raises a `ValueError` if amount is 0 or less
- `withdraw(amount)` takes amount out and returns `True`, or returns `False` and changes nothing if there is not enough money
- `balance()` returns the balance""",
       '''class Account:
    def __init__(self):
        self._balance = 0
''',
       '''class Account:
    def __init__(self):
        self._balance = 0

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("deposits must be more than 0")
        self._balance += amount

    def withdraw(self, amount):
        if amount > self._balance:
            return False
        self._balance -= amount
        return True

    def balance(self):
        return self._balance
''',
       [("Deposits add up", 'test("a = Account()\\na.deposit(50)\\na.deposit(25)\\nresult = a.balance()") == 75'),
        ("A withdrawal that fits returns True and reduces the balance", 'test("a = Account()\\na.deposit(50)\\nok = a.withdraw(20)\\nresult = (ok, a.balance())") == (True, 30)'),
        ("A withdrawal that is too big returns False and changes nothing", 'test("a = Account()\\na.deposit(10)\\nok = a.withdraw(20)\\nresult = (ok, a.balance())") == (False, 10)'),
        ("A deposit of 0 or less raises ValueError", 'test("a = Account()\\ntry:\\n    a.deposit(-5)\\n    result = False\\nexcept ValueError:\\n    result = a.balance() == 0") is True')],
       hints=["`raise ValueError(\"message\")` stops the method and reports the problem to whoever called it.",
              "In `withdraw`, check there is enough money before changing anything."],
       explain="This is encapsulation: the balance can only change through methods that check the rules, so it can never go wrong by accident."),

    Ex("Printing a book", "core",
       """Write a class `Book` made with a title, an author and a number of pages. Give it a `__str__` method, so that `str(book)` and `print(book)` give `TITLE by AUTHOR, PAGES pages`.

```
>>> print(Book("Dune", "Frank Herbert", 412))
Dune by Frank Herbert, 412 pages
```""",
       '''class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
''',
       '''class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def __str__(self):
        return f"{self.title} by {self.author}, {self.pages} pages"
''',
       [("str() gives Dune by Frank Herbert, 412 pages", 'test("result = str(Book(\'Dune\', \'Frank Herbert\', 412))") == "Dune by Frank Herbert, 412 pages"'),
        ("print() uses it too", 'test("import io, contextlib\\nbuf = io.StringIO()\\nwith contextlib.redirect_stdout(buf):\\n    print(Book(\'Emma\', \'Jane Austen\', 474))\\nresult = buf.getvalue().strip()") == "Emma by Jane Austen, 474 pages"'),
        ("Defines __str__", 'defines("__str__")')],
       hints=["`__str__` takes just `self` and must return a string."],
       explain="Methods with double underscores are special: Python calls `__str__` whenever the object has to be turned into text."),

    Ex("Counting students", "core",
       """Write a class `Student` made with a name. The class itself keeps a count of how many students have been made, in a class attribute `count`, shared by every student.

```
>>> Student("Ali")
>>> Student("Bea")
>>> Student.count
2
```""",
       '''class Student:
    def __init__(self, name):
        self.name = name
''',
       '''class Student:
    count = 0

    def __init__(self, name):
        self.name = name
        Student.count += 1
''',
       [("Student.count exists before any student is made", 'test("result = isinstance(Student.count, int)") is True'),
        ("Making two students adds 2 to the count", 'test("before = Student.count\\nStudent(\'Ali\')\\nStudent(\'Bea\')\\nresult = Student.count - before") == 2'),
        ("Every student sees the same count", 'test("a = Student(\'A\')\\nb = Student(\'B\')\\nresult = a.count == b.count == Student.count") is True'),
        ("Each student keeps their own name", 'test("result = Student(\'Cy\').name") == "Cy"')],
       hints=["A class attribute is written inside the class but outside any method: `count = 0`.",
              "In `__init__`, add one with `Student.count += 1`, not `self.count += 1`."],
       wrong=['''class Student:
    count = 0

    def __init__(self, name):
        self.name = name
        self.count += 1
'''],
       explain="`self.count += 1` would make a new attribute on that one student and leave the shared count at 0. Naming the class changes the value every student shares."),

    Ex("Animals that speak", "core",
       """Write a class `Animal` made with a name. Its method `speak()` returns `...`, and its method `describe()` returns `NAME says SOUND`, using `speak()`. Then write subclasses `Cat` and `Cow` that inherit from `Animal` and override `speak()` to return `Meow` and `Moo`.

```
>>> Cat("Tom").describe()
'Tom says Meow'
```""",
       '''class Animal:
    def __init__(self, name):
        self.name = name
''',
       '''class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "..."

    def describe(self):
        return f"{self.name} says {self.speak()}"


class Cat(Animal):
    def speak(self):
        return "Meow"


class Cow(Animal):
    def speak(self):
        return "Moo"
''',
       [("A plain Animal says ...", 'test("result = Animal(\'Thing\').describe()") == "Thing says ..."'),
        ("A Cat says Meow and a Cow says Moo", 'test("result = (Cat(\'Tom\').describe(), Cow(\'Daisy\').describe())") == ("Tom says Meow", "Daisy says Moo")'),
        ("Cat and Cow inherit from Animal", 'test("result = issubclass(Cat, Animal) and issubclass(Cow, Animal)") is True'),
        ("Cat and Cow do not redefine describe", 'src.count("def describe") == 1')],
       hints=["`class Cat(Animal):` makes Cat a subclass: it gets every method of Animal.",
              "`describe` calls `self.speak()`, so it uses whichever version belongs to the object."],
       explain="This is polymorphism: one `describe` method works for every animal, because each subclass supplies its own `speak`."),

    Ex("Total area of mixed shapes", "challenge",
       """Write a class `Shape` whose `area()` method raises `NotImplementedError`, and two subclasses: `Circle(radius)` and `Square(side)`, each with its own `area()`. Then write a function `total_area(shapes)` that returns the total area of a list of mixed shapes, rounded to 2 decimal places.

```
>>> total_area([Circle(1), Square(2)])
7.14
```""",
       '''import math


class Shape:
    def area(self):
        raise NotImplementedError
''',
       '''import math


class Shape:
    def area(self):
        raise NotImplementedError


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2


class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side ** 2


def total_area(shapes):
    return round(sum(s.area() for s in shapes), 2)
''',
       [("A circle of radius 1 and a square of side 2 total 7.14", 'test("result = total_area([Circle(1), Square(2)])") == 7.14'),
        ("Squares alone, and an empty list", 'test("result = (total_area([Square(3), Square(4)]), total_area([]))") == (25, 0)'),
        ("Circle and Square are Shapes", 'test("result = isinstance(Circle(1), Shape) and isinstance(Square(1), Shape)") is True'),
        ("A plain Shape's area raises NotImplementedError", 'test("try:\\n    Shape().area()\\n    result = False\\nexcept NotImplementedError:\\n    result = True") is True')],
       hints=["Each subclass has its own `__init__` and its own `area`.",
              "`total_area` does not need to know which shape is which: it just calls `area()` on each one."],
       explain="`Shape` is an abstract class: it says every shape has an area without saying how. Code written for `Shape` then works for any shape added later."),

    Ex("A shopping basket", "challenge",
       """Write a class `Item` made with a name and a price. Then write a class `Basket` that holds items, with three methods:

- `add(item, quantity=1)` puts that many of the item in the basket
- `count()` returns how many items are in the basket altogether
- `total()` returns the total price, rounded to 2 decimal places""",
       '''class Item:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class Basket:
    def __init__(self):
        self.lines = []
''',
       '''class Item:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class Basket:
    def __init__(self):
        self.lines = []

    def add(self, item, quantity=1):
        self.lines.append((item, quantity))

    def count(self):
        return sum(quantity for item, quantity in self.lines)

    def total(self):
        return round(sum(item.price * quantity for item, quantity in self.lines), 2)
''',
       [("Two teas and a cake: 3 items costing 5.25", 'test("b = Basket()\\nb.add(Item(\'tea\', 1.5), 2)\\nb.add(Item(\'cake\', 2.25))\\nresult = (b.count(), b.total())") == (3, 5.25)'),
        ("An empty basket holds 0 items costing 0", 'test("b = Basket()\\nresult = (b.count(), b.total())") == (0, 0)'),
        ("The quantity is 1 when it is not given", 'test("b = Basket()\\nb.add(Item(\'pen\', 0.99))\\nresult = b.count()") == 1'),
        ("Rounds the total", 'test("b = Basket()\\nb.add(Item(\'clip\', 0.1), 3)\\nresult = b.total()") == 0.3')],
       hints=["Store each addition as a pair, `(item, quantity)`, in `self.lines`.",
              "`total` multiplies each item's price by its quantity and adds them up."],
       explain="A basket has items: one object containing others is called composition, and it is used far more than inheritance in real programs."),

    Ex("Fractions", "challenge",
       """Write a class `Fraction` made with a numerator and a denominator that always stores itself in its simplest form, with the denominator positive. It supports:

- `+` and `*` between fractions, by defining `__add__` and `__mul__`
- `==`, by defining `__eq__`
- `str()`, giving text such as `3/4`, or just `2` for a whole number

```
>>> print(Fraction(1, 2) + Fraction(1, 4))
3/4
```""",
       '''import math


class Fraction:
    def __init__(self, num, den):
        self.num = num
        self.den = den
''',
       '''import math


class Fraction:
    def __init__(self, num, den):
        if den < 0:
            num, den = -num, -den
        g = math.gcd(num, den)
        self.num = num // g
        self.den = den // g

    def __add__(self, other):
        return Fraction(self.num * other.den + other.num * self.den, self.den * other.den)

    def __mul__(self, other):
        return Fraction(self.num * other.num, self.den * other.den)

    def __eq__(self, other):
        return self.num == other.num and self.den == other.den

    def __str__(self):
        if self.den == 1:
            return str(self.num)
        return f"{self.num}/{self.den}"
''',
       [("1/2 + 1/4 is 3/4", 'test("result = str(Fraction(1, 2) + Fraction(1, 4))") == "3/4"'),
        ("2/3 times 3/4 is 1/2", 'test("result = str(Fraction(2, 3) * Fraction(3, 4))") == "1/2"'),
        ("6/8 is stored as 3/4, and equals 3/4", 'test("f = Fraction(6, 8)\\nresult = (f.num, f.den, f == Fraction(3, 4))") == (3, 4, True)'),
        ("A whole number prints without a denominator", 'test("result = str(Fraction(1, 2) + Fraction(1, 2))") == "1"'),
        ("A negative denominator moves its sign to the top", 'test("result = str(Fraction(1, -2))") == "-1/2"')],
       hints=["`math.gcd(a, b)` is the greatest common divisor. Divide the top and the bottom by it to simplify.",
              "a/b + c/d is (ad + cb) / bd. Make a new `Fraction` of that, and the constructor simplifies it."],
       explain="Defining `__add__`, `__mul__`, `__eq__` and `__str__` is operator overloading: the class behaves like a built in number type."),
]

TOPIC = PTopic(
    slug="object-oriented-programming",
    title="Object Oriented Programming",
    short="Classes, objects, encapsulation, inheritance, polymorphism and special methods.",
    icon="i-cube",
    blurb="Model things as objects: classes with attributes and methods, encapsulation, class attributes, inheritance and polymorphism, abstract classes, composition and operator overloading.",
    skills=["Classes, constructors, attributes and methods", "Encapsulation with private attributes and checks",
            "Class attributes shared by every object", "Inheritance, overriding and polymorphism",
            "Abstract classes and composition", "Special methods such as `__str__`, `__eq__` and `__add__`"],
    revise=[("Classes and objects", "/python/classes-and-objects/"),
            ("Inheritance and polymorphism", "/python/inheritance-and-polymorphism/")],
    minutes=100,
    reminder="""
### Classes, objects and methods

```python
class Player:
    team_size = 11                    # a class attribute, shared

    def __init__(self, name):         # the constructor
        self.name = name              # attributes belong to one object
        self._score = 0               # _ means private: use the methods

    def add_points(self, points):     # a method
        if points > 0:
            self._score += points

    def __str__(self):                # what print() shows
        return f"{self.name}: {self._score}"

p = Player("Ada")
p.add_points(3)
print(p, Player.team_size)
```

### Inheritance and polymorphism

```python
class Shape:
    def area(self):
        raise NotImplementedError     # every subclass must say how

class Square(Shape):                  # Square inherits from Shape
    def __init__(self, side):
        self.side = side
    def area(self):                   # overriding
        return self.side ** 2

class Circle(Shape):
    def __init__(self, r):
        self.r = r
    def area(self):
        return 3.14159 * self.r ** 2

for shape in [Square(2), Circle(1)]:  # the same call works on both
    print(type(shape).__name__, round(shape.area(), 2))
```
""",
    exercises=EXERCISES,
)
