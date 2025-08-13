"""
Comprehensive pytest unit tests for maximum_subarray.py

Tests cover:
- All code paths and edge cases
- Boundary conditions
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
    """Test cases for max_sub_array function using Kadane's algorithm."""
    
    def test_empty_array(self):
        """Test with empty array."""
        assert max_sub_array([]) == 0
    
    def test_single_positive_element(self):
        """Test with single positive element."""
        assert max_sub_array([5]) == 5
    
    def test_single_negative_element(self):
        """Test with single negative element."""
        assert max_sub_array([-3]) == -3
    
    def test_single_zero_element(self):
        """Test with single zero element."""
        assert max_sub_array([0]) == 0
    
    def test_all_positive_numbers(self):
        """Test with all positive numbers - entire array is max subarray."""
        assert max_sub_array([1, 2, 3, 4, 5]) == 15
    
    def test_all_negative_numbers(self):
        """Test with all negative numbers - max single element is result."""
        assert max_sub_array([-5, -2, -8, -1, -4]) == -1
    
    def test_mixed_numbers_leetcode_example1(self):
        """Test LeetCode example 1: [-2,1,-3,4,-1,2,1,-5,4]."""
        assert max_sub_array([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
    
    def test_mixed_numbers_leetcode_example2(self):
        """Test LeetCode example 2: [1]."""
        assert max_sub_array([1]) == 1
    
    def test_mixed_numbers_leetcode_example3(self):
        """Test LeetCode example 3: [5,4,-1,7,8]."""
        assert max_sub_array([5, 4, -1, 7, 8]) == 23
    
    def test_alternating_positive_negative(self):
        """Test alternating positive and negative numbers."""
        assert max_sub_array([1, -1, 2, -2, 3, -3, 4]) == 4
    
    def test_zeros_and_positives(self):
        """Test array with zeros and positive numbers."""
        assert max_sub_array([0, 1, 0, 2, 0, 3]) == 6
    
    def test_zeros_and_negatives(self):
        """Test array with zeros and negative numbers."""
        assert max_sub_array([0, -1, 0, -2, 0]) == 0
    
    def test_large_numbers_boundary(self):
        """Test with boundary values from constraints."""
        assert max_sub_array([10000, -10000, 10000]) == 10000
        assert max_sub_array([-10000, 10000, -10000]) == 10000
    
    def test_subarray_at_beginning(self):
        """Test when max subarray is at the beginning."""
        assert max_sub_array([5, 4, 3, -10, -20, -30]) == 12
    
    def test_subarray_at_end(self):
        """Test when max subarray is at the end."""
        assert max_sub_array([-10, -20, -30, 5, 4, 3]) == 12
    
    def test_subarray_in_middle(self):
        """Test when max subarray is in the middle."""
        assert max_sub_array([-5, -2, 10, 5, -3, -8]) == 15


class TestMaxSubArrayDivideConquer:
    """Test cases for max_sub_array_divide_conquer function."""
    
    def test_empty_array(self):
        """Test with empty array."""
        assert max_sub_array_divide_conquer([]) == 0
    
    def test_single_element(self):
        """Test with single element."""
        assert max_sub_array_divide_conquer([7]) == 7
        assert max_sub_array_divide_conquer([-3]) == -3
    
    def test_two_elements(self):
        """Test with two elements."""
        assert max_sub_array_divide_conquer([1, 2]) == 3
        assert max_sub_array_divide_conquer([-1, -2]) == -1
        assert max_sub_array_divide_conquer([5, -3]) == 5
    
    def test_leetcode_examples(self):
        """Test all LeetCode examples with divide and conquer."""
        assert max_sub_array_divide_conquer([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
        assert max_sub_array_divide_conquer([1]) == 1
        assert max_sub_array_divide_conquer([5, 4, -1, 7, 8]) == 23
    
    def test_crossing_subarray(self):
        """Test case where max subarray crosses the middle."""
        assert max_sub_array_divide_conquer([1, 2, -1, 3, 4]) == 9
    
    def test_left_side_max(self):
        """Test case where max subarray is on left side."""
        assert max_sub_array_divide_conquer([5, 4, 3, -10, 1, 2]) == 12
    
    def test_right_side_max(self):
        """Test case where max subarray is on right side."""
        assert max_sub_array_divide_conquer([1, 2, -10, 5, 4, 3]) == 12
    
    def test_all_negative(self):
        """Test with all negative numbers."""
        assert max_sub_array_divide_conquer([-5, -2, -8, -1]) == -1


class TestMaxSubArrayWithIndices:
    """Test cases for max_sub_array_with_indices function."""
    
    def test_empty_array(self):
        """Test with empty array."""
        assert max_sub_array_with_indices([]) == (0, -1, -1)
    
    def test_single_element(self):
        """Test with single element."""
        assert max_sub_array_with_indices([5]) == (5, 0, 0)
        assert max_sub_array_with_indices([-3]) == (-3, 0, 0)
    
    def test_leetcode_example1_indices(self):
        """Test LeetCode example 1 with indices: [-2,1,-3,4,-1,2,1,-5,4]."""
        max_sum, start, end = max_sub_array_with_indices([-2, 1, -3, 4, -1, 2, 1, -5, 4])
        assert max_sum == 6
        assert start == 3  # Index of 4
        assert end == 6    # Index of 1 (last element of subarray [4,-1,2,1])
    
    def test_entire_array_is_max(self):
        """Test when entire array is the max subarray."""
        max_sum, start, end = max_sub_array_with_indices([1, 2, 3, 4])
        assert max_sum == 10
        assert start == 0
        assert end == 3
    
    def test_max_at_beginning(self):
        """Test when max subarray is at beginning."""
        max_sum, start, end = max_sub_array_with_indices([5, 4, -10, 1, 2])
        assert max_sum == 9
        assert start == 0
        assert end == 1
    
    def test_max_at_end(self):
        """Test when max subarray is at end."""
        max_sum, start, end = max_sub_array_with_indices([-10, 1, 5, 4])
        assert max_sum == 10
        assert start == 1
        assert end == 3
    
    def test_single_element_max(self):
        """Test when single element is max."""
        max_sum, start, end = max_sub_array_with_indices([-5, 10, -3, -2])
        assert max_sum == 10
        assert start == 1
        assert end == 1


class TestAlgorithmConsistency:
    """Test that both algorithms produce same results."""
    
    @pytest.mark.parametrize("test_array", [
        [],
        [1],
        [-1],
        [1, 2, 3],
        [-1, -2, -3],
        [-2, 1, -3, 4, -1, 2, 1, -5, 4],
        [5, 4, -1, 7, 8],
        [1, -1, 2, -2, 3, -3, 4],
        [0, 1, 0, 2, 0, 3],
        [-5, -2, -8, -1, -4]
    ])
    def test_algorithms_consistency(self, test_array):
        """Test that Kadane's and divide-conquer give same results."""
        kadane_result = max_sub_array(test_array)
        dc_result = max_sub_array_divide_conquer(test_array)
        assert kadane_result == dc_result, f"Mismatch for {test_array}: Kadane={kadane_result}, DC={dc_result}"
    
    def test_with_indices_consistency(self):
        """Test that max_sub_array_with_indices sum matches other algorithms."""
        test_cases = [
            [1, 2, 3],
            [-2, 1, -3, 4, -1, 2, 1, -5, 4],
            [-5, -2, -8, -1],
            [5, 4, -1, 7, 8]
        ]
        
        for test_array in test_cases:
            kadane_result = max_sub_array(test_array)
            indices_result, _, _ = max_sub_array_with_indices(test_array)
            assert kadane_result == indices_result, f"Mismatch for {test_array}"


class TestPerformance:
    """Performance tests for the algorithms."""
    
    def test_kadane_performance_large_array(self):
        """Test Kadane's algorithm performance with large array."""
        # Create array of size 10^5 (constraint limit)
        large_array = [1, -1] * 50000  # Alternating pattern
        
        start_time = time.time()
        result = max_sub_array(large_array)
        end_time = time.time()
        
        assert result == 1  # Max subarray is just [1]
        assert end_time - start_time < 1.0  # Should complete in under 1 second
    
    def test_divide_conquer_performance(self):
        """Test divide and conquer performance with moderate array."""
        # Smaller array for divide and conquer due to O(n log n) complexity
        moderate_array = [1, -1] * 1000
        
        start_time = time.time()
        result = max_sub_array_divide_conquer(moderate_array)
        end_time = time.time()
        
        assert result == 1
        assert end_time - start_time < 1.0


class TestEdgeCasesAndBoundaries:
    """Test edge cases and boundary conditions."""
    
    def test_maximum_constraint_values(self):
        """Test with maximum constraint values."""
        # Single element with max positive value
        assert max_sub_array([10000]) == 10000
        
        # Single element with max negative value  
        assert max_sub_array([-10000]) == -10000
        
        # Array with max constraint length (simplified for testing)
        max_array = [1] * 1000  # Simplified version of 10^5 constraint
        assert max_sub_array(max_array) == 1000
    
    def test_minimum_constraint_values(self):
        """Test with minimum constraint values."""
        # Minimum array length is 1 (tested in other cases)
        # Minimum value is -10^4
        assert max_sub_array([-10000, -9999, -10000]) == -9999
    
    def test_overflow_prevention(self):
        """Test that algorithm handles large sums correctly."""
        # Test with values that could cause overflow in other languages
        large_positive = [9999] * 100
        result = max_sub_array(large_positive)
        assert result == 999900  # 9999 * 100
    
    def test_mixed_zeros(self):
        """Test various combinations with zeros."""
        assert max_sub_array([0, 0, 0]) == 0
        assert max_sub_array([0, 1, 0, -1, 0]) == 1
        assert max_sub_array([0, -1, 0, 1, 0]) == 1


class TestErrorHandling:
    """Test error handling and input validation."""
    
    def test_none_input(self):
        """Test behavior with None input - returns 0 due to falsy check."""
        assert max_sub_array(None) == 0
        assert max_sub_array_divide_conquer(None) == 0
        assert max_sub_array_with_indices(None) == (0, -1, -1)
    
    def test_non_list_input_string(self):
        """Test behavior with string input - should work as iterable."""
        # Strings are iterable, so this will work but give unexpected results
        result = max_sub_array("abc")
        # String characters are compared lexicographically
        assert isinstance(result, str)
    
    def test_float_elements(self):
        """Test behavior with float elements - should work."""
        # The functions actually work with floats
        assert max_sub_array([1.5, 2.5, -1.0]) == 4.0
        assert max_sub_array_divide_conquer([1.5, 2.5, -1.0]) == 4.0
    
    def test_mixed_numeric_types(self):
        """Test with mixed int and float types."""
        result = max_sub_array([1, 2.5, -1, 3])
        assert result == 5.5


if __name__ == "__main__":
    pytest.main([__file__, "-v"])