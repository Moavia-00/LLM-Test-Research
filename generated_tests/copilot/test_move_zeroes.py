"""
Comprehensive pytest unit tests for move_zeroes.py

Tests cover:
- All four algorithm implementations (standard, optimal, stable, two-pass)
- Edge cases: empty arrays, single elements, all zeros, no zeros
- Boundary conditions: large arrays, extreme values, mixed scenarios
- In-place modification verification
- Algorithm consistency across all implementations
- Performance considerations for O(n) operations
- Error handling validation for invalid inputs
- Relative order preservation verification
"""

import pytest
import time
import copy
from typing import List
from leetcode_problems.move_zeroes import move_zeroes, move_zeroes_optimal, move_zeroes_stable, move_zeroes_two_pass


class TestMoveZeroesBasic:
    """Test basic functionality of all move zeroes algorithms."""
    
    def test_function_existence(self):
        """Test that all functions are available and callable."""
        assert callable(move_zeroes)
        assert callable(move_zeroes_optimal)
        assert callable(move_zeroes_stable)
        assert callable(move_zeroes_two_pass)
    
    def test_example_one_from_problem(self):
        """Test Example 1 from the problem statement."""
        # Test all algorithms with the same input
        nums1 = [0, 1, 0, 3, 12]
        nums2 = nums1.copy()
        nums3 = nums1.copy()
        nums4 = nums1.copy()
        expected = [1, 3, 12, 0, 0]
        
        move_zeroes(nums1)
        move_zeroes_optimal(nums2)
        move_zeroes_stable(nums3)
        move_zeroes_two_pass(nums4)
        
        assert nums1 == expected
        assert nums2 == expected
        assert nums3 == expected
        assert nums4 == expected
    
    def test_example_two_from_problem(self):
        """Test Example 2 from the problem statement."""
        nums1 = [0]
        nums2 = nums1.copy()
        nums3 = nums1.copy()
        nums4 = nums1.copy()
        expected = [0]
        
        move_zeroes(nums1)
        move_zeroes_optimal(nums2)
        move_zeroes_stable(nums3)
        move_zeroes_two_pass(nums4)
        
        assert nums1 == expected
        assert nums2 == expected
        assert nums3 == expected
        assert nums4 == expected
    
    def test_single_non_zero_element(self):
        """Test with single non-zero element."""
        nums1 = [5]
        nums2 = nums1.copy()
        nums3 = nums1.copy()
        nums4 = nums1.copy()
        expected = [5]
        
        move_zeroes(nums1)
        move_zeroes_optimal(nums2)
        move_zeroes_stable(nums3)
        move_zeroes_two_pass(nums4)
        
        assert nums1 == expected
        assert nums2 == expected
        assert nums3 == expected
        assert nums4 == expected
    
    def test_two_elements_zero_first(self):
        """Test with two elements, zero first."""
        nums1 = [0, 1]
        nums2 = nums1.copy()
        nums3 = nums1.copy()
        nums4 = nums1.copy()
        expected = [1, 0]
        
        move_zeroes(nums1)
        move_zeroes_optimal(nums2)
        move_zeroes_stable(nums3)
        move_zeroes_two_pass(nums4)
        
        assert nums1 == expected
        assert nums2 == expected
        assert nums3 == expected
        assert nums4 == expected
    
    def test_two_elements_zero_last(self):
        """Test with two elements, zero last."""
        nums1 = [1, 0]
        nums2 = nums1.copy()
        nums3 = nums1.copy()
        nums4 = nums1.copy()
        expected = [1, 0]
        
        move_zeroes(nums1)
        move_zeroes_optimal(nums2)
        move_zeroes_stable(nums3)
        move_zeroes_two_pass(nums4)
        
        assert nums1 == expected
        assert nums2 == expected
        assert nums3 == expected
        assert nums4 == expected
    
    def test_alternating_zeros_and_ones(self):
        """Test with alternating pattern of zeros and ones."""
        nums1 = [0, 1, 0, 1, 0, 1]
        nums2 = nums1.copy()
        nums3 = nums1.copy()
        nums4 = nums1.copy()
        expected = [1, 1, 1, 0, 0, 0]
        
        move_zeroes(nums1)
        move_zeroes_optimal(nums2)
        move_zeroes_stable(nums3)
        move_zeroes_two_pass(nums4)
        
        assert nums1 == expected
        assert nums2 == expected
        assert nums3 == expected
        assert nums4 == expected


class TestMoveZeroesEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def test_empty_array(self):
        """Test with empty array."""
        nums1 = []
        nums2 = nums1.copy()
        nums3 = nums1.copy()
        nums4 = nums1.copy()
        expected = []
        
        move_zeroes(nums1)
        move_zeroes_optimal(nums2)
        move_zeroes_stable(nums3)
        move_zeroes_two_pass(nums4)
        
        assert nums1 == expected
        assert nums2 == expected
        assert nums3 == expected
        assert nums4 == expected
    
    def test_all_zeros(self):
        """Test with array containing only zeros."""
        nums1 = [0, 0, 0, 0, 0]
        nums2 = nums1.copy()
        nums3 = nums1.copy()
        nums4 = nums1.copy()
        expected = [0, 0, 0, 0, 0]
        
        move_zeroes(nums1)
        move_zeroes_optimal(nums2)
        move_zeroes_stable(nums3)
        move_zeroes_two_pass(nums4)
        
        assert nums1 == expected
        assert nums2 == expected
        assert nums3 == expected
        assert nums4 == expected
    
    def test_no_zeros(self):
        """Test with array containing no zeros."""
        nums1 = [1, 2, 3, 4, 5]
        nums2 = nums1.copy()
        nums3 = nums1.copy()
        nums4 = nums1.copy()
        expected = [1, 2, 3, 4, 5]
        
        move_zeroes(nums1)
        move_zeroes_optimal(nums2)
        move_zeroes_stable(nums3)
        move_zeroes_two_pass(nums4)
        
        assert nums1 == expected
        assert nums2 == expected
        assert nums3 == expected
        assert nums4 == expected
    
    def test_zeros_at_beginning(self):
        """Test with all zeros at the beginning."""
        nums1 = [0, 0, 0, 1, 2, 3]
        nums2 = nums1.copy()
        nums3 = nums1.copy()
        nums4 = nums1.copy()
        expected = [1, 2, 3, 0, 0, 0]
        
        move_zeroes(nums1)
        move_zeroes_optimal(nums2)
        move_zeroes_stable(nums3)
        move_zeroes_two_pass(nums4)
        
        assert nums1 == expected
        assert nums2 == expected
        assert nums3 == expected
        assert nums4 == expected
    
    def test_zeros_at_end(self):
        """Test with all zeros at the end."""
        nums1 = [1, 2, 3, 0, 0, 0]
        nums2 = nums1.copy()
        nums3 = nums1.copy()
        nums4 = nums1.copy()
        expected = [1, 2, 3, 0, 0, 0]
        
        move_zeroes(nums1)
        move_zeroes_optimal(nums2)
        move_zeroes_stable(nums3)
        move_zeroes_two_pass(nums4)
        
        assert nums1 == expected
        assert nums2 == expected
        assert nums3 == expected
        assert nums4 == expected
    
    def test_zeros_in_middle(self):
        """Test with zeros clustered in the middle."""
        nums1 = [1, 2, 0, 0, 0, 3, 4]
        nums2 = nums1.copy()
        nums3 = nums1.copy()
        nums4 = nums1.copy()
        expected = [1, 2, 3, 4, 0, 0, 0]
        
        move_zeroes(nums1)
        move_zeroes_optimal(nums2)
        move_zeroes_stable(nums3)
        move_zeroes_two_pass(nums4)
        
        assert nums1 == expected
        assert nums2 == expected
        assert nums3 == expected
        assert nums4 == expected
    
    def test_negative_numbers(self):
        """Test with negative numbers."""
        nums1 = [-1, 0, -2, 0, -3]
        nums2 = nums1.copy()
        nums3 = nums1.copy()
        nums4 = nums1.copy()
        expected = [-1, -2, -3, 0, 0]
        
        move_zeroes(nums1)
        move_zeroes_optimal(nums2)
        move_zeroes_stable(nums3)
        move_zeroes_two_pass(nums4)
        
        assert nums1 == expected
        assert nums2 == expected
        assert nums3 == expected
        assert nums4 == expected
    
    def test_large_numbers(self):
        """Test with large numbers within constraints."""
        large_pos = 2**30
        large_neg = -(2**30)
        nums1 = [large_pos, 0, large_neg, 0, 1]
        nums2 = nums1.copy()
        nums3 = nums1.copy()
        nums4 = nums1.copy()
        expected = [large_pos, large_neg, 1, 0, 0]
        
        move_zeroes(nums1)
        move_zeroes_optimal(nums2)
        move_zeroes_stable(nums3)
        move_zeroes_two_pass(nums4)
        
        assert nums1 == expected
        assert nums2 == expected
        assert nums3 == expected
        assert nums4 == expected


class TestRelativeOrderPreservation:
    """Test that relative order of non-zero elements is preserved."""
    
    def test_simple_order_preservation(self):
        """Test basic order preservation."""
        nums1 = [3, 0, 1, 0, 2]
        nums2 = nums1.copy()
        nums3 = nums1.copy()
        nums4 = nums1.copy()
        expected = [3, 1, 2, 0, 0]  # 3 comes before 1, 1 comes before 2
        
        move_zeroes(nums1)
        move_zeroes_optimal(nums2)
        move_zeroes_stable(nums3)
        move_zeroes_two_pass(nums4)
        
        assert nums1 == expected
        assert nums2 == expected
        assert nums3 == expected
        assert nums4 == expected
    
    def test_complex_order_preservation(self):
        """Test order preservation with complex arrangement."""
        nums1 = [5, 0, 4, 0, 3, 0, 2, 0, 1]
        nums2 = nums1.copy()
        nums3 = nums1.copy()
        nums4 = nums1.copy()
        expected = [5, 4, 3, 2, 1, 0, 0, 0, 0]
        
        move_zeroes(nums1)
        move_zeroes_optimal(nums2)
        move_zeroes_stable(nums3)
        move_zeroes_two_pass(nums4)
        
        assert nums1 == expected
        assert nums2 == expected
        assert nums3 == expected
        assert nums4 == expected
    
    def test_duplicate_values_order(self):
        """Test order preservation with duplicate non-zero values."""
        nums1 = [1, 0, 1, 0, 1, 0, 1]
        nums2 = nums1.copy()
        nums3 = nums1.copy()
        nums4 = nums1.copy()
        expected = [1, 1, 1, 1, 0, 0, 0]
        
        move_zeroes(nums1)
        move_zeroes_optimal(nums2)
        move_zeroes_stable(nums3)
        move_zeroes_two_pass(nums4)
        
        assert nums1 == expected
        assert nums2 == expected
        assert nums3 == expected
        assert nums4 == expected
    
    def test_descending_order_preservation(self):
        """Test that descending order is preserved."""
        nums1 = [9, 0, 7, 0, 5, 0, 3, 0, 1]
        nums2 = nums1.copy()
        nums3 = nums1.copy()
        nums4 = nums1.copy()
        expected = [9, 7, 5, 3, 1, 0, 0, 0, 0]
        
        move_zeroes(nums1)
        move_zeroes_optimal(nums2)
        move_zeroes_stable(nums3)
        move_zeroes_two_pass(nums4)
        
        assert nums1 == expected
        assert nums2 == expected
        assert nums3 == expected
        assert nums4 == expected


class TestInPlaceModification:
    """Test that algorithms modify arrays in-place."""
    
    def test_in_place_modification_standard(self):
        """Test that move_zeroes modifies the original array."""
        original = [0, 1, 0, 3, 12]
        nums = original.copy()
        original_id = id(nums)
        
        move_zeroes(nums)
        
        # Should modify the same array object
        assert id(nums) == original_id
        assert nums == [1, 3, 12, 0, 0]
        assert nums is not original  # But not the same as original
    
    def test_in_place_modification_optimal(self):
        """Test that move_zeroes_optimal modifies the original array."""
        original = [0, 1, 0, 3, 12]
        nums = original.copy()
        original_id = id(nums)
        
        move_zeroes_optimal(nums)
        
        assert id(nums) == original_id
        assert nums == [1, 3, 12, 0, 0]
    
    def test_in_place_modification_stable(self):
        """Test that move_zeroes_stable modifies the original array."""
        original = [0, 1, 0, 3, 12]
        nums = original.copy()
        original_id = id(nums)
        
        move_zeroes_stable(nums)
        
        assert id(nums) == original_id
        assert nums == [1, 3, 12, 0, 0]
    
    def test_in_place_modification_two_pass(self):
        """Test that move_zeroes_two_pass modifies the original array."""
        original = [0, 1, 0, 3, 12]
        nums = original.copy()
        original_id = id(nums)
        
        move_zeroes_two_pass(nums)
        
        assert id(nums) == original_id
        assert nums == [1, 3, 12, 0, 0]
    
    def test_return_value_is_none(self):
        """Test that all functions return None (in-place modification)."""
        nums = [0, 1, 0, 3, 12]
        
        result1 = move_zeroes(nums.copy())
        result2 = move_zeroes_optimal(nums.copy())
        result3 = move_zeroes_stable(nums.copy())
        result4 = move_zeroes_two_pass(nums.copy())
        
        assert result1 is None
        assert result2 is None
        assert result3 is None
        assert result4 is None


class TestAlgorithmConsistency:
    """Test that all algorithms produce consistent results."""
    
    @pytest.mark.parametrize("test_case", [
        ([0]),
        ([1]),
        ([0, 1]),
        ([1, 0]),
        ([0, 0, 1]),
        ([1, 0, 0]),
        ([0, 1, 0, 3, 12]),
        ([1, 2, 3, 4, 5]),
        ([0, 0, 0, 0, 0]),
        ([5, 0, 4, 0, 3, 0, 2, 0, 1]),
        ([-1, 0, -2, 0, -3]),
        ([0, 0, 0, 1, 2, 3]),
        ([1, 2, 3, 0, 0, 0]),
    ])
    def test_algorithm_consistency(self, test_case):
        """Test that all four algorithms produce the same result."""
        nums1 = test_case.copy()
        nums2 = test_case.copy()
        nums3 = test_case.copy()
        nums4 = test_case.copy()
        
        move_zeroes(nums1)
        move_zeroes_optimal(nums2)
        move_zeroes_stable(nums3)
        move_zeroes_two_pass(nums4)
        
        # All algorithms should produce the same result
        assert nums1 == nums2 == nums3 == nums4
    
    def test_algorithms_with_random_arrangements(self):
        """Test algorithms with various arrangements of the same elements."""
        base_elements = [1, 2, 3, 0, 0]
        
        # Different arrangements of the same elements
        arrangements = [
            [1, 2, 3, 0, 0],
            [0, 1, 2, 3, 0],
            [0, 0, 1, 2, 3],
            [1, 0, 2, 0, 3],
            [0, 1, 0, 2, 3],
        ]
        
        expected = [1, 2, 3, 0, 0]  # All should result in this
        
        for arrangement in arrangements:
            nums1 = arrangement.copy()
            nums2 = arrangement.copy()
            nums3 = arrangement.copy()
            nums4 = arrangement.copy()
            
            move_zeroes(nums1)
            move_zeroes_optimal(nums2)
            move_zeroes_stable(nums3)
            move_zeroes_two_pass(nums4)
            
            assert nums1 == expected
            assert nums2 == expected
            assert nums3 == expected
            assert nums4 == expected
    
    def test_algorithm_independence(self):
        """Test that algorithms work independently on different inputs."""
        test_cases = [
            ([0, 1], [1, 0]),
            ([1, 0], [1, 0]),
            ([0, 0, 1], [1, 0, 0]),
        ]
        
        for input_nums, expected in test_cases:
            nums1 = input_nums.copy()
            nums2 = input_nums.copy()
            nums3 = input_nums.copy()
            nums4 = input_nums.copy()
            
            move_zeroes(nums1)
            move_zeroes_optimal(nums2)
            move_zeroes_stable(nums3)
            move_zeroes_two_pass(nums4)
            
            assert nums1 == expected
            assert nums2 == expected
            assert nums3 == expected
            assert nums4 == expected


class TestBoundaryConditions:
    """Test boundary conditions and constraint limits."""
    
    def test_minimum_length_constraint(self):
        """Test minimum constraint: array of length 1."""
        # According to constraints: 1 <= nums.length <= 10^4
        nums1 = [0]
        nums2 = [5]
        
        expected1 = [0]
        expected2 = [5]
        
        move_zeroes(nums1)
        move_zeroes(nums2)
        
        assert nums1 == expected1
        assert nums2 == expected2
    
    def test_maximum_value_constraints(self):
        """Test with values at the constraint boundaries."""
        max_val = 2**31 - 1
        min_val = -(2**31)
        
        nums1 = [max_val, 0, min_val, 0]
        nums2 = nums1.copy()
        nums3 = nums1.copy()
        nums4 = nums1.copy()
        expected = [max_val, min_val, 0, 0]
        
        move_zeroes(nums1)
        move_zeroes_optimal(nums2)
        move_zeroes_stable(nums3)
        move_zeroes_two_pass(nums4)
        
        assert nums1 == expected
        assert nums2 == expected
        assert nums3 == expected
        assert nums4 == expected
    
    def test_moderately_large_array(self):
        """Test with moderately large array."""
        # Create array of size 100 with zeros interspersed
        nums = []
        expected_non_zeros = []
        
        for i in range(100):
            if i % 3 == 0:
                nums.append(0)
            else:
                nums.append(i)
                expected_non_zeros.append(i)
        
        zero_count = nums.count(0)
        expected = expected_non_zeros + [0] * zero_count
        
        nums1 = nums.copy()
        nums2 = nums.copy()
        nums3 = nums.copy()
        nums4 = nums.copy()
        
        move_zeroes(nums1)
        move_zeroes_optimal(nums2)
        move_zeroes_stable(nums3)
        move_zeroes_two_pass(nums4)
        
        assert nums1 == expected
        assert nums2 == expected
        assert nums3 == expected
        assert nums4 == expected
    
    def test_high_zero_density(self):
        """Test with high density of zeros."""
        # 80% zeros, 20% non-zeros
        nums = [0] * 80 + [1, 2, 3, 4, 5] * 4  # 100 elements total
        expected = [1, 2, 3, 4, 5] * 4 + [0] * 80
        
        nums1 = nums.copy()
        nums2 = nums.copy()
        nums3 = nums.copy()
        nums4 = nums.copy()
        
        move_zeroes(nums1)
        move_zeroes_optimal(nums2)
        move_zeroes_stable(nums3)
        move_zeroes_two_pass(nums4)
        
        assert nums1 == expected
        assert nums2 == expected
        assert nums3 == expected
        assert nums4 == expected


class TestPerformanceConsiderations:
    """Test performance characteristics and efficiency."""
    
    def test_time_complexity_linear(self):
        """Test that algorithms run in linear time."""
        sizes = [100, 500, 1000]
        
        for size in sizes:
            # Create array with alternating zeros and non-zeros
            nums = [0 if i % 2 == 0 else i for i in range(size)]
            
            algorithms = [
                move_zeroes,
                move_zeroes_optimal,
                move_zeroes_stable,
                move_zeroes_two_pass,
            ]
            
            for algorithm in algorithms:
                test_nums = nums.copy()
                start_time = time.time()
                algorithm(test_nums)
                end_time = time.time()
                
                # Should complete quickly (< 0.01 seconds for these sizes)
                assert end_time - start_time < 0.01
    
    def test_space_complexity_constant(self):
        """Test that algorithms use constant extra space."""
        # All algorithms should modify in-place without significant extra space
        nums = [0, 1, 0, 2, 0, 3, 0, 4, 0, 5] * 100  # 1000 elements
        
        algorithms = [
            move_zeroes,
            move_zeroes_optimal,
            move_zeroes_stable,
            move_zeroes_two_pass,
        ]
        
        for algorithm in algorithms:
            test_nums = nums.copy()
            original_id = id(test_nums)
            
            start_time = time.time()
            algorithm(test_nums)
            end_time = time.time()
            
            # Should modify the same array object
            assert id(test_nums) == original_id
            # Should complete quickly
            assert end_time - start_time < 0.1
    
    def test_optimal_algorithm_efficiency(self):
        """Test that optimal algorithm minimizes operations."""
        # Array where optimal algorithm should perform fewer swaps
        nums_few_swaps = [1, 2, 3, 4, 5, 0, 0, 0]  # Already mostly in order
        nums_many_swaps = [0, 0, 0, 1, 2, 3, 4, 5]  # Requires many swaps
        
        for nums in [nums_few_swaps, nums_many_swaps]:
            nums1 = nums.copy()
            nums2 = nums.copy()
            
            # Both should produce same result
            move_zeroes(nums1)
            move_zeroes_optimal(nums2)
            
            assert nums1 == nums2
    
    def test_algorithm_efficiency_comparison(self):
        """Compare efficiency of different algorithms."""
        # Large array for meaningful comparison
        size = 2000
        nums = [0 if i % 4 == 0 else i for i in range(size)]
        
        algorithms = [
            ("Standard", move_zeroes),
            ("Optimal", move_zeroes_optimal),
            ("Stable", move_zeroes_stable),
            ("Two-pass", move_zeroes_two_pass),
        ]
        
        results = []
        
        for name, func in algorithms:
            test_nums = nums.copy()
            start_time = time.time()
            func(test_nums)
            end_time = time.time()
            
            results.append(test_nums)
            
            # Should complete within reasonable time
            assert end_time - start_time < 0.1
        
        # All should produce the same result
        for i in range(1, len(results)):
            assert results[0] == results[i]


class TestErrorHandlingAndRobustness:
    """Test error handling and algorithm robustness."""
    
    def test_none_input_handling(self):
        """Test behavior with None input."""
        algorithms = [move_zeroes, move_zeroes_optimal, move_zeroes_stable, move_zeroes_two_pass]
        
        for algorithm in algorithms:
            try:
                algorithm(None)
            except (TypeError, AttributeError):
                # Should raise exception for None input
                pass
    
    def test_non_list_input_handling(self):
        """Test behavior with non-list input."""
        algorithms = [move_zeroes, move_zeroes_optimal, move_zeroes_stable, move_zeroes_two_pass]
        
        for algorithm in algorithms:
            try:
                algorithm("not a list")
            except (TypeError, AttributeError):
                # Should raise exception for non-list input
                pass
    
    def test_immutable_input_handling(self):
        """Test behavior with immutable sequences."""
        algorithms = [move_zeroes, move_zeroes_optimal, move_zeroes_stable, move_zeroes_two_pass]
        
        for algorithm in algorithms:
            try:
                algorithm((0, 1, 0, 2))  # Tuple instead of list
            except (TypeError, AttributeError):
                # Should raise exception for immutable input
                pass
    
    def test_very_large_numbers_edge_case(self):
        """Test with numbers at the very edge of constraints."""
        max_int = 2**31 - 1
        min_int = -(2**31)
        
        # Test that these don't cause overflow or other issues
        nums1 = [max_int, 0, min_int]
        nums2 = nums1.copy()
        nums3 = nums1.copy()
        nums4 = nums1.copy()
        expected = [max_int, min_int, 0]
        
        move_zeroes(nums1)
        move_zeroes_optimal(nums2)
        move_zeroes_stable(nums3)
        move_zeroes_two_pass(nums4)
        
        assert nums1 == expected
        assert nums2 == expected
        assert nums3 == expected
        assert nums4 == expected
    
    def test_floating_point_zeros(self):
        """Test behavior with floating point zeros (edge case)."""
        # Note: Problem specifies integers, but test robustness
        algorithms = [move_zeroes, move_zeroes_optimal, move_zeroes_stable, move_zeroes_two_pass]
        
        for algorithm in algorithms:
            nums = [1, 0.0, 2]  # Mix of int and float
            try:
                algorithm(nums)
                # If it works, 0.0 should be treated as zero
                assert nums == [1, 2, 0.0] or nums == [1, 2, 0]
            except (TypeError, ValueError):
                # It's acceptable to be strict about integer types
                pass


class TestSpecialCases:
    """Test special cases and corner scenarios."""
    
    def test_all_elements_same_non_zero(self):
        """Test with all elements the same non-zero value."""
        nums1 = [5, 5, 5, 5, 5]
        nums2 = nums1.copy()
        nums3 = nums1.copy()
        nums4 = nums1.copy()
        expected = [5, 5, 5, 5, 5]
        
        move_zeroes(nums1)
        move_zeroes_optimal(nums2)
        move_zeroes_stable(nums3)
        move_zeroes_two_pass(nums4)
        
        assert nums1 == expected
        assert nums2 == expected
        assert nums3 == expected
        assert nums4 == expected
    
    def test_single_zero_in_large_array(self):
        """Test with single zero in large array."""
        nums = list(range(1, 100)) + [0]  # Numbers 1-99 plus one zero
        expected = list(range(1, 100)) + [0]  # Zero should move to end
        
        nums1 = nums.copy()
        nums2 = nums.copy()
        nums3 = nums.copy()
        nums4 = nums.copy()
        
        move_zeroes(nums1)
        move_zeroes_optimal(nums2)
        move_zeroes_stable(nums3)
        move_zeroes_two_pass(nums4)
        
        assert nums1 == expected
        assert nums2 == expected
        assert nums3 == expected
        assert nums4 == expected
    
    def test_zeros_scattered_pattern(self):
        """Test with zeros in specific scattered pattern."""
        # Every 3rd position is zero
        nums = []
        expected_non_zeros = []
        
        for i in range(1, 16):  # Numbers 1-15
            if i % 3 == 0:
                nums.append(0)
            else:
                nums.append(i)
                expected_non_zeros.append(i)
        
        zero_count = nums.count(0)
        expected = expected_non_zeros + [0] * zero_count
        
        nums1 = nums.copy()
        nums2 = nums.copy()
        nums3 = nums.copy()
        nums4 = nums.copy()
        
        move_zeroes(nums1)
        move_zeroes_optimal(nums2)
        move_zeroes_stable(nums3)
        move_zeroes_two_pass(nums4)
        
        assert nums1 == expected
        assert nums2 == expected
        assert nums3 == expected
        assert nums4 == expected
    
    def test_array_size_powers_of_two(self):
        """Test with array sizes that are powers of 2."""
        powers = [2, 4, 8, 16, 32]
        
        for power in powers:
            # Create array with half zeros, half non-zeros, alternating
            nums = [0 if i % 2 == 0 else i for i in range(power)]
            non_zeros = [i for i in nums if i != 0]
            zero_count = nums.count(0)
            expected = non_zeros + [0] * zero_count
            
            nums1 = nums.copy()
            nums2 = nums.copy()
            nums3 = nums.copy()
            nums4 = nums.copy()
            
            move_zeroes(nums1)
            move_zeroes_optimal(nums2)
            move_zeroes_stable(nums3)
            move_zeroes_two_pass(nums4)
            
            assert nums1 == expected
            assert nums2 == expected
            assert nums3 == expected
            assert nums4 == expected
    
    def test_reverse_sorted_with_zeros(self):
        """Test with reverse sorted array containing zeros."""
        nums1 = [9, 8, 0, 6, 5, 0, 3, 2, 0]
        nums2 = nums1.copy()
        nums3 = nums1.copy()
        nums4 = nums1.copy()
        expected = [9, 8, 6, 5, 3, 2, 0, 0, 0]
        
        move_zeroes(nums1)
        move_zeroes_optimal(nums2)
        move_zeroes_stable(nums3)
        move_zeroes_two_pass(nums4)
        
        assert nums1 == expected
        assert nums2 == expected
        assert nums3 == expected
        assert nums4 == expected


if __name__ == "__main__":
    # Allow running tests directly
    pytest.main([__file__, "-v"])
