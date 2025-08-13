"""
Comprehensive pytest unit tests for search_insert_position.py
Tests the search_insert function for finding insert positions in sorted arrays.
"""

import pytest
import time
import sys
from typing import List

from leetcode_problems.search_insert_position import search_insert


class TestSearchInsertPositionBasic:
    """Test class for basic functionality of search insert position."""
    
    def test_target_found_at_beginning(self):
        """Test when target is found at the beginning of array."""
        assert search_insert([1, 3, 5, 6], 1) == 0
        assert search_insert([5, 10, 15, 20], 5) == 0
        assert search_insert([0], 0) == 0
    
    def test_target_found_at_end(self):
        """Test when target is found at the end of array."""
        assert search_insert([1, 3, 5, 6], 6) == 3
        assert search_insert([5, 10, 15, 20], 20) == 3
        assert search_insert([0], 0) == 0
    
    def test_target_found_in_middle(self):
        """Test when target is found in the middle of array."""
        assert search_insert([1, 3, 5, 6], 5) == 2
        assert search_insert([1, 3, 5, 6], 3) == 1
        assert search_insert([2, 4, 6, 8, 10], 6) == 2
        assert search_insert([2, 4, 6, 8, 10], 8) == 3
    
    def test_target_not_found_insert_at_beginning(self):
        """Test when target is not found and should be inserted at beginning."""
        assert search_insert([3, 5, 6], 1) == 0
        assert search_insert([5, 10, 15, 20], 2) == 0
        assert search_insert([10], 5) == 0
    
    def test_target_not_found_insert_at_end(self):
        """Test when target is not found and should be inserted at end."""
        assert search_insert([1, 3, 5, 6], 7) == 4
        assert search_insert([1, 3, 5], 10) == 3
        assert search_insert([1], 5) == 1
    
    def test_target_not_found_insert_in_middle(self):
        """Test when target is not found and should be inserted in middle."""
        assert search_insert([1, 3, 5, 6], 2) == 1
        assert search_insert([1, 3, 5, 6], 4) == 2
        assert search_insert([1, 5, 10, 15], 7) == 2
        assert search_insert([2, 4, 8, 10], 6) == 2


class TestSearchInsertPositionLeetCodeExamples:
    """Test class for LeetCode examples."""
    
    def test_example_1(self):
        """Test LeetCode Example 1: nums = [1,3,5,6], target = 5 -> 2"""
        assert search_insert([1, 3, 5, 6], 5) == 2
    
    def test_example_2(self):
        """Test LeetCode Example 2: nums = [1,3,5,6], target = 2 -> 1"""
        assert search_insert([1, 3, 5, 6], 2) == 1
    
    def test_example_3(self):
        """Test LeetCode Example 3: nums = [1,3,5,6], target = 7 -> 4"""
        assert search_insert([1, 3, 5, 6], 7) == 4


class TestSearchInsertPositionSingleElement:
    """Test class for single element arrays."""
    
    def test_single_element_target_found(self):
        """Test single element array where target is found."""
        assert search_insert([5], 5) == 0
        assert search_insert([1], 1) == 0
        assert search_insert([0], 0) == 0
        assert search_insert([-1], -1) == 0
    
    def test_single_element_target_smaller(self):
        """Test single element array where target is smaller."""
        assert search_insert([5], 3) == 0
        assert search_insert([1], 0) == 0
        assert search_insert([0], -1) == 0
        assert search_insert([10], -5) == 0
    
    def test_single_element_target_larger(self):
        """Test single element array where target is larger."""
        assert search_insert([5], 7) == 1
        assert search_insert([1], 2) == 1
        assert search_insert([0], 1) == 1
        assert search_insert([-10], 0) == 1


class TestSearchInsertPositionTwoElements:
    """Test class for two element arrays."""
    
    def test_two_elements_target_found_first(self):
        """Test two element array where target is the first element."""
        assert search_insert([1, 5], 1) == 0
        assert search_insert([0, 10], 0) == 0
        assert search_insert([-5, 5], -5) == 0
    
    def test_two_elements_target_found_second(self):
        """Test two element array where target is the second element."""
        assert search_insert([1, 5], 5) == 1
        assert search_insert([0, 10], 10) == 1
        assert search_insert([-5, 5], 5) == 1
    
    def test_two_elements_target_before_first(self):
        """Test two element array where target should be inserted before first."""
        assert search_insert([5, 10], 3) == 0
        assert search_insert([1, 5], 0) == 0
        assert search_insert([0, 10], -1) == 0
    
    def test_two_elements_target_between(self):
        """Test two element array where target should be inserted between elements."""
        assert search_insert([1, 5], 3) == 1
        assert search_insert([0, 10], 5) == 1
        assert search_insert([-5, 5], 0) == 1
    
    def test_two_elements_target_after_last(self):
        """Test two element array where target should be inserted after last."""
        assert search_insert([1, 5], 7) == 2
        assert search_insert([0, 10], 15) == 2
        assert search_insert([-5, 5], 10) == 2


class TestSearchInsertPositionEdgeCases:
    """Test class for edge cases and boundary conditions."""
    
    def test_negative_numbers(self):
        """Test arrays containing negative numbers."""
        assert search_insert([-10, -5, 0, 5, 10], -3) == 2
        assert search_insert([-10, -5, 0, 5, 10], -5) == 1
        assert search_insert([-10, -5, 0, 5, 10], -15) == 0
        assert search_insert([-5, -3, -1], -4) == 1
    
    def test_all_negative_numbers(self):
        """Test arrays with all negative numbers."""
        assert search_insert([-10, -8, -5, -2], -6) == 2
        assert search_insert([-10, -8, -5, -2], -1) == 4
        assert search_insert([-10, -8, -5, -2], -15) == 0
        assert search_insert([-10, -8, -5, -2], -8) == 1
    
    def test_zero_in_array(self):
        """Test arrays containing zero."""
        assert search_insert([-2, 0, 2, 4], 0) == 1
        assert search_insert([0, 1, 2, 3], 0) == 0
        assert search_insert([-1, 0, 1], -0.5) == 1  # Note: -0.5 will be treated as non-integer
    
    def test_constraint_boundary_values(self):
        """Test values at constraint boundaries (-10^4 to 10^4)."""
        # Test minimum constraint values
        assert search_insert([-10000, -5000, 0, 5000], -10000) == 0
        assert search_insert([-10000, -5000, 0, 5000], -15000) == 0
        
        # Test maximum constraint values
        assert search_insert([-5000, 0, 5000, 10000], 10000) == 3
        assert search_insert([-5000, 0, 5000, 10000], 15000) == 4
        
        # Test mixed boundary values
        assert search_insert([-10000, 0, 10000], 0) == 1
        assert search_insert([-10000, 0, 10000], 5000) == 2


class TestSearchInsertPositionLargeArrays:
    """Test class for larger arrays to test algorithm efficiency."""
    
    def test_large_array_target_found(self):
        """Test large array where target is found."""
        nums = list(range(0, 1000, 2))  # [0, 2, 4, 6, ..., 998]
        assert search_insert(nums, 500) == 250
        assert search_insert(nums, 0) == 0
        assert search_insert(nums, 998) == 499
    
    def test_large_array_target_not_found(self):
        """Test large array where target is not found."""
        nums = list(range(0, 1000, 2))  # [0, 2, 4, 6, ..., 998]
        assert search_insert(nums, 501) == 251  # Insert after 500
        assert search_insert(nums, -1) == 0     # Insert at beginning
        assert search_insert(nums, 999) == 500  # Insert at end
        assert search_insert(nums, 1) == 1      # Insert between 0 and 2
    
    def test_maximum_size_array(self):
        """Test array at maximum constraint size (10^4 elements)."""
        nums = list(range(10000))  # [0, 1, 2, ..., 9999]
        assert search_insert(nums, 5000) == 5000
        assert search_insert(nums, 0) == 0
        assert search_insert(nums, 9999) == 9999
        assert search_insert(nums, 10000) == 10000  # Insert at end
        assert search_insert(nums, -1) == 0         # Insert at beginning


class TestSearchInsertPositionPerformance:
    """Test class for performance considerations."""
    
    def test_performance_logarithmic_complexity(self):
        """Test that the algorithm maintains O(log n) complexity."""
        times = []
        sizes = [1000, 2000, 4000, 8000]
        
        for size in sizes:
            nums = list(range(size))
            target = size // 2  # Middle element
            
            start_time = time.time()
            for _ in range(100):  # Run multiple times for more accurate timing
                search_insert(nums, target)
            end_time = time.time()
            
            times.append(end_time - start_time)
        
        # Time should grow logarithmically, not linearly
        # If it were O(n), doubling size should roughly double time
        # If it's O(log n), the ratio should be much smaller
        ratio = times[-1] / times[0] if times[0] > 0 else 1
        expected_linear_ratio = sizes[-1] / sizes[0]  # Would be 8 if linear
        assert ratio < expected_linear_ratio / 2, f"Time complexity seems worse than O(log n): ratio {ratio:.2f}"
    
    def test_performance_large_array(self):
        """Test performance with large arrays."""
        nums = list(range(10000))
        
        start_time = time.time()
        # Test various positions
        search_insert(nums, 0)      # Beginning
        search_insert(nums, 5000)   # Middle
        search_insert(nums, 9999)   # End
        search_insert(nums, 10000)  # Beyond end
        search_insert(nums, -1)     # Before beginning
        end_time = time.time()
        
        # Should be very fast for O(log n) algorithm
        assert end_time - start_time < 0.1, f"Large array operations took too long: {end_time - start_time:.4f}s"
    
    def test_worst_case_performance(self):
        """Test worst-case performance scenarios."""
        # Worst case: target not found, requires full binary search
        nums = list(range(0, 10000, 2))  # Even numbers only
        
        start_time = time.time()
        # Search for odd numbers (not in array)
        for target in [1, 101, 1001, 5001, 9001]:
            search_insert(nums, target)
        end_time = time.time()
        
        # Should still be fast even in worst case
        assert end_time - start_time < 0.1, "Worst-case performance is too slow"


class TestSearchInsertPositionErrorHandling:
    """Test class for error handling and robustness."""
    
    def test_empty_array_handling(self):
        """Test behavior with empty arrays."""
        # Note: The constraint says 1 <= nums.length, so empty arrays
        # are technically outside the problem constraints, but we should
        # handle them gracefully if they occur
        try:
            result = search_insert([], 5)
            assert result == 0, "Empty array should return insert position 0"
        except (IndexError, ValueError):
            # This is also acceptable behavior for invalid input
            pass
    
    def test_non_list_input(self):
        """Test behavior with non-list input."""
        with pytest.raises((TypeError, AttributeError)):
            search_insert("not a list", 5)
        
        with pytest.raises((TypeError, AttributeError)):
            search_insert(None, 5)
        
        with pytest.raises((TypeError, AttributeError)):
            search_insert(123, 5)
    
    def test_non_integer_elements(self):
        """Test behavior with non-integer elements."""
        # Should work with other comparable types
        assert search_insert([1.0, 3.0, 5.0, 6.0], 2.0) == 1
        assert search_insert([1.0, 3.0, 5.0, 6.0], 5.0) == 2
    
    def test_non_integer_target(self):
        """Test behavior with non-integer target."""
        # Should work with float targets
        assert search_insert([1, 3, 5, 6], 2.5) == 1
        assert search_insert([1, 3, 5, 6], 5.5) == 3
    
    def test_unsorted_array_behavior(self):
        """Test behavior with unsorted arrays (invalid input)."""
        # Note: The problem states array is sorted, but testing robustness
        # The algorithm will still return a position, but it may not be meaningful
        result = search_insert([3, 1, 5, 2], 4)
        assert isinstance(result, int) and 0 <= result <= 4


class TestSearchInsertPositionSpecialSequences:
    """Test class for special number sequences."""
    
    def test_arithmetic_sequence(self):
        """Test arithmetic sequences."""
        # Sequence: 2, 5, 8, 11, 14
        nums = [2, 5, 8, 11, 14]
        assert search_insert(nums, 8) == 2
        assert search_insert(nums, 6) == 2
        assert search_insert(nums, 15) == 5
        assert search_insert(nums, 1) == 0
    
    def test_geometric_sequence(self):
        """Test geometric sequences."""
        # Powers of 2: 1, 2, 4, 8, 16
        nums = [1, 2, 4, 8, 16]
        assert search_insert(nums, 4) == 2
        assert search_insert(nums, 3) == 2
        assert search_insert(nums, 32) == 5
        assert search_insert(nums, 0) == 0
    
    def test_fibonacci_sequence(self):
        """Test Fibonacci sequences."""
        # Fibonacci: 1, 1, 2, 3, 5, 8, 13 (but problem states distinct values)
        # Modified: 1, 2, 3, 5, 8, 13
        nums = [1, 2, 3, 5, 8, 13]
        assert search_insert(nums, 5) == 3
        assert search_insert(nums, 4) == 3
        assert search_insert(nums, 20) == 6
        assert search_insert(nums, 0) == 0
    
    def test_sparse_sequence(self):
        """Test sparse sequences with large gaps."""
        nums = [1, 100, 1000, 10000]
        assert search_insert(nums, 100) == 1
        assert search_insert(nums, 50) == 1
        assert search_insert(nums, 500) == 2
        assert search_insert(nums, 5000) == 3
        assert search_insert(nums, 20000) == 4


class TestSearchInsertPositionAlgorithmCorrectness:
    """Test class for algorithm correctness validation."""
    
    def test_binary_search_invariant(self):
        """Test that binary search invariant is maintained."""
        nums = [1, 3, 5, 7, 9, 11, 13, 15]
        
        # Test that the returned position maintains sorted order
        for target in range(0, 17):
            pos = search_insert(nums, target)
            
            # Create new array with target inserted
            new_nums = nums[:pos] + [target] + nums[pos:]
            
            # Verify new array is still sorted
            assert all(new_nums[i] <= new_nums[i+1] for i in range(len(new_nums)-1))
    
    def test_insertion_position_correctness(self):
        """Test that insertion positions are correct."""
        nums = [2, 4, 6, 8, 10]
        
        test_cases = [
            (1, 0),   # Before all
            (2, 0),   # First element
            (3, 1),   # Between first and second
            (4, 1),   # Second element
            (5, 2),   # Between second and third
            (6, 2),   # Third element
            (7, 3),   # Between third and fourth
            (8, 3),   # Fourth element
            (9, 4),   # Between fourth and fifth
            (10, 4),  # Fifth element
            (11, 5),  # After all
        ]
        
        for target, expected_pos in test_cases:
            actual_pos = search_insert(nums, target)
            assert actual_pos == expected_pos, f"Failed for target {target}: expected {expected_pos}, got {actual_pos}"
    
    def test_comparison_with_naive_implementation(self):
        """Compare results with a naive linear search implementation."""
        def naive_search_insert(nums, target):
            for i, num in enumerate(nums):
                if num >= target:
                    return i
            return len(nums)
        
        test_arrays = [
            [1, 3, 5, 6],
            [1],
            [1, 2],
            [2, 4, 6, 8, 10],
            [-5, -3, -1, 0, 1, 3, 5],
        ]
        
        test_targets = [-10, 0, 1, 2, 3, 4, 5, 6, 7, 10]
        
        for nums in test_arrays:
            for target in test_targets:
                binary_result = search_insert(nums, target)
                naive_result = naive_search_insert(nums, target)
                assert binary_result == naive_result, f"Mismatch for {nums}, target {target}"


class TestSearchInsertPositionBoundaryAnalysis:
    """Test class for detailed boundary analysis."""
    
    def test_left_boundary_updates(self):
        """Test scenarios where left boundary is updated."""
        # Test cases where nums[mid] < target, so left = mid + 1
        nums = [1, 3, 5, 7, 9]
        
        # These should update left boundary during search
        assert search_insert(nums, 6) == 3   # Between 5 and 7
        assert search_insert(nums, 8) == 4   # Between 7 and 9
        assert search_insert(nums, 10) == 5  # After 9
    
    def test_right_boundary_updates(self):
        """Test scenarios where right boundary is updated."""
        # Test cases where nums[mid] > target, so right = mid - 1
        nums = [1, 3, 5, 7, 9]
        
        # These should update right boundary during search
        assert search_insert(nums, 0) == 0   # Before 1
        assert search_insert(nums, 2) == 1   # Between 1 and 3
        assert search_insert(nums, 4) == 2   # Between 3 and 5
    
    def test_exact_match_termination(self):
        """Test that exact matches terminate immediately."""
        nums = [1, 3, 5, 7, 9, 11, 13, 15]
        
        # All these should find exact matches
        for i, target in enumerate(nums):
            assert search_insert(nums, target) == i
    
    def test_convergence_behavior(self):
        """Test convergence behavior when target is not found."""
        nums = [2, 4, 6, 8]
        
        # Test odd numbers (not in array) - should converge correctly
        assert search_insert(nums, 1) == 0  # left=0, right=-1, return left=0
        assert search_insert(nums, 3) == 1  # Should converge to position 1
        assert search_insert(nums, 5) == 2  # Should converge to position 2
        assert search_insert(nums, 7) == 3  # Should converge to position 3
        assert search_insert(nums, 9) == 4  # Should converge to position 4


# Parametrized tests for systematic coverage
class TestSearchInsertPositionParametrized:
    """Parametrized tests for systematic coverage."""
    
    @pytest.mark.parametrize("nums,target,expected", [
        # LeetCode examples
        ([1, 3, 5, 6], 5, 2),
        ([1, 3, 5, 6], 2, 1),
        ([1, 3, 5, 6], 7, 4),
        
        # Single element cases
        ([1], 1, 0),
        ([1], 0, 0),
        ([1], 2, 1),
        
        # Two element cases
        ([1, 3], 1, 0),
        ([1, 3], 2, 1),
        ([1, 3], 3, 1),
        ([1, 3], 0, 0),
        ([1, 3], 4, 2),
        
        # Edge cases
        ([-1, 0, 1], -2, 0),
        ([-1, 0, 1], 2, 3),
        ([0], 0, 0),
        
        # Larger arrays
        ([1, 2, 3, 4, 5], 3, 2),
        ([1, 2, 3, 4, 5], 0, 0),
        ([1, 2, 3, 4, 5], 6, 5),
    ])
    def test_known_cases(self, nums, target, expected):
        """Test various known cases systematically."""
        assert search_insert(nums, target) == expected
    
    @pytest.mark.parametrize("size", [1, 2, 3, 5, 10, 50, 100])
    def test_various_array_sizes(self, size):
        """Test arrays of various sizes."""
        nums = list(range(size))  # [0, 1, 2, ..., size-1]
        
        # Test finding existing elements
        for i in range(size):
            assert search_insert(nums, i) == i
        
        # Test inserting before first element
        assert search_insert(nums, -1) == 0
        
        # Test inserting after last element
        assert search_insert(nums, size) == size
        
        # Test inserting in middle (if size > 1)
        if size > 1:
            mid_target = size // 2
            if mid_target not in nums:
                mid_target += 0.5  # Use float to ensure it's between elements
            pos = search_insert(nums, mid_target)
            assert 0 <= pos <= size
    
    @pytest.mark.parametrize("gap", [1, 2, 5, 10, 100])
    def test_various_gaps_between_elements(self, gap):
        """Test arrays with various gaps between elements."""
        nums = [i * gap for i in range(5)]  # [0, gap, 2*gap, 3*gap, 4*gap]
        
        # Test finding existing elements
        for i, val in enumerate(nums):
            assert search_insert(nums, val) == i
        
        # Test inserting between elements
        for i in range(len(nums) - 1):
            between_val = nums[i] + gap // 2
            if between_val not in nums:
                pos = search_insert(nums, between_val)
                assert pos == i + 1


if __name__ == "__main__":
    # Run the tests
    pytest.main([__file__, "-v"])
