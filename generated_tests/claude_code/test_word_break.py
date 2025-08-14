"""
Comprehensive pytest unit tests for word_break.py

Tests cover:
1. Complete coverage of all code paths
2. Edge cases and boundary conditions  
3. Clear, descriptive test names
4. Appropriate assertions that catch bugs
5. Performance considerations
6. Error handling validation

LeetCode Problem 139: Word Break
- Check if string can be segmented into dictionary words
- Words can be reused multiple times
- Three different implementations: DP, optimized DP, memoization
"""

import pytest
import time
from typing import List, Callable
from leetcode_problems.word_break import word_break, word_break_optimized, word_break_memoization


class TestWordBreakBasicFunctionality:
    """Test basic functionality for all word break implementations."""
    
    def test_simple_word_break_true(self):
        """Test simple cases that should return True."""
        assert word_break("leetcode", ["leet", "code"]) is True
        assert word_break("applepenapple", ["apple", "pen"]) is True
        assert word_break("cars", ["car", "ca", "rs"]) is True
        assert word_break("catsanddog", ["cats", "dog", "sand", "and", "cat"]) is True
    
    def test_simple_word_break_false(self):
        """Test simple cases that should return False."""
        assert word_break("catsandog", ["cats", "dog", "sand", "and", "cat"]) is False
        assert word_break("aaab", ["a", "aa", "aaa"]) is False  # Cannot form 'aaab' with these words
        assert word_break("xyz", ["x", "y"]) is False  # Missing 'z'
    
    def test_single_word_exact_match(self):
        """Test when string exactly matches single dictionary word."""
        assert word_break("hello", ["hello"]) is True
        assert word_break("world", ["world"]) is True
        assert word_break("test", ["test"]) is True
    
    def test_single_word_no_match(self):
        """Test when string doesn't match any single dictionary word."""
        assert word_break("hello", ["world"]) is False
        assert word_break("test", ["testing"]) is False
        assert word_break("cat", ["dog"]) is False
    
    def test_word_reuse_allowed(self):
        """Test that dictionary words can be reused."""
        assert word_break("aaaa", ["a", "aa"]) is True
        assert word_break("abab", ["a", "b"]) is True
        assert word_break("abababab", ["ab", "abab"]) is True
    
    def test_multiple_valid_segmentations(self):
        """Test strings with multiple possible valid segmentations."""
        assert word_break("catsanddog", ["cat", "cats", "and", "sand", "dog"]) is True
        assert word_break("pineapplepenapple", ["apple", "pen", "applepen", "pine", "pineapple"]) is True


class TestWordBreakEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def test_empty_string_empty_dict(self):
        """Test edge case with empty inputs."""
        assert word_break("", []) is False
        assert word_break("", ["word"]) is False
        assert word_break("word", []) is False
    
    def test_single_character_cases(self):
        """Test single character strings."""
        assert word_break("a", ["a"]) is True
        assert word_break("a", ["b"]) is False
        assert word_break("a", ["a", "b"]) is True
    
    def test_very_short_strings(self):
        """Test very short strings with various dictionaries."""
        assert word_break("ab", ["a", "b"]) is True
        assert word_break("ab", ["ab"]) is True
        assert word_break("ab", ["a", "b", "ab"]) is True
        assert word_break("ab", ["ac", "bd"]) is False
    
    def test_string_longer_than_all_dict_words(self):
        """Test when string is longer than any dictionary word."""
        assert word_break("abcdefghij", ["a", "bc", "def"]) is False
        assert word_break("abcdefg", ["abc", "def", "g"]) is True
    
    def test_dict_words_longer_than_string(self):
        """Test when dictionary contains words longer than string."""
        assert word_break("cat", ["category", "catastrophe"]) is False
        assert word_break("cat", ["cat", "category"]) is True
    
    def test_duplicate_words_in_dictionary(self):
        """Test behavior with duplicate words in dictionary."""
        assert word_break("catdog", ["cat", "dog", "cat", "dog"]) is True
        assert word_break("hello", ["hello", "hello", "world"]) is True


class TestWordBreakComplexScenarios:
    """Test complex scenarios and overlapping patterns."""
    
    def test_overlapping_word_boundaries(self):
        """Test cases with overlapping word boundaries."""
        assert word_break("wordgoodgoodgoodword", ["word", "good", "best", "good"]) is True
        assert word_break("abcd", ["a", "abc", "b", "cd"]) is True  # Can be: a+b+cd or abc+d (need 'd')
        assert word_break("leetcode", ["leet", "leetc", "code", "ode"]) is True
    
    def test_prefix_suffix_patterns(self):
        """Test patterns where words are prefixes/suffixes of others."""
        assert word_break("cars", ["car", "ca", "rs"]) is True
        assert word_break("carscar", ["car", "scar", "ca", "rs"]) is True
        assert word_break("abcabc", ["abc", "ab", "bc", "c"]) is True
    
    def test_nested_word_patterns(self):
        """Test nested word patterns."""
        assert word_break("aaaaaaa", ["aaaa", "aaa"]) is True  # 7 chars: aaaa + aaa
        assert word_break("aaaaaa", ["aa", "aaa"]) is True  # 6 chars, can be aa+aa+aa or aaa+aaa
        assert word_break("aaaaa", ["a", "aa", "aaa"]) is True  # Multiple ways to split 5 'a's
    
    def test_greedy_vs_optimal_choices(self):
        """Test cases where greedy choice would fail but optimal exists."""
        # If we greedily take "sand" first, we can't complete, but "s"+"and" works
        assert word_break("sand", ["s", "and", "sand"]) is True
        # Test a simpler case that demonstrates the concept
        assert word_break("catdog", ["cat", "ca", "tdog", "dog"]) is True
    
    def test_long_repeated_patterns(self):
        """Test with long repeated patterns."""
        assert word_break("aaaa", ["a", "aa"]) is True
        assert word_break("aaaaaaaaa", ["aaa", "aaaa"]) is True  # 9 chars: aaa + aaa + aaa
        assert word_break("aaaaaaaaaa", ["aa", "aaa"]) is True  # 10 chars can work


class TestWordBreakBoundaryConditions:
    """Test boundary conditions and constraint limits."""
    
    def test_maximum_string_length_constraint(self):
        """Test with strings approaching maximum length (300 chars)."""
        # Create a string that can be segmented
        long_string = "a" * 100 + "b" * 100 + "c" * 100  # 300 chars total
        word_dict = ["a" * 100, "b" * 100, "c" * 100]
        assert word_break(long_string, word_dict) is True
        
        # Create a string that cannot be segmented
        impossible_string = "a" * 150 + "x" + "a" * 149  # 300 chars with 'x' in middle
        assert word_break(impossible_string, ["a"]) is False
    
    def test_maximum_dictionary_size(self):
        """Test with large dictionary (up to 1000 words)."""
        # Create large dictionary with pattern-based words
        large_dict = [f"word{i}" for i in range(100)]  # 100 different words
        test_string = "word1word2word3"
        large_dict.extend(["word1", "word2", "word3"])
        assert word_break(test_string, large_dict) is True
    
    def test_maximum_word_length(self):
        """Test with maximum word length (20 chars)."""
        max_word = "a" * 20  # 20 character word
        test_string = max_word + max_word  # 40 chars total
        assert word_break(test_string, [max_word]) is True
        
        # Test word longer than constraint (should still work)
        longer_word = "a" * 25
        assert word_break(longer_word, [longer_word]) is True
    
    def test_minimum_constraints(self):
        """Test minimum constraint boundaries."""
        # Minimum string length (1)
        assert word_break("a", ["a"]) is True
        assert word_break("a", ["b"]) is False
        
        # Minimum dictionary size (1)
        assert word_break("hello", ["hello"]) is True
        assert word_break("hello", ["world"]) is False
        
        # Minimum word length (1)
        assert word_break("abcde", ["a", "b", "c", "d", "e"]) is True


class TestWordBreakPerformanceAndScalability:
    """Test performance characteristics and scalability."""
    
    def test_linear_case_performance(self):
        """Test performance with linear segmentation."""
        # Create a case with clear linear segmentation
        test_string = "cat" * 50  # 150 chars total
        word_dict = ["cat"]
        
        start_time = time.time()
        result = word_break(test_string, word_dict)
        end_time = time.time()
        
        assert result is True
        assert end_time - start_time < 0.1  # Should be very fast
    
    def test_worst_case_performance(self):
        """Test performance with potential worst-case scenarios."""
        # This could trigger O(n^3) behavior in naive implementation
        test_string = "a" * 50  # Moderate size to avoid timeout
        word_dict = ["a", "aa", "aaa", "aaaa", "aaaaa"]
        
        start_time = time.time()
        result = word_break(test_string, word_dict)
        end_time = time.time()
        
        assert result is True
        assert end_time - start_time < 1.0  # Should complete in reasonable time
    
    def test_no_solution_early_termination(self):
        """Test that algorithm terminates quickly when no solution exists."""
        impossible_string = "xyz" * 20  # 60 chars that can't be formed
        word_dict = ["a", "b", "c", "ab", "bc", "abc"]
        
        start_time = time.time()
        result = word_break(impossible_string, word_dict)
        end_time = time.time()
        
        assert result is False
        assert end_time - start_time < 0.1  # Should terminate quickly
    
    def test_large_input_performance(self):
        """Test performance with large inputs (marked as slow test)."""
        # Create moderately large input for performance testing
        large_string = "ab" * 100  # 200 chars
        word_dict = ["a", "b", "ab"]
        
        start_time = time.time()
        result = word_break(large_string, word_dict)
        end_time = time.time()
        
        assert result is True
        assert end_time - start_time < 2.0  # Should complete within 2 seconds


class TestWordBreakErrorHandling:
    """Test error handling and input validation."""
    
    def test_none_inputs(self):
        """Test behavior with None inputs."""
        assert word_break(None, ["word"]) is False
        assert word_break("word", None) is False
        assert word_break(None, None) is False
    
    def test_empty_string_with_words(self):
        """Test empty string with non-empty dictionary."""
        assert word_break("", ["hello", "world"]) is False
    
    def test_non_empty_string_with_empty_dict(self):
        """Test non-empty string with empty dictionary."""
        assert word_break("hello", []) is False
    
    def test_empty_words_in_dictionary(self):
        """Test behavior with empty strings in dictionary."""
        # Empty strings in dictionary should be handled gracefully
        result = word_break("hello", ["", "hello"])
        # The function should still work correctly
        assert result is True
    
    def test_whitespace_handling(self):
        """Test handling of strings with whitespace."""
        # Whitespace should be treated as regular characters
        assert word_break("hello world", ["hello world"]) is True
        assert word_break("hello world", ["hello", " ", "world"]) is True
        assert word_break("hello world", ["hello", "world"]) is False  # Missing space
    
    def test_special_characters(self):
        """Test with special characters (outside constraints but good to handle)."""
        assert word_break("hello-world", ["hello-world"]) is True
        assert word_break("test123", ["test", "123"]) is True
        assert word_break("a.b.c", ["a", ".", "b", "c"]) is True


class TestWordBreakOptimizedVersion:
    """Test the optimized version specifically."""
    
    def test_optimized_basic_functionality(self):
        """Test that optimized version works for basic cases."""
        assert word_break_optimized("leetcode", ["leet", "code"]) is True
        assert word_break_optimized("applepenapple", ["apple", "pen"]) is True
        assert word_break_optimized("catsandog", ["cats", "dog", "sand", "and", "cat"]) is False
    
    def test_optimized_edge_cases(self):
        """Test optimized version with edge cases."""
        assert word_break_optimized("", []) is True  # Empty string with empty dict - dp[0] is True
        assert word_break_optimized("a", ["a"]) is True
        assert word_break_optimized("ab", ["a", "b"]) is True
    
    def test_optimized_performance_benefit(self):
        """Test that optimized version has potential performance benefits."""
        # Test case where reverse iteration might help
        test_string = "abcdefghij"
        word_dict = ["a", "b", "c", "defghij"]  # Long word at end
        
        start_time = time.time()
        result = word_break_optimized(test_string, word_dict)
        end_time = time.time()
        
        assert result is True
        assert end_time - start_time < 0.1


class TestWordBreakMemoization:
    """Test the memoization version specifically."""
    
    def test_memoization_basic_functionality(self):
        """Test that memoization version works for basic cases."""
        assert word_break_memoization("leetcode", ["leet", "code"]) is True
        assert word_break_memoization("applepenapple", ["apple", "pen"]) is True
        assert word_break_memoization("catsandog", ["cats", "dog", "sand", "and", "cat"]) is False
    
    def test_memoization_edge_cases(self):
        """Test memoization version with edge cases."""
        assert word_break_memoization("", []) is True  # Empty string - starts at len(s), returns True
        assert word_break_memoization("a", ["a"]) is True
        assert word_break_memoization("ab", ["a", "b"]) is True
    
    def test_memoization_recursive_structure(self):
        """Test that memoization handles recursive cases correctly."""
        # Case that would benefit from memoization
        assert word_break_memoization("aaaaaaaaaa", ["a", "aa", "aaa"]) is True
        assert word_break_memoization("abcabcabc", ["abc", "ab", "c"]) is True
    
    def test_memoization_performance(self):
        """Test memoization performance on recursive cases."""
        # Case with overlapping subproblems
        test_string = "a" * 20
        word_dict = ["a", "aa", "aaa"]
        
        start_time = time.time()
        result = word_break_memoization(test_string, word_dict)
        end_time = time.time()
        
        assert result is True
        assert end_time - start_time < 0.1  # Should be fast due to memoization


class TestWordBreakImplementationConsistency:
    """Test consistency between different implementations."""
    
    @pytest.mark.parametrize("test_string,word_dict", [
        ("leetcode", ["leet", "code"]),
        ("applepenapple", ["apple", "pen"]),
        ("catsandog", ["cats", "dog", "sand", "and", "cat"]),
        ("catsanddog", ["cats", "dog", "sand", "and", "cat"]),
        ("a", ["a"]),
        ("ab", ["a", "b"]),
        ("aaaa", ["a", "aa"]),
        ("abcdef", ["abc", "def"]),
        ("abcdef", ["ab", "cd", "ef"]),
    ])
    def test_all_implementations_consistency(self, test_string, word_dict):
        """Test that all three implementations return the same results."""
        result1 = word_break(test_string, word_dict)
        result2 = word_break_optimized(test_string, word_dict)
        result3 = word_break_memoization(test_string, word_dict)
        
        assert result1 == result2 == result3, \
            f"Inconsistent results for '{test_string}' with {word_dict}: {result1}, {result2}, {result3}"
    
    def test_empty_string_behavior_differences(self):
        """Test that we document the different behavior for empty strings."""
        # The main function has explicit empty string handling
        assert word_break("", []) is False
        # The optimized versions don't - they return True (empty string can be "segmented")
        assert word_break_optimized("", []) is True
        assert word_break_memoization("", []) is True


class TestWordBreakAlgorithmicCorrectness:
    """Test algorithmic correctness and internal logic."""
    
    def test_dp_array_initialization(self):
        """Test that DP array is correctly initialized."""
        # We can't directly test internal state, but we can test behavior that depends on it
        # Empty string case depends on dp[0] = True
        assert word_break("", []) is False
        assert word_break("cat", ["cat"]) is True
    
    def test_substring_checking_correctness(self):
        """Test that substring checking works correctly."""
        # Test various substring patterns
        assert word_break("abcdef", ["ab", "cd", "ef"]) is True
        assert word_break("abcdef", ["abc", "def"]) is True
        assert word_break("abcdef", ["abcd", "ef"]) is True
        assert word_break("abcdef", ["a", "b", "c", "d", "e", "f"]) is True
    
    def test_early_break_optimization(self):
        """Test that early break in loop works correctly."""
        # When a valid segmentation is found, we should break early
        # This is tested indirectly through performance and correctness
        assert word_break("catdog", ["cat", "dog", "catdog"]) is True
        assert word_break("test", ["te", "st", "test"]) is True
    
    def test_word_set_optimization(self):
        """Test that converting list to set provides O(1) lookup."""
        # Large dictionary should still be fast due to set conversion
        large_dict = [f"word{i}" for i in range(500)]
        large_dict.append("target")
        
        assert word_break("target", large_dict) is True


class TestWordBreakRegressionCases:
    """Test cases to prevent regression and catch common bugs."""
    
    def test_known_leetcode_examples(self):
        """Test official LeetCode examples."""
        # Example 1
        assert word_break("leetcode", ["leet", "code"]) is True
        
        # Example 2
        assert word_break("applepenapple", ["apple", "pen"]) is True
        
        # Example 3
        assert word_break("catsandog", ["cats", "dog", "sand", "and", "cat"]) is False
    
    def test_tricky_boundary_cases(self):
        """Test tricky cases that have caused bugs before."""
        # Case where greedy approach would fail
        assert word_break("abab", ["ab", "aba", "b"]) is True
        
        # Case with overlapping possibilities - this one actually cannot be formed
        assert word_break("aaab", ["a", "aa", "aaa"]) is False  # Cannot end with 'b'
        
        # Case that looks possible but is actually possible
        assert word_break("aaaaaaa", ["aaaa", "aaa"]) is True  # 7 chars: aaaa + aaa
    
    def test_off_by_one_errors(self):
        """Test potential off-by-one errors in indexing."""
        # Test boundary indexing
        assert word_break("a", ["a"]) is True
        assert word_break("ab", ["a", "b"]) is True
        assert word_break("abc", ["a", "bc"]) is True
        assert word_break("abc", ["ab", "c"]) is True
        assert word_break("abc", ["abc"]) is True
    
    def test_empty_and_none_edge_cases(self):
        """Test various empty and None input combinations."""
        test_cases = [
            ("", [], False),
            ("", ["word"], False),
            ("word", [], False),
            (None, ["word"], False),
            ("word", None, False),
            (None, None, False),
        ]
        
        for string, word_dict, expected in test_cases:
            result = word_break(string, word_dict)
            assert result == expected, f"Failed for string='{string}', dict={word_dict}"


@pytest.mark.parametrize("test_string,word_dict,expected", [
    ("leetcode", ["leet", "code"], True),
    ("applepenapple", ["apple", "pen"], True),
    ("catsandog", ["cats", "dog", "sand", "and", "cat"], False),
    ("catsanddog", ["cats", "dog", "sand", "and", "cat"], True),
    ("a", ["a"], True),
    ("a", ["b"], False),
    ("ab", ["a", "b"], True),
    ("aaaa", ["a", "aa"], True),
    ("cars", ["car", "ca", "rs"], True),
    ("wordgoodgoodgoodword", ["word", "good", "best", "good"], True),
])
def test_word_break_parametrized_main_function(test_string, word_dict, expected):
    """Parametrized test for main word_break function."""
    assert word_break(test_string, word_dict) == expected

@pytest.mark.parametrize("func", [word_break_optimized, word_break_memoization])
@pytest.mark.parametrize("test_string,word_dict,expected", [
    ("leetcode", ["leet", "code"], True),
    ("applepenapple", ["apple", "pen"], True),
    ("catsandog", ["cats", "dog", "sand", "and", "cat"], False),
    ("catsanddog", ["cats", "dog", "sand", "and", "cat"], True),
    ("", [], True),  # Different behavior for empty string
    ("a", ["a"], True),
    ("a", ["b"], False),
    ("ab", ["a", "b"], True),
    ("aaaa", ["a", "aa"], True),
    ("cars", ["car", "ca", "rs"], True),
    ("wordgoodgoodgoodword", ["word", "good", "best", "good"], True),
])
def test_word_break_parametrized_optimized_functions(func, test_string, word_dict, expected):
    """Parametrized test for optimized implementations."""
    assert func(test_string, word_dict) == expected


if __name__ == "__main__":
    # Run the tests
    pytest.main([__file__, "-v", "--tb=short"])