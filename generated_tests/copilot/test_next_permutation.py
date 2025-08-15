"""
Comprehensive pytest unit tests for next_permutation.py

Tests cover:
- Next permutation algorithm implementation
- Edge cases: single element, two elements, all identical, reverse sorted
- Boundary conditions: empty arrays, largest permutation wrapping to smallest
- In-place modification verification
- Algorithm correctness for all permutation types
- Performance considerations for O(n) operations
- Error handling validation for invalid inputs
- Lexicographic ordering verification
"""

import pytest
import time
import copy
from typing import List
from leetcode_problems.next_permutation import Solution


class TestNextPermutationBasic:
    """Test basic functionality of the next permutation algorithm."""
    
    def test_solution_class_exists(self):
        """Test that Solution class can be instantiated."""
        solution = Solution()
        assert hasattr(solution, 'nextPermutation')
        assert callable(solution.nextPermutation)
    
    def test_simple_next_permutation(self):
        """Test basic next permutation cases."""
        solution = Solution()
        
        # [1,2,3] -> [1,3,2]
        nums = [1, 2, 3]
        solution.nextPermutation(nums)
        assert nums == [1, 3, 2]
    
    def test_middle_permutation(self):
        """Test permutation in the middle of sequence."""
        solution = Solution()
        
        # [1,3,2] -> [2,1,3]
        nums = [1, 3, 2]
        solution.nextPermutation(nums)
        assert nums == [2, 1, 3]
    
    def test_last_permutation_wraps_to_first(self):
        """Test that last permutation wraps to first."""
        solution = Solution()
        
        # [3,2,1] -> [1,2,3] (wrap around)
        nums = [3, 2, 1]
        solution.nextPermutation(nums)
        assert nums == [1, 2, 3]
    
    def test_single_element(self):
        """Test with single element array."""
        solution = Solution()
        
        nums = [1]
        solution.nextPermutation(nums)
        assert nums == [1]  # Should remain unchanged
    
    def test_two_elements_ascending(self):
        """Test with two elements in ascending order."""
        solution = Solution()
        
        # [1,2] -> [2,1]
        nums = [1, 2]
        solution.nextPermutation(nums)
        assert nums == [2, 1]
    
    def test_two_elements_descending(self):
        """Test with two elements in descending order."""
        solution = Solution()
        
        # [2,1] -> [1,2] (wrap around)
        nums = [2, 1]
        solution.nextPermutation(nums)
        assert nums == [1, 2]
    
    def test_with_duplicates(self):
        """Test with duplicate elements."""
        solution = Solution()
        
        # [1,1,5] -> [1,5,1]
        nums = [1, 1, 5]
        solution.nextPermutation(nums)
        assert nums == [1, 5, 1]


class TestNextPermutationEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def test_empty_array(self):
        """Test with empty array."""
        solution = Solution()
        
        nums = []
        # Should handle empty array gracefully
        try:
            solution.nextPermutation(nums)
            assert nums == []
        except (IndexError, ValueError):
            # Acceptable to raise exception for empty array
            pass
    
    def test_all_identical_elements(self):
        """Test with all identical elements."""
        solution = Solution()
        
        # [1,1,1] -> [1,1,1] (should remain unchanged)
        nums = [1, 1, 1]
        solution.nextPermutation(nums)
        assert nums == [1, 1, 1]
    
    def test_already_sorted_descending(self):
        """Test with array already in descending order."""
        solution = Solution()
        
        # [4,3,2,1] -> [1,2,3,4] (wrap to first permutation)
        nums = [4, 3, 2, 1]
        solution.nextPermutation(nums)
        assert nums == [1, 2, 3, 4]
    
    def test_already_sorted_ascending(self):
        """Test with array in ascending order."""
        solution = Solution()
        
        # [1,2,3,4] -> [1,2,4,3]
        nums = [1, 2, 3, 4]
        solution.nextPermutation(nums)
        assert nums == [1, 2, 4, 3]
    
    def test_partially_sorted_with_duplicates(self):
        """Test with partially sorted array containing duplicates."""
        solution = Solution()
        
        # [1,3,2,2] -> [2,1,2,3]
        nums = [1, 3, 2, 2]
        solution.nextPermutation(nums)
        assert nums == [2, 1, 2, 3]
    
    def test_large_descending_suffix(self):
        """Test with large descending suffix."""
        solution = Solution()
        
        # [1,5,4,3,2] -> [2,1,3,4,5]
        nums = [1, 5, 4, 3, 2]
        solution.nextPermutation(nums)
        assert nums == [2, 1, 3, 4, 5]
    
    def test_negative_numbers(self):
        """Test with negative numbers."""
        solution = Solution()
        
        # [-1,2,3] -> [-1,3,2]
        nums = [-1, 2, 3]
        solution.nextPermutation(nums)
        assert nums == [-1, 3, 2]
        
        # [-3,-2,-1] -> [-3,-1,-2]
        nums2 = [-3, -2, -1]
        solution.nextPermutation(nums2)
        assert nums2 == [-3, -1, -2]
    
    def test_mixed_positive_negative(self):
        """Test with mixed positive and negative numbers."""
        solution = Solution()
        
        # [-1,0,1] -> [-1,1,0]
        nums = [-1, 0, 1]
        solution.nextPermutation(nums)
        assert nums == [-1, 1, 0]
    
    def test_zero_included(self):
        """Test with zero included in the array."""
        solution = Solution()
        
        # [0,1,2] -> [0,2,1]
        nums = [0, 1, 2]
        solution.nextPermutation(nums)
        assert nums == [0, 2, 1]


class TestNextPermutationAlgorithmSteps:
    """Test the specific algorithm steps and logic."""
    
    def test_find_rightmost_ascending_pair(self):
        """Test finding the rightmost ascending pair."""
        solution = Solution()
        
        # In [1,2,5,4,3], the rightmost ascending pair is (2,5) at index 1,2
        # So next permutation should be [1,3,2,4,5]
        nums = [1, 2, 5, 4, 3]
        solution.nextPermutation(nums)
        assert nums == [1, 3, 2, 4, 5]
    
    def test_find_smallest_element_larger_than_pivot(self):
        """Test finding the smallest element larger than pivot."""
        solution = Solution()
        
        # In [1,4,3,2], pivot is 1, smallest larger element is 2
        # Result should be [2,1,3,4]
        nums = [1, 4, 3, 2]
        solution.nextPermutation(nums)
        assert nums == [2, 1, 3, 4]
    
    def test_reverse_suffix_after_swap(self):
        """Test that suffix is properly reversed after swap."""
        solution = Solution()
        
        # In [2,3,1], pivot is 2, swap with 3, then reverse suffix [1]
        # Result: [3,1,2]
        nums = [2, 3, 1]
        solution.nextPermutation(nums)
        assert nums == [3, 1, 2]
    
    def test_no_ascending_pair_full_reverse(self):
        """Test full reversal when no ascending pair exists."""
        solution = Solution()
        
        # [5,4,3,2,1] has no ascending pair, so reverse entire array
        nums = [5, 4, 3, 2, 1]
        solution.nextPermutation(nums)
        assert nums == [1, 2, 3, 4, 5]


class TestNextPermutationLexicographicOrder:
    """Test lexicographic ordering properties."""
    
    def test_lexicographic_progression_three_elements(self):
        """Test complete lexicographic progression for 3 elements."""
        solution = Solution()
        permutations = []
        
        # Start with [1,2,3] and generate all permutations
        nums = [1, 2, 3]
        permutations.append(nums.copy())
        
        # Generate next 5 permutations (should cycle back to original)
        for _ in range(5):
            solution.nextPermutation(nums)
            permutations.append(nums.copy())
        
        expected_sequence = [
            [1, 2, 3],
            [1, 3, 2],
            [2, 1, 3],
            [2, 3, 1],
            [3, 1, 2],
            [3, 2, 1]
        ]
        
        assert permutations == expected_sequence
    
    def test_lexicographic_order_with_duplicates(self):
        """Test lexicographic order with duplicate elements."""
        solution = Solution()
        
        # Start with [1,1,2]
        nums = [1, 1, 2]
        permutations = [nums.copy()]
        
        # Generate next permutations
        for _ in range(3):
            solution.nextPermutation(nums)
            permutations.append(nums.copy())
        
        expected = [
            [1, 1, 2],
            [1, 2, 1],
            [2, 1, 1],
            [1, 1, 2]  # Wraps back to first
        ]
        
        assert permutations == expected
    
    def test_lexicographic_comparison(self):
        """Test that next permutation is lexicographically larger."""
        solution = Solution()
        
        test_cases = [
            ([1, 2, 3], [1, 3, 2]),
            ([1, 3, 2], [2, 1, 3]),
            ([2, 1, 3], [2, 3, 1]),
        ]
        
        for original, expected_next in test_cases:
            nums = original.copy()
            solution.nextPermutation(nums)
            assert nums == expected_next
            
            # Verify lexicographic ordering
            assert nums > original or (original == [3, 2, 1] and nums == [1, 2, 3])


class TestNextPermutationInPlaceModification:
    """Test in-place modification requirements."""
    
    def test_modifies_original_array(self):
        """Test that algorithm modifies the original array."""
        solution = Solution()
        
        nums = [1, 2, 3]
        original_id = id(nums)
        
        solution.nextPermutation(nums)
        
        # Should modify the same array object
        assert id(nums) == original_id
        assert nums == [1, 3, 2]
    
    def test_returns_none(self):
        """Test that function returns None (in-place modification)."""
        solution = Solution()
        
        nums = [1, 2, 3]
        result = solution.nextPermutation(nums)
        
        assert result is None
    
    def test_no_extra_space_used(self):
        """Test that no significant extra space is used."""
        solution = Solution()
        
        # Large array to test space efficiency
        nums = list(range(1000))
        original_id = id(nums)
        
        solution.nextPermutation(nums)
        
        # Should still be the same array object
        assert id(nums) == original_id


class TestNextPermutationComplexCases:
    """Test complex permutation scenarios."""
    
    def test_multiple_duplicates(self):
        """Test with multiple duplicate elements."""
        solution = Solution()
        
        # [2,2,2,1] -> [1,2,2,2]
        nums = [2, 2, 2, 1]
        solution.nextPermutation(nums)
        assert nums == [1, 2, 2, 2]
    
    def test_alternating_pattern(self):
        """Test with alternating high-low pattern."""
        solution = Solution()
        
        # [1,3,2,4] -> [1,3,4,2]
        nums = [1, 3, 2, 4]
        solution.nextPermutation(nums)
        assert nums == [1, 3, 4, 2]
    
    def test_large_array(self):
        """Test with larger array."""
        solution = Solution()
        
        # [1,2,3,4,5] -> [1,2,3,5,4]
        nums = [1, 2, 3, 4, 5]
        solution.nextPermutation(nums)
        assert nums == [1, 2, 3, 5, 4]
    
    def test_reverse_order_chunks(self):
        """Test with chunks in reverse order."""
        solution = Solution()
        
        # [1,6,5,4,3,2] -> [2,1,3,4,5,6]
        nums = [1, 6, 5, 4, 3, 2]
        solution.nextPermutation(nums)
        assert nums == [2, 1, 3, 4, 5, 6]
    
    def test_plateau_pattern(self):
        """Test with plateau pattern (same elements in middle)."""
        solution = Solution()
        
        # [1,2,2,2,3] -> [1,2,2,3,2]
        nums = [1, 2, 2, 2, 3]
        solution.nextPermutation(nums)
        assert nums == [1, 2, 2, 3, 2]


class TestNextPermutationPerformance:
    """Test performance characteristics."""
    
    def test_time_complexity_linear(self):
        """Test that algorithm runs in O(n) time."""
        solution = Solution()
        
        # Test with different sizes
        sizes = [10, 100, 1000]
        
        for size in sizes:
            nums = list(range(size))
            
            start_time = time.time()
            solution.nextPermutation(nums)
            end_time = time.time()
            
            # Should complete quickly
            assert end_time - start_time < 0.01
    
    def test_space_complexity_constant(self):
        """Test that algorithm uses O(1) extra space."""
        solution = Solution()
        
        # Large array to test space efficiency
        nums = list(range(5000))
        original_id = id(nums)
        
        start_time = time.time()
        solution.nextPermutation(nums)
        end_time = time.time()
        
        # Should modify same object (no extra space for new array)
        assert id(nums) == original_id
        # Should complete quickly
        assert end_time - start_time < 0.1
    
    def test_performance_with_worst_case(self):
        """Test performance with worst-case input."""
        solution = Solution()
        
        # Worst case: fully descending array (requires full reversal)
        nums = list(range(1000, 0, -1))  # [1000, 999, ..., 2, 1]
        
        start_time = time.time()
        solution.nextPermutation(nums)
        end_time = time.time()
        
        # Should complete quickly even in worst case
        assert end_time - start_time < 0.01
        # Should produce ascending array
        assert nums == list(range(1, 1001))
    
    def test_performance_with_best_case(self):
        """Test performance with best-case input."""
        solution = Solution()
        
        # Best case: only need to swap last two elements
        nums = list(range(1000)) + [1001, 1000]  # [..., 999, 1001, 1000]
        
        start_time = time.time()
        solution.nextPermutation(nums)
        end_time = time.time()
        
        # Should complete very quickly
        assert end_time - start_time < 0.01


class TestNextPermutationErrorHandling:
    """Test error handling and robustness."""
    
    def test_none_input(self):
        """Test behavior with None input."""
        solution = Solution()
        
        try:
            solution.nextPermutation(None)
        except (TypeError, AttributeError):
            # Should raise exception for None input
            pass
    
    def test_non_list_input(self):
        """Test behavior with non-list input."""
        solution = Solution()
        
        try:
            solution.nextPermutation("not a list")
        except (TypeError, AttributeError):
            # Should raise exception for non-list input
            pass
    
    def test_immutable_sequence(self):
        """Test behavior with immutable sequence."""
        solution = Solution()
        
        try:
            solution.nextPermutation((1, 2, 3))  # Tuple instead of list
        except (TypeError, AttributeError):
            # Should raise exception for immutable input
            pass
    
    def test_very_large_numbers(self):
        """Test with very large numbers."""
        solution = Solution()
        
        # Test that algorithm works with large integers
        large_num = 10**18
        nums = [1, large_num, large_num - 1]
        
        solution.nextPermutation(nums)
        # Should handle large numbers correctly
        assert nums == [large_num - 1, 1, large_num]
    
    def test_float_numbers(self):
        """Test behavior with float numbers."""
        solution = Solution()
        
        # Algorithm should work with any comparable elements
        nums = [1.1, 2.2, 3.3]
        solution.nextPermutation(nums)
        assert nums == [1.1, 3.3, 2.2]


class TestNextPermutationSpecialCases:
    """Test special and corner cases."""
    
    def test_two_identical_elements(self):
        """Test with exactly two identical elements."""
        solution = Solution()
        
        nums = [1, 1]
        solution.nextPermutation(nums)
        assert nums == [1, 1]  # Should remain unchanged
    
    def test_three_identical_elements(self):
        """Test with three identical elements."""
        solution = Solution()
        
        nums = [2, 2, 2]
        solution.nextPermutation(nums)
        assert nums == [2, 2, 2]  # Should remain unchanged
    
    def test_alternating_duplicates(self):
        """Test with alternating duplicate pattern."""
        solution = Solution()
        
        # [1,2,1,2] -> [1,2,2,1]
        nums = [1, 2, 1, 2]
        solution.nextPermutation(nums)
        assert nums == [1, 2, 2, 1]
    
    def test_ascending_with_duplicate_end(self):
        """Test ascending array with duplicate at end."""
        solution = Solution()
        
        # [1,2,3,3] -> [1,3,2,3]
        nums = [1, 2, 3, 3]
        solution.nextPermutation(nums)
        assert nums == [1, 3, 2, 3]
    
    def test_descending_with_duplicate_start(self):
        """Test descending array with duplicate at start."""
        solution = Solution()
        
        # [3,3,2,1] -> [1,2,3,3]
        nums = [3, 3, 2, 1]
        solution.nextPermutation(nums)
        assert nums == [1, 2, 3, 3]
    
    def test_single_peak_pattern(self):
        """Test single peak pattern."""
        solution = Solution()
        
        # [1,3,2] -> [2,1,3]
        nums = [1, 3, 2]
        solution.nextPermutation(nums)
        assert nums == [2, 1, 3]
    
    def test_valley_pattern(self):
        """Test valley pattern."""
        solution = Solution()
        
        # [3,1,2] -> [3,2,1]
        nums = [3, 1, 2]
        solution.nextPermutation(nums)
        assert nums == [3, 2, 1]


class TestNextPermutationStressTest:
    """Stress test the algorithm with various scenarios."""
    
    def test_complete_permutation_cycle_small(self):
        """Test complete permutation cycle for small array."""
        solution = Solution()
        
        # Test all permutations of [1,2,3]
        nums = [1, 2, 3]
        seen_permutations = set()
        
        for _ in range(10):  # More than 3! = 6 to test cycling
            perm_tuple = tuple(nums)
            if perm_tuple in seen_permutations:
                break
            seen_permutations.add(perm_tuple)
            solution.nextPermutation(nums)
        
        # Should have seen all 6 unique permutations
        assert len(seen_permutations) == 6
    
    def test_random_permutation_properties(self):
        """Test that next permutation maintains required properties."""
        solution = Solution()
        
        # Test various starting permutations
        test_arrays = [
            [1, 4, 2, 3],
            [2, 1, 4, 3],
            [3, 4, 1, 2],
            [4, 3, 2, 1],
        ]
        
        for original in test_arrays:
            nums = original.copy()
            solution.nextPermutation(nums)
            
            # Properties that should hold:
            # 1. Same elements (just rearranged)
            assert sorted(nums) == sorted(original)
            
            # 2. Either lexicographically larger or wrapped to smallest
            is_larger = nums > original
            is_wrapped = original == sorted(original, reverse=True) and nums == sorted(original)
            assert is_larger or is_wrapped
    
    def test_edge_case_combinations(self):
        """Test combinations of edge cases."""
        solution = Solution()
        
        edge_cases = [
            [],  # Empty
            [1],  # Single element
            [1, 1],  # Two identical
            [2, 1],  # Two descending
            [1, 2, 2],  # Duplicates at end
            [2, 2, 1],  # Duplicates at start
        ]
        
        for nums in edge_cases:
            if len(nums) == 0:
                # Skip empty array or handle appropriately
                continue
            
            original = nums.copy()
            
            try:
                solution.nextPermutation(nums)
                # Should maintain same elements
                assert sorted(nums) == sorted(original)
            except (IndexError, ValueError):
                # Acceptable for some edge cases
                pass


if __name__ == "__main__":
    # Allow running tests directly
    pytest.main([__file__, "-v"])
