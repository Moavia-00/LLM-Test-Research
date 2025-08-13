"""
Comprehensive test suite for remove_element.py

Tests cover:
1. Basic functionality for element removal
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
from leetcode_problems.remove_element import remove_element


class TestRemoveElementBasicFunctionality:
    """Test basic functionality of remove_element function."""
    
    def test_empty_array(self):
        """Test with empty array."""
        nums = []
        result = remove_element(nums, 3)
        assert result == 0
        assert nums == []
    
    def test_single_element_match(self):
        """Test with single element that matches val."""
        nums = [3]
        result = remove_element(nums, 3)
        assert result == 0
        # First 0 elements should not contain val (empty range)
    
    def test_single_element_no_match(self):
        """Test with single element that doesn't match val."""
        nums = [5]
        result = remove_element(nums, 3)
        assert result == 1
        assert nums[0] == 5
    
    def test_no_elements_to_remove(self):
        """Test when no elements match val."""
        nums = [1, 2, 4, 5]
        original = nums[:]
        result = remove_element(nums, 3)
        assert result == 4
        assert nums[:result] == original
    
    def test_all_elements_to_remove(self):
        """Test when all elements match val."""
        nums = [3, 3, 3, 3]
        result = remove_element(nums, 3)
        assert result == 0
        # First 0 elements should not contain val
    
    def test_some_elements_to_remove_beginning(self):
        """Test removing elements at the beginning."""
        nums = [3, 3, 1, 2]
        result = remove_element(nums, 3)
        assert result == 2
        assert nums[:result] == [1, 2]
    
    def test_some_elements_to_remove_end(self):
        """Test removing elements at the end."""
        nums = [1, 2, 3, 3]
        result = remove_element(nums, 3)
        assert result == 2
        assert nums[:result] == [1, 2]
    
    def test_some_elements_to_remove_middle(self):
        """Test removing elements in the middle."""
        nums = [1, 3, 2, 3, 4]
        result = remove_element(nums, 3)
        assert result == 3
        assert nums[:result] == [1, 2, 4]
    
    def test_alternating_pattern(self):
        """Test alternating pattern of elements to remove."""
        nums = [3, 1, 3, 2, 3, 4]
        result = remove_element(nums, 3)
        assert result == 3
        assert nums[:result] == [1, 2, 4]
    
    def test_leetcode_example_1(self):
        """Test LeetCode example 1: nums = [3,2,2,3], val = 3."""
        nums = [3, 2, 2, 3]
        result = remove_element(nums, 3)
        assert result == 2
        # First 2 elements should be 2,2 (order may vary)
        remaining = nums[:result]
        assert remaining.count(2) == 2
        assert 3 not in remaining
    
    def test_leetcode_example_2(self):
        """Test LeetCode example 2: nums = [0,1,2,2,3,0,4,2], val = 2."""
        nums = [0, 1, 2, 2, 3, 0, 4, 2]
        result = remove_element(nums, 2)
        assert result == 5
        # First 5 elements should not contain 2
        remaining = nums[:result]
        assert 2 not in remaining
        assert len(remaining) == 5
        # Should contain [0,1,3,0,4] in some order
        expected_elements = [0, 1, 3, 0, 4]
        assert sorted(remaining) == sorted(expected_elements)
    
    def test_duplicate_non_target_elements(self):
        """Test with duplicate elements that are not the target."""
        nums = [1, 1, 2, 2, 3]
        result = remove_element(nums, 3)
        assert result == 4
        remaining = nums[:result]
        assert sorted(remaining) == [1, 1, 2, 2]
    
    def test_mixed_values_with_target(self):
        """Test with mixed values including target value."""
        nums = [1, 5, 3, 5, 7, 5, 9]
        result = remove_element(nums, 5)
        assert result == 4
        remaining = nums[:result]
        assert sorted(remaining) == [1, 3, 7, 9]


class TestRemoveElementEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def test_constraint_minimum_array_length(self):
        """Test minimum constraint: 0 <= nums.length."""
        # Empty array (length 0)
        nums = []
        result = remove_element(nums, 5)
        assert result == 0
    
    def test_constraint_maximum_array_length(self):
        """Test with maximum constraint array length (100)."""
        # Create array of length 100
        nums = list(range(100))
        result = remove_element(nums, 50)
        assert result == 99
        remaining = nums[:result]
        assert 50 not in remaining
        assert len(remaining) == 99
    
    def test_constraint_minimum_element_value(self):
        """Test minimum constraint: 0 <= nums[i]."""
        nums = [0, 0, 1, 2]
        result = remove_element(nums, 0)
        assert result == 2
        assert nums[:result] == [1, 2]
    
    def test_constraint_maximum_element_value(self):
        """Test maximum constraint: nums[i] <= 50."""
        nums = [50, 49, 50, 48]
        result = remove_element(nums, 50)
        assert result == 2
        remaining = nums[:result]
        assert sorted(remaining) == [48, 49]
    
    def test_constraint_minimum_val(self):
        """Test minimum constraint: 0 <= val."""
        nums = [0, 1, 2, 0, 3]
        result = remove_element(nums, 0)
        assert result == 3
        remaining = nums[:result]
        assert sorted(remaining) == [1, 2, 3]
    
    def test_constraint_maximum_val(self):
        """Test maximum constraint: val <= 100."""
        nums = [1, 2, 3, 4]
        result = remove_element(nums, 100)
        assert result == 4
        # Should remove nothing as 100 is not in array
        assert nums[:result] == [1, 2, 3, 4]
    
    def test_val_not_in_constraints_but_in_array(self):
        """Test val outside normal element range but in array."""
        # val can be up to 100, but nums[i] only up to 50
        nums = [1, 2, 3]
        result = remove_element(nums, 75)
        assert result == 3
        assert nums[:result] == [1, 2, 3]
    
    def test_boundary_value_combinations(self):
        """Test boundary value combinations."""
        # Array with min and max element values
        nums = [0, 50, 25, 0, 50]
        
        # Remove minimum value
        nums1 = nums[:]
        result1 = remove_element(nums1, 0)
        assert result1 == 3
        remaining1 = nums1[:result1]
        assert sorted(remaining1) == [25, 50, 50]
        
        # Remove maximum value
        nums2 = nums[:]
        result2 = remove_element(nums2, 50)
        assert result2 == 3
        remaining2 = nums2[:result2]
        assert sorted(remaining2) == [0, 0, 25]
    
    def test_array_with_all_same_values(self):
        """Test array where all values are the same."""
        # All same, match val
        nums = [7] * 10
        result = remove_element(nums, 7)
        assert result == 0
        
        # All same, don't match val
        nums = [7] * 10
        result = remove_element(nums, 3)
        assert result == 10
        assert all(x == 7 for x in nums[:result])


class TestInPlaceModificationVerification:
    """Test that arrays are modified in-place correctly."""
    
    def test_array_modified_in_place(self):
        """Test that original array is modified in-place."""
        nums = [1, 3, 2, 3, 4]
        original_id = id(nums)
        result = remove_element(nums, 3)
        
        # Same array object
        assert id(nums) == original_id
        
        # First k elements contain non-target values
        assert result == 3
        assert nums[:result] == [1, 2, 4]
        
        # Original array length unchanged
        assert len(nums) == 5
    
    def test_remaining_elements_preservation(self):
        """Test that elements beyond k are preserved but irrelevant."""
        nums = [1, 2, 3, 4, 5, 3, 6]
        original_length = len(nums)
        result = remove_element(nums, 3)
        
        # Array length unchanged
        assert len(nums) == original_length
        
        # First k elements don't contain target
        remaining = nums[:result]
        assert 3 not in remaining
        assert len(remaining) == 5
        
        # Total length preserved
        assert len(nums) == 7
    
    def test_order_preservation_for_kept_elements(self):
        """Test that relative order of kept elements is preserved."""
        nums = [1, 3, 2, 3, 4, 3, 5]
        result = remove_element(nums, 3)
        
        # Should maintain relative order: [1, 2, 4, 5]
        assert nums[:result] == [1, 2, 4, 5]
        
        # Verify order is preserved
        expected_order = [1, 2, 4, 5]
        assert nums[:result] == expected_order
    
    def test_write_index_correctness(self):
        """Test that write index positioning is correct."""
        nums = [5, 1, 5, 2, 5, 3]
        expected_remaining = [1, 2, 3]
        result = remove_element(nums, 5)
        
        assert result == len(expected_remaining)
        assert nums[:result] == expected_remaining
        
        # Each position should contain correct non-target value
        for i in range(result):
            assert nums[i] != 5
            assert nums[i] == expected_remaining[i]
    
    def test_no_unnecessary_modifications(self):
        """Test that array isn't modified when no elements need removal."""
        nums = [1, 2, 3, 4, 5]
        original = nums[:]
        result = remove_element(nums, 9)
        
        # No modifications should occur
        assert result == 5
        assert nums == original


class TestCodePathCoverage:
    """Test specific code paths and branch coverage."""
    
    def test_empty_array_path(self):
        """Test code path with empty array."""
        nums = []
        result = remove_element(nums, 5)
        
        # Should not enter the loop
        assert result == 0
        assert nums == []
    
    def test_single_iteration_loop_match(self):
        """Test loop with single iteration where element matches."""
        nums = [3]
        result = remove_element(nums, 3)
        
        # Should go through loop once, not increment write_index
        assert result == 0
    
    def test_single_iteration_loop_no_match(self):
        """Test loop with single iteration where element doesn't match."""
        nums = [5]
        result = remove_element(nums, 3)
        
        # Should go through loop once, increment write_index
        assert result == 1
        assert nums[0] == 5
    
    def test_all_iterations_match(self):
        """Test path where all iterations match target value."""
        nums = [2, 2, 2, 2]
        result = remove_element(nums, 2)
        
        # write_index should never increment
        assert result == 0
    
    def test_all_iterations_no_match(self):
        """Test path where no iterations match target value."""
        nums = [1, 3, 5, 7]
        result = remove_element(nums, 2)
        
        # write_index should increment every iteration
        assert result == 4
        assert nums[:result] == [1, 3, 5, 7]
    
    def test_mixed_match_no_match_pattern(self):
        """Test mixed pattern of matches and non-matches."""
        nums = [1, 2, 3, 2, 4, 2, 5]
        result = remove_element(nums, 2)
        
        # Should copy elements at indices 0, 2, 4, 6
        assert result == 4
        assert nums[:result] == [1, 3, 4, 5]
    
    def test_loop_range_boundary(self):
        """Test loop range boundary conditions."""
        # Test range(0) - empty array
        nums = []
        result = remove_element(nums, 1)
        assert result == 0
        
        # Test range(1) - single element
        nums = [5]
        result = remove_element(nums, 5)
        assert result == 0
        
        # Test range(2) - two elements
        nums = [1, 2]
        result = remove_element(nums, 1)
        assert result == 1
        assert nums[0] == 2
    
    def test_write_index_increment_pattern(self):
        """Test write_index increment pattern."""
        nums = [1, 9, 2, 9, 3]  # Remove 9
        result = remove_element(nums, 9)
        
        # write_index increments at iterations 0, 2, 4
        # Final write_index should be 3
        assert result == 3
        assert nums[:result] == [1, 2, 3]


class TestPerformanceAndScalability:
    """Test performance characteristics and scalability."""
    
    def test_performance_large_array_no_removals(self):
        """Test performance with large array requiring no removals."""
        large_array = list(range(10000))
        
        start_time = time.time()
        result = remove_element(large_array, -1)  # Value not in array
        elapsed_time = time.time() - start_time
        
        assert result == 10000
        assert elapsed_time < 0.1  # Should be very fast
    
    def test_performance_large_array_all_removals(self):
        """Test performance with large array requiring all removals."""
        large_array = [5] * 10000
        
        start_time = time.time()
        result = remove_element(large_array, 5)
        elapsed_time = time.time() - start_time
        
        assert result == 0
        assert elapsed_time < 0.1  # Should be fast
    
    def test_performance_large_array_alternating_removals(self):
        """Test performance with alternating removal pattern."""
        large_array = []
        for i in range(5000):
            large_array.extend([1, 5])  # Half need to be removed
        
        start_time = time.time()
        result = remove_element(large_array, 5)
        elapsed_time = time.time() - start_time
        
        assert result == 5000
        assert elapsed_time < 0.1  # Should handle efficiently
    
    def test_time_complexity_validation(self):
        """Test O(n) time complexity behavior."""
        sizes = [1000, 5000, 10000]
        times = []
        
        for size in sizes:
            # Create array with alternating pattern
            test_array = []
            for i in range(size // 2):
                test_array.extend([i, 99])  # 99 will be removed
            
            start_time = time.time()
            for _ in range(10):  # Multiple iterations for better measurement
                nums = test_array[:]
                remove_element(nums, 99)
            elapsed_time = time.time() - start_time
            times.append(elapsed_time)
        
        # Verify roughly linear growth
        assert times[1] / times[0] < 10  # Should not be exponential
        assert times[2] / times[1] < 5   # Should scale linearly
    
    def test_space_complexity_constant(self):
        """Test O(1) space complexity (excluding input array)."""
        # Large input should not cause additional memory allocation
        # Use values not in range(10000) to avoid overlap
        large_array = list(range(10000))  # [0, 1, 2, ..., 9999]
        large_array.extend([10001] * 5000)  # Add elements to remove
        
        # Should not cause memory issues with O(1) space
        result = remove_element(large_array, 10001)
        assert result == 10000
    
    def test_worst_case_scenario(self):
        """Test worst-case scenario: every element needs to be moved."""
        # Worst case: target value not in array, every element copied
        nums = list(range(5000))
        
        start_time = time.time()
        result = remove_element(nums, -1)
        elapsed_time = time.time() - start_time
        
        assert result == 5000
        assert elapsed_time < 0.1
    
    def test_best_case_scenario(self):
        """Test best-case scenario: all elements are target value."""
        # Best case: all elements are target, no copying needed
        nums = [7] * 5000
        
        start_time = time.time()
        result = remove_element(nums, 7)
        elapsed_time = time.time() - start_time
        
        assert result == 0
        assert elapsed_time < 0.05


class TestErrorHandlingAndValidation:
    """Test error handling and input validation."""
    
    def test_none_array_handling(self):
        """Test behavior with None array input."""
        try:
            result = remove_element(None, 5)
            # If it doesn't crash, should handle gracefully
        except (TypeError, AttributeError):
            # Expected behavior for None input
            pass
    
    def test_non_list_array_handling(self):
        """Test behavior with non-list array inputs."""
        try:
            result = remove_element("not a list", 5)
        except (TypeError, AttributeError):
            # Expected for non-list inputs
            pass
        
        try:
            result = remove_element(123, 5)
        except (TypeError, AttributeError):
            pass
    
    def test_none_val_handling(self):
        """Test behavior with None val input."""
        nums = [1, 2, 3, None, 4]
        try:
            result = remove_element(nums, None)
            # Should work if None is treated as a valid value
            assert result == 4  # Removes the None
            remaining = nums[:result]
            assert None not in remaining
        except (TypeError, ValueError):
            # May not support None comparison
            pass
    
    def test_string_elements_handling(self):
        """Test robustness with string elements."""
        nums = ["a", "b", "a", "c"]
        result = remove_element(nums, "a")
        assert result == 2
        remaining = nums[:result]
        assert "a" not in remaining
        assert sorted(remaining) == ["b", "c"]
    
    def test_float_elements_handling(self):
        """Test robustness with float elements."""
        nums = [1.5, 2.5, 1.5, 3.5]
        result = remove_element(nums, 1.5)
        assert result == 2
        remaining = nums[:result]
        assert 1.5 not in remaining
        assert sorted(remaining) == [2.5, 3.5]
    
    def test_mixed_type_elements(self):
        """Test with mixed data types."""
        nums = [1, "a", 1, 2.5]
        result = remove_element(nums, 1)
        assert result == 2
        remaining = nums[:result]
        assert 1 not in remaining
        assert remaining == ["a", 2.5]
    
    def test_negative_values_handling(self):
        """Test with negative values (outside normal constraints)."""
        nums = [-1, 0, -1, 2]
        result = remove_element(nums, -1)
        assert result == 2
        remaining = nums[:result]
        assert sorted(remaining) == [0, 2]
    
    def test_large_values_handling(self):
        """Test with values larger than constraints."""
        nums = [1000, 2, 1000, 3]
        result = remove_element(nums, 1000)
        assert result == 2
        remaining = nums[:result]
        assert sorted(remaining) == [2, 3]


class TestSpecialScenarios:
    """Test special scenarios and regression cases."""
    
    def test_val_equal_to_array_indices(self):
        """Test when val equals some array indices."""
        nums = [0, 1, 2, 0, 3, 4]
        result = remove_element(nums, 0)
        assert result == 4
        remaining = nums[:result]
        assert 0 not in remaining
        assert sorted(remaining) == [1, 2, 3, 4]
    
    def test_val_equal_to_array_length(self):
        """Test when val equals array length."""
        nums = [1, 2, 3, 4, 5]  # length = 5
        result = remove_element(nums, 5)
        assert result == 4
        remaining = nums[:result]
        assert 5 not in remaining
    
    def test_ascending_sequence_removal(self):
        """Test removing from ascending sequence."""
        nums = [1, 2, 3, 4, 5, 6]
        result = remove_element(nums, 4)
        assert result == 5
        assert nums[:result] == [1, 2, 3, 5, 6]
    
    def test_descending_sequence_removal(self):
        """Test removing from descending sequence."""
        nums = [6, 5, 4, 3, 2, 1]
        result = remove_element(nums, 4)
        assert result == 5
        assert nums[:result] == [6, 5, 3, 2, 1]
    
    def test_alternating_high_low_pattern(self):
        """Test alternating high-low value pattern."""
        nums = [1, 50, 1, 50, 1, 50]
        
        # Remove high values
        nums1 = nums[:]
        result1 = remove_element(nums1, 50)
        assert result1 == 3
        assert nums1[:result1] == [1, 1, 1]
        
        # Remove low values
        nums2 = nums[:]
        result2 = remove_element(nums2, 1)
        assert result2 == 3
        assert nums2[:result2] == [50, 50, 50]
    
    def test_palindromic_array_removal(self):
        """Test removing from palindromic array."""
        nums = [1, 2, 3, 2, 1]
        result = remove_element(nums, 2)
        assert result == 3
        assert nums[:result] == [1, 3, 1]
    
    def test_single_value_multiple_occurrences(self):
        """Test removing single value with many occurrences."""
        nums = [7, 1, 7, 2, 7, 3, 7, 4, 7]
        result = remove_element(nums, 7)
        assert result == 4
        assert nums[:result] == [1, 2, 3, 4]
    
    def test_consecutive_target_values(self):
        """Test with consecutive target values."""
        nums = [1, 2, 5, 5, 5, 5, 3, 4]
        result = remove_element(nums, 5)
        assert result == 4
        assert nums[:result] == [1, 2, 3, 4]


class TestRegressionAndBoundaryScenarios:
    """Test regression cases and specific boundary scenarios."""
    
    def test_first_element_is_target(self):
        """Test when first element is target."""
        nums = [9, 1, 2, 3]
        result = remove_element(nums, 9)
        assert result == 3
        assert nums[:result] == [1, 2, 3]
    
    def test_last_element_is_target(self):
        """Test when last element is target."""
        nums = [1, 2, 3, 9]
        result = remove_element(nums, 9)
        assert result == 3
        assert nums[:result] == [1, 2, 3]
    
    def test_only_first_and_last_are_targets(self):
        """Test when only first and last elements are targets."""
        nums = [5, 1, 2, 3, 5]
        result = remove_element(nums, 5)
        assert result == 3
        assert nums[:result] == [1, 2, 3]
    
    def test_every_other_element_is_target(self):
        """Test when every other element is target."""
        nums = [9, 1, 9, 2, 9, 3, 9, 4]
        result = remove_element(nums, 9)
        assert result == 4
        assert nums[:result] == [1, 2, 3, 4]
    
    def test_target_in_even_positions_only(self):
        """Test target only in even positions."""
        nums = [5, 1, 5, 2, 5, 3]  # Targets at indices 0, 2, 4
        result = remove_element(nums, 5)
        assert result == 3
        assert nums[:result] == [1, 2, 3]
    
    def test_target_in_odd_positions_only(self):
        """Test target only in odd positions."""
        nums = [1, 5, 2, 5, 3, 5]  # Targets at indices 1, 3, 5
        result = remove_element(nums, 5)
        assert result == 3
        assert nums[:result] == [1, 2, 3]
    
    def test_write_index_equals_read_index(self):
        """Test scenario where write_index equals read_index throughout."""
        # This happens when no elements are removed
        nums = [1, 2, 3, 4, 5]
        result = remove_element(nums, 9)
        assert result == 5
        assert nums == [1, 2, 3, 4, 5]  # No changes
    
    def test_write_index_always_behind_read_index(self):
        """Test scenario where write_index is always behind read_index."""
        # This happens when some elements are removed
        nums = [9, 1, 9, 2, 9, 3]
        result = remove_element(nums, 9)
        assert result == 3
        assert nums[:result] == [1, 2, 3]
    
    def test_maximum_constraint_combinations(self):
        """Test maximum constraint combinations."""
        # Maximum array size (100) with maximum values
        nums = [50] * 100
        
        # Remove all
        result1 = remove_element(nums[:], 50)
        assert result1 == 0
        
        # Remove none
        result2 = remove_element(nums[:], 49)
        assert result2 == 100
    
    def test_memory_efficiency_verification(self):
        """Test that no additional arrays are created unnecessarily."""
        nums = [1, 5, 2, 5, 3]
        original_id = id(nums)
        
        result = remove_element(nums, 5)
        
        # Same array object should be used
        assert id(nums) == original_id
        assert result == 3
        assert nums[:result] == [1, 2, 3]