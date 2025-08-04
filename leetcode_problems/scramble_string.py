# Difficulty: Hard
"""
LeetCode Problem 87: Scramble String

We can scramble a string s to get a string t using the following algorithm:
1. If the length of the string is 1, stop.
2. If the length of the string is > 1, do the following:
   - Split the string into two non-empty substrings at a random index, i.e., if the string is s, 
     divide it to x and y where s = x + y.
   - Randomly decide to swap the two substrings or to keep them in the same order. 
     i.e., after this step, s may become s = x + y or s = y + x.
   - Apply step 1 recursively on each of the two substrings x and y.

Given two strings s1 and s2 of the same length, return true if s2 is a scrambled string of s1, otherwise, return false.
"""

class Solution(object):
    def __init__(self):
        self.cache = {}

    def isScramble(self, s1, s2):
        if s1 == s2:
            return True
        if s1+s2 in self.cache:
            return self.cache[s1+s2]
        if len(s1) != len(s2) or sorted(s1) != sorted(s2):
            self.cache[s1+s2] = False
            return False
        for index in range(1, len(s1)):
            if self.isScramble(s1[:index], s2[:index]) and self.isScramble(s1[index:], s2[index:]):
                self.cache[s1+s2] = True
                return True
            if self.isScramble(s1[:index], s2[-index:]) and self.isScramble(s1[index:], s2[0:-index]):
                self.cache[s1+s2] = True
                return True

        self.cache[s1+s2] = False
        return False