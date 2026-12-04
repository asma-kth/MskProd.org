"""Practice 2: string manipulation."""
from . import Ex, PTopic

EXERCISES = [
    Ex("Initials", "warm",
       """Write a program that asks for a first name and then a last name, and prints the initials in capital letters, each followed by a full stop.

```
First name: ada
Last name: lovelace
A.L.
```""",
       '''first = input("First name: ")
last = input("Last name: ")
# first[0] is the first character of first
''',
       '''first = input("First name: ")
last = input("Last name: ")
print(first[0].upper() + "." + last[0].upper() + ".")
''',
       [("ada lovelace gives A.L.", 'lines(run(["ada", "lovelace"]))[-1] == "A.L."'),
        ("Grace Hopper gives G.H.", 'lines(run(["Grace", "Hopper"]))[-1] == "G.H."'),
        ("tim berners gives T.B.", 'lines(run(["tim", "berners"]))[-1] == "T.B."')],
       hints=["Index 0 is the first character: `\"ada\"[0]` is `\"a\"`.",
              "`.upper()` makes a capital, and `+` joins strings together."],
       explain="Strings are indexed from 0. Methods such as `.upper()` give back a new string; they never change the original."),

    Ex("Shout it", "warm",
       """Write a program that asks for a message and prints it in capital letters, followed by three exclamation marks.

```
Message: Good morning
GOOD MORNING!!!
```""",
       '''message = input("Message: ")
''',
       '''message = input("Message: ")
print(message.upper() + "!" * 3)
''',
       [("hello becomes HELLO!!!", 'lines(run(["hello"]))[-1] == "HELLO!!!"'),
        ("Good morning becomes GOOD MORNING!!!", 'lines(run(["Good morning"]))[-1] == "GOOD MORNING!!!"')],
       hints=["`.upper()` gives the capital letter version.", "`\"!\" * 3` is `\"!!!\"`."],
       explain="Multiplying a string by a whole number repeats it, which is handy for lines, borders and emphasis."),

    Ex("Username maker", "warm",
       """A school makes usernames from the first three letters of a first name, then the first three letters of the last name, all in lower case, then the total number of letters in both names.

Write a program that asks for a first name and a last name and prints the username.

```
First name: Ada
Last name: Lovelace
adalov11
```""",
       '''first = input("First name: ")
last = input("Last name: ")
# a slice such as text[0:3] gives the first three characters
''',
       '''first = input("First name: ")
last = input("Last name: ")
username = first[:3].lower() + last[:3].lower() + str(len(first) + len(last))
print(username)
''',
       [("Ada Lovelace gets adalov11", 'lines(run(["Ada", "Lovelace"]))[-1] == "adalov11"'),
        ("Alan Turing gets alatur10", 'lines(run(["Alan", "Turing"]))[-1] == "alatur10"'),
        ("Short names work: Bo Li gets boli4", 'lines(run(["Bo", "Li"]))[-1] == "boli4"')],
       hints=["`first[:3]` is the first three characters, or fewer if the name is shorter.",
              "`len()` gives a number. Turn it into text with `str()` before joining it on."],
       explain="A slice never goes wrong when it runs past the end of a string: `\"Bo\"[:3]` is just `\"Bo\"`."),

    Ex("Backwards and palindromes", "core",
       """A palindrome reads the same forwards and backwards, such as "Level". Write a program that asks for a word, prints it backwards, then prints `True` if it is a palindrome and `False` if not, ignoring capital letters.

```
Word: Level
leveL
True
```""",
       '''word = input("Word: ")
# word[::-1] is the word backwards
''',
       '''word = input("Word: ")
backwards = word[::-1]
print(backwards)
print(word.lower() == backwards.lower())
''',
       [("Level prints leveL, then True", 'lines(run(["Level"])) == ["leveL", "True"]'),
        ("Python prints nohtyP, then False", 'lines(run(["Python"])) == ["nohtyP", "False"]'),
        ("racecar prints racecar, then True", 'lines(run(["racecar"])) == ["racecar", "True"]')],
       hints=["A slice with a step of minus 1, `[::-1]`, walks the string from the end to the start.",
              "Compare lower case versions, so that \"Level\" and \"leveL\" count as the same."],
       explain="`==` between strings gives a Boolean. Lower casing both sides first makes the test ignore capitals."),

    Ex("Count the vowels", "core",
       """Write a program that asks for a sentence and prints how many vowels (a, e, i, o and u) it contains, counting capital and small letters.

```
Sentence: Programming is fun
5
```""",
       '''sentence = input("Sentence: ")
# text.count("a") says how many times "a" appears in text
''',
       '''sentence = input("Sentence: ").lower()
vowels = (sentence.count("a") + sentence.count("e") + sentence.count("i")
          + sentence.count("o") + sentence.count("u"))
print(vowels)
''',
       [("Programming is fun has 5 vowels", 'nums(run(["Programming is fun"]))[-1] == 5'),
        ("AEIOU aeiou has 10 vowels", 'nums(run(["AEIOU aeiou"]))[-1] == 10'),
        ("rhythm has 0 vowels", 'nums(run(["rhythm"]))[-1] == 0')],
       hints=["`.count()` counts one exact string, so you need it once for each vowel.",
              "Lower case the sentence first, so that \"A\" is counted as well as \"a\"."],
       explain="Changing the case once at the start means every later step only has to deal with small letters."),

    Ex("Find and replace", "core",
       """Write a program that asks for a sentence, a piece of text to find, and the text to replace it with. It prints the new sentence, then how many replacements were made.

```
Sentence: the cat sat on the mat
Find: at
Replace with: og
the cog sog on the mog
3
```""",
       '''sentence = input("Sentence: ")
find = input("Find: ")
replace = input("Replace with: ")
''',
       '''sentence = input("Sentence: ")
find = input("Find: ")
replace = input("Replace with: ")
print(sentence.replace(find, replace))
print(sentence.count(find))
''',
       [("Replaces every at in the cat sat on the mat", 'lines(run(["the cat sat on the mat", "at", "og"]))[0] == "the cog sog on the mog"'),
        ("Prints 3 replacements", 'nums(lines(run(["the cat sat on the mat", "at", "og"]))[-1]) == [3]'),
        ("Prints 0 when the text is not there", 'lines(run(["hello", "z", "y"])) == ["hello", "0"]')],
       hints=["`text.replace(old, new)` replaces every copy of `old`.",
              "Count in the original sentence: after replacing, there is nothing left to count."],
       explain="Strings cannot be changed, so `.replace()` builds a brand new string. The original is untouched, which is why it can still be counted afterwards."),

    Ex("Email address parts", "core",
       """An email address is a username, an @ sign, then a domain. Write a program that asks for an email address and prints the username on one line and the domain on the next.

```
Email: sam.jones@school.org.uk
sam.jones
school.org.uk
```""",
       '''email = input("Email: ")
# email.find("@") gives the position of the @ sign
''',
       '''email = input("Email: ")
at = email.find("@")
print(email[:at])
print(email[at + 1:])
''',
       [("Splits sam.jones@school.org.uk correctly", 'lines(run(["sam.jones@school.org.uk"])) == ["sam.jones", "school.org.uk"]'),
        ("Splits a@b.com correctly", 'lines(run(["a@b.com"])) == ["a", "b.com"]'),
        ("Leaves the @ sign out of both parts", 'all("@" not in ln for ln in lines(run(["x@y.org"])))')],
       hints=["`email[:at]` is everything before the position `at`.",
              "The domain starts one character after the @ sign: `email[at + 1:]`."],
       explain="`.find()` returns a position, and slices up to and after that position split the string in two. `.split(\"@\")` would also work, and is covered with lists."),

    Ex("Shift a letter", "challenge",
       """A Caesar cipher shifts each letter along the alphabet, wrapping round from z to a. Write a program that asks for one small letter and a shift, and prints the shifted letter.

```
Letter: x
Shift: 3
a
```""",
       '''letter = input("Letter: ")
shift = int(input("Shift: "))
# ord("a") is 97 and chr(97) is "a"
''',
       '''letter = input("Letter: ")
shift = int(input("Shift: "))
position = ord(letter) - ord("a")
new_position = (position + shift) % 26
print(chr(new_position + ord("a")))
''',
       [("a shifted by 1 is b", 'lines(run(["a", "1"]))[-1] == "b"'),
        ("x shifted by 3 wraps round to a", 'lines(run(["x", "3"]))[-1] == "a"'),
        ("m shifted by 13 is z", 'lines(run(["m", "13"]))[-1] == "z"'),
        ("z shifted by 26 is z again", 'lines(run(["z", "26"]))[-1] == "z"')],
       hints=["Turn the letter into a position from 0 to 25: `ord(letter) - ord(\"a\")`.",
              "Add the shift, then `% 26` to wrap round, then turn the position back into a letter with `chr()`."],
       explain="Every character has a code number. Working with positions 0 to 25 makes the wrap round a single `% 26`."),

    Ex("The middle of a word", "challenge",
       """Write a program that asks for a word and prints its middle character, or its middle two characters if it has an even number of letters. Do it with one slice, without an `if`.

```
Word: python
th
```""",
       '''word = input("Word: ")
n = len(word)
# find a slice that works for both odd and even lengths
''',
       '''word = input("Word: ")
n = len(word)
print(word[(n - 1) // 2:n // 2 + 1])
''',
       [("python gives th", 'lines(run(["python"]))[-1] == "th"'),
        ("level gives v", 'lines(run(["level"]))[-1] == "v"'),
        ("A one letter word gives itself", 'lines(run(["a"]))[-1] == "a"'),
        ("ab gives ab", 'lines(run(["ab"]))[-1] == "ab"'),
        ("Uses no if statement", 'count("If") == 0 and count("IfExp") == 0')],
       hints=["Work out the slice for a 5 letter word, then a 6 letter word. Where does each start and stop?",
              "For 5 letters the slice is 2 to 3, for 6 letters it is 2 to 4: start at `(n - 1) // 2` and stop at `n // 2 + 1`."],
       explain="Integer division rounds down, so `(n - 1) // 2` and `n // 2` are the same for odd lengths and one apart for even ones: exactly the one or two middle characters."),

    Ex("Receipt line", "challenge",
       """A till prints each item on a receipt with its name in a column 12 characters wide, lined up on the left, then its price in a column 8 characters wide, lined up on the right, with 2 decimal places.

Write a program that asks for an item name and its price and prints the receipt line.

```
Item: Tea
Price: 1.5
Tea             1.50
```""",
       '''item = input("Item: ")
price = float(input("Price: "))
# in an f string, {item:<12} lines item up on the left in 12 characters
''',
       '''item = input("Item: ")
price = float(input("Price: "))
print(f"{item:<12}{price:>8.2f}")
''',
       [("Tea at 1.5 prints Tea, then 1.50 at the end of a 20 character line", 'run(["Tea", "1.5"]).rstrip("\\n") == "Tea" + " " * 13 + "1.50"'),
        ("Sandwich at 3.25 lines up the same way", 'run(["Sandwich", "3.25"]).rstrip("\\n") == "Sandwich" + " " * 8 + "3.25"'),
        ("A whole number price gets 2 decimal places", 'run(["Jam", "2"]).rstrip("\\n") == "Jam" + " " * 13 + "2.00"')],
       hints=["`<12` means left aligned in 12 characters, and `>8` means right aligned in 8.",
              "`.2f` means 2 decimal places: put it after the width, as in `{price:>8.2f}`."],
       explain="Format specifiers line text up in columns, which is how receipts, tables and reports are printed."),
]

TOPIC = PTopic(
    slug="string-manipulation",
    title="String Manipulation",
    short="Indexing, slicing, string methods, character codes and f strings.",
    icon="i-pen",
    blurb="Take text apart and put it back together: indexing and slicing, the most useful string methods, character codes and formatted output.",
    skills=["Indexing and slicing, including steps and negative positions", "String methods such as `upper`, `lower`, `count`, `find` and `replace`",
            "Joining and repeating strings", "Character codes with `ord()` and `chr()`", "Lining up output with f strings"],
    revise=[("String manipulation", "/python/string-manipulation/")],
    minutes=70,
    reminder="""
### Indexing and slicing

```python
word = "computer"
print(word[0], word[-1])     # c r: the first and the last character
print(word[0:4])             # comp: from 0 up to, not including, 4
print(word[4:])              # uter: from 4 to the end
print(word[::-1])            # retupmoc: backwards
print(len(word))             # 8
```

### Methods

| Method | What it gives back | Example |
| `upper()`, `lower()` | the text in capitals or small letters | `"Hi".upper()` is `"HI"` |
| `title()` | each word with a capital | `"ada lovelace".title()` |
| `strip()` | the text without spaces at either end | `"  hi ".strip()` is `"hi"` |
| `count(s)` | how many times `s` appears | `"banana".count("a")` is 3 |
| `find(s)` | the position of `s`, or minus 1 | `"banana".find("n")` is 2 |
| `replace(a, b)` | the text with every `a` changed to `b` | `"cat".replace("c", "h")` |

```python
email = "sam@school.org"
at = email.find("@")
print(email[:at], email[at + 1:])
print("@" in email)               # True: in tests whether text contains something
print(ord("a"), chr(98))          # 97 b: character codes
price = 3.5
print(f"{'Tea':<10}{price:>6.2f}")    # line text up in columns
```
""",
    exercises=EXERCISES,
)
