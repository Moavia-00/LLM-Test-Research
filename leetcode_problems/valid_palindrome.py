"""
LeetCode Problem 125: Valid Palindrome
Difficulty: Easy

A phrase is a palindrome if, after converting all uppercase letters into 
lowercase letters and removing all non-alphanumeric characters, it reads 
the same forward and backward. Alphanumeric characters include letters and numbers.

Given a string s, return true if it is a palindrome, or false otherwise.

Example 1:
    Input: s = "A man, a plan, a canal: Panama"
    Output: true
    Explanation: "amanaplanacanalpanama" is a palindrome.

Example 2:
    Input: s = "race a car"
    Output: false
    Explanation: "raceacar" is not a palindrome.

Example 3:
    Input: s = " "
    Output: true
    Explanation: s is an empty string "" after removing non-alphanumeric characters.
    Since an empty string reads the same forward and backward, it is a palindrome.

Constraints:
    - 1 <= s.length <= 2 * 10^5
    - s consists only of printable ASCII characters.
"""


def is_palindrome(s: str) -> bool:
    """
    Check if string is valid palindrome using two pointers.
    
    Converts to lowercase and uses two pointers from both ends,
    skipping non-alphanumeric characters.
    
    Time complexity: O(n) where n is length of string
    Space complexity: O(1) - only using two pointers
    
    Args:
        s: Input string to check
        
    Returns:
        True if string is a valid palindrome, False otherwise
    """
    left, right = 0, len(s) - 1
    
    while left < right:
        # Skip non-alphanumeric characters from left
        while left < right and not s[left].isalnum():
            left += 1
        
        # Skip non-alphanumeric characters from right
        while left < right and not s[right].isalnum():
            right -= 1
        
        # Compare characters (case-insensitive)
        if s[left].lower() != s[right].lower():
            return False
        
        left += 1
        right -= 1
    
    return True


def is_palindrome_preprocessing(s: str) -> bool:
    """
    Check palindrome by preprocessing the string first.
    
    Time complexity: O(n)
    Space complexity: O(n) for the processed string
    
    Args:
        s: Input string to check
        
    Returns:
        True if string is a valid palindrome, False otherwise
    """
    # Preprocess: keep only alphanumeric characters and convert to lowercase
    processed = ''.join(char.lower() for char in s if char.isalnum())
    
    # Check if processed string equals its reverse
    return processed == processed[::-1]


def is_palindrome_recursive(s: str) -> bool:
    """
    Check palindrome using recursive approach.
    
    Args:
        s: Input string to check
        
    Returns:
        True if string is a valid palindrome, False otherwise
    """
    def helper(left: int, right: int) -> bool:
        if left >= right:
            return True
        
        # Skip non-alphanumeric from left
        if not s[left].isalnum():
            return helper(left + 1, right)
        
        # Skip non-alphanumeric from right
        if not s[right].isalnum():
            return helper(left, right - 1)
        
        # Compare characters
        if s[left].lower() != s[right].lower():
            return False
        
        return helper(left + 1, right - 1)
    
    return helper(0, len(s) - 1)
