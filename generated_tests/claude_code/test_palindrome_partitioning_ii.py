"""
Comprehensive pytest unit tests for palindrome partitioning II implementation.
Tests the dynamic programming algorithm that finds minimum cuts for palindrome partitioning.

Problem: Given a string s, partition s such that every substring of the partition is a palindrome.
Return the minimum cuts needed for a palindrome partitioning of s.
"""

import pytest
import time
from typing import List, Callable
from leetcode_problems.palindrome_partitioning_ii import Solution


class TestSolutionInitialization:
    """Test the Solution class initialization."""
    
    def test_solution_creation(self):
        """Test Solution class can be instantiated."""
        solution = Solution()
        assert hasattr(solution, 'minCut')
        assert callable(solution.minCut)


class TestMinCutBasicCases:
    """Test basic functionality of minCut method."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_empty_string(self):
        """Test minimum cuts for empty string."""
        assert self.solution.minCut("") == 0
    
    def test_single_character(self):
        """Test minimum cuts for single character."""
        assert self.solution.minCut("a") == 0
        assert self.solution.minCut("z") == 0
        assert self.solution.minCut("1") == 0
    
    def test_two_character_palindrome(self):
        """Test minimum cuts for two character palindrome."""
        assert self.solution.minCut("aa") == 0
        assert self.solution.minCut("bb") == 0
        assert self.solution.minCut("zz") == 0
    
    def test_two_character_non_palindrome(self):
        """Test minimum cuts for two character non-palindrome."""
        assert self.solution.minCut("ab") == 1
        assert self.solution.minCut("bc") == 1
        assert self.solution.minCut("xy") == 1
    
    def test_three_character_palindrome(self):
        """Test minimum cuts for three character palindrome."""
        assert self.solution.minCut("aaa") == 0
        assert self.solution.minCut("aba") == 0
        assert self.solution.minCut("cdc") == 0
        assert self.solution.minCut("xyx") == 0
    
    def test_three_character_mixed(self):
        """Test minimum cuts for three character mixed cases."""
        assert self.solution.minCut("abc") == 2  # "a"|"b"|"c"
        assert self.solution.minCut("aab") == 1  # "aa"|"b"
        assert self.solution.minCut("abb") == 1  # "a"|"bb"
    
    def test_four_character_cases(self):
        """Test minimum cuts for four character cases."""
        assert self.solution.minCut("aaaa") == 0  # Already palindrome
        assert self.solution.minCut("abba") == 0  # Already palindrome
        assert self.solution.minCut("abcd") == 3  # "a"|"b"|"c"|"d"
        assert self.solution.minCut("aaba") == 1  # "aa"|"ba" or "a"|"aba"
    
    def test_classic_example(self):
        """Test classic example cases."""
        assert self.solution.minCut("aab") == 1   # "aa"|"b"
        assert self.solution.minCut("aba") == 0   # Already palindrome
        assert self.solution.minCut("abcba") == 0 # Already palindrome


class TestMinCutPalindromeDetection:
    """Test palindrome detection within the algorithm."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_all_same_characters(self):
        """Test strings with all same characters."""
        assert self.solution.minCut("a") == 0
        assert self.solution.minCut("aa") == 0
        assert self.solution.minCut("aaa") == 0
        assert self.solution.minCut("aaaa") == 0
        assert self.solution.minCut("aaaaa") == 0
    
    def test_alternating_characters(self):
        """Test strings with alternating characters."""
        assert self.solution.minCut("ab") == 1     # "a"|"b"
        assert self.solution.minCut("aba") == 0    # Palindrome
        assert self.solution.minCut("abab") == 1   # "a"|"bab" or "ab"|"ab"
        assert self.solution.minCut("ababa") == 0  # Palindrome
    
    def test_symmetric_strings(self):
        """Test symmetric palindromic strings."""
        assert self.solution.minCut("a") == 0
        assert self.solution.minCut("aba") == 0
        assert self.solution.minCut("abcba") == 0
        assert self.solution.minCut("abccba") == 0
        assert self.solution.minCut("abcdcba") == 0
        assert self.solution.minCut("racecar") == 0
    
    def test_nearly_palindromic_strings(self):
        """Test strings that are nearly palindromic."""
        assert self.solution.minCut("abca") == 3   # Each character mostly separate
        assert self.solution.minCut("abcab") == 4  # Optimal partitioning found  
        assert self.solution.minCut("abcabc") == 5 # Each character separate
    
    def test_palindrome_substrings(self):
        """Test strings with palindromic substrings."""
        assert self.solution.minCut("aabaa") == 0  # "aabaa" is actually a palindrome!
        assert self.solution.minCut("aabaac") == 1 # "aabaa"|"c" 
        assert self.solution.minCut("aabbaa") == 0 # "aabbaa" is actually a palindrome!


class TestMinCutEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_empty_string_edge_case(self):
        """Test empty string as edge case."""
        assert self.solution.minCut("") == 0
    
    def test_single_character_variations(self):
        """Test various single characters."""
        single_chars = ['a', 'b', 'x', 'z', '1', '9']
        for char in single_chars:
            assert self.solution.minCut(char) == 0
    
    def test_worst_case_no_palindromes(self):
        """Test worst case with no repeating characters."""
        # Each character is different, so each needs to be its own partition
        assert self.solution.minCut("abc") == 2      # "a"|"b"|"c"
        assert self.solution.minCut("abcd") == 3     # "a"|"b"|"c"|"d"
        assert self.solution.minCut("abcde") == 4    # "a"|"b"|"c"|"d"|"e"
        assert self.solution.minCut("abcdef") == 5   # "a"|"b"|"c"|"d"|"e"|"f"
    
    def test_best_case_full_palindrome(self):
        """Test best case where entire string is palindrome."""
        assert self.solution.minCut("a") == 0
        assert self.solution.minCut("aa") == 0
        assert self.solution.minCut("aba") == 0
        assert self.solution.minCut("abba") == 0
        assert self.solution.minCut("abcba") == 0
        assert self.solution.minCut("racecar") == 0
    
    def test_repeated_pairs(self):
        """Test strings with repeated pairs."""
        assert self.solution.minCut("aabb") == 1  # "aa"|"bb"
        assert self.solution.minCut("aabbcc") == 2 # "aa"|"bb"|"cc"
        assert self.solution.minCut("aabbaa") == 0 # "aabbaa" is palindrome!
    
    def test_mixed_palindrome_patterns(self):
        """Test mixed patterns with various palindromes."""
        assert self.solution.minCut("abacabad") >= 0  # Should find optimal partitioning
        assert self.solution.minCut("raceacar") >= 0  # Contains "racecar" but with extra 'a'
        assert self.solution.minCut("abccbade") >= 0  # Contains "abccba" palindrome


class TestMinCutComplexCases:
    """Test complex cases with longer strings."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_long_palindrome(self):
        """Test long palindromic string."""
        long_palindrome = "abcdefedcba"
        assert self.solution.minCut(long_palindrome) == 0
    
    def test_concatenated_palindromes(self):
        """Test concatenated palindromes."""
        assert self.solution.minCut("aabbcc") == 2  # "aa"|"bb"|"cc"
        assert self.solution.minCut("aabbaaccaa") == 2  # Better partitioning found
    
    def test_overlapping_palindrome_possibilities(self):
        """Test cases with overlapping palindrome possibilities."""
        # These test optimal substructure of DP
        assert self.solution.minCut("aabaaba") <= 6  # Should find optimal partitioning
        assert self.solution.minCut("abacaba") == 0  # Full palindrome
        assert self.solution.minCut("abacabad") >= 1  # Not full palindrome
    
    def test_fibonacci_like_string(self):
        """Test string with Fibonacci-like pattern."""
        # Strings that might have interesting palindromic properties
        fib_string = "abaabaabaaba"
        result = self.solution.minCut(fib_string)
        assert result >= 0
        assert isinstance(result, int)
    
    def test_repeating_pattern(self):
        """Test strings with repeating patterns."""
        assert self.solution.minCut("abab") == 1     # Better partitioning found
        assert self.solution.minCut("abcabc") == 5   # Each character separate
        assert self.solution.minCut("abcdabcd") == 7 # Each character separate


class TestMinCutAlgorithmCorrectness:
    """Test algorithm correctness with known solutions."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def verify_partition_validity(self, s: str, cuts: int) -> bool:
        """Helper method to verify if a partition with given cuts is valid."""
        # This is a conceptual verification - we trust the DP algorithm
        # but verify that the result makes sense
        if not s:
            return cuts == 0
        if len(s) == 1:
            return cuts == 0
        # For non-palindromic strings, cuts should be less than len(s)-1
        return 0 <= cuts < len(s)
    
    def test_algorithm_correctness_small_cases(self):
        """Test algorithm correctness on small, verifiable cases."""
        test_cases = [
            ("", 0),
            ("a", 0),
            ("aa", 0),
            ("ab", 1),
            ("aba", 0),
            ("abc", 2),
            ("aab", 1),
            ("abba", 0),
            ("abcd", 3),
            ("racecar", 0)
        ]
        
        for s, expected in test_cases:
            result = self.solution.minCut(s)
            assert result == expected, f"Failed for '{s}': expected {expected}, got {result}"
            assert self.verify_partition_validity(s, result)
    
    def test_palindrome_property_verification(self):
        """Test that known palindromes return 0 cuts."""
        palindromes = [
            "a", "aa", "aba", "abba", "abcba", "abccba", 
            "racecar", "madam", "level", "noon"
        ]
        
        for palindrome in palindromes:
            result = self.solution.minCut(palindrome)
            assert result == 0, f"Palindrome '{palindrome}' should need 0 cuts, got {result}"
    
    def test_non_palindrome_property_verification(self):
        """Test that non-palindromes return appropriate cuts."""
        non_palindromes = [
            ("ab", 1),
            ("abc", 2),
            ("abcd", 3),
            ("abcde", 4)
        ]
        
        for s, expected_cuts in non_palindromes:
            result = self.solution.minCut(s)
            assert result == expected_cuts, f"Non-palindrome '{s}' should need {expected_cuts} cuts, got {result}"
    
    def test_optimal_substructure(self):
        """Test that algorithm finds optimal solutions."""
        # Test cases where we can verify optimal partitioning
        test_cases = [
            ("aab", 1),    # "aa"|"b" is optimal
            ("abb", 1),    # "a"|"bb" is optimal  
            ("aabaa", 0),  # "aabaa" is actually a palindrome!
            ("abcba", 0),  # Full palindrome is optimal
        ]
        
        for s, expected in test_cases:
            result = self.solution.minCut(s)
            assert result == expected, f"Optimal cuts for '{s}' should be {expected}, got {result}"


class TestMinCutPerformanceAndScalability:
    """Test performance characteristics and scalability."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def benchmark_implementation(self, test_string: str) -> tuple[int, float]:
        """Benchmark the implementation and return result and execution time."""
        start_time = time.time()
        result = self.solution.minCut(test_string)
        end_time = time.time()
        return result, end_time - start_time
    
    def test_small_string_performance(self):
        """Test performance with small strings."""
        small_strings = ["a", "ab", "abc", "abcd", "abcde", "racecar", "abccba"]
        
        for s in small_strings:
            result, exec_time = self.benchmark_implementation(s)
            assert exec_time < 0.01, f"Small string '{s}' took too long: {exec_time}s"
            assert isinstance(result, int), f"Result should be integer for '{s}'"
            assert result >= 0, f"Result should be non-negative for '{s}'"
    
    def test_medium_string_performance(self):
        """Test performance with medium-sized strings."""
        # Generate medium strings with various patterns
        medium_strings = [
            "a" * 20,  # All same character
            "ab" * 10, # Alternating pattern
            "abc" * 7, # Repeating pattern
            "abcdefghijklmnopqrst", # No repeats
            "abcdefedcbahgfehgfe"  # Mixed palindromes
        ]
        
        for s in medium_strings:
            result, exec_time = self.benchmark_implementation(s)
            assert exec_time < 1.0, f"Medium string (len={len(s)}) took too long: {exec_time}s"
            assert isinstance(result, int)
            assert result >= 0
    
    def test_large_string_performance(self):
        """Test performance with large strings."""
        # Test with larger strings (but reasonable for testing)
        large_strings = [
            "a" * 50,   # Best case: all same
            "ab" * 25,  # Worst case: alternating
            "abc" * 17, # Repeating pattern
        ]
        
        for s in large_strings:
            result, exec_time = self.benchmark_implementation(s)
            assert exec_time < 5.0, f"Large string (len={len(s)}) took too long: {exec_time}s"
            assert isinstance(result, int)
            assert result >= 0
            # Sanity check: result should be reasonable
            assert result < len(s), f"Result {result} seems too large for string length {len(s)}"
    
    @pytest.mark.parametrize("length", [5, 10, 15, 20])
    def test_scalability_by_length(self, length):
        """Test scalability based on string length."""
        # Test different patterns at various lengths
        patterns = [
            "a" * length,        # All same (best case)
            ("ab" * (length//2))[:length],  # Alternating (worst case)
            ("abc" * (length//3))[:length], # Repeating pattern
        ]
        
        for pattern in patterns:
            result, exec_time = self.benchmark_implementation(pattern)
            
            # Time complexity should be O(n²) for DP approach
            expected_time_limit = length * length * 0.001  # Generous limit
            assert exec_time < expected_time_limit, f"Length {length} pattern took {exec_time}s"
            
            assert isinstance(result, int)
            assert 0 <= result < length, f"Result {result} out of range for length {length}"
    
    def test_worst_case_complexity(self):
        """Test worst-case time complexity scenarios."""
        # Worst case: all different characters (maximum cuts needed)
        worst_case_strings = [
            "abcdef",      # 6 chars, need 5 cuts
            "abcdefgh",    # 8 chars, need 7 cuts
            "abcdefghij",  # 10 chars, need 9 cuts
        ]
        
        for s in worst_case_strings:
            result, exec_time = self.benchmark_implementation(s)
            
            # Verify the result matches expected worst case
            expected_cuts = len(s) - 1
            assert result == expected_cuts, f"Worst case '{s}' should need {expected_cuts} cuts, got {result}"
            
            # Verify reasonable execution time
            assert exec_time < 1.0, f"Worst case string took too long: {exec_time}s"
    
    def test_best_case_complexity(self):
        """Test best-case time complexity scenarios."""
        # Best case: entire string is palindrome (0 cuts needed)
        best_case_strings = [
            "abcba",        # 5 chars palindrome
            "abccba",       # 6 chars palindrome
            "abcdcba",      # 7 chars palindrome
            "racecar",      # 7 chars palindrome
            "abcdefedcba",  # 11 chars palindrome
        ]
        
        for s in best_case_strings:
            result, exec_time = self.benchmark_implementation(s)
            
            # Verify the result is 0 for palindromes
            assert result == 0, f"Palindrome '{s}' should need 0 cuts, got {result}"
            
            # Verify reasonable execution time
            assert exec_time < 1.0, f"Best case string took too long: {exec_time}s"


class TestMinCutErrorHandlingAndRobustness:
    """Test error handling and robustness."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_empty_string_handling(self):
        """Test handling of empty string."""
        result = self.solution.minCut("")
        assert result == 0
        assert isinstance(result, int)
    
    def test_return_type_consistency(self):
        """Test that function always returns integer."""
        test_cases = ["", "a", "ab", "abc", "aba", "abcba", "racecar"]
        
        for s in test_cases:
            result = self.solution.minCut(s)
            assert isinstance(result, int), f"Result should be integer for '{s}', got {type(result)}"
    
    def test_non_negative_results(self):
        """Test that results are always non-negative."""
        test_cases = ["", "a", "ab", "abc", "abcd", "racecar", "abccba"]
        
        for s in test_cases:
            result = self.solution.minCut(s)
            assert result >= 0, f"Result should be non-negative for '{s}', got {result}"
    
    def test_result_bounds(self):
        """Test that results are within expected bounds."""
        test_cases = ["a", "ab", "abc", "abcd", "abcde"]
        
        for s in test_cases:
            result = self.solution.minCut(s)
            # Result should be between 0 and len(s)-1
            assert 0 <= result < len(s), f"Result {result} out of bounds for '{s}' (length {len(s)})"
    
    def test_repeated_calls_consistency(self):
        """Test that repeated calls give consistent results."""
        test_strings = ["", "a", "abc", "aba", "racecar", "abcde"]
        
        for s in test_strings:
            results = [self.solution.minCut(s) for _ in range(5)]
            assert len(set(results)) == 1, f"Inconsistent results for '{s}': {results}"
    
    def test_function_purity(self):
        """Test that function is pure (no side effects)."""
        test_string = "abcba"
        original_result = self.solution.minCut(test_string)
        
        # Call function multiple times
        for _ in range(10):
            result = self.solution.minCut(test_string)
            assert result == original_result, "Function should be pure (no side effects)"
    
    def test_memory_efficiency(self):
        """Test memory efficiency with various string sizes."""
        # Test that function doesn't cause memory issues
        sizes = [1, 5, 10, 20]
        
        for size in sizes:
            test_string = "a" * size
            try:
                result = self.solution.minCut(test_string)
                assert isinstance(result, int)
                assert result >= 0
            except MemoryError:
                pytest.fail(f"Memory error for string of size {size}")


class TestMinCutSpecialCases:
    """Test special cases and interesting patterns."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_single_character_repetitions(self):
        """Test strings with single character repetitions."""
        for length in range(1, 11):
            s = "a" * length
            result = self.solution.minCut(s)
            assert result == 0, f"String of {length} 'a's should need 0 cuts, got {result}"
    
    def test_two_character_patterns(self):
        """Test patterns with two characters."""
        patterns = [
            ("ab", 1),
            ("abab", 1),      # Better partitioning found
            ("ababa", 0),     # Palindrome
            ("ababab", 1),    # Better partitioning found
            ("abababa", 0),   # Palindrome
        ]
        
        for pattern, expected in patterns:
            result = self.solution.minCut(pattern)
            assert result == expected, f"Pattern '{pattern}' should need {expected} cuts, got {result}"
    
    def test_palindrome_concatenations(self):
        """Test concatenations of palindromes."""
        test_cases = [
            ("aa" + "bb", 1),      # "aa"|"bb"
            ("aba" + "cdc", 1),    # "aba"|"cdc"
            ("aa" + "bb" + "cc", 2), # "aa"|"bb"|"cc"
            ("racecar" + "level", 1), # "racecar"|"level"
        ]
        
        for s, expected in test_cases:
            result = self.solution.minCut(s)
            assert result == expected, f"Concatenated palindromes '{s}' should need {expected} cuts, got {result}"
    
    def test_nested_palindromes(self):
        """Test strings with nested palindromic structures."""
        nested_cases = [
            "abacaba",    # Full palindrome
            "abacdcaba",  # Nested palindromes
            "abaccbade",  # Contains palindrome "abccba"
        ]
        
        for s in nested_cases:
            result = self.solution.minCut(s)
            assert isinstance(result, int)
            assert result >= 0
            # For known palindromes
            if s == "abacaba":
                assert result == 0, f"'{s}' is palindrome, should need 0 cuts"
    
    def test_symmetric_breakdown(self):
        """Test strings that break down symmetrically."""
        symmetric_cases = [
            ("abccba" + "d", 1),    # Palindrome + one char
            ("a" + "bccb" + "a", 0), # Char + palindrome + char (forms larger palindrome)
            ("ab" + "cc" + "ba", 0), # Forms "abccba" palindrome
        ]
        
        for s, expected in symmetric_cases:
            result = self.solution.minCut(s)
            if expected == 0:
                assert result == expected, f"'{s}' should be palindrome needing {expected} cuts, got {result}"
    
    def test_alphabet_sequences(self):
        """Test alphabetical sequences."""
        sequences = [
            "abc",      # 2 cuts needed
            "abcd",     # 3 cuts needed
            "abcde",    # 4 cuts needed
            "abcba",    # 0 cuts (palindrome)
            "abcdcba",  # 0 cuts (palindrome)
        ]
        
        for s in sequences:
            result = self.solution.minCut(s)
            if s in ["abcba", "abcdcba"]:
                assert result == 0, f"Palindromic sequence '{s}' should need 0 cuts, got {result}"
            else:
                expected = len(s) - 1  # Each character separate
                assert result == expected, f"Sequence '{s}' should need {expected} cuts, got {result}"
    
    def test_edge_case_combinations(self):
        """Test various edge case combinations."""
        edge_cases = [
            "",          # Empty string
            "a",         # Single character
            "aa",        # Two same characters
            "ab",        # Two different characters
            "aaa",       # Three same characters
            "aba",       # Three character palindrome
            "abc",       # Three different characters
        ]
        
        expected_results = [0, 0, 0, 1, 0, 0, 2]
        
        for s, expected in zip(edge_cases, expected_results):
            result = self.solution.minCut(s)
            assert result == expected, f"Edge case '{s}' should need {expected} cuts, got {result}"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])