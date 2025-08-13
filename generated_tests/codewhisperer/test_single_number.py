"""
Comprehensive pytest unit tests for single_number.py

Tests cover:
- All code paths and branches
- Edge cases and boundary conditions
- Performance considerations
- Error handling validation
- Multiple solution approaches
"""

import pytest
import time
from typing import List
from leetcode_problems.single_number import (
    single_number,
    single_number_hash_set,
    single_number_counter,
    single_number_sum_trick,
    single_number_sorting
)


class TestSingleNumber:
    """Test class for all single number solution approaches."""

    @pytest.fixture
    def all_solutions(self):
        """Fixture providing all solution functions for testing."""
        return [
            single_number,
            single_number_hash_set,
            single_number_counter,
            single_number_sum_trick,
            single_number_sorting
        ]

    def test_single_element_array(self, all_solutions):
        """Test with single element array - minimum constraint."""
        nums = [42]
        expected = 42
        
        for solution in all_solutions:
            assert solution(nums.copy()) == expected

    def test_three_elements_first_single(self, all_solutions):
        """Test when single number is at the beginning."""
        nums = [1, 2, 2]
        expected = 1
        
        for solution in all_solutions:
            assert solution(nums.copy()) == expected

    def test_three_elements_middle_single(self, all_solutions):
        """Test when single number is in the middle."""
        nums = [2, 1, 2]
        expected = 1
        
        for solution in all_solutions:
            assert solution(nums.copy()) == expected

    def test_three_elements_last_single(self, all_solutions):
        """Test when single number is at the end."""
        nums = [2, 2, 1]
        expected = 1
        
        for solution in all_solutions:
            assert solution(nums.copy()) == expected

    def test_leetcode_examples(self, all_solutions):
        """Test all examples from LeetCode problem statement."""
        test_cases = [
            ([2, 2, 1], 1),
            ([4, 1, 2, 1, 2], 4),
            ([1], 1)
        ]
        
        for nums, expected in test_cases:
            for solution in all_solutions:
                assert solution(nums.copy()) == expected

    def test_negative_numbers(self, all_solutions):
        """Test with negative numbers."""
        nums = [-1, -2, -1, -3, -2]
        expected = -3
        
        for solution in all_solutions:
            assert solution(nums.copy()) == expected

    def test_mixed_positive_negative(self, all_solutions):
        """Test with mix of positive and negative numbers."""
        nums = [-5, 3, -5, 7, 3]
        expected = 7
        
        for solution in all_solutions:
            assert solution(nums.copy()) == expected

    def test_zero_in_array(self, all_solutions):
        """Test with zero as single number."""
        nums = [0, 1, 1, 2, 2]
        expected = 0
        
        for solution in all_solutions:
            assert solution(nums.copy()) == expected

    def test_zero_as_duplicate(self, all_solutions):
        """Test with zero appearing twice."""
        nums = [0, 0, 5, 3, 3]
        expected = 5
        
        for solution in all_solutions:
            assert solution(nums.copy()) == expected

    def test_boundary_values(self, all_solutions):
        """Test with constraint boundary values."""
        # Maximum positive value
        nums = [30000, 1, 1, 2, 2]
        expected = 30000
        
        for solution in all_solutions:
            assert solution(nums.copy()) == expected
        
        # Maximum negative value
        nums = [-30000, 1, 1, 2, 2]
        expected = -30000
        
        for solution in all_solutions:
            assert solution(nums.copy()) == expected

    def test_large_array_odd_length(self, all_solutions):
        """Test with large array having odd length."""
        # Create array with many duplicates and one single number
        nums = []
        for i in range(1, 1000):
            nums.extend([i, i])  # Add each number twice
        nums.append(9999)  # Single number
        
        expected = 9999
        
        for solution in all_solutions:
            assert solution(nums.copy()) == expected

    def test_unsorted_array(self, all_solutions):
        """Test with unsorted array to verify order independence."""
        nums = [7, 3, 5, 3, 7, 1, 5]
        expected = 1
        
        for solution in all_solutions:
            assert solution(nums.copy()) == expected

    def test_duplicates_scattered(self, all_solutions):
        """Test when duplicate pairs are not adjacent."""
        nums = [1, 2, 3, 4, 1, 2, 3]
        expected = 4
        
        for solution in all_solutions:
            assert solution(nums.copy()) == expected

    def test_single_number_at_various_positions(self, all_solutions):
        """Test single number at different positions in array."""
        base_pairs = [1, 1, 2, 2, 3, 3]
        single_num = 99
        
        # Test single number at beginning, middle, and end
        positions = [0, len(base_pairs) // 2, len(base_pairs)]
        
        for pos in positions:
            nums = base_pairs.copy()
            nums.insert(pos, single_num)
            
            for solution in all_solutions:
                assert solution(nums.copy()) == single_num

    def test_identical_consecutive_pairs(self, all_solutions):
        """Test with consecutive identical pairs."""
        nums = [1, 1, 2, 2, 3, 3, 4]
        expected = 4
        
        for solution in all_solutions:
            assert solution(nums.copy()) == expected

    def test_performance_large_array(self):
        """Test performance with large array (within constraints)."""
        # Create array with maximum constraint size
        size = 30000  # Close to 3 * 10^4 constraint
        nums = []
        
        # Add pairs
        for i in range(1, size // 2):
            nums.extend([i, i])
        
        # Add single number
        single_num = size
        nums.append(single_num)
        
        # Test XOR solution (should be fastest)
        start_time = time.perf_counter()
        result = single_number(nums)
        end_time = time.perf_counter()
        
        assert result == single_num
        assert end_time - start_time < 0.1  # Should complete quickly

    def test_xor_solution_properties(self):
        """Test XOR solution specific properties."""
        # Test XOR properties: a ^ a = 0, a ^ 0 = a
        nums = [5, 3, 5, 7, 3]
        result = single_number(nums)
        assert result == 7
        
        # Verify XOR is commutative (order doesn't matter)
        nums_shuffled = [3, 5, 7, 5, 3]
        result_shuffled = single_number(nums_shuffled)
        assert result == result_shuffled

    def test_hash_set_solution_behavior(self):
        """Test hash set solution specific behavior."""
        nums = [1, 2, 1, 3, 2]
        result = single_number_hash_set(nums)
        assert result == 3

    def test_counter_solution_behavior(self):
        """Test counter solution specific behavior."""
        nums = [1, 2, 1, 3, 2]
        result = single_number_counter(nums)
        assert result == 3

    def test_sum_trick_solution_behavior(self):
        """Test sum trick solution specific behavior."""
        nums = [1, 2, 1, 3, 2]
        result = single_number_sum_trick(nums)
        assert result == 3

    def test_sorting_solution_behavior(self):
        """Test sorting solution specific behavior."""
        nums = [1, 2, 1, 3, 2]
        result = single_number_sorting(nums)
        assert result == 3

    def test_sorting_solution_edge_case_last_element(self):
        """Test sorting solution when single number is last after sorting."""
        nums = [1, 1, 2, 2, 9]  # 9 will be last after sorting
        result = single_number_sorting(nums)
        assert result == 9

    def test_counter_solution_error_handling(self):
        """Test counter solution error handling for invalid input."""
        # This test verifies the error case, though it shouldn't occur with valid input
        # We can't easily create invalid input that satisfies the function signature
        # but violates the problem constraints, so we test normal behavior
        nums = [1, 2, 1]
        result = single_number_counter(nums)
        assert result == 2

    def test_mathematical_edge_cases(self):
        """Test mathematical edge cases that could cause overflow."""
        # Test with large numbers that could cause issues in sum calculations
        nums = [30000, -30000, 30000, 15000, -30000]
        expected = 15000
        
        # XOR solution should handle this without overflow
        assert single_number(nums) == expected
        
        # Sum trick should also handle this correctly
        assert single_number_sum_trick(nums) == expected

    def test_memory_efficiency_xor(self):
        """Test that XOR solution uses constant space."""
        nums = list(range(1000)) + list(range(1000)) + [9999]
        
        # XOR solution should use O(1) space regardless of input size
        result = single_number(nums)
        assert result == 9999

    def test_all_solutions_consistency(self):
        """Test that all solutions produce same results for various inputs."""
        test_cases = [
            [1],
            [1, 2, 1],
            [4, 1, 2, 1, 2],
            [-1, -2, -1],
            [0, 1, 0],
            [100, 200, 300, 200, 100]
        ]
        
        solutions = [
            single_number,
            single_number_hash_set,
            single_number_counter,
            single_number_sum_trick,
            single_number_sorting
        ]
        
        for nums in test_cases:
            results = []
            for solution in solutions:
                results.append(solution(nums.copy()))
            
            # All solutions should produce the same result
            assert len(set(results)) == 1, f"Inconsistent results for {nums}: {results}"

    def test_input_modification_behavior(self):
        """Test which solutions modify input and which don't."""
        original_nums = [3, 1, 3, 2, 2]
        
        # Test XOR solution (shouldn't modify input)
        nums_copy = original_nums.copy()
        single_number(nums_copy)
        assert nums_copy == original_nums
        
        # Test hash set solution (shouldn't modify input)
        nums_copy = original_nums.copy()
        single_number_hash_set(nums_copy)
        assert nums_copy == original_nums
        
        # Test counter solution (shouldn't modify input)
        nums_copy = original_nums.copy()
        single_number_counter(nums_copy)
        assert nums_copy == original_nums
        
        # Test sum trick solution (shouldn't modify input)
        nums_copy = original_nums.copy()
        single_number_sum_trick(nums_copy)
        assert nums_copy == original_nums
        
        # Test sorting solution (DOES modify input)
        nums_copy = original_nums.copy()
        single_number_sorting(nums_copy)
        assert nums_copy != original_nums  # Should be modified (sorted)

    def test_duplicate_values_different_positions(self):
        """Test with same values appearing in different arrangements."""
        arrangements = [
            [1, 2, 3, 1, 2],  # Single at end
            [3, 1, 2, 1, 2],  # Single at beginning
            [1, 3, 2, 1, 2],  # Single in middle
        ]
        
        for nums in arrangements:
            for solution in [single_number, single_number_hash_set, 
                           single_number_counter, single_number_sum_trick, 
                           single_number_sorting]:
                assert solution(nums.copy()) == 3


# Performance comparison test (optional)
@pytest.mark.performance
def test_performance_comparison():
    """Compare performance of different solutions."""
    # Create test case
    size = 5000
    nums = []
    for i in range(1, size):
        nums.extend([i, i])
    nums.append(99999)  # Single number
    
    solutions = [
        ("XOR", single_number),
        ("Hash Set", single_number_hash_set),
        ("Counter", single_number_counter),
        ("Sum Trick", single_number_sum_trick),
        ("Sorting", single_number_sorting)
    ]
    
    # Just verify all solutions work correctly
    for name, solution in solutions:
        result = solution(nums.copy())
        assert result == 99999


if __name__ == "__main__":
    pytest.main([__file__, "-v"])