import pytest
import string
import time
from leetcode_problems.length_of_last_word import length_of_last_word, length_of_last_word_split


class TestLengthOfLastWord:
    """
    Test suite for the Length of Last Word implementation using manual approach.
    
    Tests both the manual traversal implementation and the built-in split method
    to ensure consistent behavior across different approaches.
    """
    
    def test_basic_examples_from_problem(self):
        """Test the basic examples provided in the problem statement"""
        assert length_of_last_word("Hello World") == 5
        assert length_of_last_word("   fly me   to   the moon  ") == 4
        assert length_of_last_word("luffy is still joyboy") == 6

    def test_single_word_no_spaces(self):
        """Test strings containing only a single word with no spaces"""
        assert length_of_last_word("hello") == 5
        assert length_of_last_word("a") == 1
        assert length_of_last_word("test") == 4
        assert length_of_last_word("python") == 6
        assert length_of_last_word("z") == 1

    def test_single_word_with_trailing_spaces(self):
        """Test single words with trailing spaces"""
        assert length_of_last_word("hello   ") == 5
        assert length_of_last_word("a ") == 1
        assert length_of_last_word("test    ") == 4
        assert length_of_last_word("word       ") == 4

    def test_single_word_with_leading_spaces(self):
        """Test single words with leading spaces"""
        assert length_of_last_word("   hello") == 5
        assert length_of_last_word(" a") == 1
        assert length_of_last_word("    test") == 4
        assert length_of_last_word("        word") == 4

    def test_single_word_with_leading_and_trailing_spaces(self):
        """Test single words surrounded by spaces"""
        assert length_of_last_word("   hello   ") == 5
        assert length_of_last_word(" a ") == 1
        assert length_of_last_word("    test    ") == 4
        assert length_of_last_word("  word  ") == 4

    def test_multiple_words_no_extra_spaces(self):
        """Test multiple words separated by single spaces"""
        assert length_of_last_word("hello world") == 5
        assert length_of_last_word("the quick brown fox") == 3
        assert length_of_last_word("a b c d e") == 1
        assert length_of_last_word("first second third") == 5

    def test_multiple_words_with_trailing_spaces(self):
        """Test multiple words with trailing spaces"""
        assert length_of_last_word("hello world   ") == 5
        assert length_of_last_word("the quick brown fox    ") == 3
        assert length_of_last_word("a b c d e     ") == 1
        assert length_of_last_word("first second third       ") == 5

    def test_multiple_words_with_leading_spaces(self):
        """Test multiple words with leading spaces"""
        assert length_of_last_word("   hello world") == 5
        assert length_of_last_word("    the quick brown fox") == 3
        assert length_of_last_word("     a b c d e") == 1
        assert length_of_last_word("        first second third") == 5

    def test_multiple_words_with_excessive_internal_spaces(self):
        """Test multiple words with multiple spaces between them"""
        assert length_of_last_word("hello    world") == 5
        assert length_of_last_word("the   quick   brown   fox") == 3
        assert length_of_last_word("a  b   c    d     e") == 1
        assert length_of_last_word("first     second        third") == 5

    def test_words_with_mixed_spacing_patterns(self):
        """Test complex spacing patterns combining multiple scenarios"""
        assert length_of_last_word("   hello    world   ") == 5
        assert length_of_last_word("  the   quick   brown   fox    ") == 3
        assert length_of_last_word("     a  b   c    d     e     ") == 1
        assert length_of_last_word("    first     second        third       ") == 5

    def test_very_long_words(self):
        """Test with very long individual words"""
        long_word = "a" * 1000
        assert length_of_last_word(long_word) == 1000
        assert length_of_last_word(f"short {long_word}") == 1000
        assert length_of_last_word(f"short {long_word}   ") == 1000
        assert length_of_last_word(f"   short {long_word}   ") == 1000

    def test_boundary_lengths(self):
        """Test boundary cases for string lengths"""
        # Minimum length (single character)
        assert length_of_last_word("x") == 1
        
        # Two characters
        assert length_of_last_word("ab") == 2
        assert length_of_last_word("a b") == 1
        
        # Three characters  
        assert length_of_last_word("abc") == 3
        assert length_of_last_word("a bc") == 2
        assert length_of_last_word("ab c") == 1

    def test_alphabet_characters(self):
        """Test with all alphabet characters"""
        # All lowercase letters
        alphabet_lower = string.ascii_lowercase
        assert length_of_last_word(alphabet_lower) == 26
        assert length_of_last_word(f"word {alphabet_lower}") == 26
        
        # All uppercase letters
        alphabet_upper = string.ascii_uppercase
        assert length_of_last_word(alphabet_upper) == 26
        assert length_of_last_word(f"word {alphabet_upper}") == 26
        
        # Mixed case
        mixed = "AbCdEfGh"
        assert length_of_last_word(mixed) == 8
        assert length_of_last_word(f"first {mixed}") == 8

    def test_edge_case_only_spaces_before_word(self):
        """Test cases with only spaces before the last word"""
        assert length_of_last_word("                    word") == 4
        assert length_of_last_word(" " * 100 + "test") == 4

    def test_edge_case_only_spaces_after_word(self):
        """Test cases with only spaces after the last word"""
        assert length_of_last_word("word" + " " * 100) == 4
        assert length_of_last_word("test                    ") == 4

    def test_algorithmic_correctness(self):
        """Test algorithmic correctness with specific patterns"""
        # Ensure algorithm correctly identifies word boundaries
        assert length_of_last_word("a") == 1
        assert length_of_last_word(" a") == 1
        assert length_of_last_word("a ") == 1
        assert length_of_last_word(" a ") == 1
        
        # Test with varying word lengths at the end
        assert length_of_last_word("short a") == 1
        assert length_of_last_word("short ab") == 2
        assert length_of_last_word("short abc") == 3
        assert length_of_last_word("short abcd") == 4

    def test_whitespace_handling_edge_cases(self):
        """Test edge cases for whitespace handling"""
        # Single space scenarios
        assert length_of_last_word("a b") == 1
        assert length_of_last_word("ab c") == 1
        assert length_of_last_word("abc d") == 1
        
        # Multiple space scenarios  
        assert length_of_last_word("a  b") == 1
        assert length_of_last_word("ab   c") == 1
        assert length_of_last_word("abc    d") == 1

    def test_consistent_behavior_across_implementations(self):
        """Test that both implementations return consistent results for valid inputs"""
        # Test cases that should work consistently across both implementations
        valid_test_cases = [
            "Hello World",
            "   fly me   to   the moon  ",
            "luffy is still joyboy",
            "a",
            "   hello   ",
            "hello    world",
            "single",
        ]
        
        for case in valid_test_cases:
            manual_result = length_of_last_word(case)
            split_result = length_of_last_word_split(case)
            assert manual_result == split_result, f"Results differ for '{case}': manual={manual_result}, split={split_result}"
        
        # Test edge case where implementations differ
        # Manual method returns 0 for only spaces, split method raises IndexError
        spaces_only = "   "
        manual_result = length_of_last_word(spaces_only)
        assert manual_result == 0  # Manual implementation handles gracefully
        
        with pytest.raises(IndexError):
            length_of_last_word_split(spaces_only)  # Split implementation raises error


class TestLengthOfLastWordSplit:
    """
    Test suite specifically for the split-based implementation.
    
    This tests the alternative implementation using built-in string methods
    to ensure it handles the same cases correctly.
    """
    
    def test_basic_examples_split_method(self):
        """Test basic examples using the split method"""
        assert length_of_last_word_split("Hello World") == 5
        assert length_of_last_word_split("   fly me   to   the moon  ") == 4
        assert length_of_last_word_split("luffy is still joyboy") == 6

    def test_split_method_edge_cases(self):
        """Test edge cases specific to the split method"""
        assert length_of_last_word_split("hello") == 5
        assert length_of_last_word_split("   hello   ") == 5
        assert length_of_last_word_split("a b c") == 1
        assert length_of_last_word_split("   a   b   c   ") == 1

    def test_split_method_performance(self):
        """Test performance characteristics of split method"""
        # Large string test
        large_string = "word " * 1000 + "finalword"
        result = length_of_last_word_split(large_string)
        assert result == 9
        
        # String with many spaces
        spaced_string = "   " * 1000 + "word" + "   " * 1000
        result = length_of_last_word_split(spaced_string)
        assert result == 4


class TestLengthOfLastWordPerformance:
    """
    Test suite for performance characteristics and optimization validation.
    """
    
    def test_performance_large_strings(self):
        """Test performance with large strings"""
        # Test with very long string ending in short word
        large_prefix = "word " * 10000
        test_string = large_prefix + "end"
        
        start_time = time.time()
        result = length_of_last_word(test_string)
        manual_time = time.time() - start_time
        
        assert result == 3
        
        start_time = time.time()
        result_split = length_of_last_word_split(test_string)
        split_time = time.time() - start_time
        
        assert result_split == 3
        # Both should complete in reasonable time
        assert manual_time < 1.0
        assert split_time < 1.0

    def test_performance_many_trailing_spaces(self):
        """Test performance with many trailing spaces"""
        # String with word followed by many spaces (worst case for manual method)
        test_string = "word" + " " * 10000
        
        result = length_of_last_word(test_string)
        assert result == 4
        
        result_split = length_of_last_word_split(test_string)
        assert result_split == 4

    def test_performance_optimal_case(self):
        """Test performance in optimal case (no trailing spaces)"""
        test_string = "this is a test string without trailing spaces"
        
        result = length_of_last_word(test_string)
        assert result == 6
        
        result_split = length_of_last_word_split(test_string)
        assert result_split == 6

    def test_space_complexity_validation(self):
        """Validate space complexity claims"""
        # Manual method should use O(1) space regardless of input size
        large_string = "a " * 10000 + "finalword" + " " * 1000
        
        # Both methods should handle this without memory issues
        result_manual = length_of_last_word(large_string)
        result_split = length_of_last_word_split(large_string)
        
        assert result_manual == 9
        assert result_split == 9


class TestLengthOfLastWordErrorHandling:
    """
    Test suite for error handling and edge cases that might cause failures.
    """
    
    def test_empty_string_handling(self):
        """Test behavior with empty strings"""
        # Note: According to constraints, s.length >= 1, but testing robustness
        try:
            result = length_of_last_word("")
            # If it doesn't raise an exception, it should return 0
            assert result == 0
        except (IndexError, ValueError):
            # This is also acceptable behavior for invalid input
            pass
            
        try:
            result_split = length_of_last_word_split("")
            assert result_split == 0
        except (IndexError, ValueError):
            pass

    def test_only_spaces_string(self):
        """Test strings containing only spaces"""
        # This violates the constraint "at least one word", but testing robustness
        try:
            result = length_of_last_word("   ")
            # If it handles gracefully, should return 0
            assert result == 0
        except (IndexError, ValueError):
            # Exception is acceptable for invalid input
            pass
            
        try:
            result_split = length_of_last_word_split("   ")
            assert result_split == 0
        except (IndexError, ValueError):
            pass

    def test_input_validation_robustness(self):
        """Test robustness against various input types"""
        # Test with valid inputs that are at boundary conditions
        valid_inputs = [
            "a",
            " a",
            "a ",
            " a ",
            "ab cd",
            "  ab  cd  "
        ]
        
        for test_input in valid_inputs:
            manual_result = length_of_last_word(test_input)
            split_result = length_of_last_word_split(test_input)
            assert manual_result == split_result
            assert manual_result > 0  # Should always return positive length


class TestLengthOfLastWordBoundaryConditions:
    """
    Test suite for comprehensive boundary condition testing.
    """
    
    def test_minimum_constraint_compliance(self):
        """Test compliance with minimum constraints (1 <= s.length <= 10^4)"""
        # Test minimum length (1 character)
        assert length_of_last_word("x") == 1
        assert length_of_last_word_split("x") == 1
        
        # Test near minimum length
        assert length_of_last_word("xy") == 2
        assert length_of_last_word_split("xy") == 2

    def test_maximum_constraint_compliance(self):
        """Test compliance with maximum constraint (s.length <= 10^4)"""
        # Test at maximum constraint boundary
        max_length_string = "a" * 10000
        result = length_of_last_word(max_length_string)
        assert result == 10000
        
        result_split = length_of_last_word_split(max_length_string)
        assert result_split == 10000
        
        # Test just under maximum
        near_max_string = "word " + "a" * 9995
        result = length_of_last_word(near_max_string)
        assert result == 9995

    def test_character_set_compliance(self):
        """Test compliance with character set constraints (English letters and spaces)"""
        # Test all valid characters
        all_letters = string.ascii_letters
        test_string = f"start {all_letters} end"
        
        result = length_of_last_word(test_string)
        assert result == 3
        
        # Test with mixed case in last word
        mixed_case_word = "AbCdEfGhIjKlMnOp"
        test_string = f"start {mixed_case_word}"
        
        result = length_of_last_word(test_string)
        assert result == len(mixed_case_word)

    def test_word_guarantee_compliance(self):
        """Test compliance with 'at least one word' guarantee"""
        # According to constraints, there's always at least one word
        # Test various valid scenarios
        valid_cases = [
            "word",
            " word",
            "word ",
            " word ",
            "first second",
            " first second ",
            "  first   second  "
        ]
        
        for case in valid_cases:
            result = length_of_last_word(case)
            assert result > 0, f"Should return positive length for '{case}'"
            
            result_split = length_of_last_word_split(case)
            assert result_split > 0, f"Split method should return positive length for '{case}'"


class TestLengthOfLastWordComprehensive:
    """
    Comprehensive test suite covering all code paths and integration scenarios.
    """
    
    def test_all_code_paths_manual_implementation(self):
        """Test all code paths in the manual implementation"""
        # Path 1: No trailing spaces, immediate word
        assert length_of_last_word("hello") == 5
        
        # Path 2: Trailing spaces, then word
        assert length_of_last_word("hello   ") == 5
        
        # Path 3: Multiple words, no trailing spaces
        assert length_of_last_word("hello world") == 5
        
        # Path 4: Multiple words, with trailing spaces
        assert length_of_last_word("hello world   ") == 5
        
        # Path 5: Single character word
        assert length_of_last_word("a") == 1
        assert length_of_last_word("hello a") == 1

    def test_integration_between_methods(self):
        """Test integration and consistency between both implementations"""
        # Generate comprehensive test cases
        test_scenarios = [
            ("single", 6),
            ("a b", 1),
            ("hello world", 5),
            ("   spaced   ", 6),
            ("multiple   spaces    between", 7),
            ("trailing    ", 8),
            ("   leading", 7),
            ("   both   ", 4),
            ("a" * 100, 100),
            ("short " + "b" * 50, 50)
        ]
        
        for test_input, expected_length in test_scenarios:
            manual_result = length_of_last_word(test_input)
            split_result = length_of_last_word_split(test_input)
            
            assert manual_result == expected_length
            assert split_result == expected_length
            assert manual_result == split_result

    def test_stress_testing(self):
        """Stress test both implementations"""
        # Test with various patterns
        patterns = [
            "word",
            "word ",
            " word",
            " word ",
            "first second",
            "first second ",
            " first second",
            " first second ",
            "a b c d e",
            "   a   b   c   d   e   "
        ]
        
        for pattern in patterns:
            # Scale up the pattern
            scaled_pattern = pattern * 100
            
            manual_result = length_of_last_word(scaled_pattern)
            split_result = length_of_last_word_split(scaled_pattern)
            
            assert manual_result == split_result
            assert manual_result > 0

    def test_documentation_examples_verification(self):
        """Verify all examples from the docstring work correctly"""
        # Example 1
        result = length_of_last_word("Hello World")
        assert result == 5
        
        # Example 2  
        result = length_of_last_word("   fly me   to   the moon  ")
        assert result == 4
        
        # Example 3
        result = length_of_last_word("luffy is still joyboy")  
        assert result == 6
        
        # Verify split method gives same results
        assert length_of_last_word_split("Hello World") == 5
        assert length_of_last_word_split("   fly me   to   the moon  ") == 4
        assert length_of_last_word_split("luffy is still joyboy") == 6