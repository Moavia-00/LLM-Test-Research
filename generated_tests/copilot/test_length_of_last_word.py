import pytest
import time
from leetcode_problems.length_of_last_word import length_of_last_word, length_of_last_word_split


class TestLengthOfLastWord:
    """Comprehensive test suite for the Length of Last Word problem (LeetCode 58)."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        # Both implementations to test
        self.implementations = [
            ("manual", length_of_last_word),
            ("split", length_of_last_word_split)
        ]
    
    # Test LeetCode examples
    def test_leetcode_example_1(self):
        """Test LeetCode example 1: 'Hello World' -> 5."""
        s = "Hello World"
        expected = 5
        
        for name, impl in self.implementations:
            result = impl(s)
            assert result == expected, f"{name} implementation failed for example 1"
    
    def test_leetcode_example_2(self):
        """Test LeetCode example 2: '   fly me   to   the moon  ' -> 4."""
        s = "   fly me   to   the moon  "
        expected = 4
        
        for name, impl in self.implementations:
            result = impl(s)
            assert result == expected, f"{name} implementation failed for example 2"
    
    def test_leetcode_example_3(self):
        """Test LeetCode example 3: 'luffy is still joyboy' -> 6."""
        s = "luffy is still joyboy"
        expected = 6
        
        for name, impl in self.implementations:
            result = impl(s)
            assert result == expected, f"{name} implementation failed for example 3"
    
    # Test single word cases
    def test_single_word_no_spaces(self):
        """Test string with single word and no spaces."""
        s = "hello"
        expected = 5
        
        for name, impl in self.implementations:
            result = impl(s)
            assert result == expected, f"{name} implementation failed for single word"
    
    def test_single_word_with_leading_spaces(self):
        """Test string with single word preceded by spaces."""
        s = "   hello"
        expected = 5
        
        for name, impl in self.implementations:
            result = impl(s)
            assert result == expected, f"{name} implementation failed for single word with leading spaces"
    
    def test_single_word_with_trailing_spaces(self):
        """Test string with single word followed by spaces."""
        s = "hello   "
        expected = 5
        
        for name, impl in self.implementations:
            result = impl(s)
            assert result == expected, f"{name} implementation failed for single word with trailing spaces"
    
    def test_single_word_with_both_spaces(self):
        """Test string with single word surrounded by spaces."""
        s = "   hello   "
        expected = 5
        
        for name, impl in self.implementations:
            result = impl(s)
            assert result == expected, f"{name} implementation failed for single word with both spaces"
    
    # Test single character cases
    def test_single_character_word(self):
        """Test string with single character word."""
        s = "a"
        expected = 1
        
        for name, impl in self.implementations:
            result = impl(s)
            assert result == expected, f"{name} implementation failed for single character"
    
    def test_single_character_with_spaces(self):
        """Test string with single character surrounded by spaces."""
        s = "   a   "
        expected = 1
        
        for name, impl in self.implementations:
            result = impl(s)
            assert result == expected, f"{name} implementation failed for single character with spaces"
    
    # Test multiple words
    def test_two_words_no_extra_spaces(self):
        """Test string with exactly two words separated by single space."""
        s = "hello world"
        expected = 5
        
        for name, impl in self.implementations:
            result = impl(s)
            assert result == expected, f"{name} implementation failed for two words"
    
    def test_multiple_words_single_spaces(self):
        """Test string with multiple words separated by single spaces."""
        s = "the quick brown fox"
        expected = 3  # "fox"
        
        for name, impl in self.implementations:
            result = impl(s)
            assert result == expected, f"{name} implementation failed for multiple words"
    
    def test_multiple_words_multiple_spaces(self):
        """Test string with multiple words separated by multiple spaces."""
        s = "the  quick   brown    fox"
        expected = 3  # "fox"
        
        for name, impl in self.implementations:
            result = impl(s)
            assert result == expected, f"{name} implementation failed for multiple spaces between words"
    
    # Test trailing spaces scenarios
    def test_no_trailing_spaces(self):
        """Test string with no trailing spaces."""
        s = "hello world"
        expected = 5
        
        for name, impl in self.implementations:
            result = impl(s)
            assert result == expected, f"{name} implementation failed for no trailing spaces"
    
    def test_single_trailing_space(self):
        """Test string with single trailing space."""
        s = "hello world "
        expected = 5
        
        for name, impl in self.implementations:
            result = impl(s)
            assert result == expected, f"{name} implementation failed for single trailing space"
    
    def test_multiple_trailing_spaces(self):
        """Test string with multiple trailing spaces."""
        s = "hello world     "
        expected = 5
        
        for name, impl in self.implementations:
            result = impl(s)
            assert result == expected, f"{name} implementation failed for multiple trailing spaces"
    
    def test_many_trailing_spaces(self):
        """Test string with many trailing spaces."""
        s = "test" + " " * 100
        expected = 4
        
        for name, impl in self.implementations:
            result = impl(s)
            assert result == expected, f"{name} implementation failed for many trailing spaces"
    
    # Test leading spaces scenarios
    def test_single_leading_space(self):
        """Test string with single leading space."""
        s = " hello world"
        expected = 5
        
        for name, impl in self.implementations:
            result = impl(s)
            assert result == expected, f"{name} implementation failed for single leading space"
    
    def test_multiple_leading_spaces(self):
        """Test string with multiple leading spaces."""
        s = "     hello world"
        expected = 5
        
        for name, impl in self.implementations:
            result = impl(s)
            assert result == expected, f"{name} implementation failed for multiple leading spaces"
    
    # Test mixed spacing scenarios
    def test_mixed_spacing_pattern(self):
        """Test string with complex spacing pattern."""
        s = "  hello   world   test  "
        expected = 4  # "test"
        
        for name, impl in self.implementations:
            result = impl(s)
            assert result == expected, f"{name} implementation failed for mixed spacing"
    
    def test_extreme_spacing(self):
        """Test string with extreme spacing between words."""
        s = "word1          word2               lastword"
        expected = 8  # "lastword"
        
        for name, impl in self.implementations:
            result = impl(s)
            assert result == expected, f"{name} implementation failed for extreme spacing"
    
    # Test different word lengths
    def test_very_short_last_word(self):
        """Test string where last word is very short."""
        s = "this is a very long sentence with short end a"
        expected = 1  # "a"
        
        for name, impl in self.implementations:
            result = impl(s)
            assert result == expected, f"{name} implementation failed for very short last word"
    
    def test_very_long_last_word(self):
        """Test string where last word is very long."""
        s = "short supercalifragilisticexpialidocious"
        expected = 34  # length of "supercalifragilisticexpialidocious"
        
        for name, impl in self.implementations:
            result = impl(s)
            assert result == expected, f"{name} implementation failed for very long last word"
    
    def test_progressively_longer_words(self):
        """Test string with progressively longer words."""
        s = "a bb ccc dddd eeeee"
        expected = 5  # "eeeee"
        
        for name, impl in self.implementations:
            result = impl(s)
            assert result == expected, f"{name} implementation failed for progressively longer words"
    
    def test_progressively_shorter_words(self):
        """Test string with progressively shorter words."""
        s = "eeeee dddd ccc bb a"
        expected = 1  # "a"
        
        for name, impl in self.implementations:
            result = impl(s)
            assert result == expected, f"{name} implementation failed for progressively shorter words"
    
    # Test case sensitivity and special characters
    def test_mixed_case_words(self):
        """Test string with mixed case words."""
        s = "Hello WORLD tEsT"
        expected = 4  # "tEsT"
        
        for name, impl in self.implementations:
            result = impl(s)
            assert result == expected, f"{name} implementation failed for mixed case"
    
    def test_all_uppercase_words(self):
        """Test string with all uppercase words."""
        s = "HELLO WORLD TEST"
        expected = 4  # "TEST"
        
        for name, impl in self.implementations:
            result = impl(s)
            assert result == expected, f"{name} implementation failed for uppercase words"
    
    def test_all_lowercase_words(self):
        """Test string with all lowercase words."""
        s = "hello world test"
        expected = 4  # "test"
        
        for name, impl in self.implementations:
            result = impl(s)
            assert result == expected, f"{name} implementation failed for lowercase words"
    
    # Test boundary conditions from constraints
    def test_minimum_length_string(self):
        """Test minimum length string (1 character)."""
        s = "a"
        expected = 1
        
        for name, impl in self.implementations:
            result = impl(s)
            assert result == expected, f"{name} implementation failed for minimum length"
    
    def test_near_maximum_length_string(self):
        """Test string approaching maximum length constraint."""
        # Create a string with multiple words, last word being "end"
        word = "test"
        s = " ".join([word] * 2000) + " end"  # Well under 10^4 limit
        expected = 3  # "end"
        
        for name, impl in self.implementations:
            result = impl(s)
            assert result == expected, f"{name} implementation failed for long string"
    
    # Test performance considerations
    def test_performance_with_many_trailing_spaces(self):
        """Test performance when there are many trailing spaces."""
        s = "word" + " " * 1000
        expected = 4
        
        for name, impl in self.implementations:
            start_time = time.time()
            result = impl(s)
            end_time = time.time()
            
            execution_time = end_time - start_time
            assert result == expected, f"{name} implementation failed for many trailing spaces"
            assert execution_time < 0.1, f"{name} implementation too slow: {execution_time:.3f}s"
    
    def test_performance_with_long_last_word(self):
        """Test performance with very long last word."""
        s = "short " + "a" * 1000
        expected = 1000
        
        for name, impl in self.implementations:
            start_time = time.time()
            result = impl(s)
            end_time = time.time()
            
            execution_time = end_time - start_time
            assert result == expected, f"{name} implementation failed for long last word"
            assert execution_time < 0.1, f"{name} implementation too slow: {execution_time:.3f}s"
    
    def test_performance_worst_case_manual(self):
        """Test worst case performance for manual implementation."""
        # Worst case: all spaces except first character
        s = "a" + " " * 5000
        expected = 1
        
        # Only test manual implementation for this specific case
        start_time = time.time()
        result = length_of_last_word(s)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert result == expected, "Manual implementation failed for worst case"
        assert execution_time < 0.1, f"Manual implementation too slow: {execution_time:.3f}s"
    
    # Test algorithm correctness
    def test_algorithm_correctness_complex_case(self):
        """Test algorithm correctness with complex spacing."""
        s = "   word1   word2     word3  "
        expected = 5  # "word3"
        
        for name, impl in self.implementations:
            result = impl(s)
            assert result == expected, f"{name} implementation failed for complex case"
    
    def test_algorithm_steps_manual_approach(self):
        """Test that manual approach follows correct steps."""
        s = "test   "
        
        # We can't directly test internal state, but we can test behavior
        result = length_of_last_word(s)
        assert result == 4, "Manual approach should correctly skip trailing spaces and count word"
    
    # Test edge cases with spaces
    def test_alternating_spaces_and_words(self):
        """Test string with alternating pattern of spaces and words."""
        s = " a  b   c    d     e"
        expected = 1  # "e"
        
        for name, impl in self.implementations:
            result = impl(s)
            assert result == expected, f"{name} implementation failed for alternating pattern"
    
    def test_words_with_increasing_trailing_spaces(self):
        """Test words followed by increasing number of spaces."""
        s = "a b  c   d    "
        expected = 1  # "d"
        
        for name, impl in self.implementations:
            result = impl(s)
            assert result == expected, f"{name} implementation failed for increasing spaces"
    
    # Test return type and value validation
    def test_return_type_validation(self):
        """Test that return type is always integer."""
        test_cases = [
            "a",
            "hello world",
            "   test   ",
            "single",
            "multiple words here"
        ]
        
        for name, impl in self.implementations:
            for s in test_cases:
                result = impl(s)
                assert isinstance(result, int), f"{name} implementation should return int for '{s}'"
                assert result > 0, f"{name} implementation should return positive int for '{s}'"
    
    # Test that both implementations produce same results
    def test_implementation_consistency(self):
        """Test that both implementations produce identical results."""
        test_cases = [
            "a",
            "hello",
            "hello world",
            "   hello   ",
            "  multiple   words   here  ",
            "single",
            "a b c d e f g",
            "test   ",
            "   test",
            "  word1  word2  word3  "
        ]
        
        for s in test_cases:
            manual_result = length_of_last_word(s)
            split_result = length_of_last_word_split(s)
            assert manual_result == split_result, \
                f"Implementation mismatch for '{s}': manual={manual_result}, split={split_result}"
    
    # Test specific edge cases for manual implementation
    def test_manual_implementation_edge_cases(self):
        """Test edge cases specific to manual implementation logic."""
        # Test that it correctly handles index boundaries
        test_cases = [
            ("a", 1),
            ("ab", 2),
            ("a ", 1),
            (" a", 1),
            ("  a  ", 1),
        ]
        
        for s, expected in test_cases:
            result = length_of_last_word(s)
            assert result == expected, f"Manual implementation failed for '{s}'"
    
    # Test split implementation behavior
    def test_split_implementation_behavior(self):
        """Test split implementation handles various cases correctly."""
        test_cases = [
            ("hello world", 5),
            ("   hello   world   ", 5),
            ("a", 1),
            ("   a   ", 1),
        ]
        
        for s, expected in test_cases:
            result = length_of_last_word_split(s)
            assert result == expected, f"Split implementation failed for '{s}'"
    
    # Test mathematical properties
    def test_length_properties(self):
        """Test mathematical properties of the algorithm."""
        s = "hello world test"
        result = length_of_last_word(s)
        
        # Length should be positive
        assert result > 0, "Length should be positive"
        
        # Length should not exceed total string length
        assert result <= len(s), "Length should not exceed string length"
        
        # Length should be reasonable for the last word
        words = s.strip().split()
        assert result == len(words[-1]), "Length should match actual last word length"
    
    # Test with different alphabetical patterns
    def test_alphabetical_words(self):
        """Test with alphabetical word patterns."""
        s = "apple banana cherry date elderberry"
        expected = 10  # "elderberry"
        
        for name, impl in self.implementations:
            result = impl(s)
            assert result == expected, f"{name} implementation failed for alphabetical words"
    
    def test_reverse_alphabetical_words(self):
        """Test with reverse alphabetical word patterns."""
        s = "zebra yak xenon walrus"
        expected = 6  # "walrus"
        
        for name, impl in self.implementations:
            result = impl(s)
            assert result == expected, f"{name} implementation failed for reverse alphabetical words"
    
    # Test with repeated characters
    def test_repeated_character_words(self):
        """Test words made of repeated characters."""
        s = "aaa bbbb ccccc"
        expected = 5  # "ccccc"
        
        for name, impl in self.implementations:
            result = impl(s)
            assert result == expected, f"{name} implementation failed for repeated characters"
    
    def test_all_same_character_words(self):
        """Test words that are all the same character."""
        s = "a aa aaa aaaa"
        expected = 4  # "aaaa"
        
        for name, impl in self.implementations:
            result = impl(s)
            assert result == expected, f"{name} implementation failed for same character words"
    
    # Test robustness
    def test_robustness_various_inputs(self):
        """Test robustness with various edge case inputs."""
        robust_test_cases = [
            ("word", 4),
            (" word", 4),
            ("word ", 4),
            (" word ", 4),
            ("a b", 1),
            ("a  b", 1),
            ("  a  b  ", 1),
            ("hello world", 5),
            ("x", 1)
        ]
        
        for name, impl in self.implementations:
            for s, expected in robust_test_cases:
                result = impl(s)
                assert result == expected, \
                    f"{name} implementation failed for '{s}', expected {expected}, got {result}"
