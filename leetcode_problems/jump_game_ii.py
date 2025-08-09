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
        if len(nums) <= 1:
            return 0
            
        # If we can't move from start, return 0
        if nums[0] <= 0:
            return 0
            
        steps, currentEnd, farthest = 0, 0, 0

        for i in range(len(nums) - 1):
            farthest = max(farthest, i + nums[i])
            
            if i == currentEnd:
                steps += 1
                currentEnd = farthest
                
                if currentEnd >= len(nums) - 1:
                    break

        return steps if farthest >= len(nums) - 1 else 0