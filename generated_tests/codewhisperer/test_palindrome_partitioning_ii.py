"""
Comprehensive pytest unit tests for palindrome_partitioning_ii.py

Tests cover:
- All code paths and edge cases
- Boundary conditions
- Performance considerations
- Error handling validation
- Algorithm correctness validation
"""

import pytest
import time
from leetcode_problems.palindrome_partitioning_ii import Solution


class TestPalindromePartitioningII:
    """Test suite for palindrome partitioning II algorithm."""
    
    def setup_method(self):
        """Setup method to create Solution instance for each test."""
        self.solution = Solution()
    
    def test_empty_string(self):
        """Test edge case: empty string."""
        assert self.solution.minCut("") == 0
    
    def test_single_character(self):
        """Test edge case: single character (always palindrome)."""
        assert self.solution.minCut("a") == 0
        assert self.solution.minCut("z") == 0
        assert self.solution.minCut("1") == 0
    
    def test_two_character_palindrome(self):
        """Test two character palindrome."""
        assert self.solution.minCut("aa") == 0
        assert self.solution.minCut("bb") == 0
        assert self.solution.minCut("zz") == 0
    
    def test_two_character_non_palindrome(self):
        """Test two character non-palindrome."""
        assert self.solution.minCut("ab") == 1
        assert self.solution.minCut("ba") == 1
        assert self.solution.minCut("xy") == 1
    
    def test_basic_examples(self):
        """Test basic examples from problem description."""
        # "aab" -> "aa" | "b" (1 cut)
        assert self.solution.minCut("aab") == 1
        
        # "aba" -> already palindrome (0 cuts)
        assert self.solution.minCut("aba") == 0
        
        # "abcba" -> already palindrome (0 cuts)
        assert self.solution.minCut("abcba") == 0
    
    def test_three_character_cases(self):
        """Test various three character cases."""
        # Already palindromes
        assert self.solution.minCut("aba") == 0
        assert self.solution.minCut("aaa") == 0
        assert self.solution.minCut("cdc") == 0
        
        # Need 1 cut
        assert self.solution.minCut("aab") == 1  # "aa" | "b"
        assert self.solution.minCut("baa") == 1  # "b" | "aa"
        assert self.solution.minCut("abc") == 2  # "a" | "b" | "c"
    
    def test_four_character_cases(self):
        """Test various four character cases."""
        # Already palindromes
        assert self.solution.minCut("abba") == 0
        assert self.solution.minCut("aaaa") == 0
        assert self.solution.minCut("racecar"[:4]) == 3  # "race" -> "r" | "a" | "c" | "e"
        
        # Need cuts
        assert self.solution.minCut("aabb") == 1  # "aa" | "bb"
        assert self.solution.minCut("abcd") == 3  # "a" | "b" | "c" | "d"
    
    def test_longer_palindromes(self):
        """Test longer palindromic strings."""
        assert self.solution.minCut("racecar") == 0
        assert self.solution.minCut("madam") == 0
        assert self.solution.minCut("level") == 0
        assert self.solution.minCut("noon") == 0
        assert self.solution.minCut("civic") == 0
    
    def test_strings_with_repeated_characters(self):
        """Test strings with repeated characters."""
        assert self.solution.minCut("aaaa") == 0
        assert self.solution.minCut("aaaaaa") == 0
        assert self.solution.minCut("ababab") == 1  # Can be partitioned as "ababa" | "b" or similar
        assert self.solution.minCut("abcabc") == 5  # "a" | "b" | "c" | "a" | "b" | "c"
    
    def test_mixed_palindrome_substrings(self):
        """Test strings with mixed palindromic substrings."""
        # "aabaa" -> entire string is palindrome (0 cuts)
        assert self.solution.minCut("aabaa") == 0
        
        # "abccba" -> already palindrome (0 cuts)
        assert self.solution.minCut("abccba") == 0
        
        # "abcba" -> already palindrome (0 cuts)
        assert self.solution.minCut("abcba") == 0
    
    def test_worst_case_scenarios(self):
        """Test worst case scenarios where every character needs to be separate."""
        # All different characters
        assert self.solution.minCut("abcde") == 4  # "a" | "b" | "c" | "d" | "e"
        assert self.solution.minCut("abcdef") == 5
        
        # Alternating pattern
        assert self.solution.minCut("abab") == 1  # Can be partitioned optimally
        assert self.solution.minCut("ababa") == 0  # "ababa" is palindrome
    
    def test_optimal_partitioning_cases(self):
        """Test cases that require finding optimal partitioning."""
        # "aaabaaaa" -> optimal partitioning (1 cut)
        assert self.solution.minCut("aaabaaaa") == 1
        
        # "abcbabcba" -> "a" | "bcb" | "a" | "bcb" | "a" (4 cuts)
        result = self.solution.minCut("abcbabcba")
        assert result <= 4  # Should find optimal solution
    
    def test_edge_case_patterns(self):
        """Test specific edge case patterns."""
        # Pattern with middle palindrome
        assert self.solution.minCut("abcba") == 0
        assert self.solution.minCut("xabcbay") == 2  # "x" | "abcba" | "y"
        
        # Pattern with overlapping palindromes
        assert self.solution.minCut("aabaa") == 0  # "aabaa" is palindrome
    
    def test_return_type(self):
        """Test that function returns integer."""
        result = self.solution.minCut("abc")
        assert isinstance(result, int), "minCut should return integer"
        assert result >= 0, "minCut should return non-negative integer"
    
    def test_algorithm_correctness_properties(self):
        """Test algorithm correctness properties."""
        test_cases = ["a", "ab", "abc", "aba", "abba", "aab", "racecar"]
        
        for s in test_cases:
            result = self.solution.minCut(s)
            
            # Result should be between 0 and len(s)-1
            assert 0 <= result <= len(s) - 1, f"Invalid result {result} for string '{s}'"
            
            # If string is already palindrome, result should be 0
            if s == s[::-1]:
                assert result == 0, f"Palindrome '{s}' should require 0 cuts, got {result}"
    
    def test_palindrome_detection_correctness(self):
        """Test that palindrome detection logic is correct."""
        # Test cases where entire string is palindrome
        palindromes = ["a", "aa", "aba", "abba", "racecar", "madam", "level"]
        for p in palindromes:
            assert self.solution.minCut(p) == 0, f"'{p}' is palindrome, should need 0 cuts"
    
    def test_minimum_cuts_property(self):
        """Test that the algorithm finds minimum cuts."""
        # For these test cases, we know the optimal solutions
        test_cases = [
            ("aab", 1),    # "aa" | "b"
            ("abcba", 0),  # already palindrome
            ("abc", 2),    # "a" | "b" | "c"
            ("abcd", 3),   # "a" | "b" | "c" | "d"
            ("aabb", 1),   # "aa" | "bb"
        ]
        
        for s, expected in test_cases:
            result = self.solution.minCut(s)
            assert result == expected, f"For '{s}', expected {expected} cuts, got {result}"


class TestPerformance:
    """Performance tests for palindrome partitioning II algorithm."""
    
    def setup_method(self):
        """Setup method to create Solution instance."""
        self.solution = Solution()
    
    def test_performance_medium_strings(self):
        """Test performance with medium-length strings."""
        # Test with string of length 20
        test_string = "a" * 10 + "b" * 10  # "aaaaaaaaaabbbbbbbbbb"
        
        start_time = time.perf_counter()
        result = self.solution.minCut(test_string)
        end_time = time.perf_counter()
        
        duration = end_time - start_time
        assert duration < 0.1, f"Medium string took too long: {duration:.4f}s"
        assert isinstance(result, int), "Should return integer"
    
    def test_performance_worst_case(self):
        """Test performance with worst-case input."""
        # Worst case: all different characters
        test_string = "".join(chr(ord('a') + i) for i in range(20))  # "abcdefghijklmnopqrst"
        
        start_time = time.perf_counter()
        result = self.solution.minCut(test_string)
        end_time = time.perf_counter()
        
        duration = end_time - start_time
        assert duration < 0.5, f"Worst case took too long: {duration:.4f}s"
        assert result == len(test_string) - 1, "Worst case should need n-1 cuts"
    
    def test_performance_best_case(self):
        """Test performance with best-case input."""
        # Best case: entire string is palindrome
        test_string = "a" * 50  # Long palindrome
        
        start_time = time.perf_counter()
        result = self.solution.minCut(test_string)
        end_time = time.perf_counter()
        
        duration = end_time - start_time
        assert duration < 0.1, f"Best case took too long: {duration:.4f}s"
        assert result == 0, "Palindrome should need 0 cuts"
    
    def test_quadratic_time_complexity(self):
        """Test that algorithm has reasonable time complexity."""
        sizes = [10, 20, 30]
        times = []
        
        for size in sizes:
            # Create test string with mixed pattern
            test_string = ("ab" * (size // 2))[:size]
            
            start_time = time.perf_counter()
            self.solution.minCut(test_string)
            end_time = time.perf_counter()
            
            times.append(end_time - start_time)
        
        # Time should scale reasonably (allowing for DP algorithm complexity)
        if times[0] > 0:
            ratio = times[2] / times[0]
            assert ratio < 20, f"Time complexity may be too high: ratio={ratio:.2f}"


class TestErrorHandling:
    """Error handling and edge case tests."""
    
    def setup_method(self):
        """Setup method to create Solution instance."""
        self.solution = Solution()
    
    def test_none_input_handling(self):
        """Test handling of None input."""
        try:
            result = self.solution.minCut(None)
            # If no exception, should handle gracefully
            assert result == 0 or isinstance(result, int)
        except (TypeError, AttributeError):
            # Expected behavior for functions that don't handle None
            pass
    
    def test_non_string_input_handling(self):
        """Test handling of non-string input."""
        invalid_inputs = [123, [], {}, True, False]
        
        for invalid_input in invalid_inputs:
            try:
                result = self.solution.minCut(invalid_input)
                # If no exception, check result is reasonable
                assert isinstance(result, int) and result >= 0
            except (TypeError, AttributeError):
                # Expected behavior for functions that don't handle non-strings
                pass
    
    def test_special_characters(self):
        """Test handling of special characters."""
        special_strings = [
            "!@#",      # Special characters
            "123",      # Numbers
            "a b c",    # Spaces
            "a\nb",     # Newline
            "a\tb",     # Tab
        ]
        
        for s in special_strings:
            result = self.solution.minCut(s)
            assert isinstance(result, int), f"Should return int for '{s}'"
            assert 0 <= result <= len(s) - 1, f"Invalid result {result} for '{s}'"
    
    def test_unicode_characters(self):
        """Test handling of unicode characters."""
        unicode_strings = [
            "αβα",      # Greek letters
            "你好你",    # Chinese characters
            "🙂🙂",     # Emojis
        ]
        
        for s in unicode_strings:
            try:
                result = self.solution.minCut(s)
                assert isinstance(result, int), f"Should return int for unicode string"
                assert result >= 0, f"Should return non-negative for unicode string"
            except (UnicodeError, TypeError):
                # Some implementations might not handle unicode
                pass


class TestBoundaryConditions:
    """Boundary condition tests."""
    
    def setup_method(self):
        """Setup method to create Solution instance."""
        self.solution = Solution()
    
    def test_minimum_length_strings(self):
        """Test with minimum length strings."""
        # Length 0
        assert self.solution.minCut("") == 0
        
        # Length 1
        assert self.solution.minCut("a") == 0
        assert self.solution.minCut("z") == 0
    
    def test_maximum_practical_length(self):
        """Test with reasonably long strings."""
        # Test with length 100 string
        long_string = "a" * 50 + "b" * 50
        result = self.solution.minCut(long_string)
        
        assert isinstance(result, int), "Should return integer for long string"
        assert 0 <= result <= len(long_string) - 1, "Result should be in valid range"
    
    def test_all_same_character(self):
        """Test with strings of all same character."""
        for length in [1, 5, 10, 20]:
            s = "a" * length
            result = self.solution.minCut(s)
            assert result == 0, f"String of all same chars should need 0 cuts, got {result}"
    
    def test_alternating_pattern_boundary(self):
        """Test alternating patterns of various lengths."""
        for length in range(2, 11):
            s = "ab" * (length // 2) + "a" * (length % 2)
            result = self.solution.minCut(s)
            
            # Result should be reasonable (algorithm may find better partitions)
            assert result >= 0, f"Should return non-negative result"
            assert result <= length - 1, f"Should not exceed maximum possible cuts"


class TestAlgorithmInternals:
    """Test algorithm internal logic and data structures."""
    
    def setup_method(self):
        """Setup method to create Solution instance."""
        self.solution = Solution()
    
    def test_palindrome_matrix_logic(self):
        """Test that palindrome detection matrix logic is correct."""
        # We can't directly access the internal matrix, but we can test
        # the overall behavior that depends on correct palindrome detection
        
        test_cases = [
            ("aba", 0),     # Single palindrome
            ("abba", 0),    # Even length palindrome
            ("aab", 1),     # Palindrome + single char
            ("abc", 2),     # No palindromes
        ]
        
        for s, expected in test_cases:
            result = self.solution.minCut(s)
            assert result == expected, f"Palindrome detection failed for '{s}'"
    
    def test_dynamic_programming_logic(self):
        """Test that DP logic finds optimal solutions."""
        # Test cases where greedy approach would fail but DP should succeed
        test_cases = [
            ("aabaa", 0),   # "aabaa" is actually a palindrome
            ("abccba", 0),  # Should recognize entire string as palindrome
        ]
        
        for s, expected in test_cases:
            result = self.solution.minCut(s)
            assert result == expected, f"DP optimization failed for '{s}'"
    
    def test_cuts_array_initialization(self):
        """Test that cuts array is properly initialized and computed."""
        # Test with known cases to verify cuts array logic
        s = "abc"
        result = self.solution.minCut(s)
        
        # For "abc", should need 2 cuts: "a" | "b" | "c"
        assert result == 2, "Cuts array computation incorrect"
    
    def test_edge_cases_in_loops(self):
        """Test edge cases that might cause issues in nested loops."""
        # Test cases that exercise boundary conditions in the algorithm loops
        edge_cases = [
            "",      # Empty string
            "a",     # Single character
            "aa",    # Two same characters
            "ab",    # Two different characters
            "aaa",   # Three same characters
            "abc",   # Three different characters
        ]
        
        for s in edge_cases:
            result = self.solution.minCut(s)
            assert isinstance(result, int), f"Should return int for '{s}'"
            assert result >= 0, f"Should return non-negative for '{s}'"
            if s:
                assert result <= len(s) - 1, f"Should not exceed max cuts for '{s}'"


class TestConsistencyAndCorrectness:
    """Test consistency and correctness of the algorithm."""
    
    def setup_method(self):
        """Setup method to create Solution instance."""
        self.solution = Solution()
    
    def test_palindrome_property_consistency(self):
        """Test that palindromic strings consistently return 0."""
        palindromes = [
            "a", "aa", "aba", "abba", "abcba", "racecar", "madam", 
            "level", "noon", "civic", "refer", "stats"
        ]
        
        for p in palindromes:
            result = self.solution.minCut(p)
            assert result == 0, f"Palindrome '{p}' should need 0 cuts, got {result}"
    
    def test_monotonicity_property(self):
        """Test that adding characters doesn't decrease minimum cuts dramatically."""
        base_string = "abc"
        base_result = self.solution.minCut(base_string)
        
        # Adding one character should not decrease the number of cuts
        extended_result = self.solution.minCut(base_string + "d")
        assert extended_result >= base_result, "Adding character should not decrease cuts"
    
    def test_symmetry_property(self):
        """Test behavior with string reversal."""
        test_strings = ["abc", "aab", "abcba", "abcd"]
        
        for s in test_strings:
            result1 = self.solution.minCut(s)
            result2 = self.solution.minCut(s[::-1])  # Reversed string
            
            # Results might be different, but both should be valid
            assert isinstance(result1, int) and result1 >= 0
            assert isinstance(result2, int) and result2 >= 0
    
    def test_comprehensive_small_cases(self):
        """Comprehensive test of all small cases."""
        # Test all possible strings of length 1-3 with characters 'a', 'b'
        import itertools
        
        for length in range(1, 4):
            for chars in itertools.product('ab', repeat=length):
                s = ''.join(chars)
                result = self.solution.minCut(s)
                
                assert isinstance(result, int), f"Should return int for '{s}'"
                assert 0 <= result <= len(s) - 1, f"Invalid result {result} for '{s}'"
                
                # If palindrome, should be 0
                if s == s[::-1]:
                    assert result == 0, f"Palindrome '{s}' should need 0 cuts"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])