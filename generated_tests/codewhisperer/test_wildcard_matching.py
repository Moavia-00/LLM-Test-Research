import pytest
import time
from leetcode_problems.wildcard_matching import Solution


class TestWildcardMatching:
    """Comprehensive test suite for wildcard pattern matching."""
    
    def setup_method(self):
        """Setup test fixture."""
        self.solution = Solution()
    
    # Basic functionality tests
    def test_exact_match(self):
        """Test exact string matches."""
        assert self.solution.isMatch("abc", "abc") == True
        assert self.solution.isMatch("hello", "hello") == True
        assert self.solution.isMatch("", "") == True
    
    def test_no_match(self):
        """Test strings that don't match."""
        assert self.solution.isMatch("abc", "def") == False
        assert self.solution.isMatch("hello", "world") == False
        assert self.solution.isMatch("a", "b") == False
    
    def test_question_mark_wildcard(self):
        """Test '?' wildcard matching single characters."""
        assert self.solution.isMatch("a", "?") == True
        assert self.solution.isMatch("abc", "a?c") == True
        assert self.solution.isMatch("abc", "???") == True
        assert self.solution.isMatch("hello", "h?ll?") == True
    
    def test_question_mark_no_match(self):
        """Test '?' wildcard failing to match."""
        assert self.solution.isMatch("", "?") == False
        assert self.solution.isMatch("ab", "a?c") == False
        assert self.solution.isMatch("abc", "????") == False
    
    def test_asterisk_wildcard_basic(self):
        """Test '*' wildcard basic functionality."""
        assert self.solution.isMatch("", "*") == True
        assert self.solution.isMatch("abc", "*") == True
        assert self.solution.isMatch("anything", "*") == True
        assert self.solution.isMatch("abc", "a*") == True
        assert self.solution.isMatch("abc", "*c") == True
    
    def test_asterisk_wildcard_complex(self):
        """Test '*' wildcard complex patterns."""
        assert self.solution.isMatch("abcdef", "a*f") == True
        assert self.solution.isMatch("abcdef", "a*d*f") == True
        assert self.solution.isMatch("abcdef", "*b*d*") == True
        assert self.solution.isMatch("hello world", "hello*world") == True
    
    # Edge cases and boundary conditions
    def test_empty_string_empty_pattern(self):
        """Test empty string with empty pattern."""
        assert self.solution.isMatch("", "") == True
    
    def test_empty_string_non_empty_pattern(self):
        """Test empty string with non-empty patterns."""
        assert self.solution.isMatch("", "a") == False
        assert self.solution.isMatch("", "?") == False
        assert self.solution.isMatch("", "*") == True
        assert self.solution.isMatch("", "**") == True
        assert self.solution.isMatch("", "***") == True
    
    def test_non_empty_string_empty_pattern(self):
        """Test non-empty string with empty pattern."""
        assert self.solution.isMatch("a", "") == False
        assert self.solution.isMatch("abc", "") == False
        assert self.solution.isMatch("hello", "") == False
    
    def test_single_character_patterns(self):
        """Test single character string and pattern combinations."""
        assert self.solution.isMatch("a", "a") == True
        assert self.solution.isMatch("a", "b") == False
        assert self.solution.isMatch("a", "?") == True
        assert self.solution.isMatch("a", "*") == True
    
    def test_multiple_asterisks(self):
        """Test patterns with multiple asterisks."""
        assert self.solution.isMatch("abc", "**") == True
        assert self.solution.isMatch("abc", "***") == True
        assert self.solution.isMatch("abc", "*a*") == True
        assert self.solution.isMatch("abc", "*b*") == True
        assert self.solution.isMatch("abc", "*c*") == True
        assert self.solution.isMatch("abc", "a**c") == True
    
    def test_asterisk_at_beginning(self):
        """Test patterns starting with asterisk."""
        assert self.solution.isMatch("abc", "*abc") == True
        assert self.solution.isMatch("abc", "*bc") == True
        assert self.solution.isMatch("abc", "*c") == True
        assert self.solution.isMatch("hello", "*llo") == True
        assert self.solution.isMatch("hello", "*o") == True
    
    def test_asterisk_at_end(self):
        """Test patterns ending with asterisk."""
        assert self.solution.isMatch("abc", "abc*") == True
        assert self.solution.isMatch("abc", "ab*") == True
        assert self.solution.isMatch("abc", "a*") == True
        assert self.solution.isMatch("hello", "hell*") == True
        assert self.solution.isMatch("hello", "h*") == True
    
    def test_asterisk_in_middle(self):
        """Test patterns with asterisk in middle."""
        assert self.solution.isMatch("abc", "a*c") == True
        assert self.solution.isMatch("abcd", "a*d") == True
        assert self.solution.isMatch("hello", "h*o") == True
        assert self.solution.isMatch("world", "w*d") == True
    
    def test_mixed_wildcards(self):
        """Test patterns mixing '?' and '*'."""
        assert self.solution.isMatch("abc", "?*") == True
        assert self.solution.isMatch("abc", "*?") == True
        assert self.solution.isMatch("abc", "?*?") == True
        assert self.solution.isMatch("hello", "h?*o") == True
        assert self.solution.isMatch("world", "?*d") == True
        assert self.solution.isMatch("test", "?e*") == True
    
    # Complex pattern tests
    def test_complex_patterns(self):
        """Test complex wildcard patterns."""
        assert self.solution.isMatch("abcdefg", "a*c*g") == True
        assert self.solution.isMatch("abcdefg", "a?c*g") == True
        assert self.solution.isMatch("abcdefg", "*b?d*") == True
        assert self.solution.isMatch("programming", "p*g*m*g") == True
        assert self.solution.isMatch("algorithm", "a*o*m") == True
    
    def test_failing_complex_patterns(self):
        """Test complex patterns that should fail."""
        assert self.solution.isMatch("abc", "a*d") == False
        assert self.solution.isMatch("hello", "h*x") == False
        assert self.solution.isMatch("world", "w*x*d") == False
        assert self.solution.isMatch("test", "t?x*") == False
    
    def test_consecutive_wildcards(self):
        """Test patterns with consecutive wildcards."""
        assert self.solution.isMatch("abc", "??*") == True
        assert self.solution.isMatch("abc", "*??") == True
        assert self.solution.isMatch("abc", "?*?") == True
        assert self.solution.isMatch("hello", "???*") == True
        assert self.solution.isMatch("world", "*???") == True
    
    # Performance tests
    def test_long_string_performance(self):
        """Test performance with long strings."""
        long_string = "a" * 1000
        pattern = "a*"
        
        start_time = time.time()
        result = self.solution.isMatch(long_string, pattern)
        end_time = time.time()
        
        assert result == True
        assert end_time - start_time < 1.0  # Should complete in reasonable time
    
    def test_complex_pattern_performance(self):
        """Test performance with complex patterns."""
        string = "abcdefghijklmnopqrstuvwxyz"
        pattern = "a*c*e*g*i*k*m*o*q*s*u*w*y*z"
        
        start_time = time.time()
        result = self.solution.isMatch(string, pattern)
        end_time = time.time()
        
        assert result == True
        assert end_time - start_time < 1.0
    
    def test_worst_case_performance(self):
        """Test worst-case performance scenario."""
        # Pattern that could cause exponential behavior in naive implementations
        string = "a" * 20 + "b"
        pattern = "*" + "a" * 20 + "b"
        
        start_time = time.time()
        result = self.solution.isMatch(string, pattern)
        end_time = time.time()
        
        assert result == True
        assert end_time - start_time < 1.0
    
    # Specific LeetCode test cases
    def test_leetcode_examples(self):
        """Test known LeetCode examples."""
        # Example 1
        assert self.solution.isMatch("aa", "a") == False
        # Example 2  
        assert self.solution.isMatch("aa", "*") == True
        # Example 3
        assert self.solution.isMatch("cb", "?a") == False
        # Example 4
        assert self.solution.isMatch("adceb", "*a*b*") == True
        # Example 5
        assert self.solution.isMatch("acdcb", "a*c?b") == False
    
    def test_additional_known_cases(self):
        """Test additional known test cases."""
        assert self.solution.isMatch("", "?*") == False
        assert self.solution.isMatch("", "*?") == False
        assert self.solution.isMatch("a", "?*") == True
        assert self.solution.isMatch("ab", "?*") == True
        assert self.solution.isMatch("abc", "a***c") == True
    
    # Boundary value tests
    def test_single_asterisk_patterns(self):
        """Test various single asterisk patterns."""
        test_cases = [
            ("", "*", True),
            ("a", "*", True),
            ("abc", "*", True),
            ("anything", "*", True)
        ]
        for string, pattern, expected in test_cases:
            assert self.solution.isMatch(string, pattern) == expected
    
    def test_single_question_patterns(self):
        """Test various single question mark patterns."""
        test_cases = [
            ("", "?", False),
            ("a", "?", True),
            ("ab", "?", False),
            ("x", "?", True)
        ]
        for string, pattern, expected in test_cases:
            assert self.solution.isMatch(string, pattern) == expected
    
    def test_alternating_patterns(self):
        """Test alternating wildcard patterns."""
        assert self.solution.isMatch("abcd", "?*?*") == True
        assert self.solution.isMatch("abcd", "*?*?") == True
        assert self.solution.isMatch("ab", "?*?*") == True
        assert self.solution.isMatch("a", "?*?*") == False
    
    # Error handling and edge cases
    def test_return_type_validation(self):
        """Test that return type is always boolean."""
        test_cases = [
            ("", ""),
            ("a", "a"),
            ("abc", "*"),
            ("test", "t?st"),
            ("no", "yes")
        ]
        for string, pattern in test_cases:
            result = self.solution.isMatch(string, pattern)
            assert isinstance(result, bool)
            assert result in [True, False]
    
    def test_none_input_handling(self):
        """Test behavior with None inputs."""
        with pytest.raises((TypeError, AttributeError)):
            self.solution.isMatch(None, "pattern")
        
        with pytest.raises((TypeError, AttributeError)):
            self.solution.isMatch("string", None)
        
        with pytest.raises((TypeError, AttributeError)):
            self.solution.isMatch(None, None)
    
    def test_non_string_input_handling(self):
        """Test behavior with non-string inputs."""
        non_string_inputs = [123, [], {}, True]
        for inp in non_string_inputs:
            try:
                result = self.solution.isMatch(inp, "pattern")
                # If it doesn't raise an error, it should return a boolean
                assert isinstance(result, bool)
            except (TypeError, AttributeError, IndexError):
                # This is acceptable behavior
                pass
            
            try:
                result = self.solution.isMatch("string", inp)
                # If it doesn't raise an error, it should return a boolean
                assert isinstance(result, bool)
            except (TypeError, AttributeError, IndexError):
                # This is acceptable behavior
                pass
    
    # Stress tests
    def test_many_asterisks(self):
        """Test patterns with many asterisks."""
        pattern = "*" * 100
        test_strings = ["", "a", "abc", "hello world"]
        
        for string in test_strings:
            result = self.solution.isMatch(string, pattern)
            assert result == True  # Should match anything
    
    def test_many_question_marks(self):
        """Test patterns with many question marks."""
        pattern = "?" * 50
        
        # Should match string of same length
        matching_string = "a" * 50
        assert self.solution.isMatch(matching_string, pattern) == True
        
        # Should not match strings of different length
        assert self.solution.isMatch("a" * 49, pattern) == False
        assert self.solution.isMatch("a" * 51, pattern) == False
    
    def test_large_input_sizes(self):
        """Test with large input sizes."""
        # Large string with simple pattern
        large_string = "abcdef" * 1000
        simple_pattern = "*"
        assert self.solution.isMatch(large_string, simple_pattern) == True
        
        # Large pattern with simple string
        large_pattern = "a*" * 500
        simple_string = "a" * 1000
        result = self.solution.isMatch(simple_string, large_pattern)
        assert isinstance(result, bool)
    
    # Special character combinations
    def test_special_character_sequences(self):
        """Test special sequences of wildcards."""
        test_cases = [
            ("abc", "***", True),
            ("abc", "?**", True),
            ("abc", "**?", True),
            ("abc", "*?*", True),
            ("a", "***", True),
            ("", "***", True)
        ]
        for string, pattern, expected in test_cases:
            assert self.solution.isMatch(string, pattern) == expected
    
    def test_pattern_optimization_cases(self):
        """Test cases that might benefit from pattern optimization."""
        # Multiple consecutive asterisks should behave like single asterisk
        assert self.solution.isMatch("abc", "*") == self.solution.isMatch("abc", "**")
        assert self.solution.isMatch("abc", "*") == self.solution.isMatch("abc", "***")
        assert self.solution.isMatch("test", "t*t") == self.solution.isMatch("test", "t**t")
    
    # Regression tests
    def test_common_failure_cases(self):
        """Test cases that commonly cause failures."""
        test_cases = [
            ("mississippi", "m*iss*iss*pi*", True),
            ("ab", "*?*?*", True),
            ("abcabczzzde", "*abc???de*", True),
            ("", "c*a*", False),
            ("a", "*a", True),
            ("a", "a*", True)
        ]
        for string, pattern, expected in test_cases:
            result = self.solution.isMatch(string, pattern)
            assert result == expected, f"Failed for string='{string}', pattern='{pattern}'"
    
    def test_greedy_vs_non_greedy_matching(self):
        """Test cases that distinguish greedy vs non-greedy matching."""
        # These test the algorithm's handling of asterisk matching
        assert self.solution.isMatch("abcdef", "a*f") == True
        assert self.solution.isMatch("abcdef", "a*e*f") == True
        assert self.solution.isMatch("abcdef", "*d*") == True
        assert self.solution.isMatch("abcdef", "*x*") == False


if __name__ == "__main__":
    pytest.main([__file__, "-v"])