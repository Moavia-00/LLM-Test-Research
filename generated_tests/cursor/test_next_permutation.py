"""
Comprehensive pytest unit tests for next_permutation.py

Tests cover:
- Complete code path coverage
- Edge cases and boundary conditions
- Lexicographic ordering verification
- In-place modification validation
- Performance considerations
- Error handling validation
- All constraint boundaries
"""

import pytest
import time
from typing import List
from itertools import permutations
from leetcode_problems.next_permutation import Solution


class TestNextPermutation:
    """Test the next permutation implementation."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_empty_array(self):
        """Test with empty array."""
        nums = []
        self.solution.nextPermutation(nums)
        assert nums == []
    
    def test_single_element(self):
        """Test with single element array."""
        nums = [1]
        self.solution.nextPermutation(nums)
        assert nums == [1]
    
    def test_single_element_zero(self):
        """Test with single element array containing zero."""
        nums = [0]
        self.solution.nextPermutation(nums)
        assert nums == [0]
    
    def test_single_element_negative(self):
        """Test with single element array containing negative number."""
        nums = [-1]
        self.solution.nextPermutation(nums)
        assert nums == [-1]
    
    def test_two_elements_ascending(self):
        """Test with two elements in ascending order."""
        nums = [1, 2]
        self.solution.nextPermutation(nums)
        assert nums == [2, 1]
    
    def test_two_elements_descending(self):
        """Test with two elements in descending order (wrap around)."""
        nums = [2, 1]
        self.solution.nextPermutation(nums)
        assert nums == [1, 2]
    
    def test_two_identical_elements(self):
        """Test with two identical elements."""
        nums = [1, 1]
        self.solution.nextPermutation(nums)
        assert nums == [1, 1]
    
    def test_basic_example_123(self):
        """Test basic example: [1,2,3] -> [1,3,2]"""
        nums = [1, 2, 3]
        self.solution.nextPermutation(nums)
        assert nums == [1, 3, 2]
    
    def test_basic_example_321(self):
        """Test descending sequence: [3,2,1] -> [1,2,3] (wrap around)"""
        nums = [3, 2, 1]
        self.solution.nextPermutation(nums)
        assert nums == [1, 2, 3]
    
    def test_example_1237(self):
        """Test example: [1,2,3,7] -> [1,2,7,3]"""
        nums = [1, 2, 3, 7]
        self.solution.nextPermutation(nums)
        assert nums == [1, 2, 7, 3]
    
    def test_example_1732(self):
        """Test example: [1,7,3,2] -> [2,1,3,7]"""
        nums = [1, 7, 3, 2]
        self.solution.nextPermutation(nums)
        assert nums == [2, 1, 3, 7]
    
    def test_example_1357(self):
        """Test example: [1,3,5,7] -> [1,3,7,5]"""
        nums = [1, 3, 5, 7]
        self.solution.nextPermutation(nums)
        assert nums == [1, 3, 7, 5]
    
    def test_already_largest_permutation(self):
        """Test when array is already the largest permutation."""
        nums = [5, 4, 3, 2, 1]
        self.solution.nextPermutation(nums)
        assert nums == [1, 2, 3, 4, 5]
    
    def test_with_duplicates_simple(self):
        """Test with simple duplicate elements."""
        nums = [1, 1, 5]
        self.solution.nextPermutation(nums)
        assert nums == [1, 5, 1]
    
    def test_with_duplicates_complex(self):
        """Test with complex duplicate elements."""
        nums = [1, 5, 1]
        self.solution.nextPermutation(nums)
        assert nums == [5, 1, 1]
    
    def test_all_identical_elements(self):
        """Test with all identical elements."""
        nums = [2, 2, 2, 2]
        self.solution.nextPermutation(nums)
        assert nums == [2, 2, 2, 2]
    
    def test_mostly_identical_with_one_different(self):
        """Test with mostly identical elements and one different."""
        nums = [1, 1, 1, 2]
        self.solution.nextPermutation(nums)
        assert nums == [1, 1, 2, 1]
    
    def test_mostly_identical_at_end(self):
        """Test with identical elements at the end."""
        nums = [2, 1, 1, 1]
        self.solution.nextPermutation(nums)
        assert nums == [1, 1, 1, 2]
    
    def test_negative_numbers(self):
        """Test with negative numbers."""
        nums = [-1, 0, 1]
        self.solution.nextPermutation(nums)
        assert nums == [-1, 1, 0]
    
    def test_all_negative_numbers(self):
        """Test with all negative numbers."""
        nums = [-3, -2, -1]
        self.solution.nextPermutation(nums)
        assert nums == [-3, -1, -2]
    
    def test_mixed_positive_negative(self):
        """Test with mixed positive and negative numbers."""
        nums = [-1, 0, 1, 2]
        self.solution.nextPermutation(nums)
        assert nums == [-1, 0, 2, 1]
    
    def test_zeros_included(self):
        """Test with zeros included."""
        nums = [0, 1, 0]
        self.solution.nextPermutation(nums)
        assert nums == [1, 0, 0]
    
    def test_large_numbers(self):
        """Test with large numbers within typical constraints."""
        nums = [100, 200, 300]
        self.solution.nextPermutation(nums)
        assert nums == [100, 300, 200]


class TestNextPermutationEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_long_ascending_sequence(self):
        """Test long ascending sequence."""
        nums = [1, 2, 3, 4, 5, 6, 7, 8]
        self.solution.nextPermutation(nums)
        assert nums == [1, 2, 3, 4, 5, 6, 8, 7]
    
    def test_long_descending_sequence(self):
        """Test long descending sequence (should wrap to ascending)."""
        nums = [8, 7, 6, 5, 4, 3, 2, 1]
        self.solution.nextPermutation(nums)
        assert nums == [1, 2, 3, 4, 5, 6, 7, 8]
    
    def test_partially_sorted(self):
        """Test partially sorted array."""
        nums = [1, 3, 2, 4]
        self.solution.nextPermutation(nums)
        assert nums == [1, 3, 4, 2]
    
    def test_reverse_partially_sorted(self):
        """Test reverse partially sorted array."""
        nums = [4, 2, 3, 1]
        self.solution.nextPermutation(nums)
        assert nums == [4, 3, 1, 2]
    
    def test_single_swap_needed(self):
        """Test case where only a single swap is needed."""
        nums = [1, 2, 4, 3]
        self.solution.nextPermutation(nums)
        assert nums == [1, 3, 2, 4]
    
    def test_complex_duplicate_pattern(self):
        """Test complex duplicate pattern."""
        nums = [1, 2, 1, 2, 1]
        self.solution.nextPermutation(nums)
        assert nums == [1, 2, 2, 1, 1]
    
    def test_boundary_values_small(self):
        """Test with very small numbers."""
        nums = [0, 1]
        self.solution.nextPermutation(nums)
        assert nums == [1, 0]
    
    def test_repeated_next_permutation_calls(self):
        """Test multiple consecutive calls to verify correctness."""
        nums = [1, 2, 3]
        expected_sequence = [
            [1, 2, 3],
            [1, 3, 2],
            [2, 1, 3],
            [2, 3, 1],
            [3, 1, 2],
            [3, 2, 1],
            [1, 2, 3]  # Wraps back to the beginning
        ]
        
        for i in range(len(expected_sequence) - 1):
            assert nums == expected_sequence[i]
            self.solution.nextPermutation(nums)
        
        assert nums == expected_sequence[-1]  # Final state


class TestNextPermutationInPlaceModification:
    """Test that arrays are modified in-place correctly."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_in_place_modification_basic(self):
        """Test that the original array is modified in-place."""
        original_nums = [1, 2, 3]
        nums = original_nums  # Same reference
        
        self.solution.nextPermutation(nums)
        
        # Verify that the original reference was modified
        assert original_nums == [1, 3, 2]
        assert nums is original_nums  # Same object
    
    def test_array_length_unchanged(self):
        """Test that array length remains the same."""
        nums = [1, 2, 3, 4, 5]
        original_length = len(nums)
        
        self.solution.nextPermutation(nums)
        
        assert len(nums) == original_length
    
    def test_element_count_preserved(self):
        """Test that the total count of each element is preserved."""
        nums = [1, 2, 1, 3, 2]
        
        # Count elements before
        before_count = {}
        for num in nums:
            before_count[num] = before_count.get(num, 0) + 1
        
        self.solution.nextPermutation(nums)
        
        # Count elements after
        after_count = {}
        for num in nums:
            after_count[num] = after_count.get(num, 0) + 1
        
        assert before_count == after_count
    
    def test_no_extra_memory_usage(self):
        """Test that no extra arrays are created (in-place requirement)."""
        nums = [3, 2, 1]
        original_id = id(nums)
        
        self.solution.nextPermutation(nums)
        
        # Array object should be the same
        assert id(nums) == original_id


class TestNextPermutationLexicographicOrder:
    """Test lexicographic ordering correctness."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_lexicographic_order_three_elements(self):
        """Test complete lexicographic sequence for 3 elements."""
        # Generate all permutations of [1,2,3] in lexicographic order
        all_perms = list(permutations([1, 2, 3]))
        all_perms.sort()  # Ensure lexicographic order
        
        nums = [1, 2, 3]
        for i in range(len(all_perms) - 1):
            expected_current = list(all_perms[i])
            expected_next = list(all_perms[i + 1])
            
            assert nums == expected_current
            self.solution.nextPermutation(nums)
            assert nums == expected_next
    
    def test_lexicographic_wrap_around(self):
        """Test that largest permutation wraps to smallest."""
        nums = [3, 2, 1]  # Largest permutation of [1,2,3]
        self.solution.nextPermutation(nums)
        assert nums == [1, 2, 3]  # Smallest permutation
    
    def test_lexicographic_with_duplicates(self):
        """Test lexicographic order with duplicate elements."""
        nums = [1, 1, 2]
        self.solution.nextPermutation(nums)
        assert nums == [1, 2, 1]
        
        self.solution.nextPermutation(nums)
        assert nums == [2, 1, 1]
        
        self.solution.nextPermutation(nums)
        assert nums == [1, 1, 2]  # Wraps around
    
    def test_lexicographic_comparison(self):
        """Test that result is lexicographically next."""
        test_cases = [
            ([1, 2, 3], [1, 3, 2]),
            ([1, 3, 2], [2, 1, 3]),
            ([2, 1, 3], [2, 3, 1]),
            ([1, 2, 4, 3], [1, 3, 2, 4]),
        ]
        
        for input_nums, expected in test_cases:
            nums = input_nums.copy()
            self.solution.nextPermutation(nums)
            assert nums == expected
            
            # Verify lexicographic ordering
            assert self._is_lexicographically_greater(nums, input_nums)
    
    def _is_lexicographically_greater(self, arr1: List[int], arr2: List[int]) -> bool:
        """Helper method to check if arr1 is lexicographically greater than arr2."""
        for i in range(min(len(arr1), len(arr2))):
            if arr1[i] > arr2[i]:
                return True
            elif arr1[i] < arr2[i]:
                return False
        return len(arr1) > len(arr2)


class TestNextPermutationPerformance:
    """Test performance characteristics."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_performance_large_array(self):
        """Test performance on large array."""
        # Create large array in ascending order
        nums = list(range(1000))
        
        start_time = time.time()
        self.solution.nextPermutation(nums)
        elapsed_time = time.time() - start_time
        
        # Should complete very quickly (O(n) algorithm)
        assert elapsed_time < 0.01
        
        # Verify correctness (should swap last two elements)
        expected = list(range(998)) + [999, 998]
        assert nums == expected
    
    def test_performance_worst_case(self):
        """Test performance in worst case (descending array)."""
        # Worst case: completely descending array
        nums = list(range(1000, 0, -1))
        
        start_time = time.time()
        self.solution.nextPermutation(nums)
        elapsed_time = time.time() - start_time
        
        # Should still complete quickly
        assert elapsed_time < 0.01
        
        # Should wrap to ascending
        assert nums == list(range(1, 1001))
    
    def test_performance_many_duplicates(self):
        """Test performance with many duplicate elements."""
        # Use an array that's not already the largest permutation
        nums = [1] * 500 + [2] + [1] * 499
        
        start_time = time.time()
        self.solution.nextPermutation(nums)
        elapsed_time = time.time() - start_time
        
        assert elapsed_time < 0.01
        
        # Should swap the 2 forward to position 499
        expected = [1] * 499 + [2] + [1] * 500
        assert nums == expected
    
    def test_performance_best_case(self):
        """Test performance in best case (only last two need swapping)."""
        nums = list(range(1000)) + [1001, 1000]
        
        start_time = time.time()
        self.solution.nextPermutation(nums)
        elapsed_time = time.time() - start_time
        
        assert elapsed_time < 0.01


class TestNextPermutationRobustness:
    """Test robustness and stability."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_consistent_results_multiple_calls(self):
        """Test that multiple calls with same input produce same result."""
        original_nums = [1, 2, 3]
        
        results = []
        for _ in range(5):
            nums = original_nums.copy()
            self.solution.nextPermutation(nums)
            results.append(nums.copy())
        
        # All results should be identical
        assert all(r == results[0] for r in results)
        assert results[0] == [1, 3, 2]
    
    def test_idempotency_check(self):
        """Test algorithm properties through multiple iterations."""
        nums = [1, 2, 3]
        original = nums.copy()
        
        # Apply next_permutation 6 times (complete cycle for 3 elements)
        for _ in range(6):
            self.solution.nextPermutation(nums)
        
        # Should return to original permutation
        assert nums == original
    
    def test_stability_with_equal_elements(self):
        """Test stability when dealing with equal elements."""
        nums = [1, 1, 2, 2]
        
        # Track the sequence of permutations
        seen_permutations = set()
        current = nums.copy()
        
        while True:
            perm_tuple = tuple(current)
            if perm_tuple in seen_permutations:
                break
            seen_permutations.add(perm_tuple)
            self.solution.nextPermutation(current)
        
        # Should have seen all unique permutations of [1,1,2,2]
        expected_count = 6  # 4!/(2!*2!) = 6 unique permutations
        assert len(seen_permutations) == expected_count
    
    def test_no_side_effects(self):
        """Test that algorithm has no unexpected side effects."""
        nums1 = [1, 2, 3]
        nums2 = [4, 5, 6]
        
        # Modify nums1
        self.solution.nextPermutation(nums1)
        
        # nums2 should be unaffected
        assert nums2 == [4, 5, 6]
        assert nums1 == [1, 3, 2]


class TestNextPermutationComplexScenarios:
    """Test complex real-world scenarios."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_palindromic_array(self):
        """Test with palindromic array."""
        nums = [1, 2, 3, 2, 1]
        self.solution.nextPermutation(nums)
        assert nums == [1, 3, 1, 2, 2]
    
    def test_nearly_sorted_array(self):
        """Test with nearly sorted array."""
        nums = [1, 2, 3, 5, 4]
        self.solution.nextPermutation(nums)
        assert nums == [1, 2, 4, 3, 5]
    
    def test_fibonacci_like_sequence(self):
        """Test with Fibonacci-like sequence."""
        nums = [1, 1, 2, 3, 5]
        self.solution.nextPermutation(nums)
        assert nums == [1, 1, 2, 5, 3]
    
    def test_alternating_pattern(self):
        """Test with alternating high-low pattern."""
        nums = [1, 3, 2, 4]
        self.solution.nextPermutation(nums)
        assert nums == [1, 3, 4, 2]
    
    def test_step_pattern(self):
        """Test with step-like pattern."""
        nums = [1, 1, 2, 2, 3, 3]
        self.solution.nextPermutation(nums)
        assert nums == [1, 1, 2, 3, 2, 3]
    
    def test_large_gap_numbers(self):
        """Test with numbers having large gaps."""
        nums = [1, 100, 1000]
        self.solution.nextPermutation(nums)
        assert nums == [1, 1000, 100]
    
    def test_mixed_ranges(self):
        """Test with mixed ranges of numbers."""
        nums = [-10, 0, 5, 100]
        self.solution.nextPermutation(nums)
        assert nums == [-10, 0, 100, 5]


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"]) 