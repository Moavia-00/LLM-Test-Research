"""
Comprehensive pytest unit tests for move zeroes implementations.
Tests four different approaches: basic, optimal, stable, and two-pass.

Problem: Given an integer array nums, move all 0's to the end of it while maintaining 
the relative order of the non-zero elements. Must be done in-place.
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


class TestMoveZeroesBasic:
    """Test the basic move_zeroes implementation."""
    
    def test_example_1(self):
        """Test first example from problem description."""
        nums = [0, 1, 0, 3, 12]
        move_zeroes(nums)
        assert nums == [1, 3, 12, 0, 0]
    
    def test_example_2(self):
        """Test second example from problem description."""
        nums = [0]
        move_zeroes(nums)
        assert nums == [0]
    
    def test_single_element_non_zero(self):
        """Test single element array with non-zero value."""
        nums = [5]
        move_zeroes(nums)
        assert nums == [5]
    
    def test_no_zeros(self):
        """Test array with no zeros."""
        nums = [1, 2, 3, 4, 5]
        original = nums.copy()
        move_zeroes(nums)
        assert nums == original
    
    def test_all_zeros(self):
        """Test array with all zeros."""
        nums = [0, 0, 0, 0]
        move_zeroes(nums)
        assert nums == [0, 0, 0, 0]
    
    def test_zeros_at_beginning(self):
        """Test array with zeros at beginning."""
        nums = [0, 0, 1, 2, 3]
        move_zeroes(nums)
        assert nums == [1, 2, 3, 0, 0]
    
    def test_zeros_at_end(self):
        """Test array with zeros at end."""
        nums = [1, 2, 3, 0, 0]
        move_zeroes(nums)
        assert nums == [1, 2, 3, 0, 0]
    
    def test_zeros_scattered(self):
        """Test array with zeros scattered throughout."""
        nums = [1, 0, 2, 0, 3, 0, 4]
        move_zeroes(nums)
        assert nums == [1, 2, 3, 4, 0, 0, 0]
    
    def test_alternating_zeros_and_nonzeros(self):
        """Test array with alternating zeros and non-zeros."""
        nums = [0, 1, 0, 2, 0, 3]
        move_zeroes(nums)
        assert nums == [1, 2, 3, 0, 0, 0]
    
    def test_negative_numbers(self):
        """Test array with negative numbers."""
        nums = [-1, 0, -2, 0, -3]
        move_zeroes(nums)
        assert nums == [-1, -2, -3, 0, 0]
    
    def test_empty_array(self):
        """Test with empty array."""
        nums = []
        move_zeroes(nums)
        assert nums == []
    
    def test_large_numbers(self):
        """Test with large numbers within constraints."""
        nums = [2147483647, 0, -2147483648, 0, 1000000]
        move_zeroes(nums)
        assert nums == [2147483647, -2147483648, 1000000, 0, 0]


class TestMoveZeroesOptimal:
    """Test the optimal move_zeroes implementation."""
    
    def test_example_1(self):
        """Test first example from problem description."""
        nums = [0, 1, 0, 3, 12]
        move_zeroes_optimal(nums)
        assert nums == [1, 3, 12, 0, 0]
    
    def test_example_2(self):
        """Test second example from problem description."""
        nums = [0]
        move_zeroes_optimal(nums)
        assert nums == [0]
    
    def test_no_swaps_needed(self):
        """Test case where no swaps are needed."""
        nums = [1, 2, 3, 0, 0]
        move_zeroes_optimal(nums)
        assert nums == [1, 2, 3, 0, 0]
    
    def test_all_swaps_needed(self):
        """Test case where all elements need swapping."""
        nums = [0, 0, 0, 1, 2]
        move_zeroes_optimal(nums)
        assert nums == [1, 2, 0, 0, 0]
    
    def test_single_zero_at_start(self):
        """Test single zero at beginning."""
        nums = [0, 1, 2, 3]
        move_zeroes_optimal(nums)
        assert nums == [1, 2, 3, 0]
    
    def test_single_zero_in_middle(self):
        """Test single zero in middle."""
        nums = [1, 2, 0, 3, 4]
        move_zeroes_optimal(nums)
        assert nums == [1, 2, 3, 4, 0]
    
    def test_multiple_zeros_consecutive(self):
        """Test multiple consecutive zeros."""
        nums = [1, 0, 0, 0, 2, 3]
        move_zeroes_optimal(nums)
        assert nums == [1, 2, 3, 0, 0, 0]
    
    def test_empty_array(self):
        """Test with empty array."""
        nums = []
        move_zeroes_optimal(nums)
        assert nums == []
    
    def test_mixed_positive_negative(self):
        """Test with mixed positive and negative numbers."""
        nums = [-3, 0, 1, 0, -2, 4, 0]
        move_zeroes_optimal(nums)
        assert nums == [-3, 1, -2, 4, 0, 0, 0]


class TestMoveZeroesStable:
    """Test the stable move_zeroes implementation."""
    
    def test_example_1(self):
        """Test first example from problem description."""
        nums = [0, 1, 0, 3, 12]
        move_zeroes_stable(nums)
        assert nums == [1, 3, 12, 0, 0]
    
    def test_example_2(self):
        """Test second example from problem description."""
        nums = [0]
        move_zeroes_stable(nums)
        assert nums == [0]
    
    def test_order_preservation(self):
        """Test that relative order of non-zero elements is preserved."""
        nums = [1, 0, 2, 0, 3, 0, 4, 0, 5]
        move_zeroes_stable(nums)
        assert nums == [1, 2, 3, 4, 5, 0, 0, 0, 0]
    
    def test_duplicate_non_zeros(self):
        """Test with duplicate non-zero values."""
        nums = [1, 0, 1, 0, 2, 0, 2]
        move_zeroes_stable(nums)
        assert nums == [1, 1, 2, 2, 0, 0, 0]
    
    def test_all_same_non_zero(self):
        """Test with all same non-zero values."""
        nums = [5, 0, 5, 0, 5, 0]
        move_zeroes_stable(nums)
        assert nums == [5, 5, 5, 0, 0, 0]
    
    def test_complex_order_preservation(self):
        """Test complex case for order preservation."""
        nums = [3, 0, 1, 0, 4, 0, 1, 0, 5, 0, 9]
        move_zeroes_stable(nums)
        assert nums == [3, 1, 4, 1, 5, 9, 0, 0, 0, 0, 0]
    
    def test_empty_array(self):
        """Test with empty array."""
        nums = []
        move_zeroes_stable(nums)
        assert nums == []


class TestMoveZeroesTwoPass:
    """Test the two-pass move_zeroes implementation."""
    
    def test_example_1(self):
        """Test first example from problem description."""
        nums = [0, 1, 0, 3, 12]
        move_zeroes_two_pass(nums)
        assert nums == [1, 3, 12, 0, 0]
    
    def test_example_2(self):
        """Test second example from problem description."""
        nums = [0]
        move_zeroes_two_pass(nums)
        assert nums == [0]
    
    def test_first_pass_collection(self):
        """Test that first pass correctly collects non-zeros."""
        nums = [1, 0, 2, 0, 3, 4, 0, 5]
        move_zeroes_two_pass(nums)
        assert nums == [1, 2, 3, 4, 5, 0, 0, 0]
    
    def test_zero_count_accuracy(self):
        """Test that zero count is accurate."""
        nums = [0, 0, 0, 1, 0, 2, 0]  # 5 zeros, 2 non-zeros
        move_zeroes_two_pass(nums)
        assert nums == [1, 2, 0, 0, 0, 0, 0]
        assert nums.count(0) == 5
        assert nums.count(1) == 1
        assert nums.count(2) == 1
    
    def test_reconstruction_correctness(self):
        """Test that array reconstruction is correct."""
        nums = [10, 0, 20, 0, 30, 0, 40]
        move_zeroes_two_pass(nums)
        assert nums == [10, 20, 30, 40, 0, 0, 0]
    
    def test_empty_array(self):
        """Test with empty array."""
        nums = []
        move_zeroes_two_pass(nums)
        assert nums == []


class TestImplementationConsistency:
    """Test that all implementations produce consistent results."""
    
    def get_all_implementations(self) -> List[Callable[[List[int]], None]]:
        """Get all implementation functions."""
        return [
            move_zeroes,
            move_zeroes_optimal,
            move_zeroes_stable,
            move_zeroes_two_pass
        ]
    
    def test_consistency_example_1(self):
        """Test all implementations agree on example 1."""
        original = [0, 1, 0, 3, 12]
        expected = [1, 3, 12, 0, 0]
        
        implementations = self.get_all_implementations()
        
        for impl in implementations:
            nums = original.copy()
            impl(nums)
            assert nums == expected, f"Implementation {impl.__name__} failed"
    
    def test_consistency_example_2(self):
        """Test all implementations agree on example 2."""
        original = [0]
        expected = [0]
        
        implementations = self.get_all_implementations()
        
        for impl in implementations:
            nums = original.copy()
            impl(nums)
            assert nums == expected, f"Implementation {impl.__name__} failed"
    
    def test_consistency_no_zeros(self):
        """Test all implementations agree when no zeros present."""
        original = [1, 2, 3, 4, 5]
        expected = [1, 2, 3, 4, 5]
        
        implementations = self.get_all_implementations()
        
        for impl in implementations:
            nums = original.copy()
            impl(nums)
            assert nums == expected, f"Implementation {impl.__name__} failed"
    
    def test_consistency_all_zeros(self):
        """Test all implementations agree when all zeros."""
        original = [0, 0, 0, 0, 0]
        expected = [0, 0, 0, 0, 0]
        
        implementations = self.get_all_implementations()
        
        for impl in implementations:
            nums = original.copy()
            impl(nums)
            assert nums == expected, f"Implementation {impl.__name__} failed"
    
    def test_consistency_complex_case(self):
        """Test all implementations agree on complex case."""
        original = [1, 0, 2, 0, 0, 3, 0, 4, 5, 0]
        expected = [1, 2, 3, 4, 5, 0, 0, 0, 0, 0]
        
        implementations = self.get_all_implementations()
        
        for impl in implementations:
            nums = original.copy()
            impl(nums)
            assert nums == expected, f"Implementation {impl.__name__} failed"
    
    def test_consistency_empty_array(self):
        """Test all implementations agree on empty array."""
        original = []
        expected = []
        
        implementations = self.get_all_implementations()
        
        for impl in implementations:
            nums = original.copy()
            impl(nums)
            assert nums == expected, f"Implementation {impl.__name__} failed"
    
    def test_consistency_single_elements(self):
        """Test all implementations agree on single element cases."""
        test_cases = [
            ([0], [0]),
            ([5], [5]),
            ([-1], [-1])
        ]
        
        implementations = self.get_all_implementations()
        
        for original, expected in test_cases:
            for impl in implementations:
                nums = original.copy()
                impl(nums)
                assert nums == expected, f"Implementation {impl.__name__} failed on {original}"


class TestEdgeCasesAndBoundaryConditions:
    """Test edge cases and boundary conditions."""
    
    def test_minimum_length_constraint(self):
        """Test minimum length constraint (length = 1)."""
        test_cases = [
            [0], [1], [-1], [2147483647], [-2147483648]
        ]
        
        for nums in test_cases:
            original = nums.copy()
            move_zeroes(nums)
            # Single element arrays should remain unchanged
            assert nums == original
    
    def test_maximum_value_constraints(self):
        """Test with maximum allowed values."""
        nums = [2147483647, 0, -2147483648, 0, 1]
        move_zeroes(nums)
        assert nums == [2147483647, -2147483648, 1, 0, 0]
    
    def test_boundary_array_sizes(self):
        """Test with various array sizes near boundaries."""
        # Small sizes
        for size in [1, 2, 3, 5]:
            nums = [0] * (size // 2) + [1] * (size - size // 2)
            expected_ones = size - size // 2
            expected_zeros = size // 2
            
            move_zeroes(nums)
            
            # Check that we have correct count of ones and zeros
            assert nums.count(1) == expected_ones
            assert nums.count(0) == expected_zeros
            # Check that all ones come before all zeros
            first_zero_index = nums.index(0) if 0 in nums else len(nums)
            assert all(x == 1 for x in nums[:first_zero_index])
            assert all(x == 0 for x in nums[first_zero_index:])
    
    def test_all_elements_same_non_zero(self):
        """Test with all elements being the same non-zero value."""
        nums = [42] * 10
        original = nums.copy()
        move_zeroes(nums)
        assert nums == original
    
    def test_pattern_analysis(self):
        """Test specific patterns for correctness."""
        # Pattern 1: Alternating
        nums1 = [1, 0, 2, 0, 3, 0]
        move_zeroes(nums1)
        assert nums1 == [1, 2, 3, 0, 0, 0]
        
        # Pattern 2: Zeros first
        nums2 = [0, 0, 0, 1, 2, 3]
        move_zeroes(nums2)
        assert nums2 == [1, 2, 3, 0, 0, 0]
        
        # Pattern 3: Zeros last
        nums3 = [1, 2, 3, 0, 0, 0]
        move_zeroes(nums3)
        assert nums3 == [1, 2, 3, 0, 0, 0]


class TestInPlaceModification:
    """Test that modifications are done in-place."""
    
    def test_array_id_unchanged(self):
        """Test that the array object ID remains the same."""
        nums = [0, 1, 0, 2, 3]
        original_id = id(nums)
        
        move_zeroes(nums)
        
        assert id(nums) == original_id
        assert nums == [1, 2, 3, 0, 0]
    
    def test_list_reference_unchanged(self):
        """Test that list references remain valid."""
        nums = [0, 1, 0, 2, 3]
        nums_ref = nums
        
        move_zeroes(nums)
        
        assert nums is nums_ref
        assert nums == [1, 2, 3, 0, 0]
        assert nums_ref == [1, 2, 3, 0, 0]
    
    def test_nested_reference_modification(self):
        """Test modification affects all references."""
        original = [1, 0, 2, 0, 3]
        container = {'nums': original}
        
        move_zeroes(original)
        
        assert container['nums'] == [1, 2, 3, 0, 0]
        assert original == [1, 2, 3, 0, 0]


class TestPerformanceAndScalability:
    """Test performance characteristics and scalability."""
    
    def create_test_array(self, size: int, zero_ratio: float) -> List[int]:
        """Create test array with specified size and zero ratio."""
        zero_count = int(size * zero_ratio)
        non_zero_count = size - zero_count
        
        # Create array with pattern for predictable behavior
        nums = []
        for i in range(size):
            if i % int(1/zero_ratio) == 0 and len([x for x in nums if x == 0]) < zero_count:
                nums.append(0)
            else:
                nums.append(i + 1)
        
        # Ensure exact zero count
        while nums.count(0) < zero_count:
            for i in range(len(nums)):
                if nums[i] != 0 and nums.count(0) < zero_count:
                    nums[i] = 0
                    break
        
        return nums
    
    def benchmark_implementation(self, impl: Callable[[List[int]], None], 
                                nums: List[int]) -> float:
        """Benchmark an implementation and return execution time."""
        nums_copy = nums.copy()
        start_time = time.time()
        impl(nums_copy)
        end_time = time.time()
        return end_time - start_time
    
    def test_small_array_performance(self):
        """Test performance with small arrays."""
        nums = self.create_test_array(100, 0.3)  # 30% zeros
        
        implementations = [
            ('basic', move_zeroes),
            ('optimal', move_zeroes_optimal),
            ('stable', move_zeroes_stable),
            ('two_pass', move_zeroes_two_pass)
        ]
        
        for name, impl in implementations:
            exec_time = self.benchmark_implementation(impl, nums)
            assert exec_time < 0.01, f"{name} took too long: {exec_time}"
    
    def test_medium_array_performance(self):
        """Test performance with medium-sized arrays."""
        nums = self.create_test_array(1000, 0.5)  # 50% zeros
        
        implementations = [
            ('basic', move_zeroes),
            ('optimal', move_zeroes_optimal),
            ('stable', move_zeroes_stable),
            ('two_pass', move_zeroes_two_pass)
        ]
        
        for name, impl in implementations:
            exec_time = self.benchmark_implementation(impl, nums)
            assert exec_time < 0.1, f"{name} took too long: {exec_time}"
    
    def test_large_array_performance(self):
        """Test performance with large arrays."""
        nums = self.create_test_array(5000, 0.4)  # 40% zeros
        
        implementations = [
            ('basic', move_zeroes),
            ('optimal', move_zeroes_optimal),
            ('stable', move_zeroes_stable),
            ('two_pass', move_zeroes_two_pass)
        ]
        
        for name, impl in implementations:
            exec_time = self.benchmark_implementation(impl, nums)
            assert exec_time < 1.0, f"{name} took too long: {exec_time}"
    
    @pytest.mark.parametrize("zero_ratio", [0.1, 0.3, 0.5, 0.7, 0.9])
    def test_performance_across_zero_ratios(self, zero_ratio):
        """Test performance with different zero ratios."""
        nums = self.create_test_array(500, zero_ratio)
        
        # Test that all implementations complete within reasonable time
        implementations = [move_zeroes, move_zeroes_optimal, move_zeroes_stable, move_zeroes_two_pass]
        
        for impl in implementations:
            exec_time = self.benchmark_implementation(impl, nums)
            assert exec_time < 0.5, f"Implementation {impl.__name__} with {zero_ratio} zero ratio took {exec_time}"


class TestErrorHandlingAndRobustness:
    """Test error handling and robustness."""
    
    def test_empty_list_handling(self):
        """Test all implementations handle empty list gracefully."""
        nums = []
        
        implementations = [move_zeroes, move_zeroes_optimal, move_zeroes_stable, move_zeroes_two_pass]
        
        for impl in implementations:
            impl(nums)
            assert nums == [], f"Implementation {impl.__name__} failed on empty list"
    
    def test_list_modification_detection(self):
        """Test that list is actually modified in-place."""
        original = [0, 1, 0, 2, 0, 3]
        
        # Test each implementation
        implementations = [
            (move_zeroes, "basic"),
            (move_zeroes_optimal, "optimal"),
            (move_zeroes_stable, "stable"),
            (move_zeroes_two_pass, "two_pass")
        ]
        
        for impl, name in implementations:
            nums = original.copy()
            original_values = nums.copy()
            
            impl(nums)
            
            # Array should be modified
            assert nums != original_values, f"{name} didn't modify array"
            assert nums == [1, 2, 3, 0, 0, 0], f"{name} produced wrong result"
    
    def test_element_count_preservation(self):
        """Test that element counts are preserved."""
        original = [1, 0, 2, 0, 3, 0, 1, 2]
        
        implementations = [move_zeroes, move_zeroes_optimal, move_zeroes_stable, move_zeroes_two_pass]
        
        for impl in implementations:
            nums = original.copy()
            original_counts = {i: original.count(i) for i in set(original)}
            
            impl(nums)
            
            modified_counts = {i: nums.count(i) for i in set(nums)}
            assert original_counts == modified_counts, f"{impl.__name__} changed element counts"
    
    def test_no_new_elements_introduced(self):
        """Test that no new elements are introduced."""
        original = [5, 0, -3, 0, 7, 0, 2]
        original_set = set(original)
        
        implementations = [move_zeroes, move_zeroes_optimal, move_zeroes_stable, move_zeroes_two_pass]
        
        for impl in implementations:
            nums = original.copy()
            impl(nums)
            
            modified_set = set(nums)
            assert modified_set == original_set, f"{impl.__name__} introduced new elements"
    
    def test_relative_order_preservation(self):
        """Test that relative order of non-zero elements is preserved."""
        original = [3, 0, 1, 0, 4, 0, 1, 0, 5, 0, 9, 0, 2]
        non_zero_order = [x for x in original if x != 0]
        
        implementations = [move_zeroes, move_zeroes_optimal, move_zeroes_stable, move_zeroes_two_pass]
        
        for impl in implementations:
            nums = original.copy()
            impl(nums)
            
            result_non_zero_order = [x for x in nums if x != 0]
            assert result_non_zero_order == non_zero_order, f"{impl.__name__} changed non-zero order"


class TestSpecialCases:
    """Test special cases and patterns."""
    
    def test_fibonacci_pattern(self):
        """Test with Fibonacci-like pattern."""
        nums = [1, 0, 1, 0, 2, 0, 3, 0, 5, 0, 8]
        move_zeroes(nums)
        assert nums == [1, 1, 2, 3, 5, 8, 0, 0, 0, 0, 0]
    
    def test_powers_of_two(self):
        """Test with powers of 2."""
        nums = [1, 0, 2, 0, 4, 0, 8, 0, 16]
        move_zeroes(nums)
        assert nums == [1, 2, 4, 8, 16, 0, 0, 0, 0]
    
    def test_negative_positive_pattern(self):
        """Test with alternating negative and positive."""
        nums = [-1, 0, 1, 0, -2, 0, 2, 0, -3, 3]
        move_zeroes(nums)
        assert nums == [-1, 1, -2, 2, -3, 3, 0, 0, 0, 0]
    
    def test_large_range_values(self):
        """Test with values across the full allowed range."""
        nums = [2147483647, 0, -2147483648, 0, 1000000, 0, -1000000]
        move_zeroes(nums)
        assert nums == [2147483647, -2147483648, 1000000, -1000000, 0, 0, 0]
    
    def test_duplicates_preservation(self):
        """Test that duplicate values are preserved."""
        nums = [1, 0, 1, 0, 1, 0, 2, 2, 0, 2]
        move_zeroes(nums)
        assert nums == [1, 1, 1, 2, 2, 2, 0, 0, 0, 0]
        assert nums.count(1) == 3
        assert nums.count(2) == 3
        assert nums.count(0) == 4


if __name__ == "__main__":
    pytest.main([__file__, "-v"])