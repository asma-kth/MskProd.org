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

NO_BRANCH = 'count("If") + count("IfExp") + count("For") + count("While") == 0'

EXERCISES += [
    Ex("Mask a card number", "core",
       """Receipts hide all but the last 4 digits of a card number. Write a program that asks for a card number and prints it with every digit except the last 4 replaced by a star. Card numbers can be different lengths.

```
Card: 4929123456785678
************5678
```""",
       '''card = input("Card: ")
''',
       '''card = input("Card: ")
print("*" * (len(card) - 4) + card[-4:])
''',
       [("16 digits: 12 stars, then 5678", 'lines(run(["4929123456785678"]))[-1] == "************5678"'),
        ("15 digits: 11 stars, then the last 4", 'lines(run(["371449635398431"]))[-1] == "***********8431"'),
        ("Exactly 4 digits: nothing is hidden", 'lines(run(["1234"]))[-1] == "1234"'),
        ("No if and no loops", NO_BRANCH)],
       hints=["`card[-4:]` is the last 4 characters.",
              "`\"*\" * n` makes a string of n stars. How many digits are hidden?"],
       wrong=['''card = input("Card: ")
print("************" + card[-4:])
'''],
       explain="Working the number of stars out from `len()` means the same line works for any length of card."),

    Ex("Reformat a date", "core",
       """Some systems store dates as 8 digits, year then month then day, such as 20240315. Write a program that asks for a date in that form and prints it as day/month/year.

```
Date: 20240315
15/03/2024
```""",
       '''date = input("Date: ")
''',
       '''date = input("Date: ")
print(date[6:] + "/" + date[4:6] + "/" + date[:4])
''',
       [("20240315 becomes 15/03/2024", 'lines(run(["20240315"]))[-1] == "15/03/2024"'),
        ("19991231 becomes 31/12/1999", 'lines(run(["19991231"]))[-1] == "31/12/1999"'),
        ("20000101 keeps its zeros: 01/01/2000", 'lines(run(["20000101"]))[-1] == "01/01/2000"')],
       hints=["The year is the first 4 characters, `date[:4]`.",
              "The month is characters 4 and 5, `date[4:6]`, and the day is the rest."],
       wrong=['''date = input("Date: ")
print(date[6:] + "/" + date[4:5] + "/" + date[:4])
'''],
       explain="A slice stops before its end position, so `date[4:6]` is two characters. Storing dates year first means they sort into date order as plain text."),

    Ex("File name and extension", "core",
       """A file's extension is everything after its last dot. Write a program that asks for a file name and prints the name before the last dot on one line and the extension on the next.

```
File: holiday.photo.jpeg
holiday.photo
jpeg
```""",
       '''file = input("File: ")
''',
       '''file = input("File: ")
dot = file.rfind(".")
print(file[:dot])
print(file[dot + 1:])
''',
       [("notes.txt splits into notes and txt", 'lines(run(["notes.txt"])) == ["notes", "txt"]'),
        ("holiday.photo.jpeg uses the last dot", 'lines(run(["holiday.photo.jpeg"])) == ["holiday.photo", "jpeg"]'),
        ("archive.tar.gz splits into archive.tar and gz", 'lines(run(["archive.tar.gz"])) == ["archive.tar", "gz"]')],
       hints=["`.find()` searches from the start, `.rfind()` from the end.",
              "Slice up to the dot, then from one character after it."],
       wrong=['''file = input("File: ")
dot = file.find(".")
print(file[:dot])
print(file[dot + 1:])
'''],
       explain="`.find()` would split at the first dot and give `photo.jpeg` as the extension. Operating systems use the last dot to decide which app opens a file."),

    Ex("Colours in hex", "core",
       """Web pages write colours as a # and three pairs of hexadecimal digits for red, green and blue, such as #FFA500 for orange. Write a program that asks for the red, green and blue amounts, each from 0 to 255, and prints the colour code in capitals.

```
Red: 255
Green: 165
Blue: 0
#FFA500
```""",
       '''red = int(input("Red: "))
green = int(input("Green: "))
blue = int(input("Blue: "))
''',
       '''red = int(input("Red: "))
green = int(input("Green: "))
blue = int(input("Blue: "))
print(f"#{red:02X}{green:02X}{blue:02X}")
''',
       [("255, 165, 0 is #FFA500", 'lines(run(["255", "165", "0"]))[-1] == "#FFA500"'),
        ("18, 52, 86 is #123456", 'lines(run(["18", "52", "86"]))[-1] == "#123456"'),
        ("Small amounts keep two digits: 1, 2, 3 is #010203, and black is #000000", 'lines(run(["1", "2", "3"]))[-1] == "#010203" and lines(run(["0", "0", "0"]))[-1] == "#000000"')],
       hints=["In an f string, `{n:X}` shows n in hexadecimal with capital letters.",
              "`{n:02X}` pads it to 2 digits with a leading zero."],
       wrong=['''red = int(input("Red: "))
green = int(input("Green: "))
blue = int(input("Blue: "))
print(f"#{red:X}{green:X}{blue:X}")
'''],
       explain="Without the padding, 1, 2, 3 would come out as #123, which a browser reads as a quite different colour."),

    Ex("Binary text", "core",
       """Write a program that asks for a binary number, prints its value in denary, then prints the same number as 8 bits with leading zeros.

```
Binary: 101101
45
00101101
```""",
       '''bits = input("Binary: ")
''',
       '''bits = input("Binary: ")
n = int(bits, 2)
print(n)
print(f"{n:08b}")
''',
       [("101101 is 45, or 00101101 as 8 bits", 'lines(run(["101101"])) == ["45", "00101101"]'),
        ("11111111 is 255", 'lines(run(["11111111"])) == ["255", "11111111"]'),
        ("1000000 is 64, or 01000000", 'lines(run(["1000000"])) == ["64", "01000000"]'),
        ("0 is 0, or 00000000", 'lines(run(["0"])) == ["0", "00000000"]')],
       hints=["`int(text, 2)` reads text as a base 2 number.",
              "`f\"{n:08b}\"` writes n in binary, padded with zeros to 8 digits."],
       wrong=['''bits = input("Binary: ")
print(int(bits))
print(bits)
'''],
       explain="`int()` reads in base 10 unless told otherwise, so `int(\"101101\")` is one hundred and one thousand, one hundred and one."),

    Ex("Rotate a word", "stretch",
       """Write a program that asks for a word and a whole number k, and prints the word rotated k places to the left: the first k letters move to the end. k can be bigger than the word, or negative, which rotates to the right. Do not use `if` or loops.

```
Word: python
k: 2
thonpy
```""",
       '''word = input("Word: ")
k = int(input("k: "))
''',
       '''word = input("Word: ")
k = int(input("k: "))
k = k % len(word)
print(word[k:] + word[:k])
''',
       [("python rotated by 2 is thonpy", 'lines(run(["python", "2"]))[-1] == "thonpy"'),
        ("Rotating by 8 is the same as by 2", 'lines(run(["python", "8"]))[-1] == "thonpy"'),
        ("`-1` rotates right: npytho", 'lines(run(["python", "-1"]))[-1] == "npytho"'),
        ("A whole turn changes nothing: abc rotated by 3 is abc", 'lines(run(["abc", "3"]))[-1] == "abc"'),
        ("No if and no loops", NO_BRANCH)],
       hints=["`word[k:] + word[:k]` moves the first k letters to the end.",
              "`k % len(word)` turns any k, even a negative one, into a number from 0 to len(word) minus 1."],
       wrong=['''word = input("Word: ")
k = int(input("k: "))
print(word[k:] + word[:k])
'''],
       explain="Without `%`, a k of 8 slices past the end and prints python unchanged. Python's `%` always gives an answer with the same sign as the divisor, so `-1 % 6` is 5."),

    Ex("Three names to initials", "stretch",
       """Write a program that asks for a full name of exactly three names, separated by single spaces, in any mix of capitals, and prints the first two as initials and the last name with a capital first letter. Do not use `split()`, `if` or loops: find the spaces instead.

```
Name: ada byron lovelace
A. B. Lovelace
```""",
       '''name = input("Name: ")
''',
       '''name = input("Name: ")
first_space = name.find(" ")
last_space = name.rfind(" ")
first = name[:first_space]
middle = name[first_space + 1:last_space]
last = name[last_space + 1:]
print(f"{first[0].upper()}. {middle[0].upper()}. {last.capitalize()}")
''',
       [("ada byron lovelace becomes A. B. Lovelace", 'lines(run(["ada byron lovelace"]))[-1] == "A. B. Lovelace"'),
        ("ALAN mathison TURING becomes A. M. Turing", 'lines(run(["ALAN mathison TURING"]))[-1] == "A. M. Turing"'),
        ("Single letters work: x y z becomes X. Y. Z", 'lines(run(["x y z"]))[-1] == "X. Y. Z"'),
        ("Finds the spaces itself", 'not uses(r"\\.split\\s*\\(") and ' + NO_BRANCH)],
       hints=["`.find(\" \")` is the first space and `.rfind(\" \")` the last one. The middle name is between them.",
              "`.capitalize()` gives a capital first letter and makes the rest small."],
       wrong=['''name = input("Name: ")
first_space = name.find(" ")
last_space = name.rfind(" ")
print(f"{name[0].upper()}. {name[first_space + 1].upper()}. {name[last_space + 1:]}")
'''],
       explain="Slicing between two positions you have found is the same idea `split()` uses inside. `.title()` would also capitalise, but it gets names like McDonald wrong."),

    Ex("Text in brackets", "stretch",
       """A sentence contains one pair of round brackets, always with a space before the opening bracket. Write a program that prints the text inside the brackets, then the sentence with the brackets, their contents and the space before them taken out.

```
Sentence: The CPU (central processing unit) runs programs
central processing unit
The CPU runs programs
```""",
       '''sentence = input("Sentence: ")
''',
       '''sentence = input("Sentence: ")
start = sentence.find("(")
end = sentence.find(")")
print(sentence[start + 1:end])
print(sentence[:start - 1] + sentence[end + 1:])
''',
       [("Pulls out central processing unit", 'lines(run(["The CPU (central processing unit) runs programs"])) == ["central processing unit", "The CPU runs programs"]'),
        ("Works with short brackets", 'lines(run(["Use RAM (memory) wisely"])) == ["memory", "Use RAM wisely"]'),
        ("Works when the brackets end the sentence", 'lines(run(["Python (a language)"])) == ["a language", "Python"]'),
        ("No if and no loops", NO_BRANCH)],
       hints=["Find the positions of `(` and `)`. The text inside starts one after the first.",
              "Keep everything before the space, `sentence[:start - 1]`, and everything after the closing bracket."],
       wrong=['''sentence = input("Sentence: ")
start = sentence.find("(")
end = sentence.find(")")
print(sentence[start:end + 1])
print(sentence[:start] + sentence[end + 1:])
'''],
       explain="Off by one errors are the classic slicing bug: each end of a slice needs checking against a real example."),

    Ex("Postcode pattern", "stretch",
       """Postcodes in one town have the pattern of two letters, two digits, a space, a digit and two letters, such as AB12 3CD, in capitals or not. Write a program that asks for a postcode and prints `True` if it fits the pattern exactly and `False` if not. Do not use `if`.

```
Postcode: AB12 3CD
True
```""",
       '''code = input("Postcode: ")
''',
       '''code = input("Postcode: ")
ok = (len(code) == 8 and code[:2].isalpha() and code[2:4].isdigit()
      and code[4] == " " and code[5].isdigit() and code[6:].isalpha())
print(ok)
''',
       [("AB12 3CD and ab12 3cd fit", 'lines(run(["AB12 3CD"]))[-1] == "True" and lines(run(["ab12 3cd"]))[-1] == "True"'),
        ("A digit in a letter place does not fit: A112 3CD", 'lines(run(["A112 3CD"]))[-1] == "False"'),
        ("Too short or no space does not fit", 'lines(run(["AB12 3C"]))[-1] == "False" and lines(run(["AB123CDE"]))[-1] == "False"'),
        ("An extra space does not fit", 'lines(run(["AB12  3C"]))[-1] == "False"'),
        ("No if", 'count("If") + count("IfExp") == 0')],
       hints=["`.isalpha()` and `.isdigit()` say whether a slice is all letters or all digits.",
              "Check the length first: `and` stops at the first False, so a short postcode is never sliced past its end."],
       wrong=['''code = input("Postcode: ")
print(code[:2].isalpha() and code[2:4].isdigit() and code[5].isdigit() and code[6:].isalpha())
'''],
       explain="Every part of the pattern needs its own test, including the length and the space. This kind of check is called a format check, a form of validation."),

    Ex("Palindromic sentences", "stretch",
       """A sentence is a palindrome if its letters read the same both ways, ignoring capitals, spaces and the punctuation marks , . ! ? and '. Write a program that asks for a sentence and prints `True` or `False`. Do not use `if` or loops.

```
Sentence: Never odd or even.
True
```""",
       '''text = input("Sentence: ")
''',
       '''text = input("Sentence: ").lower()
text = text.replace(" ", "").replace(",", "").replace(".", "")
text = text.replace("!", "").replace("?", "").replace("'", "")
print(text == text[::-1])
''',
       [("Never odd or even. is a palindrome", 'lines(run(["Never odd or even."]))[-1] == "True"'),
        ("Was it a car or a cat I saw? is a palindrome", 'lines(run(["Was it a car or a cat I saw?"]))[-1] == "True"'),
        ("Madam, I'm Adam. is a palindrome", 'lines(run(["Madam, I\'m Adam."]))[-1] == "True"'),
        ("Hello, world! is not", 'lines(run(["Hello, world!"]))[-1] == "False"'),
        ("No if and no loops", NO_BRANCH)],
       hints=["`.replace(\",\", \"\")` removes every comma. Replacements can be chained one after another.",
              "Make everything small with `.lower()` first, then compare the text with `text[::-1]`."],
       wrong=['''text = input("Sentence: ")
text = text.replace(" ", "").replace(",", "").replace(".", "")
text = text.replace("!", "").replace("?", "").replace("'", "")
print(text == text[::-1])
'''],
       explain="Cleaning the data first, then doing a simple comparison, is a pattern you will use again and again."),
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
