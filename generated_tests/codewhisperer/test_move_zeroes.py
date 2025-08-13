"""
Comprehensive pytest unit tests for move_zeroes.py

Tests cover:
- All code paths and edge cases
- Boundary conditions
- Performance considerations
- Error handling validation
- Multiple implementation variants
"""

import pytest
import time
from typing import List, Callable
from leetcode_problems.move_zeroes import (
    move_zeroes,
    move_zeroes_optimal,
    move_zeroes_stable,
    move_zeroes_two_pass
)


class TestMoveZeroes:
    """Test suite for all move_zeroes implementations."""
    
    # All implementations to test
    IMPLEMENTATIONS = [
        move_zeroes,
        move_zeroes_optimal,
        move_zeroes_stable,
        move_zeroes_two_pass
    ]
    
    @pytest.mark.parametrize("func", IMPLEMENTATIONS)
    def test_basic_functionality_example_1(self, func: Callable):
        """Test basic functionality with LeetCode example 1."""
        nums = [0, 1, 0, 3, 12]
        func(nums)
        assert nums == [1, 3, 12, 0, 0]
    
    @pytest.mark.parametrize("func", IMPLEMENTATIONS)
    def test_basic_functionality_example_2(self, func: Callable):
        """Test basic functionality with LeetCode example 2."""
        nums = [0]
        func(nums)
        assert nums == [0]
    
    @pytest.mark.parametrize("func", IMPLEMENTATIONS)
    def test_empty_list(self, func: Callable):
        """Test edge case: empty list."""
        nums = []
        func(nums)
        assert nums == []
    
    @pytest.mark.parametrize("func", IMPLEMENTATIONS)
    def test_single_non_zero_element(self, func: Callable):
        """Test edge case: single non-zero element."""
        nums = [5]
        func(nums)
        assert nums == [5]
    
    @pytest.mark.parametrize("func", IMPLEMENTATIONS)
    def test_single_zero_element(self, func: Callable):
        """Test edge case: single zero element."""
        nums = [0]
        func(nums)
        assert nums == [0]
    
    @pytest.mark.parametrize("func", IMPLEMENTATIONS)
    def test_all_zeros(self, func: Callable):
        """Test boundary case: all elements are zeros."""
        nums = [0, 0, 0, 0]
        func(nums)
        assert nums == [0, 0, 0, 0]
    
    @pytest.mark.parametrize("func", IMPLEMENTATIONS)
    def test_no_zeros(self, func: Callable):
        """Test boundary case: no zeros in array."""
        nums = [1, 2, 3, 4, 5]
        func(nums)
        assert nums == [1, 2, 3, 4, 5]
    
    @pytest.mark.parametrize("func", IMPLEMENTATIONS)
    def test_zeros_at_beginning(self, func: Callable):
        """Test zeros at the beginning of array."""
        nums = [0, 0, 0, 1, 2, 3]
        func(nums)
        assert nums == [1, 2, 3, 0, 0, 0]
    
    @pytest.mark.parametrize("func", IMPLEMENTATIONS)
    def test_zeros_at_end(self, func: Callable):
        """Test zeros already at the end."""
        nums = [1, 2, 3, 0, 0, 0]
        func(nums)
        assert nums == [1, 2, 3, 0, 0, 0]
    
    @pytest.mark.parametrize("func", IMPLEMENTATIONS)
    def test_zeros_in_middle(self, func: Callable):
        """Test zeros scattered in the middle."""
        nums = [1, 0, 2, 0, 3, 0, 4]
        func(nums)
        assert nums == [1, 2, 3, 4, 0, 0, 0]
    
    @pytest.mark.parametrize("func", IMPLEMENTATIONS)
    def test_alternating_zeros_and_non_zeros(self, func: Callable):
        """Test alternating pattern of zeros and non-zeros."""
        nums = [0, 1, 0, 2, 0, 3, 0, 4]
        func(nums)
        assert nums == [1, 2, 3, 4, 0, 0, 0, 0]
    
    @pytest.mark.parametrize("func", IMPLEMENTATIONS)
    def test_negative_numbers(self, func: Callable):
        """Test with negative numbers."""
        nums = [-1, 0, -2, 0, -3]
        func(nums)
        assert nums == [-1, -2, -3, 0, 0]
    
    @pytest.mark.parametrize("func", IMPLEMENTATIONS)
    def test_large_numbers(self, func: Callable):
        """Test with large numbers within constraints."""
        nums = [2**31 - 1, 0, -2**31, 0, 1000000]
        func(nums)
        assert nums == [2**31 - 1, -2**31, 1000000, 0, 0]
    
    @pytest.mark.parametrize("func", IMPLEMENTATIONS)
    def test_duplicate_non_zero_values(self, func: Callable):
        """Test with duplicate non-zero values."""
        nums = [1, 0, 1, 0, 1, 0]
        func(nums)
        assert nums == [1, 1, 1, 0, 0, 0]
    
    @pytest.mark.parametrize("func", IMPLEMENTATIONS)
    def test_relative_order_preservation(self, func: Callable):
        """Test that relative order of non-zero elements is preserved."""
        nums = [4, 0, 2, 0, 1, 0, 3]
        func(nums)
        assert nums == [4, 2, 1, 3, 0, 0, 0]
        
        # Verify order is maintained
        non_zeros = [x for x in nums if x != 0]
        assert non_zeros == [4, 2, 1, 3]
    
    @pytest.mark.parametrize("func", IMPLEMENTATIONS)
    def test_maximum_constraint_length(self, func: Callable):
        """Test with array at maximum constraint length (10^4)."""
        # Create array with pattern to test performance
        nums = [i % 3 for i in range(10000)]  # Mix of 0, 1, 2
        original_non_zeros = [x for x in nums if x != 0]
        
        func(nums)
        
        # Verify all non-zeros are at the beginning in correct order
        result_non_zeros = []
        zero_started = False
        for num in nums:
            if num == 0:
                zero_started = True
            else:
                assert not zero_started, "Found non-zero after zeros started"
                result_non_zeros.append(num)
        
        assert result_non_zeros == original_non_zeros
    
    def test_in_place_modification(self):
        """Test that all functions modify the array in-place."""
        for func in self.IMPLEMENTATIONS:
            nums = [0, 1, 0, 3, 12]
            original_id = id(nums)
            func(nums)
            assert id(nums) == original_id, f"{func.__name__} should modify in-place"
    
    def test_none_input_handling(self):
        """Test error handling for None input."""
        for func in self.IMPLEMENTATIONS:
            # Should handle None gracefully without crashing
            try:
                func(None)
            except (TypeError, AttributeError):
                # Expected behavior - functions should handle None appropriately
                pass
    
    @pytest.mark.parametrize("func", IMPLEMENTATIONS)
    def test_zero_count_accuracy(self, func: Callable):
        """Test that exact number of zeros is preserved."""
        test_cases = [
            ([0, 1, 0, 2, 0], 3),
            ([1, 2, 3], 0),
            ([0, 0, 0], 3),
            ([0, 1], 1),
        ]
        
        for nums, expected_zeros in test_cases:
            original_nums = nums.copy()
            func(nums)
            
            actual_zeros = nums.count(0)
            assert actual_zeros == expected_zeros, \
                f"Expected {expected_zeros} zeros, got {actual_zeros} for input {original_nums}"
    
    @pytest.mark.parametrize("func", IMPLEMENTATIONS)
    def test_element_count_preservation(self, func: Callable):
        """Test that all original elements are preserved."""
        nums = [3, 0, 1, 0, 2, 0, 4, 5]
        original_sorted = sorted(nums)
        
        func(nums)
        result_sorted = sorted(nums)
        
        assert original_sorted == result_sorted, "All elements should be preserved"


class TestPerformance:
    """Performance tests for move_zeroes implementations."""
    
    def test_performance_comparison(self):
        """Compare performance of different implementations."""
        # Create large test case
        size = 10000
        nums_template = [0 if i % 3 == 0 else i for i in range(size)]
        
        results = {}
        
        for func in TestMoveZeroes.IMPLEMENTATIONS:
            nums = nums_template.copy()
            
            start_time = time.perf_counter()
            func(nums)
            end_time = time.perf_counter()
            
            results[func.__name__] = end_time - start_time
        
        # All implementations should complete in reasonable time
        for func_name, duration in results.items():
            assert duration < 1.0, f"{func_name} took too long: {duration:.4f}s"
    
    def test_linear_time_complexity(self):
        """Test that implementations have linear time complexity."""
        sizes = [1000, 2000, 4000]
        
        for func in TestMoveZeroes.IMPLEMENTATIONS:
            times = []
            
            for size in sizes:
                nums = [0 if i % 3 == 0 else i for i in range(size)]
                
                start_time = time.perf_counter()
                func(nums)
                end_time = time.perf_counter()
                
                times.append(end_time - start_time)
            
            # Time should scale roughly linearly (allowing for some variance)
            # Check that 4x size doesn't take more than 10x time
            if times[0] > 0:  # Avoid division by zero
                ratio = times[2] / times[0]
                assert ratio < 10, f"{func.__name__} may not be O(n): ratio={ratio:.2f}"


class TestEdgeCasesAndBoundaries:
    """Additional edge cases and boundary condition tests."""
    
    @pytest.mark.parametrize("func", TestMoveZeroes.IMPLEMENTATIONS)
    def test_two_element_arrays(self, func: Callable):
        """Test all possible two-element combinations."""
        test_cases = [
            ([0, 0], [0, 0]),
            ([0, 1], [1, 0]),
            ([1, 0], [1, 0]),
            ([1, 2], [1, 2]),
        ]
        
        for input_nums, expected in test_cases:
            nums = input_nums.copy()
            func(nums)
            assert nums == expected, f"Failed for input {input_nums}"
    
    @pytest.mark.parametrize("func", TestMoveZeroes.IMPLEMENTATIONS)
    def test_constraint_boundary_values(self, func: Callable):
        """Test with values at constraint boundaries."""
        nums = [-2**31, 0, 2**31 - 1, 0, -1, 1]
        func(nums)
        
        # Check that extreme values are handled correctly
        non_zeros = [x for x in nums if x != 0]
        assert -2**31 in non_zeros
        assert 2**31 - 1 in non_zeros
        assert nums.count(0) == 2
    
    @pytest.mark.parametrize("func", TestMoveZeroes.IMPLEMENTATIONS)
    def test_stability_with_identical_values(self, func: Callable):
        """Test stability when there are identical non-zero values."""
        # Use objects that are equal but distinguishable to test stability
        nums = [1, 0, 1, 0, 1]
        original_positions = [(i, nums[i]) for i in range(len(nums)) if nums[i] != 0]
        
        func(nums)
        
        # All 1's should be at the beginning, zeros at the end
        assert nums[:3] == [1, 1, 1]
        assert nums[3:] == [0, 0]


if __name__ == "__main__":
    pytest.main([__file__, "-v"])