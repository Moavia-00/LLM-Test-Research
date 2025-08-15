import pytest
import time
import string
import random
from leetcode_problems.longest_substring_without_repeating import length_of_longest_substring, length_of_longest_substring_set


class TestLongestSubstringWithoutRepeating:
    """Comprehensive test suite for the Longest Substring Without Repeating Characters problem (LeetCode 3)."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        # Test both implementations
        self.functions = [
            length_of_longest_substring,
            length_of_longest_substring_set
        ]
    
    def run_test_cases(self, test_cases, test_name):
        """Helper method to run test cases against both implementations."""
        for func in self.functions:
            for i, (input_str, expected) in enumerate(test_cases):
                result = func(input_str)
                assert result == expected, f"{test_name} - {func.__name__} - Case {i+1}: input='{input_str}', expected={expected}, got={result}"
    
    # Test basic edge cases
    def test_empty_string(self):
        """Test with empty string."""
        test_cases = [("", 0)]
        self.run_test_cases(test_cases, "Empty string")
    
    def test_single_character(self):
        """Test with single character strings."""
        test_cases = [
            ("a", 1),
            ("z", 1),
            ("1", 1),
            ("@", 1),
            (" ", 1)
        ]
        self.run_test_cases(test_cases, "Single character")
    
    def test_two_characters(self):
        """Test with two character strings."""
        test_cases = [
            ("ab", 2),      # No repeats
            ("aa", 1),      # Repeating
            ("ba", 2),      # No repeats, reverse
            ("12", 2),      # Digits
            ("!@", 2),      # Symbols
        ]
        self.run_test_cases(test_cases, "Two characters")
    
    def test_all_same_characters(self):
        """Test strings with all identical characters."""
        test_cases = [
            ("aa", 1),
            ("aaa", 1),
            ("aaaa", 1),
            ("bbbbb", 1),
            ("11111", 1),
            ("     ", 1),   # All spaces
        ]
        self.run_test_cases(test_cases, "All same characters")
    
    # Test LeetCode examples
    def test_leetcode_examples(self):
        """Test the provided LeetCode examples."""
        test_cases = [
            ("abcabcbb", 3),  # "abc"
            ("bbbbb", 1),     # "b"
            ("pwwkew", 3),    # "wke"
        ]
        self.run_test_cases(test_cases, "LeetCode examples")
    
    def test_no_repeating_characters(self):
        """Test strings with no repeating characters."""
        test_cases = [
            ("abc", 3),
            ("abcdef", 6),
            ("abcdefg", 7),
            ("123456", 6),
            ("!@#$%", 5),
            ("abcdefghijklmnopqrstuvwxyz", 26),  # All lowercase letters
        ]
        self.run_test_cases(test_cases, "No repeating characters")
    
    def test_repeating_patterns(self):
        """Test various repeating patterns."""
        test_cases = [
            ("abab", 2),      # "ab"
            ("abcabc", 3),    # "abc"
            ("ababab", 2),    # "ab"
            ("abcabcabc", 3), # "abc"
            ("123123", 3),    # "123"
        ]
        self.run_test_cases(test_cases, "Repeating patterns")
    
    def test_substring_at_beginning(self):
        """Test when longest substring is at the beginning."""
        test_cases = [
            ("abcdef", 6),     # Entire string
            ("abcaaa", 3),     # "abc" at beginning
            ("abcdefaaa", 6),  # "abcdef" at beginning
            ("12345aaa", 6),   # "12345a" at beginning
        ]
        self.run_test_cases(test_cases, "Substring at beginning")
    
    def test_substring_at_end(self):
        """Test when longest substring is at the end."""
        test_cases = [
            ("aaabcd", 4),     # "abcd" at end
            ("bbbcdef", 5),    # "bcdef" at end
            ("aabcdef", 6),    # "abcdef" at end
            ("111234", 4),     # "1234" at end
        ]
        self.run_test_cases(test_cases, "Substring at end")
    
    def test_substring_in_middle(self):
        """Test when longest substring is in the middle."""
        test_cases = [
            ("aabcdee", 5),    # "abcde" in middle
            ("bbabcdef", 6),   # "abcdef" in middle
            ("xyzabcxyz", 6),  # "xyzabc" or "abcxyz"
            ("aabcdefgg", 7),  # "abcdefg" in middle
        ]
        self.run_test_cases(test_cases, "Substring in middle")
    
    def test_multiple_equal_substrings(self):
        """Test when multiple substrings have the same maximum length."""
        test_cases = [
            ("abcabc", 3),     # Two "abc" substrings
            ("abcdefabcdef", 6), # Two "abcdef" substrings
            ("abcdabcd", 4),   # Two "abcd" substrings
            ("xyzxyz", 3),     # Two "xyz" substrings
        ]
        self.run_test_cases(test_cases, "Multiple equal substrings")
    
    # Test with different character types
    def test_digits_only(self):
        """Test strings containing only digits."""
        test_cases = [
            ("123", 3),
            ("1234567890", 10),
            ("112233", 2),
            ("1122334455", 2),
            ("1234512345", 5),
        ]
        self.run_test_cases(test_cases, "Digits only")
    
    def test_letters_and_digits(self):
        """Test strings with mixed letters and digits."""
        test_cases = [
            ("a1b2c3", 6),
            ("abc123", 6),
            ("a1a1", 2),      # "a1"
            ("ab12ab12", 4),  # "ab12"
            ("xyz789xyz", 6), # "xyz789"
        ]
        self.run_test_cases(test_cases, "Letters and digits")
    
    def test_special_characters(self):
        """Test strings with special characters."""
        test_cases = [
            ("!@#$%", 5),
            ("a!b@c#", 6),
            ("!!@@##", 2),     # "!@" or "@#"
            ("abc!@#abc", 6),  # "abc!@#"
            ("a!a@a#", 3),     # "!a@" or "a@a#"
        ]
        self.run_test_cases(test_cases, "Special characters")
    
    def test_spaces_and_characters(self):
        """Test strings with spaces."""
        test_cases = [
            ("a b c", 3),      # " b " or "a b" or "b c"
            ("  a  ", 2),      # " a"
            ("abc def", 7),    # "abc def"
            ("a b a b", 3),    # "a b" or " ba"
            ("   ", 1),        # Single space
        ]
        self.run_test_cases(test_cases, "Spaces and characters")
    
    def test_unicode_characters(self):
        """Test strings with unicode characters."""
        test_cases = [
            ("αβγ", 3),
            ("αβγαβγ", 3),
            ("你好世界", 4),
            ("🚀🌟⭐", 3),
            ("αα", 1),
        ]
        self.run_test_cases(test_cases, "Unicode characters")
    
    # Test edge cases and boundary conditions
    def test_alternating_characters(self):
        """Test alternating character patterns."""
        test_cases = [
            ("abababab", 2),   # "ab"
            ("xyxyxyxy", 2),   # "xy"
            ("121212", 2),     # "12"
            ("abcabcabc", 3),  # "abc"
        ]
        self.run_test_cases(test_cases, "Alternating characters")
    
    def test_increasing_sequences(self):
        """Test increasing character sequences."""
        test_cases = [
            ("abcdefg", 7),
            ("123456789", 9),
            ("abcdefghijklmnopqrstuvwxyz", 26),
        ]
        self.run_test_cases(test_cases, "Increasing sequences")
    
    def test_decreasing_sequences(self):
        """Test decreasing character sequences."""
        test_cases = [
            ("zyxwvu", 6),
            ("987654321", 9),
            ("fedcba", 6),
        ]
        self.run_test_cases(test_cases, "Decreasing sequences")
    
    def test_complex_patterns(self):
        """Test complex character patterns."""
        test_cases = [
            ("abccba", 3),      # "abc"
            ("abcdefedcba", 6), # "abcdef"
            ("abcdeffedcba", 6), # "abcdef"
            ("aabbccddee", 2),  # Any two consecutive different chars
            ("abcabcabcabc", 3), # "abc"
        ]
        self.run_test_cases(test_cases, "Complex patterns")
    
    # Test performance considerations
    def test_medium_length_strings(self):
        """Test performance with medium length strings."""
        # No repeats
        test_string = "abcdefghijklmnopqrstuvwxyz" * 10  # 260 chars
        expected = 26  # All letters are unique within 26-char window
        
        for func in self.functions:
            start_time = time.time()
            result = func(test_string)
            end_time = time.time()
            
            execution_time = end_time - start_time
            assert result == expected, f"Medium string - {func.__name__}: expected {expected}, got {result}"
            assert execution_time < 0.1, f"Should be fast for medium strings - {func.__name__}: {execution_time:.3f}s"
    
    def test_long_string_no_repeats(self):
        """Test performance with long string without repeats."""
        # Create a long string with unique characters
        test_string = "".join(chr(i) for i in range(32, 127))  # 95 printable ASCII chars
        expected = 95
        
        for func in self.functions:
            start_time = time.time()
            result = func(test_string)
            end_time = time.time()
            
            execution_time = end_time - start_time
            assert result == expected, f"Long no repeats - {func.__name__}: expected {expected}, got {result}"
            assert execution_time < 0.1, f"Should be fast for long strings - {func.__name__}: {execution_time:.3f}s"
    
    def test_long_string_all_same(self):
        """Test performance with long string of same character."""
        test_string = "a" * 1000
        expected = 1
        
        for func in self.functions:
            start_time = time.time()
            result = func(test_string)
            end_time = time.time()
            
            execution_time = end_time - start_time
            assert result == expected, f"Long same chars - {func.__name__}: expected {expected}, got {result}"
            assert execution_time < 0.1, f"Should be fast for same chars - {func.__name__}: {execution_time:.3f}s"
    
    def test_worst_case_scenario(self):
        """Test worst-case sliding window scenario."""
        # Pattern that causes maximum window adjustments
        test_string = "abcdefghijklmnopqrstuvwxyza" * 20  # 540 chars
        expected = 26  # 26 unique letters
        
        for func in self.functions:
            start_time = time.time()
            result = func(test_string)
            end_time = time.time()
            
            execution_time = end_time - start_time
            assert result == expected, f"Worst case - {func.__name__}: expected {expected}, got {result}"
            assert execution_time < 0.5, f"Should handle worst case efficiently - {func.__name__}: {execution_time:.3f}s"
    
    # Test return type and bounds validation
    def test_return_type_is_integer(self):
        """Test that functions return integer type."""
        test_cases = ["", "a", "ab", "abc", "abcdef"]
        
        for func in self.functions:
            for test_input in test_cases:
                result = func(test_input)
                assert isinstance(result, int), f"Should return integer type - {func.__name__} with '{test_input}', got {type(result)}"
    
    def test_return_value_non_negative(self):
        """Test that functions return non-negative values."""
        test_cases = ["", "a", "ab", "abc", "aaa", "abcdef"]
        
        for func in self.functions:
            for test_input in test_cases:
                result = func(test_input)
                assert result >= 0, f"Should return non-negative value - {func.__name__} with '{test_input}', got {result}"
    
    def test_return_value_bounds(self):
        """Test that return value is within expected bounds."""
        test_cases = [
            ("", 0, 0),        # Empty string
            ("a", 1, 1),       # Single char
            ("abc", 1, 3),     # No repeats
            ("aaa", 1, 1),     # All same
            ("abcdef", 1, 6),  # No repeats
        ]
        
        for func in self.functions:
            for test_input, min_expected, max_expected in test_cases:
                result = func(test_input)
                assert min_expected <= result <= max_expected, f"Result out of bounds - {func.__name__} with '{test_input}': expected [{min_expected}, {max_expected}], got {result}"
                assert result <= len(test_input), f"Result should not exceed input length - {func.__name__} with '{test_input}': length={len(test_input)}, got {result}"
    
    # Test algorithm correctness validation
    def test_algorithm_correctness_validation(self):
        """Test algorithm correctness with manual validation."""
        test_cases = [
            # (input, expected, explanation)
            ("abcabcbb", 3, "Should find 'abc' with length 3"),
            ("bbbbb", 1, "Should find 'b' with length 1"),
            ("pwwkew", 3, "Should find 'wke' with length 3"),
            ("dvdf", 3, "Should find 'vdf' with length 3"),
            ("anviaj", 5, "Should find 'nviaj' with length 5"),
            ("abba", 2, "Should find 'ab' or 'ba' with length 2"),
        ]
        
        for func in self.functions:
            for test_input, expected, explanation in test_cases:
                result = func(test_input)
                assert result == expected, f"{explanation} - {func.__name__}: got {result}, expected {expected}"
    
    def test_substring_validation_brute_force(self):
        """Validate algorithm results against brute force for small inputs."""
        def brute_force_solution(s):
            """Brute force solution for validation."""
            max_len = 0
            for i in range(len(s)):
                seen = set()
                for j in range(i, len(s)):
                    if s[j] in seen:
                        break
                    seen.add(s[j])
                    max_len = max(max_len, j - i + 1)
            return max_len
        
        test_cases = [
            "",
            "a",
            "ab",
            "abc",
            "aab",
            "abca",
            "abcabc",
            "pwwkew",
            "dvdf",
            "abcabcbb",
        ]
        
        for func in self.functions:
            for test_input in test_cases:
                result = func(test_input)
                expected = brute_force_solution(test_input)
                assert result == expected, f"Brute force validation failed - {func.__name__} with '{test_input}': expected {expected}, got {result}"
    
    # Test both implementations return same results
    def test_implementation_consistency(self):
        """Test that both implementations return identical results."""
        test_cases = [
            "",
            "a",
            "ab",
            "aa",
            "abc",
            "abcabc",
            "abcabcbb",
            "bbbbb",
            "pwwkew",
            "dvdf",
            "anviaj",
            "abcdefghijklmnopqrstuvwxyz",
            "1234567890",
            "!@#$%^&*()",
            "aabbccddee",
            "abcdeffedcba",
        ]
        
        for test_input in test_cases:
            results = [func(test_input) for func in self.functions]
            assert len(set(results)) == 1, f"Implementations disagree on '{test_input}': {dict(zip([f.__name__ for f in self.functions], results))}"
    
    # Test specific algorithm edge cases
    def test_sliding_window_edge_cases(self):
        """Test specific sliding window edge cases."""
        test_cases = [
            ("abcabcbb", 3),   # Classic sliding window case
            ("abba", 2),       # Window needs to backtrack
            ("tmmzuxt", 5),    # Complex window adjustments
            ("ohvhjdml", 6),   # Window expansion and contraction
        ]
        self.run_test_cases(test_cases, "Sliding window edge cases")
    
    def test_character_map_updates(self):
        """Test character map update scenarios."""
        test_cases = [
            ("abcabc", 3),     # Character map updates with repeats
            ("abccba", 3),     # Palindromic pattern
            ("abcdefabc", 6),  # Long gap between repeats
            ("aabaaba", 2),    # Frequent map updates
        ]
        self.run_test_cases(test_cases, "Character map updates")
    
    def test_window_start_positioning(self):
        """Test correct window start positioning."""
        test_cases = [
            ("abcabcbb", 3),   # Start moves past first 'a'
            ("pwwkew", 3),     # Start moves correctly for 'w'
            ("dvdf", 3),       # Start positioning with 'd' repeat
            ("tmmzuxt", 5),    # Multiple start adjustments
        ]
        self.run_test_cases(test_cases, "Window start positioning")
    
    # Test with random strings for robustness
    def test_random_strings(self):
        """Test with randomly generated strings."""
        random.seed(42)  # For reproducible tests
        
        for _ in range(10):
            # Generate random string
            length = random.randint(5, 50)
            chars = random.choices(string.ascii_lowercase, k=length)
            test_string = "".join(chars)
            
            # Test both implementations give same result
            results = [func(test_string) for func in self.functions]
            assert len(set(results)) == 1, f"Random string test failed for '{test_string}': {dict(zip([f.__name__ for f in self.functions], results))}"
            
            # Validate result is reasonable
            result = results[0]
            assert 0 <= result <= len(test_string), f"Invalid result for random string '{test_string}': {result}"
    
    # Test constraint validation
    def test_maximum_constraint_length(self):
        """Test with maximum constraint length (5 * 10^4)."""
        # Note: This is a large test, might be slow
        max_length = 5 * 10**4
        
        # Test with all same characters (should be fast)
        test_string = "a" * max_length
        expected = 1
        
        for func in self.functions:
            start_time = time.time()
            result = func(test_string)
            end_time = time.time()
            
            execution_time = end_time - start_time
            assert result == expected, f"Max constraint length - {func.__name__}: expected {expected}, got {result}"
            # Allow more time for very large input
            assert execution_time < 2.0, f"Should handle max constraint efficiently - {func.__name__}: {execution_time:.3f}s"
    
    def test_case_sensitivity(self):
        """Test case sensitivity of characters."""
        test_cases = [
            ("Aa", 2),         # Different cases are different chars
            ("AaBbCc", 6),     # Mixed case
            ("aAaA", 2),       # "aA"
            ("ABCabc", 6),     # All different
        ]
        self.run_test_cases(test_cases, "Case sensitivity")
    
    # Test error scenarios (though functions should handle all string inputs)
    def test_implementation_robustness(self):
        """Test implementation robustness with edge inputs."""
        test_cases = [
            ("\n\t\r", 3),     # Whitespace characters
            ("\\\"'", 3),      # Escape characters
            ("😀😁😂", 3),      # Emojis
            ("a\x00b", 3),     # Null character
        ]
        self.run_test_cases(test_cases, "Implementation robustness")
    
    # Performance comparison test
    def test_performance_comparison(self):
        """Compare performance of both implementations."""
        test_string = "abcdefghijklmnopqrstuvwxyz" * 100  # 2600 chars
        
        times = {}
        for func in self.functions:
            start_time = time.time()
            result = func(test_string)
            end_time = time.time()
            
            times[func.__name__] = end_time - start_time
            assert result == 26, f"Performance test failed - {func.__name__}: expected 26, got {result}"
        
        # Both should complete in reasonable time
        for func_name, exec_time in times.items():
            assert exec_time < 1.0, f"Performance test - {func_name} too slow: {exec_time:.3f}s"
    
    # Test memory usage patterns (implicit through successful execution)
    def test_memory_efficiency(self):
        """Test memory efficiency with large character sets."""
        # String with many different characters
        large_charset = "".join(chr(i) for i in range(32, 127)) * 10  # 950 chars, 95 unique
        expected = 95
        
        for func in self.functions:
            result = func(large_charset)
            assert result == expected, f"Memory efficiency test - {func.__name__}: expected {expected}, got {result}"
