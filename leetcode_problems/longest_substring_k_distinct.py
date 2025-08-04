# Difficulty: Hard
"""
LeetCode Problem 340: Longest Substring with At Most K Distinct Characters

Given a string s and an integer k, return the length of the longest substring of s that contains at most k distinct characters.
"""

class Solution(object):
	def lengthOfLongestSubstringKDistinct(self, S, K):
		charMapping, start = {}, 0
		result = 0
		for end, s in enumerate(S):
			if s in charMapping:
				charMapping[s] += 1
			else:
				charMapping[s] = 1

			if len(charMapping) <= K:
				result = max(result, end-start+1)
			else:
				while len(charMapping) > K :
					character = S[start]
					freq = charMapping[character]
					if freq == 1:
						del charMapping[character]
					else:
						charMapping[character] -= 1
					start += 1
		return result

if __name__ == '__main__':
	print(Solution().lengthOfLongestSubstringKDistinct("abcadcacacaca", 3))