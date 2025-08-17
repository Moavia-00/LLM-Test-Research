"""
Comprehensive pytest unit tests for wildcard_matching.py

This module provides complete test coverage for the Solution.isMatch method,
including basic matching, wildcard patterns, edge cases, performance tests,
and error handling.

Wildcard patterns:
- '?' matches any single character
- '*' matches any sequence of characters (including empty sequence)
"""

import pytest
import time
from leetcode_problems.wildcard_matching import Solution


class TestWildcardMatching:
    """Test class for wildcard pattern matching."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    # Test basic string matching without wildcards
    def test_exact_string_match(self):
        """Test exact string matching without any wildcards."""
        test_cases = [
            ("", "", True),
            ("a", "a", True),
            ("abc", "abc", True),
            ("hello", "hello", True),
            ("test123", "test123", True),
        ]
        
        for s, p, expected in test_cases:
            result = self.solution.isMatch(s, p)
            assert result == expected, f"Failed for s='{s}', p='{p}': expected {expected}, got {result}"
    
    def test_exact_string_mismatch(self):
        """Test exact string mismatches without wildcards."""
        test_cases = [
            ("a", "b", False),
            ("abc", "abd", False),
            ("hello", "world", False),
            ("test", "testing", False),
            ("testing", "test", False),
            ("", "a", False),
            ("a", "", False),
        ]
        
        for s, p, expected in test_cases:
            result = self.solution.isMatch(s, p)
            assert result == expected, f"Failed for s='{s}', p='{p}': expected {expected}, got {result}"
    
    # Test '?' wildcard functionality
    def test_single_question_mark(self):
        """Test single '?' wildcard matching."""
        test_cases = [
            ("a", "?", True),
            ("b", "?", True),
            ("1", "?", True),
            ("", "?", False),  # ? must match exactly one character
            ("ab", "?", False),  # ? matches only one character
        ]
        
        for s, p, expected in test_cases:
            result = self.solution.isMatch(s, p)
            assert result == expected, f"Failed for s='{s}', p='{p}': expected {expected}, got {result}"
    
    def test_multiple_question_marks(self):
        """Test multiple '?' wildcards."""
        test_cases = [
            ("ab", "??", True),
            ("abc", "???", True),
            ("hello", "?????", True),
            ("test", "?e?t", True),
            ("abcd", "a?c?", True),
            ("", "??", False),
            ("a", "??", False),
            ("abc", "??", False),  # Not enough characters
            ("ab", "???", False),  # Too many ?'s
        ]
        
        for s, p, expected in test_cases:
            result = self.solution.isMatch(s, p)
            assert result == expected, f"Failed for s='{s}', p='{p}': expected {expected}, got {result}"
    
    def test_question_mark_with_literals(self):
        """Test '?' mixed with literal characters."""
        test_cases = [
            ("cat", "c?t", True),
            ("dog", "d?g", True),
            ("hello", "h?llo", True),
            ("test", "t??t", True),
            ("abcd", "?bc?", True),
            ("cat", "c?d", False),
            ("hello", "h?elo", False),
            ("test", "t?st", True),  # ? matches 'e', pattern becomes "test"
        ]
        
        for s, p, expected in test_cases:
            result = self.solution.isMatch(s, p)
            assert result == expected, f"Failed for s='{s}', p='{p}': expected {expected}, got {result}"
    
    # Test '*' wildcard functionality
    def test_single_asterisk_patterns(self):
        """Test single '*' wildcard patterns."""
        test_cases = [
            ("", "*", True),  # * can match empty sequence
            ("a", "*", True),
            ("abc", "*", True),
            ("hello", "*", True),
            ("anything", "*", True),
        ]
        
        for s, p, expected in test_cases:
            result = self.solution.isMatch(s, p)
            assert result == expected, f"Failed for s='{s}', p='{p}': expected {expected}, got {result}"
    
    def test_asterisk_with_prefix(self):
        """Test '*' with prefix patterns."""
        test_cases = [
            ("abc", "a*", True),
            ("hello", "h*", True),
            ("test", "te*", True),
            ("abcd", "abc*", True),
            ("", "a*", False),  # Can't match prefix 'a'
            ("hello", "x*", False),  # Wrong prefix
            ("test", "testing*", False),  # Prefix too long
        ]
        
        for s, p, expected in test_cases:
            result = self.solution.isMatch(s, p)
            assert result == expected, f"Failed for s='{s}', p='{p}': expected {expected}, got {result}"
    
    def test_asterisk_with_suffix(self):
        """Test '*' with suffix patterns."""
        test_cases = [
            ("abc", "*c", True),
            ("hello", "*o", True),
            ("test", "*st", True),
            ("abcd", "*cd", True),
            ("", "*a", False),  # Can't match suffix 'a'
            ("hello", "*x", False),  # Wrong suffix
            ("test", "*testing", False),  # Suffix too long
        ]
        
        for s, p, expected in test_cases:
            result = self.solution.isMatch(s, p)
            assert result == expected, f"Failed for s='{s}', p='{p}': expected {expected}, got {result}"
    
    def test_asterisk_with_prefix_and_suffix(self):
        """Test '*' with both prefix and suffix."""
        test_cases = [
            ("abc", "a*c", True),
            ("hello", "h*o", True),
            ("testing", "t*g", True),
            ("abcdef", "a*f", True),
            ("aa", "a*a", True),  # * matches 'a' in middle
            ("abc", "a*d", False),  # Wrong suffix
            ("hello", "x*o", False),  # Wrong prefix
            ("test", "te*ing", False),  # Suffix doesn't match
        ]
        
        for s, p, expected in test_cases:
            result = self.solution.isMatch(s, p)
            assert result == expected, f"Failed for s='{s}', p='{p}': expected {expected}, got {result}"
    
    def test_multiple_asterisks(self):
        """Test multiple '*' wildcards."""
        test_cases = [
            ("abc", "a*b*c", True),
            ("hello", "h*l*o", True),
            ("abcdef", "a*c*f", True),
            ("", "**", True),  # Multiple * can match empty
            ("test", "*e*t", True),
            ("abcd", "*b*d", True),
            ("hello", "h*x*o", False),  # Middle part doesn't exist
            ("test", "t*e*s*x", False),  # Last part doesn't match
        ]
        
        for s, p, expected in test_cases:
            result = self.solution.isMatch(s, p)
            assert result == expected, f"Failed for s='{s}', p='{p}': expected {expected}, got {result}"
    
    # Test mixed wildcards
    def test_mixed_wildcards(self):
        """Test patterns with both '?' and '*'."""
        test_cases = [
            ("abc", "?*", True),
            ("hello", "h?*", True),
            ("test", "?e*", True),
            ("abcd", "a?*d", True),
            ("hello", "h?ll*", True),
            ("testing", "?est*", True),
            ("", "?*", False),  # ? requires at least one character
            ("hello", "x?*", False),  # Wrong first character
            ("test", "te?x*", False),  # Middle character mismatch
        ]
        
        for s, p, expected in test_cases:
            result = self.solution.isMatch(s, p)
            assert result == expected, f"Failed for s='{s}', p='{p}': expected {expected}, got {result}"
    
    def test_complex_mixed_patterns(self):
        """Test complex patterns with multiple wildcards."""
        test_cases = [
            ("abcdef", "a?c*f", True),
            ("hello", "h?*o", True),
            ("testing", "t?st*g", True),
            ("abcdefg", "a*c?e*", True),
            ("complex", "c?*x", True),
            ("pattern", "p?t*n", True),
            ("hello", "h?*x", False),
            ("testing", "t?*y", False),
            ("abcdef", "a?x*f", False),
        ]
        
        for s, p, expected in test_cases:
            result = self.solution.isMatch(s, p)
            assert result == expected, f"Failed for s='{s}', p='{p}': expected {expected}, got {result}"
    
    # Test edge cases
    def test_empty_strings(self):
        """Test edge cases with empty strings."""
        test_cases = [
            ("", "", True),
            ("", "*", True),
            ("", "**", True),
            ("", "***", True),
            ("", "?", False),
            ("", "a", False),
            ("", "a*", False),
            ("", "*a", False),
        ]
        
        for s, p, expected in test_cases:
            result = self.solution.isMatch(s, p)
            assert result == expected, f"Failed for s='{s}', p='{p}': expected {expected}, got {result}"
    
    def test_pattern_only_wildcards(self):
        """Test patterns consisting only of wildcards."""
        test_cases = [
            ("a", "*", True),
            ("ab", "*", True),
            ("abc", "*", True),
            ("a", "?", True),
            ("ab", "??", True),
            ("abc", "???", True),
            ("ab", "?*", True),
            ("abc", "?*", True),
            ("abc", "*?", True),
            ("", "?", False),
            ("a", "??", False),
            ("ab", "???", False),
        ]
        
        for s, p, expected in test_cases:
            result = self.solution.isMatch(s, p)
            assert result == expected, f"Failed for s='{s}', p='{p}': expected {expected}, got {result}"
    
    def test_consecutive_asterisks(self):
        """Test patterns with consecutive asterisks."""
        test_cases = [
            ("abc", "**", True),
            ("hello", "***", True),
            ("test", "****", True),
            ("", "**", True),
            ("a", "a**", True),
            ("abc", "**c", True),
            ("hello", "h**o", True),
            ("test", "**st", True),
        ]
        
        for s, p, expected in test_cases:
            result = self.solution.isMatch(s, p)
            assert result == expected, f"Failed for s='{s}', p='{p}': expected {expected}, got {result}"
    
    # Test LeetCode-style examples
    def test_leetcode_examples(self):
        """Test examples from LeetCode problem."""
        test_cases = [
            ("aa", "a", False),
            ("aa", "*", True),
            ("cb", "?a", False),
            ("adceb", "*a*b*", True),
            ("acdcb", "a*c?b", False),
            ("", "*", True),
            ("", "?", False),
        ]
        
        for s, p, expected in test_cases:
            result = self.solution.isMatch(s, p)
            assert result == expected, f"Failed for s='{s}', p='{p}': expected {expected}, got {result}"
    
    # Test performance with large inputs
    def test_performance_large_strings(self):
        """Test performance with large input strings."""
        # Create large test strings
        large_string = "a" * 1000
        large_pattern = "*" + "a" * 500 + "*"
        
        start_time = time.time()
        result = self.solution.isMatch(large_string, large_pattern)
        end_time = time.time()
        
        assert result == True
        assert end_time - start_time < 1.0, f"Performance too slow: {end_time - start_time}s"
    
    def test_performance_complex_patterns(self):
        """Test performance with complex patterns."""
        # Create complex pattern with many wildcards
        test_string = "abcdefghijklmnop"
        complex_pattern = "a?c*f?h*k?m*p"
        
        start_time = time.time()
        result = self.solution.isMatch(test_string, complex_pattern)
        end_time = time.time()
        
        assert result == True
        assert end_time - start_time < 0.1, f"Performance too slow: {end_time - start_time}s"
    
    def test_performance_worst_case(self):
        """Test performance worst-case scenario."""
        # Worst case: many * followed by specific pattern
        test_string = "a" * 20 + "b"
        worst_pattern = "*" * 10 + "a" * 20 + "b"
        
        start_time = time.time()
        result = self.solution.isMatch(test_string, worst_pattern)
        end_time = time.time()
        
        assert result == True
        assert end_time - start_time < 0.5, f"Performance too slow: {end_time - start_time}s"
    
    # Test error handling
    def test_none_input(self):
        """Test behavior with None input."""
        with pytest.raises((TypeError, AttributeError)):
            self.solution.isMatch(None, "test")
        
        with pytest.raises((TypeError, AttributeError)):
            self.solution.isMatch("test", None)
        
        with pytest.raises((TypeError, AttributeError)):
            self.solution.isMatch(None, None)
    
    def test_non_string_input(self):
        """Test behavior with non-string input."""
        # The algorithm may handle non-strings by causing errors during processing
        try:
            result = self.solution.isMatch(123, "test")
            # If it doesn't raise an error, just check it returns a boolean
            assert isinstance(result, bool)
        except (TypeError, AttributeError):
            pass  # Expected behavior
        
        try:
            result = self.solution.isMatch("test", 123)
            assert isinstance(result, bool)
        except (TypeError, AttributeError):
            pass  # Expected behavior
        
        try:
            result = self.solution.isMatch([], "test")
            assert isinstance(result, bool)
        except (TypeError, AttributeError):
            pass  # Expected behavior
    
    # Test special characters and unicode
    def test_special_characters(self):
        """Test matching with special characters."""
        test_cases = [
            ("hello!", "hello!", True),
            ("test@123", "test@123", True),
            ("a#b$c", "a#b$c", True),
            ("hello!", "hello?", True),
            ("test@123", "test*", True),
            ("a#b$c", "*$c", True),
            ("hello!", "hello@", False),
            ("test@123", "test#*", False),
        ]
        
        for s, p, expected in test_cases:
            result = self.solution.isMatch(s, p)
            assert result == expected, f"Failed for s='{s}', p='{p}': expected {expected}, got {result}"
    
    def test_unicode_characters(self):
        """Test matching with unicode characters."""
        test_cases = [
            ("café", "café", True),
            ("naïve", "naïve", True),
            ("résumé", "résumé", True),
            ("café", "caf?", True),
            ("naïve", "na*e", True),
            ("résumé", "*mé", True),
            ("café", "cafe", False),  # Different characters
            ("naïve", "naive", False),  # Different characters
        ]
        
        for s, p, expected in test_cases:
            result = self.solution.isMatch(s, p)
            assert result == expected, f"Failed for s='{s}', p='{p}': expected {expected}, got {result}"
    
    # Test boundary conditions
    def test_very_long_patterns(self):
        """Test with very long patterns."""
        # Long pattern with many consecutive wildcards
        long_pattern = "*" * 100 + "end"
        test_string = "beginning middle end"
        
        result = self.solution.isMatch(test_string, long_pattern)
        assert result == True
        
        # Long pattern that doesn't match
        long_pattern_no_match = "*" * 100 + "xyz"
        result = self.solution.isMatch(test_string, long_pattern_no_match)
        assert result == False
    
    def test_alternating_wildcards(self):
        """Test patterns with alternating wildcards."""
        test_cases = [
            ("abcdef", "?*?*?*", True),
            ("hello", "?*?*", True),
            ("test", "*?*?", True),
            ("a", "?*?*", False),  # Not enough characters
            ("ab", "*?*?*", True),  # * can match empty, so pattern becomes "??" which matches "ab"
        ]
        
        for s, p, expected in test_cases:
            result = self.solution.isMatch(s, p)
            assert result == expected, f"Failed for s='{s}', p='{p}': expected {expected}, got {result}"
    
    def test_edge_case_patterns(self):
        """Test various edge case patterns."""
        test_cases = [
            # Pattern longer than string
            ("ab", "abc", False),
            ("", "a", False),
            
            # Pattern with only one type of wildcard
            ("anything", "???????*", True),
            ("short", "???????*", False),
            
            # Complex realistic patterns
            ("file.txt", "*.txt", True),
            ("document.pdf", "*.txt", False),
            ("config.xml", "config.*", True),
            ("readme.md", "read*", True),
            ("script.py", "*.py", True),
            ("data.csv", "data.?sv", True),
            ("backup.tar.gz", "backup.*", True),
        ]
        
        for s, p, expected in test_cases:
            result = self.solution.isMatch(s, p)
            assert result == expected, f"Failed for s='{s}', p='{p}': expected {expected}, got {result}"


class TestWildcardMatchingComprehensive:
    """Comprehensive testing with systematic approach."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_systematic_question_mark_coverage(self):
        """Systematic testing of ? wildcard in all positions."""
        base_string = "abc"
        patterns_and_expected = [
            ("?bc", True),   # ? at start
            ("a?c", True),   # ? in middle
            ("ab?", True),   # ? at end
            ("??c", True),   # multiple ? at start
            ("a??", True),   # multiple ? at end
            ("???", True),   # all ?
            ("?b?", True),   # ? at start and end
            ("??", False),   # too few ?
            ("????", False), # too many ?
        ]
        
        for pattern, expected in patterns_and_expected:
            result = self.solution.isMatch(base_string, pattern)
            assert result == expected, f"Failed for '{base_string}' vs '{pattern}'"
    
    def test_systematic_asterisk_coverage(self):
        """Systematic testing of * wildcard behavior."""
        test_cases = [
            # * matching empty sequence
            ("abc", "abc*", True),
            ("abc", "*abc", True),
            ("abc", "a*bc", True),
            
            # * matching single character
            ("abc", "ab*", True),
            ("abc", "*bc", True),
            ("abc", "a*c", True),
            
            # * matching multiple characters
            ("abcdef", "abc*", True),
            ("abcdef", "*def", True),
            ("abcdef", "a*f", True),
            
            # * not matching when pattern has extra characters
            ("abc", "abcd*", False),
            ("abc", "*abcd", False),
        ]
        
        for s, p, expected in test_cases:
            result = self.solution.isMatch(s, p)
            assert result == expected, f"Failed for s='{s}', p='{p}'"
    
    def test_dp_table_boundary_conditions(self):
        """Test conditions that stress the DP table boundaries."""
        boundary_cases = [
            # Empty pattern with non-empty string
            ("a", "", False),
            
            # Pattern that starts with *
            ("anything", "*", True),
            ("", "*", True),
            
            # Pattern that ends with specific character
            ("test", "*t", True),
            ("test", "*x", False),
            
            # Single character tests
            ("a", "a", True),
            ("a", "b", False),
            ("a", "?", True),
            ("a", "*", True),
        ]
        
        for s, p, expected in boundary_cases:
            result = self.solution.isMatch(s, p)
            assert result == expected, f"Failed for s='{s}', p='{p}'"
    
    def test_stress_testing(self):
        """Stress testing with various input sizes."""
        # Test with moderately large inputs
        sizes = [10, 50, 100]
        
        for size in sizes:
            # Create string and pattern of given size
            test_string = "a" * size
            test_pattern = "*" + "a" * (size // 2) + "*"
            
            result = self.solution.isMatch(test_string, test_pattern)
            assert result == True, f"Failed for size {size}"
            
            # Test non-matching case
            non_match_pattern = "*" + "b" * (size // 2) + "*"
            result = self.solution.isMatch(test_string, non_match_pattern)
            assert result == False, f"Failed non-match for size {size}"


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v", "--tb=short"])
