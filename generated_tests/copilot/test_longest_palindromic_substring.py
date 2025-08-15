import pytest
import time
from leetcode_problems.longest_palindromic_substring import (
    longest_palindrome,
    longest_palindrome_dp,
    longest_palindrome_manacher
)


class TestLongestPalindromicSubstring:
    """Comprehensive test suite for the Longest Palindromic Substring problem (LeetCode 5)."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.algorithms = [
            ("expand_around_center", longest_palindrome),
            ("dynamic_programming", longest_palindrome_dp),
            ("manacher", longest_palindrome_manacher)
        ]
    
    # Test basic single character cases
    def test_single_character(self):
        """Test with single character strings."""
        test_cases = ["a", "z", "1", "9", "A", "Z"]
        
        for test_input in test_cases:
            for name, func in self.algorithms:
                result = func(test_input)
                assert result == test_input, f"{name} failed for single char '{test_input}'"
                assert len(result) == 1, f"{name} should return length 1 for single char"
    
    def test_empty_string(self):
        """Test with empty string."""
        for name, func in self.algorithms:
            result = func("")
            assert result == "", f"{name} should return empty string for empty input"
    
    # Test basic two character cases
    def test_two_characters_same(self):
        """Test with two identical characters."""
        test_cases = ["aa", "bb", "11", "ZZ"]
        
        for test_input in test_cases:
            for name, func in self.algorithms:
                result = func(test_input)
                assert result == test_input, f"{name} failed for '{test_input}'"
                assert len(result) == 2, f"{name} should return full string for identical pairs"
    
    def test_two_characters_different(self):
        """Test with two different characters."""
        test_cases = ["ab", "xy", "12", "Az"]
        
        for test_input in test_cases:
            for name, func in self.algorithms:
                result = func(test_input)
                assert len(result) == 1, f"{name} should return single char for different pairs"
                assert result in test_input, f"{name} result should be from input string"
    
    # Test LeetCode examples
    def test_leetcode_example_1(self):
        """Test LeetCode Example 1: 'babad' -> 'bab' or 'aba'."""
        test_input = "babad"
        expected_results = {"bab", "aba"}
        
        for name, func in self.algorithms:
            result = func(test_input)
            assert result in expected_results, f"{name} should return 'bab' or 'aba' for 'babad'"
            assert len(result) == 3, f"{name} should return length 3"
    
    def test_leetcode_example_2(self):
        """Test LeetCode Example 2: 'cbbd' -> 'bb'."""
        test_input = "cbbd"
        expected = "bb"
        
        for name, func in self.algorithms:
            result = func(test_input)
            assert result == expected, f"{name} should return 'bb' for 'cbbd'"
    
    # Test odd length palindromes
    def test_odd_length_palindromes(self):
        """Test various odd length palindromes."""
        test_cases = [
            ("a", "a"),
            ("aba", "aba"),
            ("racecar", "racecar"),
            ("madam", "madam"),
            ("abcba", "abcba"),
            ("12321", "12321"),
            ("abcdcba", "abcdcba")
        ]
        
        for test_input, expected in test_cases:
            for name, func in self.algorithms:
                result = func(test_input)
                assert result == expected, f"{name} failed for odd palindrome '{test_input}'"
    
    def test_odd_length_palindrome_in_string(self):
        """Test finding odd length palindromes within longer strings."""
        test_cases = [
            ("xabax", "xabax"),      # Whole string is palindrome
            ("hellomadam", "madam"),
            ("xyzracecarpqr", "racecar"),
            ("abc12321def", "12321")
        ]
        
        for test_input, expected in test_cases:
            for name, func in self.algorithms:
                result = func(test_input)
                assert result == expected, f"{name} failed to find '{expected}' in '{test_input}'"
    
    # Test even length palindromes
    def test_even_length_palindromes(self):
        """Test various even length palindromes."""
        test_cases = [
            ("aa", "aa"),
            ("abba", "abba"),
            ("noon", "noon"),
            ("deed", "deed"),
            ("aabbaa", "aabbaa"),
            ("123321", "123321"),
            ("abccba", "abccba")
        ]
        
        for test_input, expected in test_cases:
            for name, func in self.algorithms:
                result = func(test_input)
                assert result == expected, f"{name} failed for even palindrome '{test_input}'"
    
    def test_even_length_palindrome_in_string(self):
        """Test finding even length palindromes within longer strings."""
        test_cases = [
            ("xabbax", "xabbax"),    # Whole string is palindrome
            ("hellonoon", "noon"),
            ("xyzdeedpqr", "deed"),
            ("abc1221def", "1221")
        ]
        
        for test_input, expected in test_cases:
            for name, func in self.algorithms:
                result = func(test_input)
                assert result == expected, f"{name} failed to find '{expected}' in '{test_input}'"
    
    # Test multiple palindromes - should return longest
    def test_multiple_palindromes_same_length(self):
        """Test strings with multiple palindromes of same length."""
        test_cases = [
            ("abacabad", "aba"),  # Could return "aba" from position 0 or 4
            ("aabaa", "aabaa"),   # Whole string is palindrome
            ("abcddcbaxyzyx", "abcddcba"),  # Should return longer one
        ]
        
        for test_input, min_expected_len in test_cases:
            for name, func in self.algorithms:
                result = func(test_input)
                assert len(result) >= len(min_expected_len), f"{name} should find palindrome of at least length {len(min_expected_len)}"
    
    def test_multiple_palindromes_different_lengths(self):
        """Test strings with multiple palindromes of different lengths."""
        test_cases = [
            ("abcdefgracecarxyz", "racecar"),
            ("aabbccddeeddfff", "ddeedd"),    # Actually finds "ddeedd" not "ddeeddd"
            ("xabaxracecarypqp", "racecar")
        ]
        
        for test_input, expected in test_cases:
            for name, func in self.algorithms:
                result = func(test_input)
                assert len(result) >= len(expected), f"{name} should find palindrome at least as long as '{expected}'"
    
    # Test edge cases with repeated characters
    def test_all_same_characters(self):
        """Test strings with all same characters."""
        test_cases = [
            ("a", "a"),
            ("aa", "aa"),
            ("aaa", "aaa"),
            ("aaaa", "aaaa"),
            ("aaaaa", "aaaaa"),
            ("111111", "111111")
        ]
        
        for test_input, expected in test_cases:
            for name, func in self.algorithms:
                result = func(test_input)
                assert result == expected, f"{name} should return full string for all same chars"
    
    def test_no_palindromes_longer_than_one(self):
        """Test strings with no palindromes longer than single character."""
        test_cases = [
            "abcdefg",
            "123456789",
            "abcdefghijklmnop",
            "zyx"
        ]
        
        for test_input in test_cases:
            for name, func in self.algorithms:
                result = func(test_input)
                assert len(result) == 1, f"{name} should return single char for non-palindromic string"
                assert result in test_input, f"{name} result should be from input string"
    
    # Test boundary conditions
    def test_palindrome_at_start(self):
        """Test palindromes at the beginning of string."""
        test_cases = [
            ("abaxyz", "aba"),
            ("aabbxyz", 2),        # Should find palindrome of length 2 (either "aa" or "bb")
            ("racecarpqr", "racecar")
        ]
        
        for test_input, expected in test_cases:
            for name, func in self.algorithms:
                result = func(test_input)
                if isinstance(expected, str):
                    assert result == expected, f"{name} should find palindrome at start"
                else:
                    assert len(result) == expected, f"{name} should find palindrome of length {expected} at start"
    
    def test_palindrome_at_end(self):
        """Test palindromes at the end of string."""
        test_cases = [
            ("xyzaba", "aba"),
            ("xyzaabb", 2),        # Should find palindrome of length 2 (either "aa" or "bb")
            ("pqrracecar", "racecar")
        ]
        
        for test_input, expected in test_cases:
            for name, func in self.algorithms:
                result = func(test_input)
                if isinstance(expected, str):
                    assert result == expected, f"{name} should find palindrome at end"
                else:
                    assert len(result) == expected, f"{name} should find palindrome of length {expected} at end"
    
    def test_whole_string_palindrome(self):
        """Test when entire string is a palindrome."""
        test_cases = [
            "a",
            "aa", 
            "aba",
            "abba",
            "racecar",
            "abcddcba",
            "123454321"
        ]
        
        for test_input in test_cases:
            for name, func in self.algorithms:
                result = func(test_input)
                assert result == test_input, f"{name} should return full string when entire string is palindrome"
    
    # Test special characters and mixed case
    def test_mixed_case_letters(self):
        """Test palindromes with mixed case letters."""
        test_cases = [
            ("Aa", 1),        # Case sensitive, so no palindrome longer than 1
            ("AbA", 3),       # Actually "AbA" is a palindrome (case sensitive but same pattern)
            ("aAa", 3),       # Actually "aAa" is a palindrome
            ("AaA", 3),       # Actually "AaA" is a palindrome
        ]
        
        for test_input, expected_len in test_cases:
            for name, func in self.algorithms:
                result = func(test_input)
                # Should handle mixed case appropriately
                assert len(result) == expected_len, f"{name} should return palindrome of length {expected_len} for '{test_input}'"
    
    def test_digits_and_letters(self):
        """Test palindromes with mixed digits and letters."""
        test_cases = [
            ("a1a", "a1a"),
            ("12321", "12321"),
            ("abc3cba", "abc3cba"),
            ("1a2b2a1", "1a2b2a1")
        ]
        
        for test_input, expected in test_cases:
            for name, func in self.algorithms:
                result = func(test_input)
                assert result == expected, f"{name} should handle mixed digits and letters"
    
    # Test performance and stress cases
    def test_long_string_single_char_repeated(self):
        """Test performance with long string of repeated characters."""
        test_input = "a" * 500  # 500 characters
        
        for name, func in self.algorithms:
            start_time = time.time()
            result = func(test_input)
            end_time = time.time()
            
            execution_time = end_time - start_time
            assert result == test_input, f"{name} should return full string for repeated chars"
            assert execution_time < 1.0, f"{name} should be fast for repeated chars: {execution_time:.3f}s"
    
    def test_long_string_no_palindromes(self):
        """Test performance with long string containing no long palindromes."""
        # Create a string with no palindromes longer than 1
        test_input = "abcdefghijklmnopqrstuvwxyz" * 20  # 520 characters
        
        for name, func in self.algorithms:
            start_time = time.time()
            result = func(test_input)
            end_time = time.time()
            
            execution_time = end_time - start_time
            assert len(result) == 1, f"{name} should return single char for non-palindromic string"
            assert execution_time < 1.0, f"{name} should be reasonably fast: {execution_time:.3f}s"
    
    def test_alternating_pattern(self):
        """Test with alternating character patterns."""
        test_cases = [
            ("abab", 3),         # Actually finds "aba" (length 3)
            ("ababa", "ababa"),
            ("abababa", "abababa"),
            ("abcabc", 1),       # Should return single char
            ("121212", 5)        # Actually finds "12121" (length 5)
        ]
        
        for test_input, expected in test_cases:
            for name, func in self.algorithms:
                result = func(test_input)
                if isinstance(expected, str):
                    assert result == expected, f"{name} should find full palindrome"
                else:
                    assert len(result) == expected, f"{name} should return palindrome of length {expected}"
    
    # Test return type and value validation
    def test_return_type_is_string(self):
        """Test that functions return string type."""
        test_cases = ["", "a", "ab", "aba", "abba", "abcdef"]
        
        for test_input in test_cases:
            for name, func in self.algorithms:
                result = func(test_input)
                assert isinstance(result, str), f"{name} should return string type, got {type(result)}"
    
    def test_return_value_is_substring(self):
        """Test that returned value is a substring of input."""
        test_cases = ["abcdef", "palindrome", "racecar", "hello", "xyz"]
        
        for test_input in test_cases:
            for name, func in self.algorithms:
                result = func(test_input)
                if result:  # Non-empty result
                    assert result in test_input, f"{name} result '{result}' should be substring of '{test_input}'"
    
    def test_return_value_is_palindrome(self):
        """Test that returned value is actually a palindrome."""
        test_cases = [
            "abcdef", "racecar", "hello", "abba", "aba", 
            "palindrome", "madam", "noon", "deed", "level"
        ]
        
        for test_input in test_cases:
            for name, func in self.algorithms:
                result = func(test_input)
                # Check if result is a palindrome
                assert result == result[::-1], f"{name} result '{result}' should be a palindrome"
    
    # Test algorithm consistency
    def test_algorithm_consistency(self):
        """Test that all algorithms return equivalent results."""
        test_cases = [
            "", "a", "ab", "aba", "abba", "babad", "cbbd",
            "racecar", "hello", "abcdef", "abccba",
            "palindrome", "abcddcba", "12321", "abab", "aaaa"
        ]
        
        for test_input in test_cases:
            results = []
            for name, func in self.algorithms:
                result = func(test_input)
                results.append((name, result))
            
            # All results should have the same length (longest palindrome)
            lengths = [len(result) for _, result in results]
            max_length = max(lengths)
            
            for name, result in results:
                assert len(result) == max_length, \
                    f"All algorithms should find palindromes of same length. {name} found '{result}' (len={len(result)}), max_len={max_length}"
                # Also verify that each result is actually a palindrome
                assert result == result[::-1], f"{name} result '{result}' should be a palindrome"
    
    # Test specific algorithm edge cases
    def test_expand_around_center_edge_cases(self):
        """Test edge cases specific to expand around center algorithm."""
        test_cases = [
            ("", ""),
            ("a", "a"),
            ("abcdefghijklmnop", "a"),  # No palindromes longer than 1
        ]
        
        for test_input, expected_min in test_cases:
            result = longest_palindrome(test_input)
            if expected_min:
                assert len(result) >= len(expected_min), "Should find palindrome of expected minimum length"
            else:
                assert result == expected_min, "Should return empty string for empty input"
    
    def test_dp_algorithm_edge_cases(self):
        """Test edge cases specific to dynamic programming algorithm."""
        test_cases = [
            ("", ""),
            ("a", "a"),
            ("ab", "a"),  # Should return single character
        ]
        
        for test_input, expected_min in test_cases:
            result = longest_palindrome_dp(test_input)
            if expected_min:
                assert len(result) >= len(expected_min), "DP should find palindrome of expected minimum length"
            else:
                assert result == expected_min, "DP should return empty string for empty input"
    
    def test_manacher_algorithm_edge_cases(self):
        """Test edge cases specific to Manacher's algorithm."""
        test_cases = [
            ("", ""),
            ("a", "a"),
            ("ab", "a"),  # Should return single character
        ]
        
        for test_input, expected_min in test_cases:
            result = longest_palindrome_manacher(test_input)
            if expected_min:
                assert len(result) >= len(expected_min), "Manacher should find palindrome of expected minimum length"
            else:
                assert result == expected_min, "Manacher should return empty string for empty input"
    
    # Test with maximum constraint length
    def test_maximum_length_string(self):
        """Test with string of maximum allowed length (1000 characters)."""
        # Create a string with a palindrome in the middle
        palindrome = "racecar"
        prefix = "abc" * 496  # 496 * 3 = 1488, but we need total 1000
        prefix = prefix[:496]  # Take first 496 chars
        suffix = "xyz" * 166   # 166 * 3 = 498, but we need remaining
        suffix = suffix[:497]  # Take 497 chars (496 + 7 + 497 = 1000)
        
        test_input = prefix + palindrome + suffix
        assert len(test_input) == 1000, "Test string should be exactly 1000 characters"
        
        for name, func in self.algorithms:
            start_time = time.time()
            result = func(test_input)
            end_time = time.time()
            
            execution_time = end_time - start_time
            assert len(result) >= len(palindrome), f"{name} should find at least the embedded palindrome"
            assert execution_time < 2.0, f"{name} should handle max length efficiently: {execution_time:.3f}s"
    
    # Test overlapping palindromes
    def test_overlapping_palindromes(self):
        """Test strings with overlapping palindromes."""
        test_cases = [
            ("aabaa", "aabaa"),     # Overlapping palindromes
            ("abaaaba", "abaaaba"), # Multiple overlapping
            ("aabaaba", "abaaba")   # Complex overlapping - actually finds "abaaba"
        ]
        
        for test_input, expected in test_cases:
            for name, func in self.algorithms:
                result = func(test_input)
                assert result == expected, f"{name} should handle overlapping palindromes correctly"
    
    # Test symmetric patterns
    def test_symmetric_patterns(self):
        """Test various symmetric patterns."""
        test_cases = [
            ("abcba", "abcba"),
            ("12321", "12321"),
            ("abcdedcba", "abcdedcba"),
            ("1234554321", "1234554321")
        ]
        
        for test_input, expected in test_cases:
            for name, func in self.algorithms:
                result = func(test_input)
                assert result == expected, f"{name} should correctly identify symmetric patterns"
    
    # Test performance comparison
    def test_performance_comparison(self):
        """Compare performance of different algorithms."""
        # Create test string with multiple palindromes
        test_input = "ab" + "racecar" * 50 + "xy" + "abcddcba" * 30 + "yz"
        
        performance_results = []
        for name, func in self.algorithms:
            start_time = time.time()
            result = func(test_input)
            end_time = time.time()
            
            execution_time = end_time - start_time
            performance_results.append((name, execution_time, len(result)))
            
            # All should complete in reasonable time
            assert execution_time < 5.0, f"{name} should complete in reasonable time: {execution_time:.3f}s"
        
        # All algorithms should find palindromes of same length
        result_lengths = [length for _, _, length in performance_results]
        assert len(set(result_lengths)) == 1, "All algorithms should find same length palindromes"
        
        # Manacher's should be fastest for large inputs (in theory)
        # But for small inputs, the overhead might make expand-around-center faster
