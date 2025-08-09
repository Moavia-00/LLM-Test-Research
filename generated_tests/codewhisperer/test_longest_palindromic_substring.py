"""
Comprehensive pytest unit tests for longest palindromic substring implementations.
Tests all three algorithms: expand around centers, dynamic programming, and Manacher's.
"""

import pytest
import time
from leetcode_problems.longest_palindromic_substring import (
    longest_palindrome,
    longest_palindrome_dp,
    longest_palindrome_manacher
)


class TestLongestPalindrome:
    """Test cases for all longest palindrome implementations."""
    
    # All implementations to test
    implementations = [
        longest_palindrome,
        longest_palindrome_dp,
        longest_palindrome_manacher
    ]
    
    @pytest.mark.parametrize("func", implementations)
    def test_empty_string(self, func):
        """Test empty string input."""
        assert func("") == ""
    
    @pytest.mark.parametrize("func", implementations)
    def test_single_character(self, func):
        """Test single character strings."""
        assert func("a") == "a"
        assert func("z") == "z"
        assert func("1") == "1"
    
    @pytest.mark.parametrize("func", implementations)
    def test_two_characters_same(self, func):
        """Test two identical characters."""
        assert func("aa") == "aa"
        assert func("bb") == "bb"
        assert func("11") == "11"
    
    @pytest.mark.parametrize("func", implementations)
    def test_two_characters_different(self, func):
        """Test two different characters."""
        result = func("ab")
        assert result in ["a", "b"]
        assert len(result) == 1
    
    @pytest.mark.parametrize("func", implementations)
    def test_odd_length_palindrome(self, func):
        """Test odd length palindromes."""
        assert func("aba") == "aba"
        assert func("racecar") == "racecar"
        assert func("madam") == "madam"
        assert func("12321") == "12321"
    
    @pytest.mark.parametrize("func", implementations)
    def test_even_length_palindrome(self, func):
        """Test even length palindromes."""
        assert func("abba") == "abba"
        assert func("1221") == "1221"
        assert func("aabbaa") == "aabbaa"
    
    @pytest.mark.parametrize("func", implementations)
    def test_leetcode_examples(self, func):
        """Test official LeetCode examples."""
        result1 = func("babad")
        assert result1 in ["bab", "aba"]
        assert len(result1) == 3
        
        assert func("cbbd") == "bb"
    
    @pytest.mark.parametrize("func", implementations)
    def test_no_palindrome_longer_than_one(self, func):
        """Test strings with no palindromes longer than 1."""
        result = func("abcdef")
        assert len(result) == 1
        assert result in "abcdef"
        
        result = func("123456")
        assert len(result) == 1
        assert result in "123456"
    
    @pytest.mark.parametrize("func", implementations)
    def test_entire_string_palindrome(self, func):
        """Test when entire string is a palindrome."""
        assert func("abcba") == "abcba"
        assert func("abccba") == "abccba"
        assert func("a") == "a"
        assert func("aa") == "aa"
    
    @pytest.mark.parametrize("func", implementations)
    def test_multiple_palindromes_same_length(self, func):
        """Test strings with multiple palindromes of same max length."""
        result = func("abacabad")
        # Should return the longest palindrome ("abacaba" is longer than "aba")
        assert result == "abacaba"
        assert len(result) == 7
    
    @pytest.mark.parametrize("func", implementations)
    def test_nested_palindromes(self, func):
        """Test palindromes within palindromes."""
        assert func("abacaba") == "abacaba"
        result = func("aabaa")
        assert result == "aabaa"
    
    @pytest.mark.parametrize("func", implementations)
    def test_repeated_characters(self, func):
        """Test strings with repeated characters."""
        assert func("aaaa") == "aaaa"
        assert func("aaaabaaa") == "aaabaaa"  # Correct longest palindrome
        result = func("aaabaaaa")
        assert result == "aaabaaa"  # The longest palindrome spans across the middle
    
    @pytest.mark.parametrize("func", implementations)
    def test_alternating_pattern(self, func):
        """Test alternating character patterns."""
        assert func("ababa") == "ababa"
        assert func("abababa") == "abababa"
        result = func("abcbcba")
        assert result in ["bcbcb", "abcbcba"]
    
    @pytest.mark.parametrize("func", implementations)
    def test_mixed_alphanumeric(self, func):
        """Test mixed letters and digits."""
        assert func("a1b1a") == "a1b1a"
        result = func("abc1cba")
        assert result == "abc1cba"
        
        result = func("12a21")
        assert result == "12a21"
    
    @pytest.mark.parametrize("func", implementations)
    def test_case_sensitivity(self, func):
        """Test case sensitivity."""
        result = func("Aa")
        assert result in ["A", "a"]
        assert len(result) == 1
        
        result = func("AaA")
        assert result == "AaA"  # This IS a palindrome (case-sensitive comparison)
        assert len(result) == 3
    
    @pytest.mark.parametrize("func", implementations)
    def test_boundary_length_constraints(self, func):
        """Test strings at constraint boundaries."""
        # Minimum length (1)
        assert func("x") == "x"
        
        # Near maximum length pattern
        long_palindrome = "a" * 500 + "b" + "a" * 500
        result = func(long_palindrome)
        assert result == long_palindrome
        assert len(result) == 1001
    
    @pytest.mark.parametrize("func", implementations)
    def test_performance_worst_case(self, func):
        """Test performance on worst-case inputs."""
        # All same characters - should be fast
        same_chars = "a" * 100
        start_time = time.time()
        result = func(same_chars)
        end_time = time.time()
        
        assert result == same_chars
        assert end_time - start_time < 1.0  # Should complete in under 1 second
    
    @pytest.mark.parametrize("func", implementations)
    def test_performance_no_palindromes(self, func):
        """Test performance when no long palindromes exist."""
        # Alternating different characters
        no_palindromes = "".join([chr(ord('a') + i % 26) for i in range(100)])
        start_time = time.time()
        result = func(no_palindromes)
        end_time = time.time()
        
        assert len(result) == 1
        assert end_time - start_time < 1.0  # Should complete in under 1 second


class TestSpecificImplementations:
    """Tests for implementation-specific behavior."""
    
    def test_expand_around_center_helper(self):
        """Test the helper function behavior indirectly."""
        # Test that expand around centers handles edge cases correctly
        assert longest_palindrome("a") == "a"
        assert longest_palindrome("ab") in ["a", "b"]
    
    def test_dp_table_correctness(self):
        """Test DP implementation specific cases."""
        # DP should handle overlapping subproblems correctly
        result = longest_palindrome_dp("abcbcbcba")
        assert "bcbcbcb" in result or result == "abcbcbcba"
    
    def test_manacher_preprocessing(self):
        """Test Manacher's algorithm preprocessing."""
        # Manacher should handle both odd and even palindromes uniformly
        assert longest_palindrome_manacher("abba") == "abba"
        assert longest_palindrome_manacher("aba") == "aba"
    
    def test_manacher_edge_cases(self):
        """Test Manacher's algorithm edge cases."""
        # Test IndexError handling in Manacher's
        assert longest_palindrome_manacher("a") == "a"
        assert longest_palindrome_manacher("ab") in ["a", "b"]


class TestConsistencyAcrossImplementations:
    """Test that all implementations return consistent results."""
    
    test_cases = [
        "",
        "a",
        "ab",
        "aba",
        "abba",
        "babad",
        "cbbd",
        "racecar",
        "abcdef",
        "aabbaa",
        "abacabad",
        "aaaa",
        "abcbcba",
        "12321",
        "a1b1a"
    ]
    
    @pytest.mark.parametrize("test_string", test_cases)
    def test_all_implementations_consistent(self, test_string):
        """Test that all implementations return palindromes of same length."""
        results = [
            longest_palindrome(test_string),
            longest_palindrome_dp(test_string),
            longest_palindrome_manacher(test_string)
        ]
        
        # All results should be palindromes
        for result in results:
            assert result == result[::-1], f"Result '{result}' is not a palindrome"
        
        # All results should have the same length (longest possible)
        lengths = [len(result) for result in results]
        assert len(set(lengths)) == 1, f"Inconsistent lengths: {lengths}"
        
        # All results should be substrings of the original
        for result in results:
            assert result in test_string, f"Result '{result}' not in '{test_string}'"


class TestErrorHandling:
    """Test error handling and type validation."""
    
    def test_type_validation(self):
        """Test that functions handle string input correctly."""
        # All functions should work with valid string input
        for func in [longest_palindrome, longest_palindrome_dp, longest_palindrome_manacher]:
            assert func("test") == "t"  # or another single char
    
    def test_unicode_characters(self):
        """Test handling of unicode characters."""
        for func in [longest_palindrome, longest_palindrome_dp, longest_palindrome_manacher]:
            # Should handle unicode palindromes
            result = func("αβα")
            assert result == "αβα"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])