"""
LeetCode Problem 278: First Bad Version
Difficulty: Easy

You are a product manager and currently leading a team to develop a new product. 
Unfortunately, the latest version of your product fails the quality check. Since each 
version is developed based on the previous version, all the versions after a bad version are also bad.

Suppose you have n versions [1, 2, ..., n] and you want to find out the first bad one, 
which causes all the following ones to be bad.

You are given an API bool isBadVersion(version) which returns whether version is bad. 
Implement a function to find the first bad version. You should minimize the number of calls to the API.

Example 1:
    Input: n = 5, bad = 4
    Output: 4
    Explanation:
    call isBadVersion(3) -> false
    call isBadVersion(5) -> true
    call isBadVersion(4) -> true
    Then 4 is the first bad version.

Example 2:
    Input: n = 1, bad = 1
    Output: 1

Constraints:
    - 1 <= bad <= n <= 2^31 - 1
"""


def is_bad_version(version: int) -> bool:
    """API function - implementation would be provided by the system."""
    # This is a mock implementation for demonstration
    # In the actual problem, this would be provided
    pass


def first_bad_version(n: int) -> int:
    """
    Find first bad version using binary search.
    
    Time complexity: O(log n)
    Space complexity: O(1)
    
    Args:
        n: Total number of versions
        
    Returns:
        First bad version number
    """
    left, right = 1, n
    
    while left < right:
        mid = left + (right - left) // 2  # Avoid overflow
        
        if is_bad_version(mid):
            right = mid  # mid could be the first bad version
        else:
            left = mid + 1  # mid is good, so first bad is after mid
    
    return left


def first_bad_version_alternative(n: int) -> int:
    """
    Alternative implementation with explicit bounds checking.
    
    Args:
        n: Total number of versions
        
    Returns:
        First bad version number
    """
    left, right = 1, n
    first_bad = n
    
    while left <= right:
        mid = left + (right - left) // 2
        
        if is_bad_version(mid):
            first_bad = mid
            right = mid - 1
        else:
            left = mid + 1
    
    return first_bad
