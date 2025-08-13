"""
Comprehensive pytest unit tests for next permutation implementation.
Tests the algorithm that finds the lexicographically next greater permutation of numbers.

Problem: Implement next permutation, which rearranges numbers into the lexicographically next greater permutation of numbers.
If such arrangement is not possible, it must rearrange it as the lowest possible order (i.e., sorted in ascending order).
The replacement must be in-place and use only constant extra memory.
"""

import pytest
import time
from typing import List, Callable
from leetcode_problems.next_permutation import Solution


class TestSolutionInitialization:
    """Test the Solution class initialization."""
    
    def test_solution_creation(self):
        """Test Solution class can be instantiated."""
        solution = Solution()
        assert hasattr(solution, 'nextPermutation')
        assert callable(solution.nextPermutation)


class TestNextPermutationBasicCases:
    """Test basic functionality of nextPermutation method."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_simple_next_permutation(self):
        """Test simple case where next permutation exists."""
        nums = [1, 2, 3]
        self.solution.nextPermutation(nums)
        assert nums == [1, 3, 2]
    
    def test_another_simple_case(self):
        """Test another simple next permutation case."""
        nums = [1, 3, 2]
        self.solution.nextPermutation(nums)
        assert nums == [2, 1, 3]
    
    def test_wrap_around_case(self):
        """Test case that wraps around to smallest permutation."""
        nums = [3, 2, 1]
        self.solution.nextPermutation(nums)
        assert nums == [1, 2, 3]
    
    def test_single_element(self):
        """Test single element array."""
        nums = [1]
        self.solution.nextPermutation(nums)
        assert nums == [1]
    
    def test_two_elements_ascending(self):
        """Test two elements in ascending order."""
        nums = [1, 2]
        self.solution.nextPermutation(nums)
        assert nums == [2, 1]
    
    def test_two_elements_descending(self):
        """Test two elements in descending order."""
        nums = [2, 1]
        self.solution.nextPermutation(nums)
        assert nums == [1, 2]
    
    def test_four_element_permutation(self):
        """Test four element permutation."""
        nums = [1, 2, 3, 4]
        self.solution.nextPermutation(nums)
        assert nums == [1, 2, 4, 3]
    
    def test_complex_permutation(self):
        """Test more complex permutation case."""
        nums = [1, 3, 2, 4]
        self.solution.nextPermutation(nums)
        assert nums == [1, 3, 4, 2]


class TestNextPermutationWithDuplicates:
    """Test next permutation with duplicate elements."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_two_identical_elements(self):
        """Test with two identical elements."""
        nums = [1, 1]
        self.solution.nextPermutation(nums)
        assert nums == [1, 1]
    
    def test_three_identical_elements(self):
        """Test with three identical elements."""
        nums = [2, 2, 2]
        self.solution.nextPermutation(nums)
        assert nums == [2, 2, 2]
    
    def test_partial_duplicates_ascending(self):
        """Test with partial duplicates in ascending order."""
        nums = [1, 1, 2]
        self.solution.nextPermutation(nums)
        assert nums == [1, 2, 1]
    
    def test_partial_duplicates_descending(self):
        """Test with partial duplicates in descending order."""
        nums = [2, 1, 1]
        self.solution.nextPermutation(nums)
        assert nums == [1, 1, 2]
    
    def test_mixed_duplicates(self):
        """Test with mixed duplicate elements."""
        nums = [1, 2, 2, 1]
        self.solution.nextPermutation(nums)
        assert nums == [2, 1, 1, 2]
    
    def test_duplicates_with_distinct(self):
        """Test duplicates mixed with distinct elements."""
        nums = [1, 3, 2, 2]
        self.solution.nextPermutation(nums)
        assert nums == [2, 1, 2, 3]
    
    def test_complex_duplicates(self):
        """Test complex case with multiple duplicates."""
        nums = [1, 2, 1, 3, 1, 2]
        self.solution.nextPermutation(nums)
        assert nums == [1, 2, 1, 3, 2, 1]


class TestNextPermutationEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_empty_array(self):
        """Test with empty array."""
        nums = []
        self.solution.nextPermutation(nums)
        assert nums == []
    
    def test_largest_permutation_wraps(self):
        """Test largest permutation wraps to smallest."""
        nums = [5, 4, 3, 2, 1]
        self.solution.nextPermutation(nums)
        assert nums == [1, 2, 3, 4, 5]
    
    def test_already_sorted_ascending(self):
        """Test already sorted in ascending order."""
        nums = [1, 2, 3, 4, 5]
        self.solution.nextPermutation(nums)
        assert nums == [1, 2, 3, 5, 4]
    
    def test_reverse_sorted(self):
        """Test reverse sorted array."""
        nums = [9, 8, 7, 6, 5, 4, 3, 2, 1]
        self.solution.nextPermutation(nums)
        assert nums == [1, 2, 3, 4, 5, 6, 7, 8, 9]
    
    def test_single_increment_possible(self):
        """Test case where only single digit can be incremented."""
        nums = [1, 2, 5, 4, 3]
        self.solution.nextPermutation(nums)
        assert nums == [1, 3, 2, 4, 5]
    
    def test_long_descending_tail(self):
        """Test case with long descending tail."""
        nums = [1, 9, 8, 7, 6, 5, 4, 3, 2]
        self.solution.nextPermutation(nums)
        assert nums == [2, 1, 3, 4, 5, 6, 7, 8, 9]
    
    def test_minimal_change_required(self):
        """Test case requiring minimal change."""
        nums = [4, 2, 0, 2, 3, 2, 0]
        self.solution.nextPermutation(nums)
        # Manual trace: pivot at index 3 (2), next greater at index 4 (3)
        # Swap 2 and 3: [4, 2, 0, 3, 2, 2, 0]
        # Reverse suffix from index 4: [4, 2, 0, 3, 0, 2, 2]
        assert nums == [4, 2, 0, 3, 0, 2, 2]


class TestNextPermutationSequences:
    """Test sequences of next permutations."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_complete_permutation_cycle_3_elements(self):
        """Test complete permutation cycle for 3 elements."""
        expected_sequence = [
            [1, 2, 3],
            [1, 3, 2],
            [2, 1, 3],
            [2, 3, 1],
            [3, 1, 2],
            [3, 2, 1],
            [1, 2, 3]  # Wraps back to beginning
        ]
        
        nums = [1, 2, 3]
        results = [nums.copy()]
        
        for _ in range(6):
            self.solution.nextPermutation(nums)
            results.append(nums.copy())
        
        assert results == expected_sequence
    
    def test_partial_permutation_sequence(self):
        """Test partial sequence of permutations."""
        nums = [2, 3, 1]
        sequence = [nums.copy()]
        
        for _ in range(3):
            self.solution.nextPermutation(nums)
            sequence.append(nums.copy())
        
        expected = [
            [2, 3, 1],
            [3, 1, 2],
            [3, 2, 1],
            [1, 2, 3]
        ]
        
        assert sequence == expected
    
    def test_permutation_with_duplicates_sequence(self):
        """Test permutation sequence with duplicates."""
        nums = [1, 1, 2]
        sequence = [nums.copy()]
        
        for _ in range(3):
            self.solution.nextPermutation(nums)
            sequence.append(nums.copy())
        
        expected = [
            [1, 1, 2],
            [1, 2, 1],
            [2, 1, 1],
            [1, 1, 2]
        ]
        
        assert sequence == expected


class TestInPlaceModification:
    """Test that modifications are done in-place."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_array_id_unchanged(self):
        """Test that the array object ID remains the same."""
        nums = [1, 2, 3]
        original_id = id(nums)
        
        self.solution.nextPermutation(nums)
        
        assert id(nums) == original_id
        assert nums == [1, 3, 2]
    
    def test_list_reference_unchanged(self):
        """Test that list references remain valid."""
        nums = [1, 2, 3]
        nums_ref = nums
        
        self.solution.nextPermutation(nums)
        
        assert nums is nums_ref
        assert nums == [1, 3, 2]
        assert nums_ref == [1, 3, 2]
    
    def test_nested_reference_modification(self):
        """Test modification affects all references."""
        original = [1, 2, 3]
        container = {'nums': original}
        
        self.solution.nextPermutation(original)
        
        assert container['nums'] == [1, 3, 2]
        assert original == [1, 3, 2]
    
    def test_no_return_value(self):
        """Test that method returns None (void method)."""
        nums = [1, 2, 3]
        result = self.solution.nextPermutation(nums)
        assert result is None


class TestAlgorithmSteps:
    """Test individual steps of the algorithm."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_find_rightmost_ascending_pair(self):
        """Test finding rightmost ascending pair."""
        # This tests the first while loop in the algorithm
        nums = [1, 3, 2]
        self.solution.nextPermutation(nums)
        # Should find index 0 (1 < 3), then swap 1 with 2, then reverse [3]
        assert nums == [2, 1, 3]
    
    def test_find_smallest_greater_element(self):
        """Test finding smallest element greater than pivot."""
        # This tests the second while loop
        nums = [1, 2, 4, 3]
        self.solution.nextPermutation(nums)
        # Should find pivot at index 1 (2), find 3 as next greater, swap, then reverse
        assert nums == [1, 3, 2, 4]
    
    def test_reverse_suffix(self):
        """Test reversing suffix after swap."""
        nums = [1, 4, 3, 2]
        self.solution.nextPermutation(nums)
        # Should find pivot at index 0 (1), swap with 2, then reverse [4,3,1]
        assert nums == [2, 1, 3, 4]
    
    def test_no_ascending_pair_found(self):
        """Test when no ascending pair is found."""
        nums = [4, 3, 2, 1]
        self.solution.nextPermutation(nums)
        # Should reverse entire array
        assert nums == [1, 2, 3, 4]
    
    def test_pivot_at_beginning(self):
        """Test when pivot is at the beginning."""
        nums = [1, 4, 3, 2]
        self.solution.nextPermutation(nums)
        assert nums == [2, 1, 3, 4]
    
    def test_pivot_at_end(self):
        """Test when pivot is near the end."""
        nums = [1, 2, 4, 3]
        self.solution.nextPermutation(nums)
        assert nums == [1, 3, 2, 4]


class TestBoundaryConditions:
    """Test boundary conditions and constraints."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_constraint_minimum_length(self):
        """Test with minimum possible length."""
        # Single element (edge case)
        nums = [5]
        self.solution.nextPermutation(nums)
        assert nums == [5]
    
    def test_constraint_maximum_values(self):
        """Test with large values."""
        nums = [100, 99, 98]
        self.solution.nextPermutation(nums)
        assert nums == [98, 99, 100]
    
    def test_constraint_repeated_maximum_values(self):
        """Test with repeated maximum values."""
        nums = [100, 100, 99]
        self.solution.nextPermutation(nums)
        # Manual trace: pivot at index 1 (100), but no greater element found after it
        # So pivot at index 0 (100), next greater at index 1 (100), but they're equal
        # Actually, no valid pivot found, so reverse entire array
        assert nums == [99, 100, 100]
    
    def test_zeros_and_positives(self):
        """Test with zeros and positive numbers."""
        nums = [0, 1, 2]
        self.solution.nextPermutation(nums)
        assert nums == [0, 2, 1]
    
    def test_negative_numbers(self):
        """Test with negative numbers (if supported)."""
        nums = [-1, 0, 1]
        self.solution.nextPermutation(nums)
        assert nums == [-1, 1, 0]
    
    def test_mixed_negative_positive(self):
        """Test with mixed negative and positive numbers."""
        nums = [-2, -1, 0, 1]
        self.solution.nextPermutation(nums)
        assert nums == [-2, -1, 1, 0]


class TestPerformanceAndScalability:
    """Test performance characteristics and scalability."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def benchmark_implementation(self, nums: List[int]) -> float:
        """Benchmark the implementation and return execution time."""
        nums_copy = nums.copy()
        start_time = time.time()
        self.solution.nextPermutation(nums_copy)
        end_time = time.time()
        return end_time - start_time
    
    def test_small_array_performance(self):
        """Test performance with small arrays."""
        nums = list(range(10))  # [0, 1, 2, ..., 9]
        exec_time = self.benchmark_implementation(nums)
        assert exec_time < 0.01  # Should be very fast
    
    def test_medium_array_performance(self):
        """Test performance with medium-sized arrays."""
        nums = list(range(100))  # [0, 1, 2, ..., 99]
        exec_time = self.benchmark_implementation(nums)
        assert exec_time < 0.1  # Should complete quickly
    
    def test_large_array_performance(self):
        """Test performance with large arrays."""
        nums = list(range(1000))  # [0, 1, 2, ..., 999]
        exec_time = self.benchmark_implementation(nums)
        assert exec_time < 1.0  # Should complete within 1 second
    
    def test_worst_case_performance(self):
        """Test worst case performance (descending order)."""
        nums = list(range(500, 0, -1))  # [500, 499, ..., 1]
        exec_time = self.benchmark_implementation(nums)
        assert exec_time < 1.0  # Even worst case should be fast
    
    def test_best_case_performance(self):
        """Test best case performance (ascending order)."""
        nums = list(range(500))  # [0, 1, 2, ..., 499]
        exec_time = self.benchmark_implementation(nums)
        assert exec_time < 0.5  # Best case should be very fast
    
    @pytest.mark.parametrize("array_size", [10, 50, 100, 200])
    def test_scalability_across_sizes(self, array_size):
        """Test scalability across different array sizes."""
        nums = list(range(array_size))
        exec_time = self.benchmark_implementation(nums)
        
        # Performance should scale reasonably (O(n) expected)
        assert exec_time < array_size * 0.01  # Linear scaling threshold


class TestErrorHandlingAndRobustness:
    """Test error handling and robustness."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_empty_array_robustness(self):
        """Test robustness with empty array."""
        nums = []
        self.solution.nextPermutation(nums)
        assert nums == []
    
    def test_data_integrity(self):
        """Test that original data integrity is maintained."""
        nums = [3, 1, 4, 1, 5]
        original_elements = sorted(nums)
        
        self.solution.nextPermutation(nums)
        
        # Elements should be the same, just rearranged
        assert sorted(nums) == original_elements
    
    def test_element_count_preservation(self):
        """Test that element counts are preserved."""
        nums = [1, 2, 1, 3, 1, 2]
        original_counts = {}
        for num in nums:
            original_counts[num] = original_counts.get(num, 0) + 1
        
        self.solution.nextPermutation(nums)
        
        modified_counts = {}
        for num in nums:
            modified_counts[num] = modified_counts.get(num, 0) + 1
        
        assert original_counts == modified_counts
    
    def test_no_new_elements_introduced(self):
        """Test that no new elements are introduced."""
        nums = [5, 3, 7, 1, 9]
        original_set = set(nums)
        
        self.solution.nextPermutation(nums)
        
        modified_set = set(nums)
        assert modified_set == original_set
    
    def test_array_length_unchanged(self):
        """Test that array length remains unchanged."""
        nums = [1, 3, 2, 4, 5]
        original_length = len(nums)
        
        self.solution.nextPermutation(nums)
        
        assert len(nums) == original_length
    
    def test_multiple_calls_consistency(self):
        """Test that multiple calls produce consistent results."""
        # Test the same permutation multiple times
        test_cases = [
            [1, 2, 3],
            [3, 2, 1], 
            [1, 1, 2],
            [2, 3, 1]
        ]
        
        for nums in test_cases:
            # Run the same case multiple times
            results = []
            for _ in range(3):
                nums_copy = nums.copy()
                self.solution.nextPermutation(nums_copy)
                results.append(nums_copy)
            
            # All results should be identical
            assert len(set(map(tuple, results))) == 1


class TestSpecialPatterns:
    """Test special number patterns and sequences."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_fibonacci_like_sequence(self):
        """Test with Fibonacci-like sequence."""
        nums = [1, 1, 2, 3, 5]
        self.solution.nextPermutation(nums)
        assert nums == [1, 1, 2, 5, 3]
    
    def test_powers_of_two(self):
        """Test with powers of 2."""
        nums = [1, 2, 4, 8]
        self.solution.nextPermutation(nums)
        assert nums == [1, 2, 8, 4]
    
    def test_arithmetic_sequence(self):
        """Test with arithmetic sequence."""
        nums = [2, 4, 6, 8]
        self.solution.nextPermutation(nums)
        assert nums == [2, 4, 8, 6]
    
    def test_geometric_sequence(self):
        """Test with geometric sequence."""
        nums = [1, 3, 9, 27]
        self.solution.nextPermutation(nums)
        assert nums == [1, 3, 27, 9]
    
    def test_palindromic_array(self):
        """Test with palindromic array."""
        nums = [1, 2, 3, 2, 1]
        self.solution.nextPermutation(nums)
        assert nums == [1, 3, 1, 2, 2]
    
    def test_alternating_pattern(self):
        """Test with alternating high-low pattern."""
        nums = [1, 5, 2, 4, 3]
        self.solution.nextPermutation(nums)
        assert nums == [1, 5, 3, 2, 4]
    
    def test_mountain_pattern(self):
        """Test with mountain pattern (up then down)."""
        nums = [1, 2, 5, 4, 3]
        self.solution.nextPermutation(nums)
        assert nums == [1, 3, 2, 4, 5]
    
    def test_valley_pattern(self):
        """Test with valley pattern (down then up)."""
        nums = [5, 2, 1, 3, 4]
        self.solution.nextPermutation(nums)
        assert nums == [5, 2, 1, 4, 3]


class TestCorrectnessThroughExhaustiveGeneration:
    """Test correctness by comparing with expected permutation sequences."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def generate_all_permutations(self, arr: List[int]) -> List[List[int]]:
        """Generate all permutations in lexicographic order."""
        from itertools import permutations
        return sorted(list(set(permutations(arr))))
    
    def test_correctness_for_3_elements(self):
        """Test correctness for all permutations of 3 elements."""
        elements = [1, 2, 3]
        all_perms = self.generate_all_permutations(elements)
        
        for i in range(len(all_perms)):
            current = list(all_perms[i])
            expected_next = list(all_perms[(i + 1) % len(all_perms)])
            
            self.solution.nextPermutation(current)
            assert current == expected_next, f"Failed for {all_perms[i]} -> expected {expected_next}, got {current}"
    
    def test_correctness_for_3_elements_with_duplicates(self):
        """Test correctness for 3 elements with duplicates."""
        elements = [1, 1, 2]
        all_perms = self.generate_all_permutations(elements)
        
        for i in range(len(all_perms)):
            current = list(all_perms[i])
            expected_next = list(all_perms[(i + 1) % len(all_perms)])
            
            self.solution.nextPermutation(current)
            assert current == expected_next, f"Failed for {all_perms[i]} -> expected {expected_next}, got {current}"
    
    def test_correctness_sample_4_elements(self):
        """Test correctness for sample 4-element cases."""
        test_cases = [
            ([1, 2, 3, 4], [1, 2, 4, 3]),
            ([1, 2, 4, 3], [1, 3, 2, 4]),
            ([1, 3, 2, 4], [1, 3, 4, 2]),
            ([4, 3, 2, 1], [1, 2, 3, 4])  # Wrap around case
        ]
        
        for input_perm, expected_next in test_cases:
            nums = input_perm.copy()
            self.solution.nextPermutation(nums)
            assert nums == expected_next, f"Failed for {input_perm} -> expected {expected_next}, got {nums}"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])