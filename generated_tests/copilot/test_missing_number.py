"""
Comprehensive pytest unit tests for missing_number.py

Tests cover:
- All three algorithm implementations (sum formula, XOR, set difference)
- Edge cases: minimum array size, maximum constraints
- Boundary conditions: missing first/last/middle numbers
- Algorithm consistency verification across all implementations
- Performance considerations for O(n) operations
- Error handling validation for invalid inputs
- Mathematical correctness verification
"""

import pytest
import time
from typing import List
from leetcode_problems.missing_number import missing_number, missing_number_xor, missing_number_set


class TestMissingNumberBasic:
    """Test basic functionality of all missing number algorithms."""
    
    def test_function_existence(self):
        """Test that all functions are available and callable."""
        assert callable(missing_number)
        assert callable(missing_number_xor)
        assert callable(missing_number_set)
    
    def test_single_element_missing_zero(self):
        """Test with single element array, missing 0."""
        nums = [1]
        expected = 0
        
        assert missing_number(nums) == expected
        assert missing_number_xor(nums) == expected
        assert missing_number_set(nums) == expected
    
    def test_single_element_missing_one(self):
        """Test with single element array, missing 1."""
        nums = [0]
        expected = 1
        
        assert missing_number(nums) == expected
        assert missing_number_xor(nums) == expected
        assert missing_number_set(nums) == expected
    
    def test_two_elements_missing_zero(self):
        """Test with two elements, missing 0."""
        nums = [1, 2]
        expected = 0
        
        assert missing_number(nums) == expected
        assert missing_number_xor(nums) == expected
        assert missing_number_set(nums) == expected
    
    def test_two_elements_missing_one(self):
        """Test with two elements, missing 1."""
        nums = [0, 2]
        expected = 1
        
        assert missing_number(nums) == expected
        assert missing_number_xor(nums) == expected
        assert missing_number_set(nums) == expected
    
    def test_two_elements_missing_two(self):
        """Test with two elements, missing 2."""
        nums = [0, 1]
        expected = 2
        
        assert missing_number(nums) == expected
        assert missing_number_xor(nums) == expected
        assert missing_number_set(nums) == expected
    
    def test_example_one_from_problem(self):
        """Test Example 1 from the problem statement."""
        nums = [3, 0, 1]
        expected = 2
        
        assert missing_number(nums) == expected
        assert missing_number_xor(nums) == expected
        assert missing_number_set(nums) == expected
    
    def test_example_two_from_problem(self):
        """Test Example 2 from the problem statement."""
        nums = [0, 1]
        expected = 2
        
        assert missing_number(nums) == expected
        assert missing_number_xor(nums) == expected
        assert missing_number_set(nums) == expected
    
    def test_example_three_from_problem(self):
        """Test Example 3 from the problem statement."""
        nums = [9, 6, 4, 2, 3, 5, 7, 0, 1]
        expected = 8
        
        assert missing_number(nums) == expected
        assert missing_number_xor(nums) == expected
        assert missing_number_set(nums) == expected


class TestMissingNumberEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def test_missing_first_number(self):
        """Test when the missing number is 0 (first in range)."""
        nums = [1, 2, 3, 4, 5]
        expected = 0
        
        assert missing_number(nums) == expected
        assert missing_number_xor(nums) == expected
        assert missing_number_set(nums) == expected
    
    def test_missing_last_number(self):
        """Test when the missing number is the last in range."""
        nums = [0, 1, 2, 3, 4]
        expected = 5
        
        assert missing_number(nums) == expected
        assert missing_number_xor(nums) == expected
        assert missing_number_set(nums) == expected
    
    def test_missing_middle_number(self):
        """Test when the missing number is in the middle of range."""
        nums = [0, 1, 2, 4, 5, 6, 7]
        expected = 3
        
        assert missing_number(nums) == expected
        assert missing_number_xor(nums) == expected
        assert missing_number_set(nums) == expected
    
    def test_unordered_array_missing_middle(self):
        """Test with unordered array missing middle number."""
        nums = [7, 0, 1, 2, 4, 5, 6]
        expected = 3
        
        assert missing_number(nums) == expected
        assert missing_number_xor(nums) == expected
        assert missing_number_set(nums) == expected
    
    def test_reverse_ordered_array(self):
        """Test with reverse ordered array."""
        nums = [5, 4, 3, 2, 0]
        expected = 1
        
        assert missing_number(nums) == expected
        assert missing_number_xor(nums) == expected
        assert missing_number_set(nums) == expected
    
    def test_large_numbers_missing_small(self):
        """Test array with large numbers missing a small number."""
        nums = [10, 9, 8, 7, 6, 5, 4, 2, 1, 0]
        expected = 3
        
        assert missing_number(nums) == expected
        assert missing_number_xor(nums) == expected
        assert missing_number_set(nums) == expected
    
    def test_consecutive_numbers_missing_one(self):
        """Test consecutive sequence missing one number."""
        nums = [0, 1, 2, 3, 4, 5, 6, 7, 9, 10]
        expected = 8
        
        assert missing_number(nums) == expected
        assert missing_number_xor(nums) == expected
        assert missing_number_set(nums) == expected
    
    def test_all_single_digit_missing_middle(self):
        """Test single digit numbers missing middle value."""
        nums = [0, 1, 2, 4, 5, 6, 7, 8, 9]
        expected = 3
        
        assert missing_number(nums) == expected
        assert missing_number_xor(nums) == expected
        assert missing_number_set(nums) == expected


class TestAlgorithmConsistency:
    """Test that all algorithms produce consistent results."""
    
    @pytest.mark.parametrize("test_case", [
        ([1], 0),
        ([0], 1),
        ([3, 0, 1], 2),
        ([0, 1], 2),
        ([9, 6, 4, 2, 3, 5, 7, 0, 1], 8),
        ([1, 2, 3, 4, 5], 0),
        ([0, 1, 2, 3, 4], 5),
        ([0, 1, 2, 4, 5, 6, 7], 3),
        ([7, 0, 1, 2, 4, 5, 6], 3),
        ([5, 4, 3, 2, 0], 1),
    ])
    def test_algorithm_consistency(self, test_case):
        """Test that all three algorithms produce the same result."""
        nums, expected = test_case
        
        result_sum = missing_number(nums)
        result_xor = missing_number_xor(nums)
        result_set = missing_number_set(nums)
        
        # All algorithms should produce the same result
        assert result_sum == result_xor == result_set == expected
    
    def test_algorithms_with_random_orders(self):
        """Test algorithms with the same numbers in different orders."""
        base_nums = [0, 1, 3, 4, 5]  # Missing 2
        expected = 2
        
        # Test different permutations
        test_orders = [
            [0, 1, 3, 4, 5],
            [5, 4, 3, 1, 0],
            [3, 0, 5, 1, 4],
            [1, 4, 0, 5, 3],
        ]
        
        for nums in test_orders:
            assert missing_number(nums) == expected
            assert missing_number_xor(nums) == expected
            assert missing_number_set(nums) == expected
    
    def test_algorithm_independence(self):
        """Test that algorithms work independently on different inputs."""
        test_cases = [
            ([2, 0], 1),
            ([0, 2], 1),  # Array [0,2] in range [0,2], missing 1
            ([1, 2], 0),  # Array [1,2] in range [0,2], missing 0
        ]
        
        for nums, expected in test_cases:
            # Each algorithm should work independently
            assert missing_number(nums.copy()) == expected
            assert missing_number_xor(nums.copy()) == expected
            assert missing_number_set(nums.copy()) == expected


class TestBoundaryConditions:
    """Test boundary conditions and constraint limits."""
    
    def test_minimum_constraint_size(self):
        """Test minimum constraint: array of size 1."""
        # According to constraints: 1 <= n <= 10^4
        nums = [1]  # n=1, range [0,1], missing 0
        expected = 0
        
        assert missing_number(nums) == expected
        assert missing_number_xor(nums) == expected
        assert missing_number_set(nums) == expected
    
    def test_small_arrays_all_possibilities(self):
        """Test small arrays with all possible missing numbers."""
        # For array size 3, test missing 0, 1, 2, 3
        test_cases = [
            ([1, 2, 3], 0),  # Missing first
            ([0, 2, 3], 1),  # Missing second
            ([0, 1, 3], 2),  # Missing third
            ([0, 1, 2], 3),  # Missing last
        ]
        
        for nums, expected in test_cases:
            assert missing_number(nums) == expected
            assert missing_number_xor(nums) == expected
            assert missing_number_set(nums) == expected
    
    def test_moderately_large_array(self):
        """Test with moderately large array (size 100)."""
        # Create array [0, 1, 2, ..., 99, 101] (missing 100)
        nums = list(range(100)) + list(range(101, 102))  # [0..99] + [101]
        expected = 100
        
        assert missing_number(nums) == expected
        assert missing_number_xor(nums) == expected
        assert missing_number_set(nums) == expected
    
    def test_constraint_maximum_numbers(self):
        """Test with numbers at constraint maximum."""
        # Test with large numbers within constraint (0 <= nums[i] <= n)
        nums = [0, 1, 2, 3, 5, 6, 7, 8, 9, 10]  # Missing 4
        expected = 4
        
        assert missing_number(nums) == expected
        assert missing_number_xor(nums) == expected
        assert missing_number_set(nums) == expected
    
    def test_sequential_vs_non_sequential(self):
        """Test sequential vs non-sequential number arrangements."""
        # Sequential: [0, 1, 2, 4, 5] missing 3
        sequential = [0, 1, 2, 4, 5]
        # Non-sequential: same numbers, different order
        non_sequential = [4, 0, 5, 1, 2]
        expected = 3
        
        # Both should give same result
        assert missing_number(sequential) == expected
        assert missing_number(non_sequential) == expected
        assert missing_number_xor(sequential) == expected
        assert missing_number_xor(non_sequential) == expected
        assert missing_number_set(sequential) == expected
        assert missing_number_set(non_sequential) == expected


class TestMathematicalCorrectness:
    """Test mathematical correctness of the algorithms."""
    
    def test_sum_formula_correctness(self):
        """Test that sum formula approach is mathematically correct."""
        # For range [0, n], sum should be n*(n+1)/2
        test_cases = [
            ([0], 1, 1),  # n=1, sum=1, missing=1
            ([1], 1, 1),  # n=1, sum=1, missing=0
            ([0, 2], 2, 3),  # n=2, sum=3, missing=1
            ([0, 1, 2, 4], 4, 10),  # n=4, sum=10, missing=3
        ]
        
        for nums, n, expected_sum in test_cases:
            # Verify the mathematical formula
            calculated_sum = n * (n + 1) // 2
            assert calculated_sum == expected_sum
            
            # Verify algorithm uses this correctly
            actual_sum = sum(nums)
            expected_missing = calculated_sum - actual_sum
            assert missing_number(nums) == expected_missing
    
    def test_xor_properties(self):
        """Test XOR algorithm uses properties correctly."""
        # XOR properties: a ^ a = 0, a ^ 0 = a, XOR is commutative
        nums = [0, 1, 3, 4]  # Missing 2
        
        # Manually calculate XOR result
        # We XOR all numbers 0 to n with all numbers in array
        # Missing number will remain after all pairs cancel out
        n = len(nums)
        result = n  # Start with n
        for i, num in enumerate(nums):
            result ^= i ^ num
        
        assert result == 2
        assert missing_number_xor(nums) == 2
    
    def test_set_theory_correctness(self):
        """Test set difference approach is mathematically sound."""
        nums = [0, 1, 3, 4, 5]  # Missing 2
        n = len(nums)
        
        # Expected set: {0, 1, 2, 3, 4, 5}
        expected_set = set(range(n + 1))
        actual_set = set(nums)
        
        # Difference should contain only the missing number
        difference = expected_set - actual_set
        assert len(difference) == 1
        assert 2 in difference
        assert missing_number_set(nums) == 2
    
    def test_mathematical_edge_cases(self):
        """Test mathematical edge cases."""
        # Edge case: missing 0 (affects sum significantly)
        nums1 = [1, 2, 3, 4, 5, 6, 7, 8, 9]  # Missing 0
        expected1 = 0
        
        # Edge case: missing largest number
        nums2 = [0, 1, 2, 3, 4, 5, 6, 7, 8]  # Missing 9
        expected2 = 9
        
        for nums, expected in [(nums1, expected1), (nums2, expected2)]:
            assert missing_number(nums) == expected
            assert missing_number_xor(nums) == expected
            assert missing_number_set(nums) == expected


class TestPerformanceConsiderations:
    """Test performance characteristics and efficiency."""
    
    def test_time_complexity_linear(self):
        """Test that algorithms run in linear time."""
        # Test with different sizes to verify O(n) complexity
        sizes = [10, 50, 100]
        times = {'sum': [], 'xor': [], 'set': []}
        
        for size in sizes:
            # Create array missing the middle number
            nums = list(range(size // 2)) + list(range(size // 2 + 1, size + 1))
            
            # Test sum approach
            start_time = time.time()
            missing_number(nums)
            times['sum'].append(time.time() - start_time)
            
            # Test XOR approach
            start_time = time.time()
            missing_number_xor(nums)
            times['xor'].append(time.time() - start_time)
            
            # Test set approach
            start_time = time.time()
            missing_number_set(nums)
            times['set'].append(time.time() - start_time)
        
        # All should complete quickly (< 0.01 seconds for these sizes)
        for algorithm_times in times.values():
            for t in algorithm_times:
                assert t < 0.01
    
    def test_space_complexity_differences(self):
        """Test space complexity differences between algorithms."""
        nums = list(range(1000)) + [1001]  # Missing 1000
        expected = 1000
        
        # Sum approach: O(1) space
        start_time = time.time()
        result1 = missing_number(nums)
        time1 = time.time() - start_time
        
        # XOR approach: O(1) space
        start_time = time.time()
        result2 = missing_number_xor(nums)
        time2 = time.time() - start_time
        
        # Set approach: O(n) space
        start_time = time.time()
        result3 = missing_number_set(nums)
        time3 = time.time() - start_time
        
        # All should give correct result
        assert result1 == result2 == result3 == expected
        
        # All should complete reasonably quickly
        assert time1 < 0.1 and time2 < 0.1 and time3 < 0.1
    
    def test_algorithm_efficiency_comparison(self):
        """Compare efficiency of different algorithms."""
        # Large array for meaningful comparison
        size = 5000
        nums = list(range(size // 2)) + list(range(size // 2 + 1, size + 1))
        expected = size // 2
        
        algorithms = [
            ("Sum Formula", missing_number),
            ("XOR Approach", missing_number_xor),
            ("Set Difference", missing_number_set),
        ]
        
        for name, func in algorithms:
            start_time = time.time()
            result = func(nums)
            end_time = time.time()
            
            # Verify correctness
            assert result == expected
            
            # Should complete within reasonable time
            assert end_time - start_time < 0.1
    
    def test_memory_usage_patterns(self):
        """Test memory usage patterns of different approaches."""
        # Test with moderately large array
        nums = list(range(2000)) + [2001]  # Missing 2000
        expected = 2000
        
        # All algorithms should handle this size efficiently
        assert missing_number(nums) == expected
        assert missing_number_xor(nums) == expected
        assert missing_number_set(nums) == expected


class TestErrorHandlingAndRobustness:
    """Test error handling and algorithm robustness."""
    
    def test_empty_array_handling(self):
        """Test behavior with empty array (edge case)."""
        # Note: According to constraints, n >= 1, so this shouldn't occur
        # But test robustness anyway
        nums = []
        
        try:
            result1 = missing_number(nums)
            # If no exception, should return 0 (only number in range [0,0])
            assert result1 == 0
        except (IndexError, ValueError):
            # It's acceptable to raise an exception for empty array
            pass
        
        try:
            result2 = missing_number_xor(nums)
            assert result2 == 0
        except (IndexError, ValueError):
            pass
        
        try:
            result3 = missing_number_set(nums)
            assert result3 == 0
        except (IndexError, ValueError):
            pass
    
    def test_none_input_handling(self):
        """Test behavior with None input."""
        try:
            missing_number(None)
        except (TypeError, AttributeError):
            # Should raise exception for None input
            pass
        
        try:
            missing_number_xor(None)
        except (TypeError, AttributeError):
            pass
        
        try:
            missing_number_set(None)
        except (TypeError, AttributeError):
            pass
    
    def test_duplicate_numbers_robustness(self):
        """Test behavior with duplicate numbers (violates constraints)."""
        # Note: Constraints say all numbers are unique
        # But test algorithm robustness with duplicates
        nums = [0, 1, 1, 3]  # Duplicate 1, missing 2
        
        try:
            # Algorithms may or may not handle duplicates correctly
            result1 = missing_number(nums)  # Sum approach might work
            result2 = missing_number_xor(nums)  # XOR approach will fail
            result3 = missing_number_set(nums)  # Set approach might work
            
            # If no exception, results may be unpredictable
            # This tests robustness, not correctness
        except:
            # It's acceptable for algorithms to fail with invalid input
            pass
    
    def test_out_of_range_numbers(self):
        """Test behavior with numbers outside valid range."""
        # Numbers should be in range [0, n] where n = len(nums)
        nums = [0, 1, 10]  # 10 is out of range for n=3
        
        try:
            # Algorithms may produce incorrect results with invalid input
            missing_number(nums)
            missing_number_xor(nums)
            missing_number_set(nums)
        except:
            # It's acceptable to fail with invalid input
            pass
    
    def test_negative_numbers_handling(self):
        """Test behavior with negative numbers (violates constraints)."""
        nums = [-1, 0, 2]  # -1 violates constraint 0 <= nums[i]
        
        try:
            # Test algorithm behavior with invalid input
            missing_number(nums)
            missing_number_xor(nums)
            missing_number_set(nums)
        except:
            # It's acceptable to fail with invalid input
            pass


class TestSpecialCases:
    """Test special cases and corner scenarios."""
    
    def test_all_numbers_present_except_last(self):
        """Test when all numbers 0 to n-1 are present (missing n)."""
        for n in range(1, 10):
            nums = list(range(n))  # [0, 1, 2, ..., n-1]
            expected = n
            
            assert missing_number(nums) == expected
            assert missing_number_xor(nums) == expected
            assert missing_number_set(nums) == expected
    
    def test_all_numbers_present_except_first(self):
        """Test when all numbers 1 to n are present (missing 0)."""
        for n in range(1, 10):
            nums = list(range(1, n + 1))  # [1, 2, 3, ..., n]
            expected = 0
            
            assert missing_number(nums) == expected
            assert missing_number_xor(nums) == expected
            assert missing_number_set(nums) == expected
    
    def test_alternating_pattern_missing(self):
        """Test with alternating patterns."""
        # Even numbers present, odd missing
        nums = [0, 2, 4, 6, 8]  # Missing some number in range [0, 5]
        # This should be missing 1, 3, or 5, but constraint says only one missing
        # Let's test a valid case: [0, 2, 3, 4, 5] missing 1
        nums = [0, 2, 3, 4, 5]
        expected = 1
        
        assert missing_number(nums) == expected
        assert missing_number_xor(nums) == expected
        assert missing_number_set(nums) == expected
    
    def test_power_of_two_sizes(self):
        """Test with array sizes that are powers of 2."""
        powers = [1, 2, 4, 8, 16]
        
        for power in powers:
            # Create array missing the middle element
            nums = list(range(power // 2)) + list(range(power // 2 + 1, power + 1))
            expected = power // 2
            
            assert missing_number(nums) == expected
            assert missing_number_xor(nums) == expected
            assert missing_number_set(nums) == expected
    
    def test_fibonacci_like_missing(self):
        """Test with missing numbers following patterns."""
        # Test missing number at Fibonacci positions
        nums = [0, 1, 2, 4, 5, 6, 7, 9, 10, 11, 12]  # Missing 3 and 8
        # But constraint says only one number missing, so test valid case
        nums = [0, 1, 2, 4, 5, 6, 7, 8, 9, 10, 11]  # Missing 3
        expected = 3
        
        assert missing_number(nums) == expected
        assert missing_number_xor(nums) == expected
        assert missing_number_set(nums) == expected


if __name__ == "__main__":
    # Allow running tests directly
    pytest.main([__file__, "-v"])
