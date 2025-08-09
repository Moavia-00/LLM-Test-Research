import pytest
import time
from leetcode_problems.longest_substring_k_distinct import Solution


class TestBasicFunctionality:
    """Test basic functionality and algorithm correctness."""
    
    def test_example_case(self):
        solution = Solution()
        result = solution.lengthOfLongestSubstringKDistinct("abcadcacacaca", 3)
        assert result == 11
    
    def test_single_character_string(self):
        solution = Solution()
        assert solution.lengthOfLongestSubstringKDistinct("a", 1) == 1
        assert solution.lengthOfLongestSubstringKDistinct("a", 2) == 1
        assert solution.lengthOfLongestSubstringKDistinct("a", 0) == 0
    
    def test_two_character_string(self):
        solution = Solution()
        assert solution.lengthOfLongestSubstringKDistinct("ab", 1) == 1
        assert solution.lengthOfLongestSubstringKDistinct("ab", 2) == 2
        assert solution.lengthOfLongestSubstringKDistinct("aa", 1) == 2
        assert solution.lengthOfLongestSubstringKDistinct("aa", 2) == 2
    
    def test_all_same_characters(self):
        solution = Solution()
        assert solution.lengthOfLongestSubstringKDistinct("aaaa", 1) == 4
        assert solution.lengthOfLongestSubstringKDistinct("aaaa", 2) == 4
        assert solution.lengthOfLongestSubstringKDistinct("aaaa", 3) == 4
    
    def test_all_different_characters(self):
        solution = Solution()
        assert solution.lengthOfLongestSubstringKDistinct("abcd", 1) == 1
        assert solution.lengthOfLongestSubstringKDistinct("abcd", 2) == 2
        assert solution.lengthOfLongestSubstringKDistinct("abcd", 3) == 3
        assert solution.lengthOfLongestSubstringKDistinct("abcd", 4) == 4
        assert solution.lengthOfLongestSubstringKDistinct("abcd", 5) == 4
    
    def test_repeating_pattern(self):
        solution = Solution()
        assert solution.lengthOfLongestSubstringKDistinct("abab", 2) == 4
        assert solution.lengthOfLongestSubstringKDistinct("abab", 1) == 1
        assert solution.lengthOfLongestSubstringKDistinct("abcabc", 3) == 6
        assert solution.lengthOfLongestSubstringKDistinct("abcabc", 2) == 2
    
    def test_substring_at_beginning(self):
        solution = Solution()
        assert solution.lengthOfLongestSubstringKDistinct("abcdefg", 3) == 3
        assert solution.lengthOfLongestSubstringKDistinct("aaabbbccc", 2) == 6
    
    def test_substring_at_end(self):
        solution = Solution()
        assert solution.lengthOfLongestSubstringKDistinct("abcdefaaa", 1) == 3
        assert solution.lengthOfLongestSubstringKDistinct("xyzaabbcc", 3) == 6
    
    def test_substring_in_middle(self):
        solution = Solution()
        assert solution.lengthOfLongestSubstringKDistinct("xaabbby", 2) == 5
        assert solution.lengthOfLongestSubstringKDistinct("zabcccdefg", 2) == 4


class TestEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def test_empty_string(self):
        solution = Solution()
        assert solution.lengthOfLongestSubstringKDistinct("", 0) == 0
        assert solution.lengthOfLongestSubstringKDistinct("", 1) == 0
        assert solution.lengthOfLongestSubstringKDistinct("", 5) == 0
    
    def test_k_equals_zero(self):
        solution = Solution()
        assert solution.lengthOfLongestSubstringKDistinct("abc", 0) == 0
        assert solution.lengthOfLongestSubstringKDistinct("a", 0) == 0
        assert solution.lengthOfLongestSubstringKDistinct("aaaa", 0) == 0
    
    def test_k_larger_than_distinct_chars(self):
        solution = Solution()
        assert solution.lengthOfLongestSubstringKDistinct("abc", 5) == 3
        assert solution.lengthOfLongestSubstringKDistinct("aab", 10) == 3
        assert solution.lengthOfLongestSubstringKDistinct("a", 100) == 1
    
    def test_k_equals_distinct_chars(self):
        solution = Solution()
        assert solution.lengthOfLongestSubstringKDistinct("abc", 3) == 3
        assert solution.lengthOfLongestSubstringKDistinct("aabbcc", 3) == 6
        assert solution.lengthOfLongestSubstringKDistinct("abcabc", 3) == 6
    
    def test_single_distinct_character(self):
        solution = Solution()
        assert solution.lengthOfLongestSubstringKDistinct("aaaaa", 1) == 5
        assert solution.lengthOfLongestSubstringKDistinct("aaaaa", 2) == 5
        assert solution.lengthOfLongestSubstringKDistinct("aaaaa", 0) == 0
    
    def test_alternating_characters(self):
        solution = Solution()
        assert solution.lengthOfLongestSubstringKDistinct("ababab", 2) == 6
        assert solution.lengthOfLongestSubstringKDistinct("ababab", 1) == 1
        assert solution.lengthOfLongestSubstringKDistinct("abcabcabc", 2) == 2


class TestBoundaryConditions:
    """Test boundary conditions and constraints."""
    
    def test_very_long_string_single_char(self):
        solution = Solution()
        long_string = "a" * 1000
        assert solution.lengthOfLongestSubstringKDistinct(long_string, 1) == 1000
        assert solution.lengthOfLongestSubstringKDistinct(long_string, 2) == 1000
        assert solution.lengthOfLongestSubstringKDistinct(long_string, 0) == 0
    
    def test_string_with_many_distinct_chars(self):
        solution = Solution()
        alphabet = "abcdefghijklmnopqrstuvwxyz"
        assert solution.lengthOfLongestSubstringKDistinct(alphabet, 26) == 26
        assert solution.lengthOfLongestSubstringKDistinct(alphabet, 13) == 13
        assert solution.lengthOfLongestSubstringKDistinct(alphabet, 1) == 1
    
    def test_consecutive_same_chars_then_different(self):
        solution = Solution()
        assert solution.lengthOfLongestSubstringKDistinct("aaabbbcccddd", 2) == 6
        assert solution.lengthOfLongestSubstringKDistinct("aaabbbcccddd", 3) == 9
        assert solution.lengthOfLongestSubstringKDistinct("aaabbbcccddd", 4) == 12
    
    def test_interleaved_patterns(self):
        solution = Solution()
        assert solution.lengthOfLongestSubstringKDistinct("abcabcabc", 3) == 9
        assert solution.lengthOfLongestSubstringKDistinct("abcdefabcdef", 3) == 3
        assert solution.lengthOfLongestSubstringKDistinct("aabbccaabbcc", 2) == 4


class TestSpecialCharacters:
    """Test strings with special characters and edge cases."""
    
    def test_numeric_characters(self):
        solution = Solution()
        assert solution.lengthOfLongestSubstringKDistinct("112233", 2) == 4
        assert solution.lengthOfLongestSubstringKDistinct("123456", 3) == 3
        assert solution.lengthOfLongestSubstringKDistinct("111222333", 2) == 6
    
    def test_mixed_alphanumeric(self):
        solution = Solution()
        assert solution.lengthOfLongestSubstringKDistinct("a1b2c3", 3) == 3
        assert solution.lengthOfLongestSubstringKDistinct("a1a1b2b2", 3) == 5
        assert solution.lengthOfLongestSubstringKDistinct("1a1a1a", 2) == 6
    
    def test_special_symbols(self):
        solution = Solution()
        assert solution.lengthOfLongestSubstringKDistinct("!@#!@#", 3) == 6
        assert solution.lengthOfLongestSubstringKDistinct("!@#$%", 2) == 2
        assert solution.lengthOfLongestSubstringKDistinct("!!@@##", 2) == 4
    
    def test_whitespace_characters(self):
        solution = Solution()
        assert solution.lengthOfLongestSubstringKDistinct("a b c", 2) == 3
        assert solution.lengthOfLongestSubstringKDistinct("   ", 1) == 3
        assert solution.lengthOfLongestSubstringKDistinct("a  b  c", 3) == 6


class TestComplexScenarios:
    """Test complex scenarios and patterns."""
    
    def test_sliding_window_shrinking(self):
        solution = Solution()
        assert solution.lengthOfLongestSubstringKDistinct("abcdefg", 3) == 3
        assert solution.lengthOfLongestSubstringKDistinct("abcabcabc", 2) == 2
    
    def test_multiple_valid_substrings(self):
        solution = Solution()
        assert solution.lengthOfLongestSubstringKDistinct("aabbccddee", 2) == 4
        assert solution.lengthOfLongestSubstringKDistinct("abcdabcd", 2) == 2
    
    def test_optimal_substring_at_different_positions(self):
        solution = Solution()
        assert solution.lengthOfLongestSubstringKDistinct("abcaaaadefg", 2) == 5
        assert solution.lengthOfLongestSubstringKDistinct("xyzaaabbbc", 3) == 7
    
    def test_frequency_counting_accuracy(self):
        solution = Solution()
        assert solution.lengthOfLongestSubstringKDistinct("aaabaaacaaad", 3) == 11
        assert solution.lengthOfLongestSubstringKDistinct("abcabcabcabc", 3) == 12


class TestPerformanceConsiderations:
    """Test performance with large inputs and edge cases."""
    
    def test_large_uniform_string(self):
        solution = Solution()
        large_string = "a" * 10000
        
        start_time = time.time()
        result = solution.lengthOfLongestSubstringKDistinct(large_string, 1)
        end_time = time.time()
        
        assert result == 10000
        assert end_time - start_time < 1.0
    
    def test_large_alternating_string(self):
        solution = Solution()
        large_string = "ab" * 5000
        
        start_time = time.time()
        result = solution.lengthOfLongestSubstringKDistinct(large_string, 2)
        end_time = time.time()
        
        assert result == 10000
        assert end_time - start_time < 1.0
    
    def test_large_string_small_k(self):
        solution = Solution()
        large_string = "abcdefghij" * 1000
        
        start_time = time.time()
        result = solution.lengthOfLongestSubstringKDistinct(large_string, 3)
        end_time = time.time()
        
        assert result == 3
        assert end_time - start_time < 1.0
    
    def test_large_string_large_k(self):
        solution = Solution()
        alphabet = "abcdefghijklmnopqrstuvwxyz"
        large_string = alphabet * 100
        
        start_time = time.time()
        result = solution.lengthOfLongestSubstringKDistinct(large_string, 26)
        end_time = time.time()
        
        assert result == 2600
        assert end_time - start_time < 1.0
    
    def test_worst_case_scenario(self):
        solution = Solution()
        worst_case = ""
        for i in range(1000):
            worst_case += chr(ord('a') + (i % 26))
        
        start_time = time.time()
        result = solution.lengthOfLongestSubstringKDistinct(worst_case, 13)
        end_time = time.time()
        
        assert result == 13
        assert end_time - start_time < 1.0


class TestErrorHandling:
    """Test error handling and invalid inputs."""
    
    def test_negative_k(self):
        solution = Solution()
        with pytest.raises(KeyError):
            solution.lengthOfLongestSubstringKDistinct("abc", -1)
    
    def test_none_string_input(self):
        solution = Solution()
        with pytest.raises(TypeError):
            solution.lengthOfLongestSubstringKDistinct(None, 2)
    
    def test_non_string_input(self):
        solution = Solution()
        with pytest.raises(TypeError):
            solution.lengthOfLongestSubstringKDistinct(123, 2)
    
    def test_non_integer_k(self):
        solution = Solution()
        with pytest.raises(TypeError):
            solution.lengthOfLongestSubstringKDistinct("abc", "2")
    
    def test_float_k(self):
        solution = Solution()
        result = solution.lengthOfLongestSubstringKDistinct("abc", 2.5)
        assert result == 2


class TestAlgorithmCorrectness:
    """Test algorithm correctness with known examples."""
    
    def test_leetcode_examples(self):
        solution = Solution()
        
        assert solution.lengthOfLongestSubstringKDistinct("eceba", 2) == 3
        assert solution.lengthOfLongestSubstringKDistinct("aa", 1) == 2
        assert solution.lengthOfLongestSubstringKDistinct("a", 2) == 1
        assert solution.lengthOfLongestSubstringKDistinct("bacc", 2) == 3
    
    def test_manual_trace_examples(self):
        solution = Solution()
        
        assert solution.lengthOfLongestSubstringKDistinct("araaci", 2) == 4
        assert solution.lengthOfLongestSubstringKDistinct("araaci", 1) == 2
        assert solution.lengthOfLongestSubstringKDistinct("cbbebi", 3) == 5
    
    def test_sliding_window_correctness(self):
        solution = Solution()
        
        test_cases = [
            ("pwwkew", 2, 3),  # "pww"
            ("abccde", 2, 3),  # "abc" or "ccd"
            ("anviaj", 2, 2),  # "an" or "vi"
            ("dvdf", 3, 4),    # entire string
        ]
        
        for s, k, expected in test_cases:
            result = solution.lengthOfLongestSubstringKDistinct(s, k)
            assert result == expected, f"Failed for s='{s}', k={k}: expected {expected}, got {result}"
    
    def test_character_frequency_handling(self):
        solution = Solution()
        
        assert solution.lengthOfLongestSubstringKDistinct("aabaaca", 2) == 5
        assert solution.lengthOfLongestSubstringKDistinct("abcabcbb", 2) == 4
        assert solution.lengthOfLongestSubstringKDistinct("abcabcabcabc", 1) == 1


class TestRegressionCases:
    """Test cases to prevent regression bugs."""
    
    def test_single_char_multiple_k_values(self):
        solution = Solution()
        for k in range(0, 5):
            if k == 0:
                assert solution.lengthOfLongestSubstringKDistinct("a", k) == 0
            else:
                assert solution.lengthOfLongestSubstringKDistinct("a", k) == 1
    
    def test_two_chars_various_k(self):
        solution = Solution()
        test_string = "ab"
        expected_results = [0, 1, 2, 2, 2]
        
        for k, expected in enumerate(expected_results):
            result = solution.lengthOfLongestSubstringKDistinct(test_string, k)
            assert result == expected, f"Failed for k={k}: expected {expected}, got {result}"
    
    def test_repeated_chars_edge_case(self):
        solution = Solution()
        assert solution.lengthOfLongestSubstringKDistinct("aabbaa", 1) == 2
        assert solution.lengthOfLongestSubstringKDistinct("aabbaa", 2) == 6
        assert solution.lengthOfLongestSubstringKDistinct("aabbaa", 3) == 6
    
    def test_frequency_decrement_correctness(self):
        solution = Solution()
        assert solution.lengthOfLongestSubstringKDistinct("abacbc", 3) == 6
        assert solution.lengthOfLongestSubstringKDistinct("abcdef", 1) == 1
        assert solution.lengthOfLongestSubstringKDistinct("abcabc", 2) == 2


if __name__ == "__main__":
    pytest.main([__file__, "-v"])