"""
LeetCode Problem 69: Sqrt(x)
Difficulty: Easy

Given a non-negative integer x, return the square root of x rounded down to the nearest integer. 
The returned integer should be non-negative as well.

You must not use any built-in exponent function or operator.

Example 1:
    Input: x = 4
    Output: 2
    Explanation: The square root of 4 is 2, so we return 2.

Example 2:
    Input: x = 8
    Output: 2
    Explanation: The square root of 8 is 2.82842..., and since we round it down to the nearest integer, 2 is returned.

Constraints:
    - 0 <= x <= 2^31 - 1
"""


def my_sqrt(x: int) -> int:
    """
    Find integer square root using binary search.
    
    Time complexity: O(log x)
    Space complexity: O(1)
    
    Args:
        x: Non-negative integer
        
    Returns:
        Integer square root of x (rounded down)
    """
    if x < 2:
        return x
    
    left, right = 1, x // 2
    
    while left <= right:
        mid = (left + right) // 2
        square = mid * mid
        
        if square == x:
            return mid
        elif square < x:
            left = mid + 1
            result = mid  # Keep track of valid result
        else:
            right = mid - 1
    
    return right  # or result


def my_sqrt_newton(x: int) -> int:
    """
    Newton's method for finding square root.
    
    Args:
        x: Non-negative integer
        
    Returns:
        Integer square root of x (rounded down)
    """
    if x < 2:
        return x
    
    # Initial guess
    guess = x
    
    while guess * guess > x:
        guess = (guess + x // guess) // 2
    
    return guess
