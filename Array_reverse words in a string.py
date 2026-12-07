To reverse the order of words in a sentence in Python, use the split() and join() methods with slicing.

1. Reverse Word Order (Most Common)

This flips the sequence of words while keeping the words themselves spelled forwards.
python
sentence = "Python is fun"
reversed_sentence = " ".join(sentence.split()[::-1])

print(reversed_sentence)
# Output: "fun is Python"
Use code with caution.
• sentence.split(): Breaks the string into a list of words and automatically removes extra spaces.
• [::-1]: Reverses the list of words.
• " ".join(...): Combines the reversed list back into a single string separated by spaces.
(Note: Alternatively, you can use Python's built-in reversed() function instead of slicing: " ".join(reversed(sentence.split())).)

2. Reverse Each Individual Word (In Place)

If you want to keep the words in their original order but spell each word backwards, apply slicing inside a generator expression:
python
sentence = "Python is fun"
reversed_words = " ".join(word[::-1] for word in sentence.split())

print(reversed_words)
# Output: "nohtyP si nuf"
Use code with caution.
If you have special requirements, let me know if you need to:
• Preserve exact whitespace (multiple spaces or tabs)
• Keep punctuation attached to the original word positions
I can adjust the code using regular expressions (re) to handle those edge cases.
Greg Hogg's Python solution for LeetCode 151 (Reverse Words in a String) uses a backward-scanning two-pointer approach (avoiding built-in split() and reverse() functions) to parse, reverse, and collect each word into a list.

Python Solution

python
class Solution:
    def reverseWords(self, s: str) -> str:
        words = []
        n = len(s)
        i = n - 1
        
        while i >= 0:
            # 1. Skip trailing/multiple spaces
            while i >= 0 and s[i] == ' ':
                i -= 1
            if i < 0:
                break
                
            # 2. Collect characters of the current word (in reverse order)
            word = []
            while i >= 0 and s[i] != ' ':
                word.append(s[i])
                i -= 1
                
            # 3. Reverse the collected characters back to normal order using two pointers
            L, R = 0, len(word) - 1
            while L < R:
                word[L], word[R] = word[R], word[L]
                L += 1
                R -= 1
                
            words.append("".join(word))
            
        return " ".join(words)