Palindrome Permutation
Given a string s, return true if a permutation of the string could form a palindrome.

Example 1:

Input: s = "code"
Output: false
Example 2:

Input: s = "aab"
Output: true
Explanation: It can be permuted into "aba".
Example 3:

Input: s = "carerac"
Output: true
Explanation: It can be permuted into "racecar".
Clarifying Questions
When you get asked this question in a real-life environment, it will often be ambiguous (especially at FAANG). Make sure to ask these questions in that case:

Is the input string case-sensitive? For example, should "Racecar" be considered a palindrome?
Can the input string contain non-alphanumeric characters (e.g., spaces, punctuation)? If so, should they be considered?
Can the input string be empty or null? If so, what should the function return?
Is there a limit to the length of the input string?
Are we concerned with Unicode characters or just ASCII?

O(N) O(1)
def can_form_palindrome(input_string):
    character_counts = {}
    for character in input_string:
        character_counts[character] = character_counts.get(character, 0) + 1

    odd_count = 0

    # Count characters appearing an odd number of times
    for character in character_counts:
        if character_counts[character] % 2 != 0:
            odd_count += 1

    # A palindrome can have at most one character with an odd count
    if odd_count > 1:
        return False

    return True