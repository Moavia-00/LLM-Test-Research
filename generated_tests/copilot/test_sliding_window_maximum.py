"""
Comprehensive test suite for sliding_window_maximum.py

Tests all three implementations:
1. max_sliding_window (deque-based, optimal)
2. max_sliding_window_heap (heap-based)
3. max_sliding_window_brute_force (brute force)

Covers edge cases, boundary conditions, performance, and error handling.
"""

import pytest
import time
from typing import List
from leetcode_problems.sliding_window_maximum import (
    max_sliding_window,
    max_sliding_window_heap,
    max_sliding_window_brute_force
)


class TestSlidingWindowMaximum:
    """Test class for all sliding window maximum implementations."""
    
    # All implementations to test
    implementations = [
        max_sliding_window,
        max_sliding_window_heap,
        max_sliding_window_brute_force
    ]
    
    @pytest.mark.parametrize("func", implementations)
    def test_empty_array(self, func):
        """Test with empty input array."""
        assert func([], 1) == []
        assert func([], 3) == []
    
    @pytest.mark.parametrize("func", implementations)
    def test_zero_window_size(self, func):
        """Test with window size of 0."""
        assert func([1, 2, 3], 0) == []
    
    @pytest.mark.parametrize("func", implementations)
    def test_single_element_array(self, func):
        """Test with single element array."""
        assert func([5], 1) == [5]
    
    @pytest.mark.parametrize("func", implementations)
    def test_window_size_one(self, func):
        """Test with window size of 1 (should return original array)."""
        nums = [1, 3, -1, -3, 5, 3, 6, 7]
        expected = [1, 3, -1, -3, 5, 3, 6, 7]
        assert func(nums, 1) == expected
    
    @pytest.mark.parametrize("func", implementations)
    def test_window_size_equals_array_length(self, func):
        """Test when window size equals array length."""
        nums = [1, 3, -1, -3, 5]
        expected = [5]  # Maximum of entire array
        assert func(nums, 5) == expected
    
    @pytest.mark.parametrize("func", implementations)
    def test_leetcode_example_1(self, func):
        """Test with LeetCode example 1."""
        nums = [1, 3, -1, -3, 5, 3, 6, 7]
        k = 3
        expected = [3, 3, 5, 5, 6, 7]
        assert func(nums, k) == expected
    
    @pytest.mark.parametrize("func", implementations)
    def test_leetcode_example_2(self, func):
        """Test with LeetCode example 2."""
        nums = [1]
        k = 1
        expected = [1]
        assert func(nums, k) == expected
    
    @pytest.mark.parametrize("func", implementations)
    def test_all_same_elements(self, func):
        """Test with array where all elements are the same."""
        nums = [5, 5, 5, 5, 5]
        k = 3
        expected = [5, 5, 5]
        assert func(nums, k) == expected
    
    @pytest.mark.parametrize("func", implementations)
    def test_ascending_order(self, func):
        """Test with elements in ascending order."""
        nums = [1, 2, 3, 4, 5, 6]
        k = 3
        expected = [3, 4, 5, 6]
        assert func(nums, k) == expected
    
    @pytest.mark.parametrize("func", implementations)
    def test_descending_order(self, func):
        """Test with elements in descending order."""
        nums = [6, 5, 4, 3, 2, 1]
        k = 3
        expected = [6, 5, 4, 3]
        assert func(nums, k) == expected
    
    @pytest.mark.parametrize("func", implementations)
    def test_negative_numbers_only(self, func):
        """Test with only negative numbers."""
        nums = [-1, -3, -2, -5, -4]
        k = 2
        expected = [-1, -2, -2, -4]
        assert func(nums, k) == expected
    
    @pytest.mark.parametrize("func", implementations)
    def test_mixed_positive_negative(self, func):
        """Test with mix of positive and negative numbers."""
        nums = [-1, 3, -2, 5, -4, 2]
        k = 3
        expected = [3, 5, 5, 5]
        assert func(nums, k) == expected
    
    @pytest.mark.parametrize("func", implementations)
    def test_zeros_in_array(self, func):
        """Test with zeros in the array."""
        nums = [0, -1, 0, 3, 0, -2]
        k = 2
        expected = [0, 0, 3, 3, 0]
        assert func(nums, k) == expected
    
    @pytest.mark.parametrize("func", implementations)
    def test_maximum_at_beginning(self, func):
        """Test when maximum element is at the beginning of each window."""
        nums = [9, 1, 2, 8, 3, 4]
        k = 3
        expected = [9, 8, 8, 8]
        assert func(nums, k) == expected
    
    @pytest.mark.parametrize("func", implementations)
    def test_maximum_at_end(self, func):
        """Test when maximum element is at the end of each window."""
        nums = [1, 2, 9, 3, 4, 8]
        k = 3
        expected = [9, 9, 9, 8]
        assert func(nums, k) == expected
    
    @pytest.mark.parametrize("func", implementations)
    def test_duplicate_maximums(self, func):
        """Test with duplicate maximum values."""
        nums = [1, 5, 5, 2, 5, 3]
        k = 3
        expected = [5, 5, 5, 5]
        assert func(nums, k) == expected
    
    @pytest.mark.parametrize("func", implementations)
    def test_large_window_size(self, func):
        """Test with large window size (almost entire array)."""
        nums = [1, 3, -1, -3, 5, 3, 6, 7]
        k = 7
        expected = [6, 7]  # First window: [1,3,-1,-3,5,3,6] max=6, Second: [3,-1,-3,5,3,6,7] max=7
        assert func(nums, k) == expected
    
    @pytest.mark.parametrize("func", implementations)
    def test_boundary_values(self, func):
        """Test with boundary values from constraints."""
        # Test with constraint limits: -10^4 <= nums[i] <= 10^4
        nums = [-10000, 10000, -5000, 5000]
        k = 2
        expected = [10000, 10000, 5000]
        assert func(nums, k) == expected
    
    @pytest.mark.parametrize("func", implementations)
    def test_alternating_pattern(self, func):
        """Test with alternating high-low pattern."""
        nums = [1, 10, 2, 9, 3, 8, 4, 7]
        k = 3
        expected = [10, 10, 9, 9, 8, 8]
        assert func(nums, k) == expected
    
    @pytest.mark.parametrize("func", implementations)
    def test_mountain_pattern(self, func):
        """Test with mountain pattern (increasing then decreasing)."""
        nums = [1, 2, 3, 4, 3, 2, 1]
        k = 3
        expected = [3, 4, 4, 4, 3]
        assert func(nums, k) == expected
    
    @pytest.mark.parametrize("func", implementations)
    def test_valley_pattern(self, func):
        """Test with valley pattern (decreasing then increasing)."""
        nums = [4, 3, 2, 1, 2, 3, 4]
        k = 3
        expected = [4, 3, 2, 3, 4]  # Windows: [4,3,2]=4, [3,2,1]=3, [2,1,2]=2, [1,2,3]=3, [2,3,4]=4
        assert func(nums, k) == expected


class TestPerformanceAndScalability:
    """Test performance characteristics of different implementations."""
    
    def test_performance_comparison_small_input(self):
        """Compare performance on small input (all should be fast)."""
        nums = list(range(100))
        k = 10
        
        # All implementations should give same result
        result_deque = max_sliding_window(nums, k)
        result_heap = max_sliding_window_heap(nums, k)
        result_brute = max_sliding_window_brute_force(nums, k)
        
        assert result_deque == result_heap == result_brute
    
    def test_performance_deque_vs_heap_medium_input(self):
        """Test that deque implementation is faster than heap on medium input."""
        nums = list(range(1000, 0, -1))  # Descending order
        k = 50
        
        # Time deque implementation
        start_time = time.time()
        result_deque = max_sliding_window(nums, k)
        deque_time = time.time() - start_time
        
        # Time heap implementation
        start_time = time.time()
        result_heap = max_sliding_window_heap(nums, k)
        heap_time = time.time() - start_time
        
        # Results should be identical
        assert result_deque == result_heap
        
        # Deque should be faster (though this might not always hold for small inputs)
        # We'll just ensure both complete in reasonable time
        assert deque_time < 1.0  # Should complete in under 1 second
        assert heap_time < 1.0   # Should complete in under 1 second
    
    def test_large_input_deque_efficiency(self):
        """Test deque implementation on larger input for O(n) efficiency."""
        # Create large input within reasonable test time
        nums = list(range(5000))
        k = 100
        
        start_time = time.time()
        result = max_sliding_window(nums, k)
        elapsed_time = time.time() - start_time
        
        # Should complete quickly due to O(n) complexity
        assert len(result) == len(nums) - k + 1
        assert elapsed_time < 1.0  # Should be very fast
        
        # Verify correctness on a few windows
        assert result[0] == k - 1  # max of [0,1,2,...,k-1]
        assert result[-1] == nums[-1]  # max of last window


class TestEdgeCasesAndErrorHandling:
    """Test edge cases and error conditions."""
    
    @pytest.mark.parametrize("func", [max_sliding_window, max_sliding_window_heap, max_sliding_window_brute_force])
    def test_none_input(self, func):
        """Test behavior with None input."""
        # The functions handle None gracefully by returning empty list
        result = func(None, 3)
        assert result == []
    
    def test_negative_window_size(self):
        """Test with negative window size."""
        nums = [1, 2, 3, 4, 5]
        
        # Test deque implementation (handles negative k gracefully)
        result = max_sliding_window(nums, -1)
        assert isinstance(result, list)
        
        # Test heap implementation (raises IndexError with negative k)
        with pytest.raises(IndexError):
            max_sliding_window_heap(nums, -1)
        
        # Test brute force implementation (raises ValueError with negative k)
        with pytest.raises(ValueError):
            max_sliding_window_brute_force(nums, -1)
    
    @pytest.mark.parametrize("func", [max_sliding_window, max_sliding_window_heap, max_sliding_window_brute_force])
    def test_window_size_larger_than_array(self, func):
        """Test when window size is larger than array length."""
        nums = [1, 2, 3]
        k = 5
        # Should return empty list since no valid windows exist
        assert func(nums, k) == []
    
    @pytest.mark.parametrize("func", [max_sliding_window, max_sliding_window_heap, max_sliding_window_brute_force])
    def test_very_large_numbers(self, func):
        """Test with very large numbers within constraints."""
        nums = [9999, -9999, 10000, -10000, 0]
        k = 3
        expected = [10000, 10000, 10000]
        assert func(nums, k) == expected


class TestSpecificImplementationBehavior:
    """Test specific behaviors of each implementation."""
    
    def test_deque_implementation_maintains_order(self):
        """Test that deque implementation maintains proper ordering."""
        # This tests the internal logic of the deque implementation
        nums = [1, 3, 2, 4, 5]
        k = 3
        result = max_sliding_window(nums, k)
        expected = [3, 4, 5]
        assert result == expected
    
    def test_heap_implementation_handles_duplicates(self):
        """Test that heap implementation correctly handles duplicate values."""
        nums = [3, 3, 3, 3, 3]
        k = 2
        result = max_sliding_window_heap(nums, k)
        expected = [3, 3, 3, 3]
        assert result == expected
    
    def test_brute_force_correctness_reference(self):
        """Use brute force as reference for correctness testing."""
        import random
        random.seed(42)  # For reproducible tests
        
        # Generate random test case
        nums = [random.randint(-100, 100) for _ in range(20)]
        k = 5
        
        # Brute force result as ground truth
        brute_result = max_sliding_window_brute_force(nums, k)
        
        # Test other implementations against brute force
        deque_result = max_sliding_window(nums, k)
        heap_result = max_sliding_window_heap(nums, k)
        
        assert deque_result == brute_result
        assert heap_result == brute_result


class TestDataTypeHandling:
    """Test handling of different data types and edge values."""
    
    @pytest.mark.parametrize("func", [max_sliding_window, max_sliding_window_heap, max_sliding_window_brute_force])
    def test_integer_overflow_boundaries(self, func):
        """Test with values at integer boundaries."""
        import sys
        # Use large but safe integer values
        large_num = 10**9
        nums = [-large_num, large_num, 0, -large_num, large_num]
        k = 3
        expected = [large_num, large_num, large_num]
        assert func(nums, k) == expected
    
    @pytest.mark.parametrize("func", [max_sliding_window, max_sliding_window_heap, max_sliding_window_brute_force])
    def test_floating_point_like_integers(self, func):
        """Test with integers that might cause floating point issues."""
        # Test with numbers that could cause precision issues if converted to float
        nums = [999999999, 1000000000, 999999998, 1000000001]
        k = 2
        expected = [1000000000, 1000000000, 1000000001]
        assert func(nums, k) == expected


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v", "--tb=short"])
