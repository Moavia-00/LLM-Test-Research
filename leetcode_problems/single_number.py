"""
LeetCode Problem 136: Single Number
Difficulty: Easy

Given a non-empty array of integers nums, every element appears twice except 
for one. Find that single one. You must implement a solution with a linear 
runtime complexity and use only constant extra space.

Example 1:
    Input: nums = [2,2,1]
    Output: 1

Example 2:
    Input: nums = [4,1,2,1,2]
    Output: 4

Example 3:
    Input: nums = [1]
    Output: 1

Constraints:
    - 1 <= nums.length <= 3 * 10^4
    - -3 * 10^4 <= nums[i] <= 3 * 10^4
    - Each element in the array appears twice except for one element which appears only once.
"""

from typing import List, Set
from collections import Counter


def single_number(nums: List[int]) -> int:
    """
    Find the single number using XOR bit manipulation.
    
    This is the optimal solution leveraging the XOR operation's properties:
    - a ^ a = 0 (any number XORed with itself is 0)
    - a ^ 0 = a (any number XORed with 0 is itself)
    - XOR is commutative and associative
    
    Since all numbers except one appear twice, XORing all numbers will cancel
    out the pairs, leaving only the single number.
    
    Time Complexity: O(n) where n is the length of nums
    Space Complexity: O(1) - only using constant extra space
    
    Args:
        nums: List of integers where all appear twice except one
        
    Returns:
        The single number that appears only once
    """
    result = 0
    
    # XOR all numbers - pairs will cancel out, single number remains
    for num in nums:
        result ^= num
    
    return result


def single_number_hash_set(nums: List[int]) -> int:
    """
    Alternative solution using hash set to track seen numbers.
    
    This approach maintains a set of numbers we've seen. If we encounter a
    number for the first time, we add it to the set. If we've seen it before,
    we remove it. The remaining number in the set is our answer.
    
    Time Complexity: O(n) where n is the length of nums
    Space Complexity: O(n) for the hash set in worst case
    
    Args:
        nums: List of integers where all appear twice except one
        
    Returns:
        The single number that appears only once
    """
    seen: Set[int] = set()
    
    for num in nums:
        if num in seen:
            seen.remove(num)
        else:
            seen.add(num)
    
    # The set should contain exactly one element
    return seen.pop()


def single_number_counter(nums: List[int]) -> int:
    """
    Solution using Counter to count occurrences of each number.
    
    This approach counts the frequency of each number and returns the one
    that appears exactly once. While straightforward, it uses more space
    than the optimal XOR solution.
    
    Time Complexity: O(n) where n is the length of nums
    Space Complexity: O(n) for storing counts
    
    Args:
        nums: List of integers where all appear twice except one
        
    Returns:
        The single number that appears only once
    """
    count = Counter(nums)
    
    # Find the number with count = 1
    for num, freq in count.items():
        if freq == 1:
            return num
    
    # This should never happen given problem constraints
    raise ValueError("No single number found")


def single_number_sum_trick(nums: List[int]) -> int:
    """
    Mathematical approach using sum manipulation.
    
    This solution uses the mathematical property: if we sum all unique numbers
    and multiply by 2, then subtract the sum of all numbers in the array, we
    get the single number. Formula: 2 * sum(unique) - sum(all) = single_number
    
    Time Complexity: O(n) where n is the length of nums
    Space Complexity: O(n) for storing unique numbers
    
    Args:
        nums: List of integers where all appear twice except one
        
    Returns:
        The single number that appears only once
    """
    unique_nums = set(nums)
    
    # 2 * sum of unique numbers - sum of all numbers = single number
    return 2 * sum(unique_nums) - sum(nums)


def single_number_sorting(nums: List[int]) -> int:
    """
    Solution using sorting to group identical numbers together.
    
    After sorting, identical numbers will be adjacent. We can then check
    pairs to find the number that doesn't have a pair. This approach
    modifies the input array and has higher time complexity due to sorting.
    
    Time Complexity: O(n log n) due to sorting
    Space Complexity: O(1) if sorting in-place, O(n) otherwise
    
    Args:
        nums: List of integers where all appear twice except one
        
    Returns:
        The single number that appears only once
    """
    nums.sort()
    
    # Check pairs: 0,1 then 2,3 then 4,5 etc.
    for i in range(0, len(nums) - 1, 2):
        if nums[i] != nums[i + 1]:
            return nums[i]
    
    # If no mismatch found in pairs, last element is the single number
    return nums[-1]