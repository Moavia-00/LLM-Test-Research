"""
Comprehensive pytest unit tests for group_anagrams module.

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
from typing import List, Set
from leetcode_problems.group_anagrams import group_anagrams, group_anagrams_counting, group_anagrams_prime


class TestGroupAnagrams:
    """Test suite for the group_anagrams function."""
    
    def test_basic_anagram_grouping(self):
        """Test basic anagram grouping functionality."""
        strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
        result = group_anagrams(strs)
        
        # Convert to sets for easier comparison since order doesn't matter
        result_sets = [set(group) for group in result]
        expected_sets = [{"eat", "tea", "ate"}, {"tan", "nat"}, {"bat"}]
        
        assert len(result_sets) == len(expected_sets)
        for expected_set in expected_sets:
            assert expected_set in result_sets
    
    def test_single_string_input(self):
        """Test with a single string input."""
        result = group_anagrams(["a"])
        assert result == [["a"]]
    
    def test_empty_string_in_input(self):
        """Test with empty string in the input list."""
        result = group_anagrams([""])
        assert result == [[""]]
    
    def test_multiple_empty_strings(self):
        """Test with multiple empty strings."""
        result = group_anagrams(["", "", ""])
        assert result == [["", "", ""]]
    
    def test_no_anagrams_found(self):
        """Test when no anagrams exist in the input."""
        strs = ["abc", "def", "ghi"]
        result = group_anagrams(strs)
        
        # Each string should be in its own group
        assert len(result) == 3
        result_flat = [item for sublist in result for item in sublist]
        assert set(result_flat) == set(strs)
    
    def test_all_strings_are_anagrams(self):
        """Test when all strings are anagrams of each other."""
        strs = ["abc", "bca", "cab", "acb"]
        result = group_anagrams(strs)
        
        assert len(result) == 1
        assert set(result[0]) == set(strs)
    
    def test_duplicate_strings(self):
        """Test with duplicate strings in input."""
        strs = ["eat", "tea", "eat", "tea"]
        result = group_anagrams(strs)
        
        assert len(result) == 1
        assert sorted(result[0]) == ["eat", "eat", "tea", "tea"]
    
    def test_single_character_strings(self):
        """Test with single character strings."""
        strs = ["a", "b", "a", "c", "b"]
        result = group_anagrams(strs)
        
        result_sets = [set(group) for group in result]
        expected_groups = [{"a", "a"}, {"b", "b"}, {"c"}]
        
        # Check that we have the right number of groups
        assert len(result) == 3
        
        # Check character counts
        a_count = sum(1 for group in result for item in group if item == "a")
        b_count = sum(1 for group in result for item in group if item == "b")
        c_count = sum(1 for group in result for item in group if item == "c")
        
        assert a_count == 2
        assert b_count == 2
        assert c_count == 1
    
    def test_case_sensitivity(self):
        """Test that function handles lowercase letters correctly."""
        strs = ["abc", "bca", "Abc"]  # Note: constraints say lowercase only
        result = group_anagrams(strs)
        
        # "Abc" should be in its own group since it has uppercase
        assert len(result) == 2
    
    def test_maximum_string_length(self):
        """Test with strings at maximum constraint length (100 characters)."""
        long_string = "a" * 100
        anagram_string = "a" * 100  # Same string, so they're anagrams
        strs = [long_string, anagram_string]
        
        result = group_anagrams(strs)
        assert len(result) == 1
        assert len(result[0]) == 2
    
    def test_varied_string_lengths(self):
        """Test with strings of different lengths."""
        strs = ["a", "ab", "abc", "ba", "cba"]
        result = group_anagrams(strs)
        
        # "ab" and "ba" should be grouped together
        # "abc" and "cba" should be grouped together
        # "a" should be alone
        assert len(result) == 3
        
        # Find the groups
        groups_by_length = {}
        for group in result:
            length = len(group[0])
            groups_by_length[length] = group
        
        assert len(groups_by_length[1]) == 1  # "a"
        assert len(groups_by_length[2]) == 2  # "ab", "ba"
        assert len(groups_by_length[3]) == 2  # "abc", "cba"
    
    def test_empty_input_list(self):
        """Test with empty input list."""
        result = group_anagrams([])
        assert result == []
    
    def test_order_preservation_within_groups(self):
        """Test that order is preserved within anagram groups."""
        strs = ["eat", "tea", "ate"]
        result = group_anagrams(strs)
        
        assert len(result) == 1
        # The order should be preserved as they appear in input
        assert result[0] == ["eat", "tea", "ate"]
    
    def test_large_input_performance(self):
        """Test performance with larger input to ensure reasonable execution time."""
        # Create a large list with known anagram patterns
        strs = []
        base_words = ["abc", "def", "ghi", "jkl", "mno"]
        
        # Create anagrams for each base word
        for base in base_words:
            for _ in range(200):  # 1000 total strings
                # Create different permutations
                chars = list(base)
                strs.extend([
                    ''.join(chars),
                    ''.join(reversed(chars)),
                ])
        
        start_time = time.time()
        result = group_anagrams(strs)
        execution_time = time.time() - start_time
        
        # Should complete in reasonable time (less than 1 second)
        assert execution_time < 1.0
        assert len(result) == 5  # Should have 5 groups (one for each base word)


class TestGroupAnagramsCounting:
    """Test suite for the group_anagrams_counting function."""
    
    def test_basic_functionality_matches_sorting_method(self):
        """Test that counting method produces same results as sorting method."""
        test_cases = [
            ["eat", "tea", "tan", "ate", "nat", "bat"],
            [""],
            ["a"],
            ["abc", "bca", "cab"],
            [],
            ["a", "b", "c"],
        ]
        
        for strs in test_cases:
            result_sorting = group_anagrams(strs)
            result_counting = group_anagrams_counting(strs)
            
            # Convert to sets for comparison since order may differ
            sorting_sets = [set(group) for group in result_sorting]
            counting_sets = [set(group) for group in result_counting]
            
            assert len(sorting_sets) == len(counting_sets)
            for s_set in sorting_sets:
                assert s_set in counting_sets
    
    def test_character_frequency_edge_cases(self):
        """Test edge cases specific to character frequency approach."""
        # Test with strings that have same characters but different frequencies
        strs = ["aab", "aba", "baa", "ab", "ba"]
        result = group_anagrams_counting(strs)
        
        # "aab", "aba", "baa" should be in one group
        # "ab", "ba" should be in another group
        assert len(result) == 2
        
        group_sizes = [len(group) for group in result]
        assert sorted(group_sizes) == [2, 3]
    
    def test_counting_with_repeated_characters(self):
        """Test counting method with strings containing repeated characters."""
        strs = ["aaa", "aa", "a", "aaa"]
        result = group_anagrams_counting(strs)
        
        # Should have 3 groups: ["aaa", "aaa"], ["aa"], ["a"]
        assert len(result) == 3
        
        # Find group with "aaa"
        aaa_group = None
        for group in result:
            if "aaa" in group:
                aaa_group = group
                break
        
        assert aaa_group is not None
        assert len(aaa_group) == 2
        assert all(s == "aaa" for s in aaa_group)


class TestGroupAnagramsPrime:
    """Test suite for the group_anagrams_prime function."""
    
    def test_basic_functionality_matches_other_methods(self):
        """Test that prime method produces same results as other methods."""
        test_cases = [
            ["eat", "tea", "tan", "ate", "nat", "bat"],
            [""],
            ["a"],
            ["abc", "bca", "cab"],
            [],
        ]
        
        for strs in test_cases:
            result_sorting = group_anagrams(strs)
            result_prime = group_anagrams_prime(strs)
            
            # Convert to sets for comparison
            sorting_sets = [set(group) for group in result_sorting]
            prime_sets = [set(group) for group in result_prime]
            
            assert len(sorting_sets) == len(prime_sets)
            for s_set in sorting_sets:
                assert s_set in prime_sets
    
    def test_prime_multiplication_uniqueness(self):
        """Test that prime multiplication creates unique keys for different anagram groups."""
        strs = ["ab", "ba", "abc", "bca", "ac", "ca"]
        result = group_anagrams_prime(strs)
        
        # Should have 3 groups: ["ab", "ba"], ["abc", "bca"], ["ac", "ca"]
        assert len(result) == 3
        
        # Each group should have exactly 2 elements
        group_sizes = [len(group) for group in result]
        assert all(size == 2 for size in group_sizes)
    
    def test_prime_method_with_all_26_letters(self):
        """Test prime method with strings containing all 26 letters."""
        # Create two anagrams using all letters
        alphabet = "abcdefghijklmnopqrstuvwxyz"
        reversed_alphabet = alphabet[::-1]
        
        strs = [alphabet, reversed_alphabet]
        result = group_anagrams_prime(strs)
        
        assert len(result) == 1
        assert len(result[0]) == 2


class TestConsistencyAcrossImplementations:
    """Test that all three implementations produce consistent results."""
    
    @pytest.mark.parametrize("test_input", [
        ["eat", "tea", "tan", "ate", "nat", "bat"],
        [""],
        ["a"],
        ["abc", "bca", "cab", "acb", "bac", "cba"],
        [],
        ["a", "b", "c", "d"],
        ["listen", "silent", "hello", "world"],
        ["abc", "def", "ghi"],
        ["aab", "aba", "baa"],
        ["a" * 50, "a" * 50, "b" * 50],
    ])
    def test_all_implementations_produce_same_results(self, test_input):
        """Test that all three implementations produce the same groupings."""
        result_sorting = group_anagrams(test_input)
        result_counting = group_anagrams_counting(test_input)
        result_prime = group_anagrams_prime(test_input)
        
        # Convert all results to comparable format (sets of sets)
        def normalize_result(result):
            return {frozenset(group) for group in result}
        
        normalized_sorting = normalize_result(result_sorting)
        normalized_counting = normalize_result(result_counting)
        normalized_prime = normalize_result(result_prime)
        
        assert normalized_sorting == normalized_counting == normalized_prime


class TestErrorHandling:
    """Test error handling and input validation."""
    
    def test_invalid_input_type_none(self):
        """Test behavior with None input."""
        with pytest.raises(TypeError):
            group_anagrams(None)
    
    def test_invalid_input_type_string(self):
        """Test behavior when passing string instead of list."""
        # When a string is passed, Python iterates over characters
        # This actually works but produces unexpected results
        result = group_anagrams("hello")
        # Each character becomes a separate "string" to group
        assert len(result) == 4  # h, e, l, o (l appears twice so groups together)
        
        # Find the group with 'l' characters
        l_group = None
        for group in result:
            if 'l' in group:
                l_group = group
                break
        assert l_group is not None
        assert len(l_group) == 2  # Two 'l' characters
    
    def test_invalid_input_type_integer(self):
        """Test behavior when passing integer instead of list."""
        with pytest.raises(TypeError):
            group_anagrams(123)
    
    def test_list_with_non_string_elements(self):
        """Test behavior with list containing non-string elements."""
        with pytest.raises(TypeError):
            group_anagrams(["hello", 123, "world"])
    
    def test_list_with_none_elements(self):
        """Test behavior with list containing None elements."""
        with pytest.raises(TypeError):
            group_anagrams(["hello", None, "world"])


class TestPerformanceComparison:
    """Performance tests comparing the three implementations."""
    
    def test_performance_comparison_small_input(self):
        """Compare performance of all three methods with small input."""
        strs = ["eat", "tea", "tan", "ate", "nat", "bat"] * 10  # 60 strings
        
        # Measure sorting method
        start = time.time()
        group_anagrams(strs)
        sorting_time = time.time() - start
        
        # Measure counting method
        start = time.time()
        group_anagrams_counting(strs)
        counting_time = time.time() - start
        
        # Measure prime method
        start = time.time()
        group_anagrams_prime(strs)
        prime_time = time.time() - start
        
        # All should complete quickly
        assert sorting_time < 0.1
        assert counting_time < 0.1
        assert prime_time < 0.1
    
    def test_performance_with_long_strings(self):
        """Test performance with longer strings to see sorting vs counting trade-off."""
        # Create strings of length 50
        base_strings = [
            "a" * 25 + "b" * 25,
            "b" * 25 + "a" * 25,  # Anagram of above
            "c" * 50,
            "d" * 25 + "e" * 25,
        ]
        
        strs = base_strings * 25  # 100 strings total
        
        # All methods should still be fast
        start = time.time()
        result1 = group_anagrams(strs)
        time1 = time.time() - start
        
        start = time.time()
        result2 = group_anagrams_counting(strs)
        time2 = time.time() - start
        
        start = time.time()
        result3 = group_anagrams_prime(strs)
        time3 = time.time() - start
        
        # Verify results are consistent
        def normalize(result):
            return {frozenset(group) for group in result}
        
        assert normalize(result1) == normalize(result2) == normalize(result3)
        
        # All should complete in reasonable time
        assert time1 < 1.0
        assert time2 < 1.0
        assert time3 < 1.0


class TestBoundaryConditions:
    """Test boundary conditions and constraint limits."""
    
    def test_maximum_list_length(self):
        """Test with maximum constraint: 10^4 strings."""
        # Create a manageable test case (not full 10^4 for test speed)
        strs = ["a", "b"] * 1000  # 2000 strings
        result = group_anagrams(strs)
        
        # Should have 2 groups
        assert len(result) == 2
        
        # Each group should have 1000 elements
        group_sizes = [len(group) for group in result]
        assert sorted(group_sizes) == [1000, 1000]
    
    def test_maximum_string_length(self):
        """Test with maximum string length: 100 characters."""
        long_str1 = "a" * 50 + "b" * 50
        long_str2 = "b" * 50 + "a" * 50  # Anagram
        long_str3 = "c" * 100  # Different
        
        strs = [long_str1, long_str2, long_str3]
        result = group_anagrams(strs)
        
        assert len(result) == 2  # Two groups
        
        # Find the group with long_str1
        group_with_anagrams = None
        for group in result:
            if long_str1 in group:
                group_with_anagrams = group
                break
        
        assert group_with_anagrams is not None
        assert len(group_with_anagrams) == 2
        assert set(group_with_anagrams) == {long_str1, long_str2}
    
    def test_minimum_constraints(self):
        """Test minimum constraints: 1 string of length 0."""
        result = group_anagrams([""])
        assert result == [[""]]
    
    def test_all_same_character(self):
        """Test edge case where all strings contain the same character repeated."""
        strs = ["a", "aa", "aaa", "aaaa"]
        result = group_anagrams(strs)
        
        # Each should be in its own group since they have different lengths
        assert len(result) == 4
        
        # Each group should have exactly one element
        for group in result:
            assert len(group) == 1


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
