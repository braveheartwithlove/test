28. Find the Index of the First Occurrence in a String
Easy

Given two strings needle and haystack, return the index of the first occurrence of needle in haystack, or -1 if needle is not part of haystack.

Example 1:

Input: haystack = "sadbutsad", needle = "sad"
Output: 0
Explanation: "sad" occurs at index 0 and 6.
The first occurrence is at index 0, so we return 0.
Example 2:

Input: haystack = "leetcode", needle = "leeto"
Output: -1
Explanation: "leeto" did not occur in "leetcode", so we return -1.

To find the index of the first occurrence of needle inside haystack, scan haystack from left to right and return the starting index of the first full match, or -1 if it doesn't appear.

Sliding Window / Brute Force (Python)

Check every slice of length len(needle) from index 0 up to len(haystack) - len(needle).


def strStr(haystack: str, needle: str) -> int:
    n, m = len(haystack), len(needle)
    if m == 0:
        return 0
    if m > n:
        return -1

    for i in range(n - m + 1):
        if haystack[i : i + m] == needle:
            return i
    return -1

#Time O (H*N), Space O(1)
def strStr(haystack: str, needle: str) -> int:
    H, N = len(haystack), len(needle)):
    n=0
    
    for h in range(H):
        s = h
        while s <H and n <N and haystack[s] == needle[n]
            s, n = s+1, n+1
        if n==N: return h
        else: n = 0

    return -1