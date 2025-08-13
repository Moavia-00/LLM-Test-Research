"""
Comprehensive pytest unit tests for sliding_window_maximum.py

Tests cover:
- All code paths and edge cases
- Boundary conditions
- Error handling
- Performance considerations
- Multiple algorithm implementations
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
    """Test suite for sliding window maximum algorithms."""
    
    # Test data for parameterized tests
    ALGORITHMS = [
        max_sliding_window,
        max_sliding_window_heap,
        max_sliding_window_brute_force
    ]
    
    def test_empty_array(self):
        """Test with empty input array."""
        for algo in self.ALGORITHMS:
            assert algo([], 1) == []
            assert algo([], 3) == []
    
    def test_zero_window_size(self):
        """Test with zero window size."""
        for algo in self.ALGORITHMS:
            assert algo([1, 2, 3], 0) == []
    
    def test_single_element_array(self):
        """Test with single element array."""
        for algo in self.ALGORITHMS:
            assert algo([5], 1) == [5]
    
    def test_window_size_equals_array_length(self):
        """Test when window size equals array length."""
        nums = [1, 3, -1, -3, 5]
        expected = [5]
        for algo in self.ALGORITHMS:
            assert algo(nums, 5) == expected
    
    def test_window_size_one(self):
        """Test with window size of 1."""
        nums = [1, 3, -1, -3, 5, 3, 6, 7]
        expected = nums  # Each element is its own maximum
        for algo in self.ALGORITHMS:
            assert algo(nums, 1) == expected
    
    def test_leetcode_example_1(self):
        """Test with LeetCode example 1."""
        nums = [1, 3, -1, -3, 5, 3, 6, 7]
        k = 3
        expected = [3, 3, 5, 5, 6, 7]
        for algo in self.ALGORITHMS:
            assert algo(nums, k) == expected
    
    def test_leetcode_example_2(self):
        """Test with LeetCode example 2."""
        nums = [1]
        k = 1
        expected = [1]
        for algo in self.ALGORITHMS:
            assert algo(nums, k) == expected
    
    def test_all_same_elements(self):
        """Test with array containing all same elements."""
        nums = [5, 5, 5, 5, 5]
        k = 3
        expected = [5, 5, 5]
        for algo in self.ALGORITHMS:
            assert algo(nums, k) == expected
    
    def test_ascending_order(self):
        """Test with array in ascending order."""
        nums = [1, 2, 3, 4, 5, 6]
        k = 3
        expected = [3, 4, 5, 6]
        for algo in self.ALGORITHMS:
            assert algo(nums, k) == expected
    
    def test_descending_order(self):
        """Test with array in descending order."""
        nums = [6, 5, 4, 3, 2, 1]
        k = 3
        expected = [6, 5, 4, 3]
        for algo in self.ALGORITHMS:
            assert algo(nums, k) == expected
    
    def test_negative_numbers_only(self):
        """Test with array containing only negative numbers."""
        nums = [-1, -3, -2, -5, -4]
        k = 2
        expected = [-1, -2, -2, -4]
        for algo in self.ALGORITHMS:
            assert algo(nums, k) == expected
    
    def test_mixed_positive_negative(self):
        """Test with mixed positive and negative numbers."""
        nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
        k = 3
        expected = [1, 4, 4, 4, 2, 2, 4]
        for algo in self.ALGORITHMS:
            assert algo(nums, k) == expected
    
    def test_large_window_size(self):
        """Test with large window size (but valid)."""
        nums = [1, 2, 3, 4, 5]
        k = 4
        expected = [4, 5]
        for algo in self.ALGORITHMS:
            assert algo(nums, k) == expected
    
    def test_boundary_values(self):
        """Test with boundary constraint values."""
        # Test with constraint limits: -10^4 <= nums[i] <= 10^4
        nums = [-10000, 10000, -5000, 5000]
        k = 2
        expected = [10000, 10000, 5000]
        for algo in self.ALGORITHMS:
            assert algo(nums, k) == expected
    
    def test_two_element_array(self):
        """Test with two element array and different window sizes."""
        nums = [3, 1]
        
        # Window size 1
        expected_k1 = [3, 1]
        for algo in self.ALGORITHMS:
            assert algo(nums, 1) == expected_k1
        
        # Window size 2
        expected_k2 = [3]
        for algo in self.ALGORITHMS:
            assert algo(nums, 2) == expected_k2
    
    def test_alternating_pattern(self):
        """Test with alternating high-low pattern."""
        nums = [1, 10, 2, 9, 3, 8, 4, 7]
        k = 3
        expected = [10, 10, 9, 9, 8, 8]
        for algo in self.ALGORITHMS:
            assert algo(nums, k) == expected
    
    def test_peak_in_middle(self):
        """Test with peak element in the middle."""
        nums = [1, 2, 10, 3, 1]
        k = 3
        expected = [10, 10, 10]
        for algo in self.ALGORITHMS:
            assert algo(nums, k) == expected
    
    def test_duplicate_maximums(self):
        """Test with duplicate maximum values."""
        nums = [5, 3, 5, 2, 5, 1]
        k = 3
        expected = [5, 5, 5, 5]
        for algo in self.ALGORITHMS:
            assert algo(nums, k) == expected


class TestPerformanceAndComplexity:
    """Performance and complexity tests."""
    
    def test_deque_solution_performance(self):
        """Test that deque solution performs well on large input."""
        # Create large array
        nums = list(range(10000))
        k = 1000
        
        start_time = time.time()
        result = max_sliding_window(nums, k)
        end_time = time.time()
        
        # Should complete quickly (under 1 second for this size)
        assert end_time - start_time < 1.0
        assert len(result) == len(nums) - k + 1
        
        # Verify correctness on large input
        assert result[0] == k - 1  # First window max
        assert result[-1] == nums[-1]  # Last window max
    
    def test_heap_solution_performance(self):
        """Test heap solution performance."""
        nums = list(range(1000))
        k = 100
        
        start_time = time.time()
        result = max_sliding_window_heap(nums, k)
        end_time = time.time()
        
        # Should complete reasonably quickly
        assert end_time - start_time < 1.0
        assert len(result) == len(nums) - k + 1
    
    def test_brute_force_correctness_only(self):
        """Test brute force solution correctness."""
        # Small input for brute force to avoid timeout
        nums = [1, 3, -1, -3, 5, 3, 6, 7]
        k = 3
        expected = [3, 3, 5, 5, 6, 7]
        
        result = max_sliding_window_brute_force(nums, k)
        assert result == expected
    
    def test_algorithm_consistency(self):
        """Test that all algorithms produce same results."""
        test_cases = [
            ([1, 3, -1, -3, 5, 3, 6, 7], 3),
            ([1, 2, 3, 4, 5], 2),
            ([-1, -2, -3], 2),
            ([5], 1),
            ([1, 1, 1, 1], 2)
        ]
        
        for nums, k in test_cases:
            deque_result = max_sliding_window(nums, k)
            heap_result = max_sliding_window_heap(nums, k)
            brute_result = max_sliding_window_brute_force(nums, k)
            
            assert deque_result == heap_result == brute_result


class TestEdgeCasesAndErrorHandling:
    """Test edge cases and error conditions."""
    
    def test_none_input(self):
        """Test with None input."""
        for algo in [max_sliding_window, max_sliding_window_heap, max_sliding_window_brute_force]:
            assert algo(None, 1) == []
    
    def test_window_larger_than_array(self):
        """Test when window size is larger than array length."""
        # This should be handled gracefully based on constraints
        nums = [1, 2, 3]
        k = 5
        
        # Based on the constraint that k <= nums.length, this shouldn't happen
        # But if it does, should return empty or handle gracefully
        for algo in [max_sliding_window, max_sliding_window_heap, max_sliding_window_brute_force]:
            result = algo(nums, k)
            # Should either be empty or handle gracefully
            assert isinstance(result, list)
    
    def test_very_large_numbers(self):
        """Test with very large numbers within constraints."""
        nums = [9999, -9999, 9998, -9998]
        k = 2
        expected = [9999, 9998, 9998]
        
        for algo in [max_sliding_window, max_sliding_window_heap, max_sliding_window_brute_force]:
            assert algo(nums, k) == expected
    
    def test_single_negative_element(self):
        """Test with single negative element."""
        nums = [-5]
        k = 1
        expected = [-5]
        
        for algo in [max_sliding_window, max_sliding_window_heap, max_sliding_window_brute_force]:
            assert algo(nums, k) == expected


class TestSpecificAlgorithmBehavior:
    """Test specific behaviors of individual algorithms."""
    
    def test_deque_maintains_order(self):
        """Test that deque solution maintains correct order."""
        nums = [1, 3, 2, 4]
        k = 2
        expected = [3, 3, 4]
        
        result = max_sliding_window(nums, k)
        assert result == expected
    
    def test_heap_handles_duplicates(self):
        """Test that heap solution handles duplicates correctly."""
        nums = [2, 2, 2, 2]
        k = 3
        expected = [2, 2]
        
        result = max_sliding_window_heap(nums, k)
        assert result == expected
    
    def test_early_termination_optimization(self):
        """Test early termination for k=1 case."""
        nums = [1, 2, 3, 4, 5]
        k = 1
        
        # Should return original array for k=1
        result = max_sliding_window(nums, k)
        assert result == nums


# Pytest fixtures for reusable test data
@pytest.fixture
def sample_data():
    """Fixture providing sample test data."""
    return {
        'basic': ([1, 3, -1, -3, 5, 3, 6, 7], 3, [3, 3, 5, 5, 6, 7]),
        'single': ([5], 1, [5]),
        'negative': ([-1, -3, -2], 2, [-1, -2]),
        'ascending': ([1, 2, 3, 4], 2, [2, 3, 4])
    }


def test_with_fixture(sample_data):
    """Test using pytest fixture."""
    for name, (nums, k, expected) in sample_data.items():
        result = max_sliding_window(nums, k)
        assert result == expected, f"Failed for test case: {name}"


def test_performance_benchmark():
    """Benchmark test for performance comparison."""
    import random
    
    # Generate random test data
    nums = [random.randint(-10000, 10000) for _ in range(1000)]
    k = 100
    
    # Time each algorithm
    algorithms = [
        ("deque", max_sliding_window),
        ("heap", max_sliding_window_heap),
    ]
    
    results = {}
    for name, algo in algorithms:
        start = time.time()
        result = algo(nums, k)
        end = time.time()
        results[name] = (end - start, result)
    
    # Verify all algorithms produce same result
    deque_result = results["deque"][1]
    heap_result = results["heap"][1]
    assert deque_result == heap_result
    
    # Deque should be faster
    assert results["deque"][0] < results["heap"][0] * 2  # Allow some variance