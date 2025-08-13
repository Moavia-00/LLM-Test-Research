"""
Comprehensive pytest unit tests for missing_number.py

Tests cover:
- All three implementations (sum, XOR, set)
- Complete code path coverage
- Edge cases and boundary conditions
- Performance considerations
- Error handling validation
- All constraint boundaries
"""

import pytest
import time
from typing import List
from leetcode_problems.missing_number import missing_number, missing_number_xor, missing_number_set


class TestMissingNumberSum:
    """Test the mathematical sum implementation."""
    
    def test_single_element_missing_zero(self):
        """Test single element array where 0 is missing."""
        nums = [1]
        assert missing_number(nums) == 0
    
    def test_single_element_missing_one(self):
        """Test single element array where 1 is missing."""
        nums = [0]
        assert missing_number(nums) == 1
    
    def test_two_elements_missing_zero(self):
        """Test two element array where 0 is missing."""
        nums = [1, 2]
        assert missing_number(nums) == 0
    
    def test_two_elements_missing_one(self):
        """Test two element array where 1 is missing."""
        nums = [0, 2]
        assert missing_number(nums) == 1
    
    def test_two_elements_missing_two(self):
        """Test two element array where 2 is missing."""
        nums = [0, 1]
        assert missing_number(nums) == 2
    
    def test_example_1_from_problem(self):
        """Test Example 1: nums = [3,0,1], Output: 2"""
        nums = [3, 0, 1]
        assert missing_number(nums) == 2
    
    def test_example_2_from_problem(self):
        """Test Example 2: nums = [0,1], Output: 2"""
        nums = [0, 1]
        assert missing_number(nums) == 2
    
    def test_example_3_from_problem(self):
        """Test Example 3: nums = [9,6,4,2,3,5,7,0,1], Output: 8"""
        nums = [9, 6, 4, 2, 3, 5, 7, 0, 1]
        assert missing_number(nums) == 8
    
    def test_missing_first_number(self):
        """Test when 0 is missing from consecutive sequence."""
        nums = [1, 2, 3, 4, 5]
        assert missing_number(nums) == 0
    
    def test_missing_last_number(self):
        """Test when the largest number is missing."""
        nums = [0, 1, 2, 3, 4]
        assert missing_number(nums) == 5
    
    def test_missing_middle_number(self):
        """Test when a middle number is missing."""
        nums = [0, 1, 3, 4, 5]
        assert missing_number(nums) == 2
    
    def test_unordered_array(self):
        """Test with unordered array."""
        nums = [4, 1, 0, 2]
        assert missing_number(nums) == 3
    
    def test_reverse_ordered_array(self):
        """Test with reverse ordered array."""
        nums = [5, 4, 3, 2, 0]
        assert missing_number(nums) == 1
    
    def test_large_numbers(self):
        """Test with larger numbers within constraints."""
        nums = list(range(0, 100)) + list(range(101, 200))  # Missing 100
        assert missing_number(nums) == 100


class TestMissingNumberXOR:
    """Test the XOR bit manipulation implementation."""
    
    def test_single_element_missing_zero(self):
        """Test single element array where 0 is missing."""
        nums = [1]
        assert missing_number_xor(nums) == 0
    
    def test_single_element_missing_one(self):
        """Test single element array where 1 is missing."""
        nums = [0]
        assert missing_number_xor(nums) == 1
    
    def test_two_elements_missing_zero(self):
        """Test two element array where 0 is missing."""
        nums = [1, 2]
        assert missing_number_xor(nums) == 0
    
    def test_two_elements_missing_one(self):
        """Test two element array where 1 is missing."""
        nums = [0, 2]
        assert missing_number_xor(nums) == 1
    
    def test_two_elements_missing_two(self):
        """Test two element array where 2 is missing."""
        nums = [0, 1]
        assert missing_number_xor(nums) == 2
    
    def test_example_1_from_problem(self):
        """Test Example 1: nums = [3,0,1], Output: 2"""
        nums = [3, 0, 1]
        assert missing_number_xor(nums) == 2
    
    def test_example_2_from_problem(self):
        """Test Example 2: nums = [0,1], Output: 2"""
        nums = [0, 1]
        assert missing_number_xor(nums) == 2
    
    def test_example_3_from_problem(self):
        """Test Example 3: nums = [9,6,4,2,3,5,7,0,1], Output: 8"""
        nums = [9, 6, 4, 2, 3, 5, 7, 0, 1]
        assert missing_number_xor(nums) == 8
    
    def test_missing_first_number(self):
        """Test when 0 is missing from consecutive sequence."""
        nums = [1, 2, 3, 4, 5]
        assert missing_number_xor(nums) == 0
    
    def test_missing_last_number(self):
        """Test when the largest number is missing."""
        nums = [0, 1, 2, 3, 4]
        assert missing_number_xor(nums) == 5
    
    def test_missing_middle_number(self):
        """Test when a middle number is missing."""
        nums = [0, 1, 3, 4, 5]
        assert missing_number_xor(nums) == 2
    
    def test_unordered_array(self):
        """Test with unordered array."""
        nums = [4, 1, 0, 2]
        assert missing_number_xor(nums) == 3
    
    def test_reverse_ordered_array(self):
        """Test with reverse ordered array."""
        nums = [5, 4, 3, 2, 0]
        assert missing_number_xor(nums) == 1
    
    def test_large_numbers(self):
        """Test with larger numbers within constraints."""
        nums = list(range(0, 100)) + list(range(101, 200))  # Missing 100
        assert missing_number_xor(nums) == 100


class TestMissingNumberSet:
    """Test the set difference implementation."""
    
    def test_single_element_missing_zero(self):
        """Test single element array where 0 is missing."""
        nums = [1]
        assert missing_number_set(nums) == 0
    
    def test_single_element_missing_one(self):
        """Test single element array where 1 is missing."""
        nums = [0]
        assert missing_number_set(nums) == 1
    
    def test_two_elements_missing_zero(self):
        """Test two element array where 0 is missing."""
        nums = [1, 2]
        assert missing_number_set(nums) == 0
    
    def test_two_elements_missing_one(self):
        """Test two element array where 1 is missing."""
        nums = [0, 2]
        assert missing_number_set(nums) == 1
    
    def test_two_elements_missing_two(self):
        """Test two element array where 2 is missing."""
        nums = [0, 1]
        assert missing_number_set(nums) == 2
    
    def test_example_1_from_problem(self):
        """Test Example 1: nums = [3,0,1], Output: 2"""
        nums = [3, 0, 1]
        assert missing_number_set(nums) == 2
    
    def test_example_2_from_problem(self):
        """Test Example 2: nums = [0,1], Output: 2"""
        nums = [0, 1]
        assert missing_number_set(nums) == 2
    
    def test_example_3_from_problem(self):
        """Test Example 3: nums = [9,6,4,2,3,5,7,0,1], Output: 8"""
        nums = [9, 6, 4, 2, 3, 5, 7, 0, 1]
        assert missing_number_set(nums) == 8
    
    def test_missing_first_number(self):
        """Test when 0 is missing from consecutive sequence."""
        nums = [1, 2, 3, 4, 5]
        assert missing_number_set(nums) == 0
    
    def test_missing_last_number(self):
        """Test when the largest number is missing."""
        nums = [0, 1, 2, 3, 4]
        assert missing_number_set(nums) == 5
    
    def test_missing_middle_number(self):
        """Test when a middle number is missing."""
        nums = [0, 1, 3, 4, 5]
        assert missing_number_set(nums) == 2
    
    def test_unordered_array(self):
        """Test with unordered array."""
        nums = [4, 1, 0, 2]
        assert missing_number_set(nums) == 3
    
    def test_reverse_ordered_array(self):
        """Test with reverse ordered array."""
        nums = [5, 4, 3, 2, 0]
        assert missing_number_set(nums) == 1
    
    def test_large_numbers(self):
        """Test with larger numbers within constraints."""
        nums = list(range(0, 100)) + list(range(101, 200))  # Missing 100
        assert missing_number_set(nums) == 100


class TestAllImplementationsConsistency:
    """Test that all three implementations produce consistent results."""
    
    @pytest.mark.parametrize("nums", [
        [1],  # Missing 0
        [0],  # Missing 1
        [0, 1],  # Missing 2
        [1, 2],  # Missing 0
        [0, 2],  # Missing 1
        [3, 0, 1],  # Example 1
        [9, 6, 4, 2, 3, 5, 7, 0, 1],  # Example 3
        [1, 2, 3, 4, 5],  # Missing 0
        [0, 1, 2, 3, 4],  # Missing 5
        [0, 1, 3, 4, 5],  # Missing 2
        [4, 1, 0, 2],  # Unordered
        [5, 4, 3, 2, 0],  # Reverse ordered
    ])
    def test_all_implementations_consistent(self, nums):
        """Test that all implementations return the same result for various inputs."""
        sum_result = missing_number(nums)
        xor_result = missing_number_xor(nums)
        set_result = missing_number_set(nums)
        
        assert sum_result == xor_result == set_result


class TestMissingNumberPerformance:
    """Test performance characteristics of different implementations."""
    
    def test_sum_performance_large_array(self):
        """Test sum approach performance on large array."""
        # Create array of size close to constraint limit (10^4)
        n = 5000
        nums = list(range(0, n//2)) + list(range(n//2 + 1, n + 1))  # Missing n//2
        
        start_time = time.time()
        result = missing_number(nums)
        elapsed_time = time.time() - start_time
        
        assert result == n // 2
        assert elapsed_time < 0.01  # Should be very fast
    
    def test_xor_performance_large_array(self):
        """Test XOR approach performance on large array."""
        n = 5000
        nums = list(range(0, n//2)) + list(range(n//2 + 1, n + 1))  # Missing n//2
        
        start_time = time.time()
        result = missing_number_xor(nums)
        elapsed_time = time.time() - start_time
        
        assert result == n // 2
        assert elapsed_time < 0.01  # Should be very fast
    
    def test_set_performance_large_array(self):
        """Test set approach performance on large array."""
        n = 5000
        nums = list(range(0, n//2)) + list(range(n//2 + 1, n + 1))  # Missing n//2
        
        start_time = time.time()
        result = missing_number_set(nums)
        elapsed_time = time.time() - start_time
        
        assert result == n // 2
        assert elapsed_time < 0.05  # Might be slightly slower due to set operations
    
    def test_constraint_maximum_size(self):
        """Test with maximum constraint size (10^4)."""
        n = 10000
        nums = list(range(0, n//2)) + list(range(n//2 + 1, n + 1))  # Missing n//2
        
        # All implementations should handle this efficiently
        assert missing_number(nums) == n // 2
        assert missing_number_xor(nums) == n // 2
        assert missing_number_set(nums) == n // 2


class TestMissingNumberEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def test_constraint_minimum_size(self):
        """Test with minimum constraint size (n=1)."""
        # According to constraints: 1 <= n <= 10^4
        nums = [1]  # Missing 0
        assert missing_number(nums) == 0
        assert missing_number_xor(nums) == 0
        assert missing_number_set(nums) == 0
        
        nums = [0]  # Missing 1
        assert missing_number(nums) == 1
        assert missing_number_xor(nums) == 1
        assert missing_number_set(nums) == 1
    
    def test_missing_zero_various_sizes(self):
        """Test when 0 is missing from arrays of various sizes."""
        for n in [2, 5, 10, 50, 100]:
            nums = list(range(1, n + 1))  # [1, 2, ..., n]
            assert missing_number(nums) == 0
            assert missing_number_xor(nums) == 0
            assert missing_number_set(nums) == 0
    
    def test_missing_max_number_various_sizes(self):
        """Test when the maximum number is missing from arrays of various sizes."""
        for n in [2, 5, 10, 50, 100]:
            nums = list(range(0, n))  # [0, 1, ..., n-1]
            assert missing_number(nums) == n
            assert missing_number_xor(nums) == n
            assert missing_number_set(nums) == n
    
    def test_numbers_at_constraint_boundaries(self):
        """Test with numbers at constraint boundaries."""
        # Test with maximum value (n can be up to 10^4)
        n = 1000
        nums = list(range(0, n)) + list(range(n + 1, n + 2))  # Missing n
        
        # Adjust to valid constraint: array should have n elements
        nums = list(range(0, n))  # Missing n
        assert missing_number(nums) == n
        assert missing_number_xor(nums) == n
        assert missing_number_set(nums) == n


class TestMissingNumberRobustness:
    """Test robustness and error conditions."""
    
    def test_array_modification_safety(self):
        """Test that original array is not modified."""
        original_nums = [3, 0, 1]
        nums_copy = original_nums.copy()
        
        result_sum = missing_number(nums_copy)
        assert nums_copy == original_nums  # Should be unchanged
        
        result_xor = missing_number_xor(nums_copy)
        assert nums_copy == original_nums  # Should be unchanged
        
        result_set = missing_number_set(nums_copy)
        assert nums_copy == original_nums  # Should be unchanged
        
        assert result_sum == result_xor == result_set == 2
    
    def test_consistent_results_multiple_calls(self):
        """Test that multiple calls return consistent results."""
        nums = [9, 6, 4, 2, 3, 5, 7, 0, 1]
        
        # Call each function multiple times
        sum_results = [missing_number(nums) for _ in range(10)]
        xor_results = [missing_number_xor(nums) for _ in range(10)]
        set_results = [missing_number_set(nums) for _ in range(10)]
        
        # All results should be identical
        assert all(r == 8 for r in sum_results)
        assert all(r == 8 for r in xor_results)
        assert all(r == 8 for r in set_results)
    
    def test_empty_edge_case_behavior(self):
        """Test behavior with constraint-violating empty array (for robustness)."""
        # Note: This violates the constraint 1 <= n, but test for robustness
        nums = []
        
        # Sum approach should return 0 (0*(0+1)//2 - 0 = 0)
        assert missing_number(nums) == 0
        
        # XOR approach should return 0 (len([]) = 0, no iterations)
        assert missing_number_xor(nums) == 0
        
        # Set approach should return 0 (set({0}) - set({}) = {0})
        assert missing_number_set(nums) == 0


class TestMissingNumberComplexScenarios:
    """Test complex real-world scenarios."""
    
    def test_alternating_pattern(self):
        """Test with alternating missing pattern."""
        # Array with even numbers, missing an odd one
        nums = [0, 2, 4, 6, 8, 10, 12]  # Missing numbers: 1,3,5,7,9,11,13
        # But we need exactly n distinct numbers in range [0,n]
        # So this needs to be: [0,2,4,6,8,10,12] has 7 elements, range [0,7], missing 1,3,5,7
        # Actually, let's create a valid test:
        nums = [0, 2, 4, 6, 1, 3]  # 6 elements, range [0,6], missing 5
        assert missing_number(nums) == 5
        assert missing_number_xor(nums) == 5
        assert missing_number_set(nums) == 5
    
    def test_near_sequential_with_gap(self):
        """Test array that's nearly sequential with one gap."""
        nums = [0, 1, 2, 3, 4, 5, 7, 8, 9, 10]  # 10 elements, missing 6
        assert missing_number(nums) == 6
        assert missing_number_xor(nums) == 6
        assert missing_number_set(nums) == 6
    
    def test_shuffled_large_array(self):
        """Test large shuffled array."""
        import random
        n = 1000
        nums = list(range(0, n))
        missing_val = nums.pop(n // 2)  # Remove middle element
        random.shuffle(nums)  # Shuffle the array
        
        assert missing_number(nums) == missing_val
        assert missing_number_xor(nums) == missing_val
        assert missing_number_set(nums) == missing_val
    
    def test_worst_case_performance_scenarios(self):
        """Test scenarios that might be worst case for each approach."""
        # Large array with missing value at the end
        n = 2000
        nums = list(range(0, n))  # Missing n
        
        start_time = time.time()
        result_sum = missing_number(nums)
        sum_time = time.time() - start_time
        
        start_time = time.time()
        result_xor = missing_number_xor(nums)
        xor_time = time.time() - start_time
        
        start_time = time.time()
        result_set = missing_number_set(nums)
        set_time = time.time() - start_time
        
        assert result_sum == result_xor == result_set == n
        
        # All should complete quickly
        assert sum_time < 0.1
        assert xor_time < 0.1
        assert set_time < 0.1


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"]) 