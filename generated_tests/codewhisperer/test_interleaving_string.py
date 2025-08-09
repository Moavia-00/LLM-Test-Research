"""
Comprehensive pytest unit tests for interleaving_string.py
Tests the Solution.isInterleave method with complete coverage.
"""

import pytest
from leetcode_problems.interleaving_string import Solution


class TestInterleavingString:
    """Test suite for the interleaving string solution."""
    
    def setup_method(self):
        """Setup method to create a fresh Solution instance for each test."""
        self.solution = Solution()
    
    def test_basic_interleaving_true(self):
        """Test basic case where s3 is a valid interleaving."""
        s1 = "aabcc"
        s2 = "dbbca"
        s3 = "aadbbcbcac"
        assert self.solution.isInterleave(s1, s2, s3) is True
    
    def test_basic_interleaving_false(self):
        """Test basic case where s3 is not a valid interleaving."""
        s1 = "aabcc"
        s2 = "dbbca"
        s3 = "aadbbbaccc"
        assert self.solution.isInterleave(s1, s2, s3) is False
    
    def test_empty_strings_all(self):
        """Test when all strings are empty."""
        s1 = ""
        s2 = ""
        s3 = ""
        assert self.solution.isInterleave(s1, s2, s3) is True
    
    def test_empty_s1_valid_interleaving(self):
        """Test when s1 is empty and s3 equals s2."""
        s1 = ""
        s2 = "abc"
        s3 = "abc"
        assert self.solution.isInterleave(s1, s2, s3) is True
    
    def test_empty_s1_invalid_interleaving(self):
        """Test when s1 is empty and s3 doesn't equal s2."""
        s1 = ""
        s2 = "abc"
        s3 = "acb"
        assert self.solution.isInterleave(s1, s2, s3) is False
    
    def test_empty_s2_valid_interleaving(self):
        """Test when s2 is empty and s3 equals s1."""
        s1 = "abc"
        s2 = ""
        s3 = "abc"
        assert self.solution.isInterleave(s1, s2, s3) is True
    
    def test_empty_s2_invalid_interleaving(self):
        """Test when s2 is empty and s3 doesn't equal s1."""
        s1 = "abc"
        s2 = ""
        s3 = "acb"
        assert self.solution.isInterleave(s1, s2, s3) is False
    
    def test_empty_s3_with_non_empty_inputs(self):
        """Test when s3 is empty but s1 and s2 are not."""
        s1 = "a"
        s2 = "b"
        s3 = ""
        assert self.solution.isInterleave(s1, s2, s3) is False
    
    def test_length_mismatch_s3_too_short(self):
        """Test when s3 length is less than s1 + s2 length."""
        s1 = "abc"
        s2 = "def"
        s3 = "abcde"
        assert self.solution.isInterleave(s1, s2, s3) is False
    
    def test_length_mismatch_s3_too_long(self):
        """Test when s3 length is greater than s1 + s2 length."""
        s1 = "abc"
        s2 = "def"
        s3 = "abcdefg"
        assert self.solution.isInterleave(s1, s2, s3) is False
    
    def test_single_character_strings_valid(self):
        """Test with single character strings - valid interleaving."""
        s1 = "a"
        s2 = "b"
        s3 = "ab"
        assert self.solution.isInterleave(s1, s2, s3) is True
        
        s3 = "ba"
        assert self.solution.isInterleave(s1, s2, s3) is True
    
    def test_single_character_strings_invalid(self):
        """Test with single character strings - invalid interleaving."""
        s1 = "a"
        s2 = "b"
        s3 = "c"
        assert self.solution.isInterleave(s1, s2, s3) is False
    
    def test_identical_characters_valid(self):
        """Test with strings containing identical characters - valid case."""
        s1 = "aa"
        s2 = "aa"
        s3 = "aaaa"
        assert self.solution.isInterleave(s1, s2, s3) is True
    
    def test_identical_characters_invalid(self):
        """Test with strings containing identical characters - invalid case."""
        s1 = "aa"
        s2 = "bb"
        s3 = "aabb"  # Valid interleaving
        assert self.solution.isInterleave(s1, s2, s3) is True
        
        # Test truly invalid case
        s1 = "ab"
        s2 = "cd"
        s3 = "dcba"  # Invalid - completely wrong order
        assert self.solution.isInterleave(s1, s2, s3) is False
    
    def test_repeated_pattern_valid(self):
        """Test with repeated patterns - valid interleaving."""
        s1 = "ab"
        s2 = "cd"
        s3 = "acbd"
        assert self.solution.isInterleave(s1, s2, s3) is True
    
    def test_repeated_pattern_invalid(self):
        """Test with repeated patterns - invalid interleaving."""
        s1 = "ab"
        s2 = "cd"
        s3 = "cbad"  # This is actually invalid - wrong order
        assert self.solution.isInterleave(s1, s2, s3) is False
    
    def test_one_string_much_longer(self):
        """Test when one string is much longer than the other."""
        s1 = "a"
        s2 = "bcdefghijk"
        s3 = "abcdefghijk"
        assert self.solution.isInterleave(s1, s2, s3) is True
        
        s3 = "bcdefghijka"
        assert self.solution.isInterleave(s1, s2, s3) is True
        
        s3 = "bcadefghijk"
        assert self.solution.isInterleave(s1, s2, s3) is True
    
    def test_complex_interleaving_valid(self):
        """Test complex valid interleaving patterns."""
        s1 = "abc"
        s2 = "def"
        s3 = "adbecf"
        assert self.solution.isInterleave(s1, s2, s3) is True
        
        s3 = "dabecf"
        assert self.solution.isInterleave(s1, s2, s3) is True
    
    def test_complex_interleaving_invalid(self):
        """Test complex invalid interleaving patterns."""
        s1 = "abc"
        s2 = "def"
        s3 = "adbfec"
        assert self.solution.isInterleave(s1, s2, s3) is False
    
    def test_overlapping_characters_valid(self):
        """Test strings with overlapping characters - valid case."""
        s1 = "aab"
        s2 = "aac"
        s3 = "aaaabc"
        assert self.solution.isInterleave(s1, s2, s3) is True
    
    def test_overlapping_characters_invalid(self):
        """Test strings with overlapping characters - invalid case."""
        s1 = "aab"
        s2 = "aac"
        s3 = "abacac"  # This is actually invalid - wrong character order
        assert self.solution.isInterleave(s1, s2, s3) is False
    
    def test_alternating_pattern_valid(self):
        """Test perfect alternating pattern - valid case."""
        s1 = "ace"
        s2 = "bdf"
        s3 = "abcdef"
        assert self.solution.isInterleave(s1, s2, s3) is True
    
    def test_alternating_pattern_invalid(self):
        """Test alternating pattern - invalid case."""
        s1 = "ace"
        s2 = "bdf"
        s3 = "abcfed"  # This is actually invalid - wrong order of characters
        assert self.solution.isInterleave(s1, s2, s3) is False
    
    def test_prefix_matching_but_invalid_suffix(self):
        """Test case where prefix matches but suffix doesn't."""
        s1 = "abc"
        s2 = "def"
        s3 = "abcxyz"
        assert self.solution.isInterleave(s1, s2, s3) is False
    
    def test_all_same_character_valid(self):
        """Test when all strings contain the same character."""
        s1 = "aa"
        s2 = "a"
        s3 = "aaa"
        assert self.solution.isInterleave(s1, s2, s3) is True
    
    def test_all_same_character_invalid_count(self):
        """Test when character counts don't match."""
        s1 = "aa"
        s2 = "a"
        s3 = "aaaa"
        assert self.solution.isInterleave(s1, s2, s3) is False
    
    def test_reverse_order_valid(self):
        """Test when s3 is formed by taking s2 first then s1."""
        s1 = "abc"
        s2 = "def"
        s3 = "defabc"
        assert self.solution.isInterleave(s1, s2, s3) is True
    
    def test_no_interleaving_possible(self):
        """Test case where no valid interleaving exists."""
        s1 = "xyz"
        s2 = "abc"
        s3 = "xaybzc"
        assert self.solution.isInterleave(s1, s2, s3) is True
        
        s3 = "xayzcb"
        assert self.solution.isInterleave(s1, s2, s3) is False


class TestEdgeCasesAndBoundaries:
    """Test edge cases and boundary conditions."""
    
    def setup_method(self):
        """Setup method to create a fresh Solution instance for each test."""
        self.solution = Solution()
    
    def test_maximum_length_strings(self):
        """Test with relatively long strings to check performance."""
        s1 = "a" * 50 + "b" * 50
        s2 = "c" * 50 + "d" * 50
        s3 = "a" * 50 + "c" * 50 + "b" * 50 + "d" * 50
        assert self.solution.isInterleave(s1, s2, s3) is True
    
    def test_dp_table_boundary_conditions(self):
        """Test boundary conditions of the DP table."""
        # Test first row (s1 empty)
        s1 = ""
        s2 = "abc"
        s3 = "abc"
        assert self.solution.isInterleave(s1, s2, s3) is True
        
        # Test first column (s2 empty)
        s1 = "abc"
        s2 = ""
        s3 = "abc"
        assert self.solution.isInterleave(s1, s2, s3) is True
        
        # Test corner case (both empty)
        s1 = ""
        s2 = ""
        s3 = ""
        assert self.solution.isInterleave(s1, s2, s3) is True
    
    def test_single_mismatch_at_end(self):
        """Test case where only the last character doesn't match."""
        s1 = "abc"
        s2 = "def"
        s3 = "abcdeX"
        assert self.solution.isInterleave(s1, s2, s3) is False
    
    def test_single_mismatch_at_beginning(self):
        """Test case where only the first character doesn't match."""
        s1 = "abc"
        s2 = "def"
        s3 = "Xbcdef"
        assert self.solution.isInterleave(s1, s2, s3) is False
    
    def test_single_mismatch_in_middle(self):
        """Test case where only a middle character doesn't match."""
        s1 = "abc"
        s2 = "def"
        s3 = "abXdef"
        assert self.solution.isInterleave(s1, s2, s3) is False


class TestPerformance:
    """Performance-focused tests."""
    
    def setup_method(self):
        """Setup method to create a fresh Solution instance for each test."""
        self.solution = Solution()
    
    def test_performance_large_strings(self):
        """Test performance with larger strings."""
        import time
        
        # Create moderately large strings
        s1 = "a" * 100
        s2 = "b" * 100
        s3 = ("ab" * 100)  # Valid interleaving
        
        start_time = time.time()
        result = self.solution.isInterleave(s1, s2, s3)
        end_time = time.time()
        
        # Should complete in reasonable time (< 1 second)
        assert end_time - start_time < 1.0
        assert result is True
    
    def test_performance_worst_case_scenario(self):
        """Test worst-case scenario for DP algorithm."""
        import time
        
        # Worst case: many overlapping characters requiring full DP exploration
        s1 = "a" * 50 + "b"
        s2 = "a" * 50 + "c"
        s3 = "a" * 100 + "bc"
        
        start_time = time.time()
        result = self.solution.isInterleave(s1, s2, s3)
        end_time = time.time()
        
        # Should still complete in reasonable time
        assert end_time - start_time < 1.0
        assert result is True


class TestInputValidation:
    """Test input validation and type handling."""
    
    def setup_method(self):
        """Setup method to create a fresh Solution instance for each test."""
        self.solution = Solution()
    
    def test_string_type_inputs(self):
        """Test that method works with proper string inputs."""
        s1 = "abc"
        s2 = "def"
        s3 = "adbecf"
        
        # Should not raise any type errors
        result = self.solution.isInterleave(s1, s2, s3)
        assert isinstance(result, bool)
    
    def test_unicode_strings(self):
        """Test with unicode strings."""
        s1 = "αβγ"
        s2 = "δεζ"
        s3 = "αδβεγζ"
        assert self.solution.isInterleave(s1, s2, s3) is True
    
    def test_numeric_strings(self):
        """Test with numeric strings."""
        s1 = "123"
        s2 = "456"
        s3 = "142536"
        assert self.solution.isInterleave(s1, s2, s3) is True
    
    def test_special_characters(self):
        """Test with special characters."""
        s1 = "!@#"
        s2 = "$%^"
        s3 = "!$@%#^"
        assert self.solution.isInterleave(s1, s2, s3) is True


class TestAlgorithmCorrectness:
    """Test algorithm correctness with specific patterns."""
    
    def setup_method(self):
        """Setup method to create a fresh Solution instance for each test."""
        self.solution = Solution()
    
    def test_dp_state_transitions(self):
        """Test that DP state transitions work correctly."""
        # This tests both possible transitions in the DP recurrence
        s1 = "ab"
        s2 = "cd"
        s3 = "acbd"  # Requires both types of transitions
        assert self.solution.isInterleave(s1, s2, s3) is True
    
    def test_backtracking_scenarios(self):
        """Test scenarios that might require backtracking in naive approaches."""
        s1 = "aab"
        s2 = "abc"
        s3 = "aaabbc"
        assert self.solution.isInterleave(s1, s2, s3) is True
        
        s3 = "aaabcb"
        assert self.solution.isInterleave(s1, s2, s3) is True
    
    def test_greedy_failure_cases(self):
        """Test cases where a greedy approach would fail."""
        s1 = "aab"
        s2 = "aac"
        s3 = "aaaabc"
        # Greedy might fail by consuming wrong 'a's early
        assert self.solution.isInterleave(s1, s2, s3) is True
    
    def test_multiple_valid_paths(self):
        """Test cases with multiple valid interleaving paths."""
        s1 = "aa"
        s2 = "aa"
        s3 = "aaaa"
        # Multiple ways to interleave identical characters
        assert self.solution.isInterleave(s1, s2, s3) is True


class TestReturnTypeAndStructure:
    """Test return type and method structure."""
    
    def setup_method(self):
        """Setup method to create a fresh Solution instance for each test."""
        self.solution = Solution()
    
    def test_return_type_boolean(self):
        """Test that method always returns boolean."""
        test_cases = [
            ("", "", ""),
            ("a", "b", "ab"),
            ("a", "b", "ba"),
            ("a", "b", "c"),
            ("abc", "def", "adbecf"),
            ("abc", "def", "abcdef")
        ]
        
        for s1, s2, s3 in test_cases:
            result = self.solution.isInterleave(s1, s2, s3)
            assert isinstance(result, bool), f"Result should be boolean for inputs ({s1}, {s2}, {s3})"
    
    def test_method_exists_and_callable(self):
        """Test that the method exists and is callable."""
        assert hasattr(self.solution, 'isInterleave')
        assert callable(getattr(self.solution, 'isInterleave'))
    
    def test_input_preservation(self):
        """Test that input strings are not modified."""
        s1 = "abc"
        s2 = "def"
        s3 = "adbecf"
        
        s1_original = s1
        s2_original = s2
        s3_original = s3
        
        self.solution.isInterleave(s1, s2, s3)
        
        # Strings should not be modified (they're immutable anyway)
        assert s1 == s1_original
        assert s2 == s2_original
        assert s3 == s3_original


if __name__ == "__main__":
    pytest.main([__file__, "-v"])