"""
LeetCode Problem 11: Container With Most Water
Difficulty: Medium

You are given an integer array height of length n. There are n vertical lines 
drawn such that the two endpoints of the ith line are (i, 0) and (i, height[i]).

Find two lines that together with the x-axis form a container that contains the most water.

Return the maximum amount of water a container can store.

Notice that you may not slant the container.

Example 1:
    Input: height = [1,8,6,2,5,4,8,3,7]
    Output: 49
    Explanation: The above vertical lines are represented by array [1,8,6,2,5,4,8,3,7]. 
    In this case, the max area of water (blue section) the container can contain is 49.

Example 2:
    Input: height = [1,1]
    Output: 1

Constraints:
    - n == height.length
    - 2 <= n <= 10^5
    - 0 <= height[i] <= 10^4
"""

from typing import List


def max_area(height: List[int]) -> int:
    """
    Find maximum water area using two pointers approach.
    
    Uses two pointers starting from both ends. The area is determined by
    the shorter line, so we move the pointer with shorter height inward
    to potentially find a taller line.
    
    Time complexity: O(n) where n is length of array
    Space complexity: O(1) - only using two pointers
    
    Args:
        height: Array of line heights
        
    Returns:
        Maximum area of water that can be contained
    """
    left, right = 0, len(height) - 1
    max_water = 0
    
    while left < right:
        # Calculate current area
        width = right - left
        current_height = min(height[left], height[right])
        current_area = width * current_height
        
        max_water = max(max_water, current_area)
        
        # Move pointer with shorter height
        if height[left] < height[right]:
            left += 1
        else:
            right -= 1
    
    return max_water


def max_area_brute_force(height: List[int]) -> int:
    """
    Brute force solution for comparison (O(n^2) - not recommended for large inputs).
    
    Args:
        height: Array of line heights
        
    Returns:
        Maximum area of water that can be contained
    """
    max_water = 0
    n = len(height)
    
    for i in range(n):
        for j in range(i + 1, n):
            width = j - i
            current_height = min(height[i], height[j])
            area = width * current_height
            max_water = max(max_water, area)
    
    return max_water


def max_area_optimized(height: List[int]) -> int:
    """
    Slightly optimized two-pointer approach with early termination.
    
    Args:
        height: Array of line heights
        
    Returns:
        Maximum area of water that can be contained
    """
    left, right = 0, len(height) - 1
    max_water = 0
    
    while left < right:
        # Calculate area with current pointers
        left_height, right_height = height[left], height[right]
        width = right - left
        
        if left_height < right_height:
            area = left_height * width
            max_water = max(max_water, area)
            left += 1
        else:
            area = right_height * width
            max_water = max(max_water, area)
            right -= 1
    
    return max_water
