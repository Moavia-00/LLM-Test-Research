"""
Comprehensive pytest unit tests for sliding_window_maximum.py

This test suite provides complete coverage of all functions with focus on:
- Complete code path coverage
- Edge cases and boundary conditions
- Clear, descriptive test names
- Robust assertions for bug detection
- Performance validation
- Error handling verification
- Cross-implementation consistency validation

Tests cover all three sliding window maximum implementations:
1. max_sliding_window (monotonic deque approach)
2. max_sliding_window_heap (heap/priority queue approach)
3. max_sliding_window_brute_force (brute force approach)
"""

import pytest
import time
from typing import List, Callable
from leetcode_problems.sliding_window_maximum import (
    max_sliding_window,
    max_sliding_window_heap,
    max_sliding_window_brute_force
)


class TestHelperFunctions:
    """Helper functions and utilities for testing."""
    
    @staticmethod
    def generate_test_array(size: int, min_val: int = -10000, max_val: int = 10000) -> List[int]:
        """Generate a test array with specified size and value range."""
        import random
        random.seed(42)  # For reproducible tests
        return [random.randint(min_val, max_val) for _ in range(size)]
    
    @staticmethod
    def validate_sliding_window_result(nums: List[int], k: int, result: List[int]) -> bool:
        """
        Validate that the sliding window result is correct.
        
        Args:
            nums: Original array
            k: Window size
            result: Result from sliding window function
            
        Returns:
            True if result is valid
        """
        if not nums or k == 0:
            return result == []
        
        if k > len(nums):
            return result == []
        
        expected_length = len(nums) - k + 1
        if len(result) != expected_length:
            return False
        
        # Check each window
        for i in range(expected_length):
            window = nums[i:i + k]
            expected_max = max(window)
            if result[i] != expected_max:
                return False
        
        return True
    
    @staticmethod
    def get_all_window_maximums(nums: List[int], k: int) -> List[int]:
        """Get expected maximum values for all windows (reference implementation)."""
        if not nums or k == 0 or k > len(nums):
            return []
        
        result = []
        for i in range(len(nums) - k + 1):
            window_max = max(nums[i:i + k])
            result.append(window_max)
        
        return result


class TestMaxSlidingWindowDeque:
    """Test suite for the monotonic deque implementation."""
    
    def test_empty_array(self):
        """Test with empty array."""
        assert max_sliding_window([], 1) == []
        assert max_sliding_window([], 3) == []
    
    def test_zero_window_size(self):
        """Test with zero window size."""
        assert max_sliding_window([1, 2, 3], 0) == []
    
    def test_single_element_array(self):
        """Test with single element array."""
        assert max_sliding_window([5], 1) == [5]
    
    def test_window_size_one(self):
        """Test with window size 1."""
        nums = [1, 3, -1, -3, 5, 3, 6, 7]
        result = max_sliding_window(nums, 1)
        assert result == nums
    
    def test_window_size_equals_array_length(self):
        """Test when window size equals array length."""
        nums = [1, 3, -1, -3, 5]
        result = max_sliding_window(nums, 5)
        assert result == [5]  # Maximum of entire array
    
    def test_leetcode_example_1(self):
        """Test the first LeetCode example."""
        nums = [1, 3, -1, -3, 5, 3, 6, 7]
        k = 3
        result = max_sliding_window(nums, k)
        expected = [3, 3, 5, 5, 6, 7]
        assert result == expected
    
    def test_leetcode_example_2(self):
        """Test the second LeetCode example."""
        nums = [1]
        k = 1
        result = max_sliding_window(nums, k)
        expected = [1]
        assert result == expected
    
    def test_all_same_values(self):
        """Test with all identical values."""
        nums = [5, 5, 5, 5, 5]
        k = 3
        result = max_sliding_window(nums, k)
        expected = [5, 5, 5]
        assert result == expected
    
    def test_increasing_sequence(self):
        """Test with strictly increasing sequence."""
        nums = [1, 2, 3, 4, 5, 6]
        k = 3
        result = max_sliding_window(nums, k)
        expected = [3, 4, 5, 6]
        assert result == expected
    
    def test_decreasing_sequence(self):
        """Test with strictly decreasing sequence."""
        nums = [6, 5, 4, 3, 2, 1]
        k = 3
        result = max_sliding_window(nums, k)
        expected = [6, 5, 4, 3]
        assert result == expected
    
    def test_negative_values(self):
        """Test with negative values."""
        nums = [-1, -3, -2, -5, -4]
        k = 2
        result = max_sliding_window(nums, k)
        expected = [-1, -2, -2, -4]
        assert result == expected
    
    def test_mixed_positive_negative(self):
        """Test with mixed positive and negative values."""
        nums = [-1, 2, -3, 4, -5, 6]
        k = 3
        result = max_sliding_window(nums, k)
        expected = [2, 4, 4, 6]
        assert result == expected
    
    def test_zero_values(self):
        """Test with zero values."""
        nums = [0, 0, 1, 0, 0]
        k = 3
        result = max_sliding_window(nums, k)
        expected = [1, 1, 1]
        assert result == expected
    
    def test_maximum_at_boundaries(self):
        """Test when maximum is at window boundaries."""
        # Maximum at left boundary
        nums = [5, 1, 2, 3, 4]
        k = 3
        result = max_sliding_window(nums, k)
        expected = [5, 3, 4]
        assert result == expected
        
        # Maximum at right boundary
        nums = [1, 2, 5, 3, 4]
        k = 3
        result = max_sliding_window(nums, k)
        expected = [5, 5, 5]
        assert result == expected
    
    def test_duplicate_maximums(self):
        """Test with duplicate maximum values."""
        nums = [3, 3, 1, 3, 3]
        k = 3
        result = max_sliding_window(nums, k)
        expected = [3, 3, 3]
        assert result == expected
    
    def test_large_window_size(self):
        """Test with large window size."""
        nums = list(range(10))  # [0, 1, 2, ..., 9]
        k = 8
        result = max_sliding_window(nums, k)
        expected = [7, 8, 9]
        assert result == expected
    
    def test_mountain_pattern(self):
        """Test with mountain pattern (increase then decrease)."""
        nums = [1, 3, 5, 4, 2]
        k = 3
        result = max_sliding_window(nums, k)
        expected = [5, 5, 5]
        assert result == expected
    
    def test_valley_pattern(self):
        """Test with valley pattern (decrease then increase)."""
        nums = [5, 3, 1, 4, 6]
        k = 3
        result = max_sliding_window(nums, k)
        expected = [5, 4, 6]
        assert result == expected


class TestMaxSlidingWindowHeap:
    """Test suite for the heap implementation."""
    
    def test_empty_array_heap(self):
        """Test heap implementation with empty array."""
        assert max_sliding_window_heap([], 1) == []
        assert max_sliding_window_heap([], 3) == []
    
    def test_single_element_heap(self):
        """Test heap implementation with single element."""
        assert max_sliding_window_heap([42], 1) == [42]
    
    def test_leetcode_example_heap(self):
        """Test heap implementation with LeetCode examples."""
        nums = [1, 3, -1, -3, 5, 3, 6, 7]
        k = 3
        result = max_sliding_window_heap(nums, k)
        expected = [3, 3, 5, 5, 6, 7]
        assert result == expected
    
    def test_heap_with_duplicates(self):
        """Test heap implementation with duplicate values."""
        nums = [2, 2, 2, 2, 2]
        k = 2
        result = max_sliding_window_heap(nums, k)
        expected = [2, 2, 2, 2]
        assert result == expected
    
    def test_heap_with_negative_values(self):
        """Test heap implementation with negative values."""
        nums = [-1, -2, -3, -4]
        k = 2
        result = max_sliding_window_heap(nums, k)
        expected = [-1, -2, -3]
        assert result == expected
    
    def test_heap_increasing_sequence(self):
        """Test heap with increasing sequence."""
        nums = [1, 2, 3, 4, 5]
        k = 3
        result = max_sliding_window_heap(nums, k)
        expected = [3, 4, 5]
        assert result == expected
    
    def test_heap_decreasing_sequence(self):
        """Test heap with decreasing sequence."""
        nums = [5, 4, 3, 2, 1]
        k = 3
        result = max_sliding_window_heap(nums, k)
        expected = [5, 4, 3]
        assert result == expected
    
    def test_heap_window_size_equals_length(self):
        """Test heap when window size equals array length."""
        nums = [3, 1, 4, 1, 5]
        k = 5
        result = max_sliding_window_heap(nums, k)
        assert result == [5]
    
    def test_heap_large_values(self):
        """Test heap with large values at constraint boundaries."""
        nums = [10000, -10000, 5000, -5000]
        k = 2
        result = max_sliding_window_heap(nums, k)
        expected = [10000, 5000, 5000]
        assert result == expected


class TestMaxSlidingWindowBruteForce:
    """Test suite for the brute force implementation."""
    
    def test_empty_array_brute_force(self):
        """Test brute force with empty array."""
        assert max_sliding_window_brute_force([], 1) == []
        assert max_sliding_window_brute_force([], 5) == []
    
    def test_single_element_brute_force(self):
        """Test brute force with single element."""
        assert max_sliding_window_brute_force([7], 1) == [7]
    
    def test_leetcode_example_brute_force(self):
        """Test brute force with LeetCode examples."""
        nums = [1, 3, -1, -3, 5, 3, 6, 7]
        k = 3
        result = max_sliding_window_brute_force(nums, k)
        expected = [3, 3, 5, 5, 6, 7]
        assert result == expected
    
    def test_brute_force_small_arrays(self):
        """Test brute force with small arrays."""
        nums = [1, 2]
        k = 2
        result = max_sliding_window_brute_force(nums, k)
        expected = [2]
        assert result == expected
    
    def test_brute_force_all_negative(self):
        """Test brute force with all negative values."""
        nums = [-5, -1, -3, -2]
        k = 2
        result = max_sliding_window_brute_force(nums, k)
        expected = [-1, -1, -2]
        assert result == expected
    
    def test_brute_force_zero_window(self):
        """Test brute force with zero window size."""
        assert max_sliding_window_brute_force([1, 2, 3], 0) == []
    
    def test_brute_force_complex_pattern(self):
        """Test brute force with complex value pattern."""
        nums = [9, 10, 9, -7, -4, -8, 2, -6]
        k = 5
        result = max_sliding_window_brute_force(nums, k)
        expected = [10, 10, 9, 2]
        assert result == expected


class TestBoundaryConditionsAndConstraints:
    """Test boundary conditions and constraint validation."""
    
    def test_constraint_boundaries_all_implementations(self):
        """Test all implementations with constraint boundary values."""
        max_val = 10000
        min_val = -10000
        
        # Test array with boundary values
        nums = [min_val, 0, max_val, min_val, max_val]
        k = 3
        
        algorithms = [
            max_sliding_window,
            max_sliding_window_heap,
            max_sliding_window_brute_force
        ]
        
        expected = TestHelperFunctions.get_all_window_maximums(nums, k)
        
        for func in algorithms:
            result = func(nums, k)
            assert result == expected, f"{func.__name__} failed with boundary values"
    
    def test_maximum_array_length(self):
        """Test with arrays approaching maximum length constraint."""
        # Use smaller array for test efficiency (1000 vs 10^5)
        size = 1000
        nums = TestHelperFunctions.generate_test_array(size)
        k = 10
        
        algorithms = [
            max_sliding_window,
            max_sliding_window_heap,
            # Skip brute force for large arrays due to O(n*k) complexity
        ]
        
        expected = TestHelperFunctions.get_all_window_maximums(nums, k)
        
        for func in algorithms:
            result = func(nums, k)
            assert len(result) == size - k + 1
            assert TestHelperFunctions.validate_sliding_window_result(nums, k, result)
    
    def test_minimum_valid_inputs(self):
        """Test with minimum valid inputs per constraints."""
        # Minimum array length: 1, minimum k: 1
        nums = [42]
        k = 1
        
        for func in [max_sliding_window, max_sliding_window_heap, max_sliding_window_brute_force]:
            result = func(nums, k)
            assert result == [42]
    
    def test_maximum_window_size(self):
        """Test when k equals array length (maximum valid k)."""
        nums = [1, 5, 3, 2, 4]
        k = 5  # k == len(nums)
        
        for func in [max_sliding_window, max_sliding_window_heap, max_sliding_window_brute_force]:
            result = func(nums, k)
            assert result == [5]  # Maximum of entire array
    
    def test_alternating_min_max_values(self):
        """Test alternating between min and max constraint values."""
        nums = [10000, -10000, 10000, -10000, 10000]
        k = 3
        
        for func in [max_sliding_window, max_sliding_window_heap, max_sliding_window_brute_force]:
            result = func(nums, k)
            expected = [10000, 10000, 10000]
            assert result == expected
    
    def test_all_zeros(self):
        """Test with all zero values."""
        nums = [0] * 10
        k = 5
        
        for func in [max_sliding_window, max_sliding_window_heap, max_sliding_window_brute_force]:
            result = func(nums, k)
            expected = [0] * (len(nums) - k + 1)
            assert result == expected
    
    def test_large_window_small_array(self):
        """Test edge case where window size approaches array length."""
        nums = [1, 2, 3, 4]
        
        # Test various window sizes
        for k in range(1, len(nums) + 1):
            expected = TestHelperFunctions.get_all_window_maximums(nums, k)
            
            for func in [max_sliding_window, max_sliding_window_heap, max_sliding_window_brute_force]:
                result = func(nums, k)
                assert result == expected, f"{func.__name__} failed with k={k}"


class TestPerformanceAndComplexity:
    """Test performance characteristics and time complexity requirements."""
    
    def test_deque_performance(self):
        """Test deque implementation performance with large input."""
        size = 10000
        nums = TestHelperFunctions.generate_test_array(size)
        k = 100
        
        start_time = time.time()
        result = max_sliding_window(nums, k)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert execution_time < 1.0, f"Deque implementation too slow: {execution_time:.3f}s"
        
        # Verify correctness
        assert len(result) == size - k + 1
        assert TestHelperFunctions.validate_sliding_window_result(nums, k, result)
    
    def test_heap_performance(self):
        """Test heap implementation performance with large input."""
        size = 5000  # Smaller for O(n log k) algorithm
        nums = TestHelperFunctions.generate_test_array(size)
        k = 100
        
        start_time = time.time()
        result = max_sliding_window_heap(nums, k)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert execution_time < 2.0, f"Heap implementation too slow: {execution_time:.3f}s"
        
        # Verify correctness
        assert len(result) == size - k + 1
        assert TestHelperFunctions.validate_sliding_window_result(nums, k, result)
    
    def test_brute_force_performance(self):
        """Test brute force performance with smaller input."""
        size = 500  # Very small for O(n*k) algorithm
        nums = TestHelperFunctions.generate_test_array(size)
        k = 10
        
        start_time = time.time()
        result = max_sliding_window_brute_force(nums, k)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert execution_time < 2.0, f"Brute force too slow: {execution_time:.3f}s"
        
        # Verify correctness
        assert len(result) == size - k + 1
        assert TestHelperFunctions.validate_sliding_window_result(nums, k, result)
    
    def test_performance_comparison(self):
        """Compare performance of different algorithms."""
        size = 1000
        nums = TestHelperFunctions.generate_test_array(size)
        k = 50
        
        algorithms = [
            ("deque", max_sliding_window),
            ("heap", max_sliding_window_heap),
            ("brute_force", max_sliding_window_brute_force)
        ]
        
        results = {}
        times = {}
        
        for name, func in algorithms:
            start_time = time.time()
            result = func(nums, k)
            end_time = time.time()
            
            results[name] = result
            times[name] = end_time - start_time
        
        # All algorithms should produce the same result
        first_result = results["deque"]
        for name, result in results.items():
            assert result == first_result, f"{name} produced different result"
        
        # All should complete in reasonable time
        for name, exec_time in times.items():
            assert exec_time < 3.0, f"{name} too slow: {exec_time:.3f}s"
        
        # Performance can vary based on system and implementation details
        # Remove strict performance ordering assumption as it's not reliable
        pass
    
    def test_memory_efficiency(self):
        """Test memory usage doesn't grow excessively."""
        # Test that algorithms handle moderately large inputs without memory issues
        size = 5000
        nums = TestHelperFunctions.generate_test_array(size)
        k = 100
        
        # Test deque and heap (skip brute force for efficiency)
        for func in [max_sliding_window, max_sliding_window_heap]:
            result = func(nums, k)
            assert len(result) == size - k + 1
            assert isinstance(result, list)


class TestCrossImplementationConsistency:
    """Test that all implementations produce consistent results."""
    
    @pytest.mark.parametrize("test_case", [
        # Basic cases
        ([1, 3, -1, -3, 5, 3, 6, 7], 3),
        ([1], 1),
        
        # Edge cases
        ([1, 2], 2),
        ([5, 5, 5], 2),
        
        # Negative values
        ([-1, -3, -2], 2),
        ([-5, 0, 5], 3),
        
        # Increasing/decreasing
        ([1, 2, 3, 4, 5], 3),
        ([5, 4, 3, 2, 1], 3),
        
        # Mixed patterns
        ([9, 10, 9, -7, -4, -8, 2, -6], 5),
        ([1, 3, 2, 4, 3, 5, 4], 4),
        
        # Boundary values
        ([10000, -10000, 0], 2),
        ([-10000, 10000], 1),
        
        # Duplicates
        ([2, 2, 2, 1, 1, 1], 3),
        ([1, 1, 2, 2, 3, 3], 2),
    ])
    def test_all_implementations_consistent(self, test_case):
        """Parametrized test ensuring all implementations give identical results."""
        nums, k = test_case
        
        algorithms = [
            max_sliding_window,
            max_sliding_window_heap,
            max_sliding_window_brute_force
        ]
        
        results = []
        for func in algorithms:
            result = func(nums, k)
            results.append(result)
        
        # All should produce the same result
        first_result = results[0]
        for i, result in enumerate(results[1:], 1):
            assert result == first_result, \
                f"Algorithm {i} produced different result: {result} vs {first_result}"
        
        # Verify result is valid
        assert TestHelperFunctions.validate_sliding_window_result(nums, k, first_result)
    
    def test_consistency_with_random_data(self):
        """Test consistency with randomly generated data."""
        import random
        random.seed(123)
        
        # Test multiple random cases
        for _ in range(10):
            size = random.randint(5, 50)
            nums = [random.randint(-100, 100) for _ in range(size)]
            k = random.randint(1, size)
            
            algorithms = [
                max_sliding_window,
                max_sliding_window_heap,
                max_sliding_window_brute_force
            ]
            
            results = [func(nums, k) for func in algorithms]
            
            # All should produce the same result
            first_result = results[0]
            for result in results[1:]:
                assert result == first_result
            
            # Verify result is valid
            assert TestHelperFunctions.validate_sliding_window_result(nums, k, first_result)
    
    def test_consistency_edge_cases(self):
        """Test consistency with edge cases."""
        edge_cases = [
            ([], 1),
            ([1, 2, 3], 0),
            ([42], 1),
            ([1, 2], 3),  # k > len(nums), should return []
        ]
        
        algorithms = [
            max_sliding_window,
            max_sliding_window_heap,
            max_sliding_window_brute_force
        ]
        
        for nums, k in edge_cases:
            results = [func(nums, k) for func in algorithms]
            
            # All should produce the same result
            first_result = results[0]
            for result in results[1:]:
                assert result == first_result, f"Inconsistent results for {nums}, k={k}"


class TestErrorHandlingAndValidation:
    """Test error handling and edge cases."""
    
    def test_invalid_window_size_larger_than_array(self):
        """Test behavior when k > len(nums)."""
        nums = [1, 2, 3]
        k = 5
        
        # All implementations should handle this gracefully
        for func in [max_sliding_window, max_sliding_window_heap, max_sliding_window_brute_force]:
            result = func(nums, k)
            assert result == [], f"{func.__name__} should return empty list when k > len(nums)"
    
    def test_empty_input_handling(self):
        """Test handling of empty inputs."""
        for func in [max_sliding_window, max_sliding_window_heap, max_sliding_window_brute_force]:
            # Empty array
            assert func([], 1) == []
            assert func([], 5) == []
            
            # Zero window size
            assert func([1, 2, 3], 0) == []
    
    def test_single_element_edge_cases(self):
        """Test edge cases with single elements."""
        for func in [max_sliding_window, max_sliding_window_heap, max_sliding_window_brute_force]:
            # Single element, k=1
            assert func([42], 1) == [42]
            
            # Single element, k > 1
            assert func([42], 2) == []
    
    def test_robustness_with_extreme_values(self):
        """Test robustness with extreme values within constraints."""
        max_val = 10000
        min_val = -10000
        
        test_cases = [
            ([max_val], 1),
            ([min_val], 1),
            ([max_val, min_val], 2),
            ([min_val, max_val, min_val], 2),
            ([max_val] * 5, 3),
            ([min_val] * 5, 3),
        ]
        
        for nums, k in test_cases:
            expected = TestHelperFunctions.get_all_window_maximums(nums, k)
            
            for func in [max_sliding_window, max_sliding_window_heap, max_sliding_window_brute_force]:
                result = func(nums, k)
                assert result == expected, f"{func.__name__} failed with extreme values"
    
    def test_input_type_validation(self):
        """Test that functions work with valid input types."""
        # Test with different valid input formats
        test_cases = [
            ([1, 2, 3], 2),
            (list(range(5)), 3),
            ([int(x) for x in [1.0, 2.0, 3.0]], 2),  # Converted floats
        ]
        
        for nums, k in test_cases:
            expected = TestHelperFunctions.get_all_window_maximums(nums, k)
            
            for func in [max_sliding_window, max_sliding_window_heap, max_sliding_window_brute_force]:
                result = func(nums, k)
                assert result == expected


class TestComplexScenarios:
    """Test complex real-world scenarios."""
    
    def test_stock_price_simulation(self):
        """Test with stock price-like data."""
        # Simulate stock prices with ups and downs
        stock_prices = [100, 102, 98, 105, 110, 95, 120, 115, 125, 130]
        k = 3
        
        for func in [max_sliding_window, max_sliding_window_heap, max_sliding_window_brute_force]:
            result = func(stock_prices, k)
            
            # Verify each window's maximum
            assert TestHelperFunctions.validate_sliding_window_result(stock_prices, k, result)
            
            # Check specific windows
            assert result[0] == max(stock_prices[0:3])  # First window
            assert result[-1] == max(stock_prices[-3:])  # Last window
    
    def test_temperature_readings(self):
        """Test with temperature reading-like data."""
        temperatures = [-5, -2, 0, 3, 8, 12, 15, 18, 16, 10, 5, 0]
        k = 4
        
        expected = TestHelperFunctions.get_all_window_maximums(temperatures, k)
        
        for func in [max_sliding_window, max_sliding_window_heap, max_sliding_window_brute_force]:
            result = func(temperatures, k)
            assert result == expected
    
    def test_fibonacci_like_sequence(self):
        """Test with Fibonacci-like sequence."""
        fib = [1, 1, 2, 3, 5, 8, 13, 21, 34]
        k = 3
        
        expected = TestHelperFunctions.get_all_window_maximums(fib, k)
        
        for func in [max_sliding_window, max_sliding_window_heap, max_sliding_window_brute_force]:
            result = func(fib, k)
            assert result == expected
    
    def test_alternating_pattern_stress(self):
        """Test with alternating high-low pattern."""
        pattern = []
        for i in range(20):
            pattern.append(100 if i % 2 == 0 else 1)
        
        k = 5
        expected = TestHelperFunctions.get_all_window_maximums(pattern, k)
        
        for func in [max_sliding_window, max_sliding_window_heap, max_sliding_window_brute_force]:
            result = func(pattern, k)
            assert result == expected
    
    def test_plateau_pattern(self):
        """Test with plateau pattern (constant values in middle)."""
        plateau = [1, 2, 5, 5, 5, 5, 5, 3, 1]
        k = 4
        
        expected = TestHelperFunctions.get_all_window_maximums(plateau, k)
        
        for func in [max_sliding_window, max_sliding_window_heap, max_sliding_window_brute_force]:
            result = func(plateau, k)
            assert result == expected
            
            # All results should be 5 (the plateau value)
            assert all(val == 5 for val in result)
    
    def test_random_walk_simulation(self):
        """Test with random walk-like data."""
        import random
        random.seed(456)
        
        # Generate random walk
        walk = [0]
        for _ in range(49):
            step = random.choice([-1, 1])
            walk.append(walk[-1] + step)
        
        k = 7
        expected = TestHelperFunctions.get_all_window_maximums(walk, k)
        
        for func in [max_sliding_window, max_sliding_window_heap, max_sliding_window_brute_force]:
            result = func(walk, k)
            assert result == expected


if __name__ == "__main__":
    # Run the tests
    pytest.main([__file__, "-v", "--tb=short"])
