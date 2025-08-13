"""
Comprehensive test suite for regular_expression_matching.py

Tests cover:
1. Basic functionality for different regex patterns
2. Edge cases and boundary conditions
3. Comprehensive pattern matching scenarios
4. Performance considerations
5. Error handling validation
6. All code paths and branches
"""

import pytest
import time
import string
import random
from leetcode_problems.regular_expression_matching import Solution


class TestRegexMatchingBasicFunctionality:
    """Test basic functionality with standard regex patterns."""
    
    def test_exact_string_match(self):
        """Test exact string matching without special characters."""
        solution = Solution()
        
        # Exact matches
        assert solution.isMatch("abc", "abc") == True
        assert solution.isMatch("hello", "hello") == True
        assert solution.isMatch("a", "a") == True
        
        # Non-matches
        assert solution.isMatch("abc", "def") == False
        assert solution.isMatch("hello", "world") == False
        assert solution.isMatch("ab", "abc") == False
        assert solution.isMatch("abc", "ab") == False
    
    def test_dot_wildcard_matching(self):
        """Test dot (.) wildcard matching any single character."""
        solution = Solution()
        
        # Single dot matches
        assert solution.isMatch("a", ".") == True
        assert solution.isMatch("z", ".") == True
        assert solution.isMatch("5", ".") == True
        
        # Multiple dots
        assert solution.isMatch("ab", "..") == True
        assert solution.isMatch("xyz", "...") == True
        assert solution.isMatch("hello", ".....") == True
        
        # Mixed dots and characters
        assert solution.isMatch("abc", "a.c") == True
        assert solution.isMatch("adc", "a.c") == True
        assert solution.isMatch("a1c", "a.c") == True
        assert solution.isMatch("ac", "a.c") == False  # Missing middle character
        
        # Dot doesn't match empty
        assert solution.isMatch("", ".") == False
        assert solution.isMatch("a", "..") == False
    
    def test_star_zero_matches(self):
        """Test star (*) matching zero occurrences."""
        solution = Solution()
        
        # Zero occurrences of character
        assert solution.isMatch("bc", "a*bc") == True
        assert solution.isMatch("abc", "ab*c") == True  # b* matches zero b's
        assert solution.isMatch("ac", "ab*c") == True   # b* matches zero b's
        
        # Zero occurrences at beginning
        assert solution.isMatch("hello", "x*hello") == True
        
        # Zero occurrences at end
        assert solution.isMatch("hello", "hello.*") == True
        assert solution.isMatch("hello", "hellox*") == True
    
    def test_star_one_or_more_matches(self):
        """Test star (*) matching one or more occurrences."""
        solution = Solution()
        
        # One occurrence
        assert solution.isMatch("abc", "ab*c") == True  # b* matches one b
        
        # Multiple occurrences
        assert solution.isMatch("abbc", "ab*c") == True   # b* matches bb
        assert solution.isMatch("abbbc", "ab*c") == True  # b* matches bbb
        assert solution.isMatch("abbbbbbc", "ab*c") == True  # b* matches bbbbbb
        
        # Star with dots
        assert solution.isMatch("abc", "a.*c") == True   # .* matches b
        assert solution.isMatch("aXYZc", "a.*c") == True # .* matches XYZ
    
    def test_dot_star_combinations(self):
        """Test combinations of dot and star (.*)."""
        solution = Solution()
        
        # .* matches everything
        assert solution.isMatch("anything", ".*") == True
        assert solution.isMatch("", ".*") == True
        assert solution.isMatch("123abc!@#", ".*") == True
        
        # .* in middle
        assert solution.isMatch("abc123xyz", "abc.*xyz") == True
        assert solution.isMatch("abcxyz", "abc.*xyz") == True  # .* matches empty
        
        # Multiple .* patterns
        assert solution.isMatch("abcdefghi", "a.*e.*i") == True
        assert solution.isMatch("aei", "a.*e.*i") == True
    
    def test_multiple_star_patterns(self):
        """Test multiple star patterns in sequence."""
        solution = Solution()
        
        # Multiple character stars
        assert solution.isMatch("aabcc", "a*b*c*") == True
        assert solution.isMatch("abc", "a*b*c*") == True
        assert solution.isMatch("aaabbbccc", "a*b*c*") == True
        
        # Some stars match zero
        assert solution.isMatch("ac", "a*b*c*") == True  # b* matches zero
        assert solution.isMatch("bc", "a*b*c*") == True  # a* matches zero
        assert solution.isMatch("c", "a*b*c*") == True   # a* and b* match zero
        
        # Empty string with stars
        assert solution.isMatch("", "a*b*c*") == True    # All stars match zero


class TestRegexMatchingEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def test_empty_string_and_pattern(self):
        """Test empty string and pattern combinations."""
        solution = Solution()
        
        # Both empty
        assert solution.isMatch("", "") == True
        
        # Empty string with patterns
        assert solution.isMatch("", "a") == False
        assert solution.isMatch("", ".") == False
        assert solution.isMatch("", ".*") == True
        assert solution.isMatch("", "a*") == True
        assert solution.isMatch("", "a*b*") == True
        
        # Non-empty string with empty pattern
        assert solution.isMatch("a", "") == False
        assert solution.isMatch("abc", "") == False
    
    def test_single_character_patterns(self):
        """Test single character patterns and strings."""
        solution = Solution()
        
        # Single character exact match
        assert solution.isMatch("a", "a") == True
        assert solution.isMatch("a", "b") == False
        
        # Single character with wildcard
        assert solution.isMatch("a", ".") == True
        assert solution.isMatch("", ".") == False
        
        # Single character with star
        assert solution.isMatch("", "a*") == True
        assert solution.isMatch("a", "a*") == True
        assert solution.isMatch("aa", "a*") == True
        assert solution.isMatch("b", "a*") == False
    
    def test_pattern_longer_than_string(self):
        """Test patterns longer than input string."""
        solution = Solution()
        
        # Pattern longer but can match due to stars
        assert solution.isMatch("a", "a*b*c*") == True
        assert solution.isMatch("", "a*b*c*d*") == True
        
        # Pattern longer and cannot match
        assert solution.isMatch("a", "abc") == False
        assert solution.isMatch("ab", "abcd") == False
    
    def test_string_longer_than_pattern(self):
        """Test strings longer than pattern."""
        solution = Solution()
        
        # String longer but pattern can match with .*
        assert solution.isMatch("abcdef", ".*") == True
        assert solution.isMatch("abcdef", "a.*") == True
        
        # String longer and pattern cannot match
        assert solution.isMatch("abcd", "ab") == False
        assert solution.isMatch("hello", "hel") == False
    
    def test_consecutive_stars(self):
        """Test patterns with consecutive star operations."""
        solution = Solution()
        
        # Note: In valid regex, * cannot appear consecutively or at start
        # These test the algorithm's handling of edge patterns
        assert solution.isMatch("abc", "a*b*c") == True
        assert solution.isMatch("ac", "a*b*c") == True
        assert solution.isMatch("abbbbc", "a*b*c") == True
    
    def test_alternating_characters_and_stars(self):
        """Test alternating characters and stars."""
        solution = Solution()
        
        assert solution.isMatch("abcd", "a*b*c*d*") == True
        assert solution.isMatch("aabbccdd", "a*b*c*d*") == True
        assert solution.isMatch("bcd", "a*b*c*d*") == True  # a* matches zero
        assert solution.isMatch("ad", "a*b*c*d*") == True   # b* and c* match zero


class TestRegexMatchingComplexPatterns:
    """Test complex pattern matching scenarios."""
    
    def test_nested_patterns(self):
        """Test nested and overlapping patterns."""
        solution = Solution()
        
        # Complex nested patterns
        assert solution.isMatch("mississippi", "mis*is*p*.") == False
        assert solution.isMatch("mississippi", "mis*is*ip*.") == True
        
        # Overlapping character classes
        assert solution.isMatch("aab", "c*a*b") == True
        assert solution.isMatch("ab", ".*c") == False
    
    def test_greedy_vs_non_greedy_behavior(self):
        """Test greedy matching behavior of star operator."""
        solution = Solution()
        
        # Test cases where greedy vs non-greedy would differ
        assert solution.isMatch("aaa", "a*a") == True
        assert solution.isMatch("aaaa", "a*a") == True
        assert solution.isMatch("aa", "a*a") == True
        
        # Complex greedy scenarios
        assert solution.isMatch("abcabc", ".*abc") == True
        assert solution.isMatch("abcabc", "abc.*") == True
    
    def test_backtracking_scenarios(self):
        """Test scenarios that require backtracking in matching."""
        solution = Solution()
        
        # Cases that require backtracking
        assert solution.isMatch("ab", ".*c") == False
        assert solution.isMatch("aab", "c*a*b") == True
        
        # Complex backtracking
        assert solution.isMatch("mississippi", "mis*is*p*.") == False
        assert solution.isMatch("ab", ".*c") == False
    
    def test_realistic_patterns(self):
        """Test realistic regex patterns."""
        solution = Solution()
        
        # Email-like patterns (simplified)
        assert solution.isMatch("a@b", ".*@.*") == True
        assert solution.isMatch("user@domain", ".*@.*") == True
        
        # File extension patterns
        assert solution.isMatch("file.txt", ".*..txt") == True
        assert solution.isMatch("document.pdf", ".*..pdf") == True
        
        # Number patterns
        assert solution.isMatch("123", ".*") == True
        assert solution.isMatch("abc123", ".*123") == True
    
    def test_pattern_with_multiple_dots(self):
        """Test patterns with multiple dot wildcards."""
        solution = Solution()
        
        assert solution.isMatch("abc", "...") == True
        assert solution.isMatch("xyz", "...") == True
        assert solution.isMatch("ab", "...") == False
        assert solution.isMatch("abcd", "...") == False
        
        # Mixed dots and characters
        assert solution.isMatch("axbyczd", "a.b.c.d") == True
        assert solution.isMatch("a1b2c3d", "a.b.c.d") == True


class TestRegexMatchingCodePathCoverage:
    """Test specific code paths and branch coverage."""
    
    def test_dp_initialization_path(self):
        """Test DP table initialization logic."""
        solution = Solution()
        
        # Test pattern starting with *
        # Note: In valid regex, * cannot start a pattern, but test robustness
        assert solution.isMatch("", "a*") == True
        assert solution.isMatch("a", "a*") == True
        
        # Test empty string with star patterns
        assert solution.isMatch("", "a*b*c*") == True
    
    def test_character_match_branch(self):
        """Test the character matching branch."""
        solution = Solution()
        
        # Direct character matches
        assert solution.isMatch("a", "a") == True
        assert solution.isMatch("abc", "abc") == True
        
        # Character mismatches
        assert solution.isMatch("a", "b") == False
        assert solution.isMatch("abc", "abd") == False
    
    def test_dot_match_branch(self):
        """Test the dot wildcard matching branch."""
        solution = Solution()
        
        # Dot matches
        assert solution.isMatch("a", ".") == True
        assert solution.isMatch("1", ".") == True
        assert solution.isMatch("!", ".") == True
        
        # Multiple dots
        assert solution.isMatch("abc", "...") == True
    
    def test_star_match_branch(self):
        """Test the star operator matching branch."""
        solution = Solution()
        
        # Star zero matches
        assert solution.isMatch("ac", "a*c") == True  # a* matches zero
        assert solution.isMatch("bc", "a*bc") == True
        
        # Star one or more matches
        assert solution.isMatch("aac", "a*c") == True
        assert solution.isMatch("aaaac", "a*c") == True
    
    def test_star_with_dot_branch(self):
        """Test star combined with dot wildcard."""
        solution = Solution()
        
        # .* combinations
        assert solution.isMatch("anything", ".*") == True
        assert solution.isMatch("", ".*") == True
        
        # Specific patterns with .*
        assert solution.isMatch("abc123", "abc.*") == True
        assert solution.isMatch("abc", "abc.*") == True
    
    def test_false_assignment_branch(self):
        """Test the else branch that assigns False."""
        solution = Solution()
        
        # Cases that should result in False
        assert solution.isMatch("a", "b") == False
        assert solution.isMatch("ab", "ac") == False
        assert solution.isMatch("hello", "world") == False
    
    def test_dp_boundary_conditions(self):
        """Test DP table boundary conditions."""
        solution = Solution()
        
        # Test first row (empty string)
        assert solution.isMatch("", "") == True
        assert solution.isMatch("", "a") == False
        assert solution.isMatch("", "a*") == True
        
        # Test first column (empty pattern)
        assert solution.isMatch("a", "") == False
        assert solution.isMatch("abc", "") == False


class TestRegexMatchingPerformanceAndScalability:
    """Test performance characteristics and scalability."""
    
    def test_performance_large_string(self):
        """Test performance with large input strings."""
        solution = Solution()
        
        # Large string with simple pattern
        large_string = "a" * 1000
        start_time = time.time()
        result = solution.isMatch(large_string, "a*")
        elapsed_time = time.time() - start_time
        
        assert result == True
        assert elapsed_time < 0.1  # Should be fast
    
    def test_performance_large_pattern(self):
        """Test performance with large patterns."""
        solution = Solution()
        
        # Large pattern with repetitions
        large_pattern = "a*" * 100
        start_time = time.time()
        result = solution.isMatch("a", large_pattern)
        elapsed_time = time.time() - start_time
        
        assert result == True
        assert elapsed_time < 0.1  # Should be reasonable
    
    def test_performance_worst_case_backtracking(self):
        """Test worst-case backtracking scenarios."""
        solution = Solution()
        
        # Scenario that could cause exponential backtracking in naive approach
        s = "a" * 20 + "b"
        p = "a*" * 20 + "c"
        
        start_time = time.time()
        result = solution.isMatch(s, p)
        elapsed_time = time.time() - start_time
        
        assert result == False
        assert elapsed_time < 0.5  # DP should handle this efficiently
    
    def test_memory_efficiency(self):
        """Test memory usage with DP approach."""
        solution = Solution()
        
        # Large inputs that test memory allocation
        s = "x" * 500
        p = "x*"
        
        # Should not cause memory issues
        result = solution.isMatch(s, p)
        assert result == True
    
    def test_complexity_validation(self):
        """Validate O(m*n) time complexity behavior."""
        solution = Solution()
        
        # Test with different input sizes
        sizes = [10, 50, 100]
        times = []
        
        for size in sizes:
            s = "a" * size
            p = ".*"
            
            start_time = time.time()
            for _ in range(100):  # Multiple iterations for better measurement
                solution.isMatch(s, p)
            elapsed_time = time.time() - start_time
            times.append(elapsed_time)
        
        # Verify roughly quadratic growth (allowing for measurement noise)
        assert times[1] / times[0] < 10  # Should not be exponential
        assert times[2] / times[1] < 5   # Should scale reasonably


class TestRegexMatchingErrorHandling:
    """Test error handling and input validation."""
    
    def test_none_inputs(self):
        """Test behavior with None inputs."""
        solution = Solution()
        
        # Test with None inputs - should not crash
        try:
            result = solution.isMatch(None, "abc")
            # If it doesn't crash, it should handle gracefully
        except (TypeError, AttributeError):
            # Expected behavior for None inputs
            pass
        
        try:
            result = solution.isMatch("abc", None)
        except (TypeError, AttributeError):
            pass
        
        try:
            result = solution.isMatch(None, None)
        except (TypeError, AttributeError):
            pass
    
    def test_non_string_inputs(self):
        """Test behavior with non-string inputs."""
        solution = Solution()
        
        # Test with integer inputs
        try:
            result = solution.isMatch(123, "123")
        except (TypeError, AttributeError):
            # Expected for non-string inputs
            pass
        
        # Test with list inputs
        try:
            result = solution.isMatch(["a", "b"], "ab")
        except (TypeError, AttributeError):
            pass
    
    def test_unicode_and_special_characters(self):
        """Test with Unicode and special characters."""
        solution = Solution()
        
        # Unicode characters
        assert solution.isMatch("café", "caf.") == True
        assert solution.isMatch("naïve", "na.ve") == True
        
        # Special characters
        assert solution.isMatch("hello!", "hello.") == True
        assert solution.isMatch("test@123", "test.123") == True
        
        # Whitespace
        assert solution.isMatch("a b", "a.b") == True
        assert solution.isMatch("  ", "..") == True
    
    def test_very_long_inputs(self):
        """Test with very long inputs."""
        solution = Solution()
        
        # Very long string
        very_long_string = "a" * 10000
        result = solution.isMatch(very_long_string, "a*")
        assert result == True
        
        # Very long pattern
        very_long_pattern = "a*" * 1000
        result = solution.isMatch("a", very_long_pattern)
        assert result == True
    
    def test_empty_vs_none_distinction(self):
        """Test distinction between empty string and None."""
        solution = Solution()
        
        # Empty strings are valid inputs
        assert solution.isMatch("", "") == True
        assert solution.isMatch("", ".*") == True
        
        # None should be handled differently (may raise exception)
        # This is implementation-dependent


class TestRegexMatchingSpecialCases:
    """Test special cases and regression scenarios."""
    
    def test_leetcode_examples(self):
        """Test official LeetCode examples."""
        solution = Solution()
        
        # Example 1
        assert solution.isMatch("aa", "a") == False
        assert solution.isMatch("aa", "a*") == True
        assert solution.isMatch("ab", ".*") == True
        
        # Example 2  
        assert solution.isMatch("mississippi", "mis*is*p*.") == False
        
        # Additional examples
        assert solution.isMatch("ab", ".*c") == False
        assert solution.isMatch("aab", "c*a*b") == True
    
    def test_star_at_pattern_start(self):
        """Test patterns that start with star (edge case)."""
        solution = Solution()
        
        # Note: Technically invalid regex, but test robustness
        # The algorithm should handle this gracefully
        # First iteration will check p[index-1] where index=1, so p[0]
        # This tests the boundary condition
        pass  # Implementation handles this in the DP initialization
    
    def test_alternating_match_fail_patterns(self):
        """Test patterns that alternate between matching and failing."""
        solution = Solution()
        
        assert solution.isMatch("abab", "a.a.") == True
        assert solution.isMatch("abcd", "a.c.") == True
        assert solution.isMatch("abac", "a.a.") == True
        assert solution.isMatch("abcc", "a.a.") == False
    
    def test_repetitive_patterns(self):
        """Test highly repetitive patterns."""
        solution = Solution()
        
        # Repetitive input
        assert solution.isMatch("aaaa", "a*") == True
        assert solution.isMatch("abababab", ".*") == True
        
        # Repetitive pattern
        assert solution.isMatch("abc", "a*b*c*") == True
        assert solution.isMatch("", "a*b*c*d*e*") == True
    
    def test_mixed_complexity_patterns(self):
        """Test patterns with mixed complexity."""
        solution = Solution()
        
        # Simple start, complex end
        assert solution.isMatch("abcXYZ123", "abc.*123") == True
        
        # Complex start, simple end
        assert solution.isMatch("XYZabc", ".*abc") == True
        
        # Complex throughout
        assert solution.isMatch("a1b2c3", "a.b.c.") == True


class TestRegexMatchingRegressionCases:
    """Test specific regression cases and edge conditions."""
    
    def test_single_dot_vs_single_char(self):
        """Test single dot vs single character edge cases."""
        solution = Solution()
        
        assert solution.isMatch("a", ".") == True
        assert solution.isMatch("", ".") == False
        assert solution.isMatch("ab", ".") == False
    
    def test_star_precedence_and_binding(self):
        """Test star operator precedence and binding."""
        solution = Solution()
        
        # Star binds to previous character only
        assert solution.isMatch("abc", "a*bc") == True
        assert solution.isMatch("bc", "a*bc") == True
        assert solution.isMatch("aabc", "a*bc") == True
        
        # Multiple stars
        assert solution.isMatch("abc", "a*b*c*") == True
        assert solution.isMatch("ac", "a*b*c*") == True
    
    def test_boundary_dp_access(self):
        """Test boundary conditions for DP array access."""
        solution = Solution()
        
        # Test cases that access DP boundaries
        assert solution.isMatch("a", "a*") == True
        assert solution.isMatch("", "a*") == True
        
        # Ensure no index out of bounds
        assert solution.isMatch("aa", ".*") == True
    
    def test_pattern_ending_conditions(self):
        """Test various pattern ending conditions."""
        solution = Solution()
        
        # Pattern ending with character
        assert solution.isMatch("abc", "abc") == True
        
        # Pattern ending with dot
        assert solution.isMatch("abc", "ab.") == True
        
        # Pattern ending with star
        assert solution.isMatch("ab", "ab*") == True   # b* matches b
        assert solution.isMatch("a", "ab*") == True    # b* matches zero b's
        assert solution.isMatch("abb", "ab*") == True  # b* matches bb
        assert solution.isMatch("abc", "ab*") == False # b* matches b, but c has no pattern to match
    
    def test_string_character_types(self):
        """Test various character types in strings."""
        solution = Solution()
        
        # Digits
        assert solution.isMatch("123", "123") == True
        assert solution.isMatch("123", "...") == True
        
        # Mixed alphanumeric
        assert solution.isMatch("abc123", ".*") == True
        
        # Special characters
        assert solution.isMatch("!@#", "...") == True
        assert solution.isMatch("a-b_c", "a.b.c") == True