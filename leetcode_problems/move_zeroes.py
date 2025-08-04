"""
LeetCode Problem 283: Move Zeroes
Difficulty: Easy

Given an integer array nums, move all 0's to the end of it while maintaining 
the relative order of the non-zero elements.

Note that you must do this in-place without making a copy of the array.

Example 1:
    Input: nums = [0,1,0,3,12]
    Output: [1,3,12,0,0]

Example 2:
    Input: nums = [0]
    Output: [0]

Constraints:
    - 1 <= nums.length <= 10^4
    - -2^31 <= nums[i] <= 2^31 - 1
"""

from typing import List


def move_zeroes(nums: List[int]) -> None:
    """
    Move all zeros to end while maintaining relative order of non-zeros.
    
    Uses two-pointer technique: one pointer tracks position for next non-zero
    element, the other iterates through the array. After placing all non-zeros,
    fill remaining positions with zeros.
    
    Time complexity: O(n) where n is length of array
    Space complexity: O(1) - in-place modification
    
    Args:
        nums: List of integers to modify in-place
    """
    if not nums:
        return
    
    # Position to place next non-zero element
    write_index = 0
    
    # Move all non-zero elements to the front
    for read_index in range(len(nums)):
        if nums[read_index] != 0:
            nums[write_index] = nums[read_index]
            write_index += 1
    
    # Fill remaining positions with zeros
    for i in range(write_index, len(nums)):
        nums[i] = 0


def move_zeroes_optimal(nums: List[int]) -> None:
    """
    Optimized version that minimizes writes by swapping.
    
    Only performs swaps when necessary, reducing the number of write operations.
    
    Args:
        nums: List of integers to modify in-place
    """
    if not nums:
        return
    
    left = 0  # Position for next non-zero element
    
    for right in range(len(nums)):
        if nums[right] != 0:
            # Only swap if positions are different
            if left != right:
                nums[left], nums[right] = nums[right], nums[left]
            left += 1


def move_zeroes_stable(nums: List[int]) -> None:
    """
    Version that ensures stability (maintains relative order explicitly).
    
    Args:
        nums: List of integers to modify in-place
    """
    if not nums:
        return
    
    # Count non-zero elements and move them to front
    non_zero_count = 0
    
    for i in range(len(nums)):
        if nums[i] != 0:
            nums[non_zero_count] = nums[i]
            non_zero_count += 1
    
    # Fill rest with zeros
    for i in range(non_zero_count, len(nums)):
        nums[i] = 0


def move_zeroes_two_pass(nums: List[int]) -> None:
    """
    Alternative two-pass approach for educational purposes.
    
    First pass: collect all non-zero elements
    Second pass: place zeros at the end
    
    Args:
        nums: List of integers to modify in-place
    """
    if not nums:
        return
    
    # First pass: collect non-zero elements
    non_zeros = []
    zero_count = 0
    
    for num in nums:
        if num != 0:
            non_zeros.append(num)
        else:
            zero_count += 1
    
    # Second pass: reconstruct array
    for i in range(len(non_zeros)):
        nums[i] = non_zeros[i]
    
    for i in range(len(non_zeros), len(nums)):
        nums[i] = 0
