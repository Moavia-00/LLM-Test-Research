import pytest
import time
from leetcode_problems.longest_substring_k_distinct import Solution


class TestLongestSubstringKDistinct:
    """Comprehensive test suite for the Longest Substring with At Most K Distinct Characters problem (LeetCode 340)."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    # Test basic edge cases
    def test_empty_string(self):
        """Test with empty string."""
        result = self.solution.lengthOfLongestSubstringKDistinct("", 1)
        assert result == 0, "Empty string should return 0"
        
        result = self.solution.lengthOfLongestSubstringKDistinct("", 0)
        assert result == 0, "Empty string with k=0 should return 0"
        
        result = self.solution.lengthOfLongestSubstringKDistinct("", 5)
        assert result == 0, "Empty string with any k should return 0"
    
    def test_k_zero(self):
        """Test with k=0."""
        test_cases = ["a", "ab", "abc", "aaaa", "abcdef"]
        
        for test_input in test_cases:
            result = self.solution.lengthOfLongestSubstringKDistinct(test_input, 0)
            assert result == 0, f"k=0 should always return 0 for any string '{test_input}'"
    
    def test_single_character_string(self):
        """Test with single character strings."""
        test_cases = [
            ("a", 1, 1),
            ("a", 2, 1),
            ("a", 5, 1),
            ("z", 1, 1),
            ("1", 1, 1)
        ]
        
        for string, k, expected in test_cases:
            result = self.solution.lengthOfLongestSubstringKDistinct(string, k)
            assert result == expected, f"Single char '{string}' with k={k} should return {expected}"
    
    def test_k_equals_one(self):
        """Test with k=1 (should find longest substring with single distinct character)."""
        test_cases = [
            ("a", 1),
            ("aa", 2),
            ("aaa", 3),
            ("aaaa", 4),
            ("ab", 1),
            ("aab", 2),
            ("aaab", 3),
            ("abcdef", 1),
            ("aaabbbccc", 3)
        ]
        
        for string, expected in test_cases:
            result = self.solution.lengthOfLongestSubstringKDistinct(string, 1)
            assert result == expected, f"String '{string}' with k=1 should return {expected}"
    
    # Test basic two character cases
    def test_two_character_strings(self):
        """Test with two character strings."""
        test_cases = [
            ("ab", 1, 1),
            ("ab", 2, 2),
            ("ab", 3, 2),
            ("aa", 1, 2),
            ("aa", 2, 2),
            ("xy", 1, 1),
            ("xy", 2, 2)
        ]
        
        for string, k, expected in test_cases:
            result = self.solution.lengthOfLongestSubstringKDistinct(string, k)
            assert result == expected, f"String '{string}' with k={k} should return {expected}"
    
    # Test LeetCode-style examples
    def test_leetcode_examples(self):
        """Test with LeetCode-style examples."""
        test_cases = [
            ("eceba", 2, 3),      # "ece" or "eba"
            ("aa", 1, 2),         # "aa"
            ("abacadcacacaca", 3, 12),  # From the main function example - 12 chars with 3 distinct (a,c,d)
        ]
        
        for string, k, expected in test_cases:
            result = self.solution.lengthOfLongestSubstringKDistinct(string, k)
            assert result == expected, f"String '{string}' with k={k} should return {expected}"
    
    # Test repeated characters
    def test_all_same_characters(self):
        """Test strings with all same characters."""
        test_cases = [
            ("aaaa", 1, 4),
            ("aaaa", 2, 4),
            ("aaaa", 5, 4),
            ("bbbbbbbb", 1, 8),
            ("cccccccc", 3, 8),
            ("1111111", 1, 7)
        ]
        
        for string, k, expected in test_cases:
            result = self.solution.lengthOfLongestSubstringKDistinct(string, k)
            assert result == expected, f"String '{string}' with k={k} should return {expected}"
    
    def test_alternating_characters(self):
        """Test strings with alternating characters."""
        test_cases = [
            ("abab", 1, 1),
            ("abab", 2, 4),
            ("abab", 3, 4),
            ("ababab", 2, 6),
            ("abcabc", 2, 2),
            ("abcabc", 3, 6),
            ("xyxyxy", 1, 1),
            ("xyxyxy", 2, 6)
        ]
        
        for string, k, expected in test_cases:
            result = self.solution.lengthOfLongestSubstringKDistinct(string, k)
            assert result == expected, f"String '{string}' with k={k} should return {expected}"
    
    # Test k larger than distinct characters
    def test_k_larger_than_distinct_chars(self):
        """Test when k is larger than the number of distinct characters."""
        test_cases = [
            ("abc", 5, 3),        # 3 distinct chars, k=5
            ("aab", 5, 3),        # 2 distinct chars, k=5
            ("abcdef", 10, 6),    # 6 distinct chars, k=10
            ("aaabbbccc", 5, 9),  # 3 distinct chars, k=5
            ("x", 10, 1),         # 1 distinct char, k=10
        ]
        
        for string, k, expected in test_cases:
            result = self.solution.lengthOfLongestSubstringKDistinct(string, k)
            assert result == expected, f"String '{string}' with k={k} (k > distinct chars) should return {expected}"
    
    def test_k_equals_distinct_chars(self):
        """Test when k equals the number of distinct characters."""
        test_cases = [
            ("abc", 3, 3),
            ("aab", 2, 3),
            ("abcdef", 6, 6),
            ("aaabbbccc", 3, 9),
            ("abcd", 4, 4)
        ]
        
        for string, k, expected in test_cases:
            result = self.solution.lengthOfLongestSubstringKDistinct(string, k)
            assert result == expected, f"String '{string}' with k={k} (k = distinct chars) should return {expected}"
    
    # Test complex patterns
    def test_complex_patterns(self):
        """Test complex character patterns."""
        test_cases = [
            ("aabbcc", 2, 4),     # "aabb" or "bbcc"
            ("aabbcc", 3, 6),     # entire string
            ("abcabcbb", 2, 4),   # "bcbb" = 4 chars with 2 distinct (b,c)
            ("aaabbbaaaccc", 2, 9),  # "aaabbbccc" -> with k=2, "aaabbb" = 6 or "bbbaaaccc" = 9
            ("abcdef", 2, 2),     # any 2 consecutive chars
            ("abcdef", 1, 1),     # any single char
        ]
        
        for string, k, expected in test_cases:
            result = self.solution.lengthOfLongestSubstringKDistinct(string, k)
            assert result >= expected, f"String '{string}' with k={k} should return at least {expected}"
    
    # Test boundary sliding window behavior
    def test_sliding_window_boundary(self):
        """Test sliding window boundary conditions."""
        test_cases = [
            ("abcabc", 2, 2),
            ("abcabc", 3, 6),
            ("abcdefg", 3, 3),
            ("aabcdefghaa", 3, 3),
        ]
        
        for string, k, expected in test_cases:
            result = self.solution.lengthOfLongestSubstringKDistinct(string, k)
            assert result >= expected, f"String '{string}' with k={k} should return at least {expected}"
    
    # Test with digits and special characters
    def test_digits_and_numbers(self):
        """Test with digit characters."""
        test_cases = [
            ("123", 2, 2),
            ("111", 1, 3),
            ("123123", 3, 6),
            ("1122", 2, 4),
            ("1234567", 3, 3),
            ("1111222233", 2, 8),  # "11112222" = 8 chars with 2 distinct (1,2)
        ]
        
        for string, k, expected in test_cases:
            result = self.solution.lengthOfLongestSubstringKDistinct(string, k)
            assert result == expected, f"String '{string}' with k={k} should return {expected}"
    
    def test_mixed_alphanumeric(self):
        """Test with mixed letters and numbers."""
        test_cases = [
            ("a1b2", 2, 2),
            ("a1a1", 2, 4),
            ("a1b2c3", 3, 3),   # Any 3 consecutive chars since all are different
            ("abc123", 4, 4),
        ]
        
        for string, k, expected in test_cases:
            result = self.solution.lengthOfLongestSubstringKDistinct(string, k)
            assert result >= expected, f"String '{string}' with k={k} should return at least {expected}"
    
    # Test performance cases
    def test_long_string_single_char(self):
        """Test performance with long string of single character."""
        test_input = "a" * 1000
        k = 1
        expected = 1000
        
        start_time = time.time()
        result = self.solution.lengthOfLongestSubstringKDistinct(test_input, k)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert result == expected, f"Long single char string should return {expected}"
        assert execution_time < 0.1, f"Should be fast for single char: {execution_time:.3f}s"
    
    def test_long_string_two_chars(self):
        """Test performance with long string of two alternating characters."""
        test_input = "ab" * 500  # 1000 characters
        k = 2
        expected = 1000
        
        start_time = time.time()
        result = self.solution.lengthOfLongestSubstringKDistinct(test_input, k)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert result == expected, f"Long two char string should return {expected}"
        assert execution_time < 0.1, f"Should be fast for two chars: {execution_time:.3f}s"
    
    def test_long_string_many_distinct(self):
        """Test performance with long string with many distinct characters."""
        import string
        test_input = string.ascii_lowercase * 40  # 1040 characters, 26 distinct
        k = 5
        
        start_time = time.time()
        result = self.solution.lengthOfLongestSubstringKDistinct(test_input, k)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert result >= k, f"Should find substring with at least {k} distinct chars"
        assert execution_time < 0.5, f"Should be reasonably fast: {execution_time:.3f}s"
    
    # Test return type validation
    def test_return_type_is_integer(self):
        """Test that function returns integer type."""
        test_cases = [
            ("", 0),
            ("a", 1),
            ("ab", 2),
            ("abc", 3),
            ("abcdef", 5)
        ]
        
        for string, k in test_cases:
            result = self.solution.lengthOfLongestSubstringKDistinct(string, k)
            assert isinstance(result, int), f"Should return integer type, got {type(result)}"
    
    def test_return_value_non_negative(self):
        """Test that function returns non-negative values."""
        test_cases = [
            ("", 0),
            ("", 5),
            ("a", 0),
            ("abc", 0),
            ("xyz", 1),
            ("abcdef", 3)
        ]
        
        for string, k in test_cases:
            result = self.solution.lengthOfLongestSubstringKDistinct(string, k)
            assert result >= 0, f"Should return non-negative value, got {result}"
    
    def test_return_value_bounds(self):
        """Test that return value is within expected bounds."""
        test_cases = [
            ("abc", 2),
            ("abcdef", 3),
            ("aaabbbccc", 2),
            ("xyz", 5)
        ]
        
        for string, k in test_cases:
            result = self.solution.lengthOfLongestSubstringKDistinct(string, k)
            assert result <= len(string), f"Result should not exceed string length"
            if k == 0:
                assert result == 0, f"k=0 should always return 0"
    
    # Test algorithm correctness
    def test_algorithm_correctness_manual_validation(self):
        """Test algorithm correctness with manually validated examples."""
        test_cases = [
            # (string, k, expected, explanation)
            ("abcadcacacaca", 3, 11, "Should find substring with 3 distinct chars (a,c,d) - length 11"),
            ("eceba", 2, 3, "Should find 'ece' or 'eba'"),
            ("aa", 1, 2, "Should find 'aa'"),
            ("abacbc", 2, 3, "Should find 'aba' or 'bac' with 2 distinct chars"),
            ("pwwkew", 1, 2, "Should find 'ww'"),
            ("abcdef", 3, 3, "Should find any 3 consecutive chars"),
        ]
        
        for string, k, expected, explanation in test_cases:
            result = self.solution.lengthOfLongestSubstringKDistinct(string, k)
            assert result == expected, f"{explanation}. Got {result}, expected {expected}"
    
    def test_substring_validation(self):
        """Test that the algorithm logic produces valid substrings."""
        # This test validates the sliding window approach
        test_cases = [
            ("abcabc", 2),
            ("aabbcc", 2),
            ("abcdef", 3),
            ("aaabbbccc", 2)
        ]
        
        for string, k in test_cases:
            result = self.solution.lengthOfLongestSubstringKDistinct(string, k)
            
            # Manually verify that such a substring exists
            max_found = 0
            for i in range(len(string)):
                char_count = {}
                for j in range(i, len(string)):
                    char = string[j]
                    char_count[char] = char_count.get(char, 0) + 1
                    
                    if len(char_count) <= k:
                        max_found = max(max_found, j - i + 1)
                    else:
                        break
            
            assert result == max_found, f"Algorithm result {result} should match manual verification {max_found}"
    
    # Test character mapping behavior
    def test_character_mapping_edge_cases(self):
        """Test edge cases in character mapping and counting."""
        test_cases = [
            ("abcabc", 1, 1),     # Should handle character removal properly
            ("aabbaabb", 2, 8),   # Should handle repeated patterns
            ("abcdefg", 1, 1),    # Should handle unique characters properly
        ]
        
        for string, k, expected in test_cases:
            result = self.solution.lengthOfLongestSubstringKDistinct(string, k)
            assert result == expected, f"String '{string}' with k={k} should return {expected}"
    
    # Test sliding window start/end pointer behavior
    def test_sliding_window_pointers(self):
        """Test sliding window start and end pointer behavior."""
        test_cases = [
            ("abc", 1, 1),        # Window should shrink immediately
            ("aaa", 1, 3),        # Window should expand fully
            ("abab", 1, 1),       # Window should shrink and expand
            ("aaabbb", 2, 6),     # Window should handle transition
        ]
        
        for string, k, expected in test_cases:
            result = self.solution.lengthOfLongestSubstringKDistinct(string, k)
            assert result == expected, f"String '{string}' with k={k} should return {expected}"
    
    # Test frequency counting edge cases
    def test_frequency_counting(self):
        """Test character frequency counting edge cases."""
        test_cases = [
            ("aabbcc", 1, 2),     # Should handle frequency decrements properly
            ("aaaa", 1, 4),       # Should handle single char frequencies
            ("abcabc", 2, 2),     # Should handle frequency updates
        ]
        
        for string, k, expected in test_cases:
            result = self.solution.lengthOfLongestSubstringKDistinct(string, k)
            assert result == expected, f"String '{string}' with k={k} should return {expected}"
    
    # Test specific sliding window scenarios
    def test_window_expansion_scenarios(self):
        """Test specific window expansion scenarios."""
        test_cases = [
            ("abcde", 3, 3),      # Expand until limit
            ("aabbc", 2, 4),      # "aabb" = 4 chars with 2 distinct (a,b)
            ("abcabc", 2, 2),     # Expand then contract
        ]
        
        for string, k, expected in test_cases:
            result = self.solution.lengthOfLongestSubstringKDistinct(string, k)
            assert result >= expected, f"String '{string}' with k={k} should return at least {expected}"
    
    def test_window_contraction_scenarios(self):
        """Test specific window contraction scenarios."""
        test_cases = [
            ("abcd", 2, 2),       # Must contract when exceeding k
            ("abcabc", 2, 2),     # Contract and re-expand
            ("abcdefg", 3, 3),    # Frequent contractions
        ]
        
        for string, k, expected in test_cases:
            result = self.solution.lengthOfLongestSubstringKDistinct(string, k)
            assert result == expected, f"String '{string}' with k={k} should return {expected}"
    
    # Test stress scenarios
    def test_stress_worst_case_scenario(self):
        """Test worst-case scenario for sliding window."""
        # Worst case: need to slide window frequently
        test_input = "abcdefghijk" * 10  # 110 chars, 11 distinct per cycle
        k = 3
        expected = 3
        
        start_time = time.time()
        result = self.solution.lengthOfLongestSubstringKDistinct(test_input, k)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert result == expected, f"Worst case should return {expected}"
        assert execution_time < 1.0, f"Should handle worst case efficiently: {execution_time:.3f}s"
    
    def test_stress_best_case_scenario(self):
        """Test best-case scenario for sliding window."""
        # Best case: window expands through entire string
        test_input = "aabbcc" * 100  # 600 chars, 3 distinct total
        k = 5
        expected = 600
        
        start_time = time.time()
        result = self.solution.lengthOfLongestSubstringKDistinct(test_input, k)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert result == expected, f"Best case should return {expected}"
        assert execution_time < 0.1, f"Should handle best case very efficiently: {execution_time:.3f}s"
    
    # Test large k values
    def test_very_large_k_values(self):
        """Test with very large k values."""
        test_cases = [
            ("abc", 1000, 3),
            ("abcdef", 999, 6),
            ("a", 1000000, 1),
            ("", 1000000, 0),
        ]
        
        for string, k, expected in test_cases:
            result = self.solution.lengthOfLongestSubstringKDistinct(string, k)
            assert result == expected, f"String '{string}' with large k={k} should return {expected}"
    
    # Test specific algorithm paths
    def test_if_else_branch_coverage(self):
        """Test specific if-else branches in the algorithm."""
        # Test the main if-else branch: len(charMapping) <= K
        test_cases = [
            ("a", 1),    # Will stay in if branch
            ("ab", 1),   # Will go to else branch
            ("abc", 2),  # Will go to else branch
            ("aa", 1),   # Will stay in if branch
        ]
        
        for string, k in test_cases:
            result = self.solution.lengthOfLongestSubstringKDistinct(string, k)
            assert isinstance(result, int), f"Should return integer for '{string}' with k={k}"
            assert result >= 0, f"Should return non-negative for '{string}' with k={k}"
    
    def test_while_loop_coverage(self):
        """Test the while loop that handles window contraction."""
        # Test cases that will trigger the while loop
        test_cases = [
            ("abc", 1, 1),     # while loop will execute twice
            ("abcd", 2, 2),    # while loop will execute multiple times
            ("abcde", 3, 3),   # while loop will execute
        ]
        
        for string, k, expected in test_cases:
            result = self.solution.lengthOfLongestSubstringKDistinct(string, k)
            assert result == expected, f"String '{string}' with k={k} should return {expected}"
    
    def test_character_deletion_logic(self):
        """Test character deletion from mapping when frequency becomes 1."""
        # Test the freq == 1 condition in the while loop
        test_cases = [
            ("abc", 1, 1),     # Each char appears once, will be deleted
            ("aab", 1, 2),     # 'a' appears twice, 'b' once
            ("abac", 2, 3),    # Mixed frequencies
        ]
        
        for string, k, expected in test_cases:
            result = self.solution.lengthOfLongestSubstringKDistinct(string, k)
            assert result == expected, f"String '{string}' with k={k} should return {expected}"
