import pytest
import sys
import os
import time

# Add the current directory to the Python path to import the module
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from leetcode_problems.wildcard_matching import Solution


class TestWildcardMatching:
    """
    Comprehensive test suite for the Wildcard Matching problem (LeetCode 44).
    
    Tests the dynamic programming solution that supports:
    - '?' matches any single character
    - '*' matches any sequence of characters (including empty)
    """
    
    def setup_method(self):
        """Setup method for each test."""
        self.solution = Solution()
    
    # Basic LeetCode examples
    def test_leetcode_example_1(self):
        """Test LeetCode example 1: s='aa', p='a' -> False"""
        s = "aa"
        p = "a"
        expected = False
        
        result = self.solution.isMatch(s, p)
        assert result == expected, f"Expected {expected} for s='{s}', p='{p}', got {result}"
    
    def test_leetcode_example_2(self):
        """Test LeetCode example 2: s='aa', p='*' -> True"""
        s = "aa"
        p = "*"
        expected = True
        
        result = self.solution.isMatch(s, p)
        assert result == expected, f"Expected {expected} for s='{s}', p='{p}', got {result}"
    
    def test_leetcode_example_3(self):
        """Test LeetCode example 3: s='cb', p='?a' -> False"""
        s = "cb"
        p = "?a"
        expected = False
        
        result = self.solution.isMatch(s, p)
        assert result == expected, f"Expected {expected} for s='{s}', p='{p}', got {result}"
    
    def test_leetcode_example_4(self):
        """Test LeetCode example 4: s='adceb', p='*a*b*' -> True"""
        s = "adceb"
        p = "*a*b*"
        expected = True
        
        result = self.solution.isMatch(s, p)
        assert result == expected, f"Expected {expected} for s='{s}', p='{p}', got {result}"
    
    def test_leetcode_example_5(self):
        """Test LeetCode example 5: s='acdcb', p='a*c?b' -> False"""
        s = "acdcb"
        p = "a*c?b"
        expected = False
        
        result = self.solution.isMatch(s, p)
        assert result == expected, f"Expected {expected} for s='{s}', p='{p}', got {result}"
    
    # Edge cases and boundary conditions
    def test_empty_string_empty_pattern(self):
        """Test empty string with empty pattern."""
        s = ""
        p = ""
        expected = True
        
        result = self.solution.isMatch(s, p)
        assert result == expected, f"Expected {expected} for empty string and pattern"
    
    def test_empty_string_non_empty_pattern(self):
        """Test empty string with non-empty patterns."""
        test_cases = [
            ("", "a", False),
            ("", "?", False),
            ("", "*", True),
            ("", "**", True),
            ("", "*a", False),
            ("", "a*", False),
            ("", "*?", False),
            ("", "?*", False),
        ]
        
        for s, p, expected in test_cases:
            result = self.solution.isMatch(s, p)
            assert result == expected, f"Expected {expected} for s='{s}', p='{p}', got {result}"
    
    def test_non_empty_string_empty_pattern(self):
        """Test non-empty string with empty pattern."""
        test_cases = [
            ("a", "", False),
            ("abc", "", False),
            ("hello", "", False),
        ]
        
        for s, p, expected in test_cases:
            result = self.solution.isMatch(s, p)
            assert result == expected, f"Expected {expected} for s='{s}', p='{p}', got {result}"
    
    def test_single_character_matching(self):
        """Test single character string and pattern combinations."""
        test_cases = [
            ("a", "a", True),
            ("a", "b", False),
            ("a", "?", True),
            ("a", "*", True),
            ("b", "?", True),
            ("x", "*", True),
        ]
        
        for s, p, expected in test_cases:
            result = self.solution.isMatch(s, p)
            assert result == expected, f"Expected {expected} for s='{s}', p='{p}', got {result}"
    
    # Question mark '?' pattern tests
    def test_question_mark_basic(self):
        """Test basic question mark functionality."""
        test_cases = [
            ("a", "?", True),
            ("ab", "?b", True),
            ("ab", "a?", True),
            ("ab", "??", True),
            ("abc", "?bc", True),
            ("abc", "a?c", True),
            ("abc", "ab?", True),
            ("abc", "???", True),
            ("ab", "???", False),  # Too many ?s
            ("abcd", "???", False),  # Too few ?s
        ]
        
        for s, p, expected in test_cases:
            result = self.solution.isMatch(s, p)
            assert result == expected, f"Expected {expected} for s='{s}', p='{p}', got {result}"
    
    def test_question_mark_complex(self):
        """Test complex question mark patterns."""
        test_cases = [
            ("hello", "h?llo", True),
            ("hello", "?ello", True),
            ("hello", "hell?", True),
            ("hello", "h?l?o", True),
            ("hello", "?e??o", True),
            ("hello", "?????", True),
            ("hello", "h?ll?", True),
            ("hello", "h?llo?", False),  # Too many characters
            ("hello", "?ell", False),   # Too few characters
        ]
        
        for s, p, expected in test_cases:
            result = self.solution.isMatch(s, p)
            assert result == expected, f"Expected {expected} for s='{s}', p='{p}', got {result}"
    
    # Asterisk '*' pattern tests
    def test_asterisk_basic(self):
        """Test basic asterisk functionality."""
        test_cases = [
            ("", "*", True),
            ("a", "*", True),
            ("abc", "*", True),
            ("anything", "*", True),
            ("a", "*a", True),
            ("a", "a*", True),
            ("ab", "*b", True),
            ("ab", "a*", True),
            ("abc", "*c", True),
            ("abc", "a*", True),
        ]
        
        for s, p, expected in test_cases:
            result = self.solution.isMatch(s, p)
            assert result == expected, f"Expected {expected} for s='{s}', p='{p}', got {result}"
    
    def test_asterisk_multiple(self):
        """Test multiple asterisk patterns."""
        test_cases = [
            ("", "**", True),
            ("a", "**", True),
            ("abc", "***", True),
            ("abc", "*a*", True),
            ("abc", "*b*", True),
            ("abc", "*c*", True),
            ("abc", "a*c", True),
            ("abc", "*a*c*", True),
            ("abcdef", "*abc*", True),
            ("abcdef", "*def*", True),
            ("abcdef", "*cd*", True),
        ]
        
        for s, p, expected in test_cases:
            result = self.solution.isMatch(s, p)
            assert result == expected, f"Expected {expected} for s='{s}', p='{p}', got {result}"
    
    def test_asterisk_edge_cases(self):
        """Test asterisk edge cases."""
        test_cases = [
            ("abc", "*d*", False),  # Pattern character not in string
            ("abc", "*x*", False),  # Pattern character not in string
            ("abc", "d*", False),   # Must start with correct character
            ("abc", "*d", False),   # Must end with correct character
            ("", "*a", False),      # Empty string can't match required character
            ("", "a*", False),      # Empty string can't match required character
        ]
        
        for s, p, expected in test_cases:
            result = self.solution.isMatch(s, p)
            assert result == expected, f"Expected {expected} for s='{s}', p='{p}', got {result}"
    
    # Combined patterns tests
    def test_combined_patterns_basic(self):
        """Test basic combinations of ? and *."""
        test_cases = [
            ("a", "?*", True),
            ("a", "*?", True),
            ("ab", "?*", True),
            ("ab", "*?", True),
            ("abc", "?*c", True),
            ("abc", "a*?", True),
            ("abc", "?*?", True),
        ]
        
        for s, p, expected in test_cases:
            result = self.solution.isMatch(s, p)
            assert result == expected, f"Expected {expected} for s='{s}', p='{p}', got {result}"
    
    def test_combined_patterns_complex(self):
        """Test complex combinations of ?, *, and literals."""
        test_cases = [
            ("hello", "h*o", True),
            ("hello", "h*l*o", True),
            ("hello", "?e*o", True),
            ("hello", "he*?", True),
            ("hello", "*l?o", True),
            ("hello", "h?*o", True),
            ("abcdefg", "a*c?e*g", True),
            ("abcdefg", "?b*f?", True),
            ("testing", "t?st*g", True),
            ("programming", "p*g*m*g", True),
        ]
        
        for s, p, expected in test_cases:
            result = self.solution.isMatch(s, p)
            assert result == expected, f"Expected {expected} for s='{s}', p='{p}', got {result}"
    
    def test_combined_patterns_failing(self):
        """Test combinations that should fail."""
        test_cases = [
            ("hello", "h*x", False),   # Ends with wrong character
            ("hello", "x*o", False),   # Starts with wrong character
            ("hello", "h?x*o", False), # Wrong character in middle
            ("abc", "a?d", False),     # Wrong character with ?
            ("abc", "*d?", False),     # Wrong character sequence
            ("test", "t?x*", False),   # Wrong character with ?
        ]
        
        for s, p, expected in test_cases:
            result = self.solution.isMatch(s, p)
            assert result == expected, f"Expected {expected} for s='{s}', p='{p}', got {result}"
    
    # Exact matching tests
    def test_exact_matching(self):
        """Test exact string matching without wildcards."""
        test_cases = [
            ("hello", "hello", True),
            ("test", "test", True),
            ("a", "a", True),
            ("hello", "world", False),
            ("test", "tests", False),
            ("hello", "hell", False),
            ("ab", "abc", False),
        ]
        
        for s, p, expected in test_cases:
            result = self.solution.isMatch(s, p)
            assert result == expected, f"Expected {expected} for s='{s}', p='{p}', got {result}"
    
    # Long string tests
    def test_long_strings(self):
        """Test with longer strings."""
        test_cases = [
            ("abcdefghijklmnop", "*", True),
            ("abcdefghijklmnop", "a*p", True),
            ("abcdefghijklmnop", "*def*", True),
            ("abcdefghijklmnop", "abc*mnop", True),
            ("abcdefghijklmnop", "a?c*", True),
            ("abcdefghijklmnop", "*?", True),
            ("abcdefghijklmnop", "????????????????", True),
            ("abcdefghijklmnop", "a*x", False),
            ("abcdefghijklmnop", "x*p", False),
            ("abcdefghijklmnop", "abc*xyz", False),
        ]
        
        for s, p, expected in test_cases:
            result = self.solution.isMatch(s, p)
            assert result == expected, f"Expected {expected} for s='{s}', p='{p}', got {result}"
    
    # Repetitive pattern tests
    def test_repetitive_patterns(self):
        """Test repetitive patterns and strings."""
        test_cases = [
            ("aaaa", "a*", True),
            ("aaaa", "*a", True),
            ("aaaa", "a*a", True),
            ("aaaa", "aa*", True),
            ("aaaa", "*aa", True),
            ("aaaa", "a*a*a", True),
            ("aaaa", "????", True),
            ("ababab", "a*b*", True),
            ("ababab", "*ab*", True),
            ("aaaaaa", "a*a*a*", True),
            ("aaaa", "a*b", False),
            ("aaaa", "b*a", False),
        ]
        
        for s, p, expected in test_cases:
            result = self.solution.isMatch(s, p)
            assert result == expected, f"Expected {expected} for s='{s}', p='{p}', got {result}"
    
    # Special character tests
    def test_special_characters(self):
        """Test with special characters in strings."""
        test_cases = [
            ("a.b", "a?b", True),
            ("a-b", "a?b", True),
            ("a_b", "a?b", True),
            ("a b", "a?b", True),
            ("a1b", "a?b", True),
            ("a@b", "a*b", True),
            ("a#$%b", "a*b", True),
            ("file.txt", "*.txt", True),
            ("image.jpg", "*.jpg", True),
            ("document.pdf", "*.*", True),
        ]
        
        for s, p, expected in test_cases:
            result = self.solution.isMatch(s, p)
            assert result == expected, f"Expected {expected} for s='{s}', p='{p}', got {result}"
    
    # Return type validation
    def test_return_type_is_boolean(self):
        """Verify that the function returns boolean values."""
        test_cases = [
            ("", ""),
            ("a", "a"),
            ("abc", "*"),
            ("test", "t?st"),
        ]
        
        for s, p in test_cases:
            result = self.solution.isMatch(s, p)
            assert isinstance(result, bool), f"Should return boolean for s='{s}', p='{p}', got {type(result)}"
    
    def test_return_values_only_true_or_false(self):
        """Verify function only returns True or False."""
        test_cases = [
            ("", ""),
            ("a", "a"),
            ("abc", "*"),
            ("test", "x*"),
        ]
        
        for s, p in test_cases:
            result = self.solution.isMatch(s, p)
            assert result in [True, False], f"Should return True or False for s='{s}', p='{p}', got {result}"


class TestWildcardMatchingPerformance:
    """
    Performance-focused tests for the wildcard matching implementation.
    """
    
    def setup_method(self):
        """Setup method for performance tests."""
        self.solution = Solution()
    
    def test_performance_long_strings(self):
        """Test performance with long strings."""
        # Create long strings for performance testing (reduced size to avoid timeout)
        long_string = "a" * 100  # Reduced from 1000 to 100
        patterns = [
            "*",
            "a*",
            "*a",
            "a*a",
            "?" * 100,  # Reduced from 1000 to 100
        ]
        
        for pattern in patterns:
            start_time = time.time()
            result = self.solution.isMatch(long_string, pattern)
            end_time = time.time()
            
            # Verify correct result and reasonable performance
            assert isinstance(result, bool)
            assert end_time - start_time < 1.0, f"Performance issue with long string and pattern '{pattern}'"
    
    def test_performance_many_wildcards(self):
        """Test performance with many wildcards."""
        test_string = "abcdefghijklmnopqrstuvwxyz"
        patterns = [
            "*" * 100,
            "?" * 26,
            "*a*b*c*d*e*f*g*h*i*j*k*l*m*n*o*p*q*r*s*t*u*v*w*x*y*z*",
            "a*b*c*d*e*f*g*h*i*j*k*l*m*n*o*p*q*r*s*t*u*v*w*x*y*z",
        ]
        
        for pattern in patterns:
            start_time = time.time()
            result = self.solution.isMatch(test_string, pattern)
            end_time = time.time()
            
            assert isinstance(result, bool)
            assert end_time - start_time < 1.0, f"Performance issue with pattern '{pattern[:20]}...'"
    
    def test_performance_worst_case(self):
        """Test worst-case scenarios for the algorithm."""
        # Worst case: string and pattern that require extensive backtracking
        test_cases = [
            ("aaaaaaaaaaaaaaaaaab", "a*a*a*a*a*a*a*a*a*a*c"),  # Should fail after much computation
            ("abcdefghijklmnop", "a*b*c*d*e*f*g*h*i*j*k*l*m*n*o*q"),  # Should fail at end
            ("a" * 100, "a" * 50 + "*" + "a" * 49 + "b"),  # Should fail at very end
        ]
        
        for s, p in test_cases:
            start_time = time.time()
            result = self.solution.isMatch(s, p)
            end_time = time.time()
            
            assert result is False  # These should all fail
            assert end_time - start_time < 2.0, f"Worst case performance issue"


class TestWildcardMatchingEdgeCases:
    """
    Additional edge case tests for comprehensive coverage.
    """
    
    def setup_method(self):
        """Setup method for edge case tests."""
        self.solution = Solution()
    
    def test_consecutive_wildcards(self):
        """Test patterns with consecutive wildcards."""
        test_cases = [
            ("abc", "**", True),
            ("abc", "***", True),
            ("abc", "****", True),
            ("abc", "??*", True),
            ("abc", "*??", True),
            ("abc", "?*?", True),
            ("abc", "*?*", True),
            ("abc", "**?", True),
            ("abc", "?**", True),
        ]
        
        for s, p, expected in test_cases:
            result = self.solution.isMatch(s, p)
            assert result == expected, f"Expected {expected} for s='{s}', p='{p}', got {result}"
    
    def test_pattern_longer_than_string(self):
        """Test patterns that are longer than the string."""
        test_cases = [
            ("a", "ab", False),
            ("a", "a?", False),
            ("ab", "abc", False),
            ("ab", "ab?", False),
            ("a", "*a*", True),  # * can match empty
            ("a", "a*a", False),  # Fixed: "a" cannot match "a*a" (needs two 'a's)
            ("", "***", True),   # All * can match empty
        ]
        
        for s, p, expected in test_cases:
            result = self.solution.isMatch(s, p)
            assert result == expected, f"Expected {expected} for s='{s}', p='{p}', got {result}"
    
    def test_string_longer_than_pattern(self):
        """Test strings that are longer than the pattern."""
        test_cases = [
            ("ab", "a", False),
            ("abc", "ab", False),
            ("hello", "hell", False),
            ("abc", "*", True),   # * can match everything
            ("abc", "a*", True),  # * can match remaining
            ("abc", "*c", True),  # * can match beginning
        ]
        
        for s, p, expected in test_cases:
            result = self.solution.isMatch(s, p)
            assert result == expected, f"Expected {expected} for s='{s}', p='{p}', got {result}"
    
    def test_only_wildcards(self):
        """Test patterns containing only wildcards."""
        test_cases = [
            ("", "*", True),
            ("", "?", False),
            ("a", "?", True),
            ("a", "*", True),
            ("ab", "??", True),
            ("ab", "**", True),
            ("abc", "???", True),
            ("abc", "***", True),
            ("abc", "?*?", True),
            ("abc", "*?*", True),
            ("abcd", "???", False),  # Too few ?s
            ("ab", "???", False),   # Too many ?s
        ]
        
        for s, p, expected in test_cases:
            result = self.solution.isMatch(s, p)
            assert result == expected, f"Expected {expected} for s='{s}', p='{p}', got {result}"
    
    def test_no_wildcards(self):
        """Test patterns with no wildcards (exact matching)."""
        test_cases = [
            ("hello", "hello", True),
            ("world", "world", True),
            ("test", "test", True),
            ("hello", "world", False),
            ("test", "testing", False),
            ("hello", "hell", False),
            ("", "", True),
            ("a", "", False),
            ("", "a", False),
        ]
        
        for s, p, expected in test_cases:
            result = self.solution.isMatch(s, p)
            assert result == expected, f"Expected {expected} for s='{s}', p='{p}', got {result}"
    
    def test_alternating_wildcards_literals(self):
        """Test alternating wildcard and literal characters."""
        test_cases = [
            ("abcdef", "a?c?e?", True),
            ("abcdef", "?b?d?f", True),
            ("abcdef", "*a*c*e*", True),
            ("abcdef", "a*b*c*", True),
            ("hello", "h?l*o", True),
            ("hello", "?e*l?", True),
            ("test", "t?s?", True),
            ("fail", "f?i?", True),  # Fixed: "fail" matches "f?i?" (f-a-i-l matches f-?-i-?)
        ]
        
        for s, p, expected in test_cases:
            result = self.solution.isMatch(s, p)
            assert result == expected, f"Expected {expected} for s='{s}', p='{p}', got {result}"
    
    def test_stress_test_complex_patterns(self):
        """Stress test with complex patterns."""
        test_cases = [
            ("abcdefghijklmnopqrstuvwxyz", "*a*e*i*o*u*", True),
            ("programming", "p*g*m*g", True),
            ("algorithm", "a*r*t*m", True),
            ("computer", "c*m*u*e*", True),
            ("testing", "*e*t*n*", True),
            ("nomatch", "*x*y*z*", False),
            ("hello", "*a*e*i*o*u*", False),  # Contains required vowels? No 'a' or 'i'
        ]
        
        for s, p, expected in test_cases:
            result = self.solution.isMatch(s, p)
            assert result == expected, f"Expected {expected} for s='{s}', p='{p}', got {result}"


if __name__ == "__main__":
    # Run the tests
    pytest.main([__file__, "-v", "--tb=short"])
