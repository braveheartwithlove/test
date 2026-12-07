The strStr function in Python finds the first occurrence of a substring (needle) within a larger string (haystack) and returns its starting index.

Basic Implementation
A straightforward way to implement strStr is by using a loop to check each substring of the haystack:

def strStr(haystack: str, needle: str) -> int:
    if not needle:
        return 0
    needle_length = len(needle)
    haystack_length = len(haystack)
    for i in range(haystack_length - needle_length + 1):
        if haystack[i:i + needle_length] == needle:
            return i
    return -1

Explanation
Edge Case: If needle is empty, return 0.
Loop: Iterate through haystack, checking each substring of the same length as needle.
Return Index: If a match is found, return the starting index; otherwise, return -1 if no match exists.
Alternative Approach
Using Python's built-in find() method simplifies the implementation:

def strStr(haystack: str, needle: str) -> int:
    return haystack.find(needle)

This method is efficient and concise, leveraging Python's optimized string handling capabilities
.