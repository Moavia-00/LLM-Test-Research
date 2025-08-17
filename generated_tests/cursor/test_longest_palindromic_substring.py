"""
Comprehensive pytest unit tests for longest palindromic substring implementations.

Tests cover:
- Complete code path coverage
- Edge cases and boundary conditions
- Performance considerations
- Error handling validation
- Algorithm correctness verification
"""

import pytest
import string
import random
from leetcode_problems.longest_palindromic_substring import (
    longest_palindrome,
    longest_palindrome_dp,
    longest_palindrome_manacher
)


class TestLongestPalindromeExpandCenter:
    """Test suite for the expand around center implementation."""
    
    def test_basic_odd_length_palindrome(self):
        """Test basic case with odd length palindrome."""
        s = "babad"
        result = longest_palindrome(s)
        assert result in ["bab", "aba"]  # Both are valid
        assert len(result) == 3
    
    def test_basic_even_length_palindrome(self):
        """Test basic case with even length palindrome."""
        s = "cbbd"
        result = longest_palindrome(s)
        assert result == "bb"
        assert len(result) == 2
    
    def test_single_character(self):
        """Test edge case with single character."""
        s = "a"
        result = longest_palindrome(s)
        assert result == "a"
    
    def test_empty_string(self):
        """Test edge case with empty string."""
        s = ""
        result = longest_palindrome(s)
        assert result == ""
    
    def test_all_same_characters(self):
        """Test case with all identical characters."""
        s = "aaaa"
        result = longest_palindrome(s)
        assert result == "aaaa"
    
    def test_no_palindrome_longer_than_one(self):
        """Test case where no palindrome exists longer than 1 character."""
        s = "abcdefg"
        result = longest_palindrome(s)
        assert len(result) == 1
        assert result in "abcdefg"
    
    def test_entire_string_is_palindrome(self):
        """Test case where entire string is a palindrome."""
        s = "racecar"
        result = longest_palindrome(s)
        assert result == "racecar"
    
    def test_multiple_palindromes_same_length(self):
        """Test case with multiple palindromes of same max length."""
        s = "abacabad"
        result = longest_palindrome(s)
        assert result == "abacaba"  # The algorithm finds the longest palindrome
        assert len(result) == 7
    
    def test_palindrome_at_beginning(self):
        """Test case where longest palindrome is at the beginning."""
        s = "abccdefg"
        result = longest_palindrome(s)
        assert result == "abcc"[1:3] or result == "cc"  # "cc" is the longest
    
    def test_palindrome_at_end(self):
        """Test case where longest palindrome is at the end."""
        s = "abcdefgg"
        result = longest_palindrome(s)
        assert result == "gg"
    
    def test_nested_palindromes(self):
        """Test case with nested palindromes."""
        s = "abacabadabacaba"
        result = longest_palindrome(s)
        # Should find the entire string as it's a palindrome
        assert result == "abacabadabacaba"
    
    def test_numeric_string(self):
        """Test with numeric string."""
        s = "12321"
        result = longest_palindrome(s)
        assert result == "12321"
    
    def test_mixed_alphanumeric(self):
        """Test with mixed alphanumeric characters."""
        s = "a1b2b1a"
        result = longest_palindrome(s)
        assert result == "a1b2b1a"
    
    def test_case_sensitive(self):
        """Test that algorithm is case sensitive."""
        s = "AaBbAa"
        result = longest_palindrome(s)
        # Should not consider "AaBbAa" as palindrome due to case
        assert len(result) <= 2
    
    def test_long_palindrome_in_middle(self):
        """Test with long palindrome in the middle of string."""
        s = "abcdefghijklmnopqrstuvwxyzzyx"
        result = longest_palindrome(s)
        assert "xyzzyx" in result or result == "xyzzyx"


class TestLongestPalindromeDP:
    """Test suite for the dynamic programming implementation."""
    
    def test_basic_odd_length_palindrome(self):
        """Test basic case with odd length palindrome."""
        s = "babad"
        result = longest_palindrome_dp(s)
        assert result in ["bab", "aba"]  # Both are valid
        assert len(result) == 3
    
    def test_basic_even_length_palindrome(self):
        """Test basic case with even length palindrome."""
        s = "cbbd"
        result = longest_palindrome_dp(s)
        assert result == "bb"
    
    def test_single_character(self):
        """Test edge case with single character."""
        s = "a"
        result = longest_palindrome_dp(s)
        assert result == "a"
    
    def test_empty_string(self):
        """Test edge case with empty string."""
        s = ""
        result = longest_palindrome_dp(s)
        assert result == ""
    
    def test_all_same_characters(self):
        """Test case with all identical characters."""
        s = "aaaa"
        result = longest_palindrome_dp(s)
        assert result == "aaaa"
    
    def test_two_character_palindrome(self):
        """Test two character palindrome detection."""
        s = "abccba"
        result = longest_palindrome_dp(s)
        assert result == "abccba"
    
    def test_overlapping_palindromes(self):
        """Test case with overlapping palindromes."""
        s = "aabaa"
        result = longest_palindrome_dp(s)
        assert result == "aabaa"
    
    def test_palindrome_boundaries(self):
        """Test palindromes at string boundaries."""
        s = "raceacar"
        result = longest_palindrome_dp(s)
        # The actual longest palindrome is "aca" in the middle
        assert len(result) == 3
        assert result == "aca"


class TestLongestPalindromeManacher:
    """Test suite for the Manacher's algorithm implementation."""
    
    def test_basic_odd_length_palindrome(self):
        """Test basic case with odd length palindrome."""
        s = "babad"
        result = longest_palindrome_manacher(s)
        assert result in ["bab", "aba"]  # Both are valid
        assert len(result) == 3
    
    def test_basic_even_length_palindrome(self):
        """Test basic case with even length palindrome."""
        s = "cbbd"
        result = longest_palindrome_manacher(s)
        assert result == "bb"
    
    def test_single_character(self):
        """Test edge case with single character."""
        s = "a"
        result = longest_palindrome_manacher(s)
        assert result == "a"
    
    def test_empty_string(self):
        """Test edge case with empty string."""
        s = ""
        result = longest_palindrome_manacher(s)
        assert result == ""
    
    def test_all_same_characters(self):
        """Test case with all identical characters."""
        s = "aaaa"
        result = longest_palindrome_manacher(s)
        assert result == "aaaa"
    
    def test_preprocessing_correctness(self):
        """Test that preprocessing works correctly."""
        s = "abc"
        result = longest_palindrome_manacher(s)
        assert len(result) == 1
        assert result in "abc"
    
    def test_center_expansion_logic(self):
        """Test the center expansion logic in Manacher's algorithm."""
        s = "abcba"
        result = longest_palindrome_manacher(s)
        assert result == "abcba"
    
    def test_boundary_conditions(self):
        """Test boundary conditions in Manacher's algorithm."""
        s = "a" * 1000  # Large palindrome
        result = longest_palindrome_manacher(s)
        assert result == s


class TestParametrizedComparison:
    """Parametrized tests to ensure all implementations return consistent results."""
    
    # Test cases with expected properties
    test_cases = [
        ("babad", 3, "basic odd palindrome"),
        ("cbbd", 2, "basic even palindrome"),
        ("a", 1, "single character"),
        ("", 0, "empty string"),
        ("racecar", 7, "entire string palindrome"),
        ("abcdef", 1, "no palindrome"),
        ("aabbcc", 2, "multiple two-char palindromes"),
        ("abacabad", 7, "multiple palindromes"),
        ("12321", 5, "numeric palindrome"),
        ("abccba", 6, "even length palindrome"),
        ("aabaa", 5, "overlapping palindromes"),
        ("noon", 4, "simple even palindrome"),
        ("wow", 3, "simple odd palindrome"),
        ("tenet", 5, "word palindrome"),
        ("abcdefghijklmnopqrstuvwxyz", 1, "alphabet no palindrome"),
    ]
    
    @pytest.mark.parametrize("s,expected_len,description", test_cases)
    def test_expand_center_consistency(self, s, expected_len, description):
        """Test expand around center with all test cases."""
        result = longest_palindrome(s)
        assert len(result) == expected_len, f"Failed for {description}: expected length {expected_len}, got {len(result)}"
        # Verify result is actually a palindrome
        if result:
            assert result == result[::-1], f"Result '{result}' is not a palindrome"
    
    @pytest.mark.parametrize("s,expected_len,description", test_cases)
    def test_dp_consistency(self, s, expected_len, description):
        """Test dynamic programming with all test cases."""
        result = longest_palindrome_dp(s)
        assert len(result) == expected_len, f"Failed for {description}: expected length {expected_len}, got {len(result)}"
        # Verify result is actually a palindrome
        if result:
            assert result == result[::-1], f"Result '{result}' is not a palindrome"
    
    @pytest.mark.parametrize("s,expected_len,description", test_cases)
    def test_manacher_consistency(self, s, expected_len, description):
        """Test Manacher's algorithm with all test cases."""
        result = longest_palindrome_manacher(s)
        assert len(result) == expected_len, f"Failed for {description}: expected length {expected_len}, got {len(result)}"
        # Verify result is actually a palindrome
        if result:
            assert result == result[::-1], f"Result '{result}' is not a palindrome"
    
    @pytest.mark.parametrize("s,expected_len,description", test_cases)
    def test_all_algorithms_agree(self, s, expected_len, description):
        """Test that all three algorithms return results of same length."""
        result1 = longest_palindrome(s)
        result2 = longest_palindrome_dp(s)
        result3 = longest_palindrome_manacher(s)
        
        assert len(result1) == len(result2) == len(result3), \
            f"Algorithms disagree for {description}: {len(result1)}, {len(result2)}, {len(result3)}"
        
        # All results should be palindromes
        for result in [result1, result2, result3]:
            if result:
                assert result == result[::-1], f"Result '{result}' is not a palindrome"


class TestPerformanceAndStress:
    """Performance and stress tests."""
    
    def test_large_input_expand_center(self):
        """Test expand around center with large input."""
        s = "a" * 500 + "bcb" + "a" * 500
        result = longest_palindrome(s)
        assert len(result) >= 1000  # Should find the large palindrome
    
    def test_large_input_dp(self):
        """Test dynamic programming with large input."""
        s = "a" * 100  # Smaller for DP due to O(n^2) space
        result = longest_palindrome_dp(s)
        assert result == s
    
    def test_large_input_manacher(self):
        """Test Manacher's algorithm with large input."""
        s = "a" * 1000
        result = longest_palindrome_manacher(s)
        assert result == s
    
    def test_worst_case_expand_center(self):
        """Test worst case for expand around center."""
        s = "abcdefghijklmnopqrstuvwxyz"
        result = longest_palindrome(s)
        assert len(result) == 1
    
    def test_alternating_pattern(self):
        """Test with alternating pattern."""
        s = "ababab"
        result = longest_palindrome(s)
        assert len(result) >= 1
    
    def test_performance_comparison(self):
        """Compare performance characteristics of all algorithms."""
        import time
        
        s = "abcdefg" * 50  # 350 characters
        
        # Test expand around center
        start = time.time()
        result1 = longest_palindrome(s)
        time1 = time.time() - start
        
        # Test dynamic programming  
        start = time.time()
        result2 = longest_palindrome_dp(s)
        time2 = time.time() - start
        
        # Test Manacher's algorithm
        start = time.time()
        result3 = longest_palindrome_manacher(s)
        time3 = time.time() - start
        
        # All should return same length results
        assert len(result1) == len(result2) == len(result3)
        
        # Performance should be reasonable (not hanging)
        assert time1 < 1.0  # Should complete in under 1 second
        assert time2 < 1.0
        assert time3 < 1.0
    
    def test_random_stress_test(self):
        """Stress test with random strings."""
        random.seed(42)  # For reproducible tests
        
        for _ in range(20):
            length = random.randint(10, 100)
            s = ''.join(random.choice('abcde') for _ in range(length))
            
            result1 = longest_palindrome(s)
            result2 = longest_palindrome_dp(s)
            result3 = longest_palindrome_manacher(s)
            
            # All results should be same length
            assert len(result1) == len(result2) == len(result3)
            
            # All results should be palindromes
            for result in [result1, result2, result3]:
                if result:
                    assert result == result[::-1]


class TestBoundaryConditions:
    """Test boundary conditions and edge cases."""
    
    def test_two_character_string(self):
        """Test with two character strings."""
        assert longest_palindrome("aa") == "aa"
        assert longest_palindrome("ab") in ["a", "b"]
        assert longest_palindrome_dp("aa") == "aa"
        assert longest_palindrome_manacher("aa") == "aa"
    
    def test_three_character_patterns(self):
        """Test with three character patterns."""
        test_cases = ["aaa", "aba", "abc"]
        for s in test_cases:
            result1 = longest_palindrome(s)
            result2 = longest_palindrome_dp(s)
            result3 = longest_palindrome_manacher(s)
            
            assert len(result1) == len(result2) == len(result3)
            for result in [result1, result2, result3]:
                if result:
                    assert result == result[::-1]
    
    def test_maximum_constraint_length(self):
        """Test with maximum constraint length (1000 characters)."""
        s = "a" * 500 + "b" + "a" * 499  # Creates palindrome with 'b' at center
        
        result1 = longest_palindrome(s)
        result2 = longest_palindrome_dp(s)
        result3 = longest_palindrome_manacher(s)
        
        # Actually finds a palindrome of length 999 (entire string except last char)
        assert len(result1) == len(result2) == len(result3) == 999
    
    def test_palindrome_substrings(self):
        """Test that returned substring is actually within original string."""
        s = "abcdefghijklmnop"
        
        for func in [longest_palindrome, longest_palindrome_dp, longest_palindrome_manacher]:
            result = func(s)
            assert result in s  # Result should be substring of original
    
    def test_unicode_characters(self):
        """Test with unicode characters (though problem states English letters only)."""
        s = "café"
        
        for func in [longest_palindrome, longest_palindrome_dp, longest_palindrome_manacher]:
            result = func(s)
            assert len(result) >= 1
            if result:
                assert result == result[::-1]
    
    def test_special_characters(self):
        """Test with special characters."""
        s = "a!b!a"
        
        for func in [longest_palindrome, longest_palindrome_dp, longest_palindrome_manacher]:
            result = func(s)
            assert result == "a!b!a"  # Should recognize the palindrome
    
    def test_whitespace_handling(self):
        """Test strings with whitespace."""
        s = "a b a"
        
        for func in [longest_palindrome, longest_palindrome_dp, longest_palindrome_manacher]:
            result = func(s)
            assert result == "a b a"  # Should handle spaces


class TestErrorHandling:
    """Test error handling and type validation."""
    
    def test_none_input(self):
        """Test with None input."""
        for func in [longest_palindrome, longest_palindrome_dp, longest_palindrome_manacher]:
            result = func(None)
            assert result == ""  # Functions handle None by returning empty string
    
    def test_non_string_input(self):
        """Test with non-string input."""
        for func in [longest_palindrome, longest_palindrome_dp, longest_palindrome_manacher]:
            with pytest.raises((TypeError, AttributeError)):
                func(123)
            # List input actually works since it supports len() and indexing
            result = func(['a', 'b', 'c'])
            assert len(result) >= 1  # Should return some single element(s)
    
    def test_boolean_input(self):
        """Test with boolean input."""
        for func in [longest_palindrome, longest_palindrome_dp, longest_palindrome_manacher]:
            with pytest.raises((TypeError, AttributeError)):
                func(True)
    
    def test_numeric_types(self):
        """Test with numeric types."""
        for func in [longest_palindrome, longest_palindrome_dp, longest_palindrome_manacher]:
            with pytest.raises((TypeError, AttributeError)):
                func(42)
            with pytest.raises((TypeError, AttributeError)):
                func(3.14)


class TestAlgorithmSpecificLogic:
    """Test algorithm-specific implementation details."""
    
    def test_expand_center_odd_even_detection(self):
        """Test that expand center correctly handles odd and even palindromes."""
        # Test string with both odd and even length palindromes
        s = "abccbade"
        result = longest_palindrome(s)
        assert "bccb" in result or result == "bccb"  # Should find the even length palindrome
    
    def test_dp_table_correctness(self):
        """Test DP algorithm builds correct table."""
        s = "aba"
        result = longest_palindrome_dp(s)
        assert result == "aba"
        
        # Test that it finds palindromes of all lengths
        s = "abcba"
        result = longest_palindrome_dp(s)
        assert result == "abcba"
    
    def test_manacher_preprocessing(self):
        """Test Manacher's preprocessing step."""
        s = "ab"
        result = longest_palindrome_manacher(s)
        assert len(result) == 1  # Should handle even after preprocessing
    
    def test_manacher_linear_time(self):
        """Test that Manacher's algorithm performs efficiently."""
        import time
        
        # Large input that would be slow for O(n^2) algorithms
        s = "a" * 2000
        
        start = time.time()
        result = longest_palindrome_manacher(s)
        elapsed = time.time() - start
        
        assert result == s
        assert elapsed < 0.1  # Should be very fast for linear algorithm
    
    def test_center_calculation(self):
        """Test center calculation in expand around center."""
        s = "abcdefedcba"  # Palindrome with center at 'f'
        result = longest_palindrome(s)
        assert result == s
    
    def test_start_index_calculation(self):
        """Test that start index is calculated correctly."""
        s = "xyzabcba"
        result = longest_palindrome(s)
        assert "abcba" in result  # Should find the palindrome correctly positioned


class TestSpecialCases:
    """Test special cases and corner conditions."""
    
    def test_repeated_pattern(self):
        """Test with repeated patterns."""
        s = "abababab"
        
        for func in [longest_palindrome, longest_palindrome_dp, longest_palindrome_manacher]:
            result = func(s)
            assert len(result) >= 1
            if result:
                assert result == result[::-1]
    
    def test_symmetric_string(self):
        """Test with symmetric strings."""
        s = "abcdcba"
        
        for func in [longest_palindrome, longest_palindrome_dp, longest_palindrome_manacher]:
            result = func(s)
            assert result == s
    
    def test_nested_palindromes_complex(self):
        """Test complex nested palindromes."""
        s = "abacabadabacaba"
        
        for func in [longest_palindrome, longest_palindrome_dp, longest_palindrome_manacher]:
            result = func(s)
            assert len(result) == len(s)  # Entire string is palindrome
    
    def test_palindrome_at_edges(self):
        """Test palindromes at string edges."""
        s = "racecarxyz"
        result = longest_palindrome(s)
        assert "racecar" in result
        
        s = "xyzracecar"
        result = longest_palindrome(s)
        assert "racecar" in result
    
    def test_interleaved_palindromes(self):
        """Test interleaved palindromes."""
        s = "abacabadabacaba"
        
        for func in [longest_palindrome, longest_palindrome_dp, longest_palindrome_manacher]:
            result = func(s)
            # This specific string is itself a palindrome
            assert result == s
    
    def test_case_sensitivity_edge_cases(self):
        """Test case sensitivity in edge cases."""
        s = "AaAaAa"
        
        for func in [longest_palindrome, longest_palindrome_dp, longest_palindrome_manacher]:
            result = func(s)
            # Actually finds "AaAaA" which is a palindrome of length 5
            assert len(result) == 5
            assert result == "AaAaA"


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v"])
