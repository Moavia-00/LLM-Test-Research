"""
LeetCode Problem 139: Word Break
Difficulty: Medium

Given a string s and a dictionary of strings wordDict, return true if s can be 
segmented into a space-separated sequence of one or more dictionary words.

Note that the same word in the dictionary may be reused multiple times in the segmentation.

Example 1:
    Input: s = "leetcode", wordDict = ["leet","code"]
    Output: true
    Explanation: Return true because "leetcode" can be segmented as "leet code".

Example 2:
    Input: s = "applepenapple", wordDict = ["apple","pen"]
    Output: true
    Explanation: Return true because "applepenapple" can be segmented as "apple pen apple".
    Note that you are allowed to reuse a dictionary word.

Example 3:
    Input: s = "catsandog", wordDict = ["cats","dog","sand","and","cat"]
    Output: false

Constraints:
    - 1 <= s.length <= 300
    - 1 <= wordDict.length <= 1000
    - 1 <= wordDict[i].length <= 20
    - s and wordDict[i] consist of only lowercase English letters.
    - All the strings of wordDict are unique.
"""

from typing import List, Set


def word_break(s: str, word_dict: List[str]) -> bool:
    """
    Check if string can be segmented using dictionary words (Dynamic Programming).
    
    Uses a boolean DP array where dp[i] represents whether s[0:i] can be
    segmented. For each position, we check all possible previous positions
    to see if a valid word can be formed.
    
    Time complexity: O(n^2 * m) where n is length of s, m is average word length
    Space complexity: O(n) for the DP array
    
    Args:
        s: Input string to segment
        word_dict: List of dictionary words
        
    Returns:
        True if string can be segmented, False otherwise
    """
    if not s or not word_dict:
        return False
    
    word_set: Set[str] = set(word_dict)
    n = len(s)
    
    # dp[i] represents whether s[0:i] can be segmented
    dp = [False] * (n + 1)
    dp[0] = True  # Empty string can always be segmented
    
    for i in range(1, n + 1):
        for j in range(i):
            # If s[0:j] can be segmented and s[j:i] is in dictionary
            if dp[j] and s[j:i] in word_set:
                dp[i] = True
                break
    
    return dp[n]


def word_break_optimized(s: str, word_dict: List[str]) -> bool:
    """
    Optimized version that starts from longer words first.
    
    Args:
        s: Input string to segment
        word_dict: List of dictionary words
        
    Returns:
        True if string can be segmented, False otherwise
    """
    word_set = set(word_dict)
    dp = [False] * (len(s) + 1)
    dp[0] = True
    
    for i in range(1, len(s) + 1):
        for j in range(i - 1, -1, -1):
            if dp[j] and s[j:i] in word_set:
                dp[i] = True
                break
    
    return dp[len(s)]


def word_break_memoization(s: str, word_dict: List[str]) -> bool:
    """
    Top-down approach using memoization.
    
    Args:
        s: Input string to segment
        word_dict: List of dictionary words
        
    Returns:
        True if string can be segmented, False otherwise
    """
    word_set = set(word_dict)
    memo = {}
    
    def can_break(start: int) -> bool:
        if start == len(s):
            return True
        
        if start in memo:
            return memo[start]
        
        for end in range(start + 1, len(s) + 1):
            if s[start:end] in word_set and can_break(end):
                memo[start] = True
                return True
        
        memo[start] = False
        return False
    
    return can_break(0)
