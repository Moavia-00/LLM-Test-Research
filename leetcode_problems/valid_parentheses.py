"""
LeetCode Problem 20: Valid Parentheses
Difficulty: Easy

Given a string s containing just the characters '(', ')', '{', '}', '[' and ']', 
determine if the input string is valid.

An input string is valid if:
1. Open brackets must be closed by the same type of brackets.
2. Open brackets must be closed in the correct order.
3. Every close bracket has a corresponding open bracket of the same type.

Example 1:
    Input: s = "()"
    Output: true

Example 2:
    Input: s = "()[]{}"
    Output: true

Example 3:
    Input: s = "(]"
    Output: false

Constraints:
    - 1 <= s.length <= 10^4
    - s consists of parentheses only '()[]{}'.
"""

from typing import Dict


def is_valid(s: str) -> bool:
    """
    Check if parentheses are valid using stack.
    
    Uses a stack to track opening brackets and matches them with
    corresponding closing brackets. Each closing bracket should
    match the most recent unmatched opening bracket.
    
    Time complexity: O(n) where n is length of string
    Space complexity: O(n) for the stack in worst case
    
    Args:
        s: String containing only parentheses characters
        
    Returns:
        True if parentheses are valid, False otherwise
    """
    if not s:
        return True
    
    # Stack to store opening brackets
    stack = []
    
    # Mapping of closing to opening brackets
    bracket_map: Dict[str, str] = {
        ')': '(',
        '}': '{',
        ']': '['
    }
    
    for char in s:
        if char in bracket_map:  # Closing bracket
            # Check if stack is empty or top doesn't match
            if not stack or stack.pop() != bracket_map[char]:
                return False
        else:  # Opening bracket
            stack.append(char)
    
    # Valid if all brackets are matched (stack is empty)
    return len(stack) == 0


def is_valid_optimized(s: str) -> bool:
    """
    Optimized version with early termination.
    
    Args:
        s: String containing only parentheses characters
        
    Returns:
        True if parentheses are valid, False otherwise
    """
    # Odd length strings can never be valid
    if len(s) % 2 == 1:
        return False
    
    stack = []
    pairs = {'(': ')', '{': '}', '[': ']'}
    
    for char in s:
        if char in pairs:  # Opening bracket
            stack.append(char)
        else:  # Closing bracket
            if not stack or pairs[stack.pop()] != char:
                return False
    
    return len(stack) == 0


def is_valid_counter(s: str) -> bool:
    """
    Alternative approach using counters (works only for single type).
    This approach only works if we have just one type of bracket.
    
    Args:
        s: String containing only one type of parentheses
        
    Returns:
        True if parentheses are valid, False otherwise
    """
    counter = 0
    
    for char in s:
        if char == '(':
            counter += 1
        elif char == ')':
            counter -= 1
            # More closing than opening brackets
            if counter < 0:
                return False
    
    return counter == 0
