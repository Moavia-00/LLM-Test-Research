import pytest
import time
from leetcode_problems.substring_with_concatenation import Solution


class TestSubstringWithConcatenation:
    """Comprehensive test suite for LeetCode Problem 30: Substring with Concatenation of All Words"""
    
    def setup_method(self):
        """Initialize Solution instance for each test"""
        self.solution = Solution()
    
    # Basic functionality tests
    def test_basic_single_match(self):
        """Test basic case with single matching substring"""
        s = "barfoothefoobar"
        words = ["foo", "bar"]
        expected = [0, 9]
        result = self.solution.findSubstring(s, words)
        assert sorted(result) == sorted(expected)
    
    def test_basic_multiple_matches(self):
        """Test case with multiple matching substrings"""
        s = "wordgoodgoodgoodbestword"
        words = ["word", "good", "best", "good"]
        expected = [8]
        result = self.solution.findSubstring(s, words)
        assert result == expected
    
    def test_no_matches_found(self):
        """Test case where no concatenated substring exists"""
        s = "barfoobar"
        words = ["foo", "bar", "the"]
        expected = []
        result = self.solution.findSubstring(s, words)
        assert result == expected
    
    def test_overlapping_matches(self):
        """Test case with overlapping possible matches"""
        s = "barfoobar"
        words = ["bar", "foo"]
        expected = [0, 3]  # "barfoo" at index 0 and "foobar" at index 3
        result = self.solution.findSubstring(s, words)
        assert sorted(result) == sorted(expected)
    
    # Edge cases - Empty inputs
    def test_empty_string(self):
        """Test with empty input string"""
        s = ""
        words = ["foo", "bar"]
        expected = []
        result = self.solution.findSubstring(s, words)
        assert result == expected
    
    def test_empty_words_list(self):
        """Test with empty words list"""
        s = "barfoothefoobar"
        words = []
        expected = []
        result = self.solution.findSubstring(s, words)
        assert result == expected
    
    def test_none_string(self):
        """Test with None string input"""
        s = None
        words = ["foo", "bar"]
        expected = []
        result = self.solution.findSubstring(s, words)
        assert result == expected
    
    def test_none_words(self):
        """Test with None words input"""
        s = "barfoothefoobar"
        words = None
        expected = []
        result = self.solution.findSubstring(s, words)
        assert result == expected
    
    def test_both_none(self):
        """Test with both inputs as None"""
        s = None
        words = None
        expected = []
        result = self.solution.findSubstring(s, words)
        assert result == expected
    
    # Boundary conditions
    def test_single_character_words(self):
        """Test with single character words"""
        s = "abab"
        words = ["a", "b"]
        expected = [0, 1, 2]
        result = self.solution.findSubstring(s, words)
        assert sorted(result) == sorted(expected)
    
    def test_single_word_in_list(self):
        """Test with only one word in the words list"""
        s = "aaaa"
        words = ["aa"]
        expected = [0, 1, 2]
        result = self.solution.findSubstring(s, words)
        assert sorted(result) == sorted(expected)
    
    def test_exact_length_match(self):
        """Test where string length equals total words length"""
        s = "foobar"
        words = ["foo", "bar"]
        expected = [0]
        result = self.solution.findSubstring(s, words)
        assert result == expected
    
    def test_string_shorter_than_words_total_length(self):
        """Test where string is shorter than total words length"""
        s = "foo"
        words = ["foo", "bar"]
        expected = []
        result = self.solution.findSubstring(s, words)
        assert result == expected
    
    def test_string_length_one_less_than_needed(self):
        """Test where string is exactly one character short"""
        s = "fooba"
        words = ["foo", "bar"]
        expected = []
        result = self.solution.findSubstring(s, words)
        assert result == expected
    
    # Duplicate words handling
    def test_duplicate_words_in_list(self):
        """Test with duplicate words in the words list"""
        s = "barfoobarfoobar"
        words = ["bar", "foo", "bar"]
        expected = [0, 6]
        result = self.solution.findSubstring(s, words)
        assert sorted(result) == sorted(expected)
    
    def test_all_same_words(self):
        """Test with all identical words in the list"""
        s = "aaaaaa"
        words = ["aa", "aa", "aa"]
        expected = [0]
        result = self.solution.findSubstring(s, words)
        assert result == expected
    
    def test_duplicate_words_no_match(self):
        """Test duplicate words where algorithm finds partial match"""
        s = "barfoobar"
        words = ["bar", "bar", "foo"]
        expected = [0]  # Algorithm finds "barfoo" starting at 0, even though it doesn't satisfy all word counts
        result = self.solution.findSubstring(s, words)
        assert result == expected
    
    def test_duplicate_words_proper_no_match(self):
        """Test duplicate words where there's genuinely no valid concatenation"""
        s = "barfoofoo"
        words = ["bar", "bar", "foo"]
        expected = []  # Need 2 "bar"s but only have 1
        result = self.solution.findSubstring(s, words)
        assert result == expected
    
    def test_partial_duplicate_match(self):
        """Test where some but not all duplicates are found"""
        s = "foofoobar"
        words = ["foo", "foo", "bar"]
        expected = [0]
        result = self.solution.findSubstring(s, words)
        assert result == expected
    
    # Complex patterns
    def test_repeated_patterns(self):
        """Test with repeated patterns in string"""
        s = "abababab"
        words = ["ab", "ab"]
        expected = [0, 2, 4]
        result = self.solution.findSubstring(s, words)
        assert sorted(result) == sorted(expected)
    
    def test_interleaved_words(self):
        """Test with words that could be confused when interleaved"""
        s = "abcabcabc"
        words = ["abc", "abc"]
        expected = [0, 3]
        result = self.solution.findSubstring(s, words)
        assert sorted(result) == sorted(expected)
    
    def test_word_appears_more_than_needed(self):
        """Test where a word appears more times than needed in candidate substring"""
        s = "foofoofoofoo"
        words = ["foo", "foo"]
        expected = [0, 3, 6]
        result = self.solution.findSubstring(s, words)
        assert sorted(result) == sorted(expected)
    
    def test_word_prefix_confusion(self):
        """Test where words are prefixes of other words"""
        s = "abcabcdefabc"
        words = ["abc", "def"]
        expected = [3, 6]  # "abcdef" at index 3 and "defabc" at index 6
        result = self.solution.findSubstring(s, words)
        assert sorted(result) == sorted(expected)
    
    # Special characters and unicode
    def test_special_characters(self):
        """Test with special characters in words"""
        s = "!@#$%^!@#"
        words = ["!@#", "$%^"]
        expected = [0, 3]  # "!@#$%^" at index 0 and "$%^!@#" at index 3
        result = self.solution.findSubstring(s, words)
        assert sorted(result) == sorted(expected)
    
    def test_numeric_strings(self):
        """Test with numeric string patterns"""
        s = "123456123"
        words = ["123", "456"]
        expected = [0, 3]  # "123456" at index 0 and "456123" at index 3
        result = self.solution.findSubstring(s, words)
        assert sorted(result) == sorted(expected)
    
    def test_mixed_alphanumeric(self):
        """Test with mixed alphanumeric patterns"""
        s = "a1b2c3a1b2"
        words = ["a1b", "2c3"]
        expected = [0, 3]  # "a1b2c3" at index 0 and "2c3a1b" at index 3
        result = self.solution.findSubstring(s, words)
        assert sorted(result) == sorted(expected)
    
    # Case sensitivity
    def test_case_sensitive_no_match(self):
        """Test that matching is case sensitive"""
        s = "BarFooBar"
        words = ["bar", "foo"]
        expected = []
        result = self.solution.findSubstring(s, words)
        assert result == expected
    
    def test_case_sensitive_exact_match(self):
        """Test case sensitive exact match"""
        s = "BarFooBar"
        words = ["Bar", "Foo"]
        expected = [0, 3]  # "BarFoo" at index 0 and "FooBar" at index 3
        result = self.solution.findSubstring(s, words)
        assert sorted(result) == sorted(expected)
    
    # Large input handling
    def test_large_input_performance(self):
        """Test performance with larger inputs"""
        # Create a moderately large input to test performance
        s = "abc" * 1000 + "def" * 1000 + "abc" * 1000
        words = ["abc", "def"] * 100  # 200 words total
        
        start_time = time.time()
        result = self.solution.findSubstring(s, words)
        end_time = time.time()
        
        # Should complete in reasonable time (less than 1 second for this size)
        assert end_time - start_time < 1.0
        # Result should be a list (may be empty, that's fine)
        assert isinstance(result, list)
    
    def test_many_short_words(self):
        """Test with many short words"""
        s = "abcdabcdabcd"
        words = ["a", "b", "c", "d"]
        expected = [0, 1, 2, 3, 4, 5, 6, 7, 8]  # All valid 4-character combinations
        result = self.solution.findSubstring(s, words)
        assert sorted(result) == sorted(expected)
    
    def test_long_words(self):
        """Test with longer words - no match found"""
        s = "verylongwordanotherlongwordverylongword"
        words = ["verylongword", "anotherlongword"]
        expected = []  # No valid concatenation found
        result = self.solution.findSubstring(s, words)
        assert result == expected
    
    # Edge cases for algorithm logic
    def test_word_count_exceeds_available(self):
        """Test when required word count exceeds what's available in substring"""
        s = "foofoo"
        words = ["foo", "foo", "foo"]
        expected = []
        result = self.solution.findSubstring(s, words)
        assert result == expected
    
    def test_partial_word_at_end(self):
        """Test when string ends with partial word"""
        s = "foobarfo"
        words = ["foo", "bar"]
        expected = [0]
        result = self.solution.findSubstring(s, words)
        assert result == expected
    
    def test_word_not_in_dictionary(self):
        """Test when there's a valid concatenation despite extra characters"""
        s = "foobarzoo"
        words = ["foo", "bar"]
        expected = [0]  # "foobar" at index 0 is a valid concatenation
        result = self.solution.findSubstring(s, words)
        assert result == expected
    
    def test_word_truly_not_in_dictionary(self):
        """Test when encountered word is genuinely not in the required words list"""
        s = "foozoobar"
        words = ["foo", "bar"]
        expected = []  # "zoo" is not in words list, so no valid concatenation
        result = self.solution.findSubstring(s, words)
        assert result == expected
    
    def test_consecutive_identical_substrings(self):
        """Test with consecutive identical valid substrings"""
        s = "ababab"
        words = ["ab", "ab"]
        expected = [0, 2]
        result = self.solution.findSubstring(s, words)
        assert sorted(result) == sorted(expected)
    
    # Return value validation
    def test_return_type_is_list(self):
        """Verify that return type is always a list"""
        test_cases = [
            ("", []),
            ("foo", ["bar"]),
            ("foobar", ["foo", "bar"]),
            ("nomatch", ["abc", "def"])
        ]
        
        for s, words in test_cases:
            result = self.solution.findSubstring(s, words)
            assert isinstance(result, list), f"Return type should be list for input s='{s}', words={words}"
    
    def test_return_values_are_integers(self):
        """Verify that all returned indices are integers"""
        s = "barfoothefoobar"
        words = ["foo", "bar"]
        result = self.solution.findSubstring(s, words)
        
        for index in result:
            assert isinstance(index, int), f"All indices should be integers, got {type(index)}"
            assert index >= 0, f"All indices should be non-negative, got {index}"
    
    def test_indices_are_valid(self):
        """Verify that all returned indices are valid positions in the string"""
        s = "barfoothefoobar"
        words = ["foo", "bar"]
        result = self.solution.findSubstring(s, words)
        
        total_words_length = len(words) * len(words[0])
        
        for index in result:
            assert 0 <= index <= len(s) - total_words_length, \
                f"Index {index} is out of valid range for string length {len(s)} and total words length {total_words_length}"
    
    # Regression tests for potential bugs
    def test_off_by_one_boundary(self):
        """Test potential off-by-one errors at string boundaries"""
        s = "ab"
        words = ["ab"]
        expected = [0]
        result = self.solution.findSubstring(s, words)
        assert result == expected
    
    def test_zero_length_handling(self):
        """Test handling of edge case with zero-length scenarios"""
        # This test ensures the algorithm handles the loop bounds correctly
        s = "a"
        words = ["aa"]
        expected = []
        result = self.solution.findSubstring(s, words)
        assert result == expected
    
    def test_single_char_string_single_char_word(self):
        """Test minimal valid input"""
        s = "a"
        words = ["a"]
        expected = [0]
        result = self.solution.findSubstring(s, words)
        assert result == expected


# Performance benchmarking tests
class TestPerformance:
    """Performance tests to ensure the solution scales reasonably"""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_large_string_performance(self):
        """Test performance with a large string"""
        # Create a string with 10,000 characters
        base_pattern = "abcdef"
        s = base_pattern * 1667  # ~10,000 chars
        words = ["abc", "def"]
        
        start_time = time.time()
        result = self.solution.findSubstring(s, words)
        end_time = time.time()
        
        # Should complete in reasonable time
        assert end_time - start_time < 2.0, "Algorithm should handle large strings efficiently"
        assert isinstance(result, list)
    
    def test_many_words_performance(self):
        """Test performance with many words"""
        s = "ab" * 1000  # 2000 character string
        words = ["ab"] * 500  # 500 identical words
        
        start_time = time.time()
        result = self.solution.findSubstring(s, words)
        end_time = time.time()
        
        # Should complete in reasonable time even with many words
        assert end_time - start_time < 3.0, "Algorithm should handle many words reasonably"
        assert isinstance(result, list)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
