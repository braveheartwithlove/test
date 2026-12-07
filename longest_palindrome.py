5. Longest Palindromic Substring
Medium

Given a string s, return the longest palindromic substring in s.

Example 1:
Input: s = "babad"
Output: "bab"
Explanation: "aba" is also a valid answer.

Example 2:
Input: s = "cbbd"
Output: "bb"
The most practical way to find the longest palindromic substring in Python is the Expand Around Center approach, which runs in O(n²) time and O(1) extra space.
A palindrome mirrors around its center. Because a palindrome can have either an odd length (centered on a single character, like "aba") or an even length (centered between two characters, like "abba"), you check both cases at every index in the string.

O(n^2), O(n)
def longest_palindrome(s: str) -> str:
    if not s:
        return ""

    start = 0
    max_len = 0

    def expand(left: int, right: int) -> tuple[int, int]:
        # Expand outward while pointers are in bounds and characters match
        while left >= 0 and right < len(s) and s[left] == s[right]:
            left -= 1
            right += 1
        # Return the valid start index and length of the palindrome found
        return left + 1, right - left - 1

    for i in range(len(s)):
        # 1. Check odd-length palindromes (single character center)
        l1, len1 = expand(i, i)
        # 2. Check even-length palindromes (two-character center)
        l2, len2 = expand(i, i + 1)

        # Update tracking variables if a longer palindrome is found
        if len1 > max_len:
            start, max_len = l1, len1
        if len2 > max_len:
            start, max_len = l2, len2

    return s[start : start + max_len]

# Example usage:
print(longest_palindrome("babad"))  # Output: "bab" (or "aba")
print(longest_palindrome("cbbd"))   # Output: "bb"


def longest_palindrome(s: str) -> str:

    def is_palindrome(s):
        n = len(s)
        l, r = 0, n-1
        while l<r:
            if s[l] != s[r]:
                return False
            l, r = l+1, r-1
        return True
        
    longest_len, longest_substring = 0, ''
    n =len(s)
    
    for i in range(n):
        for j in range(i,n):
            substring = s[i:j+1]
            if is_palindrome(substring) and len(substring) > longest_len:
                longest_len = len(substring)
                longest_substring = substring
    return longest_substring
    
    O(N^3)