import pytest
import time
from leetcode_problems.longest_common_prefix import (
    longest_common_prefix,
    longest_common_prefix_horizontal,
    longest_common_prefix_divide_conquer,
    longest_common_prefix_trie
)


class TestLongestCommonPrefix:
    """Comprehensive test suite for the Longest Common Prefix problem (LeetCode 14)."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        # List of all functions to test
        self.functions = [
            ("vertical_scanning", longest_common_prefix),
            ("horizontal_scanning", longest_common_prefix_horizontal),
            ("divide_conquer", longest_common_prefix_divide_conquer),
            ("trie", longest_common_prefix_trie)
        ]
    
    # Test empty input cases
    def test_empty_list(self):
        """Test with empty list input."""
        for name, func in self.functions:
            result = func([])
            assert result == "", f"{name}: Empty list should return empty string"
    
    # Test single string cases
    def test_single_string_non_empty(self):
        """Test with single non-empty string."""
        test_cases = ["hello", "a", "abc", "z"]
        
        for test_str in test_cases:
            for name, func in self.functions:
                result = func([test_str])
                assert result == test_str, f"{name}: Single string '{test_str}' should return itself"
    
    def test_single_string_empty(self):
        """Test with single empty string."""
        for name, func in self.functions:
            result = func([""])
            assert result == "", f"{name}: Single empty string should return empty string"
    
    # Test LeetCode examples
    def test_leetcode_example_1(self):
        """Test LeetCode Example 1: ['flower','flow','flight'] -> 'fl'."""
        strs = ["flower", "flow", "flight"]
        expected = "fl"
        
        for name, func in self.functions:
            result = func(strs)
            assert result == expected, f"{name}: LeetCode Example 1 failed, got '{result}', expected '{expected}'"
    
    def test_leetcode_example_2(self):
        """Test LeetCode Example 2: ['dog','racecar','car'] -> ''."""
        strs = ["dog", "racecar", "car"]
        expected = ""
        
        for name, func in self.functions:
            result = func(strs)
            assert result == expected, f"{name}: LeetCode Example 2 failed, got '{result}', expected '{expected}'"
    
    # Test identical strings
    def test_identical_strings_two(self):
        """Test with two identical strings."""
        strs = ["hello", "hello"]
        expected = "hello"
        
        for name, func in self.functions:
            result = func(strs)
            assert result == expected, f"{name}: Identical strings should return the string itself"
    
    def test_identical_strings_multiple(self):
        """Test with multiple identical strings."""
        strs = ["test", "test", "test", "test"]
        expected = "test"
        
        for name, func in self.functions:
            result = func(strs)
            assert result == expected, f"{name}: Multiple identical strings should return the string itself"
    
    # Test no common prefix cases
    def test_no_common_prefix_different_first_chars(self):
        """Test strings with different first characters."""
        strs = ["apple", "banana", "cherry"]
        expected = ""
        
        for name, func in self.functions:
            result = func(strs)
            assert result == expected, f"{name}: Different first characters should return empty string"
    
    def test_no_common_prefix_single_chars(self):
        """Test single character strings with no common prefix."""
        strs = ["a", "b", "c"]
        expected = ""
        
        for name, func in self.functions:
            result = func(strs)
            assert result == expected, f"{name}: Different single characters should return empty string"
    
    # Test partial common prefix cases
    def test_partial_common_prefix_short(self):
        """Test partial common prefix (short)."""
        strs = ["car", "card", "care"]
        expected = "car"
        
        for name, func in self.functions:
            result = func(strs)
            assert result == expected, f"{name}: Should find partial common prefix 'car'"
    
    def test_partial_common_prefix_long(self):
        """Test partial common prefix (longer)."""
        strs = ["programming", "program", "progress"]
        expected = "progr"
        
        for name, func in self.functions:
            result = func(strs)
            assert result == expected, f"{name}: Should find partial common prefix 'progr'"
    
    # Test with empty strings in the mix
    def test_empty_string_in_list(self):
        """Test with empty string in the list."""
        strs = ["hello", "", "help"]
        expected = ""
        
        for name, func in self.functions:
            result = func(strs)
            assert result == expected, f"{name}: Empty string in list should result in empty prefix"
    
    def test_empty_string_at_start(self):
        """Test with empty string at the start."""
        strs = ["", "hello", "help"]
        expected = ""
        
        for name, func in self.functions:
            result = func(strs)
            assert result == expected, f"{name}: Empty string at start should result in empty prefix"
    
    def test_empty_string_at_end(self):
        """Test with empty string at the end."""
        strs = ["hello", "help", ""]
        expected = ""
        
        for name, func in self.functions:
            result = func(strs)
            assert result == expected, f"{name}: Empty string at end should result in empty prefix"
    
    def test_all_empty_strings(self):
        """Test with all empty strings."""
        strs = ["", "", ""]
        expected = ""
        
        for name, func in self.functions:
            result = func(strs)
            assert result == expected, f"{name}: All empty strings should return empty string"
    
    # Test edge cases with string lengths
    def test_very_short_strings(self):
        """Test with very short strings."""
        strs = ["a", "ab", "abc"]
        expected = "a"
        
        for name, func in self.functions:
            result = func(strs)
            assert result == expected, f"{name}: Should find common prefix 'a' in short strings"
    
    def test_strings_decreasing_length(self):
        """Test strings in decreasing length order."""
        strs = ["abcdef", "abcd", "ab", "a"]
        expected = "a"
        
        for name, func in self.functions:
            result = func(strs)
            assert result == expected, f"{name}: Should find common prefix 'a' in decreasing length strings"
    
    def test_strings_increasing_length(self):
        """Test strings in increasing length order."""
        strs = ["a", "ab", "abcd", "abcdef"]
        expected = "a"
        
        for name, func in self.functions:
            result = func(strs)
            assert result == expected, f"{name}: Should find common prefix 'a' in increasing length strings"
    
    # Test boundary character cases
    def test_single_character_common_prefix(self):
        """Test single character common prefix."""
        strs = ["a1", "a2", "a3"]
        expected = "a"
        
        for name, func in self.functions:
            result = func(strs)
            assert result == expected, f"{name}: Should find single character common prefix 'a'"
    
    def test_alphabetical_boundary_chars(self):
        """Test with alphabetical boundary characters."""
        strs = ["apple", "application", "apply"]
        expected = "appl"
        
        for name, func in self.functions:
            result = func(strs)
            assert result == expected, f"{name}: Should find common prefix 'appl'"
    
    # Test two string cases (important for horizontal scanning)
    def test_two_strings_full_prefix(self):
        """Test two strings where one is prefix of another."""
        strs = ["test", "testing"]
        expected = "test"
        
        for name, func in self.functions:
            result = func(strs)
            assert result == expected, f"{name}: Should find full prefix when one string is subset"
    
    def test_two_strings_partial_prefix(self):
        """Test two strings with partial common prefix."""
        strs = ["hello", "help"]
        expected = "hel"
        
        for name, func in self.functions:
            result = func(strs)
            assert result == expected, f"{name}: Should find partial prefix 'hel'"
    
    def test_two_strings_no_prefix(self):
        """Test two strings with no common prefix."""
        strs = ["abc", "def"]
        expected = ""
        
        for name, func in self.functions:
            result = func(strs)
            assert result == expected, f"{name}: No common prefix should return empty string"
    
    # Test specific algorithm edge cases
    def test_vertical_scanning_early_termination(self):
        """Test vertical scanning early termination."""
        # This specifically tests the condition i >= len(strs[j])
        strs = ["abc", "a"]
        expected = "a"
        result = longest_common_prefix(strs)
        assert result == expected, "Vertical scanning should handle early termination correctly"
    
    def test_horizontal_scanning_prefix_reduction(self):
        """Test horizontal scanning prefix reduction."""
        # This tests the while loop where prefix gets reduced
        strs = ["abcdef", "abc", "ab"]
        expected = "ab"
        result = longest_common_prefix_horizontal(strs)
        assert result == expected, "Horizontal scanning should reduce prefix correctly"
    
    def test_divide_conquer_single_element(self):
        """Test divide and conquer with single element base case."""
        strs = ["hello"]
        expected = "hello"
        result = longest_common_prefix_divide_conquer(strs)
        assert result == expected, "Divide and conquer should handle single element base case"
    
    def test_trie_single_child_chain(self):
        """Test trie with single child chain."""
        strs = ["abc", "abcd", "abcde"]
        expected = "abc"
        result = longest_common_prefix_trie(strs)
        assert result == expected, "Trie should handle single child chains correctly"
    
    def test_trie_branch_at_root(self):
        """Test trie with immediate branching at root."""
        strs = ["abc", "def"]
        expected = ""
        result = longest_common_prefix_trie(strs)
        assert result == expected, "Trie should handle immediate branching at root"
    
    # Test performance considerations
    def test_performance_many_strings(self):
        """Test performance with many strings."""
        # Create 100 strings with common prefix "test"
        strs = [f"test{i}" for i in range(100)]
        expected = "test"
        
        for name, func in self.functions:
            start_time = time.time()
            result = func(strs)
            end_time = time.time()
            
            execution_time = end_time - start_time
            assert result == expected, f"{name}: Should find common prefix 'test'"
            assert execution_time < 0.1, f"{name}: Should handle many strings efficiently: {execution_time:.3f}s"
    
    def test_performance_long_strings(self):
        """Test performance with long strings."""
        # Create strings with long common prefix
        base = "a" * 100
        strs = [base + "1", base + "2", base + "3"]
        expected = base
        
        for name, func in self.functions:
            start_time = time.time()
            result = func(strs)
            end_time = time.time()
            
            execution_time = end_time - start_time
            assert result == expected, f"{name}: Should find long common prefix"
            assert execution_time < 0.1, f"{name}: Should handle long strings efficiently: {execution_time:.3f}s"
    
    def test_performance_no_prefix_early_exit(self):
        """Test performance when no prefix exists (early exit)."""
        strs = ["a" + "x" * 1000, "b" + "y" * 1000, "c" + "z" * 1000]
        expected = ""
        
        for name, func in self.functions:
            start_time = time.time()
            result = func(strs)
            end_time = time.time()
            
            execution_time = end_time - start_time
            assert result == expected, f"{name}: Should return empty string quickly"
            assert execution_time < 0.1, f"{name}: Should exit early when no prefix: {execution_time:.3f}s"
    
    # Test constraint boundary conditions
    def test_maximum_array_size(self):
        """Test with maximum array size (200 strings)."""
        strs = [f"prefix{i:03d}" for i in range(200)]
        expected = "prefix"
        
        for name, func in self.functions:
            result = func(strs)
            assert result == expected, f"{name}: Should handle maximum array size (200 strings)"
    
    def test_maximum_string_length(self):
        """Test with maximum string length (200 characters)."""
        long_str = "a" * 200
        strs = [long_str, long_str[:199], long_str[:198]]
        expected = long_str[:198]
        
        for name, func in self.functions:
            result = func(strs)
            assert result == expected, f"{name}: Should handle maximum string length"
    
    def test_minimum_valid_input(self):
        """Test with minimum valid input (1 string)."""
        strs = ["a"]
        expected = "a"
        
        for name, func in self.functions:
            result = func(strs)
            assert result == expected, f"{name}: Should handle minimum valid input"
    
    # Test algorithm consistency
    def test_algorithm_consistency_comprehensive(self):
        """Test that all algorithms produce consistent results."""
        test_cases = [
            ([], ""),
            ([""], ""),
            (["hello"], "hello"),
            (["hello", "hell"], "hell"),
            (["flower", "flow", "flight"], "fl"),
            (["dog", "racecar", "car"], ""),
            (["abc", "abcd", "abcde"], "abc"),
            (["", "hello"], ""),
            (["a", "b"], ""),
            (["same", "same", "same"], "same")
        ]
        
        for strs, expected in test_cases:
            results = {}
            for name, func in self.functions:
                results[name] = func(strs)
            
            # Check all results are the same
            first_result = list(results.values())[0]
            for name, result in results.items():
                assert result == first_result, \
                    f"Algorithm {name} produced {result}, expected {first_result} for input {strs}"
                assert result == expected, \
                    f"Algorithm {name} produced {result}, expected {expected} for input {strs}"
    
    # Test return type validation
    def test_return_type_is_string(self):
        """Test that all functions return string type."""
        test_cases = [
            [],
            ["hello"],
            ["hello", "hell"],
            ["abc", "def"]
        ]
        
        for strs in test_cases:
            for name, func in self.functions:
                result = func(strs)
                assert isinstance(result, str), f"{name}: Should return string type, got {type(result)}"
    
    # Test specific character patterns
    def test_repeated_characters(self):
        """Test with repeated characters."""
        strs = ["aaaa", "aaa", "aa"]
        expected = "aa"
        
        for name, func in self.functions:
            result = func(strs)
            assert result == expected, f"{name}: Should handle repeated characters correctly"
    
    def test_alternating_patterns(self):
        """Test with alternating character patterns."""
        strs = ["abab", "abac", "abad"]
        expected = "aba"
        
        for name, func in self.functions:
            result = func(strs)
            assert result == expected, f"{name}: Should find common prefix in alternating patterns"
    
    def test_gradual_divergence(self):
        """Test strings that gradually diverge."""
        strs = ["abcdef", "abcdxy", "abcuvw"]
        expected = "abc"
        
        for name, func in self.functions:
            result = func(strs)
            assert result == expected, f"{name}: Should find common prefix before divergence"
    
    # Test special lowercase letter cases (as per constraints)
    def test_all_alphabet_letters(self):
        """Test with all alphabet letters."""
        strs = ["abcdefghijklmnopqrstuvwxyz1", "abcdefghijklmnopqrstuvwxyz2"]
        expected = "abcdefghijklmnopqrstuvwxyz"
        
        for name, func in self.functions:
            result = func(strs)
            assert result == expected, f"{name}: Should handle all alphabet letters"
    
    def test_alphabet_boundaries(self):
        """Test with alphabet boundary characters."""
        strs = ["azz", "aaa"]
        expected = "a"
        
        for name, func in self.functions:
            result = func(strs)
            assert result == expected, f"{name}: Should handle alphabet boundaries"
    
    # Test robustness with various input patterns
    def test_prefix_subset_relationships(self):
        """Test with strings that are subsets of each other."""
        strs = ["a", "ab", "abc", "abcd"]
        expected = "a"
        
        for name, func in self.functions:
            result = func(strs)
            assert result == expected, f"{name}: Should find minimal common prefix in subset relationships"
    
    def test_reverse_subset_relationships(self):
        """Test with strings in reverse subset order."""
        strs = ["abcd", "abc", "ab", "a"]
        expected = "a"
        
        for name, func in self.functions:
            result = func(strs)
            assert result == expected, f"{name}: Should find minimal common prefix regardless of order"
    
    # Test memory efficiency considerations
    def test_memory_efficiency_large_input(self):
        """Test memory efficiency with large input."""
        # Create large number of strings to test memory usage
        strs = [f"commonprefix{i}" for i in range(1000)]
        expected = "commonprefix"
        
        for name, func in self.functions:
            result = func(strs)
            assert result == expected, f"{name}: Should handle large input efficiently"
    
    # Test edge cases specific to each algorithm
    def test_horizontal_empty_prefix_early_exit(self):
        """Test horizontal scanning early exit when prefix becomes empty."""
        strs = ["abc", "def", "ghi"]
        result = longest_common_prefix_horizontal(strs)
        assert result == "", "Horizontal scanning should exit early when prefix becomes empty"
    
    def test_divide_conquer_odd_even_splits(self):
        """Test divide and conquer with both odd and even number of elements."""
        # Test with odd number (5 elements)
        strs_odd = ["test1", "test2", "test3", "test4", "test5"]
        result_odd = longest_common_prefix_divide_conquer(strs_odd)
        assert result_odd == "test", "Divide and conquer should handle odd number of elements"
        
        # Test with even number (4 elements)
        strs_even = ["test1", "test2", "test3", "test4"]
        result_even = longest_common_prefix_divide_conquer(strs_even)
        assert result_even == "test", "Divide and conquer should handle even number of elements"
    
    def test_trie_end_marker_handling(self):
        """Test trie handling of end markers."""
        # Test case where one string is prefix of another
        strs = ["test", "testing"]
        result = longest_common_prefix_trie(strs)
        assert result == "test", "Trie should handle end markers correctly"
    
    # Test comprehensive boundary scenarios
    def test_comprehensive_boundary_scenarios(self):
        """Test comprehensive boundary scenarios."""
        boundary_cases = [
            # (description, input, expected_output)
            ("Empty list", [], ""),
            ("Single empty string", [""], ""),
            ("Single character", ["a"], "a"),
            ("Two identical", ["hello", "hello"], "hello"),
            ("No common prefix", ["abc", "def"], ""),
            ("One is prefix of other", ["test", "testing"], "test"),
            ("Common single char", ["a1", "a2"], "a"),
            ("All empty strings", ["", "", ""], ""),
            ("Empty in middle", ["abc", "", "abd"], ""),
            ("Long common prefix", ["verylongprefix1", "verylongprefix2"], "verylongprefix"),
        ]
        
        for description, strs, expected in boundary_cases:
            for name, func in self.functions:
                result = func(strs)
                assert result == expected, \
                    f"{name} failed for {description}: got '{result}', expected '{expected}'"
