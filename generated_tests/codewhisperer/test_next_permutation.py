"""
Comprehensive pytest unit tests for next_permutation.py

Tests cover:
- All code paths and edge cases
- Boundary conditions
- Performance considerations
- Error handling validation
- Algorithm correctness validation
"""

import pytest
import time
from typing import List
from leetcode_problems.next_permutation import Solution


class TestNextPermutation:
    """Test suite for next permutation algorithm."""
    
    def setup_method(self):
        """Setup method to create Solution instance for each test."""
        self.solution = Solution()
    
    def test_basic_next_permutation_case_1(self):
        """Test basic next permutation: [1,2,3] -> [1,3,2]."""
        nums = [1, 2, 3]
        self.solution.nextPermutation(nums)
        assert nums == [1, 3, 2]
    
    def test_basic_next_permutation_case_2(self):
        """Test basic next permutation: [3,2,1] -> [1,2,3]."""
        nums = [3, 2, 1]
        self.solution.nextPermutation(nums)
        assert nums == [1, 2, 3]
    
    def test_basic_next_permutation_case_3(self):
        """Test basic next permutation: [1,1,5] -> [1,5,1]."""
        nums = [1, 1, 5]
        self.solution.nextPermutation(nums)
        assert nums == [1, 5, 1]
    
    def test_single_element_array(self):
        """Test edge case: single element array."""
        nums = [1]
        self.solution.nextPermutation(nums)
        assert nums == [1]
    
    def test_two_element_ascending(self):
        """Test two elements in ascending order: [1,2] -> [2,1]."""
        nums = [1, 2]
        self.solution.nextPermutation(nums)
        assert nums == [2, 1]
    
    def test_two_element_descending(self):
        """Test two elements in descending order: [2,1] -> [1,2]."""
        nums = [2, 1]
        self.solution.nextPermutation(nums)
        assert nums == [1, 2]
    
    def test_two_identical_elements(self):
        """Test two identical elements: [1,1] -> [1,1]."""
        nums = [1, 1]
        self.solution.nextPermutation(nums)
        assert nums == [1, 1]
    
    def test_already_largest_permutation(self):
        """Test largest permutation wraps to smallest: [3,2,1] -> [1,2,3]."""
        nums = [3, 2, 1]
        self.solution.nextPermutation(nums)
        assert nums == [1, 2, 3]
    
    def test_already_largest_with_duplicates(self):
        """Test largest permutation with duplicates: [3,3,1] -> [1,3,3]."""
        nums = [3, 3, 1]
        self.solution.nextPermutation(nums)
        assert nums == [1, 3, 3]
    
    def test_all_identical_elements(self):
        """Test all identical elements remain unchanged."""
        nums = [2, 2, 2, 2]
        self.solution.nextPermutation(nums)
        assert nums == [2, 2, 2, 2]
    
    def test_complex_permutation_case_1(self):
        """Test complex case: [1,2,3,4] -> [1,2,4,3]."""
        nums = [1, 2, 3, 4]
        self.solution.nextPermutation(nums)
        assert nums == [1, 2, 4, 3]
    
    def test_complex_permutation_case_2(self):
        """Test complex case: [1,3,2,4] -> [1,3,4,2]."""
        nums = [1, 3, 2, 4]
        self.solution.nextPermutation(nums)
        assert nums == [1, 3, 4, 2]
    
    def test_complex_permutation_case_3(self):
        """Test complex case: [1,4,3,2] -> [2,1,3,4]."""
        nums = [1, 4, 3, 2]
        self.solution.nextPermutation(nums)
        assert nums == [2, 1, 3, 4]
    
    def test_with_duplicates_case_1(self):
        """Test permutation with duplicates: [1,3,2,2] -> [2,1,2,3]."""
        nums = [1, 3, 2, 2]
        self.solution.nextPermutation(nums)
        assert nums == [2, 1, 2, 3]
    
    def test_with_duplicates_case_2(self):
        """Test permutation with duplicates: [2,3,1,1] -> [3,1,1,2]."""
        nums = [2, 3, 1, 1]
        self.solution.nextPermutation(nums)
        assert nums == [3, 1, 1, 2]
    
    def test_with_duplicates_case_3(self):
        """Test permutation with duplicates: [1,2,2,3] -> [1,2,3,2]."""
        nums = [1, 2, 2, 3]
        self.solution.nextPermutation(nums)
        assert nums == [1, 2, 3, 2]
    
    def test_negative_numbers(self):
        """Test with negative numbers: [-1,0,1] -> [-1,1,0]."""
        nums = [-1, 0, 1]
        self.solution.nextPermutation(nums)
        assert nums == [-1, 1, 0]
    
    def test_mixed_positive_negative(self):
        """Test mixed positive and negative: [-2,-1,1,2] -> [-2,-1,2,1]."""
        nums = [-2, -1, 1, 2]
        self.solution.nextPermutation(nums)
        assert nums == [-2, -1, 2, 1]
    
    def test_all_negative_numbers(self):
        """Test all negative numbers: [-3,-2,-1] -> [-3,-1,-2]."""
        nums = [-3, -2, -1]
        self.solution.nextPermutation(nums)
        assert nums == [-3, -1, -2]
    
    def test_zero_included(self):
        """Test array with zero: [0,1,2] -> [0,2,1]."""
        nums = [0, 1, 2]
        self.solution.nextPermutation(nums)
        assert nums == [0, 2, 1]
    
    def test_large_numbers(self):
        """Test with large numbers within typical constraints."""
        nums = [100, 200, 300]
        self.solution.nextPermutation(nums)
        assert nums == [100, 300, 200]
    
    def test_in_place_modification(self):
        """Test that function modifies array in-place."""
        nums = [1, 2, 3]
        original_id = id(nums)
        self.solution.nextPermutation(nums)
        assert id(nums) == original_id
        assert nums == [1, 3, 2]
    
    def test_no_return_value(self):
        """Test that function returns None (void function)."""
        nums = [1, 2, 3]
        result = self.solution.nextPermutation(nums)
        assert result is None
    
    def test_empty_array_handling(self):
        """Test edge case: empty array."""
        nums = []
        # Should not crash
        self.solution.nextPermutation(nums)
        assert nums == []
    
    def test_algorithm_correctness_sequence(self):
        """Test algorithm correctness by generating sequence of permutations."""
        nums = [1, 2, 3]
        expected_sequence = [
            [1, 2, 3],
            [1, 3, 2],
            [2, 1, 3],
            [2, 3, 1],
            [3, 1, 2],
            [3, 2, 1],
            [1, 2, 3]  # Wraps back to first
        ]
        
        for i in range(len(expected_sequence) - 1):
            assert nums == expected_sequence[i]
            self.solution.nextPermutation(nums)
    
    def test_lexicographic_ordering(self):
        """Test that next permutation is lexicographically next."""
        test_cases = [
            ([1, 2, 3], [1, 3, 2]),
            ([1, 3, 2], [2, 1, 3]),
            ([2, 1, 3], [2, 3, 1]),
            ([2, 3, 1], [3, 1, 2]),
            ([3, 1, 2], [3, 2, 1]),
        ]
        
        for input_nums, expected in test_cases:
            nums = input_nums.copy()
            self.solution.nextPermutation(nums)
            assert nums == expected, f"Failed for {input_nums}: got {nums}, expected {expected}"
    
    def test_pivot_finding_edge_cases(self):
        """Test edge cases for pivot finding logic."""
        # Case where no pivot exists (descending order)
        nums = [4, 3, 2, 1]
        self.solution.nextPermutation(nums)
        assert nums == [1, 2, 3, 4]
        
        # Case where pivot is at beginning
        nums = [1, 3, 2]
        self.solution.nextPermutation(nums)
        assert nums == [2, 1, 3]
        
        # Case where pivot is in middle
        nums = [1, 2, 4, 3]
        self.solution.nextPermutation(nums)
        assert nums == [1, 3, 2, 4]
    
    def test_successor_finding_edge_cases(self):
        """Test edge cases for successor finding logic."""
        # Multiple candidates for successor
        nums = [1, 2, 3, 3, 2]
        self.solution.nextPermutation(nums)
        assert nums == [1, 3, 2, 2, 3]
        
        # Successor at the end
        nums = [1, 2, 3]
        self.solution.nextPermutation(nums)
        assert nums == [1, 3, 2]


class TestPerformance:
    """Performance tests for next permutation algorithm."""
    
    def setup_method(self):
        """Setup method to create Solution instance."""
        self.solution = Solution()
    
    def test_performance_large_array(self):
        """Test performance with large array."""
        # Create array of size 1000
        nums = list(range(1000))
        
        start_time = time.perf_counter()
        self.solution.nextPermutation(nums)
        end_time = time.perf_counter()
        
        duration = end_time - start_time
        assert duration < 0.1, f"Algorithm took too long: {duration:.4f}s"
    
    def test_linear_time_complexity(self):
        """Test that algorithm has linear time complexity."""
        sizes = [100, 200, 400]
        times = []
        
        for size in sizes:
            nums = list(range(size))
            
            start_time = time.perf_counter()
            self.solution.nextPermutation(nums)
            end_time = time.perf_counter()
            
            times.append(end_time - start_time)
        
        # Check that time scales roughly linearly
        if times[0] > 0:
            ratio = times[2] / times[0]
            assert ratio < 10, f"Algorithm may not be O(n): ratio={ratio:.2f}"
    
    def test_worst_case_performance(self):
        """Test performance in worst case (descending order)."""
        nums = list(range(1000, 0, -1))  # Descending order
        
        start_time = time.perf_counter()
        self.solution.nextPermutation(nums)
        end_time = time.perf_counter()
        
        duration = end_time - start_time
        assert duration < 0.1, f"Worst case took too long: {duration:.4f}s"


class TestErrorHandling:
    """Error handling and edge case tests."""
    
    def setup_method(self):
        """Setup method to create Solution instance."""
        self.solution = Solution()
    
    def test_none_input_handling(self):
        """Test handling of None input."""
        with pytest.raises((TypeError, AttributeError)):
            self.solution.nextPermutation(None)
    
    def test_non_list_input_handling(self):
        """Test handling of non-list input."""
        with pytest.raises((TypeError, AttributeError)):
            self.solution.nextPermutation("123")
    
    def test_non_integer_elements(self):
        """Test handling of non-integer elements."""
        # This should work as algorithm only uses comparison operators
        nums = ['a', 'b', 'c']
        self.solution.nextPermutation(nums)
        assert nums == ['a', 'c', 'b']


class TestBoundaryConditions:
    """Boundary condition tests."""
    
    def setup_method(self):
        """Setup method to create Solution instance."""
        self.solution = Solution()
    
    def test_minimum_array_size(self):
        """Test with minimum possible array sizes."""
        # Size 0
        nums = []
        self.solution.nextPermutation(nums)
        assert nums == []
        
        # Size 1
        nums = [1]
        self.solution.nextPermutation(nums)
        assert nums == [1]
    
    def test_maximum_practical_size(self):
        """Test with reasonably large array size."""
        nums = list(range(100))
        original_length = len(nums)
        
        self.solution.nextPermutation(nums)
        
        # Verify array length unchanged
        assert len(nums) == original_length
        
        # Verify it's a valid permutation
        assert sorted(nums) == list(range(100))
    
    def test_extreme_values(self):
        """Test with extreme integer values."""
        nums = [-2**31, 0, 2**31 - 1]
        self.solution.nextPermutation(nums)
        
        # Should handle extreme values correctly
        assert len(nums) == 3
        assert sorted(nums) == [-2**31, 0, 2**31 - 1]
    
    def test_all_same_extreme_values(self):
        """Test with all same extreme values."""
        nums = [2**31 - 1, 2**31 - 1, 2**31 - 1]
        self.solution.nextPermutation(nums)
        assert nums == [2**31 - 1, 2**31 - 1, 2**31 - 1]


class TestAlgorithmInvariants:
    """Test algorithm invariants and properties."""
    
    def setup_method(self):
        """Setup method to create Solution instance."""
        self.solution = Solution()
    
    def test_permutation_property(self):
        """Test that result is always a permutation of input."""
        test_cases = [
            [1, 2, 3, 4],
            [4, 3, 2, 1],
            [1, 3, 2, 4],
            [2, 1, 4, 3],
            [1, 1, 2, 3],
        ]
        
        for nums in test_cases:
            original_sorted = sorted(nums)
            self.solution.nextPermutation(nums)
            result_sorted = sorted(nums)
            
            assert original_sorted == result_sorted, \
                f"Result is not a permutation of input"
    
    def test_idempotency_of_largest_permutation(self):
        """Test that applying algorithm twice to largest permutation gives expected result."""
        nums = [3, 2, 1]  # Largest permutation
        
        # First application should give smallest permutation
        self.solution.nextPermutation(nums)
        assert nums == [1, 2, 3]
        
        # Second application should give next permutation
        self.solution.nextPermutation(nums)
        assert nums == [1, 3, 2]
    
    def test_monotonic_property(self):
        """Test that algorithm produces lexicographically next permutation."""
        nums = [1, 2, 3]
        results = []
        
        # Generate several permutations
        for _ in range(6):
            results.append(nums.copy())
            self.solution.nextPermutation(nums)
        
        # Verify they are in lexicographic order
        for i in range(len(results) - 1):
            assert results[i] < results[i + 1], \
                f"Permutations not in lexicographic order: {results[i]} >= {results[i+1]}"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])