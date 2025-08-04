"""
LeetCode Problem 9: Palindrome Number
Difficulty: Easy

Given an integer x, return true if x is a palindrome, and false otherwise.
A palindrome number reads the same backward as forward.

Example 1:
    Input: x = 121
    Output: true
    Explanation: 121 reads as 121 from left to right and from right to left.

Example 2:
    Input: x = -121
    Output: false
    Explanation: From left to right, it reads -121. From right to left, 
    it becomes 121-. Therefore it is not a palindrome.

Example 3:
    Input: x = 10
    Output: false
    Explanation: Reads 01 from right to left. Therefore it is not a palindrome.

Constraints:
    - -2^31 <= x <= 2^31 - 1

Follow up: Could you solve it without converting the integer to a string?
"""


def is_palindrome(x: int) -> bool:
    """
    Check if integer is palindrome without converting to string.
    
    This implementation reverses only half of the number to avoid integer
    overflow issues. We compare the first half with the reversed second half.
    For odd-digit numbers, we ignore the middle digit by dividing by 10.
    
    Time Complexity: O(log n) where n is the input number
    Space Complexity: O(1) - only using constant extra space
    
    Args:
        x: Integer to check for palindrome property
        
    Returns:
        True if x is a palindrome, False otherwise
    """
    # Negative numbers and numbers ending in 0 (except 0 itself) are not palindromes
    if x < 0 or (x % 10 == 0 and x != 0):
        return False
    
    reversed_half = 0
    
    # Reverse half the digits
    while x > reversed_half:
        reversed_half = reversed_half * 10 + x % 10
        x //= 10
    
    # For even number of digits: x == reversed_half
    # For odd number of digits: x == reversed_half // 10 (ignore middle digit)
    return x == reversed_half or x == reversed_half // 10


def is_palindrome_string_conversion(x: int) -> bool:
    """
    Alternative solution using string conversion.
    
    This is the most straightforward approach - convert the number to string
    and check if it reads the same forwards and backwards. While simple,
    it uses string operations which may be less efficient for very large numbers.
    
    Time Complexity: O(log n) where n is the input number (for string operations)
    Space Complexity: O(log n) for storing the string representation
    
    Args:
        x: Integer to check for palindrome property
        
    Returns:
        True if x is a palindrome, False otherwise
    """
    # Convert to string and compare with its reverse
    s = str(x)
    return s == s[::-1]


def is_palindrome_full_reversal(x: int) -> bool:
    """
    Solution that reverses the entire number and compares.
    
    This approach reverses the complete number and checks if it equals the
    original. We need to handle potential integer overflow, though Python
    handles arbitrarily large integers automatically.
    
    Time Complexity: O(log n) where n is the input number
    Space Complexity: O(1) - only using constant extra space
    
    Args:
        x: Integer to check for palindrome property
        
    Returns:
        True if x is a palindrome, False otherwise
    """
    # Negative numbers cannot be palindromes
    if x < 0:
        return False
    
    original = x
    reversed_num = 0
    
    # Reverse the entire number
    while x > 0:
        reversed_num = reversed_num * 10 + x % 10
        x //= 10
    
    return original == reversed_num


def is_palindrome_recursive(x: int) -> bool:
    """
    Recursive approach to check palindrome by comparing first and last digits.
    
    This implementation recursively compares the first and last digits of the
    number, then checks the remaining middle portion. It demonstrates a
    recursive thinking approach to the problem.
    
    Time Complexity: O(log n) where n is the input number
    Space Complexity: O(log n) due to recursion stack
    
    Args:
        x: Integer to check for palindrome property
        
    Returns:
        True if x is a palindrome, False otherwise
    """
    if x < 0:
        return False
    
    def get_digit_count(num: int) -> int:
        """Helper function to count digits in a number."""
        if num == 0:
            return 1
        count = 0
        while num > 0:
            count += 1
            num //= 10
        return count
    
    def helper(num: int, digits: int) -> bool:
        """Recursive helper function."""
        # Base cases
        if digits <= 1:
            return True
        
        # Get first and last digit
        first_digit = num // (10 ** (digits - 1))
        last_digit = num % 10
        
        # If first and last digits don't match, not a palindrome
        if first_digit != last_digit:
            return False
        
        # Remove first and last digits and recurse
        middle = (num % (10 ** (digits - 1))) // 10
        return helper(middle, digits - 2)
    
    return helper(x, get_digit_count(x))


def is_palindrome_list_approach(x: int) -> bool:
    """
    Solution using list to store digits for easy comparison.
    
    This approach extracts all digits into a list, then uses two pointers
    to compare digits from both ends moving inward. While using extra space,
    it's easy to understand and implement.
    
    Time Complexity: O(log n) where n is the input number
    Space Complexity: O(log n) for storing digits in list
    
    Args:
        x: Integer to check for palindrome property
        
    Returns:
        True if x is a palindrome, False otherwise
    """
    if x < 0:
        return False
    
    # Extract all digits into a list
    digits = []
    temp = x
    
    # Handle the special case of 0
    if temp == 0:
        return True
    
    while temp > 0:
        digits.append(temp % 10)
        temp //= 10
    
    # Use two pointers to check palindrome
    left, right = 0, len(digits) - 1
    
    while left < right:
        if digits[left] != digits[right]:
            return False
        left += 1
        right -= 1
    
    return True