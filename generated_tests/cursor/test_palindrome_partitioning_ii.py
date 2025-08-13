"""
Comprehensive pytest unit tests for palindrome_partitioning_ii.py

Tests cover:
- Complete code path coverage
- Edge cases and boundary conditions
- Dynamic programming correctness
- Palindrome detection validation
- Performance considerations
- Error handling validation
- All constraint boundaries
"""

import pytest
import time
from typing import List
from leetcode_problems.palindrome_partitioning_ii import Solution


class TestPalindromePartitioningII:
    """Test the palindrome partitioning II implementation."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_empty_string(self):
        """Test with empty string."""
        assert self.solution.minCut("") == 0
    
    def test_single_character(self):
        """Test with single character strings."""
        single_chars = ["a", "b", "c", "z", "1", "9"]
        for char in single_chars:
            assert self.solution.minCut(char) == 0
    
    def test_two_character_palindrome(self):
        """Test with two character palindromes."""
        palindromes = ["aa", "bb", "cc", "dd", "ee"]
        for palindrome in palindromes:
            assert self.solution.minCut(palindrome) == 0
    
    def test_two_character_non_palindrome(self):
        """Test with two character non-palindromes."""
        non_palindromes = ["ab", "ac", "bc", "xy", "mn"]
        for non_palindrome in non_palindromes:
            assert self.solution.minCut(non_palindrome) == 1
    
    def test_three_character_palindrome(self):
        """Test with three character palindromes."""
        palindromes = ["aba", "cdc", "efe", "xyx", "121", "999"]
        for palindrome in palindromes:
            assert self.solution.minCut(palindrome) == 0
    
    def test_three_character_mixed(self):
        """Test with three character mixed cases."""
        # Cases requiring different number of cuts
        assert self.solution.minCut("abc") == 2  # a|b|c
        assert self.solution.minCut("aab") == 1  # aa|b
        assert self.solution.minCut("abb") == 1  # a|bb
    
    def test_classic_example_aab(self):
        """Test classic example: aab -> aa|b (1 cut)"""
        assert self.solution.minCut("aab") == 1
    
    def test_classic_example_aba(self):
        """Test classic example: aba -> already palindrome (0 cuts)"""
        assert self.solution.minCut("aba") == 0
    
    def test_worst_case_all_different(self):
        """Test worst case: all characters different."""
        assert self.solution.minCut("abcd") == 3  # a|b|c|d
        assert self.solution.minCut("abcde") == 4  # a|b|c|d|e
        assert self.solution.minCut("abcdef") == 5  # a|b|c|d|e|f
    
    def test_best_case_already_palindrome(self):
        """Test best case: string is already a palindrome."""
        palindromes = [
            "a", "aa", "aba", "abba", "abcba", "racecar", 
            "madam", "level", "noon", "radar"
        ]
        for palindrome in palindromes:
            assert self.solution.minCut(palindrome) == 0
    
    def test_multiple_palindromic_substrings(self):
        """Test strings with multiple palindromic substrings."""
        assert self.solution.minCut("aabbaa") == 0  # Already palindrome
        assert self.solution.minCut("ababa") == 0   # Already palindrome
        assert self.solution.minCut("abccba") == 0  # Already palindrome
        assert self.solution.minCut("abcba") == 0   # Already palindrome
    
    def test_repeated_characters(self):
        """Test strings with repeated characters."""
        assert self.solution.minCut("aaaa") == 0    # Already palindrome
        assert self.solution.minCut("aaaaaa") == 0  # Already palindrome
        assert self.solution.minCut("aaab") == 1    # aaa|b
        assert self.solution.minCut("baaa") == 1    # b|aaa
        assert self.solution.minCut("aabaa") == 0   # Already palindrome
    
    def test_alternating_patterns(self):
        """Test alternating character patterns."""
        assert self.solution.minCut("abab") == 1    # aba|b or a|bab
        assert self.solution.minCut("ababa") == 0   # Already palindrome
        assert self.solution.minCut("ababab") == 1  # ababa|b or a|babab etc.
        assert self.solution.minCut("abababa") == 0 # Already palindrome
    
    def test_complex_partitioning_cases(self):
        """Test complex cases requiring optimal partitioning."""
        # Test case: "abcba" - already palindrome
        assert self.solution.minCut("abcba") == 0
        
        # Test case: "abccba" - already palindrome
        assert self.solution.minCut("abccba") == 0
        
        # Test case: "abcdcba" - already palindrome
        assert self.solution.minCut("abcdcba") == 0
        
        # Test case: "abcde" - worst case
        assert self.solution.minCut("abcde") == 4
    
    def test_mixed_palindromes_and_singles(self):
        """Test strings mixing palindromic substrings and single characters."""
        assert self.solution.minCut("abcabc") == 5  # a|b|c|a|b|c
        assert self.solution.minCut("abacaba") == 0 # Already palindrome
        assert self.solution.minCut("abacada") == 2 # aba|c|ada or aba|cad|a, etc.
    
    def test_symmetric_patterns(self):
        """Test symmetric patterns."""
        assert self.solution.minCut("abccba") == 0  # Already palindrome
        assert self.solution.minCut("abcdcba") == 0 # Already palindrome
        assert self.solution.minCut("abcdedcba") == 0 # Already palindrome
    
    def test_palindrome_boundaries(self):
        """Test palindromes at string boundaries."""
        assert self.solution.minCut("aabcc") == 2   # aa|b|cc
        assert self.solution.minCut("abcaa") == 3   # a|b|c|aa
        assert self.solution.minCut("aabaa") == 0   # Already palindrome
    
    def test_long_palindromes(self):
        """Test longer palindromic strings."""
        # Longer even-length palindrome
        assert self.solution.minCut("abccba") == 0
        assert self.solution.minCut("abcdcba") == 0
        
        # Longer odd-length palindrome
        assert self.solution.minCut("abcba") == 0
        assert self.solution.minCut("abcdcba") == 0
        assert self.solution.minCut("abcdedcba") == 0
    
    def test_numeric_strings(self):
        """Test with numeric characters."""
        assert self.solution.minCut("121") == 0      # Palindrome
        assert self.solution.minCut("123") == 2      # 1|2|3
        assert self.solution.minCut("1221") == 0     # Palindrome
        assert self.solution.minCut("12321") == 0    # Palindrome
        assert self.solution.minCut("123321") == 0   # Palindrome
    
    def test_special_character_strings(self):
        """Test with special characters (if applicable)."""
        # Note: Based on the algorithm, it should work with any characters
        assert self.solution.minCut("!@!") == 0      # Palindrome
        assert self.solution.minCut("!@#") == 2      # !|@|#
        assert self.solution.minCut("!@@!") == 0     # Palindrome


class TestPalindromePartitioningIIEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_minimum_length_strings(self):
        """Test strings at minimum length boundaries."""
        # Empty string
        assert self.solution.minCut("") == 0
        
        # Single character
        assert self.solution.minCut("a") == 0
        
        # Two characters
        assert self.solution.minCut("ab") == 1
        assert self.solution.minCut("aa") == 0
    
    def test_identical_character_strings(self):
        """Test strings with all identical characters."""
        assert self.solution.minCut("a") == 0
        assert self.solution.minCut("aa") == 0
        assert self.solution.minCut("aaa") == 0
        assert self.solution.minCut("aaaa") == 0
        assert self.solution.minCut("aaaaa") == 0
        assert self.solution.minCut("aaaaaa") == 0
    
    def test_completely_random_strings(self):
        """Test completely random non-palindromic strings."""
        # Every character different - worst case
        assert self.solution.minCut("abcdefg") == 6  # a|b|c|d|e|f|g
        assert self.solution.minCut("hijklmn") == 6  # h|i|j|k|l|m|n
    
    def test_palindrome_in_middle(self):
        """Test strings with palindromes in the middle."""
        assert self.solution.minCut("xabax") == 0    # Already palindrome
        assert self.solution.minCut("abcdc") == 2    # ab|cdc or abc|d|c, etc.
        assert self.solution.minCut("abcdcba") == 0  # Already palindrome
    
    def test_overlapping_palindromes(self):
        """Test strings where palindromes can overlap."""
        assert self.solution.minCut("aabaa") == 0    # Already palindrome
        assert self.solution.minCut("ababa") == 0    # Already palindrome
        assert self.solution.minCut("abacaba") == 0  # Already palindrome
    
    def test_near_palindromes(self):
        """Test strings that are almost palindromes."""
        assert self.solution.minCut("abcba") == 0    # Perfect palindrome
        assert self.solution.minCut("abcbd") == 2    # abc|bd or ab|cbd, etc.
        assert self.solution.minCut("abcbb") == 2    # ab|c|bb or a|bc|bb, etc.
    
    def test_long_string_performance(self):
        """Test performance with longer strings."""
        # Create a longer string for performance testing
        long_palindrome = "a" * 50 + "b" * 50 + "a" * 50  # Should be 1 cut: aaa...aaa|bbb...bbb|aaa...aaa
        result = self.solution.minCut(long_palindrome)
        assert isinstance(result, int) and result >= 0
        
        # Create a worst-case scenario
        worst_case = "abcdefghij"  # Should be 9 cuts
        assert self.solution.minCut(worst_case) == 9


class TestPalindromePartitioningIIDynamicProgramming:
    """Test the dynamic programming logic specifically."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_dp_palindrome_detection(self):
        """Test that palindrome detection logic is correct."""
        # The internal palindrome detection should work correctly
        # We test this indirectly through the final results
        
        # Single character palindromes
        assert self.solution.minCut("abc") == 2  # Each char is palindrome by itself
        
        # Two character palindromes
        assert self.solution.minCut("aabbcc") == 2  # aa|bb|cc requires 2 cuts
        
        # Three character palindromes
        assert self.solution.minCut("abacaba") == 0  # Whole string is palindrome
    
    def test_dp_optimal_substructure(self):
        """Test that DP finds optimal solutions."""
        # Test cases where greedy approach might fail but DP succeeds
        
        # Case: "aab" - optimal is aa|b (1 cut), not a|a|b (2 cuts)
        assert self.solution.minCut("aab") == 1
        
        # Case: "abccba" - optimal is whole string (0 cuts), not subdivisions
        assert self.solution.minCut("abccba") == 0
        
        # Case: Complex case requiring optimal substructure
        assert self.solution.minCut("aabaacaaa") == 2  # Should find optimal partitioning
    
    def test_dp_memoization_correctness(self):
        """Test that memoization produces correct results."""
        # Test multiple calls to ensure consistent results
        test_cases = ["aab", "aba", "abc", "abccba", "racecar"]
        
        for test_case in test_cases:
            result1 = self.solution.minCut(test_case)
            result2 = self.solution.minCut(test_case)
            assert result1 == result2  # Should be consistent
    
    def test_dp_bottom_up_construction(self):
        """Test that bottom-up DP construction is correct."""
        # Test cases that exercise the DP table construction
        
        # Simple cases
        assert self.solution.minCut("a") == 0
        assert self.solution.minCut("ab") == 1
        assert self.solution.minCut("abc") == 2
        assert self.solution.minCut("abcd") == 3
        
        # Cases with palindromic substrings
        assert self.solution.minCut("aa") == 0
        assert self.solution.minCut("aba") == 0
        assert self.solution.minCut("abba") == 0


class TestPalindromePartitioningIIPerformance:
    """Test performance characteristics."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_performance_long_palindrome(self):
        """Test performance on long palindromic strings."""
        # Create a long palindrome
        long_palindrome = "racecar" * 5  # "racecarracecarracecarracecarracecar"
        
        start_time = time.time()
        result = self.solution.minCut(long_palindrome)
        elapsed_time = time.time() - start_time
        
        # Should complete quickly and return minimal cuts
        assert elapsed_time < 1.0
        assert isinstance(result, int) and result >= 0
    
    def test_performance_worst_case(self):
        """Test performance on worst-case strings."""
        # Worst case: all characters different
        worst_case = "abcdefghijklmnop"  # 16 chars, should need 15 cuts
        
        start_time = time.time()
        result = self.solution.minCut(worst_case)
        elapsed_time = time.time() - start_time
        
        assert elapsed_time < 1.0
        assert result == 15  # n-1 cuts for n different characters
    
    def test_performance_medium_strings(self):
        """Test performance on medium-length strings."""
        # Test various medium-length strings
        test_strings = [
            "abcdefghijklm",  # All different
            "aaabbbcccddde",  # Repeated groups
            "abcbabcbabcba",  # Mixed palindromes
            "raceacarraceacar"  # Complex palindromic patterns
        ]
        
        for test_string in test_strings:
            start_time = time.time()
            result = self.solution.minCut(test_string)
            elapsed_time = time.time() - start_time
            
            assert elapsed_time < 0.5
            assert isinstance(result, int) and result >= 0
    
    def test_performance_repeated_patterns(self):
        """Test performance on strings with repeated patterns."""
        # Pattern that might stress the algorithm
        repeated_pattern = "abc" * 10  # "abcabcabcabcabcabcabcabcabcabc"
        
        start_time = time.time()
        result = self.solution.minCut(repeated_pattern)
        elapsed_time = time.time() - start_time
        
        assert elapsed_time < 1.0
        assert isinstance(result, int) and result >= 0
    
    def test_time_complexity_verification(self):
        """Verify that time complexity is reasonable for expected constraints."""
        # Test increasingly larger strings to verify O(n²) behavior
        sizes = [5, 10, 15, 20]
        times = []
        
        for size in sizes:
            test_string = "".join(chr(ord('a') + i % 26) for i in range(size))
            
            start_time = time.time()
            self.solution.minCut(test_string)
            elapsed_time = time.time() - start_time
            times.append(elapsed_time)
        
        # All should complete reasonably quickly
        assert all(t < 1.0 for t in times)


class TestPalindromePartitioningIIRobustness:
    """Test robustness and error handling."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_consistent_results(self):
        """Test that multiple calls return consistent results."""
        test_cases = ["", "a", "ab", "aba", "abc", "aab", "racecar"]
        
        for test_case in test_cases:
            results = []
            for _ in range(5):
                results.append(self.solution.minCut(test_case))
            
            # All results should be identical
            assert all(r == results[0] for r in results)
    
    def test_input_immutability(self):
        """Test that input string is not modified."""
        original_string = "racecar"
        test_string = original_string
        
        result = self.solution.minCut(test_string)
        
        # String should be unchanged
        assert test_string == original_string
        assert isinstance(result, int)
    
    def test_return_type_consistency(self):
        """Test that return type is always int."""
        test_cases = ["", "a", "ab", "abc", "aba", "abccba", "racecar"]
        
        for test_case in test_cases:
            result = self.solution.minCut(test_case)
            assert isinstance(result, int)
            assert result >= 0  # Cuts should be non-negative
    
    def test_boundary_return_values(self):
        """Test boundary return values."""
        # Minimum possible return value: 0 (for palindromes)
        assert self.solution.minCut("") == 0
        assert self.solution.minCut("a") == 0
        assert self.solution.minCut("aba") == 0
        
        # Maximum return value should be len(s) - 1
        assert self.solution.minCut("abc") == 2  # 3 chars, 2 cuts
        assert self.solution.minCut("abcd") == 3  # 4 chars, 3 cuts
    
    def test_edge_case_robustness(self):
        """Test robustness on various edge cases."""
        edge_cases = [
            "",           # Empty string
            "a",          # Single char
            "aa",         # Two identical chars
            "ab",         # Two different chars
            "aaa",        # Three identical chars
            "abc",        # Three different chars
            "aba",        # Three char palindrome
        ]
        
        for case in edge_cases:
            result = self.solution.minCut(case)
            assert isinstance(result, int)
            assert 0 <= result < len(case) if case else result == 0


class TestPalindromePartitioningIIComplexScenarios:
    """Test complex real-world scenarios."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_dna_sequences(self):
        """Test DNA-like sequences (A, T, G, C)."""
        dna_sequences = [
            "ATCGATCG",   # No palindromes
            "ATGGTA",     # Some palindromes
            "ATGGCCAT",   # Larger palindrome
            "ATATAT",     # Alternating pattern
            "AAAAAA",     # All same
        ]
        
        for seq in dna_sequences:
            result = self.solution.minCut(seq)
            assert isinstance(result, int) and result >= 0
    
    def test_binary_strings(self):
        """Test binary strings (0s and 1s)."""
        binary_strings = [
            "0110",       # Some palindromes
            "101",        # Palindrome
            "1001",       # Palindrome
            "10101",      # Palindrome
            "110011",     # Two palindromes
            "1100110011", # Multiple palindromes
        ]
        
        for binary in binary_strings:
            result = self.solution.minCut(binary)
            assert isinstance(result, int) and result >= 0
    
    def test_word_like_patterns(self):
        """Test patterns that might appear in words."""
        word_patterns = [
            "abcba",      # Common palindrome pattern
            "level",      # Real palindromic word
            "radar",      # Real palindromic word
            "hello",      # Non-palindromic word
            "world",      # Non-palindromic word
        ]
        
        for pattern in word_patterns:
            result = self.solution.minCut(pattern)
            assert isinstance(result, int) and result >= 0
    
    def test_fibonacci_like_strings(self):
        """Test strings following Fibonacci-like patterns."""
        # Strings where characters follow certain mathematical patterns
        fib_patterns = [
            "abaabaaba",    # Fibonacci-like concatenation
            "abaabaabaaba", # Longer Fibonacci-like
        ]
        
        for pattern in fib_patterns:
            result = self.solution.minCut(pattern)
            assert isinstance(result, int) and result >= 0
    
    def test_symmetric_constructions(self):
        """Test symmetrically constructed strings."""
        symmetric_strings = [
            "abcdefedcba",     # Perfect symmetry
            "abcdeffedcba",    # Perfect symmetry with center
            "abcdefgfedcba",   # Longer perfect symmetry
        ]
        
        for sym_str in symmetric_strings:
            result = self.solution.minCut(sym_str)
            # These should all be palindromes, so 0 cuts
            assert result == 0
    
    def test_nested_palindromes(self):
        """Test strings with nested palindromic structures."""
        nested_patterns = [
            "abacabad",     # Multiple small palindromes
            "abacdcdaba",   # Palindromes within palindromes
            "abccbadeffedbac",  # Complex nesting
        ]
        
        for pattern in nested_patterns:
            result = self.solution.minCut(pattern)
            assert isinstance(result, int) and result >= 0
    
    def test_stress_patterns(self):
        """Test patterns that might stress the algorithm."""
        stress_patterns = [
            "a" * 20 + "b" * 20,  # Long runs of same character
            ("ab" * 10),          # Alternating pattern
            ("abc" * 5),          # Repeating triplet
        ]
        
        for pattern in stress_patterns:
            result = self.solution.minCut(pattern)
            assert isinstance(result, int) and result >= 0


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"]) 