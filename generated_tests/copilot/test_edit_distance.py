"""
Comprehensive pytest unit tests for LeetCode Problem 72: Edit Distance

This test suite provides complete coverage of all code paths, edge cases,
and boundary conditions for the minDistance method.
"""

import pytest
import time
from leetcode_problems.edit_distance import Solution


class TestEditDistance:
    """Test class for the Edit Distance solution."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    # ==================== BASIC FUNCTIONALITY TESTS ====================
    
    def test_basic_example_horse_ros(self):
        """Test the classic example: 'horse' to 'ros'."""
        word1 = "horse"
        word2 = "ros"
        expected = 3  # horse -> rorse (replace 'h' with 'r') -> rose (remove 'r') -> ros (remove 'e')
        result = self.solution.minDistance(word1, word2)
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_basic_example_intention_execution(self):
        """Test another classic example: 'intention' to 'execution'."""
        word1 = "intention"
        word2 = "execution"
        expected = 5
        result = self.solution.minDistance(word1, word2)
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_single_character_to_single_character_same(self):
        """Test single character strings that are the same."""
        word1 = "a"
        word2 = "a"
        expected = 0
        result = self.solution.minDistance(word1, word2)
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_single_character_to_single_character_different(self):
        """Test single character strings that are different."""
        word1 = "a"
        word2 = "b"
        expected = 1  # Replace 'a' with 'b'
        result = self.solution.minDistance(word1, word2)
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_identical_strings(self):
        """Test identical strings of various lengths."""
        test_cases = [
            ("", ""),
            ("a", "a"),
            ("ab", "ab"),
            ("abc", "abc"),
            ("hello", "hello"),
            ("programming", "programming"),
        ]
        for word1, word2 in test_cases:
            result = self.solution.minDistance(word1, word2)
            assert result == 0, f"Expected 0 for identical strings '{word1}', got {result}"
    
    # ==================== EDGE CASES AND BOUNDARY CONDITIONS ====================
    
    def test_empty_strings_both(self):
        """Test when both strings are empty."""
        word1 = ""
        word2 = ""
        expected = 0
        result = self.solution.minDistance(word1, word2)
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_empty_to_non_empty(self):
        """Test converting empty string to non-empty string."""
        word1 = ""
        word2 = "abc"
        expected = 3  # Insert 'a', 'b', 'c'
        result = self.solution.minDistance(word1, word2)
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_non_empty_to_empty(self):
        """Test converting non-empty string to empty string."""
        word1 = "abc"
        word2 = ""
        expected = 3  # Delete 'a', 'b', 'c'
        result = self.solution.minDistance(word1, word2)
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_single_character_insertions(self):
        """Test cases requiring only insertions."""
        test_cases = [
            ("", "a", 1),
            ("", "ab", 2),
            ("", "abc", 3),
            ("a", "ab", 1),
            ("a", "abc", 2),
            ("ab", "abc", 1),
        ]
        for word1, word2, expected in test_cases:
            result = self.solution.minDistance(word1, word2)
            assert result == expected, f"Expected {expected} for '{word1}' -> '{word2}', got {result}"
    
    def test_single_character_deletions(self):
        """Test cases requiring only deletions."""
        test_cases = [
            ("a", "", 1),
            ("ab", "", 2),
            ("abc", "", 3),
            ("ab", "a", 1),
            ("abc", "a", 2),
            ("abc", "ab", 1),
        ]
        for word1, word2, expected in test_cases:
            result = self.solution.minDistance(word1, word2)
            assert result == expected, f"Expected {expected} for '{word1}' -> '{word2}', got {result}"
    
    def test_single_character_replacements(self):
        """Test cases requiring only replacements."""
        test_cases = [
            ("a", "b", 1),
            ("ab", "cd", 2),
            ("abc", "def", 3),
            ("hello", "world", 4),  # h->w, e->o, l->r, l->l, o->d
        ]
        for word1, word2, expected in test_cases:
            result = self.solution.minDistance(word1, word2)
            assert result == expected, f"Expected {expected} for '{word1}' -> '{word2}', got {result}"
    
    # ==================== COMPLEX PATTERN TESTS ====================
    
    def test_substring_relationships(self):
        """Test when one string is a substring of another."""
        test_cases = [
            ("abc", "abcdef", 3),  # Insert 'def'
            ("abcdef", "abc", 3),  # Delete 'def'
            ("abc", "xabcy", 2),   # Insert 'x' at start, 'y' at end
            ("xabcy", "abc", 2),   # Delete 'x' and 'y'
        ]
        for word1, word2, expected in test_cases:
            result = self.solution.minDistance(word1, word2)
            assert result == expected, f"Expected {expected} for '{word1}' -> '{word2}', got {result}"
    
    def test_reverse_strings(self):
        """Test converting a string to its reverse."""
        test_cases = [
            ("ab", "ba", 2),      # Replace both
            ("abc", "cba", 2),    # Replace first and last
            ("abcd", "dcba", 4),  # Replace all
        ]
        for word1, word2, expected in test_cases:
            result = self.solution.minDistance(word1, word2)
            assert result == expected, f"Expected {expected} for '{word1}' -> '{word2}', got {result}"
    
    def test_permutation_patterns(self):
        """Test permutations and anagrams."""
        test_cases = [
            ("abc", "bca", 2),    # Rotate right
            ("abc", "cab", 2),    # Rotate left
            ("listen", "silent", 4),  # Anagram
        ]
        for word1, word2, expected in test_cases:
            result = self.solution.minDistance(word1, word2)
            assert result == expected, f"Expected {expected} for '{word1}' -> '{word2}', got {result}"
    
    def test_repeated_characters(self):
        """Test strings with repeated characters."""
        test_cases = [
            ("aaa", "aa", 1),     # Delete one 'a'
            ("aa", "aaa", 1),     # Insert one 'a'
            ("aaa", "bbb", 3),    # Replace all
            ("aaaa", "bbbb", 4),  # Replace all
            ("abab", "baba", 2),  # Complex pattern
        ]
        for word1, word2, expected in test_cases:
            result = self.solution.minDistance(word1, word2)
            assert result == expected, f"Expected {expected} for '{word1}' -> '{word2}', got {result}"
    
    def test_long_common_subsequence(self):
        """Test strings with long common subsequences."""
        test_cases = [
            ("kitten", "sitting", 3),  # Classic example
            ("saturday", "sunday", 3),  # Common subsequence "suday"
        ]
        for word1, word2, expected in test_cases:
            result = self.solution.minDistance(word1, word2)
            assert result == expected, f"Expected {expected} for '{word1}' -> '{word2}', got {result}"
    
    # ==================== PERFORMANCE TESTS ====================
    
    def test_performance_large_strings_similar(self):
        """Test performance with large similar strings."""
        # Create strings that are mostly similar
        word1 = "a" * 100 + "b"
        word2 = "a" * 100 + "c"
        
        start_time = time.time()
        result = self.solution.minDistance(word1, word2)
        end_time = time.time()
        
        assert end_time - start_time < 1.0, "Performance test failed: took too long"
        assert result == 1, f"Expected 1 operation for mostly similar strings, got {result}"
    
    def test_performance_large_strings_different(self):
        """Test performance with large different strings."""
        word1 = "a" * 50
        word2 = "b" * 50
        
        start_time = time.time()
        result = self.solution.minDistance(word1, word2)
        end_time = time.time()
        
        assert end_time - start_time < 1.0, "Performance test failed: took too long"
        assert result == 50, f"Expected 50 operations for completely different strings, got {result}"
    
    def test_performance_medium_complexity(self):
        """Test performance with medium complexity input."""
        word1 = "abcdefghij" * 3  # 30 characters
        word2 = "jihgfedcba" * 3  # 30 characters, reverse pattern
        
        start_time = time.time()
        result = self.solution.minDistance(word1, word2)
        end_time = time.time()
        
        assert end_time - start_time < 0.5, "Performance test failed: took too long"
        assert isinstance(result, int), "Result should be an integer"
        assert result >= 0, "Result should be non-negative"
    
    # ==================== MATHEMATICAL PROPERTIES TESTS ====================
    
    def test_symmetry_property(self):
        """Test that edit distance is symmetric."""
        test_cases = [
            ("abc", "def"),
            ("hello", "world"),
            ("kitten", "sitting"),
            ("", "abc"),
            ("x", ""),
        ]
        for word1, word2 in test_cases:
            result1 = self.solution.minDistance(word1, word2)
            result2 = self.solution.minDistance(word2, word1)
            assert result1 == result2, f"Symmetry failed: '{word1}' -> '{word2}' = {result1}, but '{word2}' -> '{word1}' = {result2}"
    
    def test_triangle_inequality(self):
        """Test triangle inequality property: d(a,c) <= d(a,b) + d(b,c)."""
        test_cases = [
            ("abc", "def", "ghi"),
            ("", "a", "ab"),
            ("cat", "bat", "rat"),
        ]
        for word1, word2, word3 in test_cases:
            d12 = self.solution.minDistance(word1, word2)
            d23 = self.solution.minDistance(word2, word3)
            d13 = self.solution.minDistance(word1, word3)
            assert d13 <= d12 + d23, f"Triangle inequality failed: d('{word1}','{word3}') = {d13} > d('{word1}','{word2}') + d('{word2}','{word3}') = {d12} + {d23}"
    
    def test_zero_distance_only_for_identical(self):
        """Test that zero distance occurs only for identical strings."""
        test_cases = [
            ("", ""),
            ("a", "a"),
            ("hello", "hello"),
            ("same", "same"),
        ]
        for word1, word2 in test_cases:
            result = self.solution.minDistance(word1, word2)
            assert result == 0, f"Expected 0 for identical strings '{word1}', got {result}"
        
        # Test that different strings never give zero distance
        different_cases = [
            ("a", "b"),
            ("", "a"),
            ("hello", "world"),
        ]
        for word1, word2 in different_cases:
            result = self.solution.minDistance(word1, word2)
            assert result > 0, f"Expected positive distance for different strings '{word1}' and '{word2}', got {result}"
    
    # ==================== CHARACTER TYPE TESTS ====================
    
    def test_special_characters(self):
        """Test with special characters."""
        test_cases = [
            ("a!b", "a@b", 1),    # Replace special char
            ("hello!", "hello?", 1),  # Replace punctuation
            ("a b", "ab", 1),     # Remove space
            ("ab", "a b", 1),     # Insert space
        ]
        for word1, word2, expected in test_cases:
            result = self.solution.minDistance(word1, word2)
            assert result == expected, f"Expected {expected} for '{word1}' -> '{word2}', got {result}"
    
    def test_numeric_characters(self):
        """Test with numeric characters."""
        test_cases = [
            ("123", "124", 1),    # Replace last digit
            ("123", "1234", 1),   # Insert digit
            ("1234", "123", 1),   # Delete digit
            ("123", "321", 2),    # Swap first and last
        ]
        for word1, word2, expected in test_cases:
            result = self.solution.minDistance(word1, word2)
            assert result == expected, f"Expected {expected} for '{word1}' -> '{word2}', got {result}"
    
    def test_mixed_case_characters(self):
        """Test with mixed case characters."""
        test_cases = [
            ("Hello", "hello", 1),  # Change case of first letter
            ("HELLO", "hello", 5),  # Change case of all letters
            ("HeLLo", "hello", 3),  # Change case of some letters
        ]
        for word1, word2, expected in test_cases:
            result = self.solution.minDistance(word1, word2)
            assert result == expected, f"Expected {expected} for '{word1}' -> '{word2}', got {result}"
    
    def test_unicode_characters(self):
        """Test with Unicode characters."""
        test_cases = [
            ("café", "cafe", 1),   # Remove accent
            ("naïve", "naive", 1), # Remove diaeresis
            ("α", "a", 1),         # Replace Greek letter
        ]
        for word1, word2, expected in test_cases:
            result = self.solution.minDistance(word1, word2)
            assert result == expected, f"Expected {expected} for '{word1}' -> '{word2}', got {result}"
    
    # ==================== ALGORITHM CORRECTNESS TESTS ====================
    
    def test_all_three_operations_needed(self):
        """Test cases where all three operations (insert, delete, replace) are needed."""
        # "abcd" -> "aec": optimal is 2 operations 
        # Keep 'a', replace 'b' with 'e', delete 'c', replace 'd' with 'c' -> actually just 2 operations needed
        word1 = "abcd"
        word2 = "aec"
        expected = 2
        result = self.solution.minDistance(word1, word2)
        assert result == expected, f"Expected {expected} for mixed operations, got {result}"
    
    def test_optimal_alignment_cases(self):
        """Test cases where optimal alignment is non-trivial."""
        test_cases = [
            ("exponential", "polynomial", 6),  # Complex alignment
            ("distance", "difference", 5),     # Common suffix
            ("prefix", "suffix", 3),           # Different prefix/suffix
        ]
        for word1, word2, expected in test_cases:
            result = self.solution.minDistance(word1, word2)
            assert result == expected, f"Expected {expected} for '{word1}' -> '{word2}', got {result}"
    
    # ==================== REGRESSION TESTS ====================
    
    def test_regression_boundary_indexing(self):
        """Test for potential boundary indexing errors."""
        test_cases = [
            ("a", "", 1),
            ("", "a", 1),
            ("a", "a", 0),
            ("ab", "a", 1),
            ("a", "ab", 1),
            ("ab", "ba", 2),
        ]
        for word1, word2, expected in test_cases:
            result = self.solution.minDistance(word1, word2)
            assert result == expected, f"Boundary test failed for '{word1}' -> '{word2}': expected {expected}, got {result}"
    
    def test_regression_dp_initialization(self):
        """Test for correct DP table initialization."""
        # Test that base cases are handled correctly
        word1 = "test"
        word2 = ""
        expected = 4  # Delete all characters
        result = self.solution.minDistance(word1, word2)
        assert result == expected, f"DP initialization test failed: expected {expected}, got {result}"
    
    # ==================== STRESS TESTS ====================
    
    def test_stress_long_identical_strings(self):
        """Stress test with long identical strings."""
        word1 = "a" * 100
        word2 = "a" * 100
        expected = 0
        result = self.solution.minDistance(word1, word2)
        assert result == expected, f"Stress test failed: expected {expected}, got {result}"
    
    def test_stress_long_completely_different(self):
        """Stress test with long completely different strings."""
        word1 = "a" * 50
        word2 = "b" * 50
        expected = 50  # Replace all characters
        result = self.solution.minDistance(word1, word2)
        assert result == expected, f"Stress test failed: expected {expected}, got {result}"
    
    def test_stress_alternating_pattern(self):
        """Stress test with alternating patterns."""
        word1 = "ab" * 25  # 50 chars: "ababab..."
        word2 = "ba" * 25  # 50 chars: "bababa..."
        result = self.solution.minDistance(word1, word2)
        assert result > 0, f"Stress test failed: expected positive result, got {result}"
        assert isinstance(result, int), "Result should be an integer"


# ==================== PARAMETRIZED TESTS ====================

class TestEditDistanceParametrized:
    """Parametrized tests for comprehensive coverage."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    @pytest.mark.parametrize("word1,word2,expected", [
        # Basic cases
        ("", "", 0),
        ("a", "", 1),
        ("", "a", 1),
        ("a", "a", 0),
        ("a", "b", 1),
        
        # LeetCode examples
        ("horse", "ros", 3),
        ("intention", "execution", 5),
        
        # Edge cases
        ("abc", "def", 3),
        ("kitten", "sitting", 3),
        ("saturday", "sunday", 3),
        
        # Length differences
        ("abc", "abcd", 1),
        ("abcd", "abc", 1),
        ("", "abc", 3),
        ("abc", "", 3),
        
        # Complex cases
        ("exponential", "polynomial", 6),
        ("distance", "difference", 5),
    ])
    def test_parametrized_cases(self, word1, word2, expected):
        """Test multiple cases using parametrization."""
        result = self.solution.minDistance(word1, word2)
        assert result == expected, f"Failed for '{word1}' -> '{word2}': expected {expected}, got {result}"


# ==================== PROPERTY-BASED TESTS ====================

class TestEditDistanceProperties:
    """Property-based tests to verify algorithmic properties."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_property_non_negative_result(self):
        """Property: edit distance should always be non-negative."""
        test_cases = [
            ("", ""),
            ("a", "b"),
            ("abc", "def"),
            ("hello", "world"),
            ("", "abc"),
            ("abc", ""),
        ]
        for word1, word2 in test_cases:
            result = self.solution.minDistance(word1, word2)
            assert result >= 0, f"Non-negative property failed for '{word1}' -> '{word2}': got {result}"
    
    def test_property_maximum_distance_bound(self):
        """Property: edit distance should not exceed sum of string lengths."""
        test_cases = [
            ("abc", "def"),
            ("hello", "world"),
            ("a", "bcdef"),
            ("abcdef", "x"),
        ]
        for word1, word2 in test_cases:
            result = self.solution.minDistance(word1, word2)
            max_possible = len(word1) + len(word2)
            assert result <= max_possible, f"Maximum bound property failed for '{word1}' -> '{word2}': got {result}, max possible {max_possible}"
    
    def test_property_zero_distance_iff_identical(self):
        """Property: zero distance if and only if strings are identical."""
        # Test identical strings
        identical_strings = [
            ("", ""),
            ("a", "a"),
            ("hello", "hello"),
            ("test123", "test123"),
        ]
        for word1, word2 in identical_strings:
            result = self.solution.minDistance(word1, word2)
            assert result == 0, f"Identical strings property failed for '{word1}'"
        
        # Test different strings
        different_strings = [
            ("a", "b"),
            ("", "a"),
            ("hello", "world"),
            ("abc", "def"),
        ]
        for word1, word2 in different_strings:
            result = self.solution.minDistance(word1, word2)
            assert result > 0, f"Different strings property failed for '{word1}' -> '{word2}': got {result}"


if __name__ == "__main__":
    # Run the tests
    pytest.main([__file__, "-v"])
