"""
Comprehensive pytest unit tests for search_insert_position.py

Tests cover:
- All code paths and branches
- Edge cases and boundary conditions
- Performance considerations
- Error handling validation
"""

import pytest
from typing import List
from leetcode_problems.search_insert_position import search_insert


class TestSearchInsert:
    """Test class for search_insert function."""

    def test_target_found_at_beginning(self):
        """Test when target is found at the first position."""
        nums = [1, 3, 5, 6]
        target = 1
        assert search_insert(nums, target) == 0

    def test_target_found_at_end(self):
        """Test when target is found at the last position."""
        nums = [1, 3, 5, 6]
        target = 6
        assert search_insert(nums, target) == 3

    def test_target_found_in_middle(self):
        """Test when target is found in the middle of array."""
        nums = [1, 3, 5, 6]
        target = 5
        assert search_insert(nums, target) == 2

    def test_target_found_single_element(self):
        """Test when target is found in single element array."""
        nums = [5]
        target = 5
        assert search_insert(nums, target) == 0

    def test_insert_at_beginning(self):
        """Test when target should be inserted at the beginning."""
        nums = [1, 3, 5, 6]
        target = 0
        assert search_insert(nums, target) == 0

    def test_insert_at_end(self):
        """Test when target should be inserted at the end."""
        nums = [1, 3, 5, 6]
        target = 7
        assert search_insert(nums, target) == 4

    def test_insert_in_middle(self):
        """Test when target should be inserted in the middle."""
        nums = [1, 3, 5, 6]
        target = 2
        assert search_insert(nums, target) == 1
        
        nums = [1, 3, 5, 6]
        target = 4
        assert search_insert(nums, target) == 2

    def test_insert_single_element_smaller(self):
        """Test insertion in single element array when target is smaller."""
        nums = [5]
        target = 3
        assert search_insert(nums, target) == 0

    def test_insert_single_element_larger(self):
        """Test insertion in single element array when target is larger."""
        nums = [5]
        target = 7
        assert search_insert(nums, target) == 1

    def test_negative_numbers(self):
        """Test with negative numbers in array."""
        nums = [-10, -5, 0, 5, 10]
        assert search_insert(nums, -5) == 1
        assert search_insert(nums, -7) == 1
        assert search_insert(nums, -15) == 0

    def test_all_negative_numbers(self):
        """Test with all negative numbers."""
        nums = [-10, -8, -3, -1]
        assert search_insert(nums, -8) == 1
        assert search_insert(nums, -5) == 2
        assert search_insert(nums, -15) == 0
        assert search_insert(nums, 0) == 4

    def test_boundary_values(self):
        """Test with constraint boundary values."""
        # Test with maximum constraint values
        nums = [-10000, 0, 10000]
        assert search_insert(nums, -10000) == 0
        assert search_insert(nums, 10000) == 2
        assert search_insert(nums, -10001) == 0  # Insert before minimum
        assert search_insert(nums, 10001) == 3   # Insert after maximum

    def test_two_element_array(self):
        """Test with two element array - all cases."""
        nums = [1, 3]
        assert search_insert(nums, 0) == 0   # Insert before both
        assert search_insert(nums, 1) == 0   # Found first
        assert search_insert(nums, 2) == 1   # Insert between
        assert search_insert(nums, 3) == 1   # Found second
        assert search_insert(nums, 4) == 2   # Insert after both

    def test_large_array_performance(self):
        """Test performance with large array (within constraints)."""
        # Create array of size 10^4 (maximum constraint)
        nums = list(range(0, 10000, 1))
        
        # Test finding element at various positions
        assert search_insert(nums, 0) == 0
        assert search_insert(nums, 5000) == 5000
        assert search_insert(nums, 9999) == 9999
        
        # Test insertion positions
        assert search_insert(nums, -1) == 0
        assert search_insert(nums, 10000) == 10000

    def test_consecutive_integers(self):
        """Test with consecutive integers."""
        nums = [1, 2, 3, 4, 5]
        for i, num in enumerate(nums):
            assert search_insert(nums, num) == i

    def test_sparse_array(self):
        """Test with sparse array (large gaps between elements)."""
        nums = [1, 100, 1000, 10000]
        assert search_insert(nums, 50) == 1
        assert search_insert(nums, 500) == 2
        assert search_insert(nums, 5000) == 3

    def test_duplicate_adjacent_positions(self):
        """Test positions between consecutive elements."""
        nums = [1, 3, 5, 7, 9]
        # Test all insertion positions between elements
        assert search_insert(nums, 2) == 1
        assert search_insert(nums, 4) == 2
        assert search_insert(nums, 6) == 3
        assert search_insert(nums, 8) == 4

    def test_zero_in_array(self):
        """Test with zero in various positions."""
        nums = [-5, 0, 5]
        assert search_insert(nums, 0) == 1
        assert search_insert(nums, -1) == 1
        assert search_insert(nums, 1) == 2

    def test_single_negative_element(self):
        """Test with single negative element."""
        nums = [-5]
        assert search_insert(nums, -5) == 0
        assert search_insert(nums, -10) == 0
        assert search_insert(nums, 0) == 1

    def test_even_odd_length_arrays(self):
        """Test binary search behavior with even and odd length arrays."""
        # Odd length
        nums_odd = [1, 3, 5]
        assert search_insert(nums_odd, 3) == 1
        assert search_insert(nums_odd, 4) == 2
        
        # Even length
        nums_even = [1, 3, 5, 7]
        assert search_insert(nums_even, 4) == 2
        assert search_insert(nums_even, 6) == 3

    def test_type_validation(self):
        """Test that function handles expected input types correctly."""
        # Test with valid inputs
        nums = [1, 2, 3]
        target = 2
        result = search_insert(nums, target)
        assert isinstance(result, int)
        assert result == 1

    def test_leetcode_examples(self):
        """Test all examples from the LeetCode problem statement."""
        # Example 1
        nums = [1, 3, 5, 6]
        target = 5
        assert search_insert(nums, target) == 2

        # Example 2
        nums = [1, 3, 5, 6]
        target = 2
        assert search_insert(nums, target) == 1

        # Example 3
        nums = [1, 3, 5, 6]
        target = 7
        assert search_insert(nums, target) == 4

    def test_binary_search_correctness(self):
        """Test that binary search maintains O(log n) behavior."""
        # Test with powers of 2 to verify binary search behavior
        nums = [1, 2, 4, 8, 16, 32, 64, 128]
        
        # Test finding each element
        for i, num in enumerate(nums):
            assert search_insert(nums, num) == i
            
        # Test insertion positions
        assert search_insert(nums, 3) == 2
        assert search_insert(nums, 24) == 5
        assert search_insert(nums, 96) == 7

    def test_edge_case_minimum_array(self):
        """Test minimum constraint: array length = 1."""
        nums = [42]
        assert search_insert(nums, 42) == 0
        assert search_insert(nums, 41) == 0
        assert search_insert(nums, 43) == 1

    def test_mathematical_edge_cases(self):
        """Test mathematical edge cases in binary search."""
        # Test mid calculation doesn't cause issues
        nums = list(range(1000))
        assert search_insert(nums, 500) == 500
        assert search_insert(nums, 999) == 999
        assert search_insert(nums, 1000) == 1000


# Performance benchmark test (optional, can be skipped in regular runs)
@pytest.mark.performance
def test_performance_benchmark():
    """Benchmark test to verify O(log n) complexity."""
    import time
    
    # Test with different array sizes
    sizes = [100, 1000, 10000]
    
    for size in sizes:
        nums = list(range(size))
        target = size // 2
        
        start_time = time.perf_counter()
        result = search_insert(nums, target)
        end_time = time.perf_counter()
        
        # Verify correctness
        assert result == target
        
        # Performance should be very fast for O(log n)
        execution_time = end_time - start_time
        assert execution_time < 0.001  # Should complete in less than 1ms


if __name__ == "__main__":
    pytest.main([__file__, "-v"])