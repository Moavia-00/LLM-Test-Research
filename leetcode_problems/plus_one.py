"""
LeetCode Problem 66: Plus One
Difficulty: Easy

You are given a large integer represented as an integer array digits, where each 
digits[i] is the ith digit of the integer. The digits are ordered from most 
significant to least significant in left-to-right order. The large integer does 
not contain any leading zeros.

Increment the large integer by one and return the resulting array of digits.

Example 1:
    Input: digits = [1,2,3]
    Output: [1,2,4]
    Explanation: The array represents the integer 123.
    Incrementing by one gives 123 + 1 = 124.
    Thus, the result should be [1,2,4].

Example 2:
    Input: digits = [4,3,2,1]
    Output: [4,3,2,2]
    Explanation: The array represents the integer 4321.
    Incrementing by one gives 4321 + 1 = 4322.
    Thus, the result should be [4,3,2,2].

Example 3:
    Input: digits = [9]
    Output: [1,0]
    Explanation: The array represents the integer 9.
    Incrementing by one gives 9 + 1 = 10.
    Thus, the result should be [1,0].

Constraints:
    - 1 <= digits.length <= 100
    - 0 <= digits[i] <= 9
    - digits does not contain any leading zeros.
"""

from typing import List


def plus_one(digits: List[int]) -> List[int]:
    """
    Add one to the number represented by digits array.
    
    Processes digits from right to left, handling carry propagation.
    If all digits are 9, creates a new array with leading 1.
    
    Time complexity: O(n) where n is number of digits
    Space complexity: O(1) if no carry, O(n) if all 9s
    
    Args:
        digits: Array representing a large integer
        
    Returns:
        Array representing the integer plus one
    """
    # Process from right to left
    for i in range(len(digits) - 1, -1, -1):
        if digits[i] < 9:
            digits[i] += 1
            return digits
        
        # Current digit is 9, set to 0 and continue carry
        digits[i] = 0
    
    # If we reach here, all digits were 9
    # Need to create new array with leading 1
    return [1] + digits


def plus_one_alternative(digits: List[int]) -> List[int]:
    """
    Alternative implementation with explicit carry handling.
    
    Args:
        digits: Array representing a large integer
        
    Returns:
        Array representing the integer plus one
    """
    carry = 1
    result = digits[:]
    
    for i in range(len(result) - 1, -1, -1):
        total = result[i] + carry
        result[i] = total % 10
        carry = total // 10
        
        if carry == 0:
            break
    
    if carry > 0:
        return [carry] + result
    
    return result


def plus_one_string_conversion(digits: List[int]) -> List[int]:
    """
    Solution using string conversion (less efficient, for educational purposes).
    
    Args:
        digits: Array representing a large integer
        
    Returns:
        Array representing the integer plus one
    """
    # Convert to integer, add one, convert back
    num = int(''.join(map(str, digits)))
    num += 1
    return [int(d) for d in str(num)]
