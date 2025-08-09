"""
Comprehensive pytest unit tests for group_anagrams.py
Tests all three implementations with complete coverage.
"""

import pytest
from typing import List, Set
from leetcode_problems.group_anagrams import group_anagrams, group_anagrams_counting, group_anagrams_prime


class TestGroupAnagrams:
    """Test suite for all group anagrams implementations."""
    
    # All implementations to test
    implementations = [
        group_anagrams,
        group_anagrams_counting, 
        group_anagrams_prime
    ]
    
    @pytest.mark.parametrize("func", implementations)
    def test_basic_anagram_grouping(self, func):
        """Test basic anagram grouping functionality."""
        strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
        result = func(strs)
        
        # Convert to sets for order-independent comparison
        result_sets = [set(group) for group in result]
        expected_sets = [{"bat"}, {"nat", "tan"}, {"ate", "eat", "tea"}]
        
        assert len(result_sets) == 3
        assert all(expected in result_sets for expected in expected_sets)
    
    @pytest.mark.parametrize("func", implementations)
    def test_empty_string_input(self, func):
        """Test handling of empty string."""
        strs = [""]
        result = func(strs)
        assert result == [[""]]
    
    @pytest.mark.parametrize("func", implementations)
    def test_single_character(self, func):
        """Test single character string."""
        strs = ["a"]
        result = func(strs)
        assert result == [["a"]]
    
    @pytest.mark.parametrize("func", implementations)
    def test_single_string_multiple_chars(self, func):
        """Test single string with multiple characters."""
        strs = ["abc"]
        result = func(strs)
        assert result == [["abc"]]
    
    @pytest.mark.parametrize("func", implementations)
    def test_no_anagrams(self, func):
        """Test strings with no anagrams."""
        strs = ["abc", "def", "ghi"]
        result = func(strs)
        
        result_sets = [set(group) for group in result]
        expected_sets = [{"abc"}, {"def"}, {"ghi"}]
        
        assert len(result_sets) == 3
        assert all(expected in result_sets for expected in expected_sets)
    
    @pytest.mark.parametrize("func", implementations)
    def test_all_same_anagrams(self, func):
        """Test when all strings are anagrams of each other."""
        strs = ["abc", "bca", "cab", "acb"]
        result = func(strs)
        
        assert len(result) == 1
        assert set(result[0]) == {"abc", "bca", "cab", "acb"}
    
    @pytest.mark.parametrize("func", implementations)
    def test_duplicate_strings(self, func):
        """Test handling of duplicate strings."""
        strs = ["abc", "abc", "bca"]
        result = func(strs)
        
        assert len(result) == 1
        assert result[0].count("abc") == 2
        assert "bca" in result[0]
    
    @pytest.mark.parametrize("func", implementations)
    def test_mixed_lengths(self, func):
        """Test strings of different lengths."""
        strs = ["a", "ab", "ba", "abc", "bca", "abcd"]
        result = func(strs)
        
        result_sets = [set(group) for group in result]
        expected_sets = [{"a"}, {"ab", "ba"}, {"abc", "bca"}, {"abcd"}]
        
        assert len(result_sets) == 4
        assert all(expected in result_sets for expected in expected_sets)
    
    @pytest.mark.parametrize("func", implementations)
    def test_empty_list(self, func):
        """Test empty input list."""
        strs = []
        result = func(strs)
        assert result == []
    
    @pytest.mark.parametrize("func", implementations)
    def test_repeated_characters(self, func):
        """Test strings with repeated characters."""
        strs = ["aab", "aba", "baa", "abc"]
        result = func(strs)
        
        result_sets = [set(group) for group in result]
        expected_sets = [{"aab", "aba", "baa"}, {"abc"}]
        
        assert len(result_sets) == 2
        assert all(expected in result_sets for expected in expected_sets)
    
    @pytest.mark.parametrize("func", implementations)
    def test_single_character_repeated(self, func):
        """Test strings with single character repeated."""
        strs = ["aa", "aa", "aaa"]
        result = func(strs)
        
        result_sets = [set(group) for group in result]
        expected_sets = [{"aa"}, {"aaa"}]
        
        assert len(result_sets) == 2
        # Check that "aa" appears twice in its group
        aa_group = next(group for group in result if "aa" in group)
        assert aa_group.count("aa") == 2
    
    @pytest.mark.parametrize("func", implementations)
    def test_maximum_length_strings(self, func):
        """Test with maximum length strings (100 chars)."""
        long_str1 = "a" * 50 + "b" * 50
        long_str2 = "b" * 50 + "a" * 50
        strs = [long_str1, long_str2]
        result = func(strs)
        
        assert len(result) == 1
        assert set(result[0]) == {long_str1, long_str2}
    
    @pytest.mark.parametrize("func", implementations)
    def test_all_alphabet_letters(self, func):
        """Test with strings containing all alphabet letters."""
        str1 = "abcdefghijklmnopqrstuvwxyz"
        str2 = "zyxwvutsrqponmlkjihgfedcba"
        strs = [str1, str2]
        result = func(strs)
        
        assert len(result) == 1
        assert set(result[0]) == {str1, str2}
    
    @pytest.mark.parametrize("func", implementations)
    def test_large_input_size(self, func):
        """Test with large number of strings."""
        # Create pairs of anagrams using only lowercase letters
        strs = []
        base_pairs = [
            ("abc", "bca"), ("def", "fed"), ("ghi", "igh"), ("jkl", "ljk"),
            ("mno", "nom"), ("pqr", "rpq"), ("stu", "uts"), ("vwx", "xwv")
        ]
        
        # Repeat pairs to create larger dataset
        for i in range(100):  # 800 strings total
            for pair in base_pairs:
                strs.extend(pair)
        
        result = func(strs)
        
        # Should have 8 groups (one for each base pair)
        assert len(result) == 8
        # Each group should have 200 strings (100 repetitions * 2 strings per pair)
        assert all(len(group) == 200 for group in result)
    
    def test_result_consistency_across_implementations(self):
        """Test that all implementations produce equivalent results."""
        test_cases = [
            ["eat", "tea", "tan", "ate", "nat", "bat"],
            [""],
            ["a"],
            ["abc", "def", "ghi"],
            ["abc", "bca", "cab"],
            []
        ]
        
        for strs in test_cases:
            results = [func(strs) for func in self.implementations]
            
            # Convert all results to sets of sets for comparison
            normalized_results = []
            for result in results:
                normalized = [set(group) for group in result]
                normalized_results.append(set(frozenset(group) for group in normalized))
            
            # All implementations should produce equivalent groupings
            assert all(r == normalized_results[0] for r in normalized_results), \
                f"Inconsistent results for input {strs}"
    
    @pytest.mark.parametrize("func", implementations)
    def test_return_type_and_structure(self, func):
        """Test return type and structure validation."""
        strs = ["abc", "bca", "def"]
        result = func(strs)
        
        # Check return type
        assert isinstance(result, list)
        assert all(isinstance(group, list) for group in result)
        assert all(isinstance(s, str) for group in result for s in group)
        
        # Check that all input strings are present
        all_strings = [s for group in result for s in group]
        assert sorted(all_strings) == sorted(strs)
    
    @pytest.mark.parametrize("func", implementations)
    def test_input_preservation(self, func):
        """Test that input strings are preserved exactly."""
        strs = ["Test", "tseT"]  # Note: this would fail with actual constraints
        # Since constraints specify lowercase only, we test with lowercase
        strs = ["test", "tset", "original"]
        original_strs = strs.copy()
        
        result = func(strs)
        
        # Input should not be modified
        assert strs == original_strs
        
        # All original strings should be in result
        result_strings = [s for group in result for s in group]
        assert sorted(result_strings) == sorted(original_strs)


class TestPerformance:
    """Performance-focused tests."""
    
    @pytest.mark.parametrize("func", TestGroupAnagrams.implementations)
    def test_performance_large_groups(self, func):
        """Test performance with large anagram groups."""
        import time
        
        # Create 100 anagrams of "abcdefghij"
        base = "abcdefghij"
        strs = []
        for i in range(100):
            # Create different permutations
            chars = list(base)
            # Simple rotation to create anagrams
            chars = chars[i % len(chars):] + chars[:i % len(chars)]
            strs.append(''.join(chars))
        
        start_time = time.time()
        result = func(strs)
        end_time = time.time()
        
        # Should complete in reasonable time (< 1 second)
        assert end_time - start_time < 1.0
        assert len(result) == 1  # All should be in one group
        assert len(result[0]) == 100


class TestEdgeCasesAndBoundaries:
    """Edge cases and boundary condition tests."""
    
    @pytest.mark.parametrize("func", TestGroupAnagrams.implementations)
    def test_minimum_constraint_single_string(self, func):
        """Test minimum constraint: single string."""
        strs = ["a"]
        result = func(strs)
        assert len(result) == 1
        assert result[0] == ["a"]
    
    @pytest.mark.parametrize("func", TestGroupAnagrams.implementations)
    def test_maximum_string_length(self, func):
        """Test with 100-character strings (constraint maximum)."""
        max_str = "a" * 100
        strs = [max_str]
        result = func(strs)
        assert result == [[max_str]]
    
    @pytest.mark.parametrize("func", TestGroupAnagrams.implementations)
    def test_zero_length_strings(self, func):
        """Test with zero-length strings."""
        strs = ["", "", "a"]
        result = func(strs)
        
        result_sets = [set(group) for group in result]
        
        # Should have empty strings grouped together
        empty_group = next((group for group in result if "" in group), None)
        assert empty_group is not None
        assert empty_group.count("") == 2
        
        # And "a" in its own group
        a_group = next((group for group in result if "a" in group), None)
        assert a_group == ["a"]


if __name__ == "__main__":
    pytest.main([__file__, "-v"])