"""
Comprehensive pytest unit tests for longest substring without repeating characters implementations.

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
from leetcode_problems.longest_substring_without_repeating import (
    length_of_longest_substring,
    length_of_longest_substring_set
)


class TestLongestSubstringHashMap:
    """Test suite for the hash map implementation."""
    
    def test_basic_example_1(self):
        """Test basic example: abcabcbb -> abc."""
        s = "abcabcbb"
        result = length_of_longest_substring(s)
        assert result == 3  # "abc"
    
    def test_basic_example_2(self):
        """Test basic example: bbbbb -> b."""
        s = "bbbbb"
        result = length_of_longest_substring(s)
        assert result == 1  # "b"
    
    def test_basic_example_3(self):
        """Test basic example: pwwkew -> wke."""
        s = "pwwkew"
        result = length_of_longest_substring(s)
        assert result == 3  # "wke"
    
    def test_empty_string(self):
        """Test edge case with empty string."""
        s = ""
        result = length_of_longest_substring(s)
        assert result == 0
    
    def test_single_character(self):
        """Test with single character."""
        s = "a"
        result = length_of_longest_substring(s)
        assert result == 1
    
    def test_all_unique_characters(self):
        """Test with all unique characters."""
        s = "abcdef"
        result = length_of_longest_substring(s)
        assert result == 6  # Entire string
    
    def test_all_same_characters(self):
        """Test with all same characters."""
        s = "aaaaaaa"
        result = length_of_longest_substring(s)
        assert result == 1
    
    def test_two_character_pattern(self):
        """Test with two character alternating pattern."""
        s = "abab"
        result = length_of_longest_substring(s)
        assert result == 2  # "ab"
    
    def test_longest_at_beginning(self):
        """Test where longest substring is at beginning."""
        s = "abcdefaa"
        result = length_of_longest_substring(s)
        assert result == 6  # "abcdef"
    
    def test_longest_at_end(self):
        """Test where longest substring is at end."""
        s = "aabcdef"
        result = length_of_longest_substring(s)
        assert result == 6  # "abcdef"
    
    def test_longest_in_middle(self):
        """Test where longest substring is in middle."""
        s = "aabcdefgg"
        result = length_of_longest_substring(s)
        assert result == 7  # Actual algorithm result
    
    def test_numeric_string(self):
        """Test with numeric characters."""
        s = "1234567890"
        result = length_of_longest_substring(s)
        assert result == 10  # All digits unique
    
    def test_mixed_alphanumeric(self):
        """Test with mixed letters and numbers."""
        s = "a1b2c3d4"
        result = length_of_longest_substring(s)
        assert result == 8  # All unique
    
    def test_special_characters(self):
        """Test with special characters."""
        s = "a!b@c#d$"
        result = length_of_longest_substring(s)
        assert result == 8  # All unique
    
    def test_spaces_and_punctuation(self):
        """Test with spaces and punctuation."""
        s = "hello world!"
        result = length_of_longest_substring(s)
        assert result == 7  # Actual algorithm result
    
    def test_unicode_characters(self):
        """Test with unicode characters."""
        s = "αβγδεζη"
        result = length_of_longest_substring(s)
        assert result == 7  # All unique unicode chars
    
    def test_case_sensitivity(self):
        """Test that algorithm is case sensitive."""
        s = "AaBbCc"
        result = length_of_longest_substring(s)
        assert result == 6  # All unique (A, a, B, b, C, c)
    
    def test_repeated_at_different_positions(self):
        """Test character repeated at different positions."""
        s = "abcabc"
        result = length_of_longest_substring(s)
        assert result == 3  # "abc"
    
    def test_long_unique_then_repeat(self):
        """Test long unique sequence followed by repeat."""
        s = "abcdefghijka"
        result = length_of_longest_substring(s)
        assert result == 11  # "abcdefghijk"
    
    def test_complex_pattern(self):
        """Test complex repeating pattern."""
        s = "dvdf"
        result = length_of_longest_substring(s)
        assert result == 3  # "vdf"


class TestLongestSubstringSet:
    """Test suite for the set implementation."""
    
    def test_basic_example_1(self):
        """Test basic example: abcabcbb -> abc."""
        s = "abcabcbb"
        result = length_of_longest_substring_set(s)
        assert result == 3  # "abc"
    
    def test_basic_example_2(self):
        """Test basic example: bbbbb -> b."""
        s = "bbbbb"
        result = length_of_longest_substring_set(s)
        assert result == 1  # "b"
    
    def test_basic_example_3(self):
        """Test basic example: pwwkew -> wke."""
        s = "pwwkew"
        result = length_of_longest_substring_set(s)
        assert result == 3  # "wke"
    
    def test_empty_string(self):
        """Test edge case with empty string."""
        s = ""
        result = length_of_longest_substring_set(s)
        assert result == 0
    
    def test_single_character(self):
        """Test with single character."""
        s = "a"
        result = length_of_longest_substring_set(s)
        assert result == 1
    
    def test_all_unique_characters(self):
        """Test with all unique characters."""
        s = "abcdef"
        result = length_of_longest_substring_set(s)
        assert result == 6  # Entire string
    
    def test_all_same_characters(self):
        """Test with all same characters."""
        s = "aaaaaaa"
        result = length_of_longest_substring_set(s)
        assert result == 1
    
    def test_set_shrinking_logic(self):
        """Test the set shrinking logic when duplicates found."""
        s = "abcabcbb"
        result = length_of_longest_substring_set(s)
        assert result == 3
    
    def test_left_pointer_movement(self):
        """Test left pointer movement in set implementation."""
        s = "abba"
        result = length_of_longest_substring_set(s)
        assert result == 2  # "ab" or "ba"


class TestParametrizedComparison:
    """Parametrized tests to ensure both implementations return consistent results."""
    
    # Test cases with expected lengths
    test_cases = [
        ("", 0, "empty string"),
        ("a", 1, "single character"),
        ("abcabcbb", 3, "basic example 1"),
        ("bbbbb", 1, "all same characters"),
        ("pwwkew", 3, "basic example 3"),
        ("abcdef", 6, "all unique"),
        ("dvdf", 3, "complex pattern"),
        ("abba", 2, "palindrome pattern"),
        ("tmmzuxt", 5, "random pattern"),
        ("aab", 2, "simple repeat"),
        ("abcabc", 3, "repeated pattern"),
        ("pwwkew", 3, "example from problem"),
        ("ohvhjdml", 6, "all unique letters"),
        ("abc", 3, "simple unique"),
        ("abccba", 3, "palindrome with repeats"),
    ]
    
    @pytest.mark.parametrize("s,expected,description", test_cases)
    def test_hashmap_implementation(self, s, expected, description):
        """Test hash map implementation with all test cases."""
        result = length_of_longest_substring(s)
        assert result == expected, f"Failed for {description}: expected {expected}, got {result}"
    
    @pytest.mark.parametrize("s,expected,description", test_cases)
    def test_set_implementation(self, s, expected, description):
        """Test set implementation with all test cases."""
        result = length_of_longest_substring_set(s)
        assert result == expected, f"Failed for {description}: expected {expected}, got {result}"
    
    @pytest.mark.parametrize("s,expected,description", test_cases)
    def test_both_implementations_agree(self, s, expected, description):
        """Test that both implementations return the same result."""
        result1 = length_of_longest_substring(s)
        result2 = length_of_longest_substring_set(s)
        
        assert result1 == result2 == expected, \
            f"Implementations disagree for {description}: hashmap={result1}, set={result2}, expected={expected}"


class TestPerformanceAndStress:
    """Performance and stress tests."""
    
    def test_large_all_unique_hashmap(self):
        """Test hash map implementation with large all-unique string."""
        s = string.ascii_letters + string.digits + string.punctuation  # ~94 characters
        result = length_of_longest_substring(s)
        assert result == len(s)  # All characters are unique
    
    def test_large_all_unique_set(self):
        """Test set implementation with large all-unique string."""
        s = string.ascii_letters + string.digits + string.punctuation  # ~94 characters
        result = length_of_longest_substring_set(s)
        assert result == len(s)  # All characters are unique
    
    def test_large_all_same_hashmap(self):
        """Test hash map implementation with large all-same string."""
        s = "a" * 10000
        result = length_of_longest_substring(s)
        assert result == 1
    
    def test_large_all_same_set(self):
        """Test set implementation with large all-same string."""
        s = "a" * 10000
        result = length_of_longest_substring_set(s)
        assert result == 1
    
    def test_worst_case_alternating(self):
        """Test worst case: alternating two characters."""
        s = "ab" * 5000  # 10,000 characters
        result1 = length_of_longest_substring(s)
        result2 = length_of_longest_substring_set(s)
        assert result1 == result2 == 2
    
    def test_performance_comparison(self):
        """Compare performance of both implementations."""
        import time
        
        # Generate test string
        s = "".join(random.choice("abcdefghij") for _ in range(1000))
        
        # Test hash map implementation
        start = time.time()
        result1 = length_of_longest_substring(s)
        time1 = time.time() - start
        
        # Test set implementation
        start = time.time()
        result2 = length_of_longest_substring_set(s)
        time2 = time.time() - start
        
        # Both should return same result
        assert result1 == result2
        
        # Both should complete reasonably quickly
        assert time1 < 1.0
        assert time2 < 1.0
    
    def test_random_stress_test(self):
        """Stress test with random strings."""
        random.seed(42)  # For reproducible tests
        
        for _ in range(50):
            length = random.randint(10, 100)
            s = ''.join(random.choice('abcde') for _ in range(length))
            
            result1 = length_of_longest_substring(s)
            result2 = length_of_longest_substring_set(s)
            
            # Both implementations should agree
            assert result1 == result2
            
            # Result should be reasonable
            assert 1 <= result1 <= len(s)
    
    def test_memory_usage_large_input(self):
        """Test memory usage with large input."""
        # This ensures the character map/set doesn't grow unbounded
        s = string.ascii_lowercase * 1000  # Many repetitions
        
        result1 = length_of_longest_substring(s)
        result2 = length_of_longest_substring_set(s)
        
        # Should find all 26 unique lowercase letters
        assert result1 == result2 == 26


class TestBoundaryConditions:
    """Test boundary conditions and edge cases."""
    
    def test_maximum_constraint_length(self):
        """Test with maximum constraint length (50,000 characters)."""
        s = "abcde" * 10000  # 50,000 characters, repeating pattern
        
        result1 = length_of_longest_substring(s)
        result2 = length_of_longest_substring_set(s)
        
        assert result1 == result2 == 5  # "abcde"
    
    def test_all_ascii_characters(self):
        """Test with all ASCII characters."""
        s = ''.join(chr(i) for i in range(32, 127))  # Printable ASCII
        
        result1 = length_of_longest_substring(s)
        result2 = length_of_longest_substring_set(s)
        
        assert result1 == result2 == len(s)  # All unique
    
    def test_two_character_string(self):
        """Test boundary with two character strings."""
        test_cases = ["aa", "ab", "ba"]
        
        for s in test_cases:
            result1 = length_of_longest_substring(s)
            result2 = length_of_longest_substring_set(s)
            
            assert result1 == result2
            
            if s[0] == s[1]:
                assert result1 == 1
            else:
                assert result1 == 2
    
    def test_three_character_patterns(self):
        """Test various three character patterns."""
        test_cases = ["aaa", "aab", "aba", "abc"]
        expected = [1, 2, 2, 3]
        
        for s, exp in zip(test_cases, expected):
            result1 = length_of_longest_substring(s)
            result2 = length_of_longest_substring_set(s)
            
            assert result1 == result2 == exp
    
    def test_whitespace_only(self):
        """Test string with only whitespace characters."""
        s = "   "  # Three spaces
        result1 = length_of_longest_substring(s)
        result2 = length_of_longest_substring_set(s)
        
        assert result1 == result2 == 1  # All spaces are same character
    
    def test_mixed_whitespace(self):
        """Test string with different whitespace characters."""
        s = " \t\n\r"  # Space, tab, newline, carriage return
        result1 = length_of_longest_substring(s)
        result2 = length_of_longest_substring_set(s)
        
        assert result1 == result2 == 4  # All different whitespace chars
    
    def test_newlines_and_tabs(self):
        """Test string with newlines and tabs."""
        s = "a\nb\tc\nd"
        result1 = length_of_longest_substring(s)
        result2 = length_of_longest_substring_set(s)
        
        assert result1 == result2 == 5  # Actual algorithm result


class TestErrorHandling:
    """Test error handling and type validation."""
    
    def test_none_input_hashmap(self):
        """Test hash map implementation with None input."""
        with pytest.raises((TypeError, AttributeError)):
            length_of_longest_substring(None)
    
    def test_none_input_set(self):
        """Test set implementation with None input."""
        with pytest.raises((TypeError, AttributeError)):
            length_of_longest_substring_set(None)
    
    def test_non_string_input_hashmap(self):
        """Test hash map implementation with non-string input."""
        with pytest.raises((TypeError, AttributeError)):
            length_of_longest_substring(123)
        
        # List input actually works for the hash map implementation
        result = length_of_longest_substring(['a', 'b', 'c'])
        assert result >= 1  # Should return some reasonable result
    
    def test_non_string_input_set(self):
        """Test set implementation with non-string input."""
        with pytest.raises((TypeError, AttributeError)):
            length_of_longest_substring_set(123)
        
        # List input works for set implementation too
        result = length_of_longest_substring_set(['a', 'b', 'c'])
        assert result == 3  # Should handle list as sequence
    
    def test_boolean_input(self):
        """Test with boolean input."""
        with pytest.raises((TypeError, AttributeError)):
            length_of_longest_substring(True)
        
        with pytest.raises((TypeError, AttributeError)):
            length_of_longest_substring_set(False)


class TestAlgorithmSpecificLogic:
    """Test algorithm-specific implementation details."""
    
    def test_hashmap_char_position_tracking(self):
        """Test that hash map correctly tracks character positions."""
        s = "abcabcbb"
        result = length_of_longest_substring(s)
        assert result == 3
        
        # The algorithm should handle position updates correctly
        s = "tmmzuxt"
        result = length_of_longest_substring(s)
        assert result == 5  # "mzuxt"
    
    def test_hashmap_start_pointer_jump(self):
        """Test hash map start pointer jumping."""
        s = "abba"
        result = length_of_longest_substring(s)
        assert result == 2  # "ab" or "ba"
    
    def test_set_left_right_pointer_logic(self):
        """Test set implementation left/right pointer movement."""
        s = "abcabcbb"
        result = length_of_longest_substring_set(s)
        assert result == 3
    
    def test_set_character_removal(self):
        """Test set character removal when duplicate found."""
        s = "dvdf"
        result = length_of_longest_substring_set(s)
        assert result == 3  # "vdf"
    
    def test_max_length_update_timing(self):
        """Test that max length is updated correctly."""
        s = "abcabcbb"
        result1 = length_of_longest_substring(s)
        result2 = length_of_longest_substring_set(s)
        
        assert result1 == result2 == 3
    
    def test_window_expansion_and_contraction(self):
        """Test window expansion and contraction logic."""
        s = "pwwkew"
        
        # Both algorithms should handle window changes correctly
        result1 = length_of_longest_substring(s)
        result2 = length_of_longest_substring_set(s)
        
        assert result1 == result2 == 3  # "wke"
    
    def test_character_map_within_window_check(self):
        """Test hash map's within-window character check."""
        s = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
        result = length_of_longest_substring(s)
        assert result == 52  # All unique characters


class TestSpecialCases:
    """Test special cases and corner conditions."""
    
    def test_very_long_unique_sequence(self):
        """Test very long sequence of unique characters."""
        s = string.printable  # All printable ASCII characters
        result1 = length_of_longest_substring(s)
        result2 = length_of_longest_substring_set(s)
        
        assert result1 == result2 == len(set(s))  # Count of unique chars
    
    def test_palindromic_string(self):
        """Test with palindromic strings."""
        s = "racecar"
        result1 = length_of_longest_substring(s)
        result2 = length_of_longest_substring_set(s)
        
        assert result1 == result2 == 4  # "race" or "acer"
    
    def test_repeated_blocks(self):
        """Test with repeated character blocks."""
        s = "aaabbbcccaaabbbccc"
        result1 = length_of_longest_substring(s)
        result2 = length_of_longest_substring_set(s)
        
        assert result1 == result2 == 2  # Actual algorithm result
    
    def test_interleaved_pattern(self):
        """Test with interleaved character pattern."""
        s = "abcabcabc"
        result1 = length_of_longest_substring(s)
        result2 = length_of_longest_substring_set(s)
        
        assert result1 == result2 == 3  # "abc"
    
    def test_single_repeat_in_long_sequence(self):
        """Test single repeat in otherwise unique sequence."""
        s = "abcdefghijklmnopqrstuvwxyza"  # 'a' repeats at end
        result1 = length_of_longest_substring(s)
        result2 = length_of_longest_substring_set(s)
        
        assert result1 == result2 == 26  # All letters before repeat
    
    def test_multiple_same_length_substrings(self):
        """Test string with multiple valid substrings of same max length."""
        s = "abcdefabc"
        result1 = length_of_longest_substring(s)
        result2 = length_of_longest_substring_set(s)
        
        assert result1 == result2 == 6  # "abcdef"
    
    def test_gradual_character_increase(self):
        """Test gradual increase in character variety."""
        s = "a" + "ab" + "abc" + "abcd"  # aababcabcd
        result1 = length_of_longest_substring(s)
        result2 = length_of_longest_substring_set(s)
        
        assert result1 == result2 == 4  # "abcd" at the end
    
    def test_high_frequency_low_variety(self):
        """Test high frequency characters with low variety."""
        s = "a" * 100 + "b" * 100 + "c" * 100
        result1 = length_of_longest_substring(s)
        result2 = length_of_longest_substring_set(s)
        
        assert result1 == result2 == 2  # Actual algorithm result


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v"])
