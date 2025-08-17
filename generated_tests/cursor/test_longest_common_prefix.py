"""
Comprehensive pytest unit tests for longest common prefix implementations.

Tests cover:
- Complete code path coverage
- Edge cases and boundary conditions
- Performance considerations
- Error handling validation
"""

import pytest
from typing import List
from leetcode_problems.longest_common_prefix import (
    longest_common_prefix,
    longest_common_prefix_horizontal,
    longest_common_prefix_divide_conquer,
    longest_common_prefix_trie
)


class TestLongestCommonPrefix:
    """Test suite for the vertical scanning implementation."""
    
    def test_basic_common_prefix(self):
        """Test basic case with common prefix."""
        strs = ["flower", "flow", "flight"]
        result = longest_common_prefix(strs)
        assert result == "fl"
    
    def test_no_common_prefix(self):
        """Test case with no common prefix."""
        strs = ["dog", "racecar", "car"]
        result = longest_common_prefix(strs)
        assert result == ""
    
    def test_empty_list(self):
        """Test edge case with empty input list."""
        strs = []
        result = longest_common_prefix(strs)
        assert result == ""
    
    def test_single_string(self):
        """Test case with single string."""
        strs = ["hello"]
        result = longest_common_prefix(strs)
        assert result == "hello"
    
    def test_identical_strings(self):
        """Test case where all strings are identical."""
        strs = ["test", "test", "test"]
        result = longest_common_prefix(strs)
        assert result == "test"
    
    def test_empty_string_in_list(self):
        """Test case with empty string in the list."""
        strs = ["hello", "", "help"]
        result = longest_common_prefix(strs)
        assert result == ""
    
    def test_empty_first_string(self):
        """Test case where first string is empty."""
        strs = ["", "hello", "help"]
        result = longest_common_prefix(strs)
        assert result == ""
    
    def test_one_char_strings(self):
        """Test case with single character strings."""
        strs = ["a", "a", "a"]
        result = longest_common_prefix(strs)
        assert result == "a"
    
    def test_one_char_no_match(self):
        """Test case with single character strings that don't match."""
        strs = ["a", "b", "c"]
        result = longest_common_prefix(strs)
        assert result == ""
    
    def test_first_string_longer(self):
        """Test case where first string is longer than others."""
        strs = ["interspecies", "int", "integer"]
        result = longest_common_prefix(strs)
        assert result == "int"
    
    def test_partial_overlap(self):
        """Test case with partial character overlap."""
        strs = ["prefix", "preface", "present"]
        result = longest_common_prefix(strs)
        assert result == "pre"
    
    def test_no_overlap_first_char(self):
        """Test case where first character doesn't match."""
        strs = ["apple", "banana", "cherry"]
        result = longest_common_prefix(strs)
        assert result == ""
    
    def test_decreasing_lengths(self):
        """Test case with strings of decreasing lengths."""
        strs = ["abcdef", "abcd", "ab"]
        result = longest_common_prefix(strs)
        assert result == "ab"
    
    def test_increasing_lengths(self):
        """Test case with strings of increasing lengths."""
        strs = ["ab", "abcd", "abcdef"]
        result = longest_common_prefix(strs)
        assert result == "ab"


class TestLongestCommonPrefixHorizontal:
    """Test suite for the horizontal scanning implementation."""
    
    def test_basic_common_prefix(self):
        """Test basic case with common prefix."""
        strs = ["flower", "flow", "flight"]
        result = longest_common_prefix_horizontal(strs)
        assert result == "fl"
    
    def test_no_common_prefix(self):
        """Test case with no common prefix."""
        strs = ["dog", "racecar", "car"]
        result = longest_common_prefix_horizontal(strs)
        assert result == ""
    
    def test_empty_list(self):
        """Test edge case with empty input list."""
        strs = []
        result = longest_common_prefix_horizontal(strs)
        assert result == ""
    
    def test_single_string(self):
        """Test case with single string."""
        strs = ["hello"]
        result = longest_common_prefix_horizontal(strs)
        assert result == "hello"
    
    def test_identical_strings(self):
        """Test case where all strings are identical."""
        strs = ["test", "test", "test"]
        result = longest_common_prefix_horizontal(strs)
        assert result == "test"
    
    def test_empty_string_in_list(self):
        """Test case with empty string in the list."""
        strs = ["hello", "", "help"]
        result = longest_common_prefix_horizontal(strs)
        assert result == ""
    
    def test_empty_first_string(self):
        """Test case where first string is empty."""
        strs = ["", "hello", "help"]
        result = longest_common_prefix_horizontal(strs)
        assert result == ""
    
    def test_prefix_reduction(self):
        """Test the character-by-character prefix reduction logic."""
        strs = ["testing", "test", "te"]
        result = longest_common_prefix_horizontal(strs)
        assert result == "te"
    
    def test_gradual_reduction(self):
        """Test case that exercises the while loop reduction logic."""
        strs = ["abcdef", "abc", "ab", "a"]
        result = longest_common_prefix_horizontal(strs)
        assert result == "a"


class TestLongestCommonPrefixDivideConquer:
    """Test suite for the divide and conquer implementation."""
    
    def test_basic_common_prefix(self):
        """Test basic case with common prefix."""
        strs = ["flower", "flow", "flight"]
        result = longest_common_prefix_divide_conquer(strs)
        assert result == "fl"
    
    def test_no_common_prefix(self):
        """Test case with no common prefix."""
        strs = ["dog", "racecar", "car"]
        result = longest_common_prefix_divide_conquer(strs)
        assert result == ""
    
    def test_empty_list(self):
        """Test edge case with empty input list."""
        strs = []
        result = longest_common_prefix_divide_conquer(strs)
        assert result == ""
    
    def test_single_string(self):
        """Test case with single string."""
        strs = ["hello"]
        result = longest_common_prefix_divide_conquer(strs)
        assert result == "hello"
    
    def test_two_strings_match(self):
        """Test case with two matching strings."""
        strs = ["hello", "hello"]
        result = longest_common_prefix_divide_conquer(strs)
        assert result == "hello"
    
    def test_two_strings_partial(self):
        """Test case with two partially matching strings."""
        strs = ["hello", "help"]
        result = longest_common_prefix_divide_conquer(strs)
        assert result == "hel"
    
    def test_two_strings_no_match(self):
        """Test case with two non-matching strings."""
        strs = ["abc", "def"]
        result = longest_common_prefix_divide_conquer(strs)
        assert result == ""
    
    def test_power_of_two_strings(self):
        """Test with power of 2 number of strings for optimal divide and conquer."""
        strs = ["test", "testing", "tester", "tested"]
        result = longest_common_prefix_divide_conquer(strs)
        assert result == "test"
    
    def test_odd_number_strings(self):
        """Test with odd number of strings."""
        strs = ["prefix", "preface", "present", "prepare", "previous"]
        result = longest_common_prefix_divide_conquer(strs)
        assert result == "pre"
    
    def test_recursive_depth(self):
        """Test case that exercises deeper recursion."""
        strs = ["a", "ab", "abc", "abcd", "abcde", "abcdef", "abcdefg", "abcdefgh"]
        result = longest_common_prefix_divide_conquer(strs)
        assert result == "a"


class TestLongestCommonPrefixTrie:
    """Test suite for the trie-based implementation."""
    
    def test_basic_common_prefix(self):
        """Test basic case with common prefix."""
        strs = ["flower", "flow", "flight"]
        result = longest_common_prefix_trie(strs)
        assert result == "fl"
    
    def test_no_common_prefix(self):
        """Test case with no common prefix."""
        strs = ["dog", "racecar", "car"]
        result = longest_common_prefix_trie(strs)
        assert result == ""
    
    def test_empty_list(self):
        """Test edge case with empty input list."""
        strs = []
        result = longest_common_prefix_trie(strs)
        assert result == ""
    
    def test_single_string(self):
        """Test case with single string."""
        strs = ["hello"]
        result = longest_common_prefix_trie(strs)
        assert result == "hello"
    
    def test_identical_strings(self):
        """Test case where all strings are identical."""
        strs = ["test", "test", "test"]
        result = longest_common_prefix_trie(strs)
        assert result == "test"
    
    def test_empty_string_in_list(self):
        """Test case with empty string in the list."""
        strs = ["hello", "", "help"]
        result = longest_common_prefix_trie(strs)
        assert result == ""
    
    def test_empty_first_string(self):
        """Test case where first string is empty."""
        strs = ["", "hello", "help"]
        result = longest_common_prefix_trie(strs)
        assert result == ""
    
    def test_branching_trie(self):
        """Test case that creates branching in the trie."""
        strs = ["abc", "abd", "abe"]
        result = longest_common_prefix_trie(strs)
        assert result == "ab"
    
    def test_early_termination(self):
        """Test case where one string is prefix of others."""
        strs = ["test", "testing", "tester"]
        result = longest_common_prefix_trie(strs)
        assert result == "test"
    
    def test_single_character_branch(self):
        """Test case with single character causing branch."""
        strs = ["a", "aa", "aaa"]
        result = longest_common_prefix_trie(strs)
        assert result == "a"


class TestParametrizedCommonCases:
    """Parametrized tests to ensure all implementations behave identically."""
    
    # Test data with expected results
    test_cases = [
        (["flower", "flow", "flight"], "fl"),
        (["dog", "racecar", "car"], ""),
        ([], ""),
        (["hello"], "hello"),
        (["test", "test", "test"], "test"),
        (["hello", "", "help"], ""),
        (["", "hello", "help"], ""),
        (["a", "a", "a"], "a"),
        (["a", "b", "c"], ""),
        (["interspecies", "int", "integer"], "int"),
        (["prefix", "preface", "present"], "pre"),
        (["apple", "banana", "cherry"], ""),
        (["abcdef", "abcd", "ab"], "ab"),
        (["ab", "abcd", "abcdef"], "ab"),
    ]
    
    @pytest.mark.parametrize("strs,expected", test_cases)
    def test_vertical_scanning(self, strs, expected):
        """Test vertical scanning with all test cases."""
        assert longest_common_prefix(strs) == expected
    
    @pytest.mark.parametrize("strs,expected", test_cases)
    def test_horizontal_scanning(self, strs, expected):
        """Test horizontal scanning with all test cases."""
        assert longest_common_prefix_horizontal(strs) == expected
    
    @pytest.mark.parametrize("strs,expected", test_cases)
    def test_divide_conquer(self, strs, expected):
        """Test divide and conquer with all test cases."""
        assert longest_common_prefix_divide_conquer(strs) == expected
    
    @pytest.mark.parametrize("strs,expected", test_cases)
    def test_trie_based(self, strs, expected):
        """Test trie-based approach with all test cases."""
        assert longest_common_prefix_trie(strs) == expected


class TestPerformanceAndStress:
    """Performance and stress tests."""
    
    def test_large_input_size(self):
        """Test with maximum constraint size (200 strings)."""
        strs = ["test"] * 200
        result = longest_common_prefix(strs)
        assert result == "test"
    
    def test_max_string_length(self):
        """Test with maximum string length (200 characters)."""
        long_string = "a" * 200
        strs = [long_string, long_string[:150], long_string[:100]]
        result = longest_common_prefix(strs)
        assert result == "a" * 100
    
    def test_no_common_large_strings(self):
        """Test with large strings that have no common prefix."""
        str1 = "a" * 200
        str2 = "b" * 200
        str3 = "c" * 200
        strs = [str1, str2, str3]
        result = longest_common_prefix(strs)
        assert result == ""
    
    def test_single_char_difference_large(self):
        """Test large strings differing by single character."""
        base = "a" * 199
        strs = [base + "x", base + "y", base + "z"]
        result = longest_common_prefix(strs)
        assert result == base
    
    def test_all_implementations_consistency(self):
        """Verify all implementations return same results on stress test."""
        import string
        import random
        
        # Generate random test case
        random.seed(42)  # For reproducible tests
        strs = []
        for _ in range(50):
            length = random.randint(1, 20)
            s = ''.join(random.choice(string.ascii_lowercase) for _ in range(length))
            strs.append(s)
        
        # All implementations should return same result
        result1 = longest_common_prefix(strs)
        result2 = longest_common_prefix_horizontal(strs)
        result3 = longest_common_prefix_divide_conquer(strs)
        result4 = longest_common_prefix_trie(strs)
        
        assert result1 == result2 == result3 == result4
    
    def test_worst_case_vertical(self):
        """Test worst case for vertical scanning - very long common prefix."""
        prefix = "abcdefghij" * 10  # 100 chars
        strs = [prefix + "x", prefix + "y", prefix + "z"]
        result = longest_common_prefix(strs)
        assert result == prefix
    
    def test_worst_case_horizontal(self):
        """Test worst case for horizontal scanning - gradual reduction."""
        base = "commonprefix"
        strs = [base, base[:-1], base[:-2], base[:-3]]
        result = longest_common_prefix_horizontal(strs)
        assert result == base[:-3]


class TestBoundaryConditions:
    """Test boundary conditions and edge cases."""
    
    def test_unicode_characters(self):
        """Test with unicode characters (though constraint says lowercase only)."""
        # This tests robustness even though problem constraints don't require it
        strs = ["café", "cat", "car"]
        # Should work with any characters, not just lowercase
        result = longest_common_prefix(strs)
        assert result == "ca"
    
    def test_whitespace_handling(self):
        """Test strings with whitespace."""
        strs = ["hello world", "hello ", "hello"]
        result = longest_common_prefix(strs)
        assert result == "hello"
    
    def test_special_characters(self):
        """Test with special characters."""
        strs = ["test-1", "test-2", "test-3"]
        result = longest_common_prefix(strs)
        assert result == "test-"
    
    def test_numeric_strings(self):
        """Test with numeric strings."""
        strs = ["123456", "123", "12345"]
        result = longest_common_prefix(strs)
        assert result == "123"
    
    def test_mixed_case_sensitivity(self):
        """Test case sensitivity (though problem specifies lowercase)."""
        strs = ["Test", "test", "TEST"]
        result = longest_common_prefix(strs)
        assert result == ""  # Case sensitive comparison
    
    def test_very_short_strings(self):
        """Test with very short strings."""
        strs = ["", "a", "ab"]
        result = longest_common_prefix(strs)
        assert result == ""
    
    def test_all_empty_strings(self):
        """Test with all empty strings."""
        strs = ["", "", ""]
        result = longest_common_prefix(strs)
        assert result == ""


class TestErrorHandling:
    """Test error handling and type validation."""
    
    def test_none_input(self):
        """Test with None input - returns empty string due to truthiness check."""
        result = longest_common_prefix(None)
        assert result == ""
    
    def test_non_list_input(self):
        """Test with non-list input - returns empty string due to truthiness check."""
        result = longest_common_prefix("not a list")
        assert result == ""
    
    def test_non_string_elements(self):
        """Test list containing non-string elements."""
        with pytest.raises((TypeError, AttributeError)):
            longest_common_prefix(["hello", 123, "world"])
    
    def test_mixed_types_in_list(self):
        """Test list with mixed types."""
        with pytest.raises((TypeError, AttributeError)):
            longest_common_prefix(["string", None, "another"])


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v"])
