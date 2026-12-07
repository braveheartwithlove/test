The cleanest way to find the length of the last word in Python is using len(s.split()[-1]).

1. Built-in split() (Most Pythonic)

Using .split() without arguments automatically strips leading/trailing spaces and splits the string by any whitespace.
python
def length_of_last_word(s: str) -> int:
    words = s.split()
    return len(words[-1]) if words else 0

# Example
print(length_of_last_word("   fly me   to   the moon  "))  # Output: 4
Use code with caution.
• Time Complexity. O(N), where N is the length of the string.
• Space Complexity. O(N) to store the list of split words.

2. Reverse Traversal (Optimal Memory)

def length_of_last_word(s: str) -> int:
    length = 0
    i = len(s) - 1
    
    # ignor end whitespace
    while s[i] == ' ':
        i -= 1
        
    # Count characters of the last word
    while i >= 0 and s[i] != ' ':
        length += 1
        i -= 1
        
    return length

• Time Complexity. O(N) in the worst case, though it stops as soon as it finishes reading the last word.
• Space Complexity. O(1) since it only tracks pointers and a counter.

Approach Comparison


Approach	Readability	Space Complexity	Best For
s.split()[-1]	High	O(N)	Everyday scripts and quick solutions
Reverse Pointer	Moderate	O(1)	Coding interviews and large strings
