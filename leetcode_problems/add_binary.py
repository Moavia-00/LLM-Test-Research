"""
LeetCode Problem 67: Add Binary
Difficulty: Easy

Given two binary strings a and b, return their sum as a binary string.

Example 1:
    Input: a = "11", b = "1"
    Output: "100"

Example 2:
    Input: a = "1010", b = "1011"
    Output: "10101"

Constraints:
    - 1 <= a.length, b.length <= 10^4
    - a and b consist only of '0' or '1' characters.
    - Each string does not contain leading zeros except for the zero itself.
"""


def add_binary(a: str, b: str) -> str:
    """
    Add two binary strings and return the result as a binary string.
    
    Simulates binary addition by processing digits from right to left,
    handling carry propagation similar to decimal addition.
    
    Time complexity: O(max(m, n)) where m, n are lengths of a, b
    Space complexity: O(max(m, n)) for the result string
    
    Args:
        a: First binary string
        b: Second binary string
        
    Returns:
        Sum of a and b as a binary string
    """
    result = ""
    carry = 0
    index_a, index_b = len(a) - 1, len(b) - 1
    
    while index_a >= 0 and index_b >= 0:
        total = int(a[index_a]) + int(b[index_b]) + carry
        result = str(total % 2) + result
        carry = total // 2
        index_a -= 1
        index_b -= 1
    
    # Process remaining digits of a
    while index_a >= 0:
        total = int(a[index_a]) + carry
        result = str(total % 2) + result
        carry = total // 2
        index_a -= 1
    
    # Process remaining digits of b
    while index_b >= 0:
        total = int(b[index_b]) + carry
        result = str(total % 2) + result
        carry = total // 2
        index_b -= 1
    
    # Add final carry if exists
    if carry == 1:
        result = str(carry) + result
    
    return result


def add_binary_cleaner(a: str, b: str) -> str:
    """
    Cleaner implementation using Python's built-in functions.
    
    Args:
        a: First binary string
        b: Second binary string
        
    Returns:
        Sum of a and b as a binary string
    """
    return bin(int(a, 2) + int(b, 2))[2:]


def add_binary_bit_manipulation(a: str, b: str) -> str:
    """
    Implementation using bit manipulation principles.
    
    Args:
        a: First binary string
        b: Second binary string
        
    Returns:
        Sum of a and b as a binary string
    """
    result = []
    carry = 0
    i, j = len(a) - 1, len(b) - 1
    
    while i >= 0 or j >= 0 or carry:
        total = carry
        
        if i >= 0:
            total += int(a[i])
            i -= 1
        
        if j >= 0:
            total += int(b[j])
            j -= 1
        
        result.append(str(total % 2))
        carry = total // 2
    
    return ''.join(reversed(result))