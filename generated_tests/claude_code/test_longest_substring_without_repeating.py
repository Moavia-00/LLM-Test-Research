import pytest
import time
import string
from leetcode_problems.longest_substring_without_repeating import (
    length_of_longest_substring, 
    length_of_longest_substring_set
)


class TestBasicFunctionalityHashMap:
    """Test basic functionality for hash map implementation."""
    
    def test_example_cases(self):
        assert length_of_longest_substring("abcabcbb") == 3
        assert length_of_longest_substring("bbbbb") == 1
        assert length_of_longest_substring("pwwkew") == 3
    
    def test_single_character(self):
        assert length_of_longest_substring("a") == 1
        assert length_of_longest_substring("z") == 1
        assert length_of_longest_substring("1") == 1
    
    def test_two_characters_unique(self):
        assert length_of_longest_substring("ab") == 2
        assert length_of_longest_substring("xy") == 2
        assert length_of_longest_substring("12") == 2
    
    def test_two_characters_repeating(self):
        assert length_of_longest_substring("aa") == 1
        assert length_of_longest_substring("bb") == 1
        assert length_of_longest_substring("11") == 1
    
    def test_all_unique_characters(self):
        assert length_of_longest_substring("abc") == 3
        assert length_of_longest_substring("abcd") == 4
        assert length_of_longest_substring("abcdef") == 6
    
    def test_all_same_characters(self):
        assert length_of_longest_substring("aaaa") == 1
        assert length_of_longest_substring("bbbb") == 1
        assert length_of_longest_substring("cccc") == 1
    
    def test_alternating_pattern(self):
        assert length_of_longest_substring("abab") == 2
        assert length_of_longest_substring("abcabc") == 3
        assert length_of_longest_substring("xyxyx") == 2
    
    def test_unique_substring_at_beginning(self):
        assert length_of_longest_substring("abcxxx") == 4
        assert length_of_longest_substring("abcdeeee") == 5
    
    def test_unique_substring_at_end(self):
        assert length_of_longest_substring("aaabcd") == 4
        assert length_of_longest_substring("xxxabc") == 4
    
    def test_unique_substring_in_middle(self):
        assert length_of_longest_substring("aabcdxxx") == 5
        assert length_of_longest_substring("xxabcdeyy") == 7


class TestBasicFunctionalitySet:
    """Test basic functionality for set implementation."""
    
    def test_example_cases(self):
        assert length_of_longest_substring_set("abcabcbb") == 3
        assert length_of_longest_substring_set("bbbbb") == 1
        assert length_of_longest_substring_set("pwwkew") == 3
    
    def test_single_character(self):
        assert length_of_longest_substring_set("a") == 1
        assert length_of_longest_substring_set("z") == 1
        assert length_of_longest_substring_set("1") == 1
    
    def test_two_characters_unique(self):
        assert length_of_longest_substring_set("ab") == 2
        assert length_of_longest_substring_set("xy") == 2
        assert length_of_longest_substring_set("12") == 2
    
    def test_two_characters_repeating(self):
        assert length_of_longest_substring_set("aa") == 1
        assert length_of_longest_substring_set("bb") == 1
        assert length_of_longest_substring_set("11") == 1
    
    def test_all_unique_characters(self):
        assert length_of_longest_substring_set("abc") == 3
        assert length_of_longest_substring_set("abcd") == 4
        assert length_of_longest_substring_set("abcdef") == 6
    
    def test_all_same_characters(self):
        assert length_of_longest_substring_set("aaaa") == 1
        assert length_of_longest_substring_set("bbbb") == 1
        assert length_of_longest_substring_set("cccc") == 1
    
    def test_alternating_pattern(self):
        assert length_of_longest_substring_set("abab") == 2
        assert length_of_longest_substring_set("abcabc") == 3
        assert length_of_longest_substring_set("xyxyx") == 2
    
    def test_unique_substring_at_beginning(self):
        assert length_of_longest_substring_set("abcxxx") == 4
        assert length_of_longest_substring_set("abcdeeee") == 5
    
    def test_unique_substring_at_end(self):
        assert length_of_longest_substring_set("aaabcd") == 4
        assert length_of_longest_substring_set("xxxabc") == 4
    
    def test_unique_substring_in_middle(self):
        assert length_of_longest_substring_set("aabcdxxx") == 5
        assert length_of_longest_substring_set("xxabcdeyy") == 7


class TestEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def test_empty_string(self):
        assert length_of_longest_substring("") == 0
        assert length_of_longest_substring_set("") == 0
    
    def test_string_length_constraints(self):
        # Test minimum length (0)
        assert length_of_longest_substring("") == 0
        assert length_of_longest_substring_set("") == 0
        
        # Test length 1
        assert length_of_longest_substring("x") == 1
        assert length_of_longest_substring_set("x") == 1
    
    def test_special_characters(self):
        assert length_of_longest_substring("!@#$%") == 5
        assert length_of_longest_substring_set("!@#$%") == 5
        
        assert length_of_longest_substring("!!@@##") == 2
        assert length_of_longest_substring_set("!!@@##") == 2
        
        assert length_of_longest_substring("!@!@!@") == 2
        assert length_of_longest_substring_set("!@!@!@") == 2
    
    def test_numeric_characters(self):
        assert length_of_longest_substring("12345") == 5
        assert length_of_longest_substring_set("12345") == 5
        
        assert length_of_longest_substring("112233") == 2
        assert length_of_longest_substring_set("112233") == 2
        
        assert length_of_longest_substring("123321") == 3
        assert length_of_longest_substring_set("123321") == 3
    
    def test_mixed_characters(self):
        assert length_of_longest_substring("a1b2c3") == 6
        assert length_of_longest_substring_set("a1b2c3") == 6
        
        assert length_of_longest_substring("a!1@b#2") == 7
        assert length_of_longest_substring_set("a!1@b#2") == 7
    
    def test_whitespace_characters(self):
        assert length_of_longest_substring("a b c") == 3
        assert length_of_longest_substring_set("a b c") == 3
        
        assert length_of_longest_substring("   ") == 1
        assert length_of_longest_substring_set("   ") == 1
        
        assert length_of_longest_substring("a  b") == 2
        assert length_of_longest_substring_set("a  b") == 2


class TestBoundaryConditions:
    """Test boundary conditions and constraints."""
    
    def test_maximum_unique_ascii_characters(self):
        # ASCII printable characters (95 unique)
        ascii_chars = ''.join(chr(i) for i in range(32, 127))
        assert length_of_longest_substring(ascii_chars) == 95
        assert length_of_longest_substring_set(ascii_chars) == 95
    
    def test_repeated_max_unique_chars(self):
        # Alphabet repeated
        alphabet = "abcdefghijklmnopqrstuvwxyz"
        repeated = alphabet * 2
        assert length_of_longest_substring(repeated) == 26
        assert length_of_longest_substring_set(repeated) == 26
    
    def test_long_string_single_unique(self):
        long_string = "a" * 1000
        assert length_of_longest_substring(long_string) == 1
        assert length_of_longest_substring_set(long_string) == 1
    
    def test_long_string_alternating(self):
        long_string = "ab" * 1000
        assert length_of_longest_substring(long_string) == 2
        assert length_of_longest_substring_set(long_string) == 2
    
    def test_sliding_window_edge_cases(self):
        # Window starts and ends at same position
        assert length_of_longest_substring("abcdefghijklmnopqrstuvwxyza") == 26
        assert length_of_longest_substring_set("abcdefghijklmnopqrstuvwxyza") == 26
        
        # Multiple resets of window
        assert length_of_longest_substring("abcabcabc") == 3
        assert length_of_longest_substring_set("abcabcabc") == 3


class TestComplexPatterns:
    """Test complex substring patterns."""
    
    def test_overlapping_unique_substrings(self):
        assert length_of_longest_substring("abcdefgabc") == 7
        assert length_of_longest_substring_set("abcdefgabc") == 7
    
    def test_nested_patterns(self):
        assert length_of_longest_substring("abcdaxyz") == 7
        assert length_of_longest_substring_set("abcdaxyz") == 7
        
        assert length_of_longest_substring("abcadefg") == 7
        assert length_of_longest_substring_set("abcadefg") == 7
    
    def test_multiple_maximal_substrings(self):
        # Multiple substrings of same max length
        assert length_of_longest_substring("abcdefxyz") == 9
        assert length_of_longest_substring_set("abcdefxyz") == 9
        
        assert length_of_longest_substring("abcxyzdef") == 9
        assert length_of_longest_substring_set("abcxyzdef") == 9
    
    def test_character_position_tracking(self):
        # Test that character positions are tracked correctly
        assert length_of_longest_substring("abba") == 2
        assert length_of_longest_substring_set("abba") == 2
        
        assert length_of_longest_substring("abcabcabc") == 3
        assert length_of_longest_substring_set("abcabcabc") == 3
    
    def test_window_shrinking_expanding(self):
        assert length_of_longest_substring("tmmzuxt") == 5
        assert length_of_longest_substring_set("tmmzuxt") == 5
        
        assert length_of_longest_substring("aab") == 2
        assert length_of_longest_substring_set("aab") == 2


class TestPerformanceConsiderations:
    """Test performance with large inputs and edge cases."""
    
    def test_large_unique_string_performance(self):
        # Large string with all unique characters
        large_unique = ''.join(chr(i) for i in range(32, 127)) * 100  # 9500 chars
        
        start_time = time.time()
        result1 = length_of_longest_substring(large_unique)
        time1 = time.time() - start_time
        
        start_time = time.time()
        result2 = length_of_longest_substring_set(large_unique)
        time2 = time.time() - start_time
        
        assert result1 == 95
        assert result2 == 95
        assert time1 < 1.0
        assert time2 < 1.0
    
    def test_large_repeating_string_performance(self):
        # Large string with repeating pattern
        large_repeating = "abc" * 5000  # 15000 chars
        
        start_time = time.time()
        result1 = length_of_longest_substring(large_repeating)
        time1 = time.time() - start_time
        
        start_time = time.time()
        result2 = length_of_longest_substring_set(large_repeating)
        time2 = time.time() - start_time
        
        assert result1 == 3
        assert result2 == 3
        assert time1 < 1.0
        assert time2 < 1.0
    
    def test_worst_case_performance(self):
        # Worst case: many unique chars followed by repeating
        worst_case = string.ascii_lowercase + "a" * 10000
        
        start_time = time.time()
        result1 = length_of_longest_substring(worst_case)
        time1 = time.time() - start_time
        
        start_time = time.time()
        result2 = length_of_longest_substring_set(worst_case)
        time2 = time.time() - start_time
        
        assert result1 == 26
        assert result2 == 26
        assert time1 < 1.0
        assert time2 < 1.0
    
    def test_alternating_large_performance(self):
        # Large alternating pattern
        large_alternating = "ab" * 10000  # 20000 chars
        
        start_time = time.time()
        result1 = length_of_longest_substring(large_alternating)
        time1 = time.time() - start_time
        
        start_time = time.time()
        result2 = length_of_longest_substring_set(large_alternating)
        time2 = time.time() - start_time
        
        assert result1 == 2
        assert result2 == 2
        assert time1 < 1.0
        assert time2 < 1.0


class TestErrorHandling:
    """Test error handling and invalid inputs."""
    
    def test_none_input(self):
        with pytest.raises(TypeError):
            length_of_longest_substring(None)
        
        with pytest.raises(TypeError):
            length_of_longest_substring_set(None)
    
    def test_non_string_input(self):
        with pytest.raises(TypeError):
            length_of_longest_substring(123)
        
        with pytest.raises(TypeError):
            length_of_longest_substring_set(123)
    
    def test_list_input_behavior(self):
        # Functions handle lists as iterables
        result1 = length_of_longest_substring([1, 2, 3])
        result2 = length_of_longest_substring_set([1, 2, 3])
        assert result1 == 3
        assert result2 == 3
    
    def test_boolean_input(self):
        with pytest.raises(TypeError):
            length_of_longest_substring(True)
        
        with pytest.raises(TypeError):
            length_of_longest_substring_set(True)


class TestAlgorithmConsistency:
    """Test that both algorithms produce consistent results."""
    
    @pytest.mark.parametrize("test_string", [
        "",
        "a",
        "ab",
        "aa",
        "abc",
        "abcabcbb",
        "bbbbb",
        "pwwkew",
        "abcdef",
        "abcabcabc",
        "tmmzuxt",
        "dvdf",
        "anviaj",
        "aab",
        "abba",
        "abcdefghijklmnopqrstuvwxyz",
        "12345",
        "!@#$%",
        "a1b2c3",
        "a b c"
    ])
    def test_both_algorithms_same_result(self, test_string):
        result1 = length_of_longest_substring(test_string)
        result2 = length_of_longest_substring_set(test_string)
        
        assert result1 == result2, f"Mismatch for '{test_string}': hashmap={result1}, set={result2}"
    
    def test_large_string_consistency(self):
        large_test = "abcdefg" * 1000 + "hijklmnop" * 500
        
        result1 = length_of_longest_substring(large_test)
        result2 = length_of_longest_substring_set(large_test)
        
        assert result1 == result2
    
    def test_random_pattern_consistency(self):
        import random
        random.seed(42)  # For reproducible results
        
        for _ in range(10):
            length = random.randint(1, 1000)
            chars = ''.join(random.choice('abcdefghij') for _ in range(length))
            
            result1 = length_of_longest_substring(chars)
            result2 = length_of_longest_substring_set(chars)
            
            assert result1 == result2, f"Mismatch for random string: {chars[:50]}..."


class TestSpecificAlgorithmBehavior:
    """Test specific behaviors of each algorithm."""
    
    def test_hashmap_character_position_update(self):
        # Test that hashmap correctly updates character positions
        result = length_of_longest_substring("abcabcabc")
        assert result == 3
        
        # Complex case where position tracking matters
        result = length_of_longest_substring("abcdefghba")
        assert result == 8
    
    def test_set_shrinking_window_behavior(self):
        # Test that set correctly shrinks window
        result = length_of_longest_substring_set("abcabcabc")
        assert result == 3
        
        # Test window shrinking with multiple removals
        result = length_of_longest_substring_set("abcdefga")
        assert result == 7
    
    def test_edge_case_single_repeat(self):
        # Single character repeat at different positions
        assert length_of_longest_substring("abca") == 3
        assert length_of_longest_substring_set("abca") == 3
        
        assert length_of_longest_substring("abcda") == 4
        assert length_of_longest_substring_set("abcda") == 4


class TestRegressionCases:
    """Test cases to prevent regression bugs."""
    
    def test_empty_result_cases(self):
        # Cases that should return 0
        assert length_of_longest_substring("") == 0
        assert length_of_longest_substring_set("") == 0
    
    def test_single_character_result_cases(self):
        # Cases that should return 1
        test_cases = ["a", "aa", "aaa", "bbb", "111", "!!!"]
        
        for case in test_cases:
            if len(case) > 0:
                assert length_of_longest_substring(case) == 1
                assert length_of_longest_substring_set(case) == 1
    
    def test_full_string_unique_cases(self):
        # Cases where entire string is unique
        test_cases = ["abc", "123", "!@#", "abcdef"]
        
        for case in test_cases:
            expected = len(case)
            assert length_of_longest_substring(case) == expected
            assert length_of_longest_substring_set(case) == expected
    
    def test_known_tricky_cases(self):
        # Cases that have caused issues in similar algorithms
        tricky_cases = [
            ("abcabcabc", 3),
            ("pwwkew", 3),
            ("bbbbb", 1),
            ("abcabcbb", 3),
            ("", 0),
            ("au", 2),
            ("aab", 2),
            ("dvdf", 3)
        ]
        
        for test_string, expected in tricky_cases:
            assert length_of_longest_substring(test_string) == expected
            assert length_of_longest_substring_set(test_string) == expected


if __name__ == "__main__":
    pytest.main([__file__, "-v"])