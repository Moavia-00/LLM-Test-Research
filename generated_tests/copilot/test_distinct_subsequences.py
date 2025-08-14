"""
Comprehensive pytest unit tests for LeetCode Problem 115: Distinct Subsequences

This test suite provides complete coverage of all code paths, edge cases,
and boundary conditions for the numDistinct method.
"""

import pytest
import time
from leetcode_problems.distinct_subsequences import Solution


class TestDistinctSubsequences:
    """Test class for the Distinct Subsequences solution."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    # ==================== BASIC FUNCTIONALITY TESTS ====================
    
    def test_basic_example_rabbbit_rabbit(self):
        """Test the classic example: 'rabbbit' and 'rabbit'."""
        s = "rabbbit"
        t = "rabbit"
        expected = 3
        result = self.solution.numDistinct(s, t)
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_basic_example_babgbag_bag(self):
        """Test another classic example: 'babgbag' and 'bag'."""
        s = "babgbag"
        t = "bag"
        expected = 5
        result = self.solution.numDistinct(s, t)
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_single_character_match(self):
        """Test single character strings that match."""
        s = "a"
        t = "a"
        expected = 1
        result = self.solution.numDistinct(s, t)
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_single_character_no_match(self):
        """Test single character strings that don't match."""
        s = "a"
        t = "b"
        expected = 0
        result = self.solution.numDistinct(s, t)
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_repeated_characters_simple(self):
        """Test simple case with repeated characters."""
        s = "aaa"
        t = "aa"
        expected = 3  # aa, aa, aa (3 ways to pick 2 'a's from 3 'a's)
        result = self.solution.numDistinct(s, t)
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_multiple_occurrences_complex(self):
        """Test complex case with multiple character occurrences."""
        s = "abcabc"
        t = "abc"
        expected = 4  # abc(---), ab(-)c, a(-)bc, (---)abc
        result = self.solution.numDistinct(s, t)
        assert result == expected, f"Expected {expected}, got {result}"
    
    # ==================== EDGE CASES AND BOUNDARY CONDITIONS ====================
    
    def test_empty_strings_both(self):
        """Test when both strings are empty."""
        s = ""
        t = ""
        expected = 1  # Empty subsequence of empty string
        result = self.solution.numDistinct(s, t)
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_empty_target_string(self):
        """Test when target string is empty but source is not."""
        s = "abc"
        t = ""
        expected = 1  # Empty subsequence always exists
        result = self.solution.numDistinct(s, t)
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_empty_source_string(self):
        """Test when source string is empty but target is not."""
        s = ""
        t = "a"
        expected = 0  # No way to form non-empty subsequence from empty string
        result = self.solution.numDistinct(s, t)
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_target_longer_than_source(self):
        """Test when target string is longer than source string."""
        s = "ab"
        t = "abc"
        expected = 0  # Impossible to form longer subsequence
        result = self.solution.numDistinct(s, t)
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_target_much_longer_than_source(self):
        """Test when target string is significantly longer than source string."""
        s = "a"
        t = "abcdefghijklmnop"
        expected = 0
        result = self.solution.numDistinct(s, t)
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_equal_length_strings_match(self):
        """Test equal length strings that match exactly."""
        s = "hello"
        t = "hello"
        expected = 1
        result = self.solution.numDistinct(s, t)
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_equal_length_strings_no_match(self):
        """Test equal length strings that don't match."""
        s = "hello"
        t = "world"
        expected = 0
        result = self.solution.numDistinct(s, t)
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_no_common_characters(self):
        """Test strings with no common characters."""
        s = "abcdef"
        t = "xyz"
        expected = 0
        result = self.solution.numDistinct(s, t)
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_all_same_characters_source(self):
        """Test source string with all same characters."""
        s = "aaaa"
        t = "aa"
        expected = 6  # C(4,2) = 6 ways to choose 2 from 4
        result = self.solution.numDistinct(s, t)
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_all_same_characters_both(self):
        """Test both strings with all same characters."""
        s = "aaaa"
        t = "aaa"
        expected = 4  # C(4,3) = 4 ways to choose 3 from 4
        result = self.solution.numDistinct(s, t)
        assert result == expected, f"Expected {expected}, got {result}"
    
    # ==================== COMPLEX PATTERN TESTS ====================
    
    def test_interleaved_pattern(self):
        """Test complex interleaved pattern."""
        s = "abacadaeaf"
        t = "aaa"
        expected = 10  # Multiple ways to pick 3 'a's from the source
        result = self.solution.numDistinct(s, t)
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_palindrome_pattern(self):
        """Test palindromic patterns."""
        s = "abacaba"
        t = "aba"
        expected = 6  # Multiple 'aba' subsequences possible
        result = self.solution.numDistinct(s, t)
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_alternating_pattern(self):
        """Test alternating character patterns."""
        s = "ababab"
        t = "ab"
        expected = 6  # Multiple ways to pick 'a' then 'b'
        result = self.solution.numDistinct(s, t)
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_nested_subsequences(self):
        """Test nested subsequence patterns."""
        s = "abcdefghijklmnop"
        t = "ace"
        expected = 1  # Only one way: positions 0, 2, 4
        result = self.solution.numDistinct(s, t)
        assert result == expected, f"Expected {expected}, got {result}"
    
    # ==================== PERFORMANCE TESTS ====================
    
    def test_performance_large_strings_worst_case(self):
        """Test performance with large strings in worst-case scenario."""
        # Create strings that would cause maximum computation
        s = "a" * 50 + "b"
        t = "a" * 25 + "b"
        
        start_time = time.time()
        result = self.solution.numDistinct(s, t)
        end_time = time.time()
        
        # Should complete within reasonable time (< 1 second)
        assert end_time - start_time < 1.0, "Performance test failed: took too long"
        # Result should be reasonable (binomial coefficient)
        assert result > 0, f"Expected positive result, got {result}"
    
    def test_performance_medium_complexity(self):
        """Test performance with medium complexity input."""
        s = "abcdefghij" * 3  # 30 characters
        t = "ace" * 2  # 6 characters
        
        start_time = time.time()
        result = self.solution.numDistinct(s, t)
        end_time = time.time()
        
        assert end_time - start_time < 0.5, "Performance test failed: took too long"
        assert isinstance(result, int), "Result should be an integer"
        assert result >= 0, "Result should be non-negative"
    
    # ==================== MATHEMATICAL EDGE CASES ====================
    
    def test_binomial_coefficient_pattern(self):
        """Test pattern that results in binomial coefficient."""
        # 5 'a's, choose 3 = C(5,3) = 10
        s = "aaaaa"
        t = "aaa"
        expected = 10
        result = self.solution.numDistinct(s, t)
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_zero_result_partial_match(self):
        """Test case where partial match exists but full match doesn't."""
        s = "abc"
        t = "ac"
        expected = 1  # One way: positions 0, 2
        result = self.solution.numDistinct(s, t)
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_zero_result_no_partial_match(self):
        """Test case where no partial match exists."""
        s = "abc"
        t = "def"
        expected = 0
        result = self.solution.numDistinct(s, t)
        assert result == expected, f"Expected {expected}, got {result}"
    
    # ==================== STRING TYPE AND CHARACTER TESTS ====================
    
    def test_special_characters(self):
        """Test with special characters."""
        s = "a!b@c#"
        t = "a!c"
        expected = 1
        result = self.solution.numDistinct(s, t)
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_numeric_characters(self):
        """Test with numeric characters."""
        s = "1213141"
        t = "121"
        expected = 3  # Three ways to form "121"
        result = self.solution.numDistinct(s, t)
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_mixed_case_characters(self):
        """Test with mixed case characters (case sensitive)."""
        s = "AbAbAb"
        t = "AAA"
        expected = 1  # Only one way to get three uppercase A's
        result = self.solution.numDistinct(s, t)
        assert result == expected, f"Expected {expected}, got {result}"
    
    # ==================== REGRESSION TESTS ====================
    
    def test_regression_off_by_one_errors(self):
        """Test for potential off-by-one errors in indexing."""
        test_cases = [
            ("a", "a", 1),
            ("ab", "a", 1),
            ("ab", "b", 1),
            ("abc", "bc", 1),
            ("abc", "ac", 1),
        ]
        
        for s, t, expected in test_cases:
            result = self.solution.numDistinct(s, t)
            assert result == expected, f"Regression test failed for s='{s}', t='{t}': expected {expected}, got {result}"
    
    def test_regression_dp_initialization(self):
        """Test for correct DP table initialization."""
        # This test ensures the base cases are handled correctly
        s = "any"
        t = ""
        expected = 1  # Empty string is always a subsequence
        result = self.solution.numDistinct(s, t)
        assert result == expected, f"DP initialization test failed: expected {expected}, got {result}"
    
    # ==================== STRESS TESTS ====================
    
    def test_stress_many_duplicates(self):
        """Stress test with many duplicate characters."""
        s = "a" * 20
        t = "a" * 10
        # This should be C(20, 10) = 184,756
        expected = 184756
        result = self.solution.numDistinct(s, t)
        assert result == expected, f"Stress test failed: expected {expected}, got {result}"
    
    def test_stress_alternating_long(self):
        """Stress test with long alternating pattern."""
        s = "ab" * 15  # "ababab..." 30 chars total
        t = "ab" * 5   # "ababab..." 10 chars total
        
        result = self.solution.numDistinct(s, t)
        # Should be a large number but finish quickly
        assert result > 0, f"Stress test failed: expected positive result, got {result}"
        assert isinstance(result, int), "Result should be an integer"


# ==================== PARAMETRIZED TESTS ====================

class TestDistinctSubsequencesParametrized:
    """Parametrized tests for comprehensive coverage."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    @pytest.mark.parametrize("s,t,expected", [
        # Basic cases
        ("", "", 1),
        ("a", "", 1),
        ("", "a", 0),
        ("a", "a", 1),
        ("a", "b", 0),
        
        # LeetCode examples
        ("rabbbit", "rabbit", 3),
        ("babgbag", "bag", 5),
        
        # Edge cases
        ("abc", "def", 0),
        ("aaa", "aa", 3),
        ("aaaa", "aa", 6),
        
        # Complex cases
        ("abcabc", "abc", 4),
        ("adbdadeecadeadeccaeaabdabdbcdabddddabcaaadbabaaedabaabbaaaaaaababadaaacbdcabcadbabbcdaacbbcdacdcaaccdddacbcdcabcbadbddbab", "bccdcdd", 214198),
    ])
    def test_parametrized_cases(self, s, t, expected):
        """Test multiple cases using parametrization."""
        result = self.solution.numDistinct(s, t)
        assert result == expected, f"Failed for s='{s}', t='{t}': expected {expected}, got {result}"


# ==================== PROPERTY-BASED TESTS ====================

class TestDistinctSubsequencesProperties:
    """Property-based tests to verify algorithmic properties."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_property_empty_target_always_one(self):
        """Property: empty target string should always return 1."""
        test_sources = ["", "a", "ab", "abc", "abcdef"]
        for s in test_sources:
            result = self.solution.numDistinct(s, "")
            assert result == 1, f"Empty target property failed for source '{s}'"
    
    def test_property_impossible_cases_return_zero(self):
        """Property: impossible cases should return 0."""
        impossible_cases = [
            ("", "a"),
            ("a", "ab"),
            ("ab", "abc"),
            ("short", "verylongstring"),
        ]
        for s, t in impossible_cases:
            result = self.solution.numDistinct(s, t)
            assert result == 0, f"Impossible case property failed for s='{s}', t='{t}'"
    
    def test_property_identical_strings_return_one(self):
        """Property: identical strings should return 1."""
        identical_strings = ["", "a", "ab", "abc", "hello", "world"]
        for string in identical_strings:
            result = self.solution.numDistinct(string, string)
            assert result == 1, f"Identical strings property failed for '{string}'"
    
    def test_property_result_non_negative(self):
        """Property: result should always be non-negative."""
        test_cases = [
            ("", ""),
            ("a", "b"),
            ("abc", "def"),
            ("hello", "world"),
            ("rabbbit", "rabbit"),
        ]
        for s, t in test_cases:
            result = self.solution.numDistinct(s, t)
            assert result >= 0, f"Non-negative property failed for s='{s}', t='{t}': got {result}"


if __name__ == "__main__":
    # Run the tests
    pytest.main([__file__, "-v"])
