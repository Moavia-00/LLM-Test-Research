# Difficulty: Hard
"""
LeetCode Problem 30: Substring with Concatenation of All Words

You are given a string s and an array of strings words. All the strings of words are of the same length.

A concatenated substring in s is a substring that contains all the strings of any permutation of words concatenated.

Return the starting indices of all the concatenated substrings in s.
"""

class Solution(object):
    def findSubstring(self, s, words):
        """
        :type s: str
        :type words: List[str]
        :rtype: List[int]
        """
        if not s or not words:
            return []

        counts = {}
        for word in words:
            if word in counts:
                counts[word] += 1
            else:
                counts[word] = 1

        result = []
        n, numOfWords, fixLen = len(s), len(words), len(words[0])

        for index in range(0, n - numOfWords * fixLen + 1):
            seen = {}

            index_j = 0
            while index_j < numOfWords:
                word = s[index + index_j * fixLen: index + (index_j + 1) * fixLen]
                if word in counts:
                    if word in seen:
                        seen[word] += 1
                    else:
                        seen[word] = 1

                    if seen[word] > counts[word]:
                        break
                else:
                    break
                index_j += 1

            if index_j == numOfWords:
                result.append(index)

        return result