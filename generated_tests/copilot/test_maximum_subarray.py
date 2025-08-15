"""
Comprehensive pytest unit tests for maximum_subarray.py

Tests cover:
- All three main functions: max_sub_array, max_sub_array_divide_conquer, max_sub_array_with_indices
- Edge cases: empty arrays, single elements, all negative, all positive
- Boundary conditions: minimum/maximum values, large arrays
- Performance considerations for large inputs
- Error handling validation
- Correctness verification across different algorithms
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
    """Test cases for max_sub_array function using Kadane's algorithm."""
    
    def test_basic_examples(self):
        """Test the basic examples from LeetCode problem statement."""
        # Example 1
        assert max_sub_array([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
        
        # Example 2
        assert max_sub_array([1]) == 1
        
        # Example 3
        assert max_sub_array([5, 4, -1, 7, 8]) == 23
    
    def test_empty_array(self):
        """Test behavior with empty array."""
        assert max_sub_array([]) == 0
    
    def test_single_element_positive(self):
        """Test single positive element."""
        assert max_sub_array([5]) == 5
        assert max_sub_array([1]) == 1
        assert max_sub_array([100]) == 100
    
    def test_single_element_negative(self):
        """Test single negative element."""
        assert max_sub_array([-5]) == -5
        assert max_sub_array([-1]) == -1
        assert max_sub_array([-100]) == -100
    
    def test_all_negative_numbers(self):
        """Test array with all negative numbers."""
        assert max_sub_array([-3, -2, -5, -1]) == -1
        assert max_sub_array([-10, -20, -5, -15]) == -5
        assert max_sub_array([-1, -1, -1, -1]) == -1
    
    def test_all_positive_numbers(self):
        """Test array with all positive numbers."""
        assert max_sub_array([1, 2, 3, 4, 5]) == 15
        assert max_sub_array([10, 20, 30]) == 60
        assert max_sub_array([5, 5, 5, 5]) == 20
    
    def test_mixed_positive_negative(self):
        """Test arrays with mixed positive and negative numbers."""
        assert max_sub_array([1, -3, 2, 1, -1]) == 3
        assert max_sub_array([-1, 2, 3, -4, 5, 6, -7, 8]) == 13
        assert max_sub_array([2, -1, 2, -1, 2]) == 4
    
    def test_alternating_pattern(self):
        """Test alternating positive and negative patterns."""
        assert max_sub_array([1, -1, 1, -1, 1]) == 1
        assert max_sub_array([-1, 1, -1, 1, -1]) == 1
        assert max_sub_array([5, -2, 4, -1, 3]) == 9
    
    def test_zeros_in_array(self):
        """Test arrays containing zeros."""
        assert max_sub_array([0, 0, 0, 0]) == 0
        assert max_sub_array([1, 0, -1, 2]) == 2
        assert max_sub_array([-1, 0, 1, 0, -1]) == 1
        assert max_sub_array([0, -1, 0, 1, 0]) == 1
    
    def test_boundary_values(self):
        """Test with boundary values from constraints."""
        # Test with constraint limits: -10^4 <= nums[i] <= 10^4
        assert max_sub_array([10000]) == 10000
        assert max_sub_array([-10000]) == -10000
        assert max_sub_array([10000, -10000, 10000]) == 10000
        assert max_sub_array([-10000, 10000, -10000]) == 10000
    
    def test_large_array_performance(self):
        """Test performance with large arrays (up to 10^5 elements)."""
        # Create large array with known maximum subarray
        large_array = [-1] * 50000 + [2] * 1000 + [-1] * 49000
        expected_sum = 2000  # 1000 elements of value 2
        
        start_time = time.time()
        result = max_sub_array(large_array)
        end_time = time.time()
        
        assert result == expected_sum
        # Should complete in reasonable time (less than 1 second)
        assert end_time - start_time < 1.0
    
    def test_subarray_at_beginning(self):
        """Test when optimal subarray is at the beginning."""
        assert max_sub_array([5, 4, 3, -10, -20]) == 12
        assert max_sub_array([10, -1, -100]) == 10
    
    def test_subarray_at_end(self):
        """Test when optimal subarray is at the end."""
        assert max_sub_array([-10, -20, 5, 4, 3]) == 12
        assert max_sub_array([-100, -1, 10]) == 10
    
    def test_subarray_in_middle(self):
        """Test when optimal subarray is in the middle."""
        assert max_sub_array([-5, 10, 5, 3, -20]) == 18
        assert max_sub_array([-1, -2, 5, 4, -1, -2]) == 9


class TestMaxSubArrayDivideConquer:
    """Test cases for max_sub_array_divide_conquer function."""
    
    def test_basic_examples(self):
        """Test the basic examples match Kadane's algorithm results."""
        # Example 1
        assert max_sub_array_divide_conquer([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
        
        # Example 2
        assert max_sub_array_divide_conquer([1]) == 1
        
        # Example 3
        assert max_sub_array_divide_conquer([5, 4, -1, 7, 8]) == 23
    
    def test_empty_array(self):
        """Test behavior with empty array."""
        assert max_sub_array_divide_conquer([]) == 0
    
    def test_single_element(self):
        """Test single element arrays."""
        assert max_sub_array_divide_conquer([5]) == 5
        assert max_sub_array_divide_conquer([-5]) == -5
        assert max_sub_array_divide_conquer([0]) == 0
    
    def test_all_negative_numbers(self):
        """Test array with all negative numbers."""
        assert max_sub_array_divide_conquer([-3, -2, -5, -1]) == -1
        assert max_sub_array_divide_conquer([-10, -20, -5, -15]) == -5
    
    def test_all_positive_numbers(self):
        """Test array with all positive numbers."""
        assert max_sub_array_divide_conquer([1, 2, 3, 4, 5]) == 15
        assert max_sub_array_divide_conquer([10, 20, 30]) == 60
    
    def test_crossing_subarray(self):
        """Test cases where optimal subarray crosses the middle."""
        # The optimal subarray [2, 3, 4] crosses the middle
        assert max_sub_array_divide_conquer([1, 2, 3, 4, 1]) == 11
        # The optimal subarray [5] is in the middle
        assert max_sub_array_divide_conquer([-2, -1, 5, -1, -2]) == 5
    
    def test_power_of_two_lengths(self):
        """Test arrays with power-of-2 lengths for balanced recursion."""
        assert max_sub_array_divide_conquer([1, -1]) == 1
        assert max_sub_array_divide_conquer([1, 2, -1, 3]) == 5
        assert max_sub_array_divide_conquer([1, 2, 3, 4, -10, 5, 6, 7]) == 18
    
    def test_odd_length_arrays(self):
        """Test arrays with odd lengths."""
        assert max_sub_array_divide_conquer([1, 2, 3]) == 6
        assert max_sub_array_divide_conquer([1, -2, 3, -4, 5]) == 5
        assert max_sub_array_divide_conquer([-1, 2, 3, -4, 5, 6, -7]) == 12


class TestMaxSubArrayWithIndices:
    """Test cases for max_sub_array_with_indices function."""
    
    def test_basic_examples_with_indices(self):
        """Test basic examples and verify indices are correct."""
        # Example 1: [-2,1,-3,4,-1,2,1,-5,4], optimal subarray [4,-1,2,1] at indices 3-6
        max_sum, start, end = max_sub_array_with_indices([-2, 1, -3, 4, -1, 2, 1, -5, 4])
        assert max_sum == 6
        assert start == 3
        assert end == 6
        
        # Example 2: [1], optimal subarray [1] at index 0
        max_sum, start, end = max_sub_array_with_indices([1])
        assert max_sum == 1
        assert start == 0
        assert end == 0
        
        # Example 3: [5,4,-1,7,8], optimal subarray is entire array
        max_sum, start, end = max_sub_array_with_indices([5, 4, -1, 7, 8])
        assert max_sum == 23
        assert start == 0
        assert end == 4
    
    def test_empty_array_indices(self):
        """Test behavior with empty array."""
        max_sum, start, end = max_sub_array_with_indices([])
        assert max_sum == 0
        assert start == -1
        assert end == -1
    
    def test_single_element_indices(self):
        """Test single element arrays return correct indices."""
        max_sum, start, end = max_sub_array_with_indices([42])
        assert max_sum == 42
        assert start == 0
        assert end == 0
        
        max_sum, start, end = max_sub_array_with_indices([-42])
        assert max_sum == -42
        assert start == 0
        assert end == 0
    
    def test_all_negative_indices(self):
        """Test all negative numbers return index of maximum element."""
        max_sum, start, end = max_sub_array_with_indices([-5, -2, -8, -1, -3])
        assert max_sum == -1
        assert start == 3
        assert end == 3
    
    def test_multiple_optimal_subarrays(self):
        """Test when multiple subarrays have same maximum sum."""
        # [1, 3] at indices 0-1 has sum 4, which is the maximum
        max_sum, start, end = max_sub_array_with_indices([1, 3, -5, 3, 1])
        assert max_sum == 4
        assert start == 0
        assert end == 1
    
    def test_subarray_at_beginning_indices(self):
        """Test when optimal subarray is at the beginning."""
        max_sum, start, end = max_sub_array_with_indices([5, 4, -10, -20])
        assert max_sum == 9
        assert start == 0
        assert end == 1
    
    def test_subarray_at_end_indices(self):
        """Test when optimal subarray is at the end."""
        max_sum, start, end = max_sub_array_with_indices([-10, -20, 5, 4])
        assert max_sum == 9
        assert start == 2
        assert end == 3
    
    def test_subarray_spans_middle_indices(self):
        """Test when optimal subarray spans the middle of array."""
        max_sum, start, end = max_sub_array_with_indices([-1, 2, 3, 4, -1])
        assert max_sum == 9  # [2, 3, 4]
        assert start == 1
        assert end == 3
    
    def test_single_positive_in_negatives_indices(self):
        """Test single positive element surrounded by negatives."""
        max_sum, start, end = max_sub_array_with_indices([-5, -3, 10, -2, -4])
        assert max_sum == 10
        assert start == 2
        assert end == 2
    
    def test_indices_with_zeros(self):
        """Test indices when array contains zeros."""
        max_sum, start, end = max_sub_array_with_indices([0, 1, 0, 2, 0])
        assert max_sum == 3  # [0, 1, 0, 2]
        assert start == 0
        assert end == 3


class TestAlgorithmConsistency:
    """Test that all three algorithms produce consistent results."""
    
    @pytest.mark.parametrize("test_array", [
        [-2, 1, -3, 4, -1, 2, 1, -5, 4],
        [1],
        [5, 4, -1, 7, 8],
        [-3, -2, -5, -1],
        [1, 2, 3, 4, 5],
        [],
        [0],
        [-1, 0, 1],
        [1, -1, 1, -1, 1],
        [5, -10, 3, 4, -2, 6, -1]
    ])
    def test_algorithms_produce_same_result(self, test_array):
        """Test that all three algorithms produce the same maximum sum."""
        kadane_result = max_sub_array(test_array)
        divide_conquer_result = max_sub_array_divide_conquer(test_array)
        with_indices_result, _, _ = max_sub_array_with_indices(test_array)
        
        assert kadane_result == divide_conquer_result == with_indices_result
    
    def test_verify_subarray_sum_with_indices(self):
        """Verify that the returned indices actually give the correct sum."""
        test_arrays = [
            [-2, 1, -3, 4, -1, 2, 1, -5, 4],
            [5, 4, -1, 7, 8],
            [-1, 2, 3, -4, 5],
            [1, -2, 3, -4, 5, 6]
        ]
        
        for arr in test_arrays:
            max_sum, start, end = max_sub_array_with_indices(arr)
            if start != -1 and end != -1:  # Valid indices
                actual_sum = sum(arr[start:end+1])
                assert actual_sum == max_sum


class TestPerformanceAndEdgeCases:
    """Test performance characteristics and edge cases."""
    
    def test_large_array_all_algorithms(self):
        """Test all algorithms on large arrays for performance comparison."""
        # Create a large array with known optimal subarray
        size = 10000
        large_array = [-1] * (size // 2) + [1] * 100 + [-1] * (size // 2 - 100)
        expected_sum = 100
        
        # Test Kadane's algorithm (should be fastest)
        start_time = time.time()
        kadane_result = max_sub_array(large_array)
        kadane_time = time.time() - start_time
        
        # Test divide and conquer (should be slower)
        start_time = time.time()
        dc_result = max_sub_array_divide_conquer(large_array)
        dc_time = time.time() - start_time
        
        # Test with indices (should be similar to Kadane's)
        start_time = time.time()
        indices_result, _, _ = max_sub_array_with_indices(large_array)
        indices_time = time.time() - start_time
        
        # All should produce correct result
        assert kadane_result == dc_result == indices_result == expected_sum
        
        # All algorithms should complete in reasonable time (less than 1 second each)
        assert kadane_time < 1.0
        assert dc_time < 1.0
        assert indices_time < 1.0
    
    def test_maximum_constraint_array_size(self):
        """Test with arrays approaching maximum constraint size."""
        # Test with arrays close to 10^5 elements
        large_size = 50000
        
        # Pattern: mostly negative with one positive segment
        arr = [-1] * large_size + [2] * 1000 + [-1] * large_size
        expected = 2000
        
        result = max_sub_array(arr)
        assert result == expected
    
    def test_extreme_values_within_constraints(self):
        """Test with extreme values within problem constraints."""
        # Test with values at constraint boundaries: -10^4 to 10^4
        extreme_array = [-10000, 10000, -10000, 10000, -10000]
        
        kadane_result = max_sub_array(extreme_array)
        dc_result = max_sub_array_divide_conquer(extreme_array)
        indices_result, start, end = max_sub_array_with_indices(extreme_array)
        
        assert kadane_result == dc_result == indices_result == 10000
        
        # Verify indices point to a 10000 value
        assert extreme_array[start] == 10000 or 10000 in extreme_array[start:end+1]


class TestErrorHandling:
    """Test error handling and type validation."""
    
    def test_type_hints_compliance(self):
        """Test that functions work with proper type annotations."""
        # These should work without type errors
        result1: int = max_sub_array([1, 2, 3])
        result2: int = max_sub_array_divide_conquer([1, 2, 3])
        result3: tuple[int, int, int] = max_sub_array_with_indices([1, 2, 3])
        
        assert isinstance(result1, int)
        assert isinstance(result2, int)
        assert isinstance(result3, tuple)
        assert len(result3) == 3
        assert all(isinstance(x, int) for x in result3)
    
    def test_none_input_handling(self):
        """Test handling of None input (functions handle gracefully)."""
        # The functions handle None input gracefully by treating it like an empty array
        assert max_sub_array(None) == 0
        assert max_sub_array_divide_conquer(None) == 0
        
        result = max_sub_array_with_indices(None)
        assert result == (0, -1, -1)


if __name__ == "__main__":
    # Allow running tests directly
    pytest.main([__file__, "-v"])
