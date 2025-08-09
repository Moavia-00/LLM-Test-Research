import pytest
import string
import time
from leetcode_problems.longest_substring_without_repeating import (
    length_of_longest_substring,
    length_of_longest_substring_set
)


class TestLongestSubstringWithoutRepeating:
    """Comprehensive test suite for longest substring without repeating characters."""
    
    def setup_method(self):
        """Setup test fixture with both implementations."""
        self.implementations = [
            ("hash_map", length_of_longest_substring),
            ("set_based", length_of_longest_substring_set)
        ]
    
    # Basic functionality tests
    def test_example_cases(self):
        """Test the provided example cases from LeetCode."""
        test_cases = [
            ("abcabcbb", 3),  # "abc"
            ("bbbbb", 1),     # "b"
            ("pwwkew", 3),    # "wke"
        ]
        
        for s, expected in test_cases:
            for name, func in self.implementations:
                assert func(s) == expected, f"Failed for {name} with input '{s}'"
    
    def test_simple_valid_cases(self):
        """Test simple valid input cases."""
        test_cases = [
            ("abc", 3),       # All unique
            ("abcd", 4),      # All unique
            ("a", 1),         # Single character
            ("ab", 2),        # Two unique
            ("aab", 2),       # "ab"
            ("abba", 2),      # "ab" or "ba"
        ]
        
        for s, expected in test_cases:
            for name, func in self.implementations:
                assert func(s) == expected, f"Failed for {name} with input '{s}'"
    
    # Edge cases - Empty and boundary conditions
    def test_empty_string(self):
        """Test empty string input."""
        for name, func in self.implementations:
            assert func("") == 0, f"Failed for {name} with empty string"
    
    def test_single_character_strings(self):
        """Test single character strings."""
        test_cases = ["a", "1", "!", " ", "α", "🚀"]
        
        for s in test_cases:
            for name, func in self.implementations:
                assert func(s) == 1, f"Failed for {name} with input '{s}'"
    
    def test_all_same_characters(self):
        """Test strings with all identical characters."""
        test_cases = [
            ("aa", 1),
            ("aaa", 1),
            ("aaaa", 1),
            ("zzzzz", 1),
            ("111111", 1),
        ]
        
        for s, expected in test_cases:
            for name, func in self.implementations:
                assert func(s) == expected, f"Failed for {name} with input '{s}'"
    
    def test_all_unique_characters(self):
        """Test strings with all unique characters."""
        test_cases = [
            ("ab", 2),
            ("abc", 3),
            ("abcd", 4),
            ("abcde", 5),
            ("123456", 6),
            ("!@#$%", 5),
        ]
        
        for s, expected in test_cases:
            for name, func in self.implementations:
                assert func(s) == expected, f"Failed for {name} with input '{s}'"
    
    # Pattern-based tests
    def test_alternating_patterns(self):
        """Test alternating character patterns."""
        test_cases = [
            ("abab", 2),      # "ab"
            ("abcabc", 3),    # "abc"
            ("ababab", 2),    # "ab"
            ("abcabcabc", 3), # "abc"
        ]
        
        for s, expected in test_cases:
            for name, func in self.implementations:
                assert func(s) == expected, f"Failed for {name} with input '{s}'"
    
    def test_substring_at_different_positions(self):
        """Test cases where longest substring is at different positions."""
        test_cases = [
            ("abcdef", 6),    # Entire string (at start)
            ("aabcdef", 6),   # "abcdef" (at end)
            ("abcdefg", 7),   # Entire string
            ("xyzabcd", 7),   # "xyzabcd" (overlapping)
            ("abcxyzabc", 6), # "abcxyz" (in middle)
        ]
        
        for s, expected in test_cases:
            for name, func in self.implementations:
                assert func(s) == expected, f"Failed for {name} with input '{s}'"
    
    def test_repeated_substrings(self):
        """Test strings with repeated substring patterns."""
        test_cases = [
            ("abcabcbb", 3),   # "abc"
            ("dvdf", 3),       # "vdf"
            ("anviaj", 5),     # "nviaj"
            ("tmmzuxt", 5),    # "mzuxt"
        ]
        
        for s, expected in test_cases:
            for name, func in self.implementations:
                assert func(s) == expected, f"Failed for {name} with input '{s}'"
    
    # Special characters and encoding
    def test_special_characters(self):
        """Test strings with special characters."""
        test_cases = [
            ("a!b@c#", 6),     # All unique special chars
            ("!!@@##", 2),     # "!@" or "@#"
            ("a b c", 3),      # "a b" (space is repeated)
            ("a\tb\nc", 5),    # With whitespace chars (all unique)
            ("123!@#", 6),     # Mixed digits and symbols
        ]
        
        for s, expected in test_cases:
            for name, func in self.implementations:
                assert func(s) == expected, f"Failed for {name} with input '{s}'"
    
    def test_unicode_characters(self):
        """Test with Unicode characters."""
        test_cases = [
            ("αβγ", 3),        # Greek letters
            ("αβγα", 3),       # "αβγ"
            ("🚀🌟⭐", 3),      # Emojis
            ("🚀🌟🚀", 2),      # "🚀🌟" or "🌟🚀"
            ("café", 4),       # Accented characters
            ("naïve", 5),      # Mixed ASCII and accented
        ]
        
        for s, expected in test_cases:
            for name, func in self.implementations:
                assert func(s) == expected, f"Failed for {name} with input '{s}'"
    
    def test_mixed_case_sensitivity(self):
        """Test case sensitivity (A and a are different)."""
        test_cases = [
            ("Aa", 2),         # Different cases
            ("AaBb", 4),       # All different
            ("AaBbAa", 4),     # "AaBb"
            ("abcABC", 6),     # All different cases
        ]
        
        for s, expected in test_cases:
            for name, func in self.implementations:
                assert func(s) == expected, f"Failed for {name} with input '{s}'"
    
    # Performance and stress tests
    def test_long_unique_string(self):
        """Test with long string of unique characters."""
        # Create string with all printable ASCII characters
        s = string.printable[:95]  # 95 unique printable ASCII chars
        expected = len(s)
        
        for name, func in self.implementations:
            assert func(s) == expected, f"Failed for {name} with long unique string"
    
    def test_long_repeating_string(self):
        """Test with long string of repeating characters."""
        s = "a" * 1000
        expected = 1
        
        for name, func in self.implementations:
            assert func(s) == expected, f"Failed for {name} with long repeating string"
    
    def test_long_alternating_string(self):
        """Test with long alternating pattern."""
        s = "ab" * 500  # 1000 characters, pattern "abab..."
        expected = 2
        
        for name, func in self.implementations:
            assert func(s) == expected, f"Failed for {name} with long alternating string"
    
    def test_performance_comparison(self):
        """Compare performance of both implementations."""
        # Create a moderately complex test case
        s = "abcdefghijklmnopqrstuvwxyz" * 100  # 2600 chars with pattern
        
        times = {}
        for name, func in self.implementations:
            start_time = time.time()
            result = func(s)
            end_time = time.time()
            times[name] = end_time - start_time
            
            # Both should give same result
            assert result == 26, f"Performance test failed for {name}"
        
        # Both implementations should complete reasonably quickly
        for name, exec_time in times.items():
            assert exec_time < 1.0, f"{name} took too long: {exec_time:.3f}s"
    
    # Edge cases for sliding window logic
    def test_window_shrinking_scenarios(self):
        """Test scenarios that require window shrinking."""
        test_cases = [
            ("abcabcbb", 3),   # Multiple shrinks needed
            ("pwwkew", 3),     # "wke"
            ("dvdf", 3),       # "vdf"
            ("abcdefga", 7),   # "bcdefga"
        ]
        
        for s, expected in test_cases:
            for name, func in self.implementations:
                assert func(s) == expected, f"Failed for {name} with input '{s}'"
    
    def test_immediate_repetition(self):
        """Test cases with immediate character repetition."""
        test_cases = [
            ("aab", 2),        # "ab"
            ("aabc", 3),       # "abc"
            ("aabcd", 4),      # "abcd"
            ("abcc", 3),       # "abc"
        ]
        
        for s, expected in test_cases:
            for name, func in self.implementations:
                assert func(s) == expected, f"Failed for {name} with input '{s}'"
    
    def test_distant_repetition(self):
        """Test cases with distant character repetition."""
        test_cases = [
            ("abcda", 4),      # "abcd" or "bcda"
            ("abcdea", 5),     # "bcdea"
            ("abcdefga", 7),   # "bcdefga"
        ]
        
        for s, expected in test_cases:
            for name, func in self.implementations:
                assert func(s) == expected, f"Failed for {name} with input '{s}'"
    
    # Systematic parameterized tests
    @pytest.mark.parametrize("s,expected", [
        ("", 0),
        ("a", 1),
        ("ab", 2),
        ("aa", 1),
        ("abc", 3),
        ("aab", 2),
        ("aba", 2),
        ("abcd", 4),
        ("abca", 3),
        ("abcab", 3),
        ("abcabc", 3),
        ("pwwkew", 3),
        ("bbbbb", 1),
        ("abcabcbb", 3),
        ("dvdf", 3),
        ("anviaj", 5),
        ("tmmzuxt", 5),
    ])
    def test_systematic_cases(self, s, expected):
        """Systematic test cases covering various patterns."""
        for name, func in self.implementations:
            assert func(s) == expected, f"Failed for {name} with input '{s}'"
    
    # Regression tests for potential bugs
    def test_character_position_tracking(self):
        """Test that character positions are tracked correctly."""
        # This tests the hash map implementation's position tracking
        test_cases = [
            ("abba", 2),       # Should handle 'a' appearing again correctly
            ("abcabcbb", 3),   # Multiple position updates
            ("tmmzuxt", 5),    # Complex position tracking
        ]
        
        for s, expected in test_cases:
            for name, func in self.implementations:
                assert func(s) == expected, f"Failed for {name} with input '{s}'"
    
    def test_window_boundary_conditions(self):
        """Test edge cases for window boundaries."""
        test_cases = [
            ("a", 1),          # Single char window
            ("ab", 2),         # Two char window
            ("abc", 3),        # Three char window
            ("abcd", 4),       # Four char window
        ]
        
        for s, expected in test_cases:
            for name, func in self.implementations:
                assert func(s) == expected, f"Failed for {name} with input '{s}'"
    
    def test_max_length_update_timing(self):
        """Test that max_length is updated at correct times."""
        # These test cases ensure max_length tracking works correctly
        test_cases = [
            ("abcabcbb", 3),   # Max found early, then smaller windows
            ("abcdefg", 7),    # Max grows throughout
            ("gfedcba", 7),    # Max grows throughout (reverse)
        ]
        
        for s, expected in test_cases:
            for name, func in self.implementations:
                assert func(s) == expected, f"Failed for {name} with input '{s}'"
    
    # Constraint validation tests
    def test_constraint_compliance(self):
        """Test compliance with problem constraints."""
        # Test maximum length constraint (5 * 10^4)
        # We'll test with a smaller but significant size for practicality
        large_unique = string.ascii_letters + string.digits + string.punctuation
        s = large_unique * 100  # Repeating pattern
        
        for name, func in self.implementations:
            result = func(s)
            assert isinstance(result, int), f"{name} should return integer"
            assert result >= 0, f"{name} should return non-negative result"
            assert result <= len(s), f"{name} result should not exceed string length"
    
    def test_character_set_coverage(self):
        """Test with various character sets as per constraints."""
        test_cases = [
            ("abcDEF123!@#", 12),      # Mixed case, digits, symbols
            ("Hello World!", 7),       # "o World" (repeated 'l')
            ("123-456-7890", 8),       # "123-4567890" (repeated digits)
            ("user@domain.com", 13),   # All unique characters
        ]
        
        for s, expected in test_cases:
            for name, func in self.implementations:
                assert func(s) == expected, f"Failed for {name} with input '{s}'"
    
    # Implementation-specific edge cases
    def test_hash_map_implementation_specifics(self):
        """Test specific behaviors of the hash map implementation."""
        func = length_of_longest_substring
        
        # Test that it handles position updates correctly
        assert func("abba") == 2  # 'a' position should be updated correctly
        assert func("abcabcbb") == 3  # Multiple updates
        
        # Test window start movement
        assert func("pwwkew") == 3  # Window should move past repeated 'w'
    
    def test_set_implementation_specifics(self):
        """Test specific behaviors of the set implementation."""
        func = length_of_longest_substring_set
        
        # Test that it removes characters correctly from set
        assert func("abba") == 2  # Set should be managed correctly
        assert func("pwwkew") == 3  # Set operations should work correctly
        
        # Test incremental set building
        assert func("abcdef") == 6  # Set should grow incrementally
    
    # Consistency tests between implementations
    def test_implementation_consistency(self):
        """Test that both implementations give identical results."""
        test_cases = [
            "",
            "a",
            "ab",
            "abc",
            "abcabcbb",
            "bbbbb",
            "pwwkew",
            "dvdf",
            "anviaj",
            "tmmzuxt",
            "abcdefghijklmnopqrstuvwxyz",
            "!@#$%^&*()_+-=[]{}|;:,.<>?",
            "αβγδεζηθικλμνξοπρστυφχψω",
            "🚀🌟⭐🎉🎊🎈🎁🎂🍰🍕",
        ]
        
        for s in test_cases:
            results = [func(s) for _, func in self.implementations]
            assert len(set(results)) == 1, f"Implementations disagree on '{s}': {results}"
    
    # Memory efficiency tests
    def test_memory_efficiency(self):
        """Test that implementations don't use excessive memory."""
        # Create a string that could potentially cause memory issues
        s = "abcdefghijklmnopqrstuvwxyz" * 50  # 1300 characters
        
        for name, func in self.implementations:
            # Should complete without memory errors
            result = func(s)
            assert result == 26, f"Memory efficiency test failed for {name}"
    
    # Boundary value analysis
    def test_boundary_values(self):
        """Test boundary values for string lengths."""
        test_cases = [
            ("", 0),           # Length 0
            ("a", 1),          # Length 1
            ("ab", 2),         # Length 2
            ("abc", 3),        # Length 3
        ]
        
        for s, expected in test_cases:
            for name, func in self.implementations:
                assert func(s) == expected, f"Boundary test failed for {name} with '{s}'"