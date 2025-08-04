"""
LeetCode Problem 26: Remove Duplicates from Sorted Array
Difficulty: Easy

Given an integer array nums sorted in non-decreasing order, remove the duplicates 
in-place such that each unique element appears only once. The relative order of 
the elements should be kept the same.

Since it is impossible to change the length of the array in some languages, you 
must instead have the result be placed in the first part of the array nums. 
More formally, if there are k elements after removing the duplicates, then the 
first k elements of nums should hold the final result.

Return k after placing the final result in the first k slots of nums.

Example 1:
    Input: nums = [1,1,2]
    Output: 2, nums = [1,2,_]
    Explanation: Your function should return k = 2, with the first two elements 
    of nums being 1 and 2 respectively. It does not matter what you leave beyond 
    the returned k.

Example 2:
    Input: nums = [0,0,1,1,1,2,2,3,3,4]
    Output: 5, nums = [0,1,2,3,4,_,_,_,_,_]
    Explanation: Your function should return k = 5, with the first five elements 
    of nums being 0, 1, 2, 3, and 4 respectively.

Constraints:
    - 1 <= nums.length <= 3 * 10^4
    - -100 <= nums[i] <= 100
    - nums is sorted in non-decreasing order.
"""

from typing import List


def remove_duplicates(nums: List[int]) -> int:
    """
    Remove duplicates from sorted array using two pointers.
    
    Uses two pointers: one to track the position for unique elements,
    another to scan through the array. When a new unique element is found,
    it's placed at the unique position.
    
    Time complexity: O(n) where n is length of array
    Space complexity: O(1) - in-place modification
    
    Args:
        nums: Sorted array of integers (modified in-place)
        
    Returns:
        Number of unique elements
    """
    if not nums:
        return 0
    
    # Pointer for position of next unique element
    write_index = 1
    
    # Scan through array starting from second element
    for read_index in range(1, len(nums)):
        # If current element is different from previous
        if nums[read_index] != nums[read_index - 1]:
            nums[write_index] = nums[read_index]
            write_index += 1
    
    return write_index


def remove_duplicates_alternative(nums: List[int]) -> int:
    """
    Alternative implementation with explicit tracking of last unique value.
    
    Args:
        nums: Sorted array of integers (modified in-place)
        
    Returns:
        Number of unique elements
    """
    if not nums:
        return 0
    
    unique_count = 1
    last_unique = nums[0]
    
    for i in range(1, len(nums)):
        if nums[i] != last_unique:
            nums[unique_count] = nums[i]
            last_unique = nums[i]
            unique_count += 1
    
    return unique_count


def remove_duplicates_set_approach(nums: List[int]) -> int:
    """
    Approach using set to track seen elements (for educational purposes).
    Note: This doesn't maintain the in-place requirement efficiently.
    
    Args:
        nums: Sorted array of integers (modified in-place)
        
    Returns:
        Number of unique elements
    """
    if not nums:
        return 0
    
    seen = set()
    write_index = 0
    
    for read_index in range(len(nums)):
        if nums[read_index] not in seen:
            seen.add(nums[read_index])
            nums[write_index] = nums[read_index]
            write_index += 1
    
    return write_index


def remove_duplicates_optimized(nums: List[int]) -> int:
    """
    Highly optimized version with minimal comparisons.
    
    Args:
        nums: Sorted array of integers (modified in-place)
        
    Returns:
        Number of unique elements
    """
    if len(nums) <= 1:
        return len(nums)
    
    j = 0  # Position for next unique element
    
    for i in range(1, len(nums)):
        if nums[i] != nums[j]:
            j += 1
            nums[j] = nums[i]
    
    return j + 1
