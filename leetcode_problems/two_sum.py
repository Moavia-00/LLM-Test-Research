"""
LeetCode Problem 1: Two Sum
Difficulty: Easy

Given an array of integers nums and an integer target, return indices of the two 
numbers such that they add up to target. You may assume that each input would 
have exactly one solution, and you may not use the same element twice.

Example:
    Input: nums = [2,7,11,15], target = 9
    Output: [0,1]
    Explanation: Because nums[0] + nums[1] == 9, we return [0, 1].

Constraints:
    - 2 <= nums.length <= 10^4
    - -10^9 <= nums[i] <= 10^9
    - -10^9 <= target <= 10^9
    - Only one valid answer exists.
"""

from typing import List


def two_sum(nums: List[int], target: int) -> List[int]:
    """
    Find indices of two numbers that add up to target using hash map approach.
    
    This implementation uses a hash map to store previously seen numbers and their
    indices. For each current number, we check if its complement (target - current)
    exists in our hash map. This achieves O(n) time complexity.
    
    Args:
        nums: List of integers to search within
        target: Target sum to find
        
    Returns:
        List containing indices of the two numbers that sum to target
        
    Raises:
        ValueError: If no valid solution exists (though problem guarantees one exists)
    """
    # Hash map to store number -> index mapping for O(1) lookups
    seen_numbers = {}
    
    # Iterate through the array with both index and value
    for current_index, current_number in enumerate(nums):
        # Calculate what number we need to reach our target
        complement = target - current_number
        
        # Check if we've seen the complement before
        if complement in seen_numbers:
            # Found our pair! Return the stored index and current index
            return [seen_numbers[complement], current_index]
        
        # Store current number and its index for future complement checks
        seen_numbers[current_number] = current_index
    
    # This should never happen according to problem constraints
    raise ValueError("No valid solution found")


def two_sum_brute_force(nums: List[int], target: int) -> List[int]:
    """
    Alternative brute force solution for comparison testing.
    
    This implementation checks every possible pair of numbers, which has O(n^2)
    time complexity but O(1) space complexity. Useful for validating the 
    optimized solution and testing edge cases.
    
    Args:
        nums: List of integers to search within
        target: Target sum to find
        
    Returns:
        List containing indices of the two numbers that sum to target
    """
    n = len(nums)
    
    # Check every possible pair (i, j) where i < j
    for i in range(n):
        for j in range(i + 1, n):
            if nums[i] + nums[j] == target:
                return [i, j]
    
    # This should never happen according to problem constraints
    raise ValueError("No valid solution found")