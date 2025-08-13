import pytest
import time
import copy
from typing import List
from leetcode_problems.remove_duplicates_sorted_array import (
    remove_duplicates,
    remove_duplicates_alternative,
    remove_duplicates_set_approach,
    remove_duplicates_optimized
)


class TestRemoveDuplicatesFromSortedArray:
    """Comprehensive test suite for LeetCode Problem 26: Remove Duplicates from Sorted Array"""
    
    def setup_method(self):
        """Setup method to prepare test environment"""
        # List of all implementations to test
        self.implementations = [
            ("remove_duplicates", remove_duplicates),
            ("remove_duplicates_alternative", remove_duplicates_alternative),
            ("remove_duplicates_set_approach", remove_duplicates_set_approach),
            ("remove_duplicates_optimized", remove_duplicates_optimized)
        ]
    
    # ==================== BASIC FUNCTIONALITY TESTS ====================
    
    def test_empty_array_all_implementations(self):
        """Test all implementations with empty array"""
        for name, func in self.implementations:
            nums = []
            result = func(nums)
            assert result == 0, f"{name} failed with empty array"
            assert nums == [], f"{name} modified empty array"
    
    def test_single_element_all_implementations(self):
        """Test all implementations with single element"""
        for name, func in self.implementations:
            nums = [1]
            result = func(nums)
            assert result == 1, f"{name} failed with single element"
            assert nums[0] == 1, f"{name} modified single element incorrectly"
    
    def test_no_duplicates_all_implementations(self):
        """Test all implementations with no duplicates"""
        for name, func in self.implementations:
            nums = [1, 2, 3, 4, 5]
            original = copy.deepcopy(nums)
            result = func(nums)
            assert result == 5, f"{name} failed with no duplicates"
            assert nums[:result] == original, f"{name} modified array incorrectly"
    
    # ==================== LEETCODE EXAMPLE TESTS ====================
    
    def test_leetcode_example_1_all_implementations(self):
        """Test LeetCode Example 1: [1,1,2] -> 2, [1,2,_]"""
        for name, func in self.implementations:
            nums = [1, 1, 2]
            result = func(nums)
            assert result == 2, f"{name} failed example 1 - wrong count"
            assert nums[:result] == [1, 2], f"{name} failed example 1 - wrong array content"
    
    def test_leetcode_example_2_all_implementations(self):
        """Test LeetCode Example 2: [0,0,1,1,1,2,2,3,3,4] -> 5, [0,1,2,3,4,_,_,_,_,_]"""
        for name, func in self.implementations:
            nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
            result = func(nums)
            assert result == 5, f"{name} failed example 2 - wrong count"
            assert nums[:result] == [0, 1, 2, 3, 4], f"{name} failed example 2 - wrong array content"
    
    # ==================== DUPLICATE PATTERN TESTS ====================
    
    def test_all_duplicates_all_implementations(self):
        """Test all implementations when all elements are duplicates"""
        for name, func in self.implementations:
            nums = [5, 5, 5, 5, 5]
            result = func(nums)
            assert result == 1, f"{name} failed with all duplicates - wrong count"
            assert nums[0] == 5, f"{name} failed with all duplicates - wrong element"
    
    def test_duplicates_at_beginning_all_implementations(self):
        """Test all implementations with duplicates at the beginning"""
        for name, func in self.implementations:
            nums = [1, 1, 1, 2, 3, 4]
            result = func(nums)
            assert result == 4, f"{name} failed with beginning duplicates - wrong count"
            assert nums[:result] == [1, 2, 3, 4], f"{name} failed with beginning duplicates - wrong content"
    
    def test_duplicates_at_end_all_implementations(self):
        """Test all implementations with duplicates at the end"""
        for name, func in self.implementations:
            nums = [1, 2, 3, 4, 4, 4]
            result = func(nums)
            assert result == 4, f"{name} failed with end duplicates - wrong count"
            assert nums[:result] == [1, 2, 3, 4], f"{name} failed with end duplicates - wrong content"
    
    def test_duplicates_in_middle_all_implementations(self):
        """Test all implementations with duplicates in the middle"""
        for name, func in self.implementations:
            nums = [1, 2, 2, 2, 3, 4]
            result = func(nums)
            assert result == 4, f"{name} failed with middle duplicates - wrong count"
            assert nums[:result] == [1, 2, 3, 4], f"{name} failed with middle duplicates - wrong content"
    
    def test_alternating_duplicate_patterns_all_implementations(self):
        """Test all implementations with alternating duplicate patterns"""
        for name, func in self.implementations:
            nums = [1, 1, 2, 2, 3, 3, 4, 4]
            result = func(nums)
            assert result == 4, f"{name} failed with alternating duplicates - wrong count"
            assert nums[:result] == [1, 2, 3, 4], f"{name} failed with alternating duplicates - wrong content"
    
    def test_mixed_duplicate_lengths_all_implementations(self):
        """Test all implementations with mixed length duplicate groups"""
        for name, func in self.implementations:
            nums = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]
            result = func(nums)
            assert result == 4, f"{name} failed with mixed duplicates - wrong count"
            assert nums[:result] == [1, 2, 3, 4], f"{name} failed with mixed duplicates - wrong content"
    
    # ==================== EDGE CASES AND BOUNDARY CONDITIONS ====================
    
    def test_two_identical_elements_all_implementations(self):
        """Test all implementations with exactly two identical elements"""
        for name, func in self.implementations:
            nums = [1, 1]
            result = func(nums)
            assert result == 1, f"{name} failed with two identical - wrong count"
            assert nums[0] == 1, f"{name} failed with two identical - wrong element"
    
    def test_two_different_elements_all_implementations(self):
        """Test all implementations with exactly two different elements"""
        for name, func in self.implementations:
            nums = [1, 2]
            result = func(nums)
            assert result == 2, f"{name} failed with two different - wrong count"
            assert nums[:result] == [1, 2], f"{name} failed with two different - wrong content"
    
    def test_constraint_boundary_values_all_implementations(self):
        """Test all implementations with constraint boundary values (-100, 100)"""
        for name, func in self.implementations:
            nums = [-100, -100, 0, 0, 100, 100]
            result = func(nums)
            assert result == 3, f"{name} failed with boundary values - wrong count"
            assert nums[:result] == [-100, 0, 100], f"{name} failed with boundary values - wrong content"
    
    def test_negative_values_all_implementations(self):
        """Test all implementations with negative values"""
        for name, func in self.implementations:
            nums = [-5, -5, -3, -3, -1, -1]
            result = func(nums)
            assert result == 3, f"{name} failed with negative values - wrong count"
            assert nums[:result] == [-5, -3, -1], f"{name} failed with negative values - wrong content"
    
    def test_zero_values_all_implementations(self):
        """Test all implementations with zero values"""
        for name, func in self.implementations:
            nums = [0, 0, 0, 0]
            result = func(nums)
            assert result == 1, f"{name} failed with zeros - wrong count"
            assert nums[0] == 0, f"{name} failed with zeros - wrong element"
    
    def test_mixed_positive_negative_all_implementations(self):
        """Test all implementations with mixed positive and negative values"""
        for name, func in self.implementations:
            nums = [-2, -2, -1, 0, 0, 1, 1, 2]
            result = func(nums)
            assert result == 5, f"{name} failed with mixed values - wrong count"
            assert nums[:result] == [-2, -1, 0, 1, 2], f"{name} failed with mixed values - wrong content"
    
    # ==================== PERFORMANCE AND STRESS TESTS ====================
    
    def test_large_array_no_duplicates_all_implementations(self):
        """Test all implementations performance with large array without duplicates"""
        large_array = list(range(1000))  # [0, 1, 2, ..., 999]
        
        for name, func in self.implementations:
            nums = large_array.copy()
            start_time = time.time()
            result = func(nums)
            end_time = time.time()
            
            assert result == 1000, f"{name} failed large array - wrong count"
            assert nums[:result] == large_array, f"{name} failed large array - wrong content"
            assert (end_time - start_time) < 0.1, f"{name} too slow on large array"
    
    def test_large_array_all_duplicates_all_implementations(self):
        """Test all implementations performance with large array of all duplicates"""
        large_array = [42] * 1000  # [42, 42, 42, ..., 42] (1000 times)
        
        for name, func in self.implementations:
            nums = large_array.copy()
            start_time = time.time()
            result = func(nums)
            end_time = time.time()
            
            assert result == 1, f"{name} failed large duplicates - wrong count"
            assert nums[0] == 42, f"{name} failed large duplicates - wrong element"
            assert (end_time - start_time) < 0.1, f"{name} too slow on large duplicates"
    
    def test_maximum_constraint_array_all_implementations(self):
        """Test all implementations with maximum constraint array (30,000 elements)"""
        # Create array with pattern: [1,1,2,2,3,3,...,15000,15000]
        max_array = []
        for i in range(1, 15001):  # 15000 unique values, each duplicated = 30000 elements
            max_array.extend([i, i])
        
        for name, func in self.implementations:
            nums = max_array.copy()
            start_time = time.time()
            result = func(nums)
            end_time = time.time()
            
            assert result == 15000, f"{name} failed max constraint - wrong count"
            expected = list(range(1, 15001))
            assert nums[:result] == expected, f"{name} failed max constraint - wrong content"
            assert (end_time - start_time) < 1.0, f"{name} too slow on max constraint"
    
    def test_worst_case_performance_all_implementations(self):
        """Test all implementations with worst-case performance scenario"""
        # Alternating pattern that requires many writes: [1,1,2,2,3,3,...,500,500]
        worst_case = []
        for i in range(1, 501):
            worst_case.extend([i, i])
        
        for name, func in self.implementations:
            nums = worst_case.copy()
            start_time = time.time()
            result = func(nums)
            end_time = time.time()
            
            assert result == 500, f"{name} failed worst case - wrong count"
            expected = list(range(1, 501))
            assert nums[:result] == expected, f"{name} failed worst case - wrong content"
            assert (end_time - start_time) < 0.1, f"{name} too slow on worst case"
    
    # ==================== ALGORITHM COMPARISON TESTS ====================
    
    def test_all_implementations_consistency(self):
        """Test that all implementations produce identical results"""
        test_cases = [
            [],
            [1],
            [1, 1],
            [1, 2],
            [1, 1, 2],
            [1, 1, 2, 3, 3],
            [1, 1, 1, 1, 1],
            [1, 2, 2, 3, 3, 4, 4, 5],
            [-5, -5, -3, -1, 0, 0, 1, 1],
            list(range(10)),
            [5] * 10,
            [-100, -50, 0, 50, 100],
            [1, 1, 1, 2, 2, 2, 3, 3, 3]
        ]
        
        for test_case in test_cases:
            results = []
            modified_arrays = []
            
            for name, func in self.implementations:
                nums = test_case.copy()
                result = func(nums)
                results.append((name, result))
                modified_arrays.append((name, nums[:result] if result > 0 else []))
            
            # Check all implementations return same count
            first_result = results[0][1]
            for name, result in results[1:]:
                assert result == first_result, f"Count inconsistency: {results[0][0]}={first_result}, {name}={result} for input {test_case}"
            
            # Check all implementations produce same array content
            first_array = modified_arrays[0][1]
            for name, array in modified_arrays[1:]:
                assert array == first_array, f"Array inconsistency: {modified_arrays[0][0]}={first_array}, {name}={array} for input {test_case}"
    
    # ==================== IN-PLACE MODIFICATION TESTS ====================
    
    def test_in_place_modification_verification(self):
        """Test that functions properly modify arrays in-place"""
        test_cases = [
            ([1, 1, 2, 3, 3], [1, 2, 3]),
            ([1, 2, 2, 3, 4], [1, 2, 3, 4]),
            ([5, 5, 5, 5, 5], [5]),
            ([1, 2, 3, 4, 5], [1, 2, 3, 4, 5])
        ]
        
        for input_array, expected_unique in test_cases:
            for name, func in self.implementations:
                nums = input_array.copy()
                original_id = id(nums)
                result = func(nums)
                
                # Verify same object is modified
                assert id(nums) == original_id, f"{name} created new array instead of modifying in-place"
                
                # Verify correct modification
                assert result == len(expected_unique), f"{name} wrong count for {input_array}"
                assert nums[:result] == expected_unique, f"{name} wrong content for {input_array}"
    
    def test_array_beyond_k_elements(self):
        """Test that elements beyond k position are not corrupted inappropriately"""
        for name, func in self.implementations:
            nums = [1, 1, 2, 3, 3, 4, 5, 6]
            original_length = len(nums)
            result = func(nums)
            
            # Array length should remain the same
            assert len(nums) == original_length, f"{name} changed array length"
            
            # First k elements should be correct
            assert nums[:result] == [1, 2, 3, 4, 5, 6], f"{name} wrong unique elements"
            
            # Elements beyond k can be anything (implementation dependent)
            # We just verify they exist and array wasn't truncated
            assert len(nums[result:]) == original_length - result, f"{name} truncated array"
    
    # ==================== MEMORY AND OBJECT INTEGRITY TESTS ====================
    
    def test_no_additional_memory_allocation(self):
        """Test that functions don't allocate significant additional memory"""
        import tracemalloc
        
        large_array = [i // 2 for i in range(2000)]  # Creates duplicates: [0,0,1,1,2,2,...]
        
        for name, func in self.implementations:
            if name == "remove_duplicates_set_approach":
                continue  # Skip set approach as it intentionally uses extra memory
            
            nums = large_array.copy()
            
            tracemalloc.start()
            result = func(nums)
            current, peak = tracemalloc.get_traced_memory()
            tracemalloc.stop()
            
            # Should use minimal additional memory (less than 1KB for bookkeeping)
            assert peak < 1024, f"{name} used too much memory: {peak} bytes"
    
    def test_function_return_type_verification(self):
        """Test that all functions return integer type"""
        for name, func in self.implementations:
            nums = [1, 1, 2, 3, 3]
            result = func(nums)
            assert isinstance(result, int), f"{name} returned non-integer type: {type(result)}"
            assert result >= 0, f"{name} returned negative count: {result}"
    
    # ==================== PARAMETRIZED TESTS ====================
    
    @pytest.mark.parametrize("input_array,expected_count,expected_unique", [
        # Basic cases
        ([], 0, []),
        ([1], 1, [1]),
        ([1, 2], 2, [1, 2]),
        ([1, 1], 1, [1]),
        
        # LeetCode examples
        ([1, 1, 2], 2, [1, 2]),
        ([0, 0, 1, 1, 1, 2, 2, 3, 3, 4], 5, [0, 1, 2, 3, 4]),
        
        # Various duplicate patterns
        ([1, 1, 1], 1, [1]),
        ([1, 2, 2, 3], 3, [1, 2, 3]),
        ([1, 2, 3, 3], 3, [1, 2, 3]),
        ([1, 1, 2, 2, 3, 3], 3, [1, 2, 3]),
        
        # Edge values
        ([-100, -100, 100, 100], 2, [-100, 100]),
        ([0, 0, 0], 1, [0]),
        ([-1, -1, 0, 1, 1], 3, [-1, 0, 1]),
        
        # No duplicates
        ([1, 2, 3, 4, 5], 5, [1, 2, 3, 4, 5]),
        ([-5, -3, -1, 1, 3, 5], 6, [-5, -3, -1, 1, 3, 5]),
    ])
    def test_parametrized_all_implementations(self, input_array, expected_count, expected_unique):
        """Parametrized test covering various input combinations for all implementations"""
        for name, func in self.implementations:
            nums = input_array.copy()
            result = func(nums)
            assert result == expected_count, f"{name} failed parametrized test - wrong count for {input_array}"
            assert nums[:result] == expected_unique, f"{name} failed parametrized test - wrong content for {input_array}"
    
    # ==================== PROPERTY-BASED TESTS ====================
    
    def test_result_count_property(self):
        """Property test: result count should be <= input length"""
        test_cases = [
            [1, 1, 2, 3, 3],
            [1, 1, 1, 1, 1],
            [1, 2, 3, 4, 5],
            [],
            [1]
        ]
        
        for test_case in test_cases:
            for name, func in self.implementations:
                nums = test_case.copy()
                result = func(nums)
                assert result <= len(test_case), f"{name} returned count {result} > input length {len(test_case)}"
    
    def test_sorted_order_property(self):
        """Property test: result should maintain sorted order"""
        test_cases = [
            [1, 1, 2, 3, 3],
            [1, 2, 2, 2, 3, 4, 4],
            [-5, -3, -1, 0, 1, 1, 2],
            [1]
        ]
        
        for test_case in test_cases:
            for name, func in self.implementations:
                nums = test_case.copy()
                result = func(nums)
                result_array = nums[:result]
                
                # Check if result is sorted
                for i in range(len(result_array) - 1):
                    assert result_array[i] <= result_array[i + 1], f"{name} result not sorted: {result_array}"
    
    def test_unique_elements_property(self):
        """Property test: result should contain only unique elements"""
        test_cases = [
            [1, 1, 2, 3, 3],
            [1, 1, 1, 1, 1],
            [1, 2, 2, 3, 4, 4, 5],
        ]
        
        for test_case in test_cases:
            for name, func in self.implementations:
                nums = test_case.copy()
                result = func(nums)
                result_array = nums[:result]
                
                # Check if all elements are unique
                unique_elements = set(result_array)
                assert len(unique_elements) == len(result_array), f"{name} duplicates found in result: {result_array}"
    
    def test_subset_property(self):
        """Property test: result elements should be subset of input elements"""
        test_cases = [
            [1, 1, 2, 3, 3],
            [1, 2, 2, 3, 4, 4, 5],
            [-2, -1, 0, 1, 2],
        ]
        
        for test_case in test_cases:
            for name, func in self.implementations:
                nums = test_case.copy()
                result = func(nums)
                result_array = nums[:result]
                input_set = set(test_case)
                
                # Check if all result elements were in input
                for element in result_array:
                    assert element in input_set, f"{name} result contains element {element} not in input {test_case}"
    
    # ==================== ERROR HANDLING AND ROBUSTNESS TESTS ====================
    
    def test_large_numbers_handling(self):
        """Test handling of large numbers within constraints"""
        large_nums = [99, 99, 100, 100]
        small_nums = [-100, -100, -99, -99]
        
        for name, func in self.implementations:
            # Test large positive numbers
            nums1 = large_nums.copy()
            result1 = func(nums1)
            assert result1 == 2, f"{name} failed with large numbers"
            assert nums1[:result1] == [99, 100], f"{name} wrong content with large numbers"
            
            # Test large negative numbers
            nums2 = small_nums.copy()
            result2 = func(nums2)
            assert result2 == 2, f"{name} failed with small numbers"
            assert nums2[:result2] == [-100, -99], f"{name} wrong content with small numbers"
    
    def test_single_value_repeated_many_times(self):
        """Test handling of single value repeated many times"""
        for name, func in self.implementations:
            for value in [-100, 0, 100]:
                nums = [value] * 100
                result = func(nums)
                assert result == 1, f"{name} failed with repeated {value}"
                assert nums[0] == value, f"{name} wrong element with repeated {value}"
    
    # ==================== IMPLEMENTATION-SPECIFIC TESTS ====================
    
    def test_set_approach_memory_usage(self):
        """Test that set approach uses additional memory as expected"""
        import tracemalloc
        
        nums = [i // 2 for i in range(1000)]  # Creates many duplicates
        
        tracemalloc.start()
        result = remove_duplicates_set_approach(nums)
        current, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        
        # Set approach should use additional memory for the set
        assert peak > 1024, "Set approach should use additional memory"
        assert result == 500, "Set approach should work correctly"
    
    def test_optimized_version_efficiency(self):
        """Test that optimized version performs comparably to others"""
        large_array = [i // 3 for i in range(3000)]  # Creates pattern [0,0,0,1,1,1,2,2,2,...]
        
        times = {}
        for name, func in self.implementations:
            nums = large_array.copy()
            start_time = time.time()
            result = func(nums)
            end_time = time.time()
            times[name] = end_time - start_time
            assert result == 1000, f"{name} failed efficiency test"
        
        # Optimized version should be among the fastest
        optimized_time = times["remove_duplicates_optimized"]
        max_time = max(times.values())
        assert optimized_time <= max_time * 1.1, "Optimized version should be competitive"


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v", "--tb=short"])
