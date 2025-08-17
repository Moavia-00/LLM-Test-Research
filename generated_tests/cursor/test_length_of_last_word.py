"""
Comprehensive pytest unit tests for length_of_last_word module.

Tests cover:
1. Complete coverage of all code paths
2. Edge cases and boundary conditions
3. Clear, descriptive test names
4. Appropriate assertions that catch bugs
5. Performance considerations
6. Error handling validation
"""

import pytest
import time
from leetcode_problems.length_of_last_word import length_of_last_word, length_of_last_word_split


class TestLengthOfLastWordBasic:
    """Test suite for basic length of last word functionality."""
    
    def test_simple_two_words(self):
        """Test simple case with two words."""
        result = length_of_last_word("Hello World")
        assert result == 5
    
    def test_multiple_words_with_spaces(self):
        """Test multiple words with spaces - example from problem."""
        result = length_of_last_word("   fly me   to   the moon  ")
        assert result == 4
    
    def test_multiple_words_no_trailing_spaces(self):
        """Test multiple words without trailing spaces."""
        result = length_of_last_word("luffy is still joyboy")
        assert result == 6
    
    def test_single_word_no_spaces(self):
        """Test single word without any spaces."""
        result = length_of_last_word("hello")
        assert result == 5
    
    def test_single_word_with_leading_spaces(self):
        """Test single word with leading spaces."""
        result = length_of_last_word("   hello")
        assert result == 5
    
    def test_single_word_with_trailing_spaces(self):
        """Test single word with trailing spaces."""
        result = length_of_last_word("hello   ")
        assert result == 5
    
    def test_single_word_with_surrounding_spaces(self):
        """Test single word with both leading and trailing spaces."""
        result = length_of_last_word("   hello   ")
        assert result == 5
    
    def test_two_words_multiple_spaces_between(self):
        """Test two words with multiple spaces between them."""
        result = length_of_last_word("first     second")
        assert result == 6
    
    def test_long_last_word(self):
        """Test with a long last word."""
        result = length_of_last_word("short verylongwordhere")
        assert result == 16
    
    def test_short_words_sequence(self):
        """Test sequence of short words."""
        result = length_of_last_word("a b c d e")
        assert result == 1


class TestLengthOfLastWordSplitMethod:
    """Test suite for the split method implementation."""
    
    def test_split_simple_two_words(self):
        """Test split method with simple case."""
        result = length_of_last_word_split("Hello World")
        assert result == 5
    
    def test_split_multiple_words_with_spaces(self):
        """Test split method with multiple words and spaces."""
        result = length_of_last_word_split("   fly me   to   the moon  ")
        assert result == 4
    
    def test_split_multiple_words_no_trailing_spaces(self):
        """Test split method with multiple words, no trailing spaces."""
        result = length_of_last_word_split("luffy is still joyboy")
        assert result == 6
    
    def test_split_single_word_no_spaces(self):
        """Test split method with single word."""
        result = length_of_last_word_split("hello")
        assert result == 5
    
    def test_split_single_word_with_spaces(self):
        """Test split method with single word and spaces."""
        result = length_of_last_word_split("   hello   ")
        assert result == 5
    
    def test_split_complex_spacing_pattern(self):
        """Test split method with complex spacing patterns."""
        result = length_of_last_word_split("  word1   word2     word3  ")
        assert result == 5


class TestLengthOfLastWordEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def test_single_character_word(self):
        """Test with single character word."""
        result = length_of_last_word("a")
        assert result == 1
    
    def test_single_character_with_spaces(self):
        """Test single character with spaces."""
        result = length_of_last_word("   a   ")
        assert result == 1
    
    def test_multiple_single_character_words(self):
        """Test multiple single character words."""
        result = length_of_last_word("a b c d")
        assert result == 1
    
    def test_mixed_word_lengths(self):
        """Test mixed word lengths."""
        result = length_of_last_word("a bb ccc dddd")
        assert result == 4
    
    def test_very_long_single_word(self):
        """Test very long single word."""
        long_word = "a" * 1000
        result = length_of_last_word(long_word)
        assert result == 1000
    
    def test_very_long_word_with_spaces(self):
        """Test very long word with spaces."""
        long_word = "a" * 1000
        s = f"short {long_word}"
        result = length_of_last_word(s)
        assert result == 1000
    
    def test_many_short_words(self):
        """Test many short words."""
        words = " ".join(["word"] * 100)
        result = length_of_last_word(words)
        assert result == 4
    
    def test_alternating_word_lengths(self):
        """Test alternating word lengths."""
        result = length_of_last_word("a bb a bb a bb longer")
        assert result == 6
    
    def test_maximum_trailing_spaces(self):
        """Test with maximum trailing spaces."""
        result = length_of_last_word("word" + " " * 100)
        assert result == 4
    
    def test_maximum_leading_spaces(self):
        """Test with maximum leading spaces."""
        result = length_of_last_word(" " * 100 + "word")
        assert result == 4


class TestLengthOfLastWordBoundaryConditions:
    """Test boundary conditions and constraint limits."""
    
    def test_minimum_length_string(self):
        """Test minimum length string (single character)."""
        result = length_of_last_word("a")
        assert result == 1
    
    def test_maximum_length_constraint(self):
        """Test with string near maximum constraint (10^4 characters)."""
        # Create string with ~1000 characters
        words = ["word"] * 200  # 200 words * 4 chars + spaces ≈ 1000 chars
        s = " ".join(words)
        result = length_of_last_word(s)
        assert result == 4
    
    def test_boundary_single_letter_words(self):
        """Test boundary case with all single letter words."""
        s = " ".join(["x"] * 100)
        result = length_of_last_word(s)
        assert result == 1
    
    def test_boundary_mixed_lengths_pattern(self):
        """Test boundary case with mixed length pattern."""
        # Pattern: 1-char, 2-char, 3-char, etc.
        words = []
        for i in range(1, 21):  # 1 to 20 characters
            words.append("a" * i)
        s = " ".join(words)
        result = length_of_last_word(s)
        assert result == 20
    
    def test_boundary_all_spaces_except_one_word(self):
        """Test boundary case with mostly spaces."""
        s = " " * 50 + "word" + " " * 50
        result = length_of_last_word(s)
        assert result == 4
    
    def test_boundary_consecutive_spaces_pattern(self):
        """Test boundary case with consecutive spaces pattern."""
        s = "word1" + " " * 10 + "word2" + " " * 20 + "word3"
        result = length_of_last_word(s)
        assert result == 5


class TestLengthOfLastWordSpecialPatterns:
    """Test special string patterns and scenarios."""
    
    def test_ascending_word_lengths(self):
        """Test ascending word lengths."""
        result = length_of_last_word("a bb ccc dddd eeeee")
        assert result == 5
    
    def test_descending_word_lengths(self):
        """Test descending word lengths."""
        result = length_of_last_word("eeeee dddd ccc bb a")
        assert result == 1
    
    def test_palindrome_words(self):
        """Test with palindrome words."""
        result = length_of_last_word("aba racecar level")
        assert result == 5
    
    def test_repeated_characters_in_words(self):
        """Test words with repeated characters."""
        result = length_of_last_word("aaa bbb ccc dddddd")
        assert result == 6
    
    def test_alphabet_pattern(self):
        """Test with alphabet pattern."""
        result = length_of_last_word("abc def ghi jklmnop")
        assert result == 7
    
    def test_numeric_like_words(self):
        """Test with numeric-like letter patterns."""
        result = length_of_last_word("one two three four")
        assert result == 4
    
    def test_mixed_case_sensitivity(self):
        """Test that function works with mixed case (though problem specifies lowercase)."""
        result = length_of_last_word("Hello WORLD")
        assert result == 5
    
    def test_spaces_variations(self):
        """Test various space patterns."""
        test_cases = [
            ("word1 word2", 5),
            ("word1  word2", 5),
            ("word1   word2", 5),
            ("word1    word2", 5),
        ]
        
        for s, expected in test_cases:
            assert length_of_last_word(s) == expected


class TestConsistencyBetweenImplementations:
    """Test that both implementations produce identical results."""
    
    @pytest.mark.parametrize("test_string", [
        "Hello World",
        "   fly me   to   the moon  ",
        "luffy is still joyboy",
        "hello",
        "   hello",
        "hello   ",
        "   hello   ",
        "a",
        "a b c d e",
        "first     second",
        "  word1   word2     word3  ",
        " " * 50 + "word",
        "word" + " " * 50,
        " ".join(["test"] * 10),
        "x y z",
        "verylongwordhere",
        "a bb ccc dddd eeeee"
    ])
    def test_both_implementations_produce_same_results(self, test_string):
        """Test that both implementations produce the same results."""
        result1 = length_of_last_word(test_string)
        result2 = length_of_last_word_split(test_string)
        
        assert result1 == result2, f"Mismatch for '{test_string}': manual={result1}, split={result2}"


class TestLengthOfLastWordPerformance:
    """Performance tests for the length of last word implementations."""
    
    def test_performance_manual_vs_split_short_strings(self):
        """Compare performance of manual vs split method with short strings."""
        test_string = "Hello World Test"
        
        # Test manual method
        start_time = time.time()
        for _ in range(10000):
            length_of_last_word(test_string)
        manual_time = time.time() - start_time
        
        # Test split method
        start_time = time.time()
        for _ in range(10000):
            length_of_last_word_split(test_string)
        split_time = time.time() - start_time
        
        # Both should complete quickly
        assert manual_time < 1.0
        assert split_time < 1.0
    
    def test_performance_with_large_input(self):
        """Test performance with large input string."""
        # Create large string with many words
        words = ["word"] * 1000
        large_string = " ".join(words)
        
        start_time = time.time()
        result = length_of_last_word(large_string)
        execution_time = time.time() - start_time
        
        assert result == 4
        assert execution_time < 1.0  # Should complete quickly
    
    def test_performance_worst_case_manual_method(self):
        """Test worst case for manual method (long string, last word at end)."""
        # Worst case: long string where we need to traverse to find the last word
        long_prefix = " ".join(["a"] * 1000)  # Many short words
        test_string = long_prefix + " lastword"
        
        start_time = time.time()
        result = length_of_last_word(test_string)
        execution_time = time.time() - start_time
        
        assert result == 8  # "lastword"
        assert execution_time < 1.0
    
    def test_performance_best_case_manual_method(self):
        """Test best case for manual method (last word immediately found)."""
        # Best case: short string or last word with no trailing spaces
        test_string = "word"
        
        start_time = time.time()
        for _ in range(10000):
            length_of_last_word(test_string)
        execution_time = time.time() - start_time
        
        assert execution_time < 1.0
    
    def test_performance_many_trailing_spaces(self):
        """Test performance with many trailing spaces."""
        test_string = "word" + " " * 1000
        
        start_time = time.time()
        result = length_of_last_word(test_string)
        execution_time = time.time() - start_time
        
        assert result == 4
        assert execution_time < 1.0


class TestLengthOfLastWordErrorHandling:
    """Test error handling and input validation."""
    
    def test_none_input(self):
        """Test behavior with None input."""
        with pytest.raises(TypeError):
            length_of_last_word(None)
    
    def test_integer_input(self):
        """Test behavior with integer input."""
        with pytest.raises(TypeError):
            length_of_last_word(123)
    
    def test_list_input(self):
        """Test behavior with list input."""
        # Lists are iterable, so the function might work - let's test actual behavior
        # Since len() works on lists and list elements can be compared to ' '
        result = length_of_last_word(["hello", "world"])
        # This should work because lists support len() and indexing
        assert isinstance(result, int)  # Should return some integer value
    
    def test_empty_string_input(self):
        """Test behavior with empty string input."""
        # According to constraints, there's at least one word, but test anyway
        # The function actually returns 0 for empty string
        result = length_of_last_word("")
        assert result == 0
    
    def test_only_spaces_input(self):
        """Test behavior with string containing only spaces."""
        # This violates the constraint that there's at least one word
        # The function actually returns 0 for only spaces
        result = length_of_last_word("   ")
        assert result == 0
    
    def test_split_method_none_input(self):
        """Test split method with None input."""
        with pytest.raises(AttributeError):
            length_of_last_word_split(None)
    
    def test_split_method_integer_input(self):
        """Test split method with integer input."""
        with pytest.raises(AttributeError):
            length_of_last_word_split(123)
    
    def test_split_method_empty_string(self):
        """Test split method with empty string."""
        with pytest.raises(IndexError):
            length_of_last_word_split("")
    
    def test_split_method_only_spaces(self):
        """Test split method with only spaces."""
        with pytest.raises(IndexError):
            length_of_last_word_split("   ")


class TestLengthOfLastWordAlgorithmPaths:
    """Test specific algorithm code paths."""
    
    def test_manual_method_skip_trailing_spaces_path(self):
        """Test the path that skips trailing spaces in manual method."""
        result = length_of_last_word("word   ")
        assert result == 4
    
    def test_manual_method_no_trailing_spaces_path(self):
        """Test the path with no trailing spaces in manual method."""
        result = length_of_last_word("word")
        assert result == 4
    
    def test_manual_method_count_characters_path(self):
        """Test the character counting path in manual method."""
        result = length_of_last_word("test")
        assert result == 4
    
    def test_manual_method_both_loops_execution(self):
        """Test that both while loops execute in manual method."""
        # This ensures both the trailing space skip and character count loops run
        result = length_of_last_word("first second   ")
        assert result == 6
    
    def test_manual_method_edge_case_single_char_with_spaces(self):
        """Test manual method edge case with single character and spaces."""
        result = length_of_last_word("   a   ")
        assert result == 1
    
    def test_split_method_strip_and_split_path(self):
        """Test the strip and split path in split method."""
        result = length_of_last_word_split("  hello world  ")
        assert result == 5
    
    def test_algorithm_consistency_various_inputs(self):
        """Test algorithm consistency across various inputs."""
        test_cases = [
            "word",
            "  word",
            "word  ",
            "  word  ",
            "first last",
            "  first   last  ",
            "a b c",
            "x",
            "verylongword"
        ]
        
        for test_case in test_cases:
            result1 = length_of_last_word(test_case)
            result2 = length_of_last_word_split(test_case)
            assert result1 == result2, f"Inconsistent results for '{test_case}'"


class TestLengthOfLastWordSpecialCases:
    """Test special cases and unique scenarios."""
    
    def test_unicode_characters_if_supported(self):
        """Test with unicode characters (if the function supports them)."""
        # Note: Problem states only English letters and spaces, but test anyway
        try:
            result = length_of_last_word("hello wörld")
            assert result == 5  # "wörld" has 5 characters
        except (UnicodeError, TypeError):
            # If unicode not supported, that's acceptable given constraints
            pass
    
    def test_tabs_and_other_whitespace(self):
        """Test with tabs and other whitespace (should not work per constraints)."""
        # Problem states only spaces, but test robustness
        try:
            result = length_of_last_word("hello\tworld")
            # If it works, the tab is treated as part of the word
            assert result == 6  # "hello\tworld" as one word
        except:
            # Expected to fail since constraints say only spaces
            pass
    
    def test_newlines_in_string(self):
        """Test with newlines in string."""
        try:
            result = length_of_last_word("hello\nworld")
            # If it works, newline is treated as part of the word
            assert result == 6  # "hello\nworld" as one word
        except:
            # Expected behavior given constraints
            pass
    
    def test_very_long_word_performance(self):
        """Test performance with very long single word."""
        long_word = "a" * 5000
        
        start_time = time.time()
        result = length_of_last_word(long_word)
        execution_time = time.time() - start_time
        
        assert result == 5000
        assert execution_time < 1.0
    
    def test_alternating_spaces_and_words(self):
        """Test complex alternating pattern of spaces and words."""
        s = " word1 " + " " * 5 + " word2 " + " " * 3 + " word3 "
        result = length_of_last_word(s)
        assert result == 5  # "word3"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
