"""
Comprehensive pytest unit tests for word_break_ii.py

This module provides complete test coverage for the Solution.wordBreak method,
including basic word breaking, multiple solutions, edge cases, word reuse,
performance tests, and error handling.

Word Break II Problem:
- Given a string and dictionary, return all possible ways to break the string
  into valid dictionary words
- Words can be reused multiple times
- Return format: list of space-separated sentences
"""

import pytest
import time
from leetcode_problems.word_break_ii import Solution


class TestWordBreakII:
    """Test class for word break II algorithm."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def normalize_result(self, result):
        """Helper to normalize result for comparison (sort for consistency)."""
        return sorted(result)
    
    # Test basic word breaking functionality
    def test_simple_word_break(self):
        """Test simple word breaking with single solution."""
        test_cases = [
            ("cat", ["cat"], ["cat"]),
            ("cats", ["cat", "cats"], ["cats"]),
            ("dog", ["dog"], ["dog"]),
            ("hello", ["hello"], ["hello"]),
        ]
        
        for s, word_dict, expected in test_cases:
            result = self.solution.wordBreak(s, word_dict)
            assert self.normalize_result(result) == self.normalize_result(expected), \
                f"Failed for s='{s}', wordDict={word_dict}: expected {expected}, got {result}"
    
    def test_two_word_break(self):
        """Test breaking string into two words."""
        test_cases = [
            ("catdog", ["cat", "dog"], ["cat dog"]),
            ("hello world", ["hello", "world"], ["hello world"]),
            ("testcase", ["test", "case"], ["test case"]),
            ("dogcat", ["dog", "cat"], ["dog cat"]),
        ]
        
        for s, word_dict, expected in test_cases:
            # Remove spaces from input string for this test
            s_no_spaces = s.replace(" ", "")
            result = self.solution.wordBreak(s_no_spaces, word_dict)
            assert self.normalize_result(result) == self.normalize_result(expected), \
                f"Failed for s='{s_no_spaces}', wordDict={word_dict}: expected {expected}, got {result}"
    
    def test_multiple_word_break(self):
        """Test breaking string into multiple words."""
        test_cases = [
            ("catdogbird", ["cat", "dog", "bird"], ["cat dog bird"]),
            ("testcaseexample", ["test", "case", "example"], ["test case example"]),
            ("onetwothree", ["one", "two", "three"], ["one two three"]),
            ("abcdef", ["a", "b", "c", "d", "e", "f"], ["a b c d e f"]),
        ]
        
        for s, word_dict, expected in test_cases:
            result = self.solution.wordBreak(s, word_dict)
            assert self.normalize_result(result) == self.normalize_result(expected), \
                f"Failed for s='{s}', wordDict={word_dict}: expected {expected}, got {result}"
    
    # Test multiple solutions
    def test_multiple_solutions_simple(self):
        """Test cases with multiple valid solutions."""
        test_cases = [
            # "cats" can be "cat s" or "cats"
            ("cats", ["cat", "cats", "s"], ["cat s", "cats"]),
            # "sand" can be "s and" or "sand"
            ("sand", ["s", "and", "sand"], ["s and", "sand"]),
            # "pineapple" can be broken multiple ways
            ("pineapple", ["pine", "apple", "pineapple"], ["pine apple", "pineapple"]),
        ]
        
        for s, word_dict, expected in test_cases:
            result = self.solution.wordBreak(s, word_dict)
            assert self.normalize_result(result) == self.normalize_result(expected), \
                f"Failed for s='{s}', wordDict={word_dict}: expected {expected}, got {result}"
    
    def test_multiple_solutions_complex(self):
        """Test complex cases with many valid solutions."""
        # "catsanddog" can be broken as:
        # - "cats and dog"
        # - "cat sand dog" (if "sand" is in dictionary)
        s = "catsanddog"
        word_dict = ["cat", "cats", "and", "sand", "dog"]
        expected = ["cats and dog", "cat sand dog"]
        
        result = self.solution.wordBreak(s, word_dict)
        assert self.normalize_result(result) == self.normalize_result(expected), \
            f"Failed for complex multiple solutions: expected {expected}, got {result}"
    
    def test_overlapping_words(self):
        """Test cases where words overlap in different ways."""
        test_cases = [
            # "aaab" with overlapping "aa", "a", "aaa", "b"
            ("aaab", ["a", "aa", "aaa", "b"], ["a a a b", "a aa b", "aa a b", "aaa b"]),
            # "abab" with "a", "ab", "b", "ba"
            ("abab", ["a", "ab", "b", "ba"], ["a b a b", "a b ab", "a ba b", "ab a b", "ab ab"]),
        ]
        
        for s, word_dict, expected in test_cases:
            result = self.solution.wordBreak(s, word_dict)
            assert self.normalize_result(result) == self.normalize_result(expected), \
                f"Failed for overlapping words s='{s}': expected {expected}, got {result}"
    
    # Test no solutions
    def test_no_solutions_missing_words(self):
        """Test cases where no valid word break exists."""
        test_cases = [
            ("cat", ["dog"], []),  # No matching words
            ("hello", ["world"], []),  # Completely different word
            ("test", ["te", "sx"], []),  # Words don't form complete string
            ("abcd", ["ab", "ef"], []),  # Partial match only
        ]
        
        for s, word_dict, expected in test_cases:
            result = self.solution.wordBreak(s, word_dict)
            assert result == expected, \
                f"Failed for no solution case s='{s}', wordDict={word_dict}: expected {expected}, got {result}"
    
    def test_no_solutions_incomplete_break(self):
        """Test cases where dictionary words can't complete the string."""
        test_cases = [
            ("catsandog", ["cats", "dog", "sand", "and", "cat"], []),  # Missing 'n' in "sandog"
            ("wordbreaktest", ["word", "break"], []),  # Missing "test"
            ("abcdefg", ["abc", "def"], []),  # Missing "g"
        ]
        
        for s, word_dict, expected in test_cases:
            result = self.solution.wordBreak(s, word_dict)
            assert result == expected, \
                f"Failed for incomplete break s='{s}': expected {expected}, got {result}"
    
    # Test edge cases
    def test_empty_string(self):
        """Test edge case with empty string."""
        result = self.solution.wordBreak("", ["word"])
        assert result == [""], "Empty string should return empty sentence"
        
        result = self.solution.wordBreak("", [])
        assert result == [""], "Empty string with empty dict should return empty sentence"
    
    def test_empty_dictionary(self):
        """Test edge case with empty dictionary."""
        result = self.solution.wordBreak("test", [])
        assert result == [], "Non-empty string with empty dict should return no solutions"
    
    def test_single_character_string(self):
        """Test single character strings."""
        test_cases = [
            ("a", ["a"], ["a"]),
            ("b", ["a"], []),
            ("x", ["x", "y"], ["x"]),
        ]
        
        for s, word_dict, expected in test_cases:
            result = self.solution.wordBreak(s, word_dict)
            assert self.normalize_result(result) == self.normalize_result(expected), \
                f"Failed for single char s='{s}': expected {expected}, got {result}"
    
    def test_single_word_in_dictionary(self):
        """Test cases with only one word in dictionary."""
        test_cases = [
            ("hello", ["hello"], ["hello"]),
            ("hello", ["world"], []),
            ("test", ["test"], ["test"]),
            ("abcd", ["ab"], []),  # Partial match
        ]
        
        for s, word_dict, expected in test_cases:
            result = self.solution.wordBreak(s, word_dict)
            assert result == expected, \
                f"Failed for single word dict s='{s}': expected {expected}, got {result}"
    
    # Test word reuse scenarios
    def test_word_reuse_simple(self):
        """Test simple word reuse scenarios."""
        test_cases = [
            ("aa", ["a"], ["a a"]),  # Reuse "a" twice
            ("aaa", ["a"], ["a a a"]),  # Reuse "a" three times
            ("abab", ["ab"], ["ab ab"]),  # Reuse "ab" twice
        ]
        
        for s, word_dict, expected in test_cases:
            result = self.solution.wordBreak(s, word_dict)
            assert self.normalize_result(result) == self.normalize_result(expected), \
                f"Failed for word reuse s='{s}': expected {expected}, got {result}"
    
    def test_word_reuse_complex(self):
        """Test complex word reuse with multiple options."""
        test_cases = [
            # "aaaa" can be "a a a a" or "aa aa"
            ("aaaa", ["a", "aa"], ["a a a a", "a a aa", "a aa a", "aa a a", "aa aa"]),
            # "abcabc" can reuse "abc"
            ("abcabc", ["abc"], ["abc abc"]),
        ]
        
        for s, word_dict, expected in test_cases:
            result = self.solution.wordBreak(s, word_dict)
            assert self.normalize_result(result) == self.normalize_result(expected), \
                f"Failed for complex reuse s='{s}': expected {expected}, got {result}"
    
    def test_word_reuse_with_alternatives(self):
        """Test word reuse when multiple word choices exist."""
        # "catcat" with both "cat" and "catcat" in dictionary
        s = "catcat"
        word_dict = ["cat", "catcat"]
        expected = ["cat cat", "catcat"]
        
        result = self.solution.wordBreak(s, word_dict)
        assert self.normalize_result(result) == self.normalize_result(expected), \
            f"Failed for reuse with alternatives: expected {expected}, got {result}"
    
    # Test LeetCode examples
    def test_leetcode_example_1(self):
        """Test LeetCode example 1."""
        s = "catsanddog"
        wordDict = ["cat", "cats", "and", "sand", "dog"]
        expected = ["cats and dog", "cat sand dog"]
        
        result = self.solution.wordBreak(s, wordDict)
        assert self.normalize_result(result) == self.normalize_result(expected), \
            f"Failed LeetCode example 1: expected {expected}, got {result}"
    
    def test_leetcode_example_2(self):
        """Test LeetCode example 2."""
        s = "pineapplepenapple"
        wordDict = ["apple", "pen", "applepen", "pine", "pineapple"]
        expected = [
            "pine apple pen apple",
            "pineapple pen apple",
            "pine applepen apple"
        ]
        
        result = self.solution.wordBreak(s, wordDict)
        assert self.normalize_result(result) == self.normalize_result(expected), \
            f"Failed LeetCode example 2: expected {expected}, got {result}"
    
    def test_leetcode_example_3(self):
        """Test LeetCode example 3 (no solution)."""
        s = "catsandog"
        wordDict = ["cats", "dog", "sand", "and", "cat"]
        expected = []
        
        result = self.solution.wordBreak(s, wordDict)
        assert result == expected, \
            f"Failed LeetCode example 3: expected {expected}, got {result}"
    
    # Test performance considerations
    def test_performance_long_string(self):
        """Test performance with longer strings."""
        # Create a string that can be broken in multiple ways
        s = "a" * 10  # "aaaaaaaaaa"
        word_dict = ["a", "aa", "aaa"]
        
        start_time = time.time()
        result = self.solution.wordBreak(s, word_dict)
        end_time = time.time()
        
        # Should complete in reasonable time
        assert end_time - start_time < 2.0, f"Performance too slow: {end_time - start_time}s"
        assert len(result) > 0, "Should find at least one solution"
        assert all("a" in sentence for sentence in result), "All results should contain 'a'"
    
    def test_performance_many_words(self):
        """Test performance with many words in dictionary."""
        s = "abcdef"
        # Create large dictionary with many single character words
        word_dict = [chr(ord('a') + i) for i in range(26)]  # a-z
        
        start_time = time.time()
        result = self.solution.wordBreak(s, word_dict)
        end_time = time.time()
        
        assert end_time - start_time < 1.0, f"Performance too slow: {end_time - start_time}s"
        expected = ["a b c d e f"]
        assert result == expected
    
    def test_performance_no_solution_case(self):
        """Test performance when no solution exists (should terminate quickly)."""
        s = "abcdefghijk"
        word_dict = ["xyz", "uvw"]  # No matching characters
        
        start_time = time.time()
        result = self.solution.wordBreak(s, word_dict)
        end_time = time.time()
        
        assert end_time - start_time < 0.1, f"No solution case should be fast: {end_time - start_time}s"
        assert result == []
    
    # Test error handling
    def test_none_input_string(self):
        """Test behavior with None string input."""
        with pytest.raises((TypeError, AttributeError)):
            self.solution.wordBreak(None, ["word"])
    
    def test_none_input_dictionary(self):
        """Test behavior with None dictionary input."""
        with pytest.raises((TypeError, AttributeError)):
            self.solution.wordBreak("test", None)
    
    def test_non_string_input(self):
        """Test behavior with non-string inputs."""
        # The first input causes TypeError due to len() call on int
        with pytest.raises((TypeError, AttributeError)):
            self.solution.wordBreak(123, ["word"])
        
        # Lists can cause different types of errors
        try:
            result = self.solution.wordBreak(["test"], ["word"])
            assert isinstance(result, list)
        except (TypeError, AttributeError):
            pass  # Expected behavior
    
    def test_non_list_dictionary(self):
        """Test behavior with non-list dictionary."""
        # The algorithm may handle non-lists by causing errors during processing
        try:
            result = self.solution.wordBreak("test", "word")
            assert isinstance(result, list)
        except (TypeError, AttributeError):
            pass  # Expected behavior
        
        try:
            result = self.solution.wordBreak("test", 123)
            assert isinstance(result, list)
        except (TypeError, AttributeError):
            pass  # Expected behavior
    
    def test_dictionary_with_non_strings(self):
        """Test behavior with non-string items in dictionary."""
        # Dictionary containing non-string items
        try:
            result = self.solution.wordBreak("test", ["test", 123, None])
            # If it doesn't crash, just verify it returns a list
            assert isinstance(result, list)
        except (TypeError, AttributeError):
            # It's acceptable to raise an error for invalid dictionary items
            pass
    
    # Test special characters and unicode
    def test_special_characters(self):
        """Test word breaking with special characters."""
        test_cases = [
            ("hello!", ["hello", "!"], ["hello !"]),
            ("test@123", ["test", "@", "123"], ["test @ 123"]),
            ("a-b-c", ["a", "-", "b", "c"], ["a - b - c"]),
        ]
        
        for s, word_dict, expected in test_cases:
            result = self.solution.wordBreak(s, word_dict)
            assert self.normalize_result(result) == self.normalize_result(expected), \
                f"Failed for special chars s='{s}': expected {expected}, got {result}"
    
    def test_unicode_characters(self):
        """Test word breaking with unicode characters."""
        test_cases = [
            ("café", ["café"], ["café"]),
            ("naïve", ["naïve"], ["naïve"]),
            ("helloworld", ["hello", "world"], ["hello world"]),
        ]
        
        for s, word_dict, expected in test_cases:
            result = self.solution.wordBreak(s, word_dict)
            assert self.normalize_result(result) == self.normalize_result(expected), \
                f"Failed for unicode s='{s}': expected {expected}, got {result}"
    
    # Test boundary conditions
    def test_very_long_words(self):
        """Test with very long words in dictionary."""
        long_word = "a" * 100
        s = long_word
        word_dict = [long_word]
        expected = [long_word]
        
        result = self.solution.wordBreak(s, word_dict)
        assert result == expected
    
    def test_duplicate_words_in_dictionary(self):
        """Test behavior with duplicate words in dictionary."""
        s = "test"
        word_dict = ["test", "test", "test"]  # Duplicates
        expected = ["test"]
        
        result = self.solution.wordBreak(s, word_dict)
        assert result == expected, "Duplicates in dictionary should not affect result"
    
    def test_case_sensitivity(self):
        """Test case sensitivity in word matching."""
        test_cases = [
            ("Hello", ["hello"], []),  # Case mismatch
            ("hello", ["Hello"], []),  # Case mismatch
            ("Hello", ["Hello"], ["Hello"]),  # Exact case match
        ]
        
        for s, word_dict, expected in test_cases:
            result = self.solution.wordBreak(s, word_dict)
            assert result == expected, \
                f"Case sensitivity failed for s='{s}': expected {expected}, got {result}"
    
    def test_word_order_in_dictionary(self):
        """Test that dictionary word order doesn't affect results."""
        s = "catdog"
        word_dict1 = ["cat", "dog"]
        word_dict2 = ["dog", "cat"]
        
        result1 = self.solution.wordBreak(s, word_dict1)
        result2 = self.solution.wordBreak(s, word_dict2)
        
        assert self.normalize_result(result1) == self.normalize_result(result2), \
            "Dictionary order should not affect results"


class TestWordBreakIIComprehensive:
    """Comprehensive testing with systematic approach."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_systematic_string_lengths(self):
        """Test systematic coverage of different string lengths."""
        base_dict = ["a", "b", "ab"]
        
        test_cases = [
            ("", [""]),  # Length 0
            ("a", ["a"]),  # Length 1
            ("ab", ["a b", "ab"]),  # Length 2
            ("aba", ["a b a", "ab a"]),  # Length 3
            ("abab", ["a b a b", "a b ab", "ab a b", "ab ab"]),  # Length 4
        ]
        
        for s, expected in test_cases:
            result = self.solution.wordBreak(s, base_dict)
            assert sorted(result) == sorted(expected), \
                f"Failed for length {len(s)} string '{s}': expected {expected}, got {result}"
    
    def test_systematic_dictionary_sizes(self):
        """Test with different dictionary sizes."""
        s = "abc"
        
        test_cases = [
            ([], []),  # Empty dictionary
            (["abc"], ["abc"]),  # Single word
            (["a", "bc"], ["a bc"]),  # Two words
            (["a", "b", "c"], ["a b c"]),  # Three words
            (["a", "b", "c", "ab", "bc", "abc"], ["a b c", "a bc", "ab c", "abc"]),  # Many words
        ]
        
        for word_dict, expected in test_cases:
            result = self.solution.wordBreak(s, word_dict)
            assert sorted(result) == sorted(expected), \
                f"Failed for dict size {len(word_dict)}: expected {expected}, got {result}"
    
    def test_exponential_solutions(self):
        """Test cases that could generate exponential number of solutions."""
        # String where each position can be broken in multiple ways
        s = "aaaa"
        word_dict = ["a", "aa", "aaa", "aaaa"]
        
        result = self.solution.wordBreak(s, word_dict)
        
        # Should find multiple solutions but complete in reasonable time
        assert len(result) > 1, "Should find multiple solutions"
        assert all("a" in sentence for sentence in result), "All solutions should contain 'a'"
        
        # Verify some expected solutions exist
        expected_solutions = ["a a a a", "aa aa", "aaaa"]
        for expected in expected_solutions:
            assert expected in result, f"Expected solution '{expected}' not found"
    
    def test_stress_testing(self):
        """Stress test with challenging inputs."""
        # Test case that requires backtracking
        s = "aaab"
        word_dict = ["a", "aa", "aaa", "aaaa", "b"]
        
        start_time = time.time()
        result = self.solution.wordBreak(s, word_dict)
        end_time = time.time()
        
        assert end_time - start_time < 1.0, "Stress test should complete quickly"
        assert len(result) > 0, "Should find at least one solution"
        
        # Verify all results end with "b"
        assert all(sentence.endswith("b") for sentence in result), \
            "All solutions should end with 'b'"


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v", "--tb=short"])
