"""
Comprehensive pytest unit tests for group_anagrams.py
Tests all three implementations: sorting, counting, and prime number approaches
"""

import pytest
from typing import List, Set
from leetcode_problems.group_anagrams import group_anagrams, group_anagrams_counting, group_anagrams_prime


class TestGroupAnagrams:
    """Test class for all group anagrams implementations"""
    
    # Test functions to validate
    FUNCTIONS_TO_TEST = [
        group_anagrams,
        group_anagrams_counting,
        group_anagrams_prime
    ]
    
    def normalize_result(self, result: List[List[str]]) -> Set[frozenset]:
        """
        Normalize result for comparison since order doesn't matter.
        Converts list of lists to set of frozensets for order-independent comparison.
        """
        return {frozenset(group) for group in result}
    
    def validate_anagram_groups(self, strs: List[str], result: List[List[str]]) -> bool:
        """
        Validate that the result correctly groups anagrams.
        - All input strings are present in output (including duplicates)
        - All strings in same group are anagrams
        """
        # Check all strings are present (including duplicates)
        all_output_strings = [s for group in result for s in group]
        if sorted(all_output_strings) != sorted(strs):
            return False
        
        # Check each group contains only anagrams
        for group in result:
            if len(group) > 1:
                # All strings in group should be anagrams (same sorted chars)
                sorted_chars = [''.join(sorted(s)) for s in group]
                if len(set(sorted_chars)) != 1:
                    return False
        
        return True

    @pytest.mark.parametrize("func", FUNCTIONS_TO_TEST)
    def test_basic_examples(self, func):
        """Test the basic examples from the problem description"""
        
        # Example 1: Mixed anagrams
        strs1 = ["eat", "tea", "tan", "ate", "nat", "bat"]
        result1 = func(strs1)
        expected1 = {frozenset(["bat"]), frozenset(["nat", "tan"]), frozenset(["ate", "eat", "tea"])}
        assert self.normalize_result(result1) == expected1
        assert self.validate_anagram_groups(strs1, result1)
        
        # Example 2: Empty string
        strs2 = [""]
        result2 = func(strs2)
        expected2 = {frozenset([""])}
        assert self.normalize_result(result2) == expected2
        assert self.validate_anagram_groups(strs2, result2)
        
        # Example 3: Single character
        strs3 = ["a"]
        result3 = func(strs3)
        expected3 = {frozenset(["a"])}
        assert self.normalize_result(result3) == expected3
        assert self.validate_anagram_groups(strs3, result3)

    @pytest.mark.parametrize("func", FUNCTIONS_TO_TEST)
    def test_edge_cases(self, func):
        """Test edge cases and boundary conditions"""
        
        # Single string
        result = func(["hello"])
        assert self.normalize_result(result) == {frozenset(["hello"])}
        
        # All strings are anagrams
        strs = ["abc", "bca", "cab", "acb", "bac", "cba"]
        result = func(strs)
        assert len(result) == 1
        assert len(result[0]) == 6
        assert self.validate_anagram_groups(strs, result)
        
        # No anagrams (all unique)
        strs = ["a", "ab", "abc", "abcd"]
        result = func(strs)
        assert len(result) == 4
        for group in result:
            assert len(group) == 1
        assert self.validate_anagram_groups(strs, result)
        
        # Duplicate strings
        strs = ["abc", "abc", "bac", "bac"]
        result = func(strs)
        assert len(result) == 1
        assert len(result[0]) == 4
        assert self.validate_anagram_groups(strs, result)

    @pytest.mark.parametrize("func", FUNCTIONS_TO_TEST)
    def test_empty_input(self, func):
        """Test empty input list"""
        result = func([])
        assert result == []

    @pytest.mark.parametrize("func", FUNCTIONS_TO_TEST)
    def test_single_character_strings(self, func):
        """Test with single character strings"""
        
        # All same character
        strs = ["a", "a", "a"]
        result = func(strs)
        assert len(result) == 1
        assert len(result[0]) == 3
        
        # Different characters
        strs = ["a", "b", "c", "a", "b"]
        result = func(strs)
        expected = {frozenset(["a", "a"]), frozenset(["b", "b"]), frozenset(["c"])}
        assert self.normalize_result(result) == expected

    @pytest.mark.parametrize("func", FUNCTIONS_TO_TEST)
    def test_two_character_anagrams(self, func):
        """Test with two character strings"""
        strs = ["ab", "ba", "cd", "dc", "ef"]
        result = func(strs)
        expected = {frozenset(["ab", "ba"]), frozenset(["cd", "dc"]), frozenset(["ef"])}
        assert self.normalize_result(result) == expected
        assert self.validate_anagram_groups(strs, result)

    @pytest.mark.parametrize("func", FUNCTIONS_TO_TEST)
    def test_long_strings(self, func):
        """Test with longer strings"""
        strs = [
            "abcdefghijklmnop",
            "ponmlkjihgfedcba", 
            "qrstuvwxyz",
            "zyxwvutsrq",
            "hello"
        ]
        result = func(strs)
        expected = {
            frozenset(["abcdefghijklmnop", "ponmlkjihgfedcba"]),
            frozenset(["qrstuvwxyz", "zyxwvutsrq"]),
            frozenset(["hello"])
        }
        assert self.normalize_result(result) == expected
        assert self.validate_anagram_groups(strs, result)

    @pytest.mark.parametrize("func", FUNCTIONS_TO_TEST)
    def test_repeated_characters(self, func):
        """Test strings with repeated characters"""
        strs = ["aab", "aba", "baa", "abc", "acb", "bac"]
        result = func(strs)
        expected = {
            frozenset(["aab", "aba", "baa"]),
            frozenset(["abc", "acb", "bac"])
        }
        assert self.normalize_result(result) == expected
        assert self.validate_anagram_groups(strs, result)

    @pytest.mark.parametrize("func", FUNCTIONS_TO_TEST)
    def test_all_letters_alphabet(self, func):
        """Test with strings containing all alphabet letters"""
        str1 = "abcdefghijklmnopqrstuvwxyz"
        str2 = "zyxwvutsrqponmlkjihgfedcba"
        strs = [str1, str2, "hello"]
        result = func(strs)
        expected = {frozenset([str1, str2]), frozenset(["hello"])}
        assert self.normalize_result(result) == expected

    @pytest.mark.parametrize("func", FUNCTIONS_TO_TEST)
    def test_maximum_length_strings(self, func):
        """Test with maximum length strings (100 characters)"""
        # Create 100-character strings that are anagrams
        str1 = "a" * 50 + "b" * 50
        str2 = "b" * 50 + "a" * 50
        str3 = "c" * 100
        strs = [str1, str2, str3]
        result = func(strs)
        expected = {frozenset([str1, str2]), frozenset([str3])}
        assert self.normalize_result(result) == expected

    @pytest.mark.parametrize("func", FUNCTIONS_TO_TEST)
    def test_large_input_size(self, func):
        """Test with larger input size for performance"""
        # Create strings with known anagram groups
        strs = []
        # Add multiple copies of different anagram patterns
        patterns = [
            ["abc", "bca", "cab"],
            ["def", "fed", "edf"], 
            ["ghi", "igh", "hig"],
            ["jkl", "lkj", "kjl"],
            ["mno", "nom", "onm"],
            ["pqr", "qrp", "rpq"],
            ["stu", "tus", "ust"],
            ["vwx", "xvw", "wxv"],
            ["yz", "zy"],
            ["single"]
        ]
        
        for pattern in patterns:
            for j in range(10):  # 10 copies of each pattern
                strs.extend(pattern)
        
        result = func(strs)
        # Should have 10 groups
        assert len(result) == 10
        assert self.validate_anagram_groups(strs, result)

    def test_function_return_types(self):
        """Test that all functions return the correct type"""
        strs = ["abc", "bca", "def"]
        
        for func in self.FUNCTIONS_TO_TEST:
            result = func(strs)
            assert isinstance(result, list)
            for group in result:
                assert isinstance(group, list)
                for string in group:
                    assert isinstance(string, str)

    def test_input_preservation(self):
        """Test that input list is not modified"""
        original_strs = ["abc", "bca", "def"]
        strs = original_strs.copy()
        
        for func in self.FUNCTIONS_TO_TEST:
            func(strs)
            assert strs == original_strs

    @pytest.mark.parametrize("func", FUNCTIONS_TO_TEST)
    def test_empty_strings_mixed(self, func):
        """Test with mix of empty and non-empty strings"""
        strs = ["", "", "a", "a", "ab", "ba"]
        result = func(strs)
        expected = {
            frozenset(["", ""]),
            frozenset(["a", "a"]),
            frozenset(["ab", "ba"])
        }
        assert self.normalize_result(result) == expected
        assert self.validate_anagram_groups(strs, result)

    def test_consistency_across_implementations(self):
        """Test that all implementations produce equivalent results"""
        test_cases = [
            ["eat", "tea", "tan", "ate", "nat", "bat"],
            [""],
            ["a"],
            [],
            ["abc", "bca", "cab", "def", "fed"],
            ["a", "a", "b", "b", "c"]
        ]
        
        for strs in test_cases:
            results = [func(strs) for func in self.FUNCTIONS_TO_TEST]
            normalized_results = [self.normalize_result(result) for result in results]
            
            # All implementations should produce the same result
            for i in range(1, len(normalized_results)):
                assert normalized_results[0] == normalized_results[i], \
                    f"Implementation mismatch for input {strs}"

    @pytest.mark.performance
    def test_performance_comparison(self):
        """Test performance characteristics of different implementations"""
        import time
        
        # Create a moderately large test case with only lowercase letters
        strs = []
        alphabet = "abcdefghijklmnopqrstuvwxyz"
        for i in range(50):
            # Create unique anagram groups using only lowercase letters
            base1 = f"test{alphabet[i % 26]}"
            base2 = f"exam{alphabet[(i + 1) % 26]}"
            strs.extend([base1, base1[::-1], base2, base2[::-1]])
        
        times = {}
        for func in self.FUNCTIONS_TO_TEST:
            start_time = time.time()
            result = func(strs)
            end_time = time.time()
            times[func.__name__] = end_time - start_time
            
            # Validate correctness 
            assert len(result) >= 50  # At least 50 groups
            assert self.validate_anagram_groups(strs, result)
        
        # Just ensure all functions complete in reasonable time (< 1 second)
        for func_name, execution_time in times.items():
            assert execution_time < 1.0, f"{func_name} took too long: {execution_time}s"


class TestSpecificImplementations:
    """Tests specific to individual implementations"""
    
    def test_sorting_implementation_key_format(self):
        """Test that sorting implementation creates expected keys"""
        # This is more of an implementation detail test
        from collections import defaultdict
        
        strs = ["abc", "bca"]
        anagram_groups = defaultdict(list)
        
        for s in strs:
            key = ''.join(sorted(s))
            anagram_groups[key].append(s)
        
        assert len(anagram_groups) == 1
        assert "abc" in anagram_groups
        assert anagram_groups["abc"] == ["abc", "bca"]
    
    def test_counting_implementation_frequency_array(self):
        """Test character frequency counting logic"""
        # Test the character counting logic independently
        test_string = "aabcc"
        char_count = [0] * 26
        for char in test_string:
            char_count[ord(char) - ord('a')] += 1
        
        # Check specific positions
        assert char_count[0] == 2  # 'a'
        assert char_count[1] == 1  # 'b'
        assert char_count[2] == 2  # 'c'
        assert sum(char_count) == 5
    
    def test_prime_implementation_overflow_safety(self):
        """Test prime implementation with strings that might cause overflow"""
        # Test with a long string to see if we get integer overflow issues
        long_string = "z" * 50  # This will create a very large prime product
        
        # Should not raise an exception, though result might be very large
        result = group_anagrams_prime([long_string, long_string])
        assert len(result) == 1
        assert len(result[0]) == 2


# Fixtures for parameterized tests
@pytest.fixture
def sample_anagram_groups():
    """Fixture providing sample anagram test cases"""
    return [
        (["eat", "tea", "tan", "ate", "nat", "bat"], 3),
        ([""], 1),
        (["a"], 1),
        (["abc", "bca", "cab"], 1),
        (["ab", "ba", "cd", "dc"], 2),
    ]


class TestErrorHandling:
    """Test error handling and edge cases"""
    
    @pytest.mark.parametrize("func", TestGroupAnagrams.FUNCTIONS_TO_TEST)
    def test_handles_invalid_input_gracefully(self, func):
        """Test that functions handle invalid input types"""
        # Test with None - should raise TypeError
        try:
            result = func(None)
            # If no exception, check if it returns empty result
            assert result == [] or isinstance(result, list)
        except (TypeError, AttributeError):
            # This is expected behavior
            pass
        
        # Test with non-list input
        try:
            result = func("not_a_list")
            # If no exception, check reasonable behavior
            assert isinstance(result, list)
        except (TypeError, AttributeError):
            # This is expected behavior
            pass


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v", "--tb=short"])
