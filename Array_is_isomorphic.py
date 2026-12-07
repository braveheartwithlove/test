Two strings s and t are isomorphic if the characters in s can be replaced one-to-one to get t while preserving character order. No two characters may map to the same character, though a character can map to itself.

1. Optimal Approach: Two Hash Maps

This is the best approach for coding interviews (such as LeetCode 205: Isomorphic Strings, an interactive coding page with test cases) because it runs in O(n) time and allows early exit on a mismatch.
python
def is_isomorphic(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False

    s_to_t = {}
    t_to_s = {}

    for char_s, char_t in zip(s, t):
        # Check if char_s already maps to a different character
        if char_s in s_to_t and s_to_t[char_s] != char_t:
            return False
        # Check if char_t is already mapped from a different character
        if char_t in t_to_s and t_to_s[char_t] != char_s:
            return False

        s_to_t[char_s] = char_t
        t_to_s[char_t] = char_s

    return True

# Examples
print(is_isomorphic("egg", "add"))     # True ('e'->'a', 'g'->'d')
print(is_isomorphic("foo", "bar"))     # False ('o' cannot map to both 'a' and 'r')
print(is_isomorphic("paper", "title")) # True



2. Pythonic One-Liner: zip and set

You can verify a strict one-to-one mapping by ensuring the number of unique paired characters equals the number of unique characters in each individual string.
python
def is_isomorphic(s: str, t: str) -> bool:
    return len(s) == len(t) and len(set(zip(s, t))) == len(set(s)) == len(set(t))
    
    
def is_isomorphic(s: str, t: str) -> bool:
    S, T = len(s),len(t)
    if S != T: return False

    mapping = {}
    sett = set{}

    for i in range(T):
        # Check if char_s already maps to a different character
        if s[i] not in mapping:
            if t[i] in sett: 
                return False
            else:
                mapping[s[i]] = t[[i]]
                sett.add(t[i])
        elif mapping[s[i]] != t[[i]]:
            return False
        
    return True