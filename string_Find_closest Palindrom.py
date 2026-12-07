Find the Closest Palindrome

Given a string n representing an integer, return the closest integer (not including itself), which is a palindrome. If there is a tie, return the smaller one.

The closest is defined as the absolute difference minimized between two integers.

Example 1:

Input: n = "123"
Output: "121"
Example 2:

Input: n = "1"
Output: "0"
Explanation: 0 and 2 are the closest palindromes but we return the smallest which is 0.
Constraints:

1 <= n.length <= 18
n consists of only digits.
n does not have leading zeros.
n is representing an integer in the range [1, 1018 - 1].

def nearestPalindromic(n: str) -> str:
    length = len(n)
    # 1. Edge cases for numbers with one more or one fewer digit (e.g., 999 -> 1001, 1000 -> 999)
    candidates = {
        10**(length - 1) - 1,
        10**length + 1
    }
    
    # 2. Extract the first half (prefix) and generate palindromes by mirroring prefix - 1, prefix, and prefix + 1
    prefix = int(n[:(length + 1) // 2])
    
    for i in [-1, 0, 1]:
        p = str(prefix + i)
        if length % 2 == 0:
            candidate = p + p[::-1]
        else:
            candidate = p + p[:-1][::-1]
        candidates.add(int(candidate))
        
    # 3. Remove the original number itself from the candidates
    num = int(n)
    candidates.discard(num)
    
    # 4. Find the candidate with the minimum absolute difference (tie-breaker: smaller integer)
    closest = min(candidates, key=lambda x: (abs(x - num), x))
    
    return str(closest)
