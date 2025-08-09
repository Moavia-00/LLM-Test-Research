import pytest
from leetcode_problems.longest_substring_k_distinct import Solution


class TestLongestSubstringKDistinct:
    """Comprehensive test suite for longest substring with K distinct characters."""
    
    def setup_method(self):
        """Setup test fixture."""
        self.solution = Solution()
    
    # Basic functionality tests
    def test_example_case(self):
        """Test the provided example case."""
        # "abcadcacacaca" with k=3: substring "cadcacacaca" has 3 distinct chars (c,a,d) and length 11
        assert self.solution.lengthOfLongestSubstringKDistinct("abcadcacacaca", 3) == 11
    
    def test_simple_valid_cases(self):
        """Test simple valid input cases."""
        assert self.solution.lengthOfLongestSubstringKDistinct("eceba", 2) == 3  # "ece"
        assert self.solution.lengthOfLongestSubstringKDistinct("aa", 1) == 2
        assert self.solution.lengthOfLongestSubstringKDistinct("abc", 3) == 3
        assert self.solution.lengthOfLongestSubstringKDistinct("abcdef", 2) == 2
    
    # Edge cases - Empty and single character
    def test_empty_string(self):
        """Test empty string input."""
        assert self.solution.lengthOfLongestSubstringKDistinct("", 1) == 0
        assert self.solution.lengthOfLongestSubstringKDistinct("", 0) == 0
    
    def test_single_character(self):
        """Test single character strings."""
        assert self.solution.lengthOfLongestSubstringKDistinct("a", 1) == 1
        assert self.solution.lengthOfLongestSubstringKDistinct("a", 2) == 1
        assert self.solution.lengthOfLongestSubstringKDistinct("a", 0) == 0
    
    # Edge cases - K values
    def test_k_zero(self):
        """Test when K is 0."""
        assert self.solution.lengthOfLongestSubstringKDistinct("abc", 0) == 0
        assert self.solution.lengthOfLongestSubstringKDistinct("aaa", 0) == 0
    
    def test_k_larger_than_distinct_chars(self):
        """Test when K is larger than number of distinct characters."""
        assert self.solution.lengthOfLongestSubstringKDistinct("aab", 5) == 3
        assert self.solution.lengthOfLongestSubstringKDistinct("abc", 10) == 3
        assert self.solution.lengthOfLongestSubstringKDistinct("aaaa", 2) == 4
    
    def test_k_equals_distinct_chars(self):
        """Test when K equals number of distinct characters."""
        assert self.solution.lengthOfLongestSubstringKDistinct("abc", 3) == 3
        assert self.solution.lengthOfLongestSubstringKDistinct("aab", 2) == 3
    
    # Boundary conditions
    def test_all_same_characters(self):
        """Test strings with all identical characters."""
        assert self.solution.lengthOfLongestSubstringKDistinct("aaaa", 1) == 4
        assert self.solution.lengthOfLongestSubstringKDistinct("bbbb", 2) == 4
    
    def test_all_different_characters(self):
        """Test strings with all different characters."""
        assert self.solution.lengthOfLongestSubstringKDistinct("abcdef", 1) == 1
        assert self.solution.lengthOfLongestSubstringKDistinct("abcdef", 3) == 3
        assert self.solution.lengthOfLongestSubstringKDistinct("abcdef", 6) == 6
    
    def test_alternating_pattern(self):
        """Test alternating character patterns."""
        assert self.solution.lengthOfLongestSubstringKDistinct("abab", 2) == 4
        assert self.solution.lengthOfLongestSubstringKDistinct("abcabc", 2) == 2
        assert self.solution.lengthOfLongestSubstringKDistinct("ababab", 1) == 1
    
    # Complex patterns
    def test_repeated_substrings(self):
        """Test strings with repeated substring patterns."""
        assert self.solution.lengthOfLongestSubstringKDistinct("abcabcbb", 2) == 4  # "bcbb" or "cabb"
        assert self.solution.lengthOfLongestSubstringKDistinct("pwwkew", 2) == 3   # "pww" or "wke"
    
    def test_long_valid_substring_at_end(self):
        """Test cases where longest substring is at the end."""
        assert self.solution.lengthOfLongestSubstringKDistinct("abcdddd", 2) == 5  # "cdddd"
        assert self.solution.lengthOfLongestSubstringKDistinct("xyzaaa", 1) == 3   # "aaa"
    
    def test_long_valid_substring_at_start(self):
        """Test cases where longest substring is at the start."""
        assert self.solution.lengthOfLongestSubstringKDistinct("aaabcd", 1) == 3   # "aaa"
        assert self.solution.lengthOfLongestSubstringKDistinct("aabbxyz", 2) == 4  # "aabb"
    
    # Special characters and case sensitivity
    def test_special_characters(self):
        """Test strings with special characters."""
        assert self.solution.lengthOfLongestSubstringKDistinct("a!b@a!", 2) == 2   # Any 2 consecutive distinct chars
        assert self.solution.lengthOfLongestSubstringKDistinct("123321", 2) == 4   # "3321" or "1233" with 2 distinct chars
        assert self.solution.lengthOfLongestSubstringKDistinct("a b a", 2) == 3    # "a b" or " b "
    
    def test_case_sensitivity(self):
        """Test case sensitivity (A and a are different)."""
        assert self.solution.lengthOfLongestSubstringKDistinct("AaBbAa", 2) == 2
        assert self.solution.lengthOfLongestSubstringKDistinct("AaBbAa", 4) == 6
    
    # Performance edge cases
    def test_large_k_small_string(self):
        """Test very large K with small string."""
        assert self.solution.lengthOfLongestSubstringKDistinct("ab", 1000) == 2
    
    def test_medium_length_string(self):
        """Test medium length strings for performance."""
        s = "a" * 100 + "b" * 100 + "c" * 100
        assert self.solution.lengthOfLongestSubstringKDistinct(s, 2) == 200
        assert self.solution.lengthOfLongestSubstringKDistinct(s, 1) == 100
        assert self.solution.lengthOfLongestSubstringKDistinct(s, 3) == 300
    
    def test_sliding_window_efficiency(self):
        """Test that sliding window works efficiently."""
        # Pattern that requires window shrinking
        s = "abcdefghijklmnop"
        assert self.solution.lengthOfLongestSubstringKDistinct(s, 3) == 3
        
        # Pattern with many repeated shrinking operations
        s = "abcabcabcabc"
        assert self.solution.lengthOfLongestSubstringKDistinct(s, 2) == 2  # Any 2 consecutive distinct chars
    
    # Regression tests for potential bugs
    def test_window_shrinking_correctness(self):
        """Test that window shrinking maintains correct character counts."""
        # This tests the deletion logic in the while loop
        assert self.solution.lengthOfLongestSubstringKDistinct("abcabc", 2) == 2
        assert self.solution.lengthOfLongestSubstringKDistinct("aabbcc", 2) == 4
    
    def test_character_frequency_tracking(self):
        """Test that character frequencies are tracked correctly."""
        # Tests both increment and decrement of character counts
        assert self.solution.lengthOfLongestSubstringKDistinct("aaabbbccc", 2) == 6
        assert self.solution.lengthOfLongestSubstringKDistinct("abacbc", 2) == 3   # "aba" or "cbc"
    
    def test_result_update_timing(self):
        """Test that result is updated at correct times."""
        # Ensures result is only updated when window is valid
        assert self.solution.lengthOfLongestSubstringKDistinct("abcd", 2) == 2
        assert self.solution.lengthOfLongestSubstringKDistinct("aabbc", 3) == 5
    
    # Parameterized tests for systematic coverage
    @pytest.mark.parametrize("s,k,expected", [
        ("", 0, 0), ("", 1, 0), ("a", 0, 0), ("a", 1, 1),
        ("ab", 1, 1), ("ab", 2, 2), ("aab", 1, 2), ("aab", 2, 3),
        ("abc", 1, 1), ("abc", 2, 2), ("abc", 3, 3), ("abc", 4, 3),
        ("abcabc", 1, 1), ("abcabc", 2, 2), ("abcabc", 3, 6),
        ("aaabbb", 1, 3), ("aaabbb", 2, 6), ("aaabbb", 3, 6),
    ])
    def test_systematic_cases(self, s, k, expected):
        """Systematic test cases covering various combinations."""
        assert self.solution.lengthOfLongestSubstringKDistinct(s, k) == expected
    
    # Error condition tests (if applicable)
    def test_negative_k(self):
        """Test behavior with negative K values."""
        # The current implementation has a bug with negative K - it causes index errors
        # This test documents the current behavior and expects an exception
        with pytest.raises((KeyError, IndexError)):
            self.solution.lengthOfLongestSubstringKDistinct("abc", -1)
    
    # Unicode and international characters
    def test_unicode_characters(self):
        """Test with Unicode characters."""
        assert self.solution.lengthOfLongestSubstringKDistinct("αβγαβ", 2) == 2  # Any 2 consecutive distinct chars
        assert self.solution.lengthOfLongestSubstringKDistinct("🚀🌟🚀", 2) == 3  # All 3 chars, 2 distinct
        assert self.solution.lengthOfLongestSubstringKDistinct("café", 3) == 3    # "caf" (4 distinct chars total)