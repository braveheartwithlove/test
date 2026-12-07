68. Text Justification

Given an array of strings words and a width maxWidth, format the text such that each line has exactly maxWidth characters and is fully (left and right) justified.

You should pack your words in a greedy approach; that is, pack as many words as you can in each line. Pad extra spaces ' ' when necessary so that each line has exactly maxWidth characters.

Extra spaces between words should be distributed as evenly as possible. If the number of spaces on a line does not divide evenly between words, the empty slots on the left will be assigned more spaces than the slots on the right.

For the last line of text, it should be left-justified, and no extra space is inserted between words.

Note:

A word is defined as a character sequence consisting of non-space characters only.
Each word's length is guaranteed to be greater than 0 and not exceed maxWidth.
The input array words contains at least one word.
 

Example 1:

Input: words = ["This", "is", "an", "example", "of", "text", "justification."], maxWidth = 16
Output:
[
   "This    is    an",
   "example  of text",
   "justification.  "
]
Example 2:

Input: words = ["What","must","be","acknowledgment","shall","be"], maxWidth = 16
Output:
[
  "What   must   be",
  "acknowledgment  ",
  "shall be        "
]
Explanation: Note that the last line is "shall be    " instead of "shall     be", because the last line must be left-justified instead of fully-justified.
Note that the second line is also left-justified because it contains only one word.
Example 3:

Input: words = ["Science","is","what","we","understand","well","enough","to","explain","to","a","computer.","Art","is","everything","else","we","do"], maxWidth = 20
Output:
[
  "Science  is  what we",
  "understand      well",
  "enough to explain to",
  "a  computer.  Art is",
  "everything  else  we",
  "do                  "
]
 def full_justify(words: list[str], max_width: int) -> list[str]:
    res = []
    line = []
    line_length = 0  # Total character count of words currently in 'line'

    for word in words:
        # Check if adding the new word (plus at least 1 space per existing word) exceeds max_width
        if line_length + len(line) + len(word) > max_width:
            spaces_to_add = max_width - line_length
            gaps = len(line) - 1

            if gaps == 0:
                # Single-word line: left-justify and pad spaces on the right
                res.append(line[0] + " " * spaces_to_add)
            else:
                # Distribute spaces evenly, assigning extra spaces from left to right
                base_spaces = spaces_to_add // gaps
                extra_spaces = spaces_to_add % gaps

                for i in range(extra_spaces):
                    line[i] += " "

                res.append((" " * base_spaces).join(line))

            # Reset for the next line
            line = [word]
            line_length = len(word)
        else:
            line.append(word)
            line_length += len(word)

    # Handle the last line: left-justified with single spaces between words
    last_line = " ".join(line)
    res.append(last_line + " " * (max_width - len(last_line)))

    return res


# Example Usage
words = ["This", "is", "an", "example", "of", "text", "justification."]
max_width = 16
for row in full_justify(words, max_width):
    print(f'"{row}"')
Use code with caution.

How It Works

• Greedy Line Packing. Words are added to the current line until line_length + len(line) + len(word) exceeds max_width. Here, len(line) accounts for the minimum required single space between each word.
• Even Space Distribution. Using integer division (//) and modulo (%), the remaining spaces are split across the gaps (len(line) - 1). The extra_spaces are appended one by one to the leftmost words before joining the list.
• Edge Cases. Single-word lines and the final line are left-justified by joining words with a single space and padding the remaining width on the right.
• Complexity. Time Complexity is O(N) where N is the total number of characters across all words, and Space Complexity is O(M) to store the output lines of width max_width.
