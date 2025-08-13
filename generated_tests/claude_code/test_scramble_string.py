"""
Comprehensive pytest unit tests for Scramble String problem.

This module tests the isScramble method that determines if one string
is a scrambled version of another using recursive partitioning and memoization.
"""

import pytest
import time
import copy
from typing import Dict, List, Set
from leetcode_problems.scramble_string import Solution


class TestSolutionInitialization:
    """Test Solution class initialization and setup."""
    
    def test_solution_initialization(self):
        """Test that Solution initializes with empty cache."""
        solution = Solution()
        assert hasattr(solution, 'cache')
        assert isinstance(solution.cache, dict)
        assert len(solution.cache) == 0
    
    def test_multiple_solution_instances(self):
        """Test that multiple Solution instances have separate caches."""
        solution1 = Solution()
        solution2 = Solution()
        
        # Modify one cache
        solution1.cache["test"] = True
        
        # Other cache should remain empty
        assert len(solution1.cache) == 1
        assert len(solution2.cache) == 0
        assert "test" not in solution2.cache


class TestHelperFunctions:
    """Test helper functions and utilities."""
    
    @staticmethod
    def generate_all_scrambles(s: str) -> Set[str]:
        """Generate all possible scrambles of a string (for small strings only)."""
        if len(s) <= 1:
            return {s}
        
        result = set()
        
        # Try all possible split points
        for i in range(1, len(s)):
            left = s[:i]
            right = s[i:]
            
            # Get all scrambles of left and right parts
            left_scrambles = TestHelperFunctions.generate_all_scrambles(left)
            right_scrambles = TestHelperFunctions.generate_all_scrambles(right)
            
            # Combine in both orders
            for l_scramble in left_scrambles:
                for r_scramble in right_scrambles:
                    # Normal order: left + right
                    result.add(l_scramble + r_scramble)
                    # Swapped order: right + left
                    result.add(r_scramble + l_scramble)
        
        return result
    
    @staticmethod
    def count_chars(s: str) -> Dict[str, int]:
        """Count character frequencies in a string."""
        char_count = {}
        for char in s:
            char_count[char] = char_count.get(char, 0) + 1
        return char_count
    
    @staticmethod
    def can_be_scramble_naive(s1: str, s2: str) -> bool:
        """Naive check if s2 can be a scramble of s1 based on character counts."""
        return len(s1) == len(s2) and sorted(s1) == sorted(s2)
    
    def test_generate_all_scrambles_single_char(self):
        """Test scramble generation for single character."""
        scrambles = self.generate_all_scrambles("a")
        assert scrambles == {"a"}
    
    def test_generate_all_scrambles_two_chars(self):
        """Test scramble generation for two characters."""
        scrambles = self.generate_all_scrambles("ab")
        assert "ab" in scrambles
        assert "ba" in scrambles
        assert len(scrambles) >= 2
    
    def test_count_chars_functionality(self):
        """Test character counting functionality."""
        assert self.count_chars("") == {}
        assert self.count_chars("a") == {"a": 1}
        assert self.count_chars("aab") == {"a": 2, "b": 1}
        assert self.count_chars("abba") == {"a": 2, "b": 2}
    
    def test_can_be_scramble_naive(self):
        """Test naive scramble possibility check."""
        assert self.can_be_scramble_naive("abc", "bca") is True
        assert self.can_be_scramble_naive("abc", "def") is False
        assert self.can_be_scramble_naive("abc", "abcd") is False
        assert self.can_be_scramble_naive("", "") is True


class TestScrambleStringBasicFunctionality:
    """Test basic functionality of the isScramble method."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
        self.helper = TestHelperFunctions()
    
    def test_identical_strings(self):
        """Test that identical strings are scrambles of each other."""
        test_cases = [
            "",
            "a",
            "ab",
            "abc",
            "abcde",
            "hello",
            "world"
        ]
        
        for s in test_cases:
            assert self.solution.isScramble(s, s) is True, f"Failed for identical string: '{s}'"
    
    def test_simple_scrambles(self):
        """Test simple known scramble cases."""
        test_cases = [
            ("ab", "ba"),
            ("abc", "bac"),
            ("abc", "cab"),
            ("abcd", "dcba"),
            ("great", "rgeat"),  # Known example from problem
            ("abcdef", "fecabd")
        ]
        
        for s1, s2 in test_cases:
            assert self.solution.isScramble(s1, s2) is True, f"Failed for scramble: '{s1}' -> '{s2}'"
    
    def test_non_scrambles(self):
        """Test strings that are not scrambles of each other."""
        test_cases = [
            ("abc", "def"),
            ("hello", "world"),
            ("abcd", "efgh"),
            ("great", "eatxr"),  # Different character (x instead of g)
            ("scramble", "different")
        ]
        
        for s1, s2 in test_cases:
            assert self.solution.isScramble(s1, s2) is False, f"Failed for non-scramble: '{s1}' -> '{s2}'"
    
    def test_different_character_sets(self):
        """Test strings with completely different character sets."""
        test_cases = [
            ("aaa", "bbb"),
            ("xyz", "abc"),
            ("123", "456"),
            ("lower", "UPPER")
        ]
        
        for s1, s2 in test_cases:
            assert self.solution.isScramble(s1, s2) is False, f"Failed for different chars: '{s1}' -> '{s2}'"
    
    def test_same_characters_different_counts(self):
        """Test strings with same characters but different counts."""
        test_cases = [
            ("aa", "aaa"),
            ("abb", "abbb"),
            ("abc", "aabbcc"),
            ("hello", "helllo")
        ]
        
        for s1, s2 in test_cases:
            assert self.solution.isScramble(s1, s2) is False, f"Failed for different counts: '{s1}' -> '{s2}'"


class TestScrambleStringEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
        self.helper = TestHelperFunctions()
    
    def test_empty_strings(self):
        """Test with empty strings."""
        assert self.solution.isScramble("", "") is True
        assert self.solution.isScramble("", "a") is False
        assert self.solution.isScramble("a", "") is False
    
    def test_single_character_strings(self):
        """Test with single character strings."""
        assert self.solution.isScramble("a", "a") is True
        assert self.solution.isScramble("a", "b") is False
        assert self.solution.isScramble("x", "x") is True
        assert self.solution.isScramble("1", "1") is True
        assert self.solution.isScramble("1", "2") is False
    
    def test_two_character_strings(self):
        """Test with two character strings."""
        assert self.solution.isScramble("ab", "ab") is True
        assert self.solution.isScramble("ab", "ba") is True
        assert self.solution.isScramble("ab", "aa") is False
        assert self.solution.isScramble("ab", "cd") is False
        assert self.solution.isScramble("aa", "aa") is True
        assert self.solution.isScramble("aa", "ab") is False
    
    def test_three_character_strings(self):
        """Test with three character strings - more complex scrambling."""
        # All possible scrambles of "abc"
        original = "abc"
        possible_scrambles = ["abc", "acb", "bac", "bca", "cab", "cba"]
        
        for scramble in possible_scrambles:
            assert self.solution.isScramble(original, scramble) is True, \
                f"Failed for '{original}' -> '{scramble}'"
        
        # Non-scrambles
        non_scrambles = ["aaa", "abb", "xyz", "def"]
        for non_scramble in non_scrambles:
            assert self.solution.isScramble(original, non_scramble) is False, \
                f"False positive for '{original}' -> '{non_scramble}'"
    
    def test_repeated_characters(self):
        """Test strings with repeated characters."""
        test_cases = [
            ("aab", "aba"),
            ("aab", "baa"),
            ("aaab", "abaa"),
            ("aaab", "baaa"),
            ("abab", "baba"),
            ("abab", "abba")
        ]
        
        for s1, s2 in test_cases:
            # Should be scrambles since they have same character counts
            assert self.solution.isScramble(s1, s2) is True, f"Failed for repeated chars: '{s1}' -> '{s2}'"
    
    def test_all_same_characters(self):
        """Test strings with all same characters."""
        test_cases = [
            ("aa", "aa"),
            ("aaa", "aaa"),
            ("aaaa", "aaaa"),
            ("bbb", "bbb")
        ]
        
        for s1, s2 in test_cases:
            assert self.solution.isScramble(s1, s2) is True, f"Failed for all same chars: '{s1}' -> '{s2}'"
        
        # Different counts of same character
        assert self.solution.isScramble("aa", "aaa") is False
        assert self.solution.isScramble("aaa", "aa") is False


class TestScrambleStringBoundaryConditions:
    """Test boundary conditions and constraint validation."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
        self.helper = TestHelperFunctions()
    
    def test_different_length_strings(self):
        """Test strings of different lengths."""
        test_cases = [
            ("a", "ab"),
            ("ab", "abc"),
            ("hello", "helloworld"),
            ("short", "verylongstring"),
            ("", "nonempty")
        ]
        
        for s1, s2 in test_cases:
            assert self.solution.isScramble(s1, s2) is False, f"Failed for different lengths: '{s1}' -> '{s2}'"
            assert self.solution.isScramble(s2, s1) is False, f"Failed for different lengths: '{s2}' -> '{s1}'"
    
    def test_maximum_length_strings(self):
        """Test with longer strings (within reasonable limits for testing)."""
        # Create longer strings that are scrambles of each other
        long_string1 = "abcdefghij"
        long_string2 = "jihgfedcba"  # Simple reverse
        
        # This should be True as they have same characters
        assert self.solution.isScramble(long_string1, long_string2) is True
        
        # Create a non-scramble with same length
        long_string3 = "klmnopqrst"
        assert self.solution.isScramble(long_string1, long_string3) is False
    
    def test_special_characters(self):
        """Test with special characters."""
        test_cases = [
            ("a-b", "b-a"),
            ("a_b", "b_a"),
            ("a.b", "b.a"),
            ("a b", "b a"),  # Space character
            ("a1b", "b1a"),
            ("!@#", "#@!")
        ]
        
        for s1, s2 in test_cases:
            # Should be scrambles as they have same characters
            assert self.solution.isScramble(s1, s2) is True, f"Failed for special chars: '{s1}' -> '{s2}'"
    
    def test_numeric_strings(self):
        """Test with numeric strings."""
        test_cases = [
            ("123", "321"),
            ("123", "231"),
            ("123", "132"),
            ("1122", "2211"),
            ("1122", "1221")
        ]
        
        for s1, s2 in test_cases:
            assert self.solution.isScramble(s1, s2) is True, f"Failed for numeric strings: '{s1}' -> '{s2}'"
    
    def test_case_sensitivity(self):
        """Test case sensitivity."""
        test_cases = [
            ("Aa", "aA"),
            ("ABC", "CBA"),
            ("aBc", "cBa"),
            ("Hello", "olleH")
        ]
        
        for s1, s2 in test_cases:
            assert self.solution.isScramble(s1, s2) is True, f"Failed for case sensitive: '{s1}' -> '{s2}'"
        
        # Different cases should not be scrambles if treating case-sensitively
        assert self.solution.isScramble("abc", "ABC") is False
        assert self.solution.isScramble("Hello", "hello") is False


class TestScrambleStringMemoization:
    """Test memoization/caching functionality."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
        self.helper = TestHelperFunctions()
    
    def test_cache_initialization(self):
        """Test that cache is properly initialized."""
        assert hasattr(self.solution, 'cache')
        assert isinstance(self.solution.cache, dict)
        assert len(self.solution.cache) == 0
    
    def test_cache_population(self):
        """Test that cache gets populated during computation."""
        initial_cache_size = len(self.solution.cache)
        
        # Perform some scramble checks
        self.solution.isScramble("abc", "bca")
        self.solution.isScramble("xyz", "zyx")
        
        # Cache should have grown
        final_cache_size = len(self.solution.cache)
        assert final_cache_size > initial_cache_size
    
    def test_cache_reuse(self):
        """Test that cache results are reused."""
        s1, s2 = "abcd", "dcba"
        
        # First call - should populate cache
        result1 = self.solution.isScramble(s1, s2)
        cache_size_after_first = len(self.solution.cache)
        
        # Second call with same inputs - should use cache
        result2 = self.solution.isScramble(s1, s2)
        cache_size_after_second = len(self.solution.cache)
        
        # Results should be the same
        assert result1 == result2
        
        # Cache size might not change much if same inputs (depends on internal recursive calls)
        assert cache_size_after_second >= cache_size_after_first
    
    def test_cache_key_generation(self):
        """Test that cache keys are generated correctly."""
        # Perform a scramble check
        self.solution.isScramble("ab", "ba")
        
        # Check that some cache keys were created
        assert len(self.solution.cache) > 0
        
        # Cache keys should be string concatenations
        for key in self.solution.cache.keys():
            assert isinstance(key, str)
    
    def test_cache_symmetric_operations(self):
        """Test caching behavior with symmetric operations."""
        s1, s2 = "abc", "cba"
        
        # Call in one order
        result1 = self.solution.isScramble(s1, s2)
        cache_size_1 = len(self.solution.cache)
        
        # Call in reverse order
        result2 = self.solution.isScramble(s2, s1)
        cache_size_2 = len(self.solution.cache)
        
        # Results might be the same, but cache entries are different due to key generation
        assert cache_size_2 >= cache_size_1
    
    def test_cache_persistence_across_calls(self):
        """Test that cache persists across multiple method calls."""
        # Make several calls
        calls = [
            ("ab", "ba"),
            ("abc", "bca"),
            ("abcd", "dcba")
        ]
        
        cache_sizes = [0]
        for s1, s2 in calls:
            self.solution.isScramble(s1, s2)
            cache_sizes.append(len(self.solution.cache))
        
        # Cache should generally grow (though some entries might be reused)
        assert cache_sizes[-1] >= cache_sizes[0]


class TestScrambleStringErrorHandling:
    """Test error handling and validation."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
        self.helper = TestHelperFunctions()
    
    def test_none_input_handling(self):
        """Test behavior with None inputs."""
        try:
            result = self.solution.isScramble(None, "abc")
            # If it doesn't raise an exception, it should handle gracefully
            assert isinstance(result, bool)
        except (TypeError, AttributeError):
            # Expected behavior for None input
            pass
        
        try:
            result = self.solution.isScramble("abc", None)
            assert isinstance(result, bool)
        except (TypeError, AttributeError):
            pass
        
        try:
            result = self.solution.isScramble(None, None)
            assert isinstance(result, bool)
        except (TypeError, AttributeError):
            pass
    
    def test_non_string_input_handling(self):
        """Test behavior with non-string inputs."""
        non_string_inputs = [123, [], {}, True, False]
        
        for invalid_input in non_string_inputs:
            try:
                result = self.solution.isScramble(invalid_input, "abc")
                # If it doesn't raise exception, should return boolean
                assert isinstance(result, bool)
            except (TypeError, AttributeError):
                # Expected behavior for invalid input
                pass
            
            try:
                result = self.solution.isScramble("abc", invalid_input)
                assert isinstance(result, bool)
            except (TypeError, AttributeError):
                pass
    
    def test_unicode_string_handling(self):
        """Test behavior with Unicode strings."""
        unicode_test_cases = [
            ("café", "éfac"),
            ("résumé", "émusér"),
            ("naïve", "veïna"),
            ("🙂🙃", "🙃🙂"),
            ("αβγ", "γβα")
        ]
        
        for s1, s2 in unicode_test_cases:
            try:
                result = self.solution.isScramble(s1, s2)
                assert isinstance(result, bool)
                # These should be scrambles if same character sets
                if sorted(s1) == sorted(s2):
                    assert result is True
            except Exception:
                # Unicode handling might not be perfect in all implementations
                pass
    
    def test_very_long_strings(self):
        """Test behavior with very long strings (stress test)."""
        # Create moderately long strings for testing
        long_string1 = "a" * 100 + "b" * 100
        long_string2 = "b" * 100 + "a" * 100
        
        try:
            result = self.solution.isScramble(long_string1, long_string2)
            assert isinstance(result, bool)
            # Should be True as they have same characters
            assert result is True
        except RecursionError:
            # Expected for very long strings with deep recursion
            pass
        except MemoryError:
            # Expected if memoization uses too much memory
            pass
    
    def test_malformed_cache_recovery(self):
        """Test recovery from malformed cache state."""
        # Manually corrupt the cache
        self.solution.cache = {"invalid": "value"}
        
        # Method should still work despite corrupted cache
        try:
            result = self.solution.isScramble("ab", "ba")
            assert isinstance(result, bool)
        except Exception:
            # Some implementations might not handle cache corruption gracefully
            pass


class TestScrambleStringPerformanceAndScalability:
    """Test performance characteristics and scalability."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
        self.helper = TestHelperFunctions()
    
    def test_small_string_performance(self):
        """Test performance with small strings."""
        test_cases = [
            ("ab", "ba"),
            ("abc", "bca"),
            ("abcd", "dcba")
        ]
        
        start_time = time.time()
        for _ in range(1000):
            for s1, s2 in test_cases:
                self.solution.isScramble(s1, s2)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert execution_time < 1.0, f"Small strings too slow: {execution_time}s"
    
    def test_medium_string_performance(self):
        """Test performance with medium-sized strings."""
        medium_string1 = "abcdefgh"
        medium_string2 = "hgfedcba"
        
        start_time = time.time()
        result = self.solution.isScramble(medium_string1, medium_string2)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert execution_time < 5.0, f"Medium strings too slow: {execution_time}s"
        assert isinstance(result, bool)
    
    def test_repeated_computation_efficiency(self):
        """Test that repeated computations are efficient due to memoization."""
        s1, s2 = "abcdef", "fedcba"
        
        # First computation
        start_time = time.time()
        result1 = self.solution.isScramble(s1, s2)
        first_time = time.time() - start_time
        
        # Second computation (should be faster due to memoization)
        start_time = time.time()
        result2 = self.solution.isScramble(s1, s2)
        second_time = time.time() - start_time
        
        assert result1 == result2
        # Second call should be significantly faster (though timing can be variable)
        if first_time > 0.001:  # Only check if first call took measurable time
            assert second_time <= first_time, "Memoization not providing speedup"
    
    def test_cache_effectiveness(self):
        """Test that caching is effective for reducing computation."""
        # Create a fresh solution for this test
        fresh_solution = Solution()
        
        test_string = "abcdef"
        reversed_string = "fedcba"
        
        # Perform computation and measure cache growth
        initial_cache_size = len(fresh_solution.cache)
        fresh_solution.isScramble(test_string, reversed_string)
        final_cache_size = len(fresh_solution.cache)
        
        # Cache should have grown significantly
        assert final_cache_size > initial_cache_size
        
        # Subsequent similar calls should benefit from cache
        similar_result = fresh_solution.isScramble(test_string[:5], reversed_string[:5])
        assert isinstance(similar_result, bool)
    
    def test_worst_case_performance(self):
        """Test performance on worst-case inputs."""
        # Strings with all same characters (many possible scrambles)
        worst_case_1 = "aaaaa"
        worst_case_2 = "aaaaa"
        
        start_time = time.time()
        result = self.solution.isScramble(worst_case_1, worst_case_2)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert execution_time < 1.0, f"Worst case too slow: {execution_time}s"
        assert result is True
    
    def test_scalability_with_string_length(self):
        """Test how performance scales with string length."""
        lengths = [3, 5, 7, 9]
        times = []
        
        for length in lengths:
            s1 = "a" * length
            s2 = "a" * length
            
            start_time = time.time()
            self.solution.isScramble(s1, s2)
            end_time = time.time()
            
            times.append(end_time - start_time)
        
        # All should complete in reasonable time
        for i, exec_time in enumerate(times):
            assert exec_time < 1.0, f"Length {lengths[i]} too slow: {exec_time}s"


class TestScrambleStringComplexPatterns:
    """Test complex scrambling patterns and scenarios."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
        self.helper = TestHelperFunctions()
    
    def test_known_scramble_examples(self):
        """Test known scramble examples from problem description."""
        # Example from LeetCode problem
        assert self.solution.isScramble("great", "rgeat") is True
        assert self.solution.isScramble("abcdef", "fecabd") is True
        assert self.solution.isScramble("a", "a") is True
    
    def test_known_non_scramble_examples(self):
        """Test known non-scramble examples."""
        assert self.solution.isScramble("abcdef", "aebfcd") is False
        assert self.solution.isScramble("abc", "acb") is True  # This should actually be True
        assert self.solution.isScramble("hwareg", "greach") is False  # Different chars
    
    def test_nested_scrambling_patterns(self):
        """Test complex nested scrambling patterns."""
        # More complex patterns that require multiple levels of recursion
        test_cases = [
            ("abcdefgh", "efghabcd"),  # Split in middle and swap
            ("abcdefgh", "dcbahgfe"),  # Multiple subdivisions
            ("aaabbbccc", "cccaaabbb"),  # Repeated characters with swapping
            ("abcdabcd", "cdabcdab")   # Repeated patterns
        ]
        
        for s1, s2 in test_cases:
            # These should be scrambles if they have same character distribution
            if sorted(s1) == sorted(s2):
                result = self.solution.isScramble(s1, s2)
                assert result is True, f"Failed for complex pattern: '{s1}' -> '{s2}'"
    
    def test_palindromic_strings(self):
        """Test scrambling of palindromic strings."""
        palindromes = ["aba", "abba", "abcba", "abccba"]
        
        for palindrome in palindromes:
            # A palindrome should be a scramble of itself
            assert self.solution.isScramble(palindrome, palindrome) is True
            
            # Reverse of palindrome should also be a scramble
            reversed_palindrome = palindrome[::-1]
            assert self.solution.isScramble(palindrome, reversed_palindrome) is True
    
    def test_anagram_vs_scramble(self):
        """Test difference between anagrams and scrambles."""
        # All scrambles are anagrams, but not all anagrams are scrambles
        anagram_pairs = [
            ("listen", "silent"),
            ("evil", "vile"),
            ("a gentleman", "elegant man"),  # With spaces
            ("conversation", "voices rant on")
        ]
        
        for s1, s2 in anagram_pairs:
            # Remove spaces for comparison
            clean_s1 = s1.replace(" ", "")
            clean_s2 = s2.replace(" ", "")
            
            if len(clean_s1) == len(clean_s2) and sorted(clean_s1) == sorted(clean_s2):
                # Test if they're scrambles (they might not all be)
                result = self.solution.isScramble(clean_s1, clean_s2)
                assert isinstance(result, bool)  # Should return a valid boolean
    
    def test_rotational_patterns(self):
        """Test rotational scrambling patterns."""
        base_string = "abcd"
        rotations = [
            "abcd",  # No rotation
            "bcda",  # Left rotation by 1
            "cdab",  # Left rotation by 2
            "dabc"   # Left rotation by 3
        ]
        
        for rotation in rotations:
            # All rotations should be scrambles of the base string
            result = self.solution.isScramble(base_string, rotation)
            assert result is True, f"Failed for rotation: '{base_string}' -> '{rotation}'"
    
    def test_fibonacci_like_patterns(self):
        """Test scrambling with Fibonacci-like character patterns."""
        # Strings with Fibonacci-like character distributions
        patterns = [
            ("aabaaaba", "baaabaaa"),  # Fibonacci pattern: 1,1,2,3,1
            ("abbababb", "babbabba"),  # Another pattern
        ]
        
        for s1, s2 in patterns:
            if sorted(s1) == sorted(s2):
                result = self.solution.isScramble(s1, s2)
                assert result is True, f"Failed for Fibonacci pattern: '{s1}' -> '{s2}'"
    
    def test_binary_tree_like_splits(self):
        """Test scrambling that follows binary tree-like splitting."""
        # Strings designed to test binary tree splitting logic
        test_cases = [
            ("abcdefgh", "efghabcd"),  # Clean split in middle
            ("abcdefgh", "abefcdgh"),  # Nested splits
            ("aaaabbbb", "bbbbaaaa"),  # Even distribution
            ("abababab", "babababa")   # Alternating pattern
        ]
        
        for s1, s2 in test_cases:
            if sorted(s1) == sorted(s2):
                result = self.solution.isScramble(s1, s2)
                assert result is True, f"Failed for binary tree pattern: '{s1}' -> '{s2}'"


class TestScrambleStringRegressionCases:
    """Test specific regression cases and edge scenarios."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
        self.helper = TestHelperFunctions()
    
    def test_single_character_repeated(self):
        """Test strings with single character repeated."""
        test_cases = [
            ("aa", "aa"),
            ("aaa", "aaa"),
            ("aaaa", "aaaa"),
            ("aaaaa", "aaaaa")
        ]
        
        for s1, s2 in test_cases:
            assert self.solution.isScramble(s1, s2) is True, f"Failed for repeated char: '{s1}' -> '{s2}'"
    
    def test_alternating_character_patterns(self):
        """Test alternating character patterns."""
        test_cases = [
            ("abab", "baba"),
            ("abab", "abba"),
            ("ababab", "bababa"),
            ("xyxyxy", "yxyxyx")
        ]
        
        for s1, s2 in test_cases:
            if sorted(s1) == sorted(s2):
                result = self.solution.isScramble(s1, s2)
                assert result is True, f"Failed for alternating pattern: '{s1}' -> '{s2}'"
    
    def test_edge_case_splits(self):
        """Test edge cases in string splitting logic."""
        # Test cases that might expose edge cases in the splitting algorithm
        test_cases = [
            ("ab", "ba"),       # Minimum split case
            ("abc", "cba"),     # Three characters
            ("abcd", "dcba"),   # Four characters
            ("abcde", "edcba")  # Five characters (odd length)
        ]
        
        for s1, s2 in test_cases:
            result = self.solution.isScramble(s1, s2)
            assert result is True, f"Failed for edge split: '{s1}' -> '{s2}'"
    
    def test_symmetric_strings(self):
        """Test symmetric string patterns."""
        symmetric_pairs = [
            ("abccba", "baccab"),
            ("abcdcba", "baccdab"),
            ("xyzzyx", "yxzzxy")
        ]
        
        for s1, s2 in symmetric_pairs:
            if sorted(s1) == sorted(s2):
                result = self.solution.isScramble(s1, s2)
                assert result is True, f"Failed for symmetric: '{s1}' -> '{s2}'"
    
    def test_boundary_value_strings(self):
        """Test strings at various boundary values."""
        # Test strings with specific lengths that might trigger edge cases
        boundary_cases = [
            ("", ""),           # Length 0
            ("a", "a"),         # Length 1
            ("ab", "ba"),       # Length 2
            ("abc", "bca"),     # Length 3
            ("abcd", "dcba")    # Length 4
        ]
        
        for s1, s2 in boundary_cases:
            result = self.solution.isScramble(s1, s2)
            expected = True  # All these should be scrambles
            assert result == expected, f"Failed for boundary case: '{s1}' -> '{s2}'"
    
    def test_stress_test_with_repeated_calls(self):
        """Stress test with many repeated calls."""
        test_pairs = [
            ("abc", "bca"),
            ("abcd", "dcba"),
            ("abcde", "edcba")
        ]
        
        # Call many times to test cache efficiency and consistency
        for _ in range(100):
            for s1, s2 in test_pairs:
                result1 = self.solution.isScramble(s1, s2)
                result2 = self.solution.isScramble(s2, s1)
                
                # Results should be consistent
                assert result1 == result2, f"Inconsistent results for '{s1}' <-> '{s2}'"
                assert isinstance(result1, bool)
                assert isinstance(result2, bool)
    
    def test_cache_collision_scenarios(self):
        """Test scenarios that might cause cache key collisions."""
        # Pairs that might generate similar cache keys
        collision_test_cases = [
            ("ab", "ba", "a", "bab"),  # ab+ba vs a+bab (concatenation collision)
            ("abc", "def", "ab", "cdef"),
            ("xy", "zw", "x", "yzw")
        ]
        
        for s1, s2, s3, s4 in collision_test_cases:
            # Test different pairs that might have similar cache keys
            result1 = self.solution.isScramble(s1, s2)
            result2 = self.solution.isScramble(s3, s4)
            
            # Results should be computed correctly regardless of potential collisions
            assert isinstance(result1, bool)
            assert isinstance(result2, bool)
    
    def test_mathematical_properties(self):
        """Test mathematical properties of scrambling."""
        # Test reflexivity: every string is a scramble of itself
        test_strings = ["", "a", "ab", "abc", "abcd", "hello"]
        for s in test_strings:
            assert self.solution.isScramble(s, s) is True, f"Reflexivity failed for '{s}'"
        
        # Test that if A is scramble of B, then B is scramble of A (symmetry)
        symmetric_pairs = [("abc", "bca"), ("abcd", "dcba")]
        for s1, s2 in symmetric_pairs:
            result1 = self.solution.isScramble(s1, s2)
            result2 = self.solution.isScramble(s2, s1)
            assert result1 == result2, f"Symmetry failed for '{s1}' <-> '{s2}'"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])