import pytest
from leetcode_problems.interleaving_string import Solution


class TestInterleavingString:
    """Comprehensive test suite for the Interleaving String problem (LeetCode 97)."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    # Test basic functionality - valid interleavings
    def test_basic_interleaving_true(self):
        """Test basic case where s3 is a valid interleaving of s1 and s2."""
        s1 = "aabcc"
        s2 = "dbbca"
        s3 = "aadbbcbcac"
        assert self.solution.isInterleave(s1, s2, s3) == True
    
    def test_basic_interleaving_false(self):
        """Test basic case where s3 is not a valid interleaving of s1 and s2."""
        s1 = "aabcc"
        s2 = "dbbca"
        s3 = "aadbbbaccc"
        assert self.solution.isInterleave(s1, s2, s3) == False
    
    def test_alternating_characters(self):
        """Test simple alternating pattern interleaving."""
        s1 = "abc"
        s2 = "def"
        s3 = "adbecf"
        assert self.solution.isInterleave(s1, s2, s3) == True
    
    def test_alternating_characters_valid_complex(self):
        """Test valid but complex alternating pattern."""
        s1 = "abc"
        s2 = "def"
        s3 = "abdecf"  # a(abc), b(abc), d(def), e(def), c(abc), f(def)
        assert self.solution.isInterleave(s1, s2, s3) == True
    
    # Test edge cases - empty strings
    def test_all_empty_strings(self):
        """Test when all three strings are empty."""
        assert self.solution.isInterleave("", "", "") == True
    
    def test_s1_empty_valid(self):
        """Test when s1 is empty and s3 equals s2."""
        s1 = ""
        s2 = "abc"
        s3 = "abc"
        assert self.solution.isInterleave(s1, s2, s3) == True
    
    def test_s1_empty_invalid(self):
        """Test when s1 is empty but s3 doesn't equal s2."""
        s1 = ""
        s2 = "abc"
        s3 = "acb"
        assert self.solution.isInterleave(s1, s2, s3) == False
    
    def test_s2_empty_valid(self):
        """Test when s2 is empty and s3 equals s1."""
        s1 = "abc"
        s2 = ""
        s3 = "abc"
        assert self.solution.isInterleave(s1, s2, s3) == True
    
    def test_s2_empty_invalid(self):
        """Test when s2 is empty but s3 doesn't equal s1."""
        s1 = "abc"
        s2 = ""
        s3 = "acb"
        assert self.solution.isInterleave(s1, s2, s3) == False
    
    def test_s3_empty_with_non_empty_inputs(self):
        """Test when s3 is empty but s1 and s2 are not."""
        s1 = "a"
        s2 = "b"
        s3 = ""
        assert self.solution.isInterleave(s1, s2, s3) == False
    
    # Test length validation (early return condition)
    def test_length_mismatch_longer(self):
        """Test when s3 is longer than s1 + s2."""
        s1 = "ab"
        s2 = "cd"
        s3 = "abcde"
        assert self.solution.isInterleave(s1, s2, s3) == False
    
    def test_length_mismatch_shorter(self):
        """Test when s3 is shorter than s1 + s2."""
        s1 = "ab"
        s2 = "cd"
        s3 = "abc"
        assert self.solution.isInterleave(s1, s2, s3) == False
    
    # Test single character strings
    def test_single_char_valid_interleaving(self):
        """Test interleaving with single character strings."""
        s1 = "a"
        s2 = "b"
        s3 = "ab"
        assert self.solution.isInterleave(s1, s2, s3) == True
    
    def test_single_char_valid_interleaving_reverse(self):
        """Test interleaving with single character strings in reverse order."""
        s1 = "a"
        s2 = "b"
        s3 = "ba"
        assert self.solution.isInterleave(s1, s2, s3) == True
    
    def test_single_char_invalid_interleaving(self):
        """Test invalid interleaving with single character strings."""
        s1 = "a"
        s2 = "b"
        s3 = "c"
        assert self.solution.isInterleave(s1, s2, s3) == False
    
    # Test repeated characters
    def test_repeated_characters_valid(self):
        """Test interleaving with repeated characters - valid case."""
        s1 = "aaa"
        s2 = "aaa"
        s3 = "aaaaaa"
        assert self.solution.isInterleave(s1, s2, s3) == True
    
    def test_repeated_characters_complex_valid(self):
        """Test complex interleaving with repeated characters."""
        s1 = "aab"
        s2 = "aac"
        s3 = "aaaacb"
        assert self.solution.isInterleave(s1, s2, s3) == True
    
    def test_repeated_characters_invalid(self):
        """Test invalid interleaving with repeated characters."""
        s1 = "aab"
        s2 = "aac"
        s3 = "aaabcc"
        assert self.solution.isInterleave(s1, s2, s3) == False
    
    # Test DP path coverage - first row only (row == 0)
    def test_first_row_path_valid(self):
        """Test DP path that only uses first row (s1 empty, using only s2)."""
        s1 = ""
        s2 = "abcd"
        s3 = "abcd"
        assert self.solution.isInterleave(s1, s2, s3) == True
    
    def test_first_row_path_invalid(self):
        """Test DP path first row with mismatch."""
        s1 = ""
        s2 = "abcd"
        s3 = "abce"
        assert self.solution.isInterleave(s1, s2, s3) == False
    
    # Test DP path coverage - first column only (col == 0)
    def test_first_column_path_valid(self):
        """Test DP path that only uses first column (s2 empty, using only s1)."""
        s1 = "abcd"
        s2 = ""
        s3 = "abcd"
        assert self.solution.isInterleave(s1, s2, s3) == True
    
    def test_first_column_path_invalid(self):
        """Test DP path first column with mismatch."""
        s1 = "abcd"
        s2 = ""
        s3 = "abce"
        assert self.solution.isInterleave(s1, s2, s3) == False
    
    # Test general DP case - both s1 and s2 paths
    def test_general_dp_case_both_paths_valid(self):
        """Test case where both DP paths are valid."""
        s1 = "ab"
        s2 = "cd"
        s3 = "acbd"
        assert self.solution.isInterleave(s1, s2, s3) == True
    
    def test_general_dp_case_only_s1_path_valid(self):
        """Test case where only s1 path is valid in DP."""
        s1 = "ab"
        s2 = "xy"
        s3 = "axyb"
        assert self.solution.isInterleave(s1, s2, s3) == True
    
    def test_general_dp_case_only_s2_path_valid(self):
        """Test case where only s2 path is valid in DP."""
        s1 = "xy"
        s2 = "ab"
        s3 = "xaby"
        assert self.solution.isInterleave(s1, s2, s3) == True
    
    def test_general_dp_case_neither_path_valid(self):
        """Test case where neither DP path is valid."""
        s1 = "ab"
        s2 = "cd"
        s3 = "axbd"
        assert self.solution.isInterleave(s1, s2, s3) == False
    
    # Test complex interleaving patterns
    def test_complex_interleaving_pattern_1(self):
        """Test complex interleaving pattern with multiple valid paths."""
        s1 = "aabcc"
        s2 = "dbbca"
        s3 = "aadbbcbcac"
        assert self.solution.isInterleave(s1, s2, s3) == True
    
    def test_complex_interleaving_pattern_2(self):
        """Test complex interleaving pattern with backtracking requirement."""
        s1 = "bbbbbabbbbabaababaaaabbababbaaabbabbaaabaaaaababbbababbbbbabbbbababbabaabababbbaabababababbbaaababaa"
        s2 = "babaaaabbababbbabbbbaabaabbaabbbbaabaaabaababaaaabaaabbaaabaaaabaabaabbbbbbbbbbbabaaabbababbabbabaab"
        s3 = "babbbabbbaaabbababbbbababaabbabaabaaabbbbabbbaaabbbaaaaabbbbaabbaaabababbaaaaaabababbababaababbababbbababbbbaaaabaabbabbaaaaabbabbaaaabbbaabaaabaababaababbaaabbbbbabbbbaabbabaabbbbabaaabbababbabbabbab"
        assert self.solution.isInterleave(s1, s2, s3) == False
    
    # Test boundary conditions
    def test_identical_characters_different_lengths(self):
        """Test when all characters are the same but lengths don't match."""
        s1 = "aa"
        s2 = "aa"
        s3 = "aaaaa"
        assert self.solution.isInterleave(s1, s2, s3) == False
    
    def test_identical_characters_correct_length(self):
        """Test when all characters are identical and length matches."""
        s1 = "aa"
        s2 = "aa"
        s3 = "aaaa"
        assert self.solution.isInterleave(s1, s2, s3) == True
    
    # Test special characters and case sensitivity
    def test_special_characters_valid(self):
        """Test interleaving with special characters."""
        s1 = "a@b"
        s2 = "c#d"
        s3 = "a@c#bd"
        assert self.solution.isInterleave(s1, s2, s3) == True
    
    def test_numbers_as_strings(self):
        """Test interleaving with numeric characters."""
        s1 = "123"
        s2 = "456"
        s3 = "142536"
        assert self.solution.isInterleave(s1, s2, s3) == True
    
    def test_case_sensitive_interleaving(self):
        """Test that the algorithm is case sensitive."""
        s1 = "Ab"
        s2 = "aB"
        s3 = "AabB"
        assert self.solution.isInterleave(s1, s2, s3) == True
    
    def test_case_sensitive_mismatch(self):
        """Test case sensitivity with mismatch."""
        s1 = "Ab"
        s2 = "aB"
        s3 = "AAbB"
        assert self.solution.isInterleave(s1, s2, s3) == False
    
    # Test performance considerations
    def test_performance_large_strings(self):
        """Test performance with larger strings."""
        s1 = "a" * 50 + "b" * 50
        s2 = "c" * 50 + "d" * 50
        s3 = ("ac" * 50) + ("bd" * 50)
        assert self.solution.isInterleave(s1, s2, s3) == True
    
    def test_performance_worst_case_false(self):
        """Test performance worst case that returns False."""
        s1 = "a" * 100
        s2 = "b" * 100
        s3 = "c" * 200
        assert self.solution.isInterleave(s1, s2, s3) == False
    
    def test_performance_early_termination(self):
        """Test that length check provides early termination."""
        s1 = "a" * 1000
        s2 = "b" * 1000
        s3 = "c" * 1000  # Wrong length, should return False immediately
        assert self.solution.isInterleave(s1, s2, s3) == False
    
    # Test edge cases with very specific DP behavior
    def test_dp_false_positive_prevention(self):
        """Test case that could create false positives in naive implementations."""
        s1 = "abc"
        s2 = "def"
        s3 = "adbfec"
        assert self.solution.isInterleave(s1, s2, s3) == False
    
    def test_dp_backtrack_requirement(self):
        """Test case that requires proper DP backtracking logic."""
        s1 = "abab"
        s2 = "baba"
        s3 = "ababbaba"
        assert self.solution.isInterleave(s1, s2, s3) == True
    
    # Test Unicode characters
    def test_unicode_characters(self):
        """Test interleaving with Unicode characters."""
        s1 = "α€"
        s2 = "β₹"
        s3 = "αβ€₹"
        assert self.solution.isInterleave(s1, s2, s3) == True
    
    def test_unicode_characters_valid_complex(self):
        """Test valid complex interleaving with Unicode characters."""
        s1 = "α€"
        s2 = "β₹"
        s3 = "αβ₹€"  # α(α€), β(β₹), ₹(β₹), €(α€)
        assert self.solution.isInterleave(s1, s2, s3) == True
    
    # Regression tests for specific algorithm paths
    def test_regression_base_case_coverage(self):
        """Test that base case (0,0) is handled correctly."""
        s1 = "a"
        s2 = "b"
        s3 = "ab"
        result = self.solution.isInterleave(s1, s2, s3)
        assert result == True
    
    def test_regression_first_row_early_false(self):
        """Test early False in first row processing."""
        s1 = ""
        s2 = "abc"
        s3 = "axc"
        assert self.solution.isInterleave(s1, s2, s3) == False
    
    def test_regression_first_col_early_false(self):
        """Test early False in first column processing."""
        s1 = "abc"
        s2 = ""
        s3 = "axc"
        assert self.solution.isInterleave(s1, s2, s3) == False
    
    # Property-based testing
    def test_property_string_concatenation(self):
        """Test property: if s3 is s1 + s2, it should be valid interleaving."""
        s1 = "hello"
        s2 = "world"
        s3 = s1 + s2
        assert self.solution.isInterleave(s1, s2, s3) == True
    
    def test_property_reverse_concatenation(self):
        """Test property: if s3 is s2 + s1, it should be valid interleaving."""
        s1 = "hello"
        s2 = "world"
        s3 = s2 + s1
        assert self.solution.isInterleave(s1, s2, s3) == True
    
    def test_property_commutative(self):
        """Test that the algorithm is commutative in s1 and s2."""
        s1 = "abc"
        s2 = "def"
        s3 = "adbecf"
        result1 = self.solution.isInterleave(s1, s2, s3)
        result2 = self.solution.isInterleave(s2, s1, s3)
        assert result1 == result2
    
    # Stress tests for algorithm correctness
    def test_stress_alternating_pattern(self):
        """Stress test with long alternating pattern."""
        s1 = "a" * 10 + "b" * 10
        s2 = "c" * 10 + "d" * 10
        s3 = "a" * 10 + "c" * 10 + "b" * 10 + "d" * 10
        assert self.solution.isInterleave(s1, s2, s3) == True
    
    def test_stress_complex_interleaving_invalid(self):
        """Stress test with complex but invalid interleaving."""
        s1 = "aabbcc"
        s2 = "ddeeFF"
        s3 = "aadbbecFcF"  # This is actually invalid - missing characters
        assert self.solution.isInterleave(s1, s2, s3) == False
    
    def test_stress_complex_interleaving_valid(self):
        """Stress test with complex and valid interleaving."""
        s1 = "aabbcc"
        s2 = "ddeeFF"
        s3 = "aabbccddeeFF"  # Simple concatenation - always valid interleaving
        assert self.solution.isInterleave(s1, s2, s3) == True
    
    # Additional invalid test cases
    def test_alternating_characters_truly_invalid(self):
        """Test truly invalid alternating pattern."""
        s1 = "abc"
        s2 = "def"
        s3 = "abxdef"  # x is not in either s1 or s2
        assert self.solution.isInterleave(s1, s2, s3) == False
    
    def test_unicode_characters_truly_invalid(self):
        """Test truly invalid interleaving with Unicode characters."""
        s1 = "α€"
        s2 = "β₹"
        s3 = "αβ₹γ"  # γ is not in either s1 or s2
        assert self.solution.isInterleave(s1, s2, s3) == False
    
    # Error handling and input validation tests
    def test_input_type_consistency(self):
        """Test that the algorithm handles string inputs correctly."""
        # This is more of a documentation test since Python is dynamically typed
        s1 = "abc"
        s2 = "def"
        s3 = "adbecf"
        result = self.solution.isInterleave(s1, s2, s3)
        assert isinstance(result, bool)
    
    def test_return_type_validation(self):
        """Test that return type is always boolean."""
        test_cases = [
            ("", "", ""),
            ("a", "b", "ab"),
            ("a", "b", "c"),
            ("abc", "def", "adbecf")
        ]
        
        for s1, s2, s3 in test_cases:
            result = self.solution.isInterleave(s1, s2, s3)
            assert isinstance(result, bool), f"Result should be bool for input ({s1}, {s2}, {s3})"
