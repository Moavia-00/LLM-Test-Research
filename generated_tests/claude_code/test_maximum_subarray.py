"""
Comprehensive pytest unit tests for maximum_subarray.py

Tests cover:
- Complete coverage of all code paths
- Edge cases and boundary conditions  
- Clear, descriptive test names
- Appropriate assertions that catch bugs
- Performance considerations
- Error handling validation
"""

import pytest
import time
from typing import List
from leetcode_problems.maximum_subarray import (
    max_sub_array,
    max_sub_array_divide_conquer,
    max_sub_array_with_indices
)


class TestMaxSubArray:
    """Test cases for max_sub_array function (Kadane's algorithm)"""
    
    def test_empty_array(self):
        """Test with empty array"""
        assert max_sub_array([]) == 0
    
    def test_single_positive_element(self):
        """Test with single positive element"""
        assert max_sub_array([5]) == 5
    
    def test_single_negative_element(self):
        """Test with single negative element"""
        assert max_sub_array([-3]) == -3
    
    def test_single_zero_element(self):
        """Test with single zero element"""
        assert max_sub_array([0]) == 0
    
    def test_all_positive_elements(self):
        """Test with all positive elements - should return sum of all"""
        assert max_sub_array([1, 2, 3, 4, 5]) == 15
        assert max_sub_array([10, 20, 30]) == 60
    
    def test_all_negative_elements(self):
        """Test with all negative elements - should return maximum element"""
        assert max_sub_array([-5, -2, -8, -1]) == -1
        assert max_sub_array([-10, -3, -7, -1, -9]) == -1
    
    def test_mixed_positive_negative(self):
        """Test with mix of positive and negative elements"""
        assert max_sub_array([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6  # [4,-1,2,1]
        assert max_sub_array([5, 4, -1, 7, 8]) == 23  # entire array
        assert max_sub_array([1]) == 1
    
    def test_alternating_positive_negative(self):
        """Test alternating positive and negative values"""
        assert max_sub_array([1, -1, 1, -1, 1]) == 1
        assert max_sub_array([5, -2, 3, -1, 4]) == 9  # [5,-2,3,-1,4]
    
    def test_zeros_in_array(self):
        """Test arrays containing zeros"""
        assert max_sub_array([0, 0, 0]) == 0
        assert max_sub_array([1, 0, -1, 0, 2]) == 2
        assert max_sub_array([-1, 0, -2, 0, -3]) == 0
    
    def test_maximum_at_beginning(self):
        """Test when maximum subarray is at the beginning"""
        assert max_sub_array([5, 3, -10, -5, -2]) == 8  # [5,3]
    
    def test_maximum_at_end(self):
        """Test when maximum subarray is at the end"""
        assert max_sub_array([-5, -10, 3, 5]) == 8  # [3,5]
    
    def test_maximum_in_middle(self):
        """Test when maximum subarray is in the middle"""
        assert max_sub_array([-1, 5, 3, -10]) == 8  # [5,3]
    
    def test_entire_array_is_maximum(self):
        """Test when entire array forms the maximum subarray"""
        assert max_sub_array([1, 2, 3, 4]) == 10
        assert max_sub_array([2, -1, 3, -1, 2]) == 5
    
    def test_large_numbers(self):
        """Test with large numbers within constraints"""
        assert max_sub_array([10000, -5000, 10000]) == 15000
        assert max_sub_array([-10000, -9999]) == -9999
    
    def test_performance_large_array(self):
        """Test performance with large array"""
        large_array = [1, -1] * 50000  # 100k elements
        start_time = time.time()
        result = max_sub_array(large_array)
        end_time = time.time()
        
        assert result == 1
        assert end_time - start_time < 1.0  # Should complete in under 1 second


class TestMaxSubArrayDivideConquer:
    """Test cases for max_sub_array_divide_conquer function"""
    
    def test_empty_array(self):
        """Test with empty array"""
        assert max_sub_array_divide_conquer([]) == 0
    
    def test_single_positive_element(self):
        """Test with single positive element"""
        assert max_sub_array_divide_conquer([5]) == 5
    
    def test_single_negative_element(self):
        """Test with single negative element"""
        assert max_sub_array_divide_conquer([-3]) == -3
    
    def test_two_elements_both_positive(self):
        """Test with two positive elements"""
        assert max_sub_array_divide_conquer([3, 5]) == 8
    
    def test_two_elements_both_negative(self):
        """Test with two negative elements"""
        assert max_sub_array_divide_conquer([-5, -3]) == -3
    
    def test_two_elements_mixed(self):
        """Test with two mixed elements"""
        assert max_sub_array_divide_conquer([5, -3]) == 5
        assert max_sub_array_divide_conquer([-5, 3]) == 3
    
    def test_all_positive_elements(self):
        """Test with all positive elements"""
        assert max_sub_array_divide_conquer([1, 2, 3, 4, 5]) == 15
    
    def test_all_negative_elements(self):
        """Test with all negative elements"""
        assert max_sub_array_divide_conquer([-5, -2, -8, -1]) == -1
    
    def test_mixed_positive_negative(self):
        """Test with mix of positive and negative elements"""
        assert max_sub_array_divide_conquer([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
        assert max_sub_array_divide_conquer([5, 4, -1, 7, 8]) == 23
    
    def test_crossing_maximum(self):
        """Test when maximum subarray crosses the middle"""
        assert max_sub_array_divide_conquer([1, 2, -1, 3, 4]) == 9
        assert max_sub_array_divide_conquer([-1, 3, -1, 2, -1]) == 4  # [3,-1,2]
    
    def test_left_half_maximum(self):
        """Test when maximum is in left half"""
        assert max_sub_array_divide_conquer([5, 3, -10, -5, -2]) == 8
    
    def test_right_half_maximum(self):
        """Test when maximum is in right half"""
        assert max_sub_array_divide_conquer([-5, -10, 3, 5]) == 8
    
    def test_consistency_with_kadane(self):
        """Test that divide-and-conquer gives same results as Kadane's algorithm"""
        test_cases = [
            [1, -3, 2, 1, -1],
            [-2, -3, 4, -1, -2, 1, 5, -3],
            [1, 2, 3, 4, 5],
            [-5, -2, -8, -1],
            [0, 0, 0],
            [5, -10, 3, 8, -2, 4],
        ]
        
        for nums in test_cases:
            kadane_result = max_sub_array(nums)
            dc_result = max_sub_array_divide_conquer(nums)
            assert kadane_result == dc_result, f"Mismatch for {nums}: Kadane={kadane_result}, DC={dc_result}"


class TestMaxSubArrayWithIndices:
    """Test cases for max_sub_array_with_indices function"""
    
    def test_empty_array(self):
        """Test with empty array"""
        result = max_sub_array_with_indices([])
        assert result == (0, -1, -1)
    
    def test_single_element(self):
        """Test with single element"""
        assert max_sub_array_with_indices([5]) == (5, 0, 0)
        assert max_sub_array_with_indices([-3]) == (-3, 0, 0)
        assert max_sub_array_with_indices([0]) == (0, 0, 0)
    
    def test_all_positive_elements(self):
        """Test with all positive elements - indices should span entire array"""
        assert max_sub_array_with_indices([1, 2, 3]) == (6, 0, 2)
        assert max_sub_array_with_indices([5, 10]) == (15, 0, 1)
    
    def test_all_negative_elements(self):
        """Test with all negative elements - should return max element and its index"""
        assert max_sub_array_with_indices([-5, -2, -8, -1]) == (-1, 3, 3)
        assert max_sub_array_with_indices([-10, -3, -7]) == (-3, 1, 1)
    
    def test_mixed_elements_with_known_indices(self):
        """Test with mixed elements where we know the expected indices"""
        # [-2,1,-3,4,-1,2,1,-5,4] -> max subarray [4,-1,2,1] at indices 3-6
        result = max_sub_array_with_indices([-2, 1, -3, 4, -1, 2, 1, -5, 4])
        assert result == (6, 3, 6)
        
        # [5,4,-1,7,8] -> entire array at indices 0-4
        assert max_sub_array_with_indices([5, 4, -1, 7, 8]) == (23, 0, 4)
    
    def test_maximum_at_beginning(self):
        """Test when maximum subarray is at the beginning"""
        assert max_sub_array_with_indices([5, 3, -10, -5]) == (8, 0, 1)
    
    def test_maximum_at_end(self):
        """Test when maximum subarray is at the end"""
        assert max_sub_array_with_indices([-5, -10, 3, 5]) == (8, 2, 3)
    
    def test_maximum_in_middle(self):
        """Test when maximum subarray is in the middle"""
        assert max_sub_array_with_indices([-1, 5, 3, -10]) == (8, 1, 2)
    
    def test_single_element_maximum(self):
        """Test when maximum is a single element in the middle"""
        assert max_sub_array_with_indices([-5, 10, -3, -2]) == (10, 1, 1)
    
    def test_multiple_negative_start_transitions(self):
        """Test complex case with multiple transitions where curr_sum goes negative"""
        # This tests the temp_start tracking logic
        result = max_sub_array_with_indices([-1, 2, -3, 4, 5])
        assert result == (9, 3, 4)  # [4,5]
    
    def test_zeros_in_array(self):
        """Test arrays containing zeros"""
        assert max_sub_array_with_indices([0, 0, 0]) == (0, 0, 0)
        assert max_sub_array_with_indices([-1, 0, -2]) == (0, 1, 1)
        assert max_sub_array_with_indices([1, 0, 2]) == (3, 0, 2)
    
    def test_consistency_with_max_sum(self):
        """Test that the sum matches what max_sub_array returns"""
        test_cases = [
            [1, -3, 2, 1, -1],
            [-2, -3, 4, -1, -2, 1, 5, -3],
            [1, 2, 3, 4, 5],
            [-5, -2, -8, -1],
            [0, 0, 0],
            [5, -10, 3, 8, -2, 4],
            [-1, 2, -3, 4, 5],
        ]
        
        for nums in test_cases:
            expected_sum = max_sub_array(nums)
            actual_sum, start, end = max_sub_array_with_indices(nums)
            assert expected_sum == actual_sum, f"Sum mismatch for {nums}: expected={expected_sum}, actual={actual_sum}"
            
            # Verify indices are valid (unless empty array case)
            if nums:
                assert 0 <= start <= end < len(nums), f"Invalid indices for {nums}: start={start}, end={end}"
                
                # Verify the subarray sum is correct
                if start != -1 and end != -1:
                    subarray_sum = sum(nums[start:end+1])
                    assert subarray_sum == actual_sum, f"Subarray sum mismatch for {nums[start:end+1]}: expected={actual_sum}, actual={subarray_sum}"


class TestEdgeCasesAndBoundaryConditions:
    """Additional edge cases and boundary condition tests"""
    
    def test_maximum_constraint_values(self):
        """Test with values at the constraint boundaries"""
        # Test with maximum positive and negative values from constraints
        max_val = 10**4
        min_val = -10**4
        
        assert max_sub_array([max_val]) == max_val
        assert max_sub_array([min_val]) == min_val
        assert max_sub_array([max_val, min_val, max_val]) == max_val
        
        # Same tests for divide and conquer
        assert max_sub_array_divide_conquer([max_val]) == max_val
        assert max_sub_array_divide_conquer([min_val]) == min_val
        assert max_sub_array_divide_conquer([max_val, min_val, max_val]) == max_val
    
    def test_array_length_boundaries(self):
        """Test with arrays of different lengths"""
        # Length 1 (minimum constraint)
        assert max_sub_array([42]) == 42
        
        # Length 2
        assert max_sub_array([1, 2]) == 3
        assert max_sub_array([1, -2]) == 1
        
        # Odd length
        assert max_sub_array([1, -2, 3, -4, 5]) == 5
        
        # Even length  
        assert max_sub_array([1, -2, 3, -4]) == 3
    
    def test_sum_overflow_considerations(self):
        """Test cases that might cause integer overflow in other languages"""
        # Large positive sums
        large_positives = [9999] * 10
        expected = 9999 * 10
        assert max_sub_array(large_positives) == expected
        assert max_sub_array_divide_conquer(large_positives) == expected
        
        # Mix that results in large sum
        mixed = [5000, 5000, -1, 5000, 5000]
        expected = 19999
        assert max_sub_array(mixed) == expected
        assert max_sub_array_divide_conquer(mixed) == expected


class TestErrorHandlingAndRobustness:
    """Test error handling and robustness"""
    
    def test_type_consistency(self):
        """Test that functions handle edge cases consistently"""
        test_cases = [
            [],
            [0],
            [1],
            [-1],
            [1, -1],
            [-1, 1],
            [0, 0],
        ]
        
        for nums in test_cases:
            kadane_result = max_sub_array(nums)
            dc_result = max_sub_array_divide_conquer(nums)
            indices_result = max_sub_array_with_indices(nums)
            
            # All should return integers for the sum
            assert isinstance(kadane_result, int), f"Kadane should return int for {nums}"
            assert isinstance(dc_result, int), f"DC should return int for {nums}"
            assert isinstance(indices_result[0], int), f"Indices should return int sum for {nums}"
            
            # Kadane and DC should match
            assert kadane_result == dc_result, f"Algorithm mismatch for {nums}"
            
            # Indices sum should match others
            assert kadane_result == indices_result[0], f"Indices sum mismatch for {nums}"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])