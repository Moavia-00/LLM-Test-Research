# Difficulty: Hard
"""
LeetCode Problem 60: Permutation Sequence

The set [1, 2, 3, ..., n] contains a total of n! unique permutations.

By listing and labeling all of the permutations in order, we get the following sequence for n = 3:
1. "123"
2. "132"
3. "213"
4. "231"
5. "312"
6. "321"

Given n and k, return the kth permutation sequence.
"""

class Solution(object):
    def getPermutation(self, n, k):
        """
        :type n: int
        :type k: int
        :rtype: str
        """
        
        nums = []
        for index in range(1, n+1):
            nums.append(index)

        def permute(nums):
            if len(nums) == 0:
                return []
            if len(nums) == 1:
                return [nums]

            result = []
            for index in range(len(nums)):
                for p in permute(nums[0:index] + nums[index+1:]):
                    result.append([nums[index]] + p)

            return result

        value = permute(nums)[k-1]
        result = ""
        for val in value:
            result += str(val)
        return result