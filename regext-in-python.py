import re

txt = "The rain in Spain"
x = re.search("^The.*Spain$", txt)

print(x)



# Find the First Match: re.search()
# Scans a string and returns a match object for the first occurrence found (or None if nothing matches).

text = "My order number is 4829 and my backup is 1024."
match = re.search(r"\d+", text)

if match:
  print(match.group()) 



# Find All Matches: re.findall()
# Returns a list of all matching strings found anywhere in the text.

text = "My order number is 4829 and my backup is 1024."
numbers = re.findall(r"\d+", text)

print(numbers)  # Output: ['4829', '1024']



# Replace Text: re.sub()
# Finds all matches of a pattern and replaces them with new text.

text = "Call me at 555-1234."
hidden = re.sub(r"\d", "*", text)

print(hidden)  # Output: Call me at ***-****.



# Split Text: re.split()
# Splits a string into a list wherever the pattern matches (like .split(), but supports multiple delimiters).


text = "apple, banana; orange grape"
fruits = re.split(r"[,;\s]+", text)

print(fruits)  # Output: ['apple', 'banana', 'orange', 'grape']



# Practical Example: Extracting Emails
# Combining these symbols lets you pull structured data out of messy text:

text = "Contact support@example.com or sales_team@company.org for info."

# Pattern: [word chars/dots/dashes] + @ + [word chars/dots] + . + [2+ letters]
emails = re.findall(r"[\w.-]+@[\w.-]+\.[a-zA-Z]{2,}", text)

print(emails)  # Output: ['support@example.com', 'sales_team@company.org']


'''
COMMON PATTERN

\d	Any digit (0–9)	r"\d\d"	"42", "99"
\w	Any word character (letters, digits, _)	r"\w+"	"hello", "user_1"
\s	Any whitespace (space, tab, newline)	r"hi\sthere"	"hi there"
.	Any single character (except newline)	r"c.t"	"cat", "cot", "c9t"
+	1 or more of the previous character	r"\d+"	"7", "4829"
*	0 or more of the previous character	r"ab*c"	"ac", "abc", "abbbc"
?	0 or 1 (makes it optional)	r"colou?r"	"color", "colour"
^ / $	Start (^) or end ($) of the string	r"^Hello"	"Hello world" (only at start)
[...]	Any single character inside the brackets	r"[aeiou]"	Any lowercase vowel

'''


# Ref :https://www.w3schools.com/python/python_regex.asp