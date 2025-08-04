# Difficulty: Hard
"""
LeetCode Problem 128: Longest Consecutive Sequence

Given an unsorted array of integers nums, return the length of the longest consecutive elements sequence.

You must write an algorithm that runs in O(n) time.
"""

class Solution(object):
    def longestConsecutive(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        result = 0
        nums = set(nums)

        for num in nums:
            if num-1 not in nums:
                curr = num
                length = 1

                while curr+1 in nums:
                    curr += 1
                    length += 1
                result = max(result, length)
        return result