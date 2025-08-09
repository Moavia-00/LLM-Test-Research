import pytest
from leetcode_problems.distinct_subsequences import Solution


class TestNumDistinct:
    """Test suite for the numDistinct method with comprehensive coverage."""
    
    def setup_method(self):
        """Setup test fixture."""
        self.solution = Solution()
    
    # Basic functionality tests
    def test_empty_strings(self):
        """Test empty string cases."""
        assert self.solution.numDistinct("", "") == 1  # Empty subsequence of empty string
        assert self.solution.numDistinct("abc", "") == 1  # Empty subsequence always exists
        assert self.solution.numDistinct("", "a") == 0  # Cannot find non-empty in empty string
    
    def test_single_character_match(self):
        """Test single character matching."""
        assert self.solution.numDistinct("a", "a") == 1
        assert self.solution.numDistinct("b", "a") == 0
        assert self.solution.numDistinct("aa", "a") == 2  # Two ways to pick 'a'
        assert self.solution.numDistinct("aaa", "a") == 3  # Three ways to pick 'a'
    
    def test_single_character_no_match(self):
        """Test single character with no matches."""
        assert self.solution.numDistinct("xyz", "a") == 0
        assert self.solution.numDistinct("bcdef", "a") == 0
    
    def test_basic_subsequence_matching(self):
        """Test basic subsequence matching scenarios."""
        assert self.solution.numDistinct("abc", "abc") == 1  # Exact match
        assert self.solution.numDistinct("abc", "ab") == 1   # Prefix match
        assert self.solution.numDistinct("abc", "bc") == 1   # Suffix match
        assert self.solution.numDistinct("abc", "ac") == 1   # Skip middle
    
    def test_multiple_subsequences(self):
        """Test cases with multiple valid subsequences."""
        assert self.solution.numDistinct("rabbbit", "rabbit") == 3
        assert self.solution.numDistinct("babgbag", "bag") == 5
        assert self.solution.numDistinct("aabb", "ab") == 4  # a1b1, a1b2, a2b1, a2b2
    
    # Edge cases and boundary conditions
    def test_target_longer_than_source(self):
        """Test when target string is longer than source."""
        assert self.solution.numDistinct("a", "ab") == 0
        assert self.solution.numDistinct("abc", "abcd") == 0
        assert self.solution.numDistinct("", "a") == 0
        assert self.solution.numDistinct("short", "verylongstring") == 0
    
    def test_identical_strings(self):
        """Test identical strings."""
        assert self.solution.numDistinct("hello", "hello") == 1
        assert self.solution.numDistinct("test", "test") == 1
        assert self.solution.numDistinct("a", "a") == 1
    
    def test_repeated_characters_in_source(self):
        """Test source with repeated characters."""
        assert self.solution.numDistinct("aaa", "aa") == 3  # Choose 2 from 3 a's
        assert self.solution.numDistinct("aaaa", "aa") == 6  # Choose 2 from 4 a's
        assert self.solution.numDistinct("ababa", "aba") == 4  # Multiple ways to form "aba"
    
    def test_repeated_characters_in_target(self):
        """Test target with repeated characters."""
        assert self.solution.numDistinct("aab", "aa") == 1  # Only one way: first two a's
        assert self.solution.numDistinct("aaab", "aa") == 3  # Three ways to pick 2 a's from 3
        assert self.solution.numDistinct("banana", "ana") == 4  # Multiple "ana" subsequences
    
    def test_no_common_characters(self):
        """Test strings with no common characters."""
        assert self.solution.numDistinct("abc", "xyz") == 0
        assert self.solution.numDistinct("hello", "world") == 0
        assert self.solution.numDistinct("123", "456") == 0
    
    def test_partial_matches(self):
        """Test cases where only some characters match."""
        assert self.solution.numDistinct("abcdef", "ace") == 1
        assert self.solution.numDistinct("abcdef", "aef") == 1
        assert self.solution.numDistinct("abcdef", "xyz") == 0
        assert self.solution.numDistinct("programming", "gram") == 2  # Two ways: g(3)r(4)a(5)m(6) and g(3)r(4)a(5)m(7)
    
    # Complex scenarios
    def test_complex_repeated_patterns(self):
        """Test complex patterns with repetitions."""
        assert self.solution.numDistinct("aabdbaaba", "ab") == 8  # Multiple ways to form "ab"
        assert self.solution.numDistinct("aaabbbccc", "abc") == 27  # 3*3*3 ways
        assert self.solution.numDistinct("abcabc", "abc") == 4  # Multiple ways to form "abc"
    
    def test_interleaved_patterns(self):
        """Test interleaved character patterns."""
        assert self.solution.numDistinct("abab", "ab") == 3  # a1b1, a1b2, a2b2
        assert self.solution.numDistinct("abcabc", "ac") == 3  # a(0)c(2), a(0)c(5), a(3)c(5)
        assert self.solution.numDistinct("ababab", "aaa") == 1  # Only one way: a(0)a(2)a(4)
    
    def test_long_sequences(self):
        """Test longer sequences for correctness."""
        # Test with longer but manageable strings
        source = "a" * 10 + "b" * 10
        target = "a" * 5 + "b" * 5
        result = self.solution.numDistinct(source, target)
        assert result > 0  # Should have valid subsequences
        
        # Test with pattern
        assert self.solution.numDistinct("abcdefghijk", "ace") == 1
        assert self.solution.numDistinct("abcdefghijk", "aei") == 1
    
    # Performance and stress tests
    def test_performance_repeated_chars(self):
        """Test performance with many repeated characters."""
        # This tests the DP efficiency
        source = "a" * 15 + "b"
        target = "a" * 10 + "b"
        result = self.solution.numDistinct(source, target)
        # C(15,10) = 3003 ways to choose 10 a's from 15, then 1 way for b
        assert result == 3003
    
    def test_performance_alternating_pattern(self):
        """Test performance with alternating patterns."""
        source = "ab" * 10  # "ababab..."
        target = "ab" * 5   # "ababab..."
        result = self.solution.numDistinct(source, target)
        assert result > 0
    
    def test_large_input_handling(self):
        """Test that algorithm handles reasonably large inputs."""
        # Test with moderately large strings
        source = "abc" * 20  # 60 characters
        target = "abc" * 3   # 9 characters
        result = self.solution.numDistinct(source, target)
        assert result > 0
    
    # Specific algorithm logic tests
    def test_dp_initialization(self):
        """Test DP array initialization logic."""
        # These test the specific initialization conditions
        assert self.solution.numDistinct("a", "") == 1  # c == 0 case
        assert self.solution.numDistinct("", "a") == 0  # r == 0, c != 0 case
        assert self.solution.numDistinct("", "") == 1   # r == 0, c == 0 case
    
    def test_dp_recurrence_relation(self):
        """Test the DP recurrence relation."""
        # Test cases that exercise both branches of the recurrence
        assert self.solution.numDistinct("ab", "a") == 1   # Only dp[r-1][c] branch
        assert self.solution.numDistinct("aa", "a") == 2   # Both branches: dp[r-1][c] + dp[r-1][c-1]
        assert self.solution.numDistinct("ba", "a") == 1   # Only dp[r-1][c] branch (no match)
    
    def test_character_matching_logic(self):
        """Test the character matching logic in DP."""
        # Test exact character matching scenarios
        assert self.solution.numDistinct("abc", "a") == 1
        assert self.solution.numDistinct("abc", "b") == 1
        assert self.solution.numDistinct("abc", "c") == 1
        assert self.solution.numDistinct("abc", "d") == 0
    
    # Edge cases for boundary conditions
    def test_boundary_array_access(self):
        """Test boundary conditions for array access."""
        # These test that we don't go out of bounds
        assert self.solution.numDistinct("a", "a") == 1
        assert self.solution.numDistinct("ab", "ab") == 1
        assert self.solution.numDistinct("abc", "abc") == 1
    
    def test_off_by_one_scenarios(self):
        """Test scenarios that might cause off-by-one errors."""
        assert self.solution.numDistinct("ab", "b") == 1   # Last character match
        assert self.solution.numDistinct("ba", "a") == 1   # Last character match
        assert self.solution.numDistinct("abc", "c") == 1  # Last character only
    
    # Regression tests for known patterns
    def test_leetcode_examples(self):
        """Test known LeetCode examples."""
        assert self.solution.numDistinct("rabbbit", "rabbit") == 3
        assert self.solution.numDistinct("babgbag", "bag") == 5
    
    def test_fibonacci_like_growth(self):
        """Test cases that exhibit fibonacci-like growth in subsequences."""
        # Pattern where each position doubles possibilities
        assert self.solution.numDistinct("aa", "a") == 2
        assert self.solution.numDistinct("aaa", "a") == 3
        assert self.solution.numDistinct("aaaa", "a") == 4
    
    def test_combinatorial_patterns(self):
        """Test patterns that follow combinatorial mathematics."""
        # C(n,k) patterns
        assert self.solution.numDistinct("aaaa", "aa") == 6  # C(4,2) = 6
        assert self.solution.numDistinct("aaaaa", "aaa") == 10  # C(5,3) = 10
    
    # Error handling and robustness
    def test_string_type_handling(self):
        """Test string handling edge cases."""
        # Test with various string inputs
        assert self.solution.numDistinct("123", "1") == 1
        assert self.solution.numDistinct("!@#", "!") == 1
        assert self.solution.numDistinct("   ", " ") == 3  # Three spaces
    
    def test_unicode_characters(self):
        """Test with unicode characters."""
        assert self.solution.numDistinct("αβγ", "α") == 1
        assert self.solution.numDistinct("αα", "α") == 2
        assert self.solution.numDistinct("αβα", "αα") == 1
    
    def test_special_characters(self):
        """Test with special characters."""
        assert self.solution.numDistinct("a.b.c", ".") == 2
        assert self.solution.numDistinct("a-b-c", "-") == 2
        assert self.solution.numDistinct("a b c", " ") == 2
    
    # Comprehensive edge case matrix
    def test_comprehensive_edge_cases(self):
        """Comprehensive test of various edge case combinations."""
        test_cases = [
            ("", "", 1),
            ("a", "", 1),
            ("", "a", 0),
            ("a", "a", 1),
            ("a", "b", 0),
            ("ab", "a", 1),
            ("ab", "b", 1),
            ("ab", "ab", 1),
            ("ab", "ba", 0),
            ("aa", "a", 2),
            ("aab", "ab", 2),
            ("abb", "ab", 2),
        ]
        
        for source, target, expected in test_cases:
            result = self.solution.numDistinct(source, target)
            assert result == expected, f"Failed for s='{source}', t='{target}': expected {expected}, got {result}"


# Performance benchmark tests
class TestPerformance:
    """Performance tests for the numDistinct algorithm."""
    
    def setup_method(self):
        self.solution = Solution()
    
    @pytest.mark.performance
    def test_large_repeated_characters(self):
        """Test performance with large number of repeated characters."""
        import time
        
        # Test with moderately large repeated pattern
        source = "a" * 20 + "b"
        target = "a" * 10 + "b"
        
        start_time = time.time()
        result = self.solution.numDistinct(source, target)
        end_time = time.time()
        
        # Should complete quickly
        assert end_time - start_time < 1.0
        assert result > 0
    
    @pytest.mark.performance
    def test_complex_pattern_performance(self):
        """Test performance with complex patterns."""
        import time
        
        # Test with complex but manageable pattern
        source = "abc" * 15  # 45 characters
        target = "abc" * 5   # 15 characters
        
        start_time = time.time()
        result = self.solution.numDistinct(source, target)
        end_time = time.time()
        
        assert end_time - start_time < 2.0
        assert result > 0
    
    @pytest.mark.performance
    def test_worst_case_scenario(self):
        """Test worst-case scenario for the algorithm."""
        import time
        
        # Worst case: many repeated characters requiring full DP computation
        source = "a" * 25
        target = "a" * 12
        
        start_time = time.time()
        result = self.solution.numDistinct(source, target)
        end_time = time.time()
        
        assert end_time - start_time < 1.0
        # Result should be C(25,12)
        assert result > 0


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v", "--tb=short"])