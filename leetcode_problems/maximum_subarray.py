"""
LeetCode Problem 53: Maximum Subarray
Difficulty: Easy

Given an integer array nums, find the subarray with the largest sum, and return its sum.

Example 1:
    Input: nums = [-2,1,-3,4,-1,2,1,-5,4]
    Output: 6
    Explanation: The subarray [4,-1,2,1] has the largest sum 6.

Example 2:
    Input: nums = [1]
    Output: 1
    Explanation: The subarray [1] has the largest sum 1.

Example 3:
    Input: nums = [5,4,-1,7,8]
    Output: 23
    Explanation: The subarray [5,4,-1,7,8] has the largest sum 23.

Constraints:
    - 1 <= nums.length <= 10^5
    - -10^4 <= nums[i] <= 10^4

Follow up: If you have figured out the O(n) solution, try coding another solution 
using the divide and conquer approach, which is more subtle.
"""

from typing import List


def max_sub_array(nums: List[int]) -> int:
    """
    Find the maximum sum of any contiguous subarray using Kadane's algorithm.
    
    The key insight is that at each position, we can either:
    1. Start a new subarray from current element
    2. Extend the previous subarray by including current element
    
    We choose whichever gives us a larger sum.
    
    Time complexity: O(n) where n is the length of nums
    Space complexity: O(1) - only using constant extra space
    
    Args:
        nums: Array of integers
        
    Returns:
        Maximum sum of any contiguous subarray
    """
    if not nums:
        return 0
    
    curr_sum, result = nums[0], nums[0]
    
    for index in range(1, len(nums)):
        # Either extend previous subarray or start new one
        curr_sum = max(nums[index], curr_sum + nums[index])
        result = max(result, curr_sum)
    
    return result


def max_sub_array_divide_conquer(nums: List[int]) -> int:
    """
    Divide and conquer approach to find maximum subarray sum.
    
    The maximum subarray is either:
    1. In the left half
    2. In the right half  
    3. Crosses the middle (includes elements from both halves)
    
    Time complexity: O(n log n)
    Space complexity: O(log n) for recursion stack
    
    Args:
        nums: Array of integers
        
    Returns:
        Maximum sum of any contiguous subarray
    """
    def max_crossing_sum(nums: List[int], left: int, mid: int, right: int) -> int:
        """Find max sum of subarray that crosses the middle."""
        # Left side of mid
        left_sum = float('-inf')
        sum_val = 0
        for i in range(mid, left - 1, -1):
            sum_val += nums[i]
            left_sum = max(left_sum, sum_val)
        
        # Right side of mid
        right_sum = float('-inf')
        sum_val = 0
        for i in range(mid + 1, right + 1):
            sum_val += nums[i]
            right_sum = max(right_sum, sum_val)
        
        return left_sum + right_sum
    
    def max_subarray_rec(nums: List[int], left: int, right: int) -> int:
        """Recursive helper function."""
        if left == right:
            return nums[left]
        
        mid = (left + right) // 2
        
        left_max = max_subarray_rec(nums, left, mid)
        right_max = max_subarray_rec(nums, mid + 1, right)
        cross_max = max_crossing_sum(nums, left, mid, right)
        
        return max(left_max, right_max, cross_max)
    
    if not nums:
        return 0
    
    return max_subarray_rec(nums, 0, len(nums) - 1)


def max_sub_array_with_indices(nums: List[int]) -> tuple[int, int, int]:
    """
    Find maximum subarray sum and return sum with start/end indices.
    
    Args:
        nums: Array of integers
        
    Returns:
        Tuple of (max_sum, start_index, end_index)
    """
    if not nums:
        return 0, -1, -1
    
    max_sum = curr_sum = nums[0]
    start = end = temp_start = 0
    
    for i in range(1, len(nums)):
        if curr_sum < 0:
            curr_sum = nums[i]
            temp_start = i
        else:
            curr_sum += nums[i]
        
        if curr_sum > max_sum:
            max_sum = curr_sum
            start = temp_start
            end = i
    
    return max_sum, start, end