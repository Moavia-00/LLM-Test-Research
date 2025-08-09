import pytest
import time
import random
import string
from typing import List, Callable
from leetcode_problems.longest_common_prefix import (
    longest_common_prefix,
    longest_common_prefix_horizontal, 
    longest_common_prefix_divide_conquer,
    longest_common_prefix_trie
)


class TestLongestCommonPrefix:
    """
    Test suite for the Longest Common Prefix implementations.
    
    Tests all four different approaches:
    1. Vertical scanning (character by character)
    2. Horizontal scanning (string by string)
    3. Divide and conquer
    4. Trie-based approach
    
    All implementations should return identical results for the same inputs.
    """
    
    def setup_method(self):
        self.functions = [
            ("vertical", longest_common_prefix),
            ("horizontal", longest_common_prefix_horizontal),
            ("divide_conquer", longest_common_prefix_divide_conquer),
            ("trie", longest_common_prefix_trie)
        ]

    def test_empty_list(self):
        """Test with empty list of strings"""
        for name, func in self.functions:
            result = func([])
            assert result == "", f"{name} method failed for empty list"

    def test_single_string(self):
        """Test with single string in list"""
        test_cases = ["", "a", "hello", "longsinglestring"]
        
        for test_string in test_cases:
            for name, func in self.functions:
                result = func([test_string])
                assert result == test_string, f"{name} method failed for single string: '{test_string}'"

    def test_basic_examples_from_problem(self):
        """Test the examples provided in the problem description"""
        # Example 1: ["flower","flow","flight"] -> "fl"
        strs1 = ["flower", "flow", "flight"]
        expected1 = "fl"
        
        for name, func in self.functions:
            result = func(strs1)
            assert result == expected1, f"{name} method failed for example 1"
        
        # Example 2: ["dog","racecar","car"] -> ""
        strs2 = ["dog", "racecar", "car"]
        expected2 = ""
        
        for name, func in self.functions:
            result = func(strs2)
            assert result == expected2, f"{name} method failed for example 2"

    def test_identical_strings(self):
        """Test with all identical strings"""
        test_cases = [
            ["a", "a", "a"],
            ["hello", "hello", "hello"],
            ["", "", ""],
            ["test", "test", "test", "test"]
        ]
        
        for strs in test_cases:
            expected = strs[0] if strs else ""
            for name, func in self.functions:
                result = func(strs)
                assert result == expected, f"{name} method failed for identical strings: {strs}"

    def test_no_common_prefix(self):
        """Test cases with no common prefix"""
        test_cases = [
            ["abc", "def", "ghi"],
            ["a", "b", "c"],
            ["hello", "world", "foo"],
            ["", "a", "b"],
            ["x", "", "y"]
        ]
        
        for strs in test_cases:
            for name, func in self.functions:
                result = func(strs)
                assert result == "", f"{name} method failed for no common prefix case: {strs}"

    def test_one_string_is_prefix_of_others(self):
        """Test when one string is a prefix of all others"""
        test_cases = [
            (["a", "abc", "abcd"], "a"),
            (["test", "testing", "tester"], "test"),
            (["", "abc", "def"], ""),
            (["common", "commonly", "commonality"], "common")
        ]
        
        for strs, expected in test_cases:
            for name, func in self.functions:
                result = func(strs)
                assert result == expected, f"{name} method failed for prefix case: {strs}"

    def test_strings_with_different_lengths(self):
        """Test strings with varying lengths"""
        test_cases = [
            (["a", "ab", "abc", "abcd"], "a"),
            (["hello", "hel", "he", "h"], "h"),
            (["prefix", "pre", "pref"], "pre"),
            (["", "a", "ab", "abc"], "")
        ]
        
        for strs, expected in test_cases:
            for name, func in self.functions:
                result = func(strs)
                assert result == expected, f"{name} method failed for different lengths: {strs}"

    def test_empty_strings_in_list(self):
        """Test lists containing empty strings"""
        test_cases = [
            (["", ""], ""),
            (["", "abc"], ""),
            (["abc", ""], ""),
            (["", "", ""], ""),
            (["hello", "", "help"], "")
        ]
        
        for strs, expected in test_cases:
            for name, func in self.functions:
                result = func(strs)
                assert result == expected, f"{name} method failed with empty strings: {strs}"

    def test_two_strings_comparison(self):
        """Test comparison between exactly two strings"""
        test_cases = [
            (["abc", "abd"], "ab"),
            (["hello", "help"], "hel"),
            (["same", "same"], "same"),
            (["a", "b"], ""),
            (["", ""], ""),
            (["test", ""], "")
        ]
        
        for strs, expected in test_cases:
            for name, func in self.functions:
                result = func(strs)
                assert result == expected, f"{name} method failed for two strings: {strs}"

    def test_alphabetical_edge_cases(self):
        """Test edge cases with alphabetical characters"""
        test_cases = [
            (["a", "aa", "aaa"], "a"),
            (["z", "zz", "zzz"], "z"),
            (["abc", "abd", "abz"], "ab"),
            (["aaa", "aab", "aac"], "aa")
        ]
        
        for strs, expected in test_cases:
            for name, func in self.functions:
                result = func(strs)
                assert result == expected, f"{name} method failed for alphabetical case: {strs}"

    def test_single_character_differences(self):
        """Test cases where strings differ by single characters"""
        test_cases = [
            (["abcdef", "abcxyz", "abc123"], "abc"),
            (["test1", "test2", "test3"], "test"),
            (["prefix_a", "prefix_b", "prefix_c"], "prefix_"),
            (["xa", "xb", "xc"], "x")
        ]
        
        for strs, expected in test_cases:
            for name, func in self.functions:
                result = func(strs)
                assert result == expected, f"{name} method failed for single char diff: {strs}"

    def test_consistent_behavior_across_implementations(self):
        """Test that all implementations return consistent results"""
        test_cases = [
            [],
            [""],
            ["a"],
            ["abc", "abd", "abz"],
            ["flower", "flow", "flight"],
            ["dog", "racecar", "car"],
            ["hello", "help", "her"],
            ["", "a", "ab"],
            ["same", "same", "same"],
            ["prefix", "pre", "pref", "pr"]
        ]
        
        for strs in test_cases:
            results = []
            for name, func in self.functions:
                result = func(strs.copy())  # Use copy to avoid mutation issues
                results.append((name, result))
            
            # All results should be identical
            first_result = results[0][1]
            for name, result in results[1:]:
                assert result == first_result, f"Inconsistent results for {strs}: {results}"

    def test_long_strings(self):
        """Test with very long strings"""
        # Create long strings with common prefix
        long_prefix = "a" * 100
        test_strings = [
            long_prefix + "bcdef",
            long_prefix + "xyz123", 
            long_prefix + "hello"
        ]
        
        for name, func in self.functions:
            result = func(test_strings)
            assert result == long_prefix, f"{name} method failed for long strings"

    def test_maximum_constraints_compliance(self):
        """Test compliance with problem constraints"""
        # Test maximum number of strings (200)
        many_strings = ["common_prefix_" + str(i) for i in range(200)]
        
        for name, func in self.functions:
            result = func(many_strings)
            assert result == "common_prefix_", f"{name} method failed for max strings constraint"
        
        # Test maximum string length (200 characters)
        max_length_string = "a" * 200
        test_strings = [max_length_string, max_length_string[:150], max_length_string[:100]]
        
        for name, func in self.functions:
            result = func(test_strings)
            assert result == "a" * 100, f"{name} method failed for max length constraint"


class TestLongestCommonPrefixPerformance:
    """Test suite focusing on performance characteristics."""
    
    def setup_method(self):
        self.functions = [
            ("vertical", longest_common_prefix),
            ("horizontal", longest_common_prefix_horizontal),
            ("divide_conquer", longest_common_prefix_divide_conquer),
            ("trie", longest_common_prefix_trie)
        ]

    def test_performance_large_number_of_strings(self):
        """Test performance with large number of strings"""
        # Create 100 strings with common prefix
        common_prefix = "common_prefix_"
        large_list = [common_prefix + str(i) for i in range(100)]
        
        for name, func in self.functions:
            start_time = time.time()
            result = func(large_list)
            duration = time.time() - start_time
            
            assert result == common_prefix
            assert duration < 1.0, f"{name} method took too long: {duration} seconds"

    def test_performance_long_strings(self):
        """Test performance with very long strings"""
        # Create strings with long common prefix
        long_prefix = "x" * 150
        test_strings = [
            long_prefix + "abc",
            long_prefix + "def", 
            long_prefix + "ghi"
        ]
        
        for name, func in self.functions:
            start_time = time.time()
            result = func(test_strings)
            duration = time.time() - start_time
            
            assert result == long_prefix
            assert duration < 0.5, f"{name} method took too long for long strings: {duration}"

    def test_performance_no_common_prefix(self):
        """Test performance when no common prefix exists"""
        # Strings that differ from the first character
        test_strings = [chr(ord('a') + i) + "suffix" for i in range(50)]
        
        for name, func in self.functions:
            start_time = time.time()
            result = func(test_strings)
            duration = time.time() - start_time
            
            assert result == ""
            assert duration < 0.5, f"{name} method took too long for no prefix case: {duration}"

    def test_performance_worst_case_scenarios(self):
        """Test worst-case performance scenarios"""
        # Worst case: very similar strings with difference at the end
        base = "a" * 100
        worst_case_strings = [base + str(i) for i in range(10)]
        
        for name, func in self.functions:
            start_time = time.time()
            result = func(worst_case_strings)
            duration = time.time() - start_time
            
            assert result == base
            assert duration < 1.0, f"{name} method worst case too slow: {duration}"

    def test_early_termination_performance(self):
        """Test that algorithms terminate early when appropriate"""
        # Strings with no common prefix should terminate quickly
        different_strings = ["abc", "def", "ghi", "jkl", "mno"]
        
        for name, func in self.functions:
            start_time = time.time()
            result = func(different_strings)
            duration = time.time() - start_time
            
            assert result == ""
            assert duration < 0.01, f"{name} method didn't terminate early: {duration}"


class TestLongestCommonPrefixEdgeCases:
    """Test suite for edge cases and boundary conditions."""
    
    def setup_method(self):
        self.functions = [
            ("vertical", longest_common_prefix),
            ("horizontal", longest_common_prefix_horizontal),
            ("divide_conquer", longest_common_prefix_divide_conquer),
            ("trie", longest_common_prefix_trie)
        ]

    def test_single_character_strings(self):
        """Test with single character strings"""
        test_cases = [
            (["a", "a", "a"], "a"),
            (["a", "b", "c"], ""),
            (["z", "z"], "z"),
            (["x", "y"], "")
        ]
        
        for strs, expected in test_cases:
            for name, func in self.functions:
                result = func(strs)
                assert result == expected, f"{name} failed for single chars: {strs}"

    def test_mixed_empty_and_non_empty(self):
        """Test mixing empty and non-empty strings"""
        test_cases = [
            (["", "abc"], ""),
            (["abc", "", "ab"], ""),
            (["", "", ""], ""),
            (["a", "", "a"], "")
        ]
        
        for strs, expected in test_cases:
            for name, func in self.functions:
                result = func(strs)
                assert result == expected, f"{name} failed for mixed empty: {strs}"

    def test_prefix_substring_relationships(self):
        """Test when strings have complex prefix-substring relationships"""
        test_cases = [
            (["abc", "ab", "abcd"], "ab"),
            (["a", "ab", "abc", "abcd"], "a"),
            (["test", "te", "t", "testing"], "t"),
            (["hello", "helloworld", "hell"], "hell")
        ]
        
        for strs, expected in test_cases:
            for name, func in self.functions:
                result = func(strs)
                assert result == expected, f"{name} failed for substring case: {strs}"

    def test_boundary_length_conditions(self):
        """Test boundary conditions for string lengths"""
        # Test minimum constraint (1 string)
        single_string_cases = ["", "a", "hello", "x" * 200]
        for s in single_string_cases:
            for name, func in self.functions:
                result = func([s])
                assert result == s, f"{name} failed for single string boundary: {s}"

    def test_character_ordering_edge_cases(self):
        """Test edge cases with character ordering"""
        test_cases = [
            (["aa", "ab", "ac"], "a"),
            (["za", "zb", "zc"], "z"),
            (["aaa", "aab", "aaz"], "aa"),
            (["zzz", "zzy", "zzx"], "zz")
        ]
        
        for strs, expected in test_cases:
            for name, func in self.functions:
                result = func(strs)
                assert result == expected, f"{name} failed for ordering case: {strs}"

    def test_repeated_patterns(self):
        """Test strings with repeated patterns"""
        test_cases = [
            (["abab", "abcd", "abef"], "ab"),
            (["xyxy", "xyzw", "xyuv"], "xy"),
            (["aaaa", "aabb", "aacc"], "aa"),
            (["abcabc", "abcdef", "abcxyz"], "abc")
        ]
        
        for strs, expected in test_cases:
            for name, func in self.functions:
                result = func(strs)
                assert result == expected, f"{name} failed for repeated patterns: {strs}"


class TestLongestCommonPrefixErrorHandling:
    """Test suite for error handling and robustness."""
    
    def setup_method(self):
        self.functions = [
            ("vertical", longest_common_prefix),
            ("horizontal", longest_common_prefix_horizontal),
            ("divide_conquer", longest_common_prefix_divide_conquer),
            ("trie", longest_common_prefix_trie)
        ]

    def test_empty_list_handling(self):
        """Test proper handling of empty input list"""
        for name, func in self.functions:
            result = func([])
            assert result == "", f"{name} method failed for empty list"
            assert isinstance(result, str), f"{name} method didn't return string for empty list"

    def test_none_handling_robustness(self):
        """Test robustness against potential None values"""
        # Note: According to constraints, this shouldn't happen, but test robustness
        try:
            for name, func in self.functions:
                # This might raise an exception, which is acceptable
                result = func(None)
                # If it doesn't raise an exception, it should return empty string
                assert result == "", f"{name} method failed for None input"
        except (TypeError, AttributeError):
            # Exception is acceptable for invalid input
            pass

    def test_input_validation_robustness(self):
        """Test robustness with edge case inputs"""
        valid_edge_cases = [
            [],  # Empty list
            [""],  # Single empty string
            ["", ""],  # Multiple empty strings
            ["a"],  # Single character
        ]
        
        for test_input in valid_edge_cases:
            for name, func in self.functions:
                result = func(test_input)
                assert isinstance(result, str), f"{name} didn't return string for {test_input}"

    def test_list_mutation_safety(self):
        """Test that functions don't mutate the input list"""
        original_list = ["flower", "flow", "flight"]
        test_list = original_list.copy()
        
        for name, func in self.functions:
            result = func(test_list)
            assert test_list == original_list, f"{name} method mutated input list"
            assert result == "fl", f"{name} method returned wrong result after mutation test"

    def test_string_immutability_safety(self):
        """Test that functions handle string immutability correctly"""
        # Strings are immutable in Python, but test that functions don't assume mutability
        test_strings = ["hello", "help", "her"]
        original_strings = [s for s in test_strings]  # Copy references
        
        for name, func in self.functions:
            result = func(test_strings)
            # Strings should be unchanged (they can't change anyway, but verify)
            assert test_strings == original_strings, f"{name} affected string references"
            assert result == "he", f"{name} returned wrong result"


class TestLongestCommonPrefixBugDetection:
    """Test suite designed to catch common implementation bugs."""
    
    def setup_method(self):
        self.functions = [
            ("vertical", longest_common_prefix),
            ("horizontal", longest_common_prefix_horizontal),
            ("divide_conquer", longest_common_prefix_divide_conquer),
            ("trie", longest_common_prefix_trie)
        ]

    def test_off_by_one_errors(self):
        """Test for off-by-one errors in indexing"""
        test_cases = [
            (["a", "ab"], "a"),  # Should not include the 'b'
            (["abc", "ab"], "ab"),  # Should not go beyond shorter string
            (["hello", "hel"], "hel"),  # Should not access index 3
        ]
        
        for strs, expected in test_cases:
            for name, func in self.functions:
                result = func(strs)
                assert result == expected, f"{name} has off-by-one error for: {strs}"
                assert len(result) <= min(len(s) for s in strs), f"{name} result too long for: {strs}"

    def test_empty_string_boundary_bugs(self):
        """Test for bugs when dealing with empty strings"""
        test_cases = [
            (["", "abc"], ""),
            (["abc", ""], ""),
            (["", "", ""], ""),
            (["a", "", "ab"], "")
        ]
        
        for strs, expected in test_cases:
            for name, func in self.functions:
                result = func(strs)
                assert result == expected, f"{name} has empty string bug for: {strs}"

    def test_single_string_handling_bugs(self):
        """Test for bugs in single string handling"""
        single_string_tests = ["", "a", "hello", "verylongstring"]
        
        for s in single_string_tests:
            for name, func in self.functions:
                result = func([s])
                assert result == s, f"{name} has single string bug for: '{s}'"

    def test_index_out_of_bounds_prevention(self):
        """Test prevention of index out of bounds errors"""
        problematic_cases = [
            ["a", "abc"],  # Different lengths
            ["", "a"],     # Empty vs non-empty
            ["short", "verylongstring"],  # Very different lengths
        ]
        
        for strs in problematic_cases:
            for name, func in self.functions:
                # Should not raise IndexError
                try:
                    result = func(strs)
                    assert isinstance(result, str), f"{name} didn't return string for {strs}"
                except IndexError:
                    assert False, f"{name} raised IndexError for {strs}"

    def test_logic_correctness_validation(self):
        """Test logical correctness of implementations"""
        # Test cases that might expose logic bugs
        test_cases = [
            (["abc", "abcd", "ab"], "ab"),  # Shortest should determine length
            (["prefix", "pre", "p"], "p"),  # Should find minimum common
            (["same", "same"], "same"),     # Identical strings
            (["a", "b"], ""),              # No common prefix
        ]
        
        for strs, expected in test_cases:
            for name, func in self.functions:
                result = func(strs)
                assert result == expected, f"{name} has logic bug for: {strs}"

    def test_algorithm_specific_edge_cases(self):
        """Test edge cases specific to each algorithm type"""
        # Cases that might cause issues for specific algorithms
        edge_cases = [
            ["a"],                    # Single element (divide & conquer)
            ["", "a"],                # Empty first element (vertical scan)
            ["abc", ""],              # Empty later element (horizontal scan)
            ["a", "aa", "aaa"],       # Progressive prefixes (trie)
        ]
        
        for strs in edge_cases:
            results = []
            for name, func in self.functions:
                result = func(strs)
                results.append((name, result))
            
            # All algorithms should agree
            first_result = results[0][1]
            for name, result in results[1:]:
                assert result == first_result, f"Algorithm disagreement for {strs}: {results}"


class TestLongestCommonPrefixIntegration:
    """Integration test suite for comprehensive validation."""
    
    def setup_method(self):
        self.functions = [
            ("vertical", longest_common_prefix),
            ("horizontal", longest_common_prefix_horizontal),
            ("divide_conquer", longest_common_prefix_divide_conquer),
            ("trie", longest_common_prefix_trie)
        ]

    def test_comprehensive_algorithm_consistency(self):
        """Comprehensive test that all algorithms return consistent results"""
        comprehensive_test_cases = [
            # (input, expected_output, description)
            ([], "", "Empty list"),
            ([""], "", "Single empty string"),
            (["a"], "a", "Single character"),
            (["hello"], "hello", "Single word"),
            (["", ""], "", "Multiple empty strings"),
            (["a", "a"], "a", "Identical single chars"),
            (["hello", "hello"], "hello", "Identical words"),
            (["abc", "ab"], "ab", "Prefix relationship"),
            (["ab", "abc"], "ab", "Reverse prefix relationship"),
            (["flower", "flow", "flight"], "fl", "LeetCode example 1"),
            (["dog", "racecar", "car"], "", "LeetCode example 2"),
            (["a", "b", "c"], "", "No common prefix"),
            (["abc", "def", "ghi"], "", "Completely different"),
            (["test", "testing", "tester"], "test", "One is prefix of others"),
            (["", "abc", "def"], "", "Empty string in mix"),
            (["prefix", "pre", "pref", "p"], "p", "Multiple prefix lengths"),
        ]
        
        for strs, expected, description in comprehensive_test_cases:
            all_results = []
            for name, func in self.functions:
                result = func(strs.copy() if strs else strs)
                all_results.append((name, result))
            
            # Verify all results are identical
            first_result = all_results[0][1]
            for name, result in all_results[1:]:
                assert result == first_result, f"Inconsistency in '{description}': {all_results}"
            
            # Verify result matches expected
            assert first_result == expected, f"Wrong result for '{description}': expected '{expected}', got '{first_result}'"

    def test_stress_testing_consistency(self):
        """Stress test all algorithms with randomly generated data"""
        random.seed(42)  # For reproducible results
        
        for _ in range(50):  # Run multiple random tests
            # Generate random test case
            num_strings = random.randint(1, 20)
            common_prefix_len = random.randint(0, 10)
            common_prefix = ''.join(random.choices(string.ascii_lowercase, k=common_prefix_len))
            
            test_strings = []
            for _ in range(num_strings):
                suffix_len = random.randint(0, 20)
                suffix = ''.join(random.choices(string.ascii_lowercase, k=suffix_len))
                test_strings.append(common_prefix + suffix)
            
            # All algorithms should return the same result
            results = []
            for name, func in self.functions:
                result = func(test_strings.copy())
                results.append((name, result))
            
            # Verify consistency
            first_result = results[0][1]
            for name, result in results[1:]:
                assert result == first_result, f"Stress test inconsistency: {test_strings}, results: {results}"
            
            # Verify result is actually a prefix of all strings
            for s in test_strings:
                assert s.startswith(first_result), f"Result '{first_result}' is not prefix of '{s}' in {test_strings}"

    def test_real_world_scenarios(self):
        """Test with realistic real-world data scenarios"""
        real_world_cases = [
            # File paths
            (["/home/user/documents/file1.txt", "/home/user/documents/file2.txt", "/home/user/documents/file3.txt"], "/home/user/documents/file"),
            
            # URLs
            (["https://example.com/page1", "https://example.com/page2", "https://example.com/about"], "https://example.com/"),
            
            # Code identifiers
            (["getUserName", "getUserId", "getUserEmail"], "getUser"),
            
            # Version numbers
            (["v1.2.3", "v1.2.4", "v1.2.5"], "v1.2."),
            
            # Database table names
            (["user_profile", "user_settings", "user_preferences"], "user_"),
        ]
        
        for strs, expected in real_world_cases:
            for name, func in self.functions:
                result = func(strs)
                assert result == expected, f"{name} failed real-world case: {strs}"

    def test_performance_consistency_across_algorithms(self):
        """Test that all algorithms perform reasonably and consistently"""
        # Large test case
        large_common_prefix = "common_prefix_" * 5  # 75 characters
        large_test_case = [large_common_prefix + str(i) for i in range(100)]
        
        performance_results = []
        for name, func in self.functions:
            start_time = time.time()
            result = func(large_test_case)
            duration = time.time() - start_time
            performance_results.append((name, result, duration))
        
        # All should return same result
        expected_result = performance_results[0][1]
        for name, result, duration in performance_results:
            assert result == expected_result, f"Performance test result inconsistency: {name}"
            assert duration < 1.0, f"{name} algorithm too slow: {duration} seconds"

    def test_mathematical_properties_validation(self):
        """Test mathematical properties of longest common prefix"""
        # Property: LCP of (LCP(A,B), C) should equal LCP(A,B,C)
        test_groups = [
            (["abc", "abd"], ["abz"]),
            (["hello", "help"], ["her"]),
            (["test", "testing"], ["tester"])
        ]
        
        for group1, group2 in test_groups:
            for name, func in self.functions:
                # Calculate LCP of group1
                lcp_group1 = func(group1)
                
                # Calculate LCP of (LCP(group1), group2)
                combined_result1 = func([lcp_group1] + group2)
                
                # Calculate LCP of all strings together
                all_strings = group1 + group2
                combined_result2 = func(all_strings)
                
                assert combined_result1 == combined_result2, f"{name} violates LCP mathematical property"