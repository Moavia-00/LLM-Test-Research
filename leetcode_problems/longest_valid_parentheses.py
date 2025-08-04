# Difficulty: Hard
"""
LeetCode Problem 32: Longest Valid Parentheses

Given a string containing just the characters '(' and ')', return the length of the longest valid (well-formed) parentheses substring.
"""

class Solution(object):
    def longestValidParentheses(self, s):
        """
        :type s: str
        :rtype: int
        """
        stack, result = [-1], 0

        for index in range(len(s)):
            if s[index] == '(':
                stack.append(index)
            else:
                currIndex = stack.pop()
                if currIndex == -1:
                    stack.append(index)
                else:
                    result = max(result, index-currIndex+1)
        return result