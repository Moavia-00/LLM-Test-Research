"""
Comprehensive pytest unit tests for Word Break (LeetCode Problem 139)
Tests cover all three implementations: word_break, word_break_optimized, word_break_memoization
Focus on complete coverage, edge cases, boundary conditions, and performance scenarios.
"""

import pytest
import time
from leetcode_problems.word_break import word_break, word_break_optimized, word_break_memoization


class TestWordBreak:
    """Test suite for all Word Break implementations."""
    
    # Test all three implementations with the same test cases
    @pytest.fixture(params=[word_break, word_break_optimized, word_break_memoization])
    def word_break_func(self, request):
        """Parametrized fixture to test all three implementations."""
        return request.param
    
    # Basic functionality tests from LeetCode examples
    def test_leetcode_example_1(self, word_break_func):
        """Test LeetCode Example 1: 'leetcode' with ['leet', 'code']."""
        s = "leetcode"
        word_dict = ["leet", "code"]
        assert word_break_func(s, word_dict) == True
    
    def test_leetcode_example_2(self, word_break_func):
        """Test LeetCode Example 2: 'applepenapple' with ['apple', 'pen']."""
        s = "applepenapple"
        word_dict = ["apple", "pen"]
        assert word_break_func(s, word_dict) == True
    
    def test_leetcode_example_3(self, word_break_func):
        """Test LeetCode Example 3: 'catsandog' with ['cats', 'dog', 'sand', 'and', 'cat']."""
        s = "catsandog"
        word_dict = ["cats", "dog", "sand", "and", "cat"]
        assert word_break_func(s, word_dict) == False
    
    # Edge cases and boundary conditions
    def test_empty_string(self, word_break_func):
        """Test with empty input string."""
        s = ""
        word_dict = ["a", "b"]
        # Empty string should be considered successfully segmented (vacuously true)
        # Note: word_break returns False due to explicit check, but others return True
        if word_break_func == word_break:
            assert word_break_func(s, word_dict) == False
        else:
            assert word_break_func(s, word_dict) == True
    
    def test_empty_word_dict(self, word_break_func):
        """Test with empty word dictionary."""
        s = "abc"
        word_dict = []
        assert word_break_func(s, word_dict) == False
    
    def test_both_empty(self, word_break_func):
        """Test with both string and dictionary empty."""
        s = ""
        word_dict = []
        # Empty string should be considered successfully segmented (vacuously true)
        # Note: word_break returns False due to explicit check, but others return True
        if word_break_func == word_break:
            assert word_break_func(s, word_dict) == False
        else:
            assert word_break_func(s, word_dict) == True
    
    def test_single_character_match(self, word_break_func):
        """Test with single character string that matches."""
        s = "a"
        word_dict = ["a"]
        assert word_break_func(s, word_dict) == True
    
    def test_single_character_no_match(self, word_break_func):
        """Test with single character string that doesn't match."""
        s = "a"
        word_dict = ["b", "c"]
        assert word_break_func(s, word_dict) == False
    
    def test_string_equals_single_word(self, word_break_func):
        """Test when entire string matches exactly one dictionary word."""
        s = "programming"
        word_dict = ["programming"]
        assert word_break_func(s, word_dict) == True
    
    def test_string_longer_than_any_word(self, word_break_func):
        """Test when string is longer than any dictionary word but can be segmented."""
        s = "aaaaaaa"
        word_dict = ["a", "aa", "aaa"]
        assert word_break_func(s, word_dict) == True
    
    def test_string_longer_than_any_word_no_match(self, word_break_func):
        """Test when string is longer than any dictionary word and cannot be segmented."""
        s = "abcdefg"
        word_dict = ["ab", "cd"]
        assert word_break_func(s, word_dict) == False
    
    # Word reuse scenarios
    def test_word_reuse_simple(self, word_break_func):
        """Test simple word reuse scenario."""
        s = "aaaa"
        word_dict = ["a", "aa"]
        assert word_break_func(s, word_dict) == True
    
    def test_word_reuse_complex(self, word_break_func):
        """Test complex word reuse scenario."""
        s = "abababab"
        word_dict = ["a", "ab", "abab"]
        assert word_break_func(s, word_dict) == True
    
    def test_single_word_repeated(self, word_break_func):
        """Test string formed by repeating a single word."""
        s = "catcatcat"
        word_dict = ["cat"]
        assert word_break_func(s, word_dict) == True
    
    def test_single_word_partial_repeat(self, word_break_func):
        """Test string with partial repeat that cannot be completed."""
        s = "catcatca"
        word_dict = ["cat"]
        assert word_break_func(s, word_dict) == False
    
    # Overlapping and substring scenarios
    def test_overlapping_words(self, word_break_func):
        """Test with overlapping word possibilities."""
        s = "abcd"
        word_dict = ["a", "abc", "abcd", "bcd"]
        assert word_break_func(s, word_dict) == True
    
    def test_word_is_substring_valid_break(self, word_break_func):
        """Test where dictionary words are substrings and form valid break."""
        s = "abcdef"
        word_dict = ["ab", "cde", "f"]
        assert word_break_func(s, word_dict) == True
    
    def test_word_is_substring_invalid_break(self, word_break_func):
        """Test where dictionary words are substrings but don't form valid break."""
        s = "abcdef"
        word_dict = ["ab", "cd", "xyz"]  # Missing "ef" or alternative
        assert word_break_func(s, word_dict) == False
    
    def test_prefix_exists_no_completion(self, word_break_func):
        """Test where valid prefix exists but cannot complete the segmentation."""
        s = "abcxyz"
        word_dict = ["abc", "def"]
        assert word_break_func(s, word_dict) == False
    
    # Multiple valid segmentation paths
    def test_multiple_valid_paths(self, word_break_func):
        """Test string with multiple valid segmentation paths."""
        s = "catsanddog"
        word_dict = ["cat", "cats", "and", "sand", "dog"]
        assert word_break_func(s, word_dict) == True
    
    def test_many_small_words(self, word_break_func):
        """Test with many small words that can form the string."""
        s = "abcdef"
        word_dict = ["a", "b", "c", "d", "e", "f"]
        assert word_break_func(s, word_dict) == True
    
    def test_few_large_words(self, word_break_func):
        """Test with few large words that can form the string."""
        s = "helloworld"
        word_dict = ["hello", "world"]
        assert word_break_func(s, word_dict) == True
    
    # Case sensitivity and special characters
    def test_case_sensitivity(self, word_break_func):
        """Test that function is case sensitive."""
        s = "Hello"
        word_dict = ["hello"]
        assert word_break_func(s, word_dict) == False
    
    def test_mixed_case_match(self, word_break_func):
        """Test with mixed case where everything matches."""
        s = "HelloWorld"
        word_dict = ["Hello", "World"]
        assert word_break_func(s, word_dict) == True
    
    # Performance and stress tests
    def test_long_string_simple_dict(self, word_break_func):
        """Test performance with longer string and simple dictionary."""
        s = "a" * 50
        word_dict = ["a", "aa", "aaa", "aaaa"]
        start_time = time.time()
        result = word_break_func(s, word_dict)
        end_time = time.time()
        
        assert result == True
        # Should complete in reasonable time (less than 2 seconds)
        assert (end_time - start_time) < 2.0
    
    def test_worst_case_no_match(self, word_break_func):
        """Test worst case scenario where no match exists."""
        s = "aaaaaaaaaab"  # 10 a's + 1 b
        word_dict = ["a", "aa", "aaa", "aaaa"]  # No 'b' to complete
        start_time = time.time()
        result = word_break_func(s, word_dict)
        end_time = time.time()
        
        assert result == False
        # Should still complete in reasonable time
        assert (end_time - start_time) < 2.0
    
    def test_large_dictionary(self, word_break_func):
        """Test with large dictionary."""
        s = "abcdef"
        word_dict = [chr(ord('a') + i) for i in range(26)]  # a-z
        word_dict.extend(["ab", "cd", "ef"])
        result = word_break_func(s, word_dict)
        assert result == True
    
    # Boundary conditions based on constraints
    def test_max_string_length_constraint(self, word_break_func):
        """Test approaching maximum string length constraint (300 chars)."""
        s = "abc" * 50  # 150 characters
        word_dict = ["abc"]
        assert word_break_func(s, word_dict) == True
    
    def test_max_word_length_constraint(self, word_break_func):
        """Test with maximum word length constraint (20 chars)."""
        s = "a" * 20
        word_dict = ["a" * 20]
        assert word_break_func(s, word_dict) == True
    
    def test_single_char_words_only(self, word_break_func):
        """Test with only single character words."""
        s = "hello"
        word_dict = ["h", "e", "l", "o"]
        assert word_break_func(s, word_dict) == True
    
    # Edge cases with word dictionary content
    def test_duplicate_words_in_dict(self, word_break_func):
        """Test behavior with duplicate words in dictionary (should still work)."""
        s = "abc"
        word_dict = ["a", "bc", "a", "bc"]  # Duplicates
        assert word_break_func(s, word_dict) == True
    
    def test_word_dict_contains_empty_string(self, word_break_func):
        """Test with empty string in word dictionary."""
        s = "abc"
        word_dict = ["", "a", "bc"]
        # Behavior may vary, but should not crash
        result = word_break_func(s, word_dict)
        assert isinstance(result, bool)
    
    def test_word_longer_than_string(self, word_break_func):
        """Test with dictionary word longer than input string."""
        s = "abc"
        word_dict = ["abcdef", "abc"]
        assert word_break_func(s, word_dict) == True
    
    # Specific algorithmic edge cases
    def test_greedy_vs_optimal_choice(self, word_break_func):
        """Test case where greedy choice would fail but optimal exists."""
        s = "abcd"
        word_dict = ["a", "abc", "bcd", "ab", "cd"]
        # Greedy might choose "abc" + "d" (fail), but "ab" + "cd" works
        assert word_break_func(s, word_dict) == True
    
    def test_backtracking_required(self, word_break_func):
        """Test case that requires backtracking in recursive solutions."""
        s = "aaab"
        word_dict = ["a", "aa", "b"]
        # Multiple ways to segment "aaa" but need to leave "b" for the end
        assert word_break_func(s, word_dict) == True
    
    def test_no_early_termination_trap(self, word_break_func):
        """Test where early segments are possible but no complete solution exists."""
        s = "abcdef"
        word_dict = ["a", "abc", "abcd", "xyz"]
        # Can segment "a", "abc", "abcd" but can't complete "ef"
        assert word_break_func(s, word_dict) == False


class TestWordBreakIndividual:
    """Individual tests for each implementation to test specific behaviors."""
    
    def test_word_break_basic_dp_logic(self):
        """Test basic DP logic of word_break function."""
        s = "abc"
        word_dict = ["a", "bc"]
        assert word_break(s, word_dict) == True
        
        # Test DP array progression manually
        s = "ab"
        word_dict = ["a", "b"]
        assert word_break(s, word_dict) == True
    
    def test_word_break_optimized_reverse_iteration(self):
        """Test that optimized version's reverse iteration works correctly."""
        s = "abc"
        word_dict = ["a", "bc", "abc"]
        assert word_break_optimized(s, word_dict) == True
        
        # Should handle cases where longer matches are preferred
        s = "abcdef"
        word_dict = ["abc", "def", "abcdef"]
        assert word_break_optimized(s, word_dict) == True
    
    def test_word_break_memoization_cache_behavior(self):
        """Test memoization function's caching behavior."""
        s = "aaaa"
        word_dict = ["a", "aa"]
        assert word_break_memoization(s, word_dict) == True
        
        # Test with scenario that would benefit from memoization
        s = "abcdabcd"
        word_dict = ["ab", "cd", "abcd"]
        assert word_break_memoization(s, word_dict) == True
    
    def test_memoization_recursive_depth(self):
        """Test memoization with deep recursion scenarios."""
        s = "a" * 30
        word_dict = ["a"]
        assert word_break_memoization(s, word_dict) == True
        
        # Test case that would cause many recursive calls without memoization
        s = "abcabcabc"
        word_dict = ["abc", "a", "b", "c"]
        assert word_break_memoization(s, word_dict) == True


class TestWordBreakPerformanceComparison:
    """Performance comparison tests between different implementations."""
    
    @pytest.mark.parametrize("implementation", [word_break, word_break_optimized, word_break_memoization])
    def test_performance_positive_case(self, implementation):
        """Test performance on positive cases across implementations."""
        s = "leetcodeleetcode"
        word_dict = ["leet", "code"]
        
        start_time = time.time()
        result = implementation(s, word_dict)
        end_time = time.time()
        
        assert result == True
        assert (end_time - start_time) < 1.0
    
    @pytest.mark.parametrize("implementation", [word_break, word_break_optimized, word_break_memoization])
    def test_performance_negative_case(self, implementation):
        """Test performance on negative cases across implementations."""
        s = "catsandogandcat"
        word_dict = ["cats", "dog", "and"]  # Missing some words
        
        start_time = time.time()
        result = implementation(s, word_dict)
        end_time = time.time()
        
        assert result == False
        assert (end_time - start_time) < 1.0


class TestWordBreakErrorHandling:
    """Test error handling and robustness."""
    
    def test_none_string_input(self):
        """Test handling of None string input."""
        word_dict = ["a", "b"]
        
        # Only word_break has explicit null checks
        assert word_break(None, word_dict) == False
        
        # Other implementations will raise TypeError with None inputs
        with pytest.raises(TypeError):
            word_break_optimized(None, word_dict)
        with pytest.raises(TypeError):
            word_break_memoization(None, word_dict)
    
    def test_none_word_dict_input(self):
        """Test handling of None word dictionary."""
        s = "abc"
        
        # Only word_break has explicit null checks
        assert word_break(s, None) == False
        
        # Other implementations will raise TypeError with None inputs
        with pytest.raises(TypeError):
            word_break_optimized(s, None)
        with pytest.raises(TypeError):
            word_break_memoization(s, None)
    
    def test_both_none_inputs(self):
        """Test handling when both inputs are None."""
        assert word_break(None, None) == False
        
        # Other implementations will raise TypeError with None inputs
        with pytest.raises(TypeError):
            word_break_optimized(None, None)
        with pytest.raises(TypeError):
            word_break_memoization(None, None)


# Parametrized tests for comprehensive coverage
class TestWordBreakParametrized:
    """Parametrized tests for additional coverage with specific scenarios."""
    
    @pytest.mark.parametrize("s,word_dict,expected", [
        ("a", ["a"], True),
        ("ab", ["a", "b"], True),
        ("abc", ["a", "bc"], True),
        ("abc", ["ab", "c"], True),
        ("abc", ["abc"], True),
        ("abc", ["a", "b"], False),
        ("abc", ["ab"], False),
        ("abc", ["bc"], False),
        ("a", [], False),
    ])
    def test_basic_scenarios(self, s, word_dict, expected):
        """Test basic scenarios with expected outcomes."""
        assert word_break(s, word_dict) == expected
        assert word_break_optimized(s, word_dict) == expected
        assert word_break_memoization(s, word_dict) == expected
    
    def test_empty_string_scenarios(self):
        """Test empty string scenarios separately due to different behavior."""
        # word_break returns False for empty strings due to explicit check
        assert word_break("", []) == False
        assert word_break("", ["a"]) == False
        
        # word_break_optimized and word_break_memoization return True (correct behavior)
        assert word_break_optimized("", []) == True
        assert word_break_optimized("", ["a"]) == True
        assert word_break_memoization("", []) == True
        assert word_break_memoization("", ["a"]) == True
    
    @pytest.mark.parametrize("implementation", [word_break, word_break_optimized, word_break_memoization])
    def test_consistency_across_implementations(self, implementation):
        """Test that all implementations give consistent results."""
        test_cases = [
            ("leetcode", ["leet", "code"], True),
            ("applepenapple", ["apple", "pen"], True),
            ("catsandog", ["cats", "dog", "sand", "and", "cat"], False),
            ("cars", ["car", "ca", "rs"], True),
            ("aaaaaaa", ["aaaa", "aa", "a"], True),
        ]
        
        for s, word_dict, expected in test_cases:
            assert implementation(s, word_dict) == expected


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v", "--tb=short"])
