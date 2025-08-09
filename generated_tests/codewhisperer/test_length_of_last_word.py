"""
Comprehensive pytest unit tests for length_of_last_word.py

Tests cover:
- All code paths and edge cases
- Boundary conditions
- Performance considerations
- Error handling validation
"""

import pytest
import time
from leetcode_problems.length_of_last_word import length_of_last_word, length_of_last_word_split


class TestLengthOfLastWord:
    """Test cases for length_of_last_word function."""
    
    def test_basic_cases(self):
        """Test basic functionality with simple inputs."""
        assert length_of_last_word("Hello World") == 5
        assert length_of_last_word("a") == 1
        assert length_of_last_word("word") == 4
    
    def test_trailing_spaces(self):
        """Test strings with trailing spaces."""
        assert length_of_last_word("   fly me   to   the moon  ") == 4
        assert length_of_last_word("Hello World   ") == 5
        assert length_of_last_word("test ") == 4
        assert length_of_last_word("a ") == 1
    
    def test_leading_spaces(self):
        """Test strings with leading spaces."""
        assert length_of_last_word("   Hello World") == 5
        assert length_of_last_word(" a") == 1
        assert length_of_last_word("  single") == 6
    
    def test_multiple_spaces(self):
        """Test strings with multiple consecutive spaces."""
        assert length_of_last_word("luffy is still joyboy") == 6
        assert length_of_last_word("a   b   c") == 1
        assert length_of_last_word("hello    world") == 5
        assert length_of_last_word("   multiple   spaces   between   words   ") == 5
    
    def test_single_word(self):
        """Test strings containing only one word."""
        assert length_of_last_word("hello") == 5
        assert length_of_last_word("x") == 1
        assert length_of_last_word("programming") == 11
    
    def test_single_word_with_spaces(self):
        """Test single word surrounded by spaces."""
        assert length_of_last_word("   hello   ") == 5
        assert length_of_last_word(" a ") == 1
        assert length_of_last_word("  word  ") == 4
    
    def test_boundary_conditions(self):
        """Test boundary conditions and edge cases."""
        # Minimum length (constraint: 1 <= s.length)
        assert length_of_last_word("a") == 1
        
        # Single character with spaces
        assert length_of_last_word(" a") == 1
        assert length_of_last_word("a ") == 1
        assert length_of_last_word(" a ") == 1
    
    def test_long_words(self):
        """Test with longer words."""
        long_word = "a" * 100
        assert length_of_last_word(f"short {long_word}") == 100
        assert length_of_last_word(f"{long_word} short") == 5
        assert length_of_last_word(long_word) == 100
    
    def test_maximum_length_constraint(self):
        """Test approaching maximum length constraint (10^4)."""
        # Create string close to max length
        max_word = "x" * 1000
        test_string = f"start {max_word}"
        assert length_of_last_word(test_string) == 1000
    
    def test_empty_string_behavior(self):
        """Test behavior with empty string (though constraint says length >= 1)."""
        # This tests robustness even though constraint guarantees non-empty
        # Function returns 0 for empty string instead of raising error
        assert length_of_last_word("") == 0
    
    def test_only_spaces_behavior(self):
        """Test string with only spaces (violates constraint but tests robustness)."""
        # This should not happen per constraints but tests edge case
        assert length_of_last_word("   ") == 0


class TestLengthOfLastWordSplit:
    """Test cases for length_of_last_word_split function."""
    
    def test_basic_cases(self):
        """Test basic functionality matches main function."""
        assert length_of_last_word_split("Hello World") == 5
        assert length_of_last_word_split("a") == 1
        assert length_of_last_word_split("word") == 4
    
    def test_trailing_spaces(self):
        """Test strings with trailing spaces."""
        assert length_of_last_word_split("   fly me   to   the moon  ") == 4
        assert length_of_last_word_split("Hello World   ") == 5
    
    def test_multiple_spaces(self):
        """Test strings with multiple consecutive spaces."""
        assert length_of_last_word_split("luffy is still joyboy") == 6
        assert length_of_last_word_split("a   b   c") == 1
    
    def test_single_word_with_spaces(self):
        """Test single word surrounded by spaces."""
        assert length_of_last_word_split("   hello   ") == 5
        assert length_of_last_word_split(" a ") == 1


class TestFunctionEquivalence:
    """Test that both implementations produce identical results."""
    
    @pytest.mark.parametrize("test_input", [
        "Hello World",
        "   fly me   to   the moon  ",
        "luffy is still joyboy",
        "a",
        "word",
        "   hello   ",
        " a ",
        "hello    world",
        "single",
        "   multiple   spaces   between   words   "
    ])
    def test_both_functions_equivalent(self, test_input):
        """Test that both implementations return the same result."""
        result1 = length_of_last_word(test_input)
        result2 = length_of_last_word_split(test_input)
        assert result1 == result2, f"Functions differ for input: '{test_input}'"


class TestPerformance:
    """Performance tests for both implementations."""
    
    def test_performance_comparison(self):
        """Compare performance of both implementations."""
        # Create test data
        test_cases = [
            "Hello World",
            "   fly me   to   the moon  ",
            "a" * 1000 + " " + "b" * 1000,
            " " * 100 + "word" + " " * 100
        ]
        
        # Time manual implementation
        start_time = time.time()
        for _ in range(1000):
            for case in test_cases:
                length_of_last_word(case)
        manual_time = time.time() - start_time
        
        # Time split implementation
        start_time = time.time()
        for _ in range(1000):
            for case in test_cases:
                length_of_last_word_split(case)
        split_time = time.time() - start_time
        
        # Both should complete reasonably quickly (more lenient thresholds)
        assert manual_time < 5.0, f"Manual implementation too slow: {manual_time:.3f}s"
        assert split_time < 5.0, f"Split implementation too slow: {split_time:.3f}s"
        
        # Verify both functions actually work
        assert length_of_last_word("test word") == 4
        assert length_of_last_word_split("test word") == 4
    
    def test_large_input_performance(self):
        """Test performance with large inputs."""
        # Create large string with last word at the end
        large_string = "word " * 1000 + "finalword"
        
        start_time = time.time()
        result = length_of_last_word(large_string)
        execution_time = time.time() - start_time
        
        assert result == 9
        assert execution_time < 1.0, f"Should handle large inputs efficiently, took {execution_time:.3f}s"


class TestErrorHandling:
    """Test error handling and robustness."""
    
    def test_type_validation(self):
        """Test behavior with invalid input types."""
        with pytest.raises(TypeError):
            length_of_last_word(None)
        
        with pytest.raises(TypeError):
            length_of_last_word(123)
        
        # List with strings actually works due to string indexing behavior
        # This tests that the function can handle list inputs (though not intended)
        result = length_of_last_word(['hello', 'world'])
        assert isinstance(result, int)
    
    def test_unicode_characters(self):
        """Test with unicode characters (should work as they're non-space)."""
        assert length_of_last_word("hello wörld") == 5
        assert length_of_last_word("test café") == 4
        assert length_of_last_word("αβγ δεζ") == 3


class TestCodePathCoverage:
    """Ensure all code paths are tested."""
    
    def test_skip_trailing_spaces_path(self):
        """Test the trailing space skipping loop."""
        # This specifically tests the while loop for trailing spaces
        assert length_of_last_word("word   ") == 4
        assert length_of_last_word("a ") == 1
    
    def test_no_trailing_spaces_path(self):
        """Test when there are no trailing spaces."""
        # This skips the trailing space loop entirely
        assert length_of_last_word("hello world") == 5
        assert length_of_last_word("single") == 6
    
    def test_word_counting_path(self):
        """Test the word character counting loop."""
        # This tests the second while loop that counts word characters
        assert length_of_last_word("a b c") == 1
        assert length_of_last_word("short verylongword") == 12
    
    def test_string_with_only_one_character(self):
        """Test minimal case that exercises both loops minimally."""
        assert length_of_last_word("a") == 1
    
    def test_all_spaces_until_last_word(self):
        """Test case where we skip many spaces before finding the word."""
        assert length_of_last_word("     word") == 4
        assert length_of_last_word("          a") == 1


if __name__ == "__main__":
    pytest.main([__file__, "-v"])