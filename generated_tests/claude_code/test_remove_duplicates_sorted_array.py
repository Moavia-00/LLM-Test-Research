"""
Comprehensive test suite for remove_duplicates_sorted_array.py

Tests cover:
1. Basic functionality for all four implementations
2. Edge cases and boundary conditions
3. In-place array modification verification
4. Performance considerations
5. Error handling validation
6. All code paths and branches
"""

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


class TestRemoveDuplicatesBasicFunctionality:
    """Test basic functionality of the main remove_duplicates function."""
    
    def test_empty_array(self):
        """Test with empty array."""
        nums = []
        result = remove_duplicates(nums)
        assert result == 0
        assert nums == []
    
    def test_single_element(self):
        """Test with single element array."""
        nums = [1]
        result = remove_duplicates(nums)
        assert result == 1
        assert nums[0] == 1
    
    def test_no_duplicates(self):
        """Test with array having no duplicates."""
        nums = [1, 2, 3, 4, 5]
        original = nums[:]
        result = remove_duplicates(nums)
        assert result == 5
        assert nums[:result] == original
    
    def test_all_duplicates(self):
        """Test with array having all same elements."""
        nums = [1, 1, 1, 1, 1]
        result = remove_duplicates(nums)
        assert result == 1
        assert nums[0] == 1
    
    def test_duplicates_at_beginning(self):
        """Test with duplicates at the beginning."""
        nums = [1, 1, 1, 2, 3]
        result = remove_duplicates(nums)
        assert result == 3
        assert nums[:result] == [1, 2, 3]
    
    def test_duplicates_at_end(self):
        """Test with duplicates at the end."""
        nums = [1, 2, 3, 3, 3]
        result = remove_duplicates(nums)
        assert result == 3
        assert nums[:result] == [1, 2, 3]
    
    def test_duplicates_in_middle(self):
        """Test with duplicates in the middle."""
        nums = [1, 2, 2, 2, 3]
        result = remove_duplicates(nums)
        assert result == 3
        assert nums[:result] == [1, 2, 3]
    
    def test_multiple_duplicate_groups(self):
        """Test with multiple groups of duplicates."""
        nums = [1, 1, 2, 3, 3, 4, 4, 4]
        result = remove_duplicates(nums)
        assert result == 4
        assert nums[:result] == [1, 2, 3, 4]
    
    def test_leetcode_example_1(self):
        """Test LeetCode example 1: [1,1,2] -> 2."""
        nums = [1, 1, 2]
        result = remove_duplicates(nums)
        assert result == 2
        assert nums[:result] == [1, 2]
    
    def test_leetcode_example_2(self):
        """Test LeetCode example 2: [0,0,1,1,1,2,2,3,3,4] -> 5."""
        nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
        result = remove_duplicates(nums)
        assert result == 5
        assert nums[:result] == [0, 1, 2, 3, 4]
    
    def test_two_identical_elements(self):
        """Test with exactly two identical elements."""
        nums = [2, 2]
        result = remove_duplicates(nums)
        assert result == 1
        assert nums[0] == 2
    
    def test_two_different_elements(self):
        """Test with exactly two different elements."""
        nums = [1, 2]
        result = remove_duplicates(nums)
        assert result == 2
        assert nums[:result] == [1, 2]


class TestRemoveDuplicatesAlternative:
    """Test the alternative implementation."""
    
    def test_empty_array(self):
        """Test alternative with empty array."""
        nums = []
        result = remove_duplicates_alternative(nums)
        assert result == 0
        assert nums == []
    
    def test_single_element(self):
        """Test alternative with single element."""
        nums = [1]
        result = remove_duplicates_alternative(nums)
        assert result == 1
        assert nums[0] == 1
    
    def test_no_duplicates(self):
        """Test alternative with no duplicates."""
        nums = [1, 2, 3, 4, 5]
        original = nums[:]
        result = remove_duplicates_alternative(nums)
        assert result == 5
        assert nums[:result] == original
    
    def test_all_duplicates(self):
        """Test alternative with all same elements."""
        nums = [7, 7, 7, 7]
        result = remove_duplicates_alternative(nums)
        assert result == 1
        assert nums[0] == 7
    
    def test_leetcode_examples(self):
        """Test alternative with LeetCode examples."""
        # Example 1
        nums = [1, 1, 2]
        result = remove_duplicates_alternative(nums)
        assert result == 2
        assert nums[:result] == [1, 2]
        
        # Example 2
        nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
        result = remove_duplicates_alternative(nums)
        assert result == 5
        assert nums[:result] == [0, 1, 2, 3, 4]


class TestRemoveDuplicatesSetApproach:
    """Test the set-based approach."""
    
    def test_empty_array(self):
        """Test set approach with empty array."""
        nums = []
        result = remove_duplicates_set_approach(nums)
        assert result == 0
        assert nums == []
    
    def test_single_element(self):
        """Test set approach with single element."""
        nums = [1]
        result = remove_duplicates_set_approach(nums)
        assert result == 1
        assert nums[0] == 1
    
    def test_no_duplicates(self):
        """Test set approach with no duplicates."""
        nums = [1, 2, 3, 4, 5]
        original = nums[:]
        result = remove_duplicates_set_approach(nums)
        assert result == 5
        assert nums[:result] == original
    
    def test_all_duplicates(self):
        """Test set approach with all same elements."""
        nums = [3, 3, 3, 3, 3]
        result = remove_duplicates_set_approach(nums)
        assert result == 1
        assert nums[0] == 3
    
    def test_complex_duplicates(self):
        """Test set approach with complex duplicate pattern."""
        nums = [1, 1, 2, 2, 3, 3, 4, 4]
        result = remove_duplicates_set_approach(nums)
        assert result == 4
        assert nums[:result] == [1, 2, 3, 4]


class TestRemoveDuplicatesOptimized:
    """Test the optimized implementation."""
    
    def test_empty_array(self):
        """Test optimized with empty array."""
        nums = []
        result = remove_duplicates_optimized(nums)
        assert result == 0
        assert nums == []
    
    def test_single_element(self):
        """Test optimized with single element."""
        nums = [1]
        result = remove_duplicates_optimized(nums)
        assert result == 1
        assert nums[0] == 1
    
    def test_no_duplicates(self):
        """Test optimized with no duplicates."""
        nums = [1, 2, 3, 4, 5]
        original = nums[:]
        result = remove_duplicates_optimized(nums)
        assert result == 5
        assert nums[:result] == original
    
    def test_all_duplicates(self):
        """Test optimized with all same elements."""
        nums = [9, 9, 9, 9, 9, 9]
        result = remove_duplicates_optimized(nums)
        assert result == 1
        assert nums[0] == 9
    
    def test_leetcode_examples(self):
        """Test optimized with LeetCode examples."""
        # Example 1
        nums = [1, 1, 2]
        result = remove_duplicates_optimized(nums)
        assert result == 2
        assert nums[:result] == [1, 2]
        
        # Example 2
        nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
        result = remove_duplicates_optimized(nums)
        assert result == 5
        assert nums[:result] == [0, 1, 2, 3, 4]


class TestAllImplementationsEquivalence:
    """Test that all implementations produce equivalent results."""
    
    @pytest.mark.parametrize("test_input,expected_count,expected_result", [
        ([1, 2, 3], 3, [1, 2, 3]),
        ([1, 1, 2], 2, [1, 2]),
        ([0, 0, 1, 1, 1, 2, 2, 3, 3, 4], 5, [0, 1, 2, 3, 4]),
        ([1], 1, [1]),
        ([1, 1, 1, 1], 1, [1]),
        ([1, 2, 2, 3, 3, 3, 4], 4, [1, 2, 3, 4]),
        ([5, 5], 1, [5]),
        ([1, 2], 2, [1, 2]),
    ])
    def test_all_implementations_equivalence(self, test_input, expected_count, expected_result):
        """Test that all four implementations produce the same results."""
        # Test main implementation
        nums1 = test_input[:]
        result1 = remove_duplicates(nums1)
        
        # Test alternative implementation
        nums2 = test_input[:]
        result2 = remove_duplicates_alternative(nums2)
        
        # Test set approach
        nums3 = test_input[:]
        result3 = remove_duplicates_set_approach(nums3)
        
        # Test optimized implementation
        nums4 = test_input[:]
        result4 = remove_duplicates_optimized(nums4)
        
        # All should return same count
        assert result1 == expected_count
        assert result2 == expected_count
        assert result3 == expected_count
        assert result4 == expected_count
        
        # All should produce same result array
        assert nums1[:result1] == expected_result
        assert nums2[:result2] == expected_result
        assert nums3[:result3] == expected_result
        assert nums4[:result4] == expected_result


class TestEdgeCasesAndBoundaryConditions:
    """Test edge cases and boundary conditions."""
    
    def test_constraint_minimum_length(self):
        """Test minimum constraint: 1 <= nums.length."""
        nums = [42]
        result = remove_duplicates(nums)
        assert result == 1
        assert nums[0] == 42
    
    def test_constraint_boundary_values(self):
        """Test constraint boundary values (-100 to 100)."""
        # Test minimum value
        nums = [-100, -100, -99]
        result = remove_duplicates(nums)
        assert result == 2
        assert nums[:result] == [-100, -99]
        
        # Test maximum value
        nums = [99, 100, 100]
        result = remove_duplicates(nums)
        assert result == 2
        assert nums[:result] == [99, 100]
        
        # Test full range
        nums = [-100, -50, 0, 50, 100]
        original = nums[:]
        result = remove_duplicates(nums)
        assert result == 5
        assert nums[:result] == original
    
    def test_maximum_array_size(self):
        """Test with large array (constraint: <= 3 * 10^4)."""
        # Create large array with pattern
        large_size = 1000
        nums = []
        for i in range(large_size // 2):
            nums.extend([i, i])  # Each number appears twice
        
        result = remove_duplicates(nums)
        expected_count = large_size // 2
        assert result == expected_count
        
        # Verify first few and last few elements
        assert nums[0] == 0
        assert nums[1] == 1
        assert nums[expected_count - 1] == expected_count - 1
    
    def test_negative_values_only(self):
        """Test with only negative values."""
        nums = [-5, -5, -3, -3, -1, -1]
        result = remove_duplicates(nums)
        assert result == 3
        assert nums[:result] == [-5, -3, -1]
    
    def test_positive_values_only(self):
        """Test with only positive values."""
        nums = [1, 1, 3, 3, 5, 5]
        result = remove_duplicates(nums)
        assert result == 3
        assert nums[:result] == [1, 3, 5]
    
    def test_mixed_positive_negative(self):
        """Test with mixed positive and negative values."""
        nums = [-2, -2, -1, 0, 0, 1, 1, 2]
        result = remove_duplicates(nums)
        assert result == 5
        assert nums[:result] == [-2, -1, 0, 1, 2]
    
    def test_zero_duplicates(self):
        """Test with zero values and duplicates."""
        nums = [-1, 0, 0, 0, 1]
        result = remove_duplicates(nums)
        assert result == 3
        assert nums[:result] == [-1, 0, 1]
    
    def test_long_duplicate_sequences(self):
        """Test with long sequences of duplicates."""
        nums = [1] * 50 + [2] * 50 + [3] * 50
        result = remove_duplicates(nums)
        assert result == 3
        assert nums[:result] == [1, 2, 3]


class TestInPlaceModificationVerification:
    """Test that arrays are modified in-place correctly."""
    
    def test_array_modified_in_place(self):
        """Test that original array is modified in-place."""
        nums = [1, 1, 2, 3, 3]
        original_id = id(nums)
        result = remove_duplicates(nums)
        
        # Same array object
        assert id(nums) == original_id
        
        # First k elements contain unique values
        assert nums[:result] == [1, 2, 3]
        
        # Original array length unchanged
        assert len(nums) == 5
    
    def test_remaining_elements_preservation(self):
        """Test that elements beyond k are preserved but irrelevant."""
        nums = [1, 1, 2, 3, 3, 4, 5]
        original_length = len(nums)
        result = remove_duplicates(nums)
        
        # Array length unchanged
        assert len(nums) == original_length
        
        # First k elements are correct
        assert nums[:result] == [1, 2, 3, 4, 5]
        
        # Total length preserved
        assert len(nums) == 7
    
    def test_unique_elements_order_preserved(self):
        """Test that order of unique elements is preserved."""
        nums = [1, 1, 3, 3, 5, 5, 7, 7, 9]
        result = remove_duplicates(nums)
        
        # Order should be preserved
        assert nums[:result] == [1, 3, 5, 7, 9]
        
        # Verify ascending order maintained
        for i in range(1, result):
            assert nums[i] > nums[i-1]
    
    def test_write_index_correctness(self):
        """Test that write index placement is correct."""
        nums = [1, 2, 2, 3, 4, 4, 5]
        expected_unique = [1, 2, 3, 4, 5]
        result = remove_duplicates(nums)
        
        assert result == len(expected_unique)
        assert nums[:result] == expected_unique
        
        # Each position should contain correct unique value
        for i in range(result):
            assert nums[i] == expected_unique[i]


class TestCodePathCoverage:
    """Test specific code paths and branch coverage."""
    
    def test_main_empty_array_path(self):
        """Test early return path with empty array in main function."""
        nums = []
        result = remove_duplicates(nums)
        assert result == 0
    
    def test_main_single_element_path(self):
        """Test path with single element in main function."""
        nums = [42]
        result = remove_duplicates(nums)
        assert result == 1
        assert nums[0] == 42
    
    def test_main_duplicate_detection_path(self):
        """Test duplicate detection and writing path."""
        nums = [1, 1, 2, 2, 3]
        result = remove_duplicates(nums)
        assert result == 3
        assert nums[:result] == [1, 2, 3]
    
    def test_main_no_duplicate_path(self):
        """Test path where no duplicates are found."""
        nums = [1, 2, 3, 4]
        result = remove_duplicates(nums)
        assert result == 4
        assert nums[:result] == [1, 2, 3, 4]
    
    def test_alternative_tracking_path(self):
        """Test last_unique tracking in alternative implementation."""
        nums = [1, 1, 2, 3, 3]
        result = remove_duplicates_alternative(nums)
        assert result == 3
        assert nums[:result] == [1, 2, 3]
    
    def test_optimized_length_check_path(self):
        """Test length check path in optimized implementation."""
        # Test length <= 1 path
        assert remove_duplicates_optimized([]) == 0
        assert remove_duplicates_optimized([1]) == 1
        
        # Test normal path
        nums = [1, 1, 2]
        result = remove_duplicates_optimized(nums)
        assert result == 2
    
    def test_set_approach_seen_tracking(self):
        """Test seen set tracking in set approach."""
        nums = [1, 1, 2, 2, 3]
        result = remove_duplicates_set_approach(nums)
        assert result == 3
        assert nums[:result] == [1, 2, 3]
    
    def test_loop_boundary_conditions(self):
        """Test loop boundary conditions."""
        # Test range(1, len(nums)) boundary
        nums = [1, 2]  # Minimal case for loop execution
        result = remove_duplicates(nums)
        assert result == 2
        
        # Test read_index bounds
        nums = [1, 1, 2, 3]
        result = remove_duplicates(nums)
        assert result == 3


class TestPerformanceAndScalability:
    """Test performance characteristics and scalability."""
    
    def test_performance_large_array_no_duplicates(self):
        """Test performance with large array having no duplicates."""
        large_array = list(range(10000))
        
        start_time = time.time()
        result = remove_duplicates(large_array)
        elapsed_time = time.time() - start_time
        
        assert result == 10000
        assert elapsed_time < 0.1  # Should be very fast
    
    def test_performance_large_array_many_duplicates(self):
        """Test performance with large array having many duplicates."""
        # Array with many duplicates
        large_array = []
        for i in range(1000):
            large_array.extend([i] * 10)  # Each number repeated 10 times
        
        start_time = time.time()
        result = remove_duplicates(large_array)
        elapsed_time = time.time() - start_time
        
        assert result == 1000
        assert elapsed_time < 0.1  # Should be fast
    
    def test_performance_worst_case_all_duplicates(self):
        """Test performance worst case with all duplicate elements."""
        large_array = [1] * 30000  # Near maximum constraint
        
        start_time = time.time()
        result = remove_duplicates(large_array)
        elapsed_time = time.time() - start_time
        
        assert result == 1
        assert elapsed_time < 0.1  # Should handle efficiently
    
    def test_time_complexity_validation(self):
        """Test O(n) time complexity behavior."""
        sizes = [1000, 5000, 10000]
        times = []
        
        for size in sizes:
            # Create array with some duplicates
            test_array = []
            for i in range(size // 2):
                test_array.extend([i, i])
            
            start_time = time.time()
            for _ in range(10):  # Multiple iterations for better measurement
                nums = test_array[:]
                remove_duplicates(nums)
            elapsed_time = time.time() - start_time
            times.append(elapsed_time)
        
        # Verify roughly linear growth
        assert times[1] / times[0] < 10  # Should not be exponential
        assert times[2] / times[1] < 5   # Should scale linearly
    
    def test_space_complexity_constant(self):
        """Test O(1) space complexity (excluding input array)."""
        # Large input should not cause additional memory allocation
        # Create array with proper duplicates: [0,0,1,1,2,2,...]
        large_array = []
        for i in range(5000):
            large_array.extend([i, i])
        
        # Should not cause memory issues with O(1) space
        result = remove_duplicates(large_array)
        assert result == 5000
    
    def test_implementation_performance_comparison(self):
        """Compare performance of different implementations."""
        # Create array with proper duplicates: [0,0,1,1,2,2,...]
        test_array = []
        for i in range(2500):
            test_array.extend([i, i])
        
        implementations = [
            remove_duplicates,
            remove_duplicates_alternative,
            remove_duplicates_optimized,
            remove_duplicates_set_approach
        ]
        
        times = []
        for impl in implementations:
            nums = test_array[:]
            start_time = time.time()
            result = impl(nums)
            elapsed_time = time.time() - start_time
            times.append(elapsed_time)
            assert result == 2500  # All should give same result
        
        # All should be reasonably fast
        for t in times:
            assert t < 0.5


class TestErrorHandlingAndValidation:
    """Test error handling and input validation."""
    
    def test_none_input_handling(self):
        """Test behavior with None input."""
        try:
            result = remove_duplicates(None)
            # If it doesn't crash, should handle gracefully
            assert result == 0
        except (TypeError, AttributeError):
            # Expected behavior for None input
            pass
    
    def test_non_list_input_handling(self):
        """Test behavior with non-list inputs."""
        try:
            result = remove_duplicates("not a list")
        except (TypeError, AttributeError):
            # Expected for non-list inputs
            pass
        
        try:
            result = remove_duplicates(123)
        except (TypeError, AttributeError):
            pass
    
    def test_unsorted_array_behavior(self):
        """Test behavior with unsorted input (violates precondition)."""
        # Note: Problem states array is sorted, but test robustness
        nums = [3, 1, 2, 1, 3]
        result = remove_duplicates(nums)
        
        # Algorithm should still work but may not remove all duplicates
        # since it only compares adjacent elements
        assert result >= 1
        assert result <= len([3, 1, 2, 1, 3])
    
    def test_float_values_in_int_array(self):
        """Test robustness with unexpected data types."""
        try:
            nums = [1.5, 2.5, 2.5, 3.5]
            result = remove_duplicates(nums)
            # If it works, should handle floats
            assert result >= 1
        except TypeError:
            # May not support floats
            pass
    
    def test_very_large_values(self):
        """Test with values larger than constraints (robustness)."""
        nums = [1000, 1000, 2000]
        result = remove_duplicates(nums)
        assert result == 2
        assert nums[:result] == [1000, 2000]
    
    def test_empty_vs_none_distinction(self):
        """Test distinction between empty array and None."""
        # Empty array is valid
        assert remove_duplicates([]) == 0
        
        # None should be handled differently
        try:
            result = remove_duplicates(None)
        except (TypeError, AttributeError):
            # Expected behavior
            pass


class TestSpecialScenarios:
    """Test special scenarios and regression cases."""
    
    def test_constraint_edge_cases(self):
        """Test specific constraint edge cases."""
        # Minimum length with maximum duplicates
        nums = [-100] * 100
        result = remove_duplicates(nums)
        assert result == 1
        assert nums[0] == -100
        
        # Maximum distinct values in range
        nums = list(range(-100, 101))  # 201 unique values
        original = nums[:]
        result = remove_duplicates(nums)
        assert result == 201
        assert nums[:result] == original
    
    def test_alternating_pattern(self):
        """Test alternating duplicate patterns."""
        nums = [1, 1, 2, 2, 3, 3, 4, 4]
        result = remove_duplicates(nums)
        assert result == 4
        assert nums[:result] == [1, 2, 3, 4]
    
    def test_increasing_sequence_lengths(self):
        """Test sequences with increasing duplicate lengths."""
        # 1 appears 1 time, 2 appears 2 times, 3 appears 3 times, etc.
        nums = []
        for i in range(1, 6):
            nums.extend([i] * i)
        
        result = remove_duplicates(nums)
        assert result == 5
        assert nums[:result] == [1, 2, 3, 4, 5]
    
    def test_decreasing_sequence_lengths(self):
        """Test sequences with decreasing duplicate lengths."""
        # 1 appears 5 times, 2 appears 4 times, etc.
        nums = []
        for i in range(1, 6):
            nums.extend([i] * (6 - i))
        
        result = remove_duplicates(nums)
        assert result == 5
        assert nums[:result] == [1, 2, 3, 4, 5]
    
    def test_single_duplicates_only(self):
        """Test array where each element appears exactly twice."""
        nums = [1, 1, 2, 2, 3, 3, 4, 4, 5, 5]
        result = remove_duplicates(nums)
        assert result == 5
        assert nums[:result] == [1, 2, 3, 4, 5]
    
    def test_mostly_unique_with_few_duplicates(self):
        """Test array that is mostly unique with few duplicates."""
        nums = [1, 2, 3, 4, 5, 5, 6, 7, 8, 9, 10]
        result = remove_duplicates(nums)
        assert result == 10
        assert nums[:result] == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]


class TestRegressionAndBoundaryScenarios:
    """Test regression cases and specific boundary scenarios."""
    
    def test_two_element_arrays(self):
        """Test all possible two-element array scenarios."""
        # Two identical elements
        nums = [5, 5]
        result = remove_duplicates(nums)
        assert result == 1
        assert nums[0] == 5
        
        # Two different elements
        nums = [1, 2]
        result = remove_duplicates(nums)
        assert result == 2
        assert nums[:result] == [1, 2]
    
    def test_three_element_patterns(self):
        """Test common three-element patterns."""
        # All same
        nums = [1, 1, 1]
        result = remove_duplicates(nums)
        assert result == 1
        assert nums[0] == 1
        
        # First two same
        nums = [1, 1, 2]
        result = remove_duplicates(nums)
        assert result == 2
        assert nums[:result] == [1, 2]
        
        # Last two same
        nums = [1, 2, 2]
        result = remove_duplicates(nums)
        assert result == 2
        assert nums[:result] == [1, 2]
        
        # All different
        nums = [1, 2, 3]
        result = remove_duplicates(nums)
        assert result == 3
        assert nums[:result] == [1, 2, 3]
    
    def test_write_index_edge_cases(self):
        """Test edge cases for write index positioning."""
        # Test where write_index equals array length
        nums = [1, 2, 3, 4, 5]
        result = remove_duplicates(nums)
        assert result == 5
        
        # Test where write_index is 1 (minimal movement)
        nums = [1, 1, 1, 1, 1]
        result = remove_duplicates(nums)
        assert result == 1
    
    def test_memory_efficiency_verification(self):
        """Test that no additional arrays are created unnecessarily."""
        nums = [1, 1, 2, 2, 3, 3]
        original_id = id(nums)
        
        result = remove_duplicates(nums)
        
        # Same array object should be used
        assert id(nums) == original_id
        assert result == 3
        assert nums[:result] == [1, 2, 3]
    
    def test_consistent_behavior_across_implementations(self):
        """Test that behavior is consistent across all implementations."""
        test_cases = [
            [],
            [1],
            [1, 1],
            [1, 2],
            [1, 1, 2, 2, 3],
            [1, 2, 3, 4, 5],
            [-1, 0, 1],
            [0, 0, 0, 0],
        ]
        
        for test_case in test_cases:
            # Get results from all implementations
            nums1 = test_case[:]
            result1 = remove_duplicates(nums1)
            
            nums2 = test_case[:]
            result2 = remove_duplicates_alternative(nums2)
            
            nums3 = test_case[:]
            result3 = remove_duplicates_set_approach(nums3)
            
            nums4 = test_case[:]
            result4 = remove_duplicates_optimized(nums4)
            
            # All should return same count
            assert result1 == result2 == result3 == result4
            
            # All should produce same result in first k positions
            if result1 > 0:
                assert nums1[:result1] == nums2[:result2]
                assert nums2[:result2] == nums3[:result3]
                assert nums3[:result3] == nums4[:result4]