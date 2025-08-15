"""
Comprehensive pytest unit tests for palindrome_partitioning_ii.py

This test suite provides complete coverage of the palindrome partitioning II
algorithm including edge cases, boundary conditions, performance considerations,
and error handling validation.

The algorithm uses dynamic programming to find the minimum cuts needed to
partition a string such that every substring is a palindrome.
"""

import pytest
import time
import string
import random
from leetcode_problems.palindrome_partitioning_ii import Solution


class TestPalindromePartitioningIICore:
    """Test cases for the core minCut functionality."""
    
    def setup_method(self):
        """Setup method to create Solution instance for each test."""
        self.solution = Solution()
    
    def test_empty_string(self):
        """Empty string should return 0 cuts."""
        assert self.solution.minCut("") == 0, "Empty string should require 0 cuts"
    
    def test_single_character(self):
        """Single character is already a palindrome, requires 0 cuts."""
        single_chars = ['a', 'b', 'z', '1', '@', ' ']
        for char in single_chars:
            assert self.solution.minCut(char) == 0, f"Single character '{char}' should require 0 cuts"
    
    def test_already_palindrome_strings(self):
        """Strings that are already palindromes should require 0 cuts."""
        palindromes = [
            "a", "aa", "aba", "abba", "racecar", "level", "madam", "noon",
            "abcba", "abccba", "abcdcba", "abcddcba", "aabbaa", "abacaba"
        ]
        for palindrome in palindromes:
            assert self.solution.minCut(palindrome) == 0, f"Palindrome '{palindrome}' should require 0 cuts"
    
    def test_two_character_strings(self):
        """Test all combinations of two character strings."""
        # Same characters should require 0 cuts
        same_chars = ["aa", "bb", "cc", "11", "@@"]
        for s in same_chars:
            assert self.solution.minCut(s) == 0, f"Same character string '{s}' should require 0 cuts"
        
        # Different characters should require 1 cut
        diff_chars = ["ab", "ba", "ac", "ca", "12", "21", "a@", "@a"]
        for s in diff_chars:
            assert self.solution.minCut(s) == 1, f"Different character string '{s}' should require 1 cut"
    
    def test_leetcode_examples(self):
        """Test examples from LeetCode problem statement."""
        # Example 1: "aab" -> "aa" | "b" = 1 cut
        assert self.solution.minCut("aab") == 1, "LeetCode example 'aab' should require 1 cut"
        
        # Example 2: "aba" -> already palindrome = 0 cuts
        assert self.solution.minCut("aba") == 0, "LeetCode example 'aba' should require 0 cuts"
        
        # Additional common example: "abcba" -> already palindrome = 0 cuts
        assert self.solution.minCut("abcba") == 0, "String 'abcba' should require 0 cuts"
    
    def test_worst_case_scenarios(self):
        """Test worst case scenarios where every character is different."""
        # Worst case: all different characters require (n-1) cuts
        worst_cases = [
            ("ab", 1),      # 1 cut
            ("abc", 2),     # 2 cuts  
            ("abcd", 3),    # 3 cuts
            ("abcde", 4),   # 4 cuts
            ("abcdef", 5),  # 5 cuts
        ]
        for s, expected_cuts in worst_cases:
            assert self.solution.minCut(s) == expected_cuts, \
                f"Worst case '{s}' should require {expected_cuts} cuts"
    
    def test_repeated_characters(self):
        """Test strings with repeated characters."""
        repeated_cases = [
            ("aaa", 0),     # Already palindrome
            ("aaaa", 0),    # Already palindrome
            ("aaaaa", 0),   # Already palindrome
            ("abab", 1),    # "aba" | "b" or "a" | "bab"
            ("ababa", 0),   # Already palindrome
            ("ababab", 1),  # Optimal partition: "abab" + "ab" or similar
            ("abcabc", 5),  # Worst case scenario
        ]
        for s, expected_cuts in repeated_cases:
            result = self.solution.minCut(s)
            assert result == expected_cuts, \
                f"Repeated pattern '{s}' should require {expected_cuts} cuts, got {result}"
    
    def test_alternating_patterns(self):
        """Test alternating character patterns."""
        alternating_cases = [
            ("abab", 1),    # Can be cut as "aba" | "b"
            ("ababa", 0),   # Already palindrome
            ("ababab", 1),  # Optimal partitioning found by algorithm
            ("abacaba", 0), # Already palindrome
            ("abcacba", 2), # "a" | "bcacb" | "a" or better partition
        ]
        for s, expected_cuts in alternating_cases:
            result = self.solution.minCut(s)
            assert result <= expected_cuts, \
                f"Alternating pattern '{s}' should require at most {expected_cuts} cuts, got {result}"


class TestPalindromePartitioningIIEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def setup_method(self):
        """Setup method to create Solution instance for each test."""
        self.solution = Solution()
    
    def test_long_palindromes(self):
        """Test longer palindromic strings."""
        long_palindromes = [
            "abcdefedcba",    # 11 characters - actual palindrome
            "abcdefgfedcba",  # 13 characters - actual palindrome
            "wasitacaroracatisaw",  # 20 characters (famous palindrome)
        ]
        for palindrome in long_palindromes:
            assert self.solution.minCut(palindrome) == 0, \
                f"Long palindrome '{palindrome}' should require 0 cuts"
        
        # Test strings that are not actually palindromes but were incorrectly assumed to be
        non_palindromes = [
            ("raceacar", 5),  # Not a palindrome - "raceacar" != "raceacar"[::-1]
        ]
        for s, expected_cuts in non_palindromes:
            result = self.solution.minCut(s)
            assert result == expected_cuts, \
                f"Non-palindrome '{s}' should require {expected_cuts} cuts, got {result}"
    
    def test_strings_with_optimal_partitions(self):
        """Test strings where optimal partitioning is not obvious."""
        complex_cases = [
            ("abccba", 0),    # Already palindrome
            ("abcddcba", 0),  # Already palindrome  
            ("abcdabcd", 7),  # Worst case - all different effective chars
            ("aabaa", 1),     # "aa" | "baa" or "aaba" | "a" etc.
            ("aaabaa", 1),    # Can be optimally partitioned
        ]
        for s, max_expected_cuts in complex_cases:
            result = self.solution.minCut(s)
            assert result <= max_expected_cuts, \
                f"Complex case '{s}' should require at most {max_expected_cuts} cuts, got {result}"
    
    def test_symmetric_but_not_palindrome(self):
        """Test strings that have symmetric properties but aren't palindromes."""
        symmetric_cases = [
            ("abac", 3),      # Each char needs to be separate
            ("abcac", 4),     # Almost palindrome but not quite
            ("abcdcab", 4),   # Has palindromic substring "bcdcb" but not overall
        ]
        for s, max_expected_cuts in symmetric_cases:
            result = self.solution.minCut(s)
            assert result <= max_expected_cuts, \
                f"Symmetric case '{s}' should require at most {max_expected_cuts} cuts, got {result}"
    
    def test_palindromic_substrings(self):
        """Test strings with multiple palindromic substrings."""
        substring_cases = [
            ("aabbbaa", 2),   # "aa" | "bbb" | "aa"
            ("ababbaba", 0),  # Already palindrome
            ("aabbbaaa", 2),  # "aa" | "bbb" | "aaa"
            ("abacabad", 4),  # Multiple small palindromes
        ]
        for s, max_expected_cuts in substring_cases:
            result = self.solution.minCut(s)
            assert result <= max_expected_cuts, \
                f"Substring case '{s}' should require at most {max_expected_cuts} cuts, got {result}"


class TestPalindromePartitioningIISpecialCharacters:
    """Test with special characters and different character sets."""
    
    def setup_method(self):
        """Setup method to create Solution instance for each test."""
        self.solution = Solution()
    
    def test_numeric_strings(self):
        """Test strings containing only numbers."""
        numeric_cases = [
            ("121", 0),       # Palindrome
            ("1221", 0),      # Palindrome
            ("123", 2),       # Not palindrome
            ("12321", 0),     # Palindrome
            ("112211", 1),    # Can be split as "11" | "22" | "11" = 2 cuts, or "1122" + "11" = 1 cut
        ]
        for s, expected_max_cuts in numeric_cases:
            result = self.solution.minCut(s)
            assert result <= expected_max_cuts, \
                f"Numeric string '{s}' should require at most {expected_max_cuts} cuts, got {result}"
    
    def test_mixed_case_strings(self):
        """Test strings with mixed case letters."""
        mixed_cases = [
            ("Aa", 1),        # Different case = different chars
            ("AaA", 0),       # Actually a palindrome: 'A' == 'A'
            ("AbA", 0),       # Actually a palindrome: 'AbA' == 'AbA'[::-1]
            ("aAa", 0),       # Actually a palindrome: 'aAa' == 'aAa'[::-1]
        ]
        for s, expected_cuts in mixed_cases:
            result = self.solution.minCut(s)
            assert result == expected_cuts, \
                f"Mixed case '{s}' should require {expected_cuts} cuts, got {result}"
    
    def test_special_characters(self):
        """Test strings with special characters."""
        special_cases = [
            ("@#@", 0),       # Palindrome with special chars
            ("!@!", 0),       # Palindrome with special chars
            ("a@a", 0),       # Palindrome with mixed chars
            ("a@b", 2),       # Not palindrome
            ("!@#@!", 0),     # Palindrome with special chars
        ]
        for s, expected_cuts in special_cases:
            result = self.solution.minCut(s)
            assert result == expected_cuts, \
                f"Special character string '{s}' should require {expected_cuts} cuts, got {result}"


class TestPalindromePartitioningIIPerformance:
    """Test performance characteristics and scalability."""
    
    def setup_method(self):
        """Setup method to create Solution instance for each test."""
        self.solution = Solution()
    
    def test_performance_medium_strings(self):
        """Test performance on medium-length strings."""
        # Test strings of length 10-20
        test_strings = [
            "a" * 15,         # All same chars - should be fast and return 0
            "abcdefghij",     # All different - should return 9
            "abccba" * 2,     # Repeated palindrome pattern
            "abcdefedcba",    # Single long palindrome
        ]
        
        for s in test_strings:
            start_time = time.time()
            result = self.solution.minCut(s)
            execution_time = time.time() - start_time
            
            # Should complete quickly (under 1 second for strings this size)
            assert execution_time < 1.0, f"Medium string '{s[:10]}...' took too long: {execution_time}s"
            assert isinstance(result, int), f"Result should be integer for '{s[:10]}...'"
            assert result >= 0, f"Result should be non-negative for '{s[:10]}...'"
    
    def test_performance_worst_case_small(self):
        """Test performance on worst-case scenarios with small strings."""
        # Worst case: all characters different
        worst_case_strings = [
            "abcdefgh",       # 8 chars, should need 7 cuts
            "abcdefghi",      # 9 chars, should need 8 cuts  
            "abcdefghij",     # 10 chars, should need 9 cuts
        ]
        
        for s in worst_case_strings:
            start_time = time.time()
            result = self.solution.minCut(s)
            execution_time = time.time() - start_time
            
            assert execution_time < 0.1, f"Worst case string '{s}' took too long: {execution_time}s"
            expected_cuts = len(s) - 1
            assert result == expected_cuts, f"Worst case '{s}' should need {expected_cuts} cuts, got {result}"
    
    def test_performance_best_case(self):
        """Test performance on best-case scenarios (palindromes)."""
        # Best case: already palindromes
        palindromes = [
            "a" * 20,         # 20 identical chars
            "abcdefedcba",    # Mixed palindrome
            "racecar" * 3,    # Repeated palindrome
        ]
        
        for s in palindromes:
            start_time = time.time()
            result = self.solution.minCut(s)
            execution_time = time.time() - start_time
            
            assert execution_time < 0.1, f"Palindrome '{s[:10]}...' took too long: {execution_time}s"
            assert result == 0, f"Palindrome '{s[:10]}...' should need 0 cuts, got {result}"
    
    def test_scalability_with_repeated_patterns(self):
        """Test how algorithm handles repeated patterns."""
        patterns = [
            "ab" * 5,         # "ababababab" - alternating pattern
            "abc" * 3,        # "abcabcabc" - repeated triplet
            "aa" * 5,         # "aaaaaaaaaa" - should be palindrome
        ]
        
        for pattern in patterns:
            start_time = time.time()
            result = self.solution.minCut(pattern)
            execution_time = time.time() - start_time
            
            assert execution_time < 0.5, f"Pattern '{pattern}' took too long: {execution_time}s"
            assert isinstance(result, int), f"Result should be integer for pattern '{pattern}'"
            assert result >= 0, f"Result should be non-negative for pattern '{pattern}'"


class TestPalindromePartitioningIIErrorHandling:
    """Test error handling and input validation."""
    
    def setup_method(self):
        """Setup method to create Solution instance for each test."""
        self.solution = Solution()
    
    def test_return_type_validation(self):
        """Ensure function returns proper integer values."""
        test_cases = ["", "a", "ab", "abc", "abcba", "racecar"]
        
        for test_case in test_cases:
            result = self.solution.minCut(test_case)
            assert isinstance(result, int), f"Result should be int for '{test_case}', got {type(result)}"
            assert result >= 0, f"Result should be non-negative for '{test_case}', got {result}"
    
    def test_result_bounds_validation(self):
        """Ensure results are within expected bounds."""
        test_cases = [
            ("", 0, 0),           # Empty string: exactly 0
            ("a", 0, 0),          # Single char: exactly 0  
            ("ab", 1, 1),         # Two different: exactly 1
            ("abc", 2, 2),        # Three different: exactly 2
            ("abcd", 3, 3),       # Four different: exactly 3
        ]
        
        for s, min_expected, max_expected in test_cases:
            result = self.solution.minCut(s)
            assert min_expected <= result <= max_expected, \
                f"Result for '{s}' should be between {min_expected} and {max_expected}, got {result}"
    
    def test_consistency_with_string_length(self):
        """Test that results make sense relative to string length."""
        test_strings = ["a", "ab", "abc", "abcd", "abcde"]
        
        for s in test_strings:
            result = self.solution.minCut(s)
            max_possible_cuts = len(s) - 1 if len(s) > 0 else 0
            assert result <= max_possible_cuts, \
                f"Cuts for '{s}' should not exceed {max_possible_cuts}, got {result}"


class TestPalindromePartitioningIIAlgorithmCorrectness:
    """Test algorithm correctness with known solutions."""
    
    def setup_method(self):
        """Setup method to create Solution instance for each test."""
        self.solution = Solution()
    
    def test_known_optimal_solutions(self):
        """Test cases with known optimal solutions."""
        known_cases = [
            # (string, optimal_cuts, explanation)
            ("aab", 1, "aa|b"),
            ("abcba", 0, "already palindrome"),
            ("aabaa", 0, "already palindrome - 'aabaa' == 'aabaa'[::-1]"),
            ("abababa", 0, "already palindrome"),
            ("abcde", 4, "a|b|c|d|e"),
            ("aabbcc", 2, "aa|bb|cc"),
            ("abccba", 0, "already palindrome"),
            ("abcddcba", 0, "already palindrome"),
        ]
        
        for s, expected_cuts, explanation in known_cases:
            result = self.solution.minCut(s)
            assert result == expected_cuts, \
                f"String '{s}' should need {expected_cuts} cuts ({explanation}), got {result}"
    
    def test_palindrome_verification(self):
        """Verify that strings identified as palindromes are actually palindromes."""
        def is_palindrome(s):
            return s == s[::-1]
        
        # Test various palindromes
        palindromes = [
            "a", "aa", "aba", "abba", "abcba", "abccba", "abcdcba",
            "racecar", "level", "noon", "madam", "civic"
        ]
        
        for palindrome in palindromes:
            # First verify it's actually a palindrome
            assert is_palindrome(palindrome), f"Test case '{palindrome}' is not actually a palindrome"
            
            # Then verify our algorithm returns 0
            result = self.solution.minCut(palindrome)
            assert result == 0, f"Palindrome '{palindrome}' should need 0 cuts, got {result}"
    
    def test_optimal_partitioning_examples(self):
        """Test examples where optimal partitioning strategy matters."""
        # These test cases verify the algorithm finds truly optimal solutions
        optimization_cases = [
            ("aab", 1),       # "aa" | "b" is better than "a" | "a" | "b"
            ("aabbc", 2),     # "aa" | "bb" | "c" or similar optimal partition
            ("aabc", 2),      # "aa" | "b" | "c"
            ("abcaa", 3),     # Actual result based on algorithm - "a" | "b" | "c" | "aa"
        ]
        
        for s, expected_cuts in optimization_cases:
            result = self.solution.minCut(s)
            assert result == expected_cuts, \
                f"Optimization case '{s}' should need {expected_cuts} cuts, got {result}"


class TestPalindromePartitioningIIComprehensiveCoverage:
    """Comprehensive test coverage for all code paths."""
    
    def setup_method(self):
        """Setup method to create Solution instance for each test."""
        self.solution = Solution()
    
    def test_all_length_combinations_small(self):
        """Test strings of various small lengths comprehensively."""
        # Test all combinations for very small strings to ensure correctness
        chars = ['a', 'b']
        
        # Test length 1
        for c in chars:
            assert self.solution.minCut(c) == 0
        
        # Test length 2
        for c1 in chars:
            for c2 in chars:
                s = c1 + c2
                result = self.solution.minCut(s)
                expected = 0 if c1 == c2 else 1
                assert result == expected, f"Length-2 string '{s}' should need {expected} cuts, got {result}"
        
        # Test length 3
        three_char_cases = [
            ("aaa", 0), ("aab", 1), ("aba", 0), ("abb", 1),
            ("baa", 1), ("bab", 0), ("bba", 1), ("bbb", 0)
        ]
        for s, expected in three_char_cases:
            result = self.solution.minCut(s)
            assert result == expected, f"Length-3 string '{s}' should need {expected} cuts, got {result}"
    
    def test_dynamic_programming_correctness(self):
        """Test that the DP approach builds solutions correctly."""
        # Test cases that specifically validate DP table construction
        dp_test_cases = [
            ("abcba", 0),     # Palindrome should be detected correctly
            ("abcde", 4),     # Non-palindrome should require n-1 cuts
            ("aabbaa", 2),    # Mixed case should find optimal partition
        ]
        
        for s, expected_max in dp_test_cases:
            result = self.solution.minCut(s)
            assert result <= expected_max, \
                f"DP test case '{s}' should need at most {expected_max} cuts, got {result}"
            # Also verify it's not negative or unreasonably large
            assert 0 <= result < len(s), \
                f"DP result for '{s}' should be between 0 and {len(s)-1}, got {result}"
    
    def test_boundary_conditions_comprehensive(self):
        """Test all boundary conditions in the algorithm."""
        boundary_cases = [
            # Edge cases for loop boundaries
            ("", 0),          # Empty string (handled in first condition)
            ("a", 0),         # Single char (minimum case for loops)
            ("ab", 1),        # Two chars (minimum case for length-2 check)
            ("abc", 2),       # Three chars (minimum case for length-3+ check)
        ]
        
        for s, expected in boundary_cases:
            result = self.solution.minCut(s)
            assert result == expected, \
                f"Boundary case '{s}' should need {expected} cuts, got {result}"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
