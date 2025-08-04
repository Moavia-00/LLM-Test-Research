"""
LeetCode Problem 5: Longest Palindromic Substring
Difficulty: Medium

Given a string s, return the longest palindromic substring in s.

Example 1:
    Input: s = "babad"
    Output: "bab"
    Explanation: "aba" is also a valid answer.

Example 2:
    Input: s = "cbbd"
    Output: "bb"

Constraints:
    - 1 <= s.length <= 1000
    - s consist of only digits and English letters.
"""


def longest_palindrome(s: str) -> str:
    """
    Find longest palindromic substring using expand around centers approach.
    
    For each possible center (character or between characters), expand outward
    while characters match. This handles both odd and even length palindromes.
    
    Time complexity: O(n^2) where n is length of string
    Space complexity: O(1) - only using a few variables
    
    Args:
        s: Input string to search for palindromes
        
    Returns:
        Longest palindromic substring
    """
    if not s:
        return ""
    
    start = 0
    max_len = 1
    
    def expand_around_center(left: int, right: int) -> int:
        """Expand around center and return length of palindrome."""
        while left >= 0 and right < len(s) and s[left] == s[right]:
            left -= 1
            right += 1
        return right - left - 1
    
    for i in range(len(s)):
        # Check for odd length palindromes (center at i)
        len1 = expand_around_center(i, i)
        
        # Check for even length palindromes (center between i and i+1)
        len2 = expand_around_center(i, i + 1)
        
        # Get the maximum length palindrome centered at i
        current_max = max(len1, len2)
        
        if current_max > max_len:
            max_len = current_max
            start = i - (current_max - 1) // 2
    
    return s[start:start + max_len]


def longest_palindrome_dp(s: str) -> str:
    """
    Dynamic programming approach for finding longest palindromic substring.
    
    Time complexity: O(n^2)
    Space complexity: O(n^2) for the DP table
    
    Args:
        s: Input string to search for palindromes
        
    Returns:
        Longest palindromic substring
    """
    if not s:
        return ""
    
    n = len(s)
    # dp[i][j] represents whether s[i:j+1] is a palindrome
    dp = [[False] * n for _ in range(n)]
    
    start = 0
    max_len = 1
    
    # Every single character is a palindrome
    for i in range(n):
        dp[i][i] = True
    
    # Check for palindromes of length 2
    for i in range(n - 1):
        if s[i] == s[i + 1]:
            dp[i][i + 1] = True
            start = i
            max_len = 2
    
    # Check for palindromes of length 3 and more
    for length in range(3, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            
            # Check if s[i:j+1] is palindrome
            if s[i] == s[j] and dp[i + 1][j - 1]:
                dp[i][j] = True
                if length > max_len:
                    start = i
                    max_len = length
    
    return s[start:start + max_len]


def longest_palindrome_manacher(s: str) -> str:
    """
    Manacher's algorithm for linear time palindrome detection.
    
    Time complexity: O(n)
    Space complexity: O(n)
    
    Args:
        s: Input string to search for palindromes
        
    Returns:
        Longest palindromic substring
    """
    if not s:
        return ""
    
    # Preprocess string: "abc" -> "#a#b#c#"
    processed = '#'.join('^{}$'.format(s))
    n = len(processed)
    
    # Array to store palindrome lengths
    P = [0] * n
    center = right = 0
    
    for i in range(1, n - 1):
        # Mirror of i with respect to center
        mirror = 2 * center - i
        
        if i < right:
            P[i] = min(right - i, P[mirror])
        
        # Try to expand palindrome centered at i
        try:
            while processed[i + P[i] + 1] == processed[i - P[i] - 1]:
                P[i] += 1
        except IndexError:
            pass
        
        # If palindrome centered at i extends past right, adjust center and right
        if i + P[i] > right:
            center, right = i, i + P[i]
    
    # Find the longest palindrome
    max_len = max(P)
    center_index = P.index(max_len)
    
    # Convert back to original string indices
    start = (center_index - max_len) // 2
    return s[start:start + max_len]
