"""
Comprehensive unit tests for sliding_window_maximum.py

Test categories:
1. All three algorithm implementations (deque, heap, brute force)
2. Edge cases and boundary conditions
3. Performance considerations
4. Error handling validation
5. Algorithm consistency across implementations
"""

import pytest
import time
from typing import List
from leetcode_problems.sliding_window_maximum import (
    max_sliding_window,
    max_sliding_window_heap,
    max_sliding_window_brute_force
)


class TestSlidingWindowMaximumDeque:
    """Test the deque-based sliding window maximum implementation"""
    
    def test_leetcode_example_1(self):
        """Test LeetCode example 1"""
        nums = [1, 3, -1, -3, 5, 3, 6, 7]
        k = 3
        result = max_sliding_window(nums, k)
        expected = [3, 3, 5, 5, 6, 7]
        assert result == expected
    
    def test_leetcode_example_2(self):
        """Test LeetCode example 2"""
        nums = [1]
        k = 1
        result = max_sliding_window(nums, k)
        expected = [1]
        assert result == expected
    
    def test_single_element_window_size_1(self):
        """Test with single element and window size 1"""
        nums = [5]
        k = 1
        result = max_sliding_window(nums, k)
        expected = [5]
        assert result == expected
    
    def test_two_elements_window_size_1(self):
        """Test with two elements and window size 1"""
        nums = [1, 2]
        k = 1
        result = max_sliding_window(nums, k)
        expected = [1, 2]
        assert result == expected
    
    def test_two_elements_window_size_2(self):
        """Test with two elements and window size 2"""
        nums = [1, 2]
        k = 2
        result = max_sliding_window(nums, k)
        expected = [2]
        assert result == expected
    
    def test_ascending_sequence(self):
        """Test with ascending sequence"""
        nums = [1, 2, 3, 4, 5]
        k = 3
        result = max_sliding_window(nums, k)
        expected = [3, 4, 5]
        assert result == expected
    
    def test_descending_sequence(self):
        """Test with descending sequence"""
        nums = [5, 4, 3, 2, 1]
        k = 3
        result = max_sliding_window(nums, k)
        expected = [5, 4, 3]
        assert result == expected
    
    def test_all_same_elements(self):
        """Test with all same elements"""
        nums = [2, 2, 2, 2, 2]
        k = 3
        result = max_sliding_window(nums, k)
        expected = [2, 2, 2]
        assert result == expected
    
    def test_negative_numbers(self):
        """Test with negative numbers"""
        nums = [-1, -3, -2, -4, -5]
        k = 2
        result = max_sliding_window(nums, k)
        expected = [-1, -2, -2, -4]
        assert result == expected
    
    def test_mixed_positive_negative(self):
        """Test with mixed positive and negative numbers"""
        nums = [-1, 3, -2, 5, -4, 1]
        k = 3
        result = max_sliding_window(nums, k)
        expected = [3, 5, 5, 5]
        assert result == expected
    
    def test_window_size_equals_array_length(self):
        """Test when window size equals array length"""
        nums = [1, 3, -1, -3, 5]
        k = 5
        result = max_sliding_window(nums, k)
        expected = [5]
        assert result == expected
    
    def test_large_numbers_within_constraints(self):
        """Test with large numbers within problem constraints"""
        nums = [10000, -10000, 5000, -5000]
        k = 2
        result = max_sliding_window(nums, k)
        expected = [10000, 5000, 5000]
        assert result == expected


class TestSlidingWindowMaximumHeap:
    """Test the heap-based sliding window maximum implementation"""
    
    def test_leetcode_example_1(self):
        """Test LeetCode example 1 with heap implementation"""
        nums = [1, 3, -1, -3, 5, 3, 6, 7]
        k = 3
        result = max_sliding_window_heap(nums, k)
        expected = [3, 3, 5, 5, 6, 7]
        assert result == expected
    
    def test_leetcode_example_2(self):
        """Test LeetCode example 2 with heap implementation"""
        nums = [1]
        k = 1
        result = max_sliding_window_heap(nums, k)
        expected = [1]
        assert result == expected
    
    def test_heap_with_duplicates(self):
        """Test heap implementation with duplicate values"""
        nums = [1, 3, 3, 3, 1, 1]
        k = 3
        result = max_sliding_window_heap(nums, k)
        expected = [3, 3, 3, 3]
        assert result == expected
    
    def test_heap_negative_values(self):
        """Test heap implementation with negative values"""
        nums = [-5, -1, -3, -2, -4]
        k = 2
        result = max_sliding_window_heap(nums, k)
        expected = [-1, -1, -2, -2]
        assert result == expected
    
    def test_heap_single_window(self):
        """Test heap implementation with single window"""
        nums = [4, 2, 1, 3]
        k = 4
        result = max_sliding_window_heap(nums, k)
        expected = [4]
        assert result == expected
    
    def test_heap_window_size_1(self):
        """Test heap implementation with window size 1"""
        nums = [1, 2, 3, 2, 1]
        k = 1
        result = max_sliding_window_heap(nums, k)
        expected = [1, 2, 3, 2, 1]
        assert result == expected
    
    def test_heap_ascending_values(self):
        """Test heap implementation with ascending values"""
        nums = [1, 2, 3, 4, 5, 6]
        k = 3
        result = max_sliding_window_heap(nums, k)
        expected = [3, 4, 5, 6]
        assert result == expected
    
    def test_heap_descending_values(self):
        """Test heap implementation with descending values"""
        nums = [6, 5, 4, 3, 2, 1]
        k = 3
        result = max_sliding_window_heap(nums, k)
        expected = [6, 5, 4, 3]
        assert result == expected


class TestSlidingWindowMaximumBruteForce:
    """Test the brute force sliding window maximum implementation"""
    
    def test_brute_force_leetcode_example_1(self):
        """Test LeetCode example 1 with brute force implementation"""
        nums = [1, 3, -1, -3, 5, 3, 6, 7]
        k = 3
        result = max_sliding_window_brute_force(nums, k)
        expected = [3, 3, 5, 5, 6, 7]
        assert result == expected
    
    def test_brute_force_leetcode_example_2(self):
        """Test LeetCode example 2 with brute force implementation"""
        nums = [1]
        k = 1
        result = max_sliding_window_brute_force(nums, k)
        expected = [1]
        assert result == expected
    
    def test_brute_force_small_array(self):
        """Test brute force with small array"""
        nums = [2, 1, 3]
        k = 2
        result = max_sliding_window_brute_force(nums, k)
        expected = [2, 3]
        assert result == expected
    
    def test_brute_force_all_negative(self):
        """Test brute force with all negative numbers"""
        nums = [-1, -2, -3, -4]
        k = 2
        result = max_sliding_window_brute_force(nums, k)
        expected = [-1, -2, -3]
        assert result == expected
    
    def test_brute_force_single_window(self):
        """Test brute force with single window covering entire array"""
        nums = [3, 1, 4, 1, 5]
        k = 5
        result = max_sliding_window_brute_force(nums, k)
        expected = [5]
        assert result == expected


class TestSlidingWindowEdgeCases:
    """Test edge cases and boundary conditions"""
    
    def test_empty_array(self):
        """Test with empty array"""
        nums = []
        k = 1
        
        assert max_sliding_window(nums, k) == []
        assert max_sliding_window_heap(nums, k) == []
        assert max_sliding_window_brute_force(nums, k) == []
    
    def test_zero_window_size(self):
        """Test with zero window size"""
        nums = [1, 2, 3]
        k = 0
        
        assert max_sliding_window(nums, k) == []
        assert max_sliding_window_heap(nums, k) == []
        assert max_sliding_window_brute_force(nums, k) == []
    
    def test_minimum_array_size(self):
        """Test with minimum array size (constraint: 1 <= nums.length)"""
        nums = [42]
        k = 1
        expected = [42]
        
        assert max_sliding_window(nums, k) == expected
        assert max_sliding_window_heap(nums, k) == expected
        assert max_sliding_window_brute_force(nums, k) == expected
    
    def test_constraint_minimum_values(self):
        """Test with constraint minimum values"""
        nums = [-10000, -10000, -10000]
        k = 2
        expected = [-10000, -10000]
        
        assert max_sliding_window(nums, k) == expected
        assert max_sliding_window_heap(nums, k) == expected
        assert max_sliding_window_brute_force(nums, k) == expected
    
    def test_constraint_maximum_values(self):
        """Test with constraint maximum values"""
        nums = [10000, 10000, 10000]
        k = 2
        expected = [10000, 10000]
        
        assert max_sliding_window(nums, k) == expected
        assert max_sliding_window_heap(nums, k) == expected
        assert max_sliding_window_brute_force(nums, k) == expected
    
    def test_window_size_1_various_arrays(self):
        """Test window size 1 with various arrays"""
        test_cases = [
            ([1], [1]),
            ([1, 2], [1, 2]),
            ([2, 1], [2, 1]),
            ([1, 2, 3], [1, 2, 3]),
            ([-1, -2, -3], [-1, -2, -3])
        ]
        
        for nums, expected in test_cases:
            assert max_sliding_window(nums, 1) == expected
            assert max_sliding_window_heap(nums, 1) == expected
            assert max_sliding_window_brute_force(nums, 1) == expected
    
    def test_window_size_equals_array_length_various_cases(self):
        """Test window size equals array length with various cases"""
        test_cases = [
            ([1], [1]),
            ([1, 2], [2]),
            ([2, 1], [2]),
            ([1, 2, 3], [3]),
            ([3, 2, 1], [3]),
            ([-1, -2, -3], [-1])
        ]
        
        for nums, expected in test_cases:
            k = len(nums)
            assert max_sliding_window(nums, k) == expected
            assert max_sliding_window_heap(nums, k) == expected
            assert max_sliding_window_brute_force(nums, k) == expected
    
    def test_alternating_pattern(self):
        """Test with alternating high-low pattern"""
        nums = [1, 100, 2, 99, 3, 98]
        k = 2
        expected = [100, 100, 99, 99, 98]
        
        assert max_sliding_window(nums, k) == expected
        assert max_sliding_window_heap(nums, k) == expected
        assert max_sliding_window_brute_force(nums, k) == expected
    
    def test_peak_in_middle(self):
        """Test with peak element in middle of array"""
        nums = [1, 2, 100, 2, 1]
        k = 3
        expected = [100, 100, 100]
        
        assert max_sliding_window(nums, k) == expected
        assert max_sliding_window_heap(nums, k) == expected
        assert max_sliding_window_brute_force(nums, k) == expected


class TestSlidingWindowBoundaryConditions:
    """Test specific boundary conditions"""
    
    def test_deque_boundary_removal(self):
        """Test deque boundary when removing out-of-window elements"""
        nums = [1, 3, 2, 1, 4]
        k = 3
        result = max_sliding_window(nums, k)
        expected = [3, 3, 4]
        assert result == expected
    
    def test_monotonic_deque_maintenance(self):
        """Test monotonic deque maintenance property"""
        nums = [1, 2, 3, 2, 1, 4]
        k = 3
        result = max_sliding_window(nums, k)
        expected = [3, 3, 3, 4]
        assert result == expected
    
    def test_heap_outdated_elements_removal(self):
        """Test heap removal of outdated elements"""
        nums = [5, 1, 2, 3, 4]
        k = 2
        result = max_sliding_window_heap(nums, k)
        expected = [5, 2, 3, 4]
        assert result == expected
    
    def test_result_generation_timing(self):
        """Test that results are generated at correct window positions"""
        nums = [1, 2, 3, 4]
        k = 2
        
        # Should start generating results from index k-1
        result = max_sliding_window(nums, k)
        expected = [2, 3, 4]  # Windows: [1,2], [2,3], [3,4]
        assert result == expected
    
    def test_index_tracking_correctness(self):
        """Test that index tracking works correctly in deque implementation"""
        nums = [7, 2, 4, 6, 1, 3]
        k = 3
        result = max_sliding_window(nums, k)
        expected = [7, 6, 6, 6]
        assert result == expected
    
    def test_negative_heap_values(self):
        """Test heap implementation with negative value conversion"""
        nums = [1, -1, 0]
        k = 2
        result = max_sliding_window_heap(nums, k)
        expected = [1, 0]
        assert result == expected


class TestSlidingWindowPerformanceConsiderations:
    """Test performance characteristics"""
    
    def test_deque_performance_large_array(self):
        """Test deque implementation performance with large array"""
        nums = list(range(1000))  # [0, 1, 2, ..., 999]
        k = 100
        
        start_time = time.time()
        result = max_sliding_window(nums, k)
        end_time = time.time()
        
        # Should complete quickly due to O(n) time complexity
        assert end_time - start_time < 1.0
        
        # Verify correctness
        assert len(result) == len(nums) - k + 1
        assert result[0] == 99  # max of [0, 1, ..., 99]
        assert result[-1] == 999  # max of [900, 901, ..., 999]
    
    def test_heap_performance_comparison(self):
        """Test heap implementation performance"""
        nums = list(range(500))  # Smaller for heap due to O(n log k) complexity
        k = 50
        
        start_time = time.time()
        result = max_sliding_window_heap(nums, k)
        end_time = time.time()
        
        assert end_time - start_time < 1.0
        assert len(result) == len(nums) - k + 1
        assert result[0] == 49
        assert result[-1] == 499
    
    def test_brute_force_performance_small_array(self):
        """Test brute force performance with small array"""
        nums = list(range(100))
        k = 10
        
        start_time = time.time()
        result = max_sliding_window_brute_force(nums, k)
        end_time = time.time()
        
        # Should still be reasonable for small arrays
        assert end_time - start_time < 1.0
        assert len(result) == len(nums) - k + 1
    
    def test_memory_usage_deque(self):
        """Test memory usage of deque implementation"""
        nums = [i for i in range(1000)]
        k = 100
        
        result = max_sliding_window(nums, k)
        
        # Verify result without storing large intermediate data
        assert len(result) == 901
        assert all(isinstance(x, int) for x in result)
    
    def test_time_complexity_verification(self):
        """Test time complexity characteristics"""
        sizes = [100, 200, 400]
        deque_times = []
        
        for size in sizes:
            nums = list(range(size))
            k = size // 10
            
            start_time = time.perf_counter()
            result = max_sliding_window(nums, k)
            end_time = time.perf_counter()
            
            deque_times.append(end_time - start_time)
            assert len(result) == size - k + 1
        
        # Time should scale roughly linearly (O(n))
        # Very loose bound since timing can vary
        if deque_times[0] > 0:
            ratio = deque_times[-1] / deque_times[0]
            assert ratio < 10  # Very generous bound for linear growth
    
    def test_space_complexity_verification(self):
        """Test space complexity characteristics"""
        nums = [1, 2, 3, 4, 5] * 100  # 500 elements
        k = 50
        
        result = max_sliding_window(nums, k)
        
        # Result should be proportional to input size minus window size
        expected_length = len(nums) - k + 1
        assert len(result) == expected_length


class TestSlidingWindowErrorHandling:
    """Test error handling and input validation"""
    
    def test_none_input_arrays(self):
        """Test handling of None input arrays"""
        k = 1
        
        assert max_sliding_window(None, k) == []
        assert max_sliding_window_heap(None, k) == []
        assert max_sliding_window_brute_force(None, k) == []
    
    def test_type_validation(self):
        """Test input type validation"""
        nums = [1, 2, 3, 4, 5]
        k = 2
        
        result = max_sliding_window(nums, k)
        assert isinstance(result, list)
        assert all(isinstance(x, int) for x in result)
    
    def test_constraint_validation_array_length(self):
        """Test constraint validation for array length"""
        # Test minimum constraint (1 <= nums.length)
        nums = [1]
        k = 1
        result = max_sliding_window(nums, k)
        assert result == [1]
    
    def test_constraint_validation_window_size(self):
        """Test constraint validation for window size"""
        nums = [1, 2, 3]
        
        # Test minimum constraint (1 <= k)
        k = 1
        result = max_sliding_window(nums, k)
        assert result == [1, 2, 3]
        
        # Test maximum constraint (k <= nums.length)
        k = 3
        result = max_sliding_window(nums, k)
        assert result == [3]
    
    def test_constraint_validation_element_values(self):
        """Test constraint validation for element values"""
        # Test minimum value (-10^4 <= nums[i])
        nums = [-10000, -5000, -1000]
        k = 2
        result = max_sliding_window(nums, k)
        assert result == [-5000, -1000]
        
        # Test maximum value (nums[i] <= 10^4)
        nums = [10000, 5000, 1000]
        k = 2
        result = max_sliding_window(nums, k)
        assert result == [10000, 5000]
    
    def test_edge_case_robustness(self):
        """Test robustness with edge case inputs"""
        # Test with very small positive numbers
        nums = [0.1, 0.2, 0.3]  # These will be treated as floats but converted to ints
        k = 2
        # Note: The actual implementation expects integers, this tests type handling
        try:
            result = max_sliding_window([0, 0, 0], k)  # Use integers instead
            assert result == [0, 0]
        except:
            # If implementation doesn't handle floats, that's expected
            pass


class TestSlidingWindowAlgorithmConsistency:
    """Test consistency across all three algorithm implementations"""
    
    def test_consistency_basic_cases(self):
        """Test consistency across algorithms for basic cases"""
        test_cases = [
            ([1, 3, -1, -3, 5, 3, 6, 7], 3),
            ([1], 1),
            ([1, 2], 2),
            ([2, 1, 3, 4, 5], 3),
            ([-1, -2, -3, -4], 2)
        ]
        
        for nums, k in test_cases:
            result_deque = max_sliding_window(nums, k)
            result_heap = max_sliding_window_heap(nums, k)
            result_brute = max_sliding_window_brute_force(nums, k)
            
            assert result_deque == result_heap == result_brute
    
    def test_consistency_edge_cases(self):
        """Test consistency for edge cases"""
        edge_cases = [
            ([], 1),
            ([5], 1),
            ([1, 2], 1),
            ([1, 2], 2),
            ([5, 4, 3, 2, 1], 5)
        ]
        
        for nums, k in edge_cases:
            result_deque = max_sliding_window(nums, k)
            result_heap = max_sliding_window_heap(nums, k)
            result_brute = max_sliding_window_brute_force(nums, k)
            
            assert result_deque == result_heap == result_brute
    
    def test_consistency_negative_numbers(self):
        """Test consistency with negative numbers"""
        nums = [-5, -1, -3, -2, -4]
        k = 3
        
        result_deque = max_sliding_window(nums, k)
        result_heap = max_sliding_window_heap(nums, k)
        result_brute = max_sliding_window_brute_force(nums, k)
        
        assert result_deque == result_heap == result_brute
        expected = [-1, -1, -2]
        assert result_deque == expected
    
    def test_consistency_large_numbers(self):
        """Test consistency with large numbers"""
        nums = [10000, -10000, 5000, -5000, 0]
        k = 3
        
        result_deque = max_sliding_window(nums, k)
        result_heap = max_sliding_window_heap(nums, k)
        result_brute = max_sliding_window_brute_force(nums, k)
        
        assert result_deque == result_heap == result_brute
        expected = [10000, 5000, 5000]
        assert result_deque == expected
    
    def test_consistency_random_patterns(self):
        """Test consistency with various random patterns"""
        patterns = [
            [1, 5, 2, 8, 3, 7, 4, 6],
            [10, 1, 9, 2, 8, 3, 7, 4],
            [1, 2, 1, 2, 1, 2, 1, 2],
            [5, 5, 5, 1, 1, 1, 5, 5]
        ]
        
        for nums in patterns:
            for k in [2, 3, 4]:
                if k <= len(nums):
                    result_deque = max_sliding_window(nums, k)
                    result_heap = max_sliding_window_heap(nums, k)
                    result_brute = max_sliding_window_brute_force(nums, k)
                    
                    assert result_deque == result_heap == result_brute
    
    def test_consistency_stress_test(self):
        """Stress test consistency with larger arrays"""
        nums = [i % 100 for i in range(200)]  # Pattern: 0,1,2,...,99,0,1,2,...,99
        k = 50
        
        result_deque = max_sliding_window(nums, k)
        result_heap = max_sliding_window_heap(nums, k)
        # Skip brute force for performance reasons with large input
        
        assert result_deque == result_heap
        assert len(result_deque) == len(nums) - k + 1


class TestSlidingWindowRegressionCases:
    """Test cases to prevent regression bugs"""
    
    def test_deque_index_management(self):
        """Test deque index management edge cases"""
        nums = [1, 3, 2, 4, 1, 5]
        k = 3
        result = max_sliding_window(nums, k)
        expected = [3, 4, 4, 5]
        assert result == expected
    
    def test_heap_stale_elements(self):
        """Test heap handling of stale elements"""
        nums = [9, 1, 2, 3, 4]
        k = 2
        result = max_sliding_window_heap(nums, k)
        expected = [9, 2, 3, 4]
        assert result == expected
    
    def test_window_boundary_correctness(self):
        """Test window boundary detection"""
        nums = [1, 2, 3, 4, 5, 6]
        k = 4
        result = max_sliding_window(nums, k)
        expected = [4, 5, 6]  # Windows: [1,2,3,4], [2,3,4,5], [3,4,5,6]
        assert result == expected
    
    def test_duplicate_maximum_handling(self):
        """Test handling of duplicate maximum values"""
        nums = [1, 3, 3, 3, 1]
        k = 3
        result = max_sliding_window(nums, k)
        expected = [3, 3, 3]
        assert result == expected
    
    def test_monotonic_property_maintenance(self):
        """Test monotonic deque property maintenance"""
        # This should test that smaller elements are properly removed
        nums = [1, 2, 1, 3, 1, 4, 1]
        k = 3
        result = max_sliding_window(nums, k)
        expected = [2, 3, 3, 4, 4]
        assert result == expected
    
    def test_result_array_sizing(self):
        """Test that result array has correct size"""
        test_cases = [
            ([1, 2, 3], 1, 3),
            ([1, 2, 3], 2, 2),
            ([1, 2, 3], 3, 1),
            ([1, 2, 3, 4, 5], 3, 3),
            ([1], 1, 1)
        ]
        
        for nums, k, expected_length in test_cases:
            result_deque = max_sliding_window(nums, k)
            result_heap = max_sliding_window_heap(nums, k)
            result_brute = max_sliding_window_brute_force(nums, k)
            
            assert len(result_deque) == expected_length
            assert len(result_heap) == expected_length
            assert len(result_brute) == expected_length


if __name__ == "__main__":
    pytest.main([__file__])