"""
LeetCode Problem 58: Length of Last Word
Difficulty: Easy

Given a string s consisting of words and spaces, return the length of the last word in the string.
A word is a maximal substring consisting of non-space characters only.

Example 1:
    Input: s = "Hello World"
    Output: 5
    Explanation: The last word is "World" with length 5.

Example 2:
    Input: s = "   fly me   to   the moon  "
    Output: 4
    Explanation: The last word is "moon" with length 4.

Example 3:
    Input: s = "luffy is still joyboy"
    Output: 6
    Explanation: The last word is "joyboy" with length 6.

Constraints:
    - 1 <= s.length <= 10^4
    - s consists of only English letters and spaces ' '.
    - There is at least one word in s.
"""


def length_of_last_word(s: str) -> int:
    """
    Find length of last word by traversing from the end.
    
    Time complexity: O(n) in worst case, but often much better
    Space complexity: O(1)
    
    Args:
        s: Input string with words and spaces
        
    Returns:
        Length of the last word
    """
    # Remove trailing spaces and split would be simple:
    # return len(s.strip().split()[-1])
    
    # Manual approach for better understanding:
    i = len(s) - 1
    
    # Skip trailing spaces
    while i >= 0 and s[i] == ' ':
        i -= 1
    
    # Count characters of the last word
    length = 0
    while i >= 0 and s[i] != ' ':
        length += 1
        i -= 1
    
    return length


def length_of_last_word_split(s: str) -> int:
    """
    Simple solution using built-in string methods.
    
    Args:
        s: Input string with words and spaces
        
    Returns:
        Length of the last word
    """
    return len(s.strip().split()[-1])
