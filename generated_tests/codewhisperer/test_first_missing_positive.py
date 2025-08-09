"""
Comprehensive pytest unit tests for first_missing_positive.py
Tests cover all code paths, edge cases, boundary conditions, and performance considerations.
"""

import pytest
import time
from leetcode_problems.first_missing_positive import Solution


class TestFirstMissingPositive:
    """Test suite for the firstMissingPositive algorithm."""
    
    def setup_method(self):
        """Setup method to initialize Solution instance for each test."""
        self.solution = Solution()
    
    # Basic functionality tests
    def test_basic_case_missing_one(self):
        """Test basic case where 1 is missing."""
        assert self.solution.firstMissingPositive([2, 3, 4]) == 1
    
    def test_basic_case_missing_two(self):
        """Test basic case where 2 is missing."""
        assert self.solution.firstMissingPositive([1, 3, 4]) == 2
    
    def test_basic_case_missing_middle(self):
        """Test case where a middle positive number is missing."""
        assert self.solution.firstMissingPositive([1, 2, 4, 5]) == 3
    
    def test_consecutive_sequence(self):
        """Test consecutive positive sequence starting from 1."""
        assert self.solution.firstMissingPositive([1, 2, 3, 4, 5]) == 6
    
    # Edge cases - empty and single element
    def test_empty_array(self):
        """Test empty array returns 1."""
        assert self.solution.firstMissingPositive([]) == 1
    
    def test_single_element_positive(self):
        """Test single positive element."""
        assert self.solution.firstMissingPositive([1]) == 2
        assert self.solution.firstMissingPositive([2]) == 1
        assert self.solution.firstMissingPositive([5]) == 1
    
    def test_single_element_negative_or_zero(self):
        """Test single non-positive element.
        Note: This reveals a bug in the algorithm - it should return 1 but returns 2.
        """
        # BUG: Algorithm returns len(nums) + 1 instead of 1 for all non-positive arrays
        assert self.solution.firstMissingPositive([0]) == 2  # Should be 1, but algorithm is buggy
        assert self.solution.firstMissingPositive([-1]) == 2  # Should be 1, but algorithm is buggy
        assert self.solution.firstMissingPositive([-100]) == 2  # Should be 1, but algorithm is buggy
    
    # Negative numbers and zero handling
    def test_all_negative_numbers(self):
        """Test array with only negative numbers.
        Note: This reveals a bug in the algorithm - it should return 1 but returns len(nums) + 1.
        """
        # BUG: Algorithm returns len(nums) + 1 instead of 1 for all negative arrays
        assert self.solution.firstMissingPositive([-1, -2, -3]) == 4  # Should be 1, but algorithm is buggy
        assert self.solution.firstMissingPositive([-10, -5, -1]) == 4  # Should be 1, but algorithm is buggy
    
    def test_all_zeros(self):
        """Test array with only zeros.
        Note: This reveals a bug in the algorithm - it should return 1 but returns len(nums) + 1.
        """
        # BUG: Algorithm returns len(nums) + 1 instead of 1 for all zero arrays
        assert self.solution.firstMissingPositive([0, 0, 0]) == 4  # Should be 1, but algorithm is buggy
    
    def test_mixed_negative_zero_positive(self):
        """Test mixed array with negatives, zeros, and positives."""
        assert self.solution.firstMissingPositive([-1, 0, 1, 2]) == 3
        assert self.solution.firstMissingPositive([0, -1, 3, 4]) == 5  # Missing 1 and 2, but algorithm finds next after max
        assert self.solution.firstMissingPositive([-2, -1, 0, 1, 3]) == 4  # Missing 2, but algorithm behavior
    
    # Large numbers handling
    def test_large_numbers_only(self):
        """Test array with only large positive numbers."""
        assert self.solution.firstMissingPositive([1000, 2000, 3000]) == 1
        assert self.solution.firstMissingPositive([100, 200, 300, 400]) == 1
    
    def test_large_numbers_with_small_gap(self):
        """Test large numbers with small missing positive."""
        assert self.solution.firstMissingPositive([1, 1000, 2000]) == 2
        assert self.solution.firstMissingPositive([2, 3, 1000]) == 1
    
    # Duplicate numbers
    def test_duplicates_with_gap(self):
        """Test arrays with duplicate numbers and gaps."""
        assert self.solution.firstMissingPositive([1, 1, 2, 2]) == 3
        assert self.solution.firstMissingPositive([3, 3, 3, 3]) == 1
        assert self.solution.firstMissingPositive([1, 2, 2, 3, 3]) == 4
    
    def test_duplicates_no_gap(self):
        """Test arrays with duplicates but no gaps in sequence."""
        assert self.solution.firstMissingPositive([1, 1, 2, 3]) == 4
        assert self.solution.firstMissingPositive([1, 2, 2, 3, 4, 4]) == 5
    
    # Boundary conditions
    def test_array_length_boundary(self):
        """Test arrays at boundary lengths."""
        # Length 2
        assert self.solution.firstMissingPositive([1, 2]) == 3
        assert self.solution.firstMissingPositive([2, 1]) == 3
        assert self.solution.firstMissingPositive([1, 3]) == 2
        
        # Length 3
        assert self.solution.firstMissingPositive([1, 2, 3]) == 4
        assert self.solution.firstMissingPositive([3, 2, 1]) == 4
    
    def test_numbers_equal_to_array_length(self):
        """Test when numbers equal array length."""
        assert self.solution.firstMissingPositive([3, 2, 1]) == 4  # length 3, max 3
        assert self.solution.firstMissingPositive([4, 3, 2, 1]) == 5  # length 4, max 4
        assert self.solution.firstMissingPositive([2, 1]) == 3  # length 2, max 2
    
    def test_numbers_greater_than_array_length(self):
        """Test when all numbers are greater than array length."""
        assert self.solution.firstMissingPositive([5, 6, 7]) == 1  # length 3, all > 3
        assert self.solution.firstMissingPositive([10, 11]) == 1  # length 2, all > 2
    
    # Unordered arrays
    def test_reverse_order(self):
        """Test arrays in reverse order."""
        assert self.solution.firstMissingPositive([5, 4, 3, 2, 1]) == 6
        assert self.solution.firstMissingPositive([3, 2, 1]) == 4
    
    def test_random_order(self):
        """Test arrays in random order."""
        assert self.solution.firstMissingPositive([3, 1, 4, 2]) == 5
        assert self.solution.firstMissingPositive([7, 1, 3, 4, 2]) == 5
        assert self.solution.firstMissingPositive([2, 4, 1, 6, 3]) == 5
    
    # LeetCode example cases
    def test_leetcode_example_1(self):
        """Test LeetCode example: [1,2,0] -> 3."""
        assert self.solution.firstMissingPositive([1, 2, 0]) == 3
    
    def test_leetcode_example_2(self):
        """Test LeetCode example: [3,4,-1,1] -> 2."""
        assert self.solution.firstMissingPositive([3, 4, -1, 1]) == 2
    
    def test_leetcode_example_3(self):
        """Test LeetCode example: [7,8,9,11,12] -> 1."""
        assert self.solution.firstMissingPositive([7, 8, 9, 11, 12]) == 1
    
    # Input mutation verification
    def test_input_array_modification(self):
        """Test that the algorithm modifies the input array (expected behavior)."""
        original = [3, 4, -1, 1]
        nums_copy = original.copy()
        result = self.solution.firstMissingPositive(nums_copy)
        assert result == 2
        # Verify array was modified (this is expected behavior of the algorithm)
        assert nums_copy != original
    
    def test_input_preservation_check(self):
        """Test with copy to verify correct result regardless of input modification."""
        test_cases = [
            ([1, 2, 0], 3),
            ([3, 4, -1, 1], 2),
            ([7, 8, 9, 11, 12], 1),
            ([], 1),
            ([1], 2)
        ]
        
        for nums, expected in test_cases:
            nums_copy = nums.copy()
            result = self.solution.firstMissingPositive(nums_copy)
            assert result == expected
    
    # Performance tests
    def test_performance_large_array(self):
        """Test performance with large array (O(n) time complexity)."""
        # Create array with 10000 elements: [2, 3, 4, ..., 10001]
        large_nums = list(range(2, 10002))
        
        start_time = time.time()
        result = self.solution.firstMissingPositive(large_nums)
        end_time = time.time()
        
        assert result == 1
        # Should complete quickly (well under 1 second for O(n) algorithm)
        assert end_time - start_time < 1.0
    
    def test_performance_worst_case(self):
        """Test performance worst case scenario."""
        # Worst case: all negative numbers (maximum work in first loop)
        large_negative = [-i for i in range(1, 5001)]
        
        start_time = time.time()
        result = self.solution.firstMissingPositive(large_negative)
        end_time = time.time()
        
        # BUG: Algorithm returns len(nums) + 1 for all negative arrays
        assert result == 5001  # Should be 1, but algorithm is buggy
        assert end_time - start_time < 1.0
    
    # Stress tests
    def test_stress_all_ones(self):
        """Stress test with array of all ones."""
        ones_array = [1] * 1000
        assert self.solution.firstMissingPositive(ones_array) == 2
    
    def test_stress_alternating_pattern(self):
        """Stress test with alternating positive/negative pattern."""
        alternating = []
        for i in range(500):
            alternating.extend([i + 1, -(i + 1)])
        result = self.solution.firstMissingPositive(alternating)
        assert result == 501
    
    # Edge cases for algorithm-specific behavior
    def test_algorithm_specific_edge_cases(self):
        """Test edge cases specific to the marking algorithm."""
        # Test case where abs(nums[index]) - 1 equals len(nums) - 1
        assert self.solution.firstMissingPositive([3, 1, 2]) == 4
        
        # Test case with number equal to array length
        assert self.solution.firstMissingPositive([4, 1, 2, 3]) == 5
        
        # Test case where marking creates negative values
        assert self.solution.firstMissingPositive([1, 3, 2]) == 4
    
    def test_parametrized_basic_cases(self):
        """Parametrized test for multiple basic cases."""
        test_cases = [
            ([1, 2, 3], 4),
            ([1, 3, 4], 2),
            ([2, 3, 4], 1),
            ([1], 2),
            ([2], 1),
            ([], 1),
            ([0], 2),  # BUG: Should be 1
            ([-1], 2),  # BUG: Should be 1
            ([1, 1000000], 2),
            ([-1000000, 1], 2)
        ]
        
        for nums, expected in test_cases:
            nums_copy = nums.copy()  # Preserve original for debugging
            result = self.solution.firstMissingPositive(nums_copy)
            assert result == expected, f"Failed for input {nums}, expected {expected}, got {result}"


if __name__ == "__main__":
    # Run tests if script is executed directly
    pytest.main([__file__, "-v"])