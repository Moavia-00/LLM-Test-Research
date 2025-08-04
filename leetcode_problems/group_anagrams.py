"""
LeetCode Problem 49: Group Anagrams
Difficulty: Medium

Given an array of strings strs, group the anagrams together. You can return the answer in any order.
An Anagram is a word or phrase formed by rearranging the letters of a different word or phrase, 
typically using all the original letters exactly once.

Example 1:
    Input: strs = ["eat","tea","tan","ate","nat","bat"]
    Output: [["bat"],["nat","tan"],["ate","eat","tea"]]

Example 2:
    Input: strs = [""]
    Output: [[""]]

Example 3:
    Input: strs = ["a"]
    Output: [["a"]]

Constraints:
    - 1 <= strs.length <= 10^4
    - 0 <= strs[i].length <= 100
    - strs[i] consists of lowercase English letters only.
"""

from typing import List, Dict
from collections import defaultdict


def group_anagrams(strs: List[str]) -> List[List[str]]:
    """
    Group anagrams using sorted string as key.
    
    Time complexity: O(n * m log m) where n is number of strings, m is average string length
    Space complexity: O(n * m) for storing the groups
    
    Args:
        strs: List of strings to group
        
    Returns:
        List of groups, where each group contains anagrams
    """
    anagram_groups: Dict[str, List[str]] = defaultdict(list)
    
    for s in strs:
        # Sort characters to create a key for anagrams
        key = ''.join(sorted(s))
        anagram_groups[key].append(s)
    
    return list(anagram_groups.values())


def group_anagrams_counting(strs: List[str]) -> List[List[str]]:
    """
    Group anagrams using character frequency as key.
    
    Time complexity: O(n * m) where n is number of strings, m is average string length
    Space complexity: O(n * m)
    
    Args:
        strs: List of strings to group
        
    Returns:
        List of groups, where each group contains anagrams
    """
    anagram_groups: Dict[tuple, List[str]] = defaultdict(list)
    
    for s in strs:
        # Count character frequencies
        char_count = [0] * 26
        for char in s:
            char_count[ord(char) - ord('a')] += 1
        
        # Use tuple of counts as key
        key = tuple(char_count)
        anagram_groups[key].append(s)
    
    return list(anagram_groups.values())


def group_anagrams_prime(strs: List[str]) -> List[List[str]]:
    """
    Group anagrams using prime number multiplication as key.
    
    Args:
        strs: List of strings to group
        
    Returns:
        List of groups, where each group contains anagrams
    """
    # Prime numbers for each letter
    primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101]
    
    anagram_groups: Dict[int, List[str]] = defaultdict(list)
    
    for s in strs:
        key = 1
        for char in s:
            key *= primes[ord(char) - ord('a')]
        anagram_groups[key].append(s)
    
    return list(anagram_groups.values())
