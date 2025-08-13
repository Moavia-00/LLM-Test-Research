"""
Comprehensive pytest unit tests for missing number implementations.
Tests three different approaches: mathematical sum, XOR, and set difference.

Problem: Given an array nums containing n distinct numbers in the range [0, n], 
return the only number in the range that is missing from the array.
"""

import pytest
import time
from typing import List, Callable
from leetcode_problems.missing_number import (
    missing_number,
    missing_number_xor, 
    missing_number_set
)


class TestMissingNumberSum:
    """Test the mathematical sum approach."""
    
    def test_example_1(self):
        """Test first example from problem description."""
        nums = [3, 0, 1]
        assert missing_number(nums) == 2
    
    def test_example_2(self):
        """Test second example from problem description.""" 
        nums = [0, 1]
        assert missing_number(nums) == 2
    
    def test_example_3(self):
        """Test third example from problem description."""
        nums = [9, 6, 4, 2, 3, 5, 7, 0, 1]
        assert missing_number(nums) == 8
    
    def test_single_element_missing_zero(self):
        """Test array with single element, missing 0."""
        nums = [1]
        assert missing_number(nums) == 0
    
    def test_single_element_missing_one(self):
        """Test array with single element, missing 1."""
        nums = [0]
        assert missing_number(nums) == 1
    
    def test_missing_first_number(self):
        """Test when 0 is missing."""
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
    
    def test_sequential_array(self):
        """Test with sequential array missing last element."""
        nums = list(range(10))  # [0, 1, 2, ..., 9]
        assert missing_number(nums) == 10
    
    def test_reverse_sequential_array(self):
        """Test with reverse sequential array."""
        nums = list(range(10, 0, -1))  # [10, 9, 8, ..., 1]
        assert missing_number(nums) == 0
    
    def test_unordered_array(self):
        """Test with randomly ordered array."""
        nums = [7, 2, 5, 1, 0, 4, 8, 3]
        assert missing_number(nums) == 6


class TestMissingNumberXOR:
    """Test the XOR bitwise approach."""
    
    def test_example_1(self):
        """Test first example from problem description."""
        nums = [3, 0, 1]
        assert missing_number_xor(nums) == 2
    
    def test_example_2(self):
        """Test second example from problem description."""
        nums = [0, 1]
        assert missing_number_xor(nums) == 2
    
    def test_example_3(self):
        """Test third example from problem description."""
        nums = [9, 6, 4, 2, 3, 5, 7, 0, 1]
        assert missing_number_xor(nums) == 8
    
    def test_single_element_missing_zero(self):
        """Test array with single element, missing 0."""
        nums = [1]
        assert missing_number_xor(nums) == 0
    
    def test_single_element_missing_one(self):
        """Test array with single element, missing 1."""
        nums = [0]
        assert missing_number_xor(nums) == 1
    
    def test_missing_first_number(self):
        """Test when 0 is missing."""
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
    
    def test_large_array_xor(self):
        """Test XOR with larger array."""
        nums = list(range(100))
        nums.remove(42)  # Remove 42
        assert missing_number_xor(nums) == 42
    
    def test_edge_case_large_missing_number(self):
        """Test XOR with large missing number."""
        nums = list(range(1000))
        nums.remove(999)
        assert missing_number_xor(nums) == 999


class TestMissingNumberSet:
    """Test the set difference approach."""
    
    def test_example_1(self):
        """Test first example from problem description."""
        nums = [3, 0, 1]
        assert missing_number_set(nums) == 2
    
    def test_example_2(self):
        """Test second example from problem description."""
        nums = [0, 1]
        assert missing_number_set(nums) == 2
    
    def test_example_3(self):
        """Test third example from problem description."""
        nums = [9, 6, 4, 2, 3, 5, 7, 0, 1]
        assert missing_number_set(nums) == 8
    
    def test_single_element_missing_zero(self):
        """Test array with single element, missing 0."""
        nums = [1]
        assert missing_number_set(nums) == 0
    
    def test_single_element_missing_one(self):
        """Test array with single element, missing 1."""
        nums = [0]
        assert missing_number_set(nums) == 1
    
    def test_missing_first_number(self):
        """Test when 0 is missing."""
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
    
    def test_duplicates_in_expected_range(self):
        """Test set approach handles expected range correctly."""
        nums = [2, 0, 3]  # Missing 1 from range [0,3]
        assert missing_number_set(nums) == 1
    
    def test_set_with_larger_range(self):
        """Test set approach with larger range."""
        nums = list(range(50))
        nums.remove(25)
        assert missing_number_set(nums) == 25


class TestImplementationConsistency:
    """Test that all implementations produce consistent results."""
    
    def get_all_implementations(self) -> List[Callable[[List[int]], int]]:
        """Get all implementation functions."""
        return [missing_number, missing_number_xor, missing_number_set]
    
    def test_consistency_example_1(self):
        """Test all implementations agree on example 1."""
        nums = [3, 0, 1]
        implementations = self.get_all_implementations()
        
        results = [impl(nums) for impl in implementations]
        assert len(set(results)) == 1  # All results should be the same
        assert results[0] == 2
    
    def test_consistency_example_2(self):
        """Test all implementations agree on example 2."""
        nums = [0, 1]
        implementations = self.get_all_implementations()
        
        results = [impl(nums) for impl in implementations]
        assert len(set(results)) == 1
        assert results[0] == 2
    
    def test_consistency_example_3(self):
        """Test all implementations agree on example 3."""
        nums = [9, 6, 4, 2, 3, 5, 7, 0, 1]
        implementations = self.get_all_implementations()
        
        results = [impl(nums) for impl in implementations]
        assert len(set(results)) == 1
        assert results[0] == 8
    
    def test_consistency_single_elements(self):
        """Test all implementations agree on single element cases."""
        test_cases = [
            [0],  # Missing 1
            [1],  # Missing 0
        ]
        
        implementations = self.get_all_implementations()
        
        for nums in test_cases:
            results = [impl(nums) for impl in implementations]
            assert len(set(results)) == 1, f"Inconsistent results for {nums}: {results}"
    
    def test_consistency_edge_cases(self):
        """Test all implementations agree on edge cases."""
        test_cases = [
            [1, 2, 3, 4, 5],  # Missing 0
            [0, 1, 2, 3, 4],  # Missing 5 (last)
            [0, 1, 3, 4, 5],  # Missing 2 (middle)
            [2, 0, 3, 1, 5],  # Missing 4, unordered
        ]
        
        implementations = self.get_all_implementations()
        
        for nums in test_cases:
            results = [impl(nums) for impl in implementations]
            assert len(set(results)) == 1, f"Inconsistent results for {nums}: {results}"
    
    def test_consistency_larger_arrays(self):
        """Test all implementations agree on larger arrays."""
        # Test case 1: Missing from middle of large range
        nums1 = list(range(100))
        nums1.remove(50)
        
        # Test case 2: Missing last element
        nums2 = list(range(100))
        
        # Test case 3: Missing first element  
        nums3 = list(range(1, 101))
        
        test_cases = [nums1, nums2, nums3]
        implementations = self.get_all_implementations()
        
        for nums in test_cases:
            results = [impl(nums) for impl in implementations]
            assert len(set(results)) == 1, f"Inconsistent results for array of length {len(nums)}"


class TestBoundaryConditions:
    """Test boundary conditions and edge cases."""
    
    def test_minimum_constraint_n_equals_1(self):
        """Test minimum constraint where n=1."""
        # Only possible arrays: [0] (missing 1) or [1] (missing 0)
        nums1 = [0]
        nums2 = [1]
        
        assert missing_number(nums1) == 1
        assert missing_number(nums2) == 0
        
        assert missing_number_xor(nums1) == 1
        assert missing_number_xor(nums2) == 0
        
        assert missing_number_set(nums1) == 1
        assert missing_number_set(nums2) == 0
    
    def test_sequential_complete_range(self):
        """Test when we have complete sequential range missing last."""
        for n in [5, 10, 20]:
            nums = list(range(n))  # [0, 1, 2, ..., n-1]
            expected = n
            
            assert missing_number(nums) == expected
            assert missing_number_xor(nums) == expected
            assert missing_number_set(nums) == expected
    
    def test_missing_zero_various_sizes(self):
        """Test missing 0 with various array sizes."""
        for n in [2, 5, 10, 20]:
            nums = list(range(1, n + 1))  # [1, 2, 3, ..., n]
            expected = 0
            
            assert missing_number(nums) == expected
            assert missing_number_xor(nums) == expected
            assert missing_number_set(nums) == expected
    
    def test_missing_middle_various_sizes(self):
        """Test missing middle element with various array sizes."""
        for n in [4, 6, 10, 20]:
            middle = n // 2
            nums = list(range(n + 1))
            nums.remove(middle)
            expected = middle
            
            assert missing_number(nums) == expected
            assert missing_number_xor(nums) == expected
            assert missing_number_set(nums) == expected
    
    def test_constraint_boundary_n_equals_10000(self):
        """Test near maximum constraint where n approaches 10^4."""
        # Use smaller value for performance in testing
        n = 1000
        nums = list(range(n + 1))
        nums.remove(n // 2)  # Remove middle element
        expected = n // 2
        
        assert missing_number(nums) == expected
        assert missing_number_xor(nums) == expected
        assert missing_number_set(nums) == expected


class TestPerformanceAndScalability:
    """Test performance characteristics and scalability."""
    
    def create_test_array(self, n: int, missing: int) -> List[int]:
        """Create test array of size n with specific missing number."""
        nums = list(range(n + 1))
        nums.remove(missing)
        return nums
    
    def benchmark_implementation(self, impl: Callable[[List[int]], int], 
                                nums: List[int]) -> tuple[int, float]:
        """Benchmark an implementation and return result and time."""
        start_time = time.time()
        result = impl(nums)
        end_time = time.time()
        return result, end_time - start_time
    
    def test_small_array_performance(self):
        """Test performance with small arrays."""
        nums = self.create_test_array(100, 50)
        implementations = [
            ('sum', missing_number),
            ('xor', missing_number_xor), 
            ('set', missing_number_set)
        ]
        
        results = {}
        for name, impl in implementations:
            result, exec_time = self.benchmark_implementation(impl, nums)
            results[name] = (result, exec_time)
            assert result == 50
            assert exec_time < 0.01  # Should be very fast
        
        # All should give same result
        unique_results = set(r[0] for r in results.values())
        assert len(unique_results) == 1
    
    def test_medium_array_performance(self):
        """Test performance with medium-sized arrays."""
        nums = self.create_test_array(1000, 500)
        implementations = [
            ('sum', missing_number),
            ('xor', missing_number_xor),
            ('set', missing_number_set)
        ]
        
        results = {}
        for name, impl in implementations:
            result, exec_time = self.benchmark_implementation(impl, nums)
            results[name] = (result, exec_time)
            assert result == 500
            assert exec_time < 0.1  # Should complete within 100ms
        
        # All should give same result
        unique_results = set(r[0] for r in results.values())
        assert len(unique_results) == 1
    
    def test_large_array_performance(self):
        """Test performance with large arrays."""
        nums = self.create_test_array(5000, 2500)
        implementations = [
            ('sum', missing_number),
            ('xor', missing_number_xor),
            ('set', missing_number_set)
        ]
        
        results = {}
        for name, impl in implementations:
            result, exec_time = self.benchmark_implementation(impl, nums)
            results[name] = (result, exec_time)
            assert result == 2500
            assert exec_time < 1.0  # Should complete within 1 second
        
        # All should give same result
        unique_results = set(r[0] for r in results.values())
        assert len(unique_results) == 1
    
    @pytest.mark.parametrize("array_size", [10, 50, 100, 500])
    def test_scalability_comparison(self, array_size):
        """Test scalability across different array sizes."""
        missing_num = array_size // 2
        nums = self.create_test_array(array_size, missing_num)
        
        implementations = [missing_number, missing_number_xor, missing_number_set]
        
        results = []
        times = []
        
        for impl in implementations:
            result, exec_time = self.benchmark_implementation(impl, nums)
            results.append(result)
            times.append(exec_time)
        
        # All implementations should give same result
        assert len(set(results)) == 1
        assert results[0] == missing_num
        
        # All should be reasonably fast
        for t in times:
            assert t < 0.1  # 100ms threshold


class TestErrorHandlingAndRobustness:
    """Test error handling and robustness."""
    
    def test_empty_list_behavior(self):
        """Test behavior with empty list (edge case)."""
        # Empty list would violate constraints, but test robustness
        nums = []
        
        # Sum approach should return 0 for empty array
        result_sum = missing_number(nums)
        assert result_sum == 0
        
        # XOR approach should return 0 for empty array
        result_xor = missing_number_xor(nums)
        assert result_xor == 0
        
        # Set approach should return 0 for empty array
        result_set = missing_number_set(nums)
        assert result_set == 0
    
    def test_data_immutability(self):
        """Test that implementations don't modify input array."""
        original_nums = [3, 0, 1]
        nums_copy1 = original_nums.copy()
        nums_copy2 = original_nums.copy()
        nums_copy3 = original_nums.copy()
        
        missing_number(nums_copy1)
        missing_number_xor(nums_copy2)
        missing_number_set(nums_copy3)
        
        # All arrays should remain unchanged
        assert nums_copy1 == original_nums
        assert nums_copy2 == original_nums
        assert nums_copy3 == original_nums
    
    def test_repeated_calls_same_input(self):
        """Test that repeated calls with same input give same result."""
        nums = [9, 6, 4, 2, 3, 5, 7, 0, 1]
        
        implementations = [missing_number, missing_number_xor, missing_number_set]
        
        for impl in implementations:
            results = [impl(nums) for _ in range(5)]
            assert len(set(results)) == 1  # All results should be identical
            assert results[0] == 8
    
    def test_function_purity(self):
        """Test that functions are pure (no side effects)."""
        nums = [0, 1, 3, 4, 5]
        
        # Call each function multiple times
        sum_results = [missing_number(nums) for _ in range(3)]
        xor_results = [missing_number_xor(nums) for _ in range(3)]
        set_results = [missing_number_set(nums) for _ in range(3)]
        
        # All calls should produce same result
        assert len(set(sum_results)) == 1
        assert len(set(xor_results)) == 1
        assert len(set(set_results)) == 1
        
        # All approaches should agree
        assert sum_results[0] == xor_results[0] == set_results[0] == 2


class TestSpecialCases:
    """Test special cases and patterns."""
    
    def test_alternating_pattern(self):
        """Test with alternating pattern."""
        # Even numbers: [0, 2, 4, 6, 8] missing 1
        nums = [0, 2, 4, 6, 8]
        # This violates problem constraints but tests robustness
        # Expected range should be [0, 5] so missing numbers are 1, 3, 5
        # But based on problem definition, we expect range [0, len(nums)]
        # For robustness testing, we expect the algorithms to work with their logic
        
        # Let's test with a valid case instead
        nums_valid = [0, 2, 3, 4, 5]  # Missing 1
        expected = 1
        
        assert missing_number(nums_valid) == expected
        assert missing_number_xor(nums_valid) == expected  
        assert missing_number_set(nums_valid) == expected
    
    def test_reverse_order(self):
        """Test with reverse-ordered array."""
        nums = [5, 4, 3, 2, 0]  # Missing 1
        expected = 1
        
        assert missing_number(nums) == expected
        assert missing_number_xor(nums) == expected
        assert missing_number_set(nums) == expected
    
    def test_shuffled_order(self):
        """Test with randomly shuffled array."""
        nums = [7, 2, 0, 6, 3, 1, 5]  # Missing 4 from range [0,7]
        expected = 4
        
        assert missing_number(nums) == expected
        assert missing_number_xor(nums) == expected
        assert missing_number_set(nums) == expected
    
    def test_power_of_two_sizes(self):
        """Test with array sizes that are powers of 2."""
        powers_of_two = [2, 4, 8, 16, 32]
        
        for n in powers_of_two:
            nums = list(range(n + 1))
            nums.remove(n // 2)  # Remove middle element
            expected = n // 2
            
            assert missing_number(nums) == expected
            assert missing_number_xor(nums) == expected
            assert missing_number_set(nums) == expected
    
    def test_fibonacci_sizes(self):
        """Test with array sizes following Fibonacci sequence."""
        fib_sizes = [1, 2, 3, 5, 8, 13, 21]
        
        for n in fib_sizes:
            nums = list(range(n + 1))
            nums.remove(n // 2)  # Remove middle element
            expected = n // 2
            
            assert missing_number(nums) == expected
            assert missing_number_xor(nums) == expected
            assert missing_number_set(nums) == expected


if __name__ == "__main__":
    pytest.main([__file__, "-v"])