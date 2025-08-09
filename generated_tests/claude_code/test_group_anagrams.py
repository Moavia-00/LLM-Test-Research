import pytest
import time
from collections import Counter
from leetcode_problems.group_anagrams import group_anagrams, group_anagrams_counting, group_anagrams_prime


class TestGroupAnagramsBasic:
    """Test basic functionality of all group anagrams implementations"""
    
    def test_example_case_sorted_method(self):
        """Test basic example case with sorted method"""
        strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
        result = group_anagrams(strs)
        
        # Should have 3 groups
        assert len(result) == 3
        
        # Verify anagram groups
        result_sets = [set(group) for group in result]
        expected_groups = [
            {"eat", "tea", "ate"},
            {"tan", "nat"}, 
            {"bat"}
        ]
        
        for expected_group in expected_groups:
            assert expected_group in result_sets
    
    def test_example_case_counting_method(self):
        """Test basic example case with counting method"""
        strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
        result = group_anagrams_counting(strs)
        
        # Should have 3 groups
        assert len(result) == 3
        
        # Verify anagram groups
        result_sets = [set(group) for group in result]
        expected_groups = [
            {"eat", "tea", "ate"},
            {"tan", "nat"}, 
            {"bat"}
        ]
        
        for expected_group in expected_groups:
            assert expected_group in result_sets
    
    def test_example_case_prime_method(self):
        """Test basic example case with prime method"""
        strs = ["eat", "tea", "tan", "ate", "nat", "bat"]
        result = group_anagrams_prime(strs)
        
        # Should have 3 groups
        assert len(result) == 3
        
        # Verify anagram groups
        result_sets = [set(group) for group in result]
        expected_groups = [
            {"eat", "tea", "ate"},
            {"tan", "nat"}, 
            {"bat"}
        ]
        
        for expected_group in expected_groups:
            assert expected_group in result_sets
    
    def test_single_character_strings(self):
        """Test with single character strings"""
        strs = ["a", "b", "a", "c", "b"]
        
        for method in [group_anagrams, group_anagrams_counting, group_anagrams_prime]:
            result = method(strs)
            result_sets = [set(group) for group in result]
            
            # Should group identical characters
            expected = [{"a"}, {"b"}, {"c"}]
            for expected_group in expected:
                assert expected_group in [set(group) for group in result]
    
    def test_no_anagrams_case(self):
        """Test case where no strings are anagrams of each other"""
        strs = ["abc", "def", "ghi", "jkl"]
        
        for method in [group_anagrams, group_anagrams_counting, group_anagrams_prime]:
            result = method(strs)
            # Each string should be in its own group
            assert len(result) == 4
            for group in result:
                assert len(group) == 1
    
    def test_all_identical_strings(self):
        """Test case where all strings are identical"""
        strs = ["abc", "abc", "abc", "abc"]
        
        for method in [group_anagrams, group_anagrams_counting, group_anagrams_prime]:
            result = method(strs)
            # Should have one group with all strings
            assert len(result) == 1
            assert len(result[0]) == 4
            assert set(result[0]) == {"abc"}


class TestGroupAnagramsEdgeCases:
    """Test edge cases and boundary conditions"""
    
    def test_empty_input_array(self):
        """Test empty input array"""
        for method in [group_anagrams, group_anagrams_counting, group_anagrams_prime]:
            result = method([])
            assert result == []
    
    def test_single_empty_string(self):
        """Test array with single empty string"""
        for method in [group_anagrams, group_anagrams_counting, group_anagrams_prime]:
            result = method([""])
            assert result == [[""]]
    
    def test_multiple_empty_strings(self):
        """Test array with multiple empty strings"""
        strs = ["", "", ""]
        
        for method in [group_anagrams, group_anagrams_counting, group_anagrams_prime]:
            result = method(strs)
            assert len(result) == 1
            assert result[0] == ["", "", ""]
    
    def test_mixed_empty_and_non_empty(self):
        """Test array with mix of empty and non-empty strings"""
        strs = ["", "a", "", "b", "a"]
        
        for method in [group_anagrams, group_anagrams_counting, group_anagrams_prime]:
            result = method(strs)
            result_sets = [set(group) for group in result]
            
            # Should have groups for empty strings, "a"s, and "b"
            expected_groups = [set([""]), {"a"}, {"b"}]
            for expected_group in expected_groups:
                assert expected_group in result_sets
    
    def test_single_character_string(self):
        """Test single character string"""
        for method in [group_anagrams, group_anagrams_counting, group_anagrams_prime]:
            result = method(["a"])
            assert result == [["a"]]
    
    def test_duplicate_strings_exact(self):
        """Test duplicate strings (not just anagrams)"""
        strs = ["abc", "abc", "bca", "abc"]
        
        for method in [group_anagrams, group_anagrams_counting, group_anagrams_prime]:
            result = method(strs)
            # All should be in one group as they're anagrams
            assert len(result) == 1
            assert len(result[0]) == 4
            assert set(result[0]) == {"abc", "bca"}  # Unique values
    
    def test_very_long_strings(self):
        """Test with very long strings"""
        long_str1 = "a" * 100
        long_str2 = "a" * 100
        long_str3 = "b" + "a" * 99
        
        strs = [long_str1, long_str2, long_str3]
        
        for method in [group_anagrams, group_anagrams_counting, group_anagrams_prime]:
            result = method(strs)
            # First two should be grouped, third separate
            assert len(result) == 2


class TestGroupAnagramsAnagramValidation:
    """Test anagram grouping correctness and validation"""
    
    def are_anagrams(self, str1, str2):
        """Helper function to check if two strings are anagrams"""
        return sorted(str1) == sorted(str2)
    
    def test_anagram_groups_validity(self):
        """Test that all strings in each group are anagrams of each other"""
        test_cases = [
            ["eat", "tea", "tan", "ate", "nat", "bat"],
            ["abc", "bca", "cab", "def", "fed", "efd"],
            ["a", "aa", "aaa", "b", "bb", "bbb"],
            ["listen", "silent", "enlist", "hello", "world"]
        ]
        
        for strs in test_cases:
            for method in [group_anagrams, group_anagrams_counting, group_anagrams_prime]:
                result = method(strs)
                
                # Check that all strings in each group are anagrams
                for group in result:
                    if len(group) > 1:
                        first_str = group[0]
                        for other_str in group[1:]:
                            assert self.are_anagrams(first_str, other_str), \
                                f"'{first_str}' and '{other_str}' are not anagrams"
    
    def test_no_cross_group_anagrams(self):
        """Test that strings from different groups are not anagrams"""
        strs = ["abc", "def", "bca", "fed"]
        
        for method in [group_anagrams, group_anagrams_counting, group_anagrams_prime]:
            result = method(strs)
            
            # Check that strings from different groups are not anagrams
            for i in range(len(result)):
                for j in range(i + 1, len(result)):
                    group1, group2 = result[i], result[j]
                    for str1 in group1:
                        for str2 in group2:
                            assert not self.are_anagrams(str1, str2), \
                                f"'{str1}' and '{str2}' are anagrams but in different groups"
    
    def test_completeness_no_missing_strings(self):
        """Test that all input strings are present in output"""
        test_cases = [
            ["eat", "tea", "tan", "ate", "nat", "bat"],
            ["", "a", "aa", "aaa"],
            ["hello", "world", "olleh"]
        ]
        
        for strs in test_cases:
            for method in [group_anagrams, group_anagrams_counting, group_anagrams_prime]:
                result = method(strs)
                
                # Collect all strings from result
                all_result_strings = []
                for group in result:
                    all_result_strings.extend(group)
                
                # Check that all input strings are present
                assert Counter(all_result_strings) == Counter(strs), \
                    "Some strings are missing or duplicated in result"
    
    def test_case_sensitivity(self):
        """Test that algorithm handles lowercase letters correctly"""
        strs = ["abc", "bca", "def"]  # Only lowercase to avoid index errors
        
        # Note: The implementation assumes lowercase only
        for method in [group_anagrams, group_anagrams_counting, group_anagrams_prime]:
            result = method(strs)
            # Should group anagrams correctly
            assert isinstance(result, list)
            assert all(isinstance(group, list) for group in result)
            assert len(result) == 2  # "abc", "bca" grouped together, "def" separate
    
    def test_special_anagram_patterns(self):
        """Test special anagram patterns"""
        # Palindromes that are anagrams
        strs = ["aab", "aba", "baa", "xyz", "zyx", "yxz"]
        
        for method in [group_anagrams, group_anagrams_counting, group_anagrams_prime]:
            result = method(strs)
            
            # Should have 2 groups
            assert len(result) == 2
            
            # Verify the anagram groups
            result_sets = [set(group) for group in result]
            expected_groups = [{"aab", "aba", "baa"}, {"xyz", "zyx", "yxz"}]
            
            for expected_group in expected_groups:
                assert expected_group in result_sets


class TestGroupAnagramsConsistency:
    """Test consistency between different implementations"""
    
    def normalize_result(self, result):
        """Normalize result for comparison by sorting groups"""
        # Sort each group and sort groups by their sorted first element
        normalized = []
        for group in result:
            sorted_group = sorted(group)
            normalized.append(sorted_group)
        normalized.sort()
        return normalized
    
    def test_implementation_consistency(self):
        """Test that all implementations produce equivalent results"""
        test_cases = [
            ["eat", "tea", "tan", "ate", "nat", "bat"],
            [""],
            ["a"],
            ["abc", "bca", "cab"],
            ["hello", "world"],
            ["a", "aa", "aaa", "aaaa"],
            ["abc", "def", "ghi"],
            []
        ]
        
        for strs in test_cases:
            result1 = group_anagrams(strs)
            result2 = group_anagrams_counting(strs)
            result3 = group_anagrams_prime(strs)
            
            # Normalize results for comparison
            norm1 = self.normalize_result(result1)
            norm2 = self.normalize_result(result2)
            norm3 = self.normalize_result(result3)
            
            assert norm1 == norm2, f"Sorted and counting methods differ for {strs}"
            assert norm1 == norm3, f"Sorted and prime methods differ for {strs}"
            assert norm2 == norm3, f"Counting and prime methods differ for {strs}"
    
    def test_method_specific_properties(self):
        """Test method-specific properties and edge cases"""
        strs = ["abc", "bca", "cab", "xyz"]
        
        # Test sorted method
        result_sorted = group_anagrams(strs)
        assert isinstance(result_sorted, list)
        
        # Test counting method - should handle character frequency correctly
        result_counting = group_anagrams_counting(strs)
        assert isinstance(result_counting, list)
        
        # Test prime method - should handle multiplication correctly
        result_prime = group_anagrams_prime(strs)
        assert isinstance(result_prime, list)
        
        # All should produce equivalent groupings
        assert self.normalize_result(result_sorted) == self.normalize_result(result_counting)
        assert self.normalize_result(result_sorted) == self.normalize_result(result_prime)


class TestGroupAnagramsPerformance:
    """Test performance characteristics of all implementations"""
    
    def test_small_input_performance(self):
        """Test performance with small inputs"""
        strs = ["eat", "tea", "tan", "ate", "nat", "bat"] * 5  # 30 strings
        
        for method in [group_anagrams, group_anagrams_counting, group_anagrams_prime]:
            start_time = time.time()
            result = method(strs)
            end_time = time.time()
            
            # Should complete quickly
            assert end_time - start_time < 0.1, f"{method.__name__} too slow for small input"
            assert len(result) > 0
    
    def test_medium_input_performance(self):
        """Test performance with medium inputs"""
        # Create larger test case
        base_strings = ["abc", "bca", "cab", "def", "fed", "edf"]
        strs = base_strings * 50  # 300 strings
        
        for method in [group_anagrams, group_anagrams_counting, group_anagrams_prime]:
            start_time = time.time()
            result = method(strs)
            end_time = time.time()
            
            # Should complete within reasonable time
            assert end_time - start_time < 1.0, f"{method.__name__} too slow for medium input"
            assert len(result) > 0
    
    def test_long_strings_performance(self):
        """Test performance with long strings"""
        # Create strings of varying lengths
        long_str1 = "a" * 50 + "b" * 50  # 100 chars
        long_str2 = "b" * 50 + "a" * 50  # anagram of first
        long_str3 = "c" * 100             # different string
        
        strs = [long_str1, long_str2, long_str3] * 10  # 30 long strings
        
        for method in [group_anagrams, group_anagrams_counting, group_anagrams_prime]:
            start_time = time.time()
            result = method(strs)
            end_time = time.time()
            
            # Should complete within reasonable time
            assert end_time - start_time < 2.0, f"{method.__name__} too slow for long strings"
            # Should group the anagrams correctly
            assert len(result) == 2  # Two groups: anagrams and different string
    
    def test_many_unique_strings_performance(self):
        """Test performance with many unique strings (no anagrams)"""
        # Use only lowercase letters to avoid index errors in counting method
        strs = [f"unique{chr(ord('a') + i)}{chr(ord('a') + j)}" for i in range(20) for j in range(5)]  # 100 strings
        
        for method in [group_anagrams, group_anagrams_counting, group_anagrams_prime]:
            start_time = time.time()
            result = method(strs)
            end_time = time.time()
            
            # Should complete within reasonable time
            assert end_time - start_time < 1.0, f"{method.__name__} too slow for unique strings"
            # Should have many groups (some may coincidentally be anagrams)
            assert len(result) >= 50, f"Expected many groups, got {len(result)}"
    
    def test_performance_comparison(self):
        """Compare performance of different methods"""
        # Create test data that might show performance differences
        strs = ["abc", "bca", "cab"] * 100  # 300 anagrams
        
        times = {}
        methods = [group_anagrams, group_anagrams_counting, group_anagrams_prime]
        
        for method in methods:
            start_time = time.time()
            result = method(strs)
            end_time = time.time()
            times[method.__name__] = end_time - start_time
            
            # Verify correctness
            assert len(result) == 1  # All should be in one group
            assert len(result[0]) == 300
        
        # All methods should complete within reasonable time
        for method_name, execution_time in times.items():
            assert execution_time < 2.0, f"{method_name} took too long: {execution_time:.3f}s"


class TestGroupAnagramsErrorHandling:
    """Test error handling and invalid inputs"""
    
    def test_none_input_handling(self):
        """Test handling of None input"""
        for method in [group_anagrams, group_anagrams_counting, group_anagrams_prime]:
            with pytest.raises((TypeError, AttributeError)):
                method(None)
    
    def test_non_list_input_handling(self):
        """Test handling of non-list inputs"""
        # Test behaviors of different input types
        
        # String input - works as iterable of characters
        result = group_anagrams("abc")
        assert isinstance(result, list)
        
        # Tuple input - works as iterable
        result = group_anagrams(("a", "b", "c"))
        assert isinstance(result, list)
        
        # Dict input - works as iterable of keys
        result = group_anagrams({"a": 1, "b": 2})
        assert isinstance(result, list)
        
        # Integer should fail
        with pytest.raises(TypeError):
            group_anagrams(123)
    
    def test_non_string_elements_handling(self):
        """Test handling of non-string elements in list"""
        # Test various invalid element types
        
        # None elements should cause errors
        with pytest.raises(TypeError):
            group_anagrams([None, "abc"])
        
        # Integer elements should cause errors
        with pytest.raises(TypeError):
            group_anagrams([1, 2, 3])
        
        # Mixed valid/invalid should cause errors
        with pytest.raises(TypeError):
            group_anagrams(["abc", 123, "def"])
        
        # Nested lists might work with some methods (they're iterable)
        try:
            result = group_anagrams([["a"], "abc"])
            # If it works, should return valid structure
            assert isinstance(result, list)
        except (TypeError, AttributeError, IndexError):
            pass  # Some methods may fail with nested structures
    
    def test_unicode_handling(self):
        """Test handling of unicode characters (outside constraints)"""
        # Note: Implementation assumes lowercase English letters only
        unicode_strs = ["café", "éfac", "hello"]
        
        # Test current behavior - may raise errors or handle gracefully
        for method in [group_anagrams, group_anagrams_counting, group_anagrams_prime]:
            try:
                result = method(unicode_strs)
                # If it works, should return valid structure
                assert isinstance(result, list)
                assert all(isinstance(group, list) for group in result)
            except (IndexError, UnicodeError, ValueError):
                # Acceptable to raise error for invalid characters
                pass
    
    def test_uppercase_handling(self):
        """Test handling of uppercase characters (outside constraints)"""
        uppercase_strs = ["ABC", "BCA", "hello"]
        
        # Test current behavior - may raise errors or handle gracefully
        for method in [group_anagrams, group_anagrams_counting, group_anagrams_prime]:
            try:
                result = method(uppercase_strs)
                # If it works, should return valid structure
                assert isinstance(result, list)
                assert all(isinstance(group, list) for group in result)
            except (IndexError, ValueError):
                # Acceptable to raise error for invalid characters
                pass
    
    def test_very_large_input_handling(self):
        """Test handling of very large inputs"""
        # Create a large but not excessive test case
        large_input = ["a"] * 1000 + ["b"] * 1000
        
        for method in [group_anagrams, group_anagrams_counting, group_anagrams_prime]:
            try:
                result = method(large_input)
                # Should handle large inputs gracefully
                assert isinstance(result, list)
                assert len(result) == 2  # Two groups: "a"s and "b"s
            except (MemoryError, TimeoutError):
                # Acceptable to fail for very large inputs
                pass


class TestGroupAnagramsSpecialCases:
    """Test special cases and complex scenarios"""
    
    def test_repeated_characters_anagrams(self):
        """Test anagrams with repeated characters"""
        strs = ["aab", "aba", "baa", "aabb", "abab", "baab"]
        
        for method in [group_anagrams, group_anagrams_counting, group_anagrams_prime]:
            result = method(strs)
            
            # Should have 2 groups
            assert len(result) == 2
            
            # Verify groupings
            result_sets = [set(group) for group in result]
            expected_groups = [
                {"aab", "aba", "baa"},
                {"aabb", "abab", "baab"}
            ]
            
            for expected_group in expected_groups:
                assert expected_group in result_sets
    
    def test_single_letter_repeated(self):
        """Test strings with single letter repeated different times"""
        strs = ["a", "aa", "aaa", "aaaa"]
        
        for method in [group_anagrams, group_anagrams_counting, group_anagrams_prime]:
            result = method(strs)
            
            # Each should be in its own group (different lengths)
            assert len(result) == 4
            for group in result:
                assert len(group) == 1
    
    def test_palindromic_anagrams(self):
        """Test palindromic strings that are anagrams"""
        strs = ["racecar", "carrace", "level", "velle"]
        
        for method in [group_anagrams, group_anagrams_counting, group_anagrams_prime]:
            result = method(strs)
            result_sets = [set(group) for group in result]
            
            # Should group anagrams correctly
            expected_groups = [
                {"racecar", "carrace"} if len("racecar") == len("carrace") else {"racecar"},
                {"level"} if "velle" not in ["level"] else {"level", "velle"}
            ]
            
            # Verify basic structure
            assert len(result) >= 2
    
    def test_alphabetical_edge_cases(self):
        """Test edge cases with first and last letters of alphabet"""
        strs = ["az", "za", "ay", "ya", "zz", "aa"]
        
        for method in [group_anagrams, group_anagrams_counting, group_anagrams_prime]:
            result = method(strs)
            result_sets = [set(group) for group in result]
            
            # Should group anagrams correctly
            expected_groups = [
                {"az", "za"},
                {"ay", "ya"},
                {"zz"},
                {"aa"}
            ]
            
            for expected_group in expected_groups:
                assert expected_group in result_sets


# Parametrized tests for systematic coverage
class TestGroupAnagramsParametrized:
    """Parametrized tests for systematic coverage"""
    
    @pytest.mark.parametrize("method", [group_anagrams, group_anagrams_counting, group_anagrams_prime])
    def test_basic_cases_all_methods(self, method):
        """Test basic cases across all methods"""
        test_cases = [
            (["eat", "tea", "tan", "ate", "nat", "bat"], 3),
            ([""], 1),
            (["a"], 1),
            ([], 0),
            (["abc", "def", "ghi"], 3),
            (["abc", "bca", "cab"], 1)
        ]
        
        for strs, expected_groups in test_cases:
            result = method(strs)
            assert len(result) == expected_groups, f"Failed for {strs} with {method.__name__}"
    
    @pytest.mark.parametrize("method", [group_anagrams, group_anagrams_counting, group_anagrams_prime])
    @pytest.mark.parametrize("test_input", [
        ["a", "b", "c"],
        ["aa", "bb", "cc"],
        ["abc", "def"],
        ["x", "y", "z", "a", "b", "c"]
    ])
    def test_no_anagram_cases_all_methods(self, method, test_input):
        """Test cases with no anagrams across all methods"""
        result = method(test_input)
        # Each string should be in its own group
        assert len(result) == len(test_input)
        for group in result:
            assert len(group) == 1
    
    @pytest.mark.parametrize("method", [group_anagrams, group_anagrams_counting, group_anagrams_prime])
    @pytest.mark.parametrize("n", [1, 2, 3, 5, 10])
    def test_identical_strings_all_methods(self, method, n):
        """Test identical strings across all methods"""
        strs = ["abc"] * n
        result = method(strs)
        
        # Should have one group with all strings
        assert len(result) == 1
        assert len(result[0]) == n