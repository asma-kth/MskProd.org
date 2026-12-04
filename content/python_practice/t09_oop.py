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

EXERCISES += [
    Ex("Temperature with checks", "core",
       """Write a class `Temperature` that stores a temperature in degrees Celsius in a private attribute. It has these methods:

- `get_celsius()` returns the temperature
- `set_celsius(value)` changes it, but raises a `ValueError` below absolute zero, `-273.15`
- `fahrenheit()` returns it in Fahrenheit: multiply by 9, divide by 5 and add 32

The constructor checks its value in the same way.""",
       '''class Temperature:
    def __init__(self, celsius):
        self._celsius = celsius
''',
       '''class Temperature:
    def __init__(self, celsius):
        self.set_celsius(celsius)

    def get_celsius(self):
        return self._celsius

    def set_celsius(self, value):
        if value < -273.15:
            raise ValueError("below absolute zero")
        self._celsius = value

    def fahrenheit(self):
        return self._celsius * 9 / 5 + 32
''',
       [("100 degrees is 212 Fahrenheit", 'test("result = Temperature(100).fahrenheit()") == 212'),
        ("set_celsius changes the value", 'test("t = Temperature(20)\\nt.set_celsius(-40)\\nresult = (t.get_celsius(), t.fahrenheit())") == (-40, -40)'),
        ("The setter refuses `-300` and keeps the old value", 'test("t = Temperature(5)\\ntry:\\n    t.set_celsius(-300)\\n    result = False\\nexcept ValueError:\\n    result = t.get_celsius() == 5") is True'),
        ("The constructor refuses `-300` too", 'test("try:\\n    Temperature(-300)\\n    result = False\\nexcept ValueError:\\n    result = True") is True'),
        ("Absolute zero itself is allowed", 'test("result = Temperature(-273.15).get_celsius()") == -273.15')],
       hints=["`raise ValueError(\"message\")` stops the method and reports the problem.",
              "The constructor can call `self.set_celsius(celsius)`, so the check is written once."],
       wrong=['''class Temperature:
    def __init__(self, celsius):
        self._celsius = celsius

    def get_celsius(self):
        return self._celsius

    def set_celsius(self, value):
        if value < -273.15:
            raise ValueError("below absolute zero")
        self._celsius = value

    def fahrenheit(self):
        return self._celsius * 9 / 5 + 32
'''],
       explain="If the constructor skips the check, an impossible temperature can still be created. Routing every change through one setter is what encapsulation protects."),

    Ex("Points", "core",
       """Write a class `Point` made with an x and a y coordinate. Give it a method `distance_to(other)`, which returns the straight line distance to another point, and special methods so that `==` compares two points by their coordinates and `str()` gives text such as `(3, 4)`.

```
>>> a, b = Point(0, 0), Point(3, 4)
>>> a.distance_to(b), str(b), b == Point(3, 4)
(5.0, '(3, 4)', True)
```""",
       '''class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y
''',
       '''class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def distance_to(self, other):
        return ((self.x - other.x) ** 2 + (self.y - other.y) ** 2) ** 0.5

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    def __str__(self):
        return f"({self.x}, {self.y})"
''',
       [("The distance from (0, 0) to (3, 4) is 5", 'test("result = Point(0, 0).distance_to(Point(3, 4))") == 5'),
        ("Distance works either way round", 'test("result = Point(1, 1).distance_to(Point(4, 5)) == Point(4, 5).distance_to(Point(1, 1)) == 5") is True'),
        ("Equal coordinates are equal, different ones are not", 'test("result = (Point(2, 7) == Point(2, 7), Point(2, 7) == Point(7, 2))") == (True, False)'),
        ("str(Point(3, 4)) is (3, 4)", 'test("result = str(Point(3, 4))") == "(3, 4)"')],
       hints=["Without `__eq__`, `==` asks whether two names refer to the very same object.",
              "`__eq__(self, other)` returns True when both coordinates match."],
       wrong=['''class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def distance_to(self, other):
        return ((self.x - other.x) ** 2 + (self.y - other.y) ** 2) ** 0.5

    def __str__(self):
        return f"({self.x}, {self.y})"
'''],
       explain="Two separate Point objects with the same coordinates are not `==` until the class says how to compare them. `__eq__` lets objects be compared by value."),

    Ex("Vehicles", "core",
       """Write a class `Vehicle` made with a name and a number of wheels, with a method `describe()` that returns text such as `Mini has 4 wheels`. Then write two subclasses: `Car(name, doors=5)`, which always has 4 wheels and also stores its doors, and `Bike(name)`, which always has 2. Each subclass's constructor calls the parent's with `super()`.

```
>>> Car("Mini", 3).describe(), Car("Mini", 3).doors
('Mini has 4 wheels', 3)
```""",
       '''class Vehicle:
    def __init__(self, name, wheels):
        self.name = name
        self.wheels = wheels
''',
       '''class Vehicle:
    def __init__(self, name, wheels):
        self.name = name
        self.wheels = wheels

    def describe(self):
        return f"{self.name} has {self.wheels} wheels"


class Car(Vehicle):
    def __init__(self, name, doors=5):
        super().__init__(name, 4)
        self.doors = doors


class Bike(Vehicle):
    def __init__(self, name):
        super().__init__(name, 2)
''',
       [("A car has 4 wheels and stores its doors", 'test("c = Car(\'Mini\', 3)\\nresult = (c.describe(), c.doors)") == ("Mini has 4 wheels", 3)'),
        ("Doors default to 5", 'test("result = Car(\'Volvo\').doors") == 5'),
        ("A bike has 2 wheels", 'test("result = Bike(\'BMX\').describe()") == "BMX has 2 wheels"'),
        ("Car and Bike are vehicles, and use super()", 'test("result = isinstance(Car(\'a\'), Vehicle) and isinstance(Bike(\'b\'), Vehicle)") is True and uses(r"super\\s*\\(\\s*\\)")')],
       hints=["`class Car(Vehicle):` makes Car a subclass of Vehicle.",
              "Inside Car's constructor, `super().__init__(name, 4)` runs Vehicle's constructor, then add `self.doors = doors`."],
       wrong=['''class Vehicle:
    def __init__(self, name, wheels):
        self.name = name
        self.wheels = wheels

    def describe(self):
        return f"{self.name} has {self.wheels} wheels"


class Car(Vehicle):
    def __init__(self, name, doors=5):
        self.doors = doors


class Bike(Vehicle):
    def __init__(self, name):
        super().__init__(name, 2)
'''],
       explain="A subclass's constructor replaces the parent's, so without `super().__init__` a car never gets a name or wheels and `describe()` fails."),

    Ex("A playlist", "core",
       """Write a class `Playlist` that holds songs, each a title and a length in seconds. It has these methods:

- `add(title, seconds)` adds a song
- `total()` returns the total length as text, minutes then seconds with two digits, such as `7:05`
- `longest()` returns the title of the longest song, the first one added if there is a tie, or `None` for an empty playlist

and `len()` of a playlist is its number of songs.""",
       '''class Playlist:
    def __init__(self):
        self.songs = []
''',
       '''class Playlist:
    def __init__(self):
        self.songs = []

    def add(self, title, seconds):
        self.songs.append((title, seconds))

    def total(self):
        seconds = sum(length for title, length in self.songs)
        return f"{seconds // 60}:{seconds % 60:02d}"

    def longest(self):
        best = None
        for title, length in self.songs:
            if best is None or length > best[1]:
                best = (title, length)
        return best[0] if best else None

    def __len__(self):
        return len(self.songs)
''',
       [("Three songs total 7:05", 'test("p = Playlist()\\np.add(\'A\', 200)\\np.add(\'B\', 125)\\np.add(\'C\', 100)\\nresult = p.total()") == "7:05"'),
        ("The longest song, and the first one in a tie", 'test("p = Playlist()\\np.add(\'A\', 90)\\np.add(\'B\', 180)\\np.add(\'C\', 180)\\nresult = p.longest()") == "B"'),
        ("len() counts the songs", 'test("p = Playlist()\\np.add(\'A\', 1)\\np.add(\'B\', 2)\\nresult = len(p)") == 2'),
        ("An empty playlist: 0:00, no longest song, length 0", 'test("p = Playlist()\\nresult = (p.total(), p.longest(), len(p))") == ("0:00", None, 0)')],
       hints=["Store each song as a tuple, `(title, seconds)`, in a list.",
              "`__len__(self)` is the special method that `len()` calls."],
       wrong=['''class Playlist:
    def __init__(self):
        self.songs = []

    def add(self, title, seconds):
        self.songs.append((title, seconds))

    def total(self):
        seconds = sum(length for title, length in self.songs)
        return f"{seconds // 60}:{seconds % 60}"

    def longest(self):
        best = None
        for title, length in self.songs:
            if best is None or length >= best[1]:
                best = (title, length)
        return best[0] if best else None

    def __len__(self):
        return len(self.songs)
'''],
       explain="The playlist has songs: composition. Small details decide whether it is right, such as `:02d` for 7:05 rather than 7:5, and `>` rather than `>=` to keep the first song in a tie."),

    Ex("A 24 hour clock", "core",
       """Write a class `Clock` made with hours, minutes and seconds. Its method `tick()` moves it on one second, rolling over at 60 seconds, 60 minutes and midnight, and `str()` gives the time as `HH:MM:SS`.

```
>>> c = Clock(23, 59, 59)
>>> c.tick()
>>> str(c)
'00:00:00'
```""",
       '''class Clock:
    def __init__(self, hours, minutes, seconds):
        self.hours = hours
        self.minutes = minutes
        self.seconds = seconds
''',
       '''class Clock:
    def __init__(self, hours, minutes, seconds):
        self.hours = hours
        self.minutes = minutes
        self.seconds = seconds

    def tick(self):
        self.seconds += 1
        if self.seconds == 60:
            self.seconds = 0
            self.minutes += 1
            if self.minutes == 60:
                self.minutes = 0
                self.hours = (self.hours + 1) % 24

    def __str__(self):
        return f"{self.hours:02d}:{self.minutes:02d}:{self.seconds:02d}"
''',
       [("str() pads with zeros", 'test("result = str(Clock(9, 5, 3))") == "09:05:03"'),
        ("A tick within a minute", 'test("c = Clock(10, 0, 0)\\nc.tick()\\nresult = str(c)") == "10:00:01"'),
        ("Rolling over a minute and an hour", 'test("a = Clock(9, 5, 59)\\na.tick()\\nb = Clock(9, 59, 59)\\nb.tick()\\nresult = (str(a), str(b))") == ("09:06:00", "10:00:00")'),
        ("Rolling over midnight", 'test("c = Clock(23, 59, 59)\\nc.tick()\\nresult = str(c)") == "00:00:00"'),
        ("3600 ticks make an hour", 'test("c = Clock(12, 30, 0)\\nfor i in range(3600):\\n    c.tick()\\nresult = str(c)") == "13:30:00"')],
       hints=["Add 1 to the seconds. If they reach 60, set them to 0 and add 1 to the minutes, and the same again for the hours.",
              "Hours wrap with `% 24`. `{n:02d}` pads each part to two digits."],
       wrong=['''class Clock:
    def __init__(self, hours, minutes, seconds):
        self.hours = hours
        self.minutes = minutes
        self.seconds = seconds

    def tick(self):
        self.seconds += 1
        if self.seconds == 60:
            self.seconds = 0
            self.minutes += 1
        if self.minutes == 60:
            self.minutes = 0
            self.hours += 1

    def __str__(self):
        return f"{self.hours:02d}:{self.minutes:02d}:{self.seconds:02d}"
'''],
       explain="Forgetting to wrap the hours gives 24:00:00 at midnight. Each unit carries into the next, exactly like the digits of an odometer."),

    Ex("Vectors", "stretch",
       """Write a class `Vector` made with x and y. Give it special methods so that vectors work like numbers:

- `+` and `-` between vectors, giving a new vector
- `v * 3` multiplies both parts by a number
- `abs(v)` is the vector's length
- `==` compares parts, and `repr(v)` gives text such as `Vector(3, 4)`

plus a method `dot(other)`, the dot product x1 × x2 + y1 × y2.

```
>>> Vector(1, 2) + Vector(3, 4), abs(Vector(3, 4)), Vector(1, 2).dot(Vector(3, 4))
(Vector(4, 6), 5.0, 11)
```""",
       '''class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y
''',
       '''class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y)

    def __mul__(self, number):
        return Vector(self.x * number, self.y * number)

    def __abs__(self):
        return (self.x ** 2 + self.y ** 2) ** 0.5

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    def __repr__(self):
        return f"Vector({self.x}, {self.y})"

    def dot(self, other):
        return self.x * other.x + self.y * other.y
''',
       [("Adding and subtracting", 'test("result = (Vector(1, 2) + Vector(3, 4) == Vector(4, 6), Vector(5, 5) - Vector(1, 2) == Vector(4, 3))") == (True, True)'),
        ("Multiplying by a number", 'test("result = Vector(2, 3) * 3 == Vector(6, 9)") is True'),
        ("The length of (3, 4) is 5, and the dot product of (1, 2) and (3, 4) is 11", 'test("result = (abs(Vector(3, 4)), Vector(1, 2).dot(Vector(3, 4)))") == (5, 11)'),
        ("repr gives Vector(3, 4)", 'test("result = repr(Vector(3, 4))") == "Vector(3, 4)"'),
        ("Operations make new vectors and leave the old ones alone", 'test("a = Vector(1, 1)\\nb = a + Vector(2, 2)\\nc = a * 5\\nresult = (a == Vector(1, 1), b is not a, c is not a)") == (True, True, True)')],
       hints=["`__add__(self, other)` must return a new `Vector`, not change self.",
              "`abs()` calls `__abs__` and `repr()` calls `__repr__`."],
       wrong=['''class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        self.x += other.x
        self.y += other.y
        return self

    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y)

    def __mul__(self, number):
        return Vector(self.x * number, self.y * number)

    def __abs__(self):
        return (self.x ** 2 + self.y ** 2) ** 0.5

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    def __repr__(self):
        return f"Vector({self.x}, {self.y})"

    def dot(self, other):
        return self.x * other.x + self.y * other.y
'''],
       explain="An `__add__` that changes self means `a + b` quietly alters a, just as if `2 + 3` changed the 2. Games use vectors like these for positions, velocities and forces."),

    Ex("Savings and current accounts", "stretch",
       """Write a class `Account(owner, balance=0)` with `deposit(amount)`, `withdraw(amount)`, which returns `True`, or `False` without changing anything if there is not enough money, and `month_end()`, which does nothing. Then two subclasses:

- `SavingsAccount(owner, balance, rate)`: its `month_end()` adds a month's interest, the yearly percentage rate divided by 12, rounded to 2 decimal places
- `CurrentAccount(owner, balance, overdraft)`: `withdraw` may take the balance down to minus the overdraft, and `month_end()` takes a £5 fee if the balance is below 0

Finally write a function `run_month_end(accounts)` that calls `month_end()` on every account in a list.""",
       '''class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
''',
       '''class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            return False
        self.balance -= amount
        return True

    def month_end(self):
        pass


class SavingsAccount(Account):
    def __init__(self, owner, balance, rate):
        super().__init__(owner, balance)
        self.rate = rate

    def month_end(self):
        self.balance = round(self.balance * (1 + self.rate / 100 / 12), 2)


class CurrentAccount(Account):
    def __init__(self, owner, balance, overdraft):
        super().__init__(owner, balance)
        self.overdraft = overdraft

    def withdraw(self, amount):
        if self.balance - amount < -self.overdraft:
            return False
        self.balance -= amount
        return True

    def month_end(self):
        if self.balance < 0:
            self.balance -= 5


def run_month_end(accounts):
    for account in accounts:
        account.month_end()
''',
       [("A plain account refuses to go below 0", 'test("a = Account(\'Al\', 50)\\nresult = (a.withdraw(80), a.balance, a.withdraw(30), a.balance)") == (False, 50, True, 20)'),
        ("Savings: 1200 at 6% a year earns 6 in a month", 'test("s = SavingsAccount(\'Bo\', 1200, 6)\\ns.month_end()\\nresult = s.balance") == 1206'),
        ("Current: can use the overdraft but no further", 'test("c = CurrentAccount(\'Cy\', 100, 50)\\nresult = (c.withdraw(140), c.balance, c.withdraw(20), c.balance)") == (True, -40, False, -40)'),
        ("Current: a £5 fee only when overdrawn", 'test("c = CurrentAccount(\'Di\', -10, 100)\\nd = CurrentAccount(\'Ed\', 10, 100)\\nc.month_end()\\nd.month_end()\\nresult = (c.balance, d.balance)") == (-15, 10)'),
        ("run_month_end treats every kind of account correctly", 'test("acc = [Account(\'A\', 5), SavingsAccount(\'B\', 120, 10), CurrentAccount(\'C\', -1, 9)]\\nrun_month_end(acc)\\nresult = [a.balance for a in acc]") == [5, 121, -6]')],
       hints=["Each subclass overrides `month_end`, and the current account also overrides `withdraw`.",
              "`run_month_end` does not need to know which kind each account is: calling `account.month_end()` runs the right version."],
       wrong=['''class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            return False
        self.balance -= amount
        return True

    def month_end(self):
        pass


class SavingsAccount(Account):
    def __init__(self, owner, balance, rate):
        super().__init__(owner, balance)
        self.rate = rate

    def month_end(self):
        self.balance = round(self.balance * (1 + self.rate / 100), 2)


class CurrentAccount(Account):
    def __init__(self, owner, balance, overdraft):
        super().__init__(owner, balance)
        self.overdraft = overdraft

    def month_end(self):
        if self.balance < 0:
            self.balance -= 5


def run_month_end(accounts):
    for account in accounts:
        account.month_end()
'''],
       explain="Polymorphism is what makes `run_month_end` short: one call, and each object does its own version. The wrong version pays a whole year's interest every month and forgets to override `withdraw`."),

    Ex("A library", "stretch",
       """Write a class `Library` that keeps a set of book titles and the members who borrow them. It has these methods:

- `add_book(title)` and `add_member(name)`
- `borrow(name, title)` lends a book and returns `True`, or returns `False` if the member or book does not exist, the book is already out, or the member already has 3 books
- `give_back(name, title)` returns a book the member has, giving `True`, or `False` if they do not have it
- `available()` returns a sorted list of the titles not on loan
- `on_loan(name)` returns a sorted list of the member's books""",
       '''class Library:
    def __init__(self):
        self.books = set()
        self.loans = {}       # title: name of the member who has it
        self.members = set()
''',
       '''class Library:
    def __init__(self):
        self.books = set()
        self.loans = {}       # title: name of the member who has it
        self.members = set()

    def add_book(self, title):
        self.books.add(title)

    def add_member(self, name):
        self.members.add(name)

    def on_loan(self, name):
        return sorted(t for t, who in self.loans.items() if who == name)

    def borrow(self, name, title):
        if name not in self.members or title not in self.books:
            return False
        if title in self.loans or len(self.on_loan(name)) >= 3:
            return False
        self.loans[title] = name
        return True

    def give_back(self, name, title):
        if self.loans.get(title) != name:
            return False
        del self.loans[title]
        return True

    def available(self):
        return sorted(t for t in self.books if t not in self.loans)
''',
       [("Borrowing and returning a book", 'test("lib = Library()\\nlib.add_book(\'Dune\')\\nlib.add_member(\'Ana\')\\nresult = (lib.borrow(\'Ana\', \'Dune\'), lib.available(), lib.give_back(\'Ana\', \'Dune\'), lib.available())") == (True, [], True, ["Dune"])'),
        ("A book already out cannot be borrowed", 'test("lib = Library()\\nlib.add_book(\'Emma\')\\nlib.add_member(\'Ana\')\\nlib.add_member(\'Ben\')\\nlib.borrow(\'Ana\', \'Emma\')\\nresult = (lib.borrow(\'Ben\', \'Emma\'), lib.on_loan(\'Ana\'), lib.on_loan(\'Ben\'))") == (False, ["Emma"], [])'),
        ("No more than 3 books each", 'test("lib = Library()\\nlib.add_member(\'Cy\')\\nfor t in [\'A\', \'B\', \'C\', \'D\']:\\n    lib.add_book(t)\\nresult = [lib.borrow(\'Cy\', t) for t in [\'A\', \'B\', \'C\', \'D\']]") == [True, True, True, False]'),
        ("Unknown members and books are refused", 'test("lib = Library()\\nlib.add_book(\'X\')\\nlib.add_member(\'Al\')\\nresult = (lib.borrow(\'Zed\', \'X\'), lib.borrow(\'Al\', \'Nope\'))") == (False, False)'),
        ("Only the borrower can give a book back", 'test("lib = Library()\\nlib.add_book(\'X\')\\nlib.add_member(\'Al\')\\nlib.add_member(\'Bo\')\\nlib.borrow(\'Al\', \'X\')\\nresult = (lib.give_back(\'Bo\', \'X\'), lib.on_loan(\'Al\'))") == (False, ["X"])')],
       hints=["A dictionary from title to borrower answers both \"is it out?\" and \"who has it?\".",
              "Check every rule in `borrow` before changing anything, and return `False` at the first one that fails."],
       wrong=['''class Library:
    def __init__(self):
        self.books = set()
        self.loans = {}
        self.members = set()

    def add_book(self, title):
        self.books.add(title)

    def add_member(self, name):
        self.members.add(name)

    def on_loan(self, name):
        return sorted(t for t, who in self.loans.items() if who == name)

    def borrow(self, name, title):
        if title in self.loans:
            return False
        self.loans[title] = name
        return True

    def give_back(self, name, title):
        if title in self.loans:
            del self.loans[title]
            return True
        return False

    def available(self):
        return sorted(t for t in self.books if t not in self.loans)
'''],
       explain="Most of a real system's code is checks like these. Keeping each rule in one place, inside the class, means no other code can lend a book that is already out."),

    Ex("Polynomials", "stretch",
       """A polynomial can be stored as its coefficients from the constant term upwards: `[1, 0, 2]` is 1 + 0x + 2x². Write a class `Polynomial(coeffs)` that removes any zero coefficients from the end when it is made, with:

- `value(x)`, the polynomial worked out at x
- `degree()`, the highest power with a coefficient that is not 0
- `+` and `*` between polynomials, giving new polynomials
- `==`, comparing coefficients

```
>>> p = Polynomial([1, 1])          # 1 + x
>>> (p * p).coeffs
[1, 2, 1]
```""",
       '''class Polynomial:
    def __init__(self, coeffs):
        self.coeffs = list(coeffs)
''',
       '''class Polynomial:
    def __init__(self, coeffs):
        self.coeffs = list(coeffs)
        while len(self.coeffs) > 1 and self.coeffs[-1] == 0:
            self.coeffs.pop()

    def value(self, x):
        total = 0
        for c in reversed(self.coeffs):
            total = total * x + c
        return total

    def degree(self):
        return len(self.coeffs) - 1

    def __add__(self, other):
        n = max(len(self.coeffs), len(other.coeffs))
        a = self.coeffs + [0] * (n - len(self.coeffs))
        b = other.coeffs + [0] * (n - len(other.coeffs))
        return Polynomial([a[i] + b[i] for i in range(n)])

    def __mul__(self, other):
        result = [0] * (len(self.coeffs) + len(other.coeffs) - 1)
        for i, a in enumerate(self.coeffs):
            for j, b in enumerate(other.coeffs):
                result[i + j] += a * b
        return Polynomial(result)

    def __eq__(self, other):
        return self.coeffs == other.coeffs
''',
       [("1 + 2x² at x = 3 is 19", 'test("result = Polynomial([1, 0, 2]).value(3)") == 19'),
        ("Zeros at the end are removed: [1, 2, 0, 0] has degree 1", 'test("p = Polynomial([1, 2, 0, 0])\\nresult = (p.coeffs, p.degree())") == ([1, 2], 1)'),
        ("Adding: (1 + 2x²) + (3x) is 1 + 3x + 2x²", 'test("result = (Polynomial([1, 0, 2]) + Polynomial([0, 3])).coeffs") == [1, 3, 2]'),
        ("Multiplying: (1 + x)(1 + x) is 1 + 2x + x²", 'test("p = Polynomial([1, 1])\\nresult = (p * p).coeffs") == [1, 2, 1]'),
        ("Terms that cancel shrink the degree, and == compares", 'test("p = Polynomial([1, 5]) + Polynomial([1, -5])\\nresult = (p.coeffs, p.degree(), p == Polynomial([2]))") == ([2], 0, True)')],
       hints=["To multiply, every term of one meets every term of the other: the coefficient at position i times the one at j adds to position i + j.",
              "To add lists of different lengths, pad the shorter with zeros. Let the constructor trim zeros from the end."],
       wrong=['''class Polynomial:
    def __init__(self, coeffs):
        self.coeffs = list(coeffs)

    def value(self, x):
        total = 0
        for c in reversed(self.coeffs):
            total = total * x + c
        return total

    def degree(self):
        return len(self.coeffs) - 1

    def __add__(self, other):
        return Polynomial([a + b for a, b in zip(self.coeffs, other.coeffs)])

    def __mul__(self, other):
        return Polynomial([a * b for a, b in zip(self.coeffs, other.coeffs)])

    def __eq__(self, other):
        return self.coeffs == other.coeffs
'''],
       explain="`zip` stops at the shorter list and multiplies only matching terms, which is not how polynomials multiply. `value` uses Horner's method, which needs no powers at all."),

    Ex("A countdown you can loop over", "stretch",
       """Write a class `Countdown(start)` that a `for` loop can go through, giving start, start minus 1, and so on down to 1. Give it an `__iter__` method. Looping over the same countdown a second time starts again from the top.

```
>>> list(Countdown(3))
[3, 2, 1]
```""",
       '''class Countdown:
    def __init__(self, start):
        self.start = start
''',
       '''class Countdown:
    def __init__(self, start):
        self.start = start

    def __iter__(self):
        return CountdownIterator(self.start)


class CountdownIterator:
    def __init__(self, current):
        self.current = current

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        value = self.current
        self.current -= 1
        return value
''',
       [("Countdown(3) gives 3, 2, 1", 'test("result = list(Countdown(3))") == [3, 2, 1]'),
        ("Countdown(0) gives nothing", 'test("result = list(Countdown(0))") == []'),
        ("A for loop works", 'test("out = []\\nfor n in Countdown(4):\\n    out.append(n)\\nresult = out") == [4, 3, 2, 1]'),
        ("Looping twice starts again", 'test("c = Countdown(2)\\nresult = (list(c), list(c))") == ([2, 1], [2, 1])'),
        ("Defines __iter__", 'defines("__iter__")')],
       hints=["`for` calls `iter()` on the object, which calls `__iter__`, then calls `next()` on what that returns until `StopIteration` is raised.",
              "Return a fresh iterator from `__iter__` each time, so every loop starts again. A generator, a function using `yield`, also works."],
       wrong=['''class Countdown:
    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        value = self.current
        self.current -= 1
        return value
'''],
       explain="An object that is its own iterator is used up after one loop, so the second loop gives nothing. Separating the iterable from its iterator is how Python's lists can be looped over again and again."),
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
