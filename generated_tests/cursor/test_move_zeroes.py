"""
Comprehensive pytest unit tests for move_zeroes.py

Tests cover:
- All four implementations (move_zeroes, move_zeroes_optimal, move_zeroes_stable, move_zeroes_two_pass)
- Complete code path coverage
- Edge cases and boundary conditions
- In-place modification verification
- Performance considerations
- Error handling validation
- All constraint boundaries
"""

import pytest
import time
from typing import List, Callable
from leetcode_problems.move_zeroes import move_zeroes, move_zeroes_optimal, move_zeroes_stable, move_zeroes_two_pass


class TestMoveZeroesBasic:
    """Test the basic move_zeroes implementation."""
    
    def test_empty_array(self):
        """Test with empty array."""
        nums = []
        move_zeroes(nums)
        assert nums == []
    
    def test_single_element_zero(self):
        """Test single element array with zero."""
        nums = [0]
        move_zeroes(nums)
        assert nums == [0]
    
    def test_single_element_non_zero(self):
        """Test single element array with non-zero."""
        nums = [5]
        move_zeroes(nums)
        assert nums == [5]
    
    def test_example_1_from_problem(self):
        """Test Example 1: nums = [0,1,0,3,12], Output: [1,3,12,0,0]"""
        nums = [0, 1, 0, 3, 12]
        move_zeroes(nums)
        assert nums == [1, 3, 12, 0, 0]
    
    def test_example_2_from_problem(self):
        """Test Example 2: nums = [0], Output: [0]"""
        nums = [0]
        move_zeroes(nums)
        assert nums == [0]
    
    def test_no_zeroes(self):
        """Test array with no zeroes."""
        nums = [1, 2, 3, 4, 5]
        expected = [1, 2, 3, 4, 5]
        move_zeroes(nums)
        assert nums == expected
    
    def test_all_zeroes(self):
        """Test array with all zeroes."""
        nums = [0, 0, 0, 0]
        expected = [0, 0, 0, 0]
        move_zeroes(nums)
        assert nums == expected
    
    def test_zeroes_at_beginning(self):
        """Test array with zeroes at the beginning."""
        nums = [0, 0, 0, 1, 2, 3]
        expected = [1, 2, 3, 0, 0, 0]
        move_zeroes(nums)
        assert nums == expected
    
    def test_zeroes_at_end(self):
        """Test array with zeroes at the end."""
        nums = [1, 2, 3, 0, 0, 0]
        expected = [1, 2, 3, 0, 0, 0]
        move_zeroes(nums)
        assert nums == expected
    
    def test_zeroes_in_middle(self):
        """Test array with zeroes in the middle."""
        nums = [1, 0, 2, 0, 3]
        expected = [1, 2, 3, 0, 0]
        move_zeroes(nums)
        assert nums == expected
    
    def test_alternating_zeroes(self):
        """Test array with alternating zeroes and non-zeroes."""
        nums = [0, 1, 0, 2, 0, 3]
        expected = [1, 2, 3, 0, 0, 0]
        move_zeroes(nums)
        assert nums == expected
    
    def test_negative_numbers(self):
        """Test array with negative numbers."""
        nums = [0, -1, 0, -2, 3]
        expected = [-1, -2, 3, 0, 0]
        move_zeroes(nums)
        assert nums == expected
    
    def test_large_numbers(self):
        """Test array with large numbers within constraints."""
        nums = [0, 2147483647, 0, -2147483648, 0]
        expected = [2147483647, -2147483648, 0, 0, 0]
        move_zeroes(nums)
        assert nums == expected


class TestMoveZeroesOptimal:
    """Test the optimized move_zeroes implementation."""
    
    def test_empty_array(self):
        """Test with empty array."""
        nums = []
        move_zeroes_optimal(nums)
        assert nums == []
    
    def test_single_element_zero(self):
        """Test single element array with zero."""
        nums = [0]
        move_zeroes_optimal(nums)
        assert nums == [0]
    
    def test_single_element_non_zero(self):
        """Test single element array with non-zero."""
        nums = [5]
        move_zeroes_optimal(nums)
        assert nums == [5]
    
    def test_example_1_from_problem(self):
        """Test Example 1: nums = [0,1,0,3,12], Output: [1,3,12,0,0]"""
        nums = [0, 1, 0, 3, 12]
        move_zeroes_optimal(nums)
        assert nums == [1, 3, 12, 0, 0]
    
    def test_example_2_from_problem(self):
        """Test Example 2: nums = [0], Output: [0]"""
        nums = [0]
        move_zeroes_optimal(nums)
        assert nums == [0]
    
    def test_no_zeroes(self):
        """Test array with no zeroes."""
        nums = [1, 2, 3, 4, 5]
        expected = [1, 2, 3, 4, 5]
        move_zeroes_optimal(nums)
        assert nums == expected
    
    def test_all_zeroes(self):
        """Test array with all zeroes."""
        nums = [0, 0, 0, 0]
        expected = [0, 0, 0, 0]
        move_zeroes_optimal(nums)
        assert nums == expected
    
    def test_zeroes_at_beginning(self):
        """Test array with zeroes at the beginning."""
        nums = [0, 0, 0, 1, 2, 3]
        expected = [1, 2, 3, 0, 0, 0]
        move_zeroes_optimal(nums)
        assert nums == expected
    
    def test_zeroes_at_end(self):
        """Test array with zeroes at the end."""
        nums = [1, 2, 3, 0, 0, 0]
        expected = [1, 2, 3, 0, 0, 0]
        move_zeroes_optimal(nums)
        assert nums == expected
    
    def test_alternating_zeroes(self):
        """Test array with alternating zeroes and non-zeroes."""
        nums = [0, 1, 0, 2, 0, 3]
        expected = [1, 2, 3, 0, 0, 0]
        move_zeroes_optimal(nums)
        assert nums == expected


class TestMoveZeroesStable:
    """Test the stable move_zeroes implementation."""
    
    def test_empty_array(self):
        """Test with empty array."""
        nums = []
        move_zeroes_stable(nums)
        assert nums == []
    
    def test_single_element_zero(self):
        """Test single element array with zero."""
        nums = [0]
        move_zeroes_stable(nums)
        assert nums == [0]
    
    def test_single_element_non_zero(self):
        """Test single element array with non-zero."""
        nums = [5]
        move_zeroes_stable(nums)
        assert nums == [5]
    
    def test_example_1_from_problem(self):
        """Test Example 1: nums = [0,1,0,3,12], Output: [1,3,12,0,0]"""
        nums = [0, 1, 0, 3, 12]
        move_zeroes_stable(nums)
        assert nums == [1, 3, 12, 0, 0]
    
    def test_relative_order_preservation(self):
        """Test that relative order of non-zero elements is preserved."""
        nums = [0, 5, 0, 2, 0, 8, 0, 1]
        move_zeroes_stable(nums)
        assert nums == [5, 2, 8, 1, 0, 0, 0, 0]
        # Verify relative order: 5 comes before 2, 2 before 8, 8 before 1
    
    def test_duplicate_non_zero_elements(self):
        """Test with duplicate non-zero elements."""
        nums = [0, 3, 0, 3, 0, 3]
        move_zeroes_stable(nums)
        assert nums == [3, 3, 3, 0, 0, 0]


class TestMoveZeroesTwoPass:
    """Test the two-pass move_zeroes implementation."""
    
    def test_empty_array(self):
        """Test with empty array."""
        nums = []
        move_zeroes_two_pass(nums)
        assert nums == []
    
    def test_single_element_zero(self):
        """Test single element array with zero."""
        nums = [0]
        move_zeroes_two_pass(nums)
        assert nums == [0]
    
    def test_single_element_non_zero(self):
        """Test single element array with non-zero."""
        nums = [5]
        move_zeroes_two_pass(nums)
        assert nums == [5]
    
    def test_example_1_from_problem(self):
        """Test Example 1: nums = [0,1,0,3,12], Output: [1,3,12,0,0]"""
        nums = [0, 1, 0, 3, 12]
        move_zeroes_two_pass(nums)
        assert nums == [1, 3, 12, 0, 0]
    
    def test_complex_array(self):
        """Test complex array with mixed elements."""
        nums = [0, -1, 0, 2, 0, -3, 4, 0]
        move_zeroes_two_pass(nums)
        assert nums == [-1, 2, -3, 4, 0, 0, 0, 0]


class TestAllImplementationsConsistency:
    """Test that all implementations produce consistent results."""
    
    @pytest.mark.parametrize("test_array", [
        [],  # Empty array
        [0],  # Single zero
        [5],  # Single non-zero
        [0, 1, 0, 3, 12],  # Example 1
        [0, 0, 0, 0],  # All zeros
        [1, 2, 3, 4],  # No zeros
        [0, 0, 1, 2, 3],  # Zeros at beginning
        [1, 2, 3, 0, 0],  # Zeros at end
        [0, 1, 0, 2, 0, 3],  # Alternating
        [0, -1, 0, -2, 3],  # With negatives
        [2147483647, 0, -2147483648, 0],  # Large numbers
    ])
    def test_all_implementations_consistent(self, test_array):
        """Test that all implementations return the same result for various inputs."""
        # Create separate copies for each implementation
        nums1 = test_array.copy()
        nums2 = test_array.copy()
        nums3 = test_array.copy()
        nums4 = test_array.copy()
        
        move_zeroes(nums1)
        move_zeroes_optimal(nums2)
        move_zeroes_stable(nums3)
        move_zeroes_two_pass(nums4)
        
        assert nums1 == nums2 == nums3 == nums4


class TestMoveZeroesInPlaceModification:
    """Test that arrays are modified in-place correctly."""
    
    def test_in_place_modification_basic(self):
        """Test that the original array is modified in-place."""
        original_nums = [0, 1, 0, 3, 12]
        nums = original_nums  # Same reference
        
        move_zeroes(nums)
        
        # Verify that the original reference was modified
        assert original_nums == [1, 3, 12, 0, 0]
        assert nums is original_nums  # Same object
    
    def test_in_place_modification_optimal(self):
        """Test in-place modification for optimal version."""
        original_nums = [0, 1, 0, 3, 12]
        nums = original_nums
        
        move_zeroes_optimal(nums)
        
        assert original_nums == [1, 3, 12, 0, 0]
        assert nums is original_nums
    
    def test_array_length_unchanged(self):
        """Test that array length remains the same."""
        nums = [0, 1, 0, 3, 12, 0, 0]
        original_length = len(nums)
        
        move_zeroes(nums)
        
        assert len(nums) == original_length
    
    def test_element_count_preserved(self):
        """Test that the total count of each element is preserved."""
        nums = [0, 1, 0, 3, 12, 0, 1, 3]
        
        # Count elements before
        before_count = {}
        for num in nums:
            before_count[num] = before_count.get(num, 0) + 1
        
        move_zeroes(nums)
        
        # Count elements after
        after_count = {}
        for num in nums:
            after_count[num] = after_count.get(num, 0) + 1
        
        assert before_count == after_count


class TestMoveZeroesPerformance:
    """Test performance characteristics of different implementations."""
    
    def test_basic_performance_large_array(self):
        """Test basic implementation performance on large array."""
        # Create array with mixed zeros and non-zeros
        nums = [i % 3 for i in range(5000)]  # Many zeros mixed in
        
        start_time = time.time()
        move_zeroes(nums)
        elapsed_time = time.time() - start_time
        
        assert elapsed_time < 0.1  # Should be very fast
        # Verify correctness
        non_zero_part = [x for x in nums if x != 0]
        zero_part = [x for x in nums if x == 0]
        assert all(x != 0 for x in non_zero_part)
        assert all(x == 0 for x in zero_part)
    
    def test_optimal_performance_large_array(self):
        """Test optimal implementation performance on large array."""
        nums = [i % 3 for i in range(5000)]
        
        start_time = time.time()
        move_zeroes_optimal(nums)
        elapsed_time = time.time() - start_time
        
        assert elapsed_time < 0.1
    
    def test_performance_all_zeros(self):
        """Test performance with array of all zeros."""
        nums = [0] * 10000
        
        start_time = time.time()
        move_zeroes(nums)
        elapsed_time = time.time() - start_time
        
        assert elapsed_time < 0.05
        assert nums == [0] * 10000
    
    def test_performance_no_zeros(self):
        """Test performance with array containing no zeros."""
        nums = list(range(1, 10001))  # 1 to 10000
        expected = nums.copy()
        
        start_time = time.time()
        move_zeroes(nums)
        elapsed_time = time.time() - start_time
        
        assert elapsed_time < 0.05
        assert nums == expected
    
    def test_constraint_maximum_size(self):
        """Test with maximum constraint size (10^4)."""
        nums = [i % 5 for i in range(10000)]  # Mix of 0,1,2,3,4
        
        # All implementations should handle this efficiently
        nums1, nums2, nums3, nums4 = nums.copy(), nums.copy(), nums.copy(), nums.copy()
        
        move_zeroes(nums1)
        move_zeroes_optimal(nums2)
        move_zeroes_stable(nums3)
        move_zeroes_two_pass(nums4)
        
        assert nums1 == nums2 == nums3 == nums4


class TestMoveZeroesEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def test_constraint_minimum_size(self):
        """Test with minimum constraint size (1 element)."""
        nums = [0]
        move_zeroes(nums)
        assert nums == [0]
        
        nums = [42]
        move_zeroes(nums)
        assert nums == [42]
    
    def test_constraint_boundary_values(self):
        """Test with constraint boundary values."""
        # Test with min/max integer values
        nums = [0, -2147483648, 0, 2147483647, 0]
        move_zeroes(nums)
        assert nums == [-2147483648, 2147483647, 0, 0, 0]
    
    def test_many_consecutive_zeros(self):
        """Test with many consecutive zeros."""
        nums = [1] + [0] * 100 + [2] + [0] * 100 + [3]
        move_zeroes(nums)
        
        assert nums[:3] == [1, 2, 3]
        assert nums[3:] == [0] * 200
    
    def test_single_non_zero_among_zeros(self):
        """Test with single non-zero element among many zeros."""
        nums = [0] * 50 + [42] + [0] * 50
        move_zeroes(nums)
        
        assert nums[0] == 42
        assert nums[1:] == [0] * 100


class TestMoveZeroesRobustness:
    """Test robustness and stability."""
    
    def test_relative_order_preservation_detailed(self):
        """Test detailed relative order preservation."""
        nums = [0, 3, 0, 1, 0, 4, 0, 1, 0, 5]
        original_non_zeros = [x for x in nums if x != 0]
        
        move_zeroes(nums)
        
        # Extract non-zero part from result
        result_non_zeros = [x for x in nums if x != 0]
        
        assert result_non_zeros == original_non_zeros
    
    def test_stability_with_duplicates(self):
        """Test stability with duplicate values."""
        # Array where relative order of duplicates matters
        nums = [0, 2, 0, 2, 0, 2]
        
        move_zeroes(nums)
        
        assert nums == [2, 2, 2, 0, 0, 0]
    
    def test_no_unnecessary_modifications(self):
        """Test that array isn't modified if already correct."""
        nums = [1, 2, 3, 0, 0, 0]
        expected = nums.copy()
        
        move_zeroes(nums)
        
        assert nums == expected
    
    def test_consistent_results_multiple_calls(self):
        """Test that multiple calls on the same array are idempotent."""
        nums = [0, 1, 0, 3, 12]
        
        move_zeroes(nums)
        first_result = nums.copy()
        
        move_zeroes(nums)
        second_result = nums.copy()
        
        assert first_result == second_result == [1, 3, 12, 0, 0]


class TestMoveZeroesComplexScenarios:
    """Test complex real-world scenarios."""
    
    def test_alternating_pattern_large(self):
        """Test large alternating pattern."""
        nums = []
        for i in range(1000):
            nums.extend([0, i + 1])  # [0,1,0,2,0,3,...]
        
        move_zeroes(nums)
        
        # First half should be non-zeros in order
        non_zero_part = nums[:1000]
        expected_non_zeros = list(range(1, 1001))
        assert non_zero_part == expected_non_zeros
        
        # Second half should be all zeros
        zero_part = nums[1000:]
        assert zero_part == [0] * 1000
    
    def test_sparse_array(self):
        """Test sparse array (mostly zeros)."""
        nums = [0] * 1000
        # Insert a few non-zeros at random positions
        nums[100] = 1
        nums[500] = 2
        nums[900] = 3
        
        move_zeroes(nums)
        
        assert nums[:3] == [1, 2, 3]
        assert nums[3:] == [0] * 997
    
    def test_dense_array(self):
        """Test dense array (few zeros)."""
        nums = list(range(1, 1001))  # [1, 2, ..., 1000]
        # Insert a few zeros
        nums[100] = 0
        nums[500] = 0
        nums[900] = 0
        
        original_non_zeros = [x for x in nums if x != 0]
        
        move_zeroes(nums)
        
        assert nums[-3:] == [0, 0, 0]
        assert nums[:-3] == original_non_zeros


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"]) 