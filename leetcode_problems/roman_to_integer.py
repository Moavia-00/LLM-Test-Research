"""
LeetCode Problem 13: Roman to Integer
Difficulty: Easy

Roman numerals are represented by seven different symbols: I, V, X, L, C, D and M.

Symbol       Value
I             1
V             5
X             10
L             50
C             100
D             500
M             1000

For example, 2 is written as II in Roman numeral, just two ones added together. 
12 is written as XII, which is simply X + II. The number 27 is written as XXVII, 
which is XX + V + II.

Roman numerals are usually written largest to smallest from left to right. 
However, the numeral for four is not IIII. Instead, the number four is written 
as IV. Because the one is before the five we subtract it making four. The same 
principle applies to the number nine, which is written as IX. There are six 
instances where subtraction is used:

- I can be placed before V (5) and X (10) to make 4 and 9.
- X can be placed before L (50) and C (100) to make 40 and 90.
- C can be placed before D (500) and M (1000) to make 400 and 900.

Given a roman numeral, convert it to an integer.

Example 1:
    Input: s = "III"
    Output: 3
    Explanation: III = 3.

Example 2:
    Input: s = "LVIII"
    Output: 58
    Explanation: L = 50, V= 5, III = 3.

Example 3:
    Input: s = "MCMXC"
    Output: 1994
    Explanation: M = 1000, CM = 900, XC = 90.

Constraints:
    - 1 <= s.length <= 15
    - s contains only the characters ('I', 'V', 'X', 'L', 'C', 'D', 'M').
    - It is guaranteed that s is a valid roman numeral in the range [1, 3999].
"""

from typing import Dict


def roman_to_int(s: str) -> int:
    """
    Convert Roman numeral to integer using single-pass approach.
    
    This implementation processes the string from left to right, checking if
    the current character forms a subtraction case with the next character.
    If so, we subtract; otherwise, we add the character's value.
    
    Time Complexity: O(n) where n is the length of the string
    Space Complexity: O(1) - using constant space for the lookup map
    
    Args:
        s: Valid Roman numeral string
        
    Returns:
        Integer representation of the Roman numeral
    """
    # Map of Roman numerals to their integer values
    roman_values = {
        'I': 1,
        'V': 5,
        'X': 10,
        'L': 50,
        'C': 100,
        'D': 500,
        'M': 1000
    }
    
    result = 0
    i = 0
    
    while i < len(s):
        # Check if current character forms a subtraction pair with next
        if i + 1 < len(s) and roman_values[s[i]] < roman_values[s[i + 1]]:
            # Subtraction case: IV, IX, XL, XC, CD, CM
            result += roman_values[s[i + 1]] - roman_values[s[i]]
            i += 2  # Skip both characters
        else:
            # Normal case: add current character's value
            result += roman_values[s[i]]
            i += 1
    
    return result


def roman_to_int_with_pairs(s: str) -> int:
    """
    Alternative solution using explicit subtraction pair mapping.
    
    This implementation first maps all possible two-character subtraction
    combinations, then processes the string by checking for these pairs
    first before falling back to single characters.
    
    Time Complexity: O(n) where n is the length of the string
    Space Complexity: O(1) - using constant space for lookup maps
    
    Args:
        s: Valid Roman numeral string
        
    Returns:
        Integer representation of the Roman numeral
    """
    # Maps for single characters and subtraction pairs
    single_chars = {
        'I': 1, 'V': 5, 'X': 10, 'L': 50,
        'C': 100, 'D': 500, 'M': 1000
    }
    
    subtraction_pairs = {
        'IV': 4, 'IX': 9,
        'XL': 40, 'XC': 90,
        'CD': 400, 'CM': 900
    }
    
    result = 0
    i = 0
    
    while i < len(s):
        # Check for two-character subtraction pairs first
        if i + 1 < len(s) and s[i:i+2] in subtraction_pairs:
            result += subtraction_pairs[s[i:i+2]]
            i += 2
        else:
            # Single character
            result += single_chars[s[i]]
            i += 1
    
    return result


def roman_to_int_reverse(s: str) -> int:
    """
    Solution processing string from right to left.
    
    This approach processes the Roman numeral from right to left. If the
    current character's value is less than the previous character's value,
    it means we're in a subtraction case, so we subtract instead of add.
    
    Time Complexity: O(n) where n is the length of the string
    Space Complexity: O(1) - using constant space for the lookup map
    
    Args:
        s: Valid Roman numeral string
        
    Returns:
        Integer representation of the Roman numeral
    """
    roman_values = {
        'I': 1, 'V': 5, 'X': 10, 'L': 50,
        'C': 100, 'D': 500, 'M': 1000
    }
    
    result = 0
    prev_value = 0
    
    # Process from right to left
    for i in range(len(s) - 1, -1, -1):
        current_value = roman_values[s[i]]
        
        if current_value < prev_value:
            # Subtraction case (e.g., I in IV)
            result -= current_value
        else:
            # Normal case
            result += current_value
        
        prev_value = current_value
    
    return result


def roman_to_int_sum_and_subtract(s: str) -> int:
    """
    Mathematical approach: sum all values, then subtract overcounted subtractions.
    
    This implementation first sums all character values as if there were no
    subtraction rules, then identifies and corrects for the subtraction cases
    by subtracting twice the smaller value (once to undo the addition, once
    for the actual subtraction).
    
    Time Complexity: O(n) where n is the length of the string
    Space Complexity: O(1) - using constant space
    
    Args:
        s: Valid Roman numeral string
        
    Returns:
        Integer representation of the Roman numeral
    """
    roman_values = {
        'I': 1, 'V': 5, 'X': 10, 'L': 50,
        'C': 100, 'D': 500, 'M': 1000
    }
    
    # First, sum all values
    total = sum(roman_values[char] for char in s)
    
    # Then subtract overcounted values for subtraction cases
    for i in range(len(s) - 1):
        if roman_values[s[i]] < roman_values[s[i + 1]]:
            # We added this value, but it should be subtracted
            # So we subtract twice: once to undo addition, once for subtraction
            total -= 2 * roman_values[s[i]]
    
    return total


def roman_to_int_state_machine(s: str) -> int:
    """
    State machine approach for educational purposes.
    
    This implementation treats the conversion as a state machine where we
    track the previous character to determine if we're in a subtraction state.
    While more complex, it demonstrates how to think about the problem in
    terms of states and transitions.
    
    Time Complexity: O(n) where n is the length of the string
    Space Complexity: O(1) - using constant space
    
    Args:
        s: Valid Roman numeral string
        
    Returns:
        Integer representation of the Roman numeral
    """
    roman_values = {
        'I': 1, 'V': 5, 'X': 10, 'L': 50,
        'C': 100, 'D': 500, 'M': 1000
    }
    
    # Define which characters can be subtracted from which
    subtraction_rules = {
        'I': {'V', 'X'},
        'X': {'L', 'C'},
        'C': {'D', 'M'}
    }
    
    result = 0
    prev_char = None
    
    for char in s:
        current_value = roman_values[char]
        
        # Check if previous character should be subtracted
        if (prev_char and 
            prev_char in subtraction_rules and 
            char in subtraction_rules[prev_char]):
            # Previous character was part of subtraction, adjust result
            result = result - roman_values[prev_char] + (current_value - roman_values[prev_char])
        else:
            # Normal addition
            result += current_value
        
        prev_char = char
    
    return result