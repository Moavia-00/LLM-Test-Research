"""
LeetCode Problem 3: Longest Substring Without Repeating Characters
Difficulty: Medium

Given a string s, find the length of the longest substring without repeating characters.

Example 1:
    Input: s = "abcabcbb"
    Output: 3
    Explanation: The answer is "abc", with the length of 3.

Example 2:
    Input: s = "bbbbb"
    Output: 1
    Explanation: The answer is "b", with the length of 1.

Example 3:
    Input: s = "pwwkew"
    Output: 3
    Explanation: The answer is "wke", with the length of 3.
    Notice that the answer must be a substring, "pwke" is a subsequence and not a substring.

Constraints:
    - 0 <= s.length <= 5 * 10^4
    - s consists of English letters, digits, symbols and spaces.
"""

from typing import Dict


def length_of_longest_substring(s: str) -> int:
    """
    Find length of longest substring without repeating characters using sliding window.
    
    This implementation uses a sliding window approach with a hash map to track
    character positions. When a repeating character is found, the window start
    is moved to avoid the repetition.
    
    Time complexity: O(n) where n is the length of the string
    Space complexity: O(min(m, n)) where m is the character set size
    
    Args:
        s: Input string to analyze
        
    Returns:
        Length of the longest substring without repeating characters
    """
    char_map: Dict[str, int] = {}
    start = 0
    max_length = 0
    
    for end in range(len(s)):
        current_char = s[end]
        
        # If character is seen and is within current window
        if current_char in char_map and char_map[current_char] >= start:
            start = char_map[current_char] + 1
        
        # Update character position
        char_map[current_char] = end
        
        # Update maximum length
        max_length = max(max_length, end - start + 1)
    
    return max_length


def length_of_longest_substring_set(s: str) -> int:
    """
    Alternative solution using set for character tracking.
    
    Args:
        s: Input string to analyze
        
    Returns:
        Length of the longest substring without repeating characters
    """
    char_set = set()
    left = 0
    max_length = 0
    
    for right in range(len(s)):
        while s[right] in char_set:
            char_set.remove(s[left])
            left += 1
        
        char_set.add(s[right])
        max_length = max(max_length, right - left + 1)
    
    return max_length
