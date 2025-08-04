# Difficulty: Hard
"""
LeetCode Problem 45: Jump Game II

You are given a 0-indexed array of integers nums of length n. You are initially positioned at nums[0].

Each element nums[i] represents the maximum length of a forward jump from index i. In other words, 
if you are at nums[i], you can jump to any nums[i + j] where:
- 0 <= j <= nums[i] and
- i + j < n

Return the minimum number of jumps to reach nums[n - 1].
"""

class Solution(object):
    def jump(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        steps, lastRearch, maxReach = 0, 0 ,0

        for index in range(len(nums)):
            if index > lastRearch:
                lastRearch = maxReach
                steps += 1
            maxReach = max(maxReach, index + nums[index])

        return steps if maxReach == len(nums) - 1 else 0