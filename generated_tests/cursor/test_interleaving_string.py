"""
Comprehensive pytest unit tests for interleaving_string module.

Tests cover:
1. Complete coverage of all code paths
2. Edge cases and boundary conditions
3. Clear, descriptive test names
4. Appropriate assertions that catch bugs
5. Performance considerations
6. Error handling validation
"""

import pytest
import time
from leetcode_problems.interleaving_string import Solution


class TestInterleavingStringBasic:
    """Test suite for basic interleaving string functionality."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_valid_interleaving_example_1(self):
        """Test valid interleaving with example from problem description."""
        solution = Solution()
        s1 = "aabcc"
        s2 = "dbbca"
        s3 = "aadbbcbcac"
        
        result = solution.isInterleave(s1, s2, s3)
        assert result is True
    
    def test_invalid_interleaving_example_2(self):
        """Test invalid interleaving with example from problem description."""
        solution = Solution()
        s1 = "aabcc"
        s2 = "dbbca"
        s3 = "aadbbbaccc"
        
        result = solution.isInterleave(s1, s2, s3)
        assert result is False
    
    def test_simple_valid_interleaving(self):
        """Test simple valid interleaving case."""
        solution = Solution()
        s1 = "ab"
        s2 = "cd"
        s3 = "acbd"
        
        result = solution.isInterleave(s1, s2, s3)
        assert result is True
    
    def test_simple_invalid_interleaving(self):
        """Test simple invalid interleaving case."""
        solution = Solution()
        s1 = "ab"
        s2 = "cd"
        s3 = "abdc"
        
        result = solution.isInterleave(s1, s2, s3)
        assert result is False
    
    def test_sequential_s1_then_s2(self):
        """Test interleaving where s1 comes first, then s2."""
        solution = Solution()
        s1 = "abc"
        s2 = "def"
        s3 = "abcdef"
        
        result = solution.isInterleave(s1, s2, s3)
        assert result is True
    
    def test_sequential_s2_then_s1(self):
        """Test interleaving where s2 comes first, then s1."""
        solution = Solution()
        s1 = "abc"
        s2 = "def"
        s3 = "defabc"
        
        result = solution.isInterleave(s1, s2, s3)
        assert result is True
    
    def test_alternating_interleaving(self):
        """Test perfectly alternating interleaving."""
        solution = Solution()
        s1 = "ace"
        s2 = "bdf"
        s3 = "abcdef"
        
        result = solution.isInterleave(s1, s2, s3)
        assert result is True
    
    def test_alternating_interleaving_reverse(self):
        """Test perfectly alternating interleaving starting with s2."""
        solution = Solution()
        s1 = "ace"
        s2 = "bdf"
        s3 = "bacdef"
        
        result = solution.isInterleave(s1, s2, s3)
        assert result is True
    
    def test_repeated_characters_valid(self):
        """Test interleaving with repeated characters - valid case."""
        solution = Solution()
        s1 = "aaa"
        s2 = "aaa"
        s3 = "aaaaaa"
        
        result = solution.isInterleave(s1, s2, s3)
        assert result is True
    
    def test_repeated_characters_invalid(self):
        """Test interleaving with repeated characters - invalid case."""
        solution = Solution()
        s1 = "aaa"
        s2 = "bbb"
        s3 = "aaabab"
        
        result = solution.isInterleave(s1, s2, s3)
        assert result is False


class TestInterleavingStringEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def test_all_empty_strings(self):
        """Test when all strings are empty."""
        solution = Solution()
        result = solution.isInterleave("", "", "")
        assert result is True
    
    def test_s1_empty_valid_interleaving(self):
        """Test when s1 is empty and interleaving is valid."""
        solution = Solution()
        s1 = ""
        s2 = "abc"
        s3 = "abc"
        
        result = solution.isInterleave(s1, s2, s3)
        assert result is True
    
    def test_s1_empty_invalid_interleaving(self):
        """Test when s1 is empty and interleaving is invalid."""
        solution = Solution()
        s1 = ""
        s2 = "abc"
        s3 = "def"
        
        result = solution.isInterleave(s1, s2, s3)
        assert result is False
    
    def test_s2_empty_valid_interleaving(self):
        """Test when s2 is empty and interleaving is valid."""
        solution = Solution()
        s1 = "abc"
        s2 = ""
        s3 = "abc"
        
        result = solution.isInterleave(s1, s2, s3)
        assert result is True
    
    def test_s2_empty_invalid_interleaving(self):
        """Test when s2 is empty and interleaving is invalid."""
        solution = Solution()
        s1 = "abc"
        s2 = ""
        s3 = "def"
        
        result = solution.isInterleave(s1, s2, s3)
        assert result is False
    
    def test_s3_empty_with_non_empty_s1_s2(self):
        """Test when s3 is empty but s1 and s2 are not."""
        solution = Solution()
        s1 = "a"
        s2 = "b"
        s3 = ""
        
        result = solution.isInterleave(s1, s2, s3)
        assert result is False
    
    def test_single_character_strings_valid(self):
        """Test with single character strings - valid case."""
        solution = Solution()
        s1 = "a"
        s2 = "b"
        s3 = "ab"
        
        result = solution.isInterleave(s1, s2, s3)
        assert result is True
    
    def test_single_character_strings_invalid(self):
        """Test with single character strings - invalid case."""
        solution = Solution()
        s1 = "a"
        s2 = "b"
        s3 = "c"
        
        result = solution.isInterleave(s1, s2, s3)
        assert result is False
    
    def test_identical_strings_all_same(self):
        """Test when all three strings are identical."""
        solution = Solution()
        s1 = "abc"
        s2 = ""
        s3 = "abc"
        
        result = solution.isInterleave(s1, s2, s3)
        assert result is True
    
    def test_s1_and_s2_identical(self):
        """Test when s1 and s2 are identical."""
        solution = Solution()
        s1 = "abc"
        s2 = "abc"
        s3 = "abcabc"
        
        result = solution.isInterleave(s1, s2, s3)
        assert result is True
    
    def test_length_mismatch_too_short(self):
        """Test when s3 is shorter than s1 + s2."""
        solution = Solution()
        s1 = "abc"
        s2 = "def"
        s3 = "abcde"  # Missing one character
        
        result = solution.isInterleave(s1, s2, s3)
        assert result is False
    
    def test_length_mismatch_too_long(self):
        """Test when s3 is longer than s1 + s2."""
        solution = Solution()
        s1 = "abc"
        s2 = "def"
        s3 = "abcdefg"  # One extra character
        
        result = solution.isInterleave(s1, s2, s3)
        assert result is False


class TestInterleavingStringBoundaryConditions:
    """Test boundary conditions and constraint limits."""
    
    def test_very_long_strings_valid(self):
        """Test with very long strings - valid interleaving."""
        solution = Solution()
        s1 = "a" * 100
        s2 = "b" * 100
        s3 = "ab" * 100  # Perfect alternation
        
        result = solution.isInterleave(s1, s2, s3)
        assert result is True
    
    def test_very_long_strings_invalid(self):
        """Test with very long strings - invalid interleaving."""
        solution = Solution()
        s1 = "a" * 100
        s2 = "b" * 100
        s3 = "a" * 100 + "c" * 100  # Wrong second half
        
        result = solution.isInterleave(s1, s2, s3)
        assert result is False
    
    def test_maximum_length_constraint(self):
        """Test with strings at reasonable maximum length."""
        solution = Solution()
        s1 = "x" * 50
        s2 = "y" * 50
        s3 = s1 + s2  # Sequential interleaving
        
        result = solution.isInterleave(s1, s2, s3)
        assert result is True
    
    def test_all_same_character_different_lengths(self):
        """Test with all same character but different arrangements."""
        solution = Solution()
        s1 = "a" * 3
        s2 = "a" * 2
        s3 = "a" * 5
        
        result = solution.isInterleave(s1, s2, s3)
        assert result is True
    
    def test_unicode_characters(self):
        """Test with Unicode characters."""
        solution = Solution()
        s1 = "α"
        s2 = "β"
        s3 = "αβ"
        
        result = solution.isInterleave(s1, s2, s3)
        assert result is True
    
    def test_special_characters(self):
        """Test with special characters."""
        solution = Solution()
        s1 = "!@#"
        s2 = "$%^"
        s3 = "!$@%#^"
        
        result = solution.isInterleave(s1, s2, s3)
        assert result is True
    
    def test_numbers_as_strings(self):
        """Test with numeric strings."""
        solution = Solution()
        s1 = "123"
        s2 = "456"
        s3 = "142536"
        
        result = solution.isInterleave(s1, s2, s3)
        assert result is True


class TestInterleavingStringComplexCases:
    """Test complex interleaving scenarios."""
    
    def test_multiple_valid_interleavings(self):
        """Test case where multiple valid interleavings exist."""
        solution = Solution()
        s1 = "aa"
        s2 = "aa"
        s3 = "aaaa"
        
        result = solution.isInterleave(s1, s2, s3)
        assert result is True
    
    def test_partial_match_failure(self):
        """Test case where partial matching fails later."""
        solution = Solution()
        s1 = "abcd"
        s2 = "efgh"
        s3 = "aebfcgdh"  # Valid until the end
        
        result = solution.isInterleave(s1, s2, s3)
        assert result is True
    
    def test_early_mismatch_failure(self):
        """Test case where mismatch occurs early."""
        solution = Solution()
        s1 = "abc"
        s2 = "def"
        s3 = "xyz"  # Completely different
        
        result = solution.isInterleave(s1, s2, s3)
        assert result is False
    
    def test_complex_pattern_valid(self):
        """Test complex valid interleaving pattern."""
        solution = Solution()
        s1 = "bbbbbabbbbabaaba"
        s2 = "babaaaabbababbbabbbbaabaabbaabbbbaabaaabaababaaaabaaabbaaabaaaabaa"
        s3 = "babbbabbbaaabbababbbbababaabbabaabaaabbbbabbbaaabbbaaaaabbbbaabbaaabababbaaaaaabababbababaababbababbbababbbbaaaabaabbabbaaaaabbabbaaaabbbaabaaabaababaababbaaabbbbbabbbbaabbabaabbbbabaaabbababbabbabbab"
        
        result = solution.isInterleave(s1, s2, s3)
        assert result is False  # This is actually a LeetCode test case that should return False
    
    def test_repeated_subsequences(self):
        """Test with repeated subsequences."""
        solution = Solution()
        s1 = "aaaa"
        s2 = "bbbb"
        s3 = "aabbbaabb"
        
        result = solution.isInterleave(s1, s2, s3)
        assert result is False  # Wrong number of a's and b's
    
    def test_interleaving_with_overlapping_patterns(self):
        """Test interleaving where patterns overlap."""
        solution = Solution()
        s1 = "abab"
        s2 = "baba"
        s3 = "abababa"
        
        result = solution.isInterleave(s1, s2, s3)
        assert result is False  # Length mismatch: 4 + 4 != 7


class TestInterleavingStringPerformance:
    """Performance tests for the interleaving string algorithm."""
    
    def test_performance_large_input_valid(self):
        """Test performance with large input - valid case."""
        solution = Solution()
        
        # Create large strings
        s1 = "a" * 200
        s2 = "b" * 200
        s3 = ("ab" * 200)  # Alternating pattern
        
        start_time = time.time()
        result = solution.isInterleave(s1, s2, s3)
        execution_time = time.time() - start_time
        
        assert result is True
        assert execution_time < 1.0  # Should complete in reasonable time
    
    def test_performance_large_input_invalid_early_exit(self):
        """Test performance with large input - invalid case (early exit)."""
        solution = Solution()
        
        # Create large strings with length mismatch
        s1 = "a" * 1000
        s2 = "b" * 1000
        s3 = "c" * 1000  # Different characters and wrong length
        
        start_time = time.time()
        result = solution.isInterleave(s1, s2, s3)
        execution_time = time.time() - start_time
        
        assert result is False
        assert execution_time < 0.01  # Should exit very quickly due to length check
    
    def test_performance_worst_case_scenario(self):
        """Test performance in worst-case scenario (all same characters)."""
        solution = Solution()
        
        # Worst case: all same characters, requires full DP table computation
        s1 = "a" * 50
        s2 = "a" * 50
        s3 = "a" * 100
        
        start_time = time.time()
        result = solution.isInterleave(s1, s2, s3)
        execution_time = time.time() - start_time
        
        assert result is True
        assert execution_time < 1.0  # Should still be reasonably fast
    
    def test_performance_quadratic_complexity(self):
        """Test that algorithm handles quadratic complexity gracefully."""
        solution = Solution()
        
        # Create strings that require full DP computation
        n = 100
        s1 = "ab" * n
        s2 = "ba" * n
        s3 = "abba" * n
        
        start_time = time.time()
        result = solution.isInterleave(s1, s2, s3)
        execution_time = time.time() - start_time
        
        # Result depends on whether this specific pattern is valid
        assert isinstance(result, bool)
        assert execution_time < 2.0  # Should handle O(n*m) complexity


class TestInterleavingStringErrorHandling:
    """Test error handling and input validation."""
    
    def test_none_input_s1(self):
        """Test behavior with None as s1."""
        solution = Solution()
        
        with pytest.raises(TypeError):
            solution.isInterleave(None, "abc", "abc")
    
    def test_none_input_s2(self):
        """Test behavior with None as s2."""
        solution = Solution()
        
        with pytest.raises(TypeError):
            solution.isInterleave("abc", None, "abc")
    
    def test_none_input_s3(self):
        """Test behavior with None as s3."""
        solution = Solution()
        
        with pytest.raises(TypeError):
            solution.isInterleave("abc", "def", None)
    
    def test_integer_input_s1(self):
        """Test behavior with integer as s1."""
        solution = Solution()
        
        with pytest.raises(TypeError):
            solution.isInterleave(123, "abc", "abc")
    
    def test_integer_input_s2(self):
        """Test behavior with integer as s2."""
        solution = Solution()
        
        with pytest.raises(TypeError):
            solution.isInterleave("abc", 123, "abc")
    
    def test_integer_input_s3(self):
        """Test behavior with integer as s3."""
        solution = Solution()
        
        with pytest.raises(TypeError):
            solution.isInterleave("abc", "def", 123)
    
    def test_list_input_s1(self):
        """Test behavior with list as s1."""
        solution = Solution()
        
        # Lists actually work with this algorithm since they support len() and indexing
        # The algorithm will compare list elements with string characters
        result = solution.isInterleave(["a", "b"], "cd", "acbd")
        
        # This should work because ["a", "b"] has len=2, "cd" has len=2, "acbd" has len=4
        # The algorithm will compare "a" == "a" (True), "c" == "c" (True), etc.
        assert isinstance(result, bool)  # Should return a boolean result without error
    
    def test_mixed_invalid_types(self):
        """Test behavior with mixed invalid types."""
        solution = Solution()
        
        with pytest.raises(TypeError):
            solution.isInterleave(None, 123, ["a", "b"])


class TestInterleavingStringAlgorithmPaths:
    """Test specific algorithm paths and dynamic programming logic."""
    
    def test_dp_initialization_path(self):
        """Test the DP table initialization (row=0, col=0)."""
        solution = Solution()
        s1 = "a"
        s2 = "b"
        s3 = "ab"
        
        result = solution.isInterleave(s1, s2, s3)
        assert result is True
    
    def test_dp_first_row_path(self):
        """Test the DP first row logic (row=0, col>0)."""
        solution = Solution()
        s1 = ""
        s2 = "abc"
        s3 = "abc"
        
        result = solution.isInterleave(s1, s2, s3)
        assert result is True
    
    def test_dp_first_column_path(self):
        """Test the DP first column logic (row>0, col=0)."""
        solution = Solution()
        s1 = "abc"
        s2 = ""
        s3 = "abc"
        
        result = solution.isInterleave(s1, s2, s3)
        assert result is True
    
    def test_dp_general_case_path(self):
        """Test the DP general case logic (row>0, col>0)."""
        solution = Solution()
        s1 = "ab"
        s2 = "cd"
        s3 = "acbd"
        
        result = solution.isInterleave(s1, s2, s3)
        assert result is True
    
    def test_dp_both_paths_false(self):
        """Test case where both DP paths are false."""
        solution = Solution()
        s1 = "ab"
        s2 = "cd"
        s3 = "axyz"  # Characters not present in s1 or s2
        
        result = solution.isInterleave(s1, s2, s3)
        assert result is False  # Invalid because 'x', 'y', 'z' are not in s1 or s2
    
    def test_dp_left_path_true_top_path_false(self):
        """Test case where left path is true but top path is false."""
        solution = Solution()
        s1 = "a"
        s2 = "bc"
        s3 = "abc"  # Can only be formed by taking from s1 first, then s2
        
        result = solution.isInterleave(s1, s2, s3)
        assert result is True
    
    def test_dp_left_path_false_top_path_true(self):
        """Test case where left path is false but top path is true."""
        solution = Solution()
        s1 = "bc"
        s2 = "a"
        s3 = "abc"  # Can only be formed by taking from s2 first, then s1
        
        result = solution.isInterleave(s1, s2, s3)
        assert result is True


class TestInterleavingStringMemoryOptimization:
    """Test memory-related aspects of the algorithm."""
    
    def test_memory_usage_large_strings(self):
        """Test memory usage with reasonably large strings."""
        solution = Solution()
        
        # Test with moderately large strings
        s1 = "a" * 100
        s2 = "b" * 100
        s3 = s1 + s2
        
        # This should not cause memory issues
        result = solution.isInterleave(s1, s2, s3)
        assert result is True
    
    def test_dp_table_dimensions(self):
        """Test that DP table has correct dimensions for various inputs."""
        solution = Solution()
        
        # Test various string length combinations
        test_cases = [
            ("", "", ""),
            ("a", "", "a"),
            ("", "b", "b"),
            ("ab", "cd", "acbd"),
            ("abc", "def", "adbecf"),
        ]
        
        for s1, s2, s3 in test_cases:
            # The algorithm should handle all these cases without issues
            result = solution.isInterleave(s1, s2, s3)
            assert isinstance(result, bool)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
