"""
Comprehensive pytest unit tests for maximum_subarray.py

This test suite provides complete coverage of all functions with focus on:
- Complete code path coverage
- Edge cases and boundary conditions
- Clear, descriptive test names
- Robust assertions for bug detection
- Performance validation
- Error handling verification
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
    """Test suite for the Kadane's algorithm implementation."""
    
    def test_example_cases_from_leetcode(self):
        """Test the specific examples provided in the LeetCode problem."""
        # Example 1: [-2,1,-3,4,-1,2,1,-5,4] -> 6
        assert max_sub_array([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
        
        # Example 2: [1] -> 1
        assert max_sub_array([1]) == 1
        
        # Example 3: [5,4,-1,7,8] -> 23
        assert max_sub_array([5, 4, -1, 7, 8]) == 23
    
    def test_single_element_arrays(self):
        """Test arrays with single elements."""
        assert max_sub_array([5]) == 5
        assert max_sub_array([-3]) == -3
        assert max_sub_array([0]) == 0
        assert max_sub_array([1000]) == 1000
        assert max_sub_array([-1000]) == -1000
    
    def test_all_positive_numbers(self):
        """Test arrays where all numbers are positive."""
        assert max_sub_array([1, 2, 3, 4, 5]) == 15
        assert max_sub_array([10, 20, 30]) == 60
        assert max_sub_array([1, 1, 1, 1]) == 4
    
    def test_all_negative_numbers(self):
        """Test arrays where all numbers are negative."""
        assert max_sub_array([-5, -2, -8, -1]) == -1  # Single largest element
        assert max_sub_array([-1, -2, -3]) == -1
        assert max_sub_array([-100, -50, -25]) == -25
    
    def test_mixed_positive_negative_numbers(self):
        """Test arrays with mixed positive and negative numbers."""
        assert max_sub_array([1, -3, 2, 1, -1]) == 3  # [2, 1]
        assert max_sub_array([-1, 2, 3, -4, 5, 6]) == 12  # [2, 3, -4, 5, 6]
        assert max_sub_array([2, -1, 2, -1, 3]) == 5  # [2, -1, 2, -1, 3]
    
    def test_array_with_zeros(self):
        """Test arrays containing zeros."""
        assert max_sub_array([0, 0, 0]) == 0
        assert max_sub_array([1, 0, -1, 2]) == 2  # [2]
        assert max_sub_array([-1, 0, -2, 0, 3]) == 3  # [3]
        assert max_sub_array([0, -1, 0, 2, 0]) == 2  # [2]
    
    def test_alternating_positive_negative(self):
        """Test arrays with alternating positive and negative values."""
        assert max_sub_array([1, -1, 1, -1, 1]) == 1
        assert max_sub_array([5, -1, 4, -2, 3]) == 9  # [5, -1, 4]
        assert max_sub_array([-1, 2, -1, 3, -1]) == 4  # [2, -1, 3]
    
    def test_empty_array_edge_case(self):
        """Test behavior with empty array."""
        assert max_sub_array([]) == 0
    
    def test_large_numbers_within_constraints(self):
        """Test with numbers at the constraint boundaries."""
        # Maximum positive value per constraint: 10^4
        assert max_sub_array([10000]) == 10000
        assert max_sub_array([10000, -5000, 10000]) == 15000
        
        # Maximum negative value per constraint: -10^4
        assert max_sub_array([-10000]) == -10000
        assert max_sub_array([-10000, -5000, -1000]) == -1000
    
    def test_subarray_at_beginning(self):
        """Test when maximum subarray is at the beginning."""
        assert max_sub_array([5, 4, 3, -10, -5, -1]) == 12  # [5, 4, 3]
        assert max_sub_array([10, -20, 1, 2]) == 10  # [10]
    
    def test_subarray_at_end(self):
        """Test when maximum subarray is at the end."""
        assert max_sub_array([-5, -1, -10, 3, 4, 5]) == 12  # [3, 4, 5]
        assert max_sub_array([1, -20, 10]) == 10  # [10]
    
    def test_subarray_in_middle(self):
        """Test when maximum subarray is in the middle."""
        assert max_sub_array([-1, -2, 5, 6, 7, -3, -4]) == 18  # [5, 6, 7]
        assert max_sub_array([1, -5, 10, 2, -3, 1]) == 12  # [10, 2]
    
    def test_entire_array_is_maximum(self):
        """Test when the entire array forms the maximum subarray."""
        assert max_sub_array([1, 2, -1, 3, -1, 4]) == 8  # entire array
        assert max_sub_array([2, -1, 3, -1, 2]) == 5  # entire array


class TestMaxSubArrayDivideConquer:
    """Test suite for the divide and conquer implementation."""
    
    def test_example_cases_consistency_with_kadane(self):
        """Test that divide and conquer gives same results as Kadane's algorithm."""
        test_cases = [
            [-2, 1, -3, 4, -1, 2, 1, -5, 4],
            [1],
            [5, 4, -1, 7, 8],
            [-5, -2, -8, -1],
            [1, 2, 3, 4, 5],
            []
        ]
        
        for nums in test_cases:
            kadane_result = max_sub_array(nums)
            dc_result = max_sub_array_divide_conquer(nums)
            assert kadane_result == dc_result, f"Results differ for {nums}: Kadane={kadane_result}, DC={dc_result}"
    
    def test_single_element_divide_conquer(self):
        """Test divide and conquer with single elements."""
        assert max_sub_array_divide_conquer([42]) == 42
        assert max_sub_array_divide_conquer([-7]) == -7
        assert max_sub_array_divide_conquer([0]) == 0
    
    def test_two_element_arrays(self):
        """Test divide and conquer with two-element arrays."""
        assert max_sub_array_divide_conquer([1, 2]) == 3
        assert max_sub_array_divide_conquer([-1, 2]) == 2
        assert max_sub_array_divide_conquer([3, -5]) == 3
        assert max_sub_array_divide_conquer([-3, -5]) == -3
    
    def test_crossing_subarray_scenarios(self):
        """Test scenarios where maximum subarray crosses the middle."""
        # Maximum subarray crosses middle
        assert max_sub_array_divide_conquer([1, 2, -1, 3, 4]) == 9  # entire array
        assert max_sub_array_divide_conquer([-1, 3, -2, 4, -1]) == 5  # [3, -2, 4]
        assert max_sub_array_divide_conquer([2, -1, 3, -2, 5]) == 7  # [2, -1, 3, -2, 5]
    
    def test_empty_array_divide_conquer(self):
        """Test divide and conquer with empty array."""
        assert max_sub_array_divide_conquer([]) == 0
    
    def test_large_array_divide_conquer(self):
        """Test divide and conquer with larger arrays."""
        # Array of size 8 to test multiple recursion levels
        nums = [1, -3, 2, 1, -1, 4, -2, 3]
        expected = max_sub_array(nums)  # Use Kadane as reference
        assert max_sub_array_divide_conquer(nums) == expected
        
        # Array of size 16
        nums = [1, -2, 3, -4, 5, -6, 7, -8, 9, -1, 2, -3, 4, -5, 6, -7]
        expected = max_sub_array(nums)
        assert max_sub_array_divide_conquer(nums) == expected


class TestMaxSubArrayWithIndices:
    """Test suite for the function that returns indices along with sum."""
    
    def test_single_element_with_indices(self):
        """Test single element arrays return correct indices."""
        assert max_sub_array_with_indices([5]) == (5, 0, 0)
        assert max_sub_array_with_indices([-3]) == (-3, 0, 0)
        assert max_sub_array_with_indices([0]) == (0, 0, 0)
    
    def test_empty_array_with_indices(self):
        """Test empty array returns appropriate values."""
        assert max_sub_array_with_indices([]) == (0, -1, -1)
    
    def test_example_cases_with_indices(self):
        """Test known examples and verify both sum and indices."""
        # Example: [-2,1,-3,4,-1,2,1,-5,4] -> subarray [4,-1,2,1] at indices 3-6
        result = max_sub_array_with_indices([-2, 1, -3, 4, -1, 2, 1, -5, 4])
        assert result[0] == 6  # sum
        assert result[1] == 3  # start index
        assert result[2] == 6  # end index
        
        # Verify the subarray: [4, -1, 2, 1]
        nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
        subarray = nums[result[1]:result[2]+1]
        assert subarray == [4, -1, 2, 1]
        assert sum(subarray) == 6
    
    def test_all_positive_numbers_with_indices(self):
        """Test that entire array is selected when all numbers are positive."""
        result = max_sub_array_with_indices([1, 2, 3, 4, 5])
        assert result == (15, 0, 4)  # entire array
        
        result = max_sub_array_with_indices([10, 20])
        assert result == (30, 0, 1)  # entire array
    
    def test_all_negative_numbers_with_indices(self):
        """Test that single maximum element is selected when all are negative."""
        result = max_sub_array_with_indices([-5, -2, -8, -1])
        assert result == (-1, 3, 3)  # single element at index 3
        
        result = max_sub_array_with_indices([-10, -1, -5])
        assert result == (-1, 1, 1)  # single element at index 1
    
    def test_subarray_at_different_positions(self):
        """Test subarrays at beginning, middle, and end with correct indices."""
        # Subarray at beginning
        result = max_sub_array_with_indices([5, 4, -10, 1, 2])
        assert result[0] == 9  # sum of [5, 4]
        assert result[1] == 0  # start at index 0
        assert result[2] == 1  # end at index 1
        
        # Subarray in middle
        result = max_sub_array_with_indices([-1, 3, 4, -10, 1])
        assert result[0] == 7  # sum of [3, 4]
        assert result[1] == 1  # start at index 1
        assert result[2] == 2  # end at index 2
        
        # Subarray at end
        result = max_sub_array_with_indices([-10, 1, 5, 6])
        assert result[0] == 12  # sum of [1, 5, 6]
        assert result[1] == 1   # start at index 1
        assert result[2] == 3   # end at index 3
    
    def test_indices_consistency_with_actual_subarray(self):
        """Test that returned indices actually correspond to the maximum subarray."""
        test_cases = [
            [1, -3, 2, 1, -1],
            [-1, 2, 3, -4, 5, 6],
            [2, -1, 2, -1, 3],
            [5, -1, 4, -2, 3]
        ]
        
        for nums in test_cases:
            max_sum, start, end = max_sub_array_with_indices(nums)
            
            # Verify that the subarray actually has the reported sum
            if start != -1 and end != -1:
                actual_subarray = nums[start:end+1]
                actual_sum = sum(actual_subarray)
                assert actual_sum == max_sum, f"Sum mismatch for {nums}: expected {max_sum}, got {actual_sum}"
                
                # Verify this is indeed the maximum sum
                assert max_sum == max_sub_array(nums), f"Not maximum sum for {nums}"


class TestEdgeCasesAndErrorHandling:
    """Test edge cases and potential error conditions."""
    
    def test_type_validation_implicitly(self):
        """Test that functions work with valid integer lists."""
        # These should work fine
        assert max_sub_array([1, 2, 3]) == 6
        assert max_sub_array_divide_conquer([1, 2, 3]) == 6
        assert max_sub_array_with_indices([1, 2, 3]) == (6, 0, 2)
    
    def test_large_arrays_within_constraints(self):
        """Test with arrays near the maximum size constraint (10^5)."""
        # Test with moderately large array (1000 elements)
        large_array = [1] * 500 + [-1] * 500
        expected_sum = 500  # First 500 elements
        
        assert max_sub_array(large_array) == expected_sum
        assert max_sub_array_divide_conquer(large_array) == expected_sum
        
        result = max_sub_array_with_indices(large_array)
        assert result[0] == expected_sum
        assert result[1] == 0
        assert result[2] == 499
    
    def test_numerical_limits_within_constraints(self):
        """Test with numbers at the constraint boundaries."""
        # Test maximum and minimum values per constraints
        max_val = 10000
        min_val = -10000
        
        assert max_sub_array([max_val, min_val, max_val]) == max_val * 2 + min_val
        assert max_sub_array([min_val, max_val, min_val]) == max_val
        
        # Test consistency across implementations
        test_array = [max_val, min_val, max_val // 2, min_val // 2]
        kadane_result = max_sub_array(test_array)
        dc_result = max_sub_array_divide_conquer(test_array)
        indices_result = max_sub_array_with_indices(test_array)
        
        assert kadane_result == dc_result == indices_result[0]


class TestPerformanceAndComplexity:
    """Test performance characteristics and time complexity requirements."""
    
    def test_kadane_algorithm_performance(self):
        """Test that Kadane's algorithm performs within expected time bounds."""
        # Create a large array for performance testing
        size = 10000
        test_array = list(range(-size//2, size//2))
        
        start_time = time.time()
        result = max_sub_array(test_array)
        end_time = time.time()
        
        # Should complete very quickly for O(n) algorithm
        execution_time = end_time - start_time
        assert execution_time < 1.0, f"Kadane's algorithm too slow: {execution_time:.3f}s for {size} elements"
        
        # Verify correctness
        assert isinstance(result, int)
        assert result > 0  # Should be positive for this range
    
    def test_divide_conquer_performance(self):
        """Test divide and conquer performance (should be slower than Kadane)."""
        # Use smaller array since divide and conquer is O(n log n)
        size = 1000
        test_array = list(range(-size//2, size//2))
        
        start_time = time.time()
        result = max_sub_array_divide_conquer(test_array)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert execution_time < 2.0, f"Divide and conquer too slow: {execution_time:.3f}s for {size} elements"
        
        # Verify correctness
        assert isinstance(result, int)
        assert result > 0
    
    def test_performance_comparison(self):
        """Compare performance between algorithms and verify consistency."""
        size = 1000
        test_array = [(-1) ** i * (i % 100) for i in range(size)]
        
        # Time Kadane's algorithm
        start_time = time.time()
        kadane_result = max_sub_array(test_array)
        kadane_time = time.time() - start_time
        
        # Time divide and conquer
        start_time = time.time()
        dc_result = max_sub_array_divide_conquer(test_array)
        dc_time = time.time() - start_time
        
        # Time indices version
        start_time = time.time()
        indices_result = max_sub_array_with_indices(test_array)
        indices_time = time.time() - start_time
        
        # Verify all algorithms give same result
        assert kadane_result == dc_result == indices_result[0]
        
        # Kadane should be fastest
        assert kadane_time <= dc_time, "Kadane's algorithm should be faster than divide and conquer"
        
        # All should complete in reasonable time
        assert kadane_time < 0.5, f"Kadane too slow: {kadane_time:.3f}s"
        assert indices_time < 0.5, f"Indices version too slow: {indices_time:.3f}s"


class TestAlgorithmConsistency:
    """Test that all implementations give consistent results."""
    
    @pytest.mark.parametrize("test_array", [
        [-2, 1, -3, 4, -1, 2, 1, -5, 4],
        [1],
        [5, 4, -1, 7, 8],
        [-5, -2, -8, -1],
        [1, 2, 3, 4, 5],
        [0, 0, 0],
        [1, -1, 1, -1, 1],
        [],
        [10000, -5000, 10000],
        [-10000, -5000, -1000]
    ])
    def test_all_algorithms_consistent(self, test_array):
        """Parametrized test ensuring all algorithms give identical results."""
        kadane_result = max_sub_array(test_array)
        dc_result = max_sub_array_divide_conquer(test_array)
        indices_result = max_sub_array_with_indices(test_array)
        
        # All should give same maximum sum
        assert kadane_result == dc_result == indices_result[0], \
            f"Inconsistent results for {test_array}: Kadane={kadane_result}, DC={dc_result}, Indices={indices_result[0]}"
        
        # If array is not empty, indices should be valid
        if test_array and indices_result[1] != -1:
            start, end = indices_result[1], indices_result[2]
            assert 0 <= start <= end < len(test_array), \
                f"Invalid indices for {test_array}: start={start}, end={end}"
            
            # Verify the subarray sum
            subarray_sum = sum(test_array[start:end+1])
            assert subarray_sum == kadane_result, \
                f"Subarray sum mismatch for {test_array}: expected {kadane_result}, got {subarray_sum}"


if __name__ == "__main__":
    # Run the tests
    pytest.main([__file__, "-v", "--tb=short"])
