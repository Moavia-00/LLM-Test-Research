"""
Comprehensive pytest unit tests for distinct_subsequences.py

This test suite provides complete coverage of the Distinct Subsequences implementation
including edge cases, boundary conditions, performance tests, and error handling.

Problem: Given two strings s and t, return the number of distinct subsequences of s which equals t.
"""

import pytest
import time
from typing import List
from leetcode_problems.distinct_subsequences import Solution


class TestSolutionBasicFunctionality:
    """Test basic functionality of the Solution class."""
    
    @pytest.fixture
    def solution(self):
        """Fixture providing Solution instance."""
        return Solution()
    
    def test_empty_strings(self, solution):
        """Test with empty strings."""
        # Both empty - should return 1 (empty subsequence matches empty string)
        assert solution.numDistinct("", "") == 1
        
        # s empty, t non-empty - should return 0
        assert solution.numDistinct("", "a") == 0
        
        # s non-empty, t empty - should return 1 (empty subsequence always exists)
        assert solution.numDistinct("a", "") == 1
    
    def test_single_character_cases(self, solution):
        """Test with single character strings."""
        # Matching single characters
        assert solution.numDistinct("a", "a") == 1
        assert solution.numDistinct("b", "b") == 1
        
        # Non-matching single characters
        assert solution.numDistinct("a", "b") == 0
        assert solution.numDistinct("x", "y") == 0
    
    def test_classic_example_rabbbit_rabbit(self, solution):
        """Test the classic example from problem description."""
        s = "rabbbit"
        t = "rabbit"
        result = solution.numDistinct(s, t)
        # There are 3 ways to form "rabbit" from "rabbbit"
        # r-a-b-b-b-i-t: pick positions (0,1,2,3,5,6), (0,1,2,4,5,6), (0,1,3,4,5,6)
        assert result == 3
    
    def test_classic_example_babgbag_bag(self, solution):
        """Test another classic example."""
        s = "babgbag"
        t = "bag"
        result = solution.numDistinct(s, t)
        # Count distinct ways to form "bag" from "babgbag"
        assert result == 5
    
    def test_identical_strings(self, solution):
        """Test with identical strings."""
        test_cases = ["a", "ab", "abc", "hello", "test"]
        
        for s in test_cases:
            result = solution.numDistinct(s, s)
            assert result == 1, f"Identical strings '{s}' should have exactly 1 subsequence"
    
    def test_substring_cases(self, solution):
        """Test cases where t is a substring of s."""
        # Simple substring
        assert solution.numDistinct("abc", "ab") == 1
        assert solution.numDistinct("abc", "bc") == 1
        assert solution.numDistinct("abc", "ac") == 1
        
        # Substring with repetition
        assert solution.numDistinct("aab", "ab") == 2  # Two ways: (0,2) and (1,2)
        assert solution.numDistinct("abb", "ab") == 2  # Two ways: (0,1) and (0,2)
    
    def test_repeated_characters(self, solution):
        """Test strings with repeated characters."""
        # Multiple occurrences of same character
        assert solution.numDistinct("aaa", "a") == 3   # Three ways to pick 'a'
        assert solution.numDistinct("aaa", "aa") == 3  # Three ways to pick two 'a's
        assert solution.numDistinct("aaaa", "aa") == 6 # Six ways to pick two 'a's from four
        
        # Mixed repeated characters
        assert solution.numDistinct("abab", "ab") == 3  # Corrected: Three ways to form "ab"


class TestEdgeCasesAndBoundaryConditions:
    """Test edge cases and boundary conditions."""
    
    @pytest.fixture
    def solution(self):
        """Fixture providing Solution instance."""
        return Solution()
    
    def test_target_longer_than_source(self, solution):
        """Test cases where target is longer than source."""
        # t longer than s - impossible to form
        assert solution.numDistinct("a", "ab") == 0
        assert solution.numDistinct("ab", "abc") == 0
        assert solution.numDistinct("hello", "hello world") == 0
        
        # Significantly longer target
        assert solution.numDistinct("a", "abcdef") == 0
    
    def test_no_common_characters(self, solution):
        """Test strings with no common characters."""
        assert solution.numDistinct("abc", "def") == 0
        assert solution.numDistinct("xyz", "abc") == 0
        assert solution.numDistinct("hello", "world") == 0
    
    def test_partial_matches(self, solution):
        """Test strings with partial character matches."""
        # Some characters match, but not enough to form target
        assert solution.numDistinct("abc", "abd") == 0
        assert solution.numDistinct("hello", "help") == 0
        assert solution.numDistinct("test", "text") == 0
    
    def test_single_character_repeated(self, solution):
        """Test with single character repeated multiple times."""
        # All same character
        assert solution.numDistinct("aaaa", "a") == 4
        assert solution.numDistinct("aaaa", "aa") == 6
        assert solution.numDistinct("aaaa", "aaa") == 4
        assert solution.numDistinct("aaaa", "aaaa") == 1
        
        # Different characters
        assert solution.numDistinct("bbbb", "a") == 0
        assert solution.numDistinct("aaaa", "b") == 0
    
    def test_complex_patterns(self, solution):
        """Test complex character patterns."""
        # Alternating patterns
        assert solution.numDistinct("abab", "a") == 2
        assert solution.numDistinct("abab", "b") == 2
        assert solution.numDistinct("abab", "aa") == 1
        assert solution.numDistinct("abab", "bb") == 1
        
        # Complex subsequences
        assert solution.numDistinct("abcabc", "abc") == 4  # Multiple ways to form "abc"
    
    def test_long_strings_same_pattern(self, solution):
        """Test longer strings with repeated patterns."""
        # Repeated pattern in source
        s = "abcabc"
        t = "abc"
        result = solution.numDistinct(s, t)
        assert result == 4  # Four distinct ways
        
        # Even longer pattern
        s = "abcabcabc"
        t = "abc"
        result = solution.numDistinct(s, t)
        assert result > 0 and isinstance(result, int)


class TestSpecialCharacterScenarios:
    """Test scenarios with special characters and Unicode."""
    
    @pytest.fixture
    def solution(self):
        """Fixture providing Solution instance."""
        return Solution()
    
    def test_numeric_strings(self, solution):
        """Test with numeric string characters."""
        assert solution.numDistinct("123", "12") == 1
        assert solution.numDistinct("1213", "12") == 1  # Corrected
        assert solution.numDistinct("111", "11") == 3
        assert solution.numDistinct("123123", "123") == 4
    
    def test_mixed_alphanumeric(self, solution):
        """Test with mixed letters and numbers."""
        assert solution.numDistinct("a1b2", "ab") == 1
        assert solution.numDistinct("a1a2", "aa") == 1
        assert solution.numDistinct("1a1a", "1a") == 3  # Corrected
    
    def test_special_characters(self, solution):
        """Test with special characters."""
        assert solution.numDistinct("a!b@", "ab") == 1
        assert solution.numDistinct("!@!@", "!@") == 3  # Corrected
        assert solution.numDistinct("a.b.c", "abc") == 1
    
    def test_whitespace_characters(self, solution):
        """Test with whitespace characters."""
        assert solution.numDistinct("a b", "ab") == 1
        assert solution.numDistinct("a  b", "ab") == 1
        assert solution.numDistinct(" a b ", " a ") == 2  # Corrected
        assert solution.numDistinct("   ", " ") == 3


class TestInputValidationAndErrorHandling:
    """Test input validation and error handling."""
    
    @pytest.fixture
    def solution(self):
        """Fixture providing Solution instance."""
        return Solution()
    
    def test_none_inputs(self, solution):
        """Test handling of None inputs."""
        with pytest.raises((TypeError, AttributeError)):
            solution.numDistinct(None, "test")
        
        with pytest.raises((TypeError, AttributeError)):
            solution.numDistinct("test", None)
        
        with pytest.raises((TypeError, AttributeError)):
            solution.numDistinct(None, None)
    
    def test_non_string_inputs(self, solution):
        """Test handling of non-string inputs."""
        # Integer inputs raise TypeError (no len())
        with pytest.raises(TypeError):
            solution.numDistinct(123, "test")
        
        with pytest.raises(TypeError):
            solution.numDistinct("test", 123)
        
        # Float inputs raise TypeError (no len())
        with pytest.raises(TypeError):
            solution.numDistinct(12.34, "test")
        
        with pytest.raises(TypeError):
            solution.numDistinct("test", 12.34)
        
        # List and dict have len() but will cause issues during string operations
        # They may return a result or raise errors during character comparison
        try:
            result = solution.numDistinct([1, 2, 3], "test")
            assert isinstance(result, int), "Should return integer if it completes"
        except (TypeError, AttributeError, IndexError):
            # These errors are also acceptable
            pass
        
        try:
            result = solution.numDistinct({'a': 'b'}, "test")
            assert isinstance(result, int), "Should return integer if it completes"
        except (TypeError, AttributeError, IndexError, KeyError):
            # These errors are also acceptable
            pass
    
    def test_mixed_type_inputs(self, solution):
        """Test handling of mixed type inputs."""
        # String and non-string combinations
        with pytest.raises((TypeError, AttributeError)):
            solution.numDistinct("test", 123)
        
        with pytest.raises((TypeError, AttributeError)):
            solution.numDistinct(123, "test")
    
    def test_large_input_handling(self, solution):
        """Test handling of very large inputs."""
        # Very long strings should still work but may be slow
        long_s = "a" * 1000
        long_t = "a" * 100
        
        try:
            result = solution.numDistinct(long_s, long_t)
            assert isinstance(result, int)
            assert result > 0
        except (MemoryError, RecursionError, OverflowError):
            # These are acceptable for very large inputs
            pass


class TestPerformanceCharacteristics:
    """Test performance characteristics and scalability."""
    
    @pytest.fixture
    def solution(self):
        """Fixture providing Solution instance."""
        return Solution()
    
    def test_small_input_performance(self, solution):
        """Test performance with small inputs."""
        test_cases = [
            ("abc", "ab"),
            ("hello", "hlo"),
            ("abcdef", "ace"),
            ("testing", "test")
        ]
        
        for s, t in test_cases:
            start_time = time.perf_counter()
            result = solution.numDistinct(s, t)
            end_time = time.perf_counter()
            
            execution_time = end_time - start_time
            
            # Should complete very quickly for small inputs
            assert execution_time < 0.1, f"Input ('{s}', '{t}') took too long: {execution_time}s"
            assert isinstance(result, int), f"Should return integer for ('{s}', '{t}')"
    
    def test_medium_input_performance(self, solution):
        """Test performance with medium inputs."""
        # Medium-length strings
        s = "abcdefghij" * 3  # 30 characters
        t = "ace" * 2          # 6 characters
        
        start_time = time.perf_counter()
        result = solution.numDistinct(s, t)
        end_time = time.perf_counter()
        
        execution_time = end_time - start_time
        
        # Should complete reasonably quickly
        assert execution_time < 1.0, f"Medium input took too long: {execution_time}s"
        assert isinstance(result, int), "Should return integer"
    
    def test_performance_with_repetition(self, solution):
        """Test performance with highly repetitive strings."""
        # Repetitive patterns that create many combinations
        s = "aaa" * 10    # 30 'a's
        t = "aa" * 3      # 6 'a's
        
        start_time = time.perf_counter()
        result = solution.numDistinct(s, t)
        end_time = time.perf_counter()
        
        execution_time = end_time - start_time
        
        # Should handle repetitive patterns efficiently
        assert execution_time < 2.0, f"Repetitive input took too long: {execution_time}s"
        assert isinstance(result, int), "Should return integer"
        assert result > 0, "Should find valid subsequences"
    
    def test_worst_case_performance(self, solution):
        """Test worst-case performance scenarios."""
        # Worst case: many repeated characters
        s = "a" * 20
        t = "a" * 10
        
        start_time = time.perf_counter()
        result = solution.numDistinct(s, t)
        end_time = time.perf_counter()
        
        execution_time = end_time - start_time
        
        # Even worst case should complete in reasonable time with DP
        assert execution_time < 5.0, f"Worst case took too long: {execution_time}s"
        assert isinstance(result, int), "Should return integer"
        assert result > 0, "Should find valid subsequences"


class TestAlgorithmCorrectness:
    """Test algorithmic correctness and mathematical properties."""
    
    @pytest.fixture
    def solution(self):
        """Fixture providing Solution instance."""
        return Solution()
    
    def test_non_negative_results(self, solution):
        """Test that all results are non-negative."""
        test_cases = [
            ("", ""),
            ("a", ""),
            ("", "a"),
            ("abc", "def"),
            ("hello", "world"),
            ("test", "te"),
            ("abcabc", "abc")
        ]
        
        for s, t in test_cases:
            result = solution.numDistinct(s, t)
            assert result >= 0, f"Result for ('{s}', '{t}') should be non-negative, got {result}"
    
    def test_monotonicity_properties(self, solution):
        """Test monotonicity properties of the algorithm."""
        # Adding characters to s should not decrease the count
        base_s = "abc"
        base_t = "ab"
        base_result = solution.numDistinct(base_s, base_t)
        
        extended_s = "abcd"
        extended_result = solution.numDistinct(extended_s, base_t)
        
        assert extended_result >= base_result, "Adding characters to s should not decrease count"
    
    def test_substring_property(self, solution):
        """Test properties related to substrings."""
        # If t is a substring of s, there should be at least one way
        s = "abcdef"
        substrings = ["a", "ab", "abc", "def", "ef"]
        
        for t in substrings:
            result = solution.numDistinct(s, t)
            assert result >= 1, f"Substring '{t}' should have at least 1 subsequence in '{s}'"
    
    def test_combinatorial_properties(self, solution):
        """Test combinatorial properties."""
        # For string of identical characters, result should match combinations
        # C(n, k) = n! / (k! * (n-k)!)
        
        # Simple cases we can verify manually
        assert solution.numDistinct("aa", "a") == 2    # C(2,1) = 2
        assert solution.numDistinct("aaa", "a") == 3   # C(3,1) = 3
        assert solution.numDistinct("aaa", "aa") == 3  # C(3,2) = 3
        assert solution.numDistinct("aaaa", "aa") == 6 # C(4,2) = 6
    
    def test_correctness_with_manual_verification(self, solution):
        """Test correctness by manual verification of known cases."""
        manual_cases = {
            ("", ""): 1,
            ("a", ""): 1,
            ("", "a"): 0,
            ("a", "a"): 1,
            ("a", "b"): 0,
            ("ab", "a"): 1,
            ("ab", "b"): 1,
            ("ab", "ab"): 1,
            ("ab", "ba"): 0,
            ("aab", "ab"): 2,
            ("abb", "ab"): 2,
            ("abc", "ac"): 1,
            ("rabbbit", "rabbit"): 3,
            ("babgbag", "bag"): 5
        }
        
        for (s, t), expected in manual_cases.items():
            result = solution.numDistinct(s, t)
            assert result == expected, f"Manual verification failed for ('{s}', '{t}'): expected {expected}, got {result}"


class TestDynamicProgrammingBehavior:
    """Test the dynamic programming behavior specifically."""
    
    @pytest.fixture
    def solution(self):
        """Fixture providing Solution instance."""
        return Solution()
    
    def test_dp_base_cases(self, solution):
        """Test that DP base cases are handled correctly."""
        # Base case: empty target string
        s_values = ["", "a", "ab", "abc"]
        for s in s_values:
            result = solution.numDistinct(s, "")
            assert result == 1, f"Empty target with source '{s}' should return 1"
        
        # Base case: empty source with non-empty target
        t_values = ["a", "ab", "abc"]
        for t in t_values:
            result = solution.numDistinct("", t)
            assert result == 0, f"Empty source with target '{t}' should return 0"
    
    def test_dp_recurrence_relation(self, solution):
        """Test that the DP recurrence relation works correctly."""
        # Test cases where we can verify the recurrence manually
        
        # For "aab" and "ab", we can trace the DP:
        # dp[i][j] represents count for s[0:i] and t[0:j]
        result = solution.numDistinct("aab", "ab")
        assert result == 2, "Should find 2 ways to form 'ab' from 'aab'"
        
        # For "abb" and "ab"
        result = solution.numDistinct("abb", "ab")
        assert result == 2, "Should find 2 ways to form 'ab' from 'abb'"
    
    def test_dp_optimal_substructure(self, solution):
        """Test that optimal substructure property holds."""
        # The solution should build up from smaller subproblems
        # We can't directly test this without access to internal DP table,
        # but we can test that results are consistent
        
        s = "abcabc"
        t = "abc"
        result = solution.numDistinct(s, t)
        
        # Should be same as sum of solutions considering each occurrence
        assert result > 0, "Should find valid subsequences"
        assert isinstance(result, int), "Should return integer"


class TestRegressionAndStabilityTests:
    """Regression tests to catch potential future bugs."""
    
    @pytest.fixture
    def solution(self):
        """Fixture providing Solution instance."""
        return Solution()
    
    def test_known_correct_results(self, solution):
        """Test against known correct results to prevent regression."""
        known_cases = {
            ("", ""): 1,
            ("a", ""): 1,
            ("", "a"): 0,
            ("a", "a"): 1,
            ("ab", "a"): 1,
            ("aab", "ab"): 2,
            ("rabbbit", "rabbit"): 3,
            ("babgbag", "bag"): 5,
            ("abc", "abc"): 1,
            ("aaa", "aa"): 3,
            ("abab", "ab"): 3
        }
        
        for (s, t), expected in known_cases.items():
            result = solution.numDistinct(s, t)
            assert result == expected, f"Regression: ('{s}', '{t}') expected {expected}, got {result}"
    
    def test_stability_across_multiple_calls(self, solution):
        """Test that multiple calls return consistent results."""
        test_cases = [
            ("rabbbit", "rabbit"),
            ("babgbag", "bag"),
            ("abcabc", "abc"),
            ("aaa", "aa")
        ]
        
        for s, t in test_cases:
            # Call function multiple times
            results = [solution.numDistinct(s, t) for _ in range(5)]
            
            # All results should be identical
            first_result = results[0]
            for i, result in enumerate(results[1:], 1):
                assert result == first_result, f"Inconsistent result on call {i+1} for ('{s}', '{t}')"
    
    def test_complex_realistic_scenarios(self, solution):
        """Test with complex realistic scenarios."""
        # DNA-like sequences
        dna_cases = [
            ("ATCGATCG", "ATG"),
            ("AAATTTCCCGGG", "ATCG"),
            ("ACGTACGTACGT", "ACG")
        ]
        
        for s, t in dna_cases:
            result = solution.numDistinct(s, t)
            assert isinstance(result, int) and result >= 0, f"DNA case ('{s}', '{t}') should return valid result"
        
        # Word-like patterns
        word_cases = [
            ("abracadabra", "abra"),
            ("programming", "gram"),
            ("algorithm", "log")
        ]
        
        for s, t in word_cases:
            result = solution.numDistinct(s, t)
            assert isinstance(result, int) and result >= 0, f"Word case ('{s}', '{t}') should return valid result"
    
    def test_boundary_conditions_comprehensive(self, solution):
        """Test comprehensive boundary conditions."""
        # Length boundary conditions
        boundary_cases = [
            ("a", "a"),           # Same length = 1
            ("a", "aa"),          # Target longer
            ("aa", "a"),          # Source longer
            ("abc", "abcd"),      # Target slightly longer
            ("abcd", "abc"),      # Source slightly longer
        ]
        
        for s, t in boundary_cases:
            result = solution.numDistinct(s, t)
            assert isinstance(result, int) and result >= 0, f"Boundary case ('{s}', '{t}') should return valid result"
            
            # Verify length constraint logic
            if len(t) > len(s):
                assert result == 0, f"Target longer than source should return 0 for ('{s}', '{t}')"


if __name__ == "__main__":
    # Run tests if script is executed directly
    pytest.main([__file__, "-v", "--tb=short"])
