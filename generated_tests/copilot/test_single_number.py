import pytest
import time
import copy
from typing import List, Callable
from leetcode_problems.single_number import (
    single_number,
    single_number_hash_set,
    single_number_counter,
    single_number_sum_trick,
    single_number_sorting
)


class TestSingleNumberBase:
    """Base test class with common test data and utilities."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        # All functions to test
        self.functions = [
            single_number,
            single_number_hash_set,
            single_number_counter,
            single_number_sum_trick,
            single_number_sorting
        ]
    
    def run_test_for_all_functions(self, nums: List[int], expected: int):
        """Helper to run the same test for all implementations."""
        for func in self.functions:
            # Create a copy for functions that might modify input
            nums_copy = copy.deepcopy(nums)
            result = func(nums_copy)
            assert result == expected, f"Function {func.__name__} failed for input {nums}"


class TestBasicFunctionality(TestSingleNumberBase):
    """Test basic functionality with standard cases."""
    
    def test_single_element_array(self):
        """Test with array containing only one element."""
        nums = [1]
        expected = 1
        self.run_test_for_all_functions(nums, expected)
    
    def test_example_1_from_problem(self):
        """Test example 1: [2,2,1] -> 1."""
        nums = [2, 2, 1]
        expected = 1
        self.run_test_for_all_functions(nums, expected)
    
    def test_example_2_from_problem(self):
        """Test example 2: [4,1,2,1,2] -> 4."""
        nums = [4, 1, 2, 1, 2]
        expected = 4
        self.run_test_for_all_functions(nums, expected)
    
    def test_example_3_from_problem(self):
        """Test example 3: [1] -> 1."""
        nums = [1]
        expected = 1
        self.run_test_for_all_functions(nums, expected)
    
    def test_three_elements_middle_single(self):
        """Test with three elements where middle is single."""
        nums = [5, 7, 5]
        expected = 7
        self.run_test_for_all_functions(nums, expected)
    
    def test_three_elements_first_single(self):
        """Test with three elements where first is single."""
        nums = [3, 8, 8]
        expected = 3
        self.run_test_for_all_functions(nums, expected)
    
    def test_three_elements_last_single(self):
        """Test with three elements where last is single."""
        nums = [9, 9, 6]
        expected = 6
        self.run_test_for_all_functions(nums, expected)


class TestBoundaryConditions(TestSingleNumberBase):
    """Test boundary conditions and edge cases."""
    
    def test_negative_numbers(self):
        """Test with negative numbers."""
        nums = [-1, -2, -1, -3, -2]
        expected = -3
        self.run_test_for_all_functions(nums, expected)
    
    def test_zero_in_array(self):
        """Test with zero in the array."""
        nums = [0, 1, 0, 2, 1]
        expected = 2
        self.run_test_for_all_functions(nums, expected)
    
    def test_zero_as_single_number(self):
        """Test with zero as the single number."""
        nums = [1, 0, 1, 2, 2]
        expected = 0
        self.run_test_for_all_functions(nums, expected)
    
    def test_large_positive_numbers(self):
        """Test with large positive numbers within constraints."""
        nums = [30000, 29999, 30000, 29998, 29999]
        expected = 29998
        self.run_test_for_all_functions(nums, expected)
    
    def test_large_negative_numbers(self):
        """Test with large negative numbers within constraints."""
        nums = [-30000, -29999, -30000, -29998, -29999]
        expected = -29998
        self.run_test_for_all_functions(nums, expected)
    
    def test_maximum_constraint_values(self):
        """Test with maximum constraint values."""
        nums = [30000, -30000, 30000]
        expected = -30000
        self.run_test_for_all_functions(nums, expected)
    
    def test_mixed_positive_negative(self):
        """Test with mix of positive and negative numbers."""
        nums = [-5, 10, -5, -8, 10]
        expected = -8
        self.run_test_for_all_functions(nums, expected)


class TestLargeArrays(TestSingleNumberBase):
    """Test with larger arrays to check performance and correctness."""
    
    def test_large_array_single_at_beginning(self):
        """Test large array with single number at beginning."""
        nums = [99999]  # Single number (outside pair range)
        # Add many pairs
        for i in range(1, 1000):
            nums.extend([i, i])
        expected = 99999
        self.run_test_for_all_functions(nums, expected)
    
    def test_large_array_single_at_end(self):
        """Test large array with single number at end."""
        nums = []
        # Add many pairs
        for i in range(1, 1000):
            nums.extend([i, i])
        nums.append(99999)  # Single number at end (outside pair range)
        expected = 99999
        self.run_test_for_all_functions(nums, expected)
    
    def test_large_array_single_in_middle(self):
        """Test large array with single number in middle."""
        nums = []
        # Add some pairs
        for i in range(1, 500):
            nums.extend([i, i])
        nums.append(99999)  # Single number in middle (outside pair range)
        # Add more pairs
        for i in range(500, 1000):
            nums.extend([i, i])
        expected = 99999
        self.run_test_for_all_functions(nums, expected)
    
    def test_maximum_size_array(self):
        """Test with array close to maximum constraint size."""
        # Create array with 999 pairs + 1 single = 1999 elements (under 30k limit)
        nums = [99999]  # Single number
        for i in range(1000, 1999):
            nums.extend([i, i])
        expected = 99999
        self.run_test_for_all_functions(nums, expected)


class TestSpecificImplementations:
    """Test specific behaviors of individual implementations."""
    
    def test_xor_implementation_properties(self):
        """Test XOR implementation specific properties."""
        # XOR should work with any order
        nums1 = [1, 2, 3, 2, 1]
        nums2 = [2, 1, 3, 1, 2]
        assert single_number(nums1) == single_number(nums2) == 3
    
    def test_hash_set_implementation_empty_set_after_pairs(self):
        """Test hash set implementation correctly removes pairs."""
        nums = [5, 3, 5, 3, 7]
        result = single_number_hash_set(nums)
        assert result == 7
    
    def test_counter_implementation_frequency_counting(self):
        """Test counter implementation correctly counts frequencies."""
        nums = [1, 1, 2, 2, 3]
        result = single_number_counter(nums)
        assert result == 3
    
    def test_sum_trick_mathematical_property(self):
        """Test sum trick implementation mathematical property."""
        nums = [4, 1, 2, 1, 2]
        # sum of unique: 4 + 1 + 2 = 7, total sum: 10
        # 2 * 7 - 10 = 4
        result = single_number_sum_trick(nums)
        assert result == 4
    
    def test_sorting_implementation_modifies_input(self):
        """Test that sorting implementation modifies input array."""
        nums = [3, 1, 3, 2, 1]
        original = nums.copy()
        result = single_number_sorting(nums)
        assert result == 2
        assert nums != original  # Input should be modified (sorted)
        assert sorted(original) == nums  # Should be sorted version


class TestErrorHandling:
    """Test error handling and invalid inputs."""
    
    def test_counter_no_single_number_error(self):
        """Test counter implementation error when no single number exists."""
        # This violates the problem constraints, but tests error handling
        nums = [1, 1, 2, 2]  # No single number
        with pytest.raises(ValueError, match="No single number found"):
            single_number_counter(nums)
    
    def test_hash_set_empty_set_error(self):
        """Test hash set implementation with no single number."""
        # This would cause KeyError when trying to pop from empty set
        nums = [1, 1, 2, 2]  # No single number
        with pytest.raises(KeyError):
            single_number_hash_set(nums)
    
    def test_empty_array_behavior(self):
        """Test behavior with empty array (violates constraints but tests robustness)."""
        nums = []
        
        # XOR implementation should return 0
        assert single_number(nums) == 0
        
        # Hash set should raise KeyError
        with pytest.raises(KeyError):
            single_number_hash_set(nums)
        
        # Counter should raise ValueError
        with pytest.raises(ValueError):
            single_number_counter(nums)
        
        # Sum trick should return 0
        assert single_number_sum_trick(nums) == 0
        
        # Sorting should raise IndexError
        with pytest.raises(IndexError):
            single_number_sorting(nums)


class TestPerformance:
    """Test performance characteristics of different implementations."""
    
    def setup_method(self):
        """Set up performance test data."""
        # Create a reasonably large test case
        self.large_nums = [99999]  # Single number
        for i in range(1, 5000):
            self.large_nums.extend([i, i])
        self.expected = 99999
    
    def test_xor_performance(self):
        """Test XOR implementation performance."""
        start_time = time.time()
        result = single_number(self.large_nums.copy())
        elapsed = time.time() - start_time
        
        assert result == self.expected
        assert elapsed < 0.1  # Should be very fast
    
    def test_hash_set_performance(self):
        """Test hash set implementation performance."""
        start_time = time.time()
        result = single_number_hash_set(self.large_nums.copy())
        elapsed = time.time() - start_time
        
        assert result == self.expected
        assert elapsed < 0.1  # Should be reasonably fast
    
    def test_counter_performance(self):
        """Test counter implementation performance."""
        start_time = time.time()
        result = single_number_counter(self.large_nums.copy())
        elapsed = time.time() - start_time
        
        assert result == self.expected
        assert elapsed < 0.1  # Should be reasonably fast
    
    def test_sum_trick_performance(self):
        """Test sum trick implementation performance."""
        start_time = time.time()
        result = single_number_sum_trick(self.large_nums.copy())
        elapsed = time.time() - start_time
        
        assert result == self.expected
        assert elapsed < 0.1  # Should be reasonably fast
    
    def test_sorting_performance(self):
        """Test sorting implementation performance."""
        start_time = time.time()
        result = single_number_sorting(self.large_nums.copy())
        elapsed = time.time() - start_time
        
        assert result == self.expected
        # Sorting is O(n log n), so it might be slower but should still be reasonable
        assert elapsed < 1.0


class TestDataIntegrity:
    """Test that functions don't have unintended side effects."""
    
    def test_input_preservation_xor(self):
        """Test XOR implementation doesn't modify input."""
        nums = [1, 2, 3, 2, 1]
        original = nums.copy()
        single_number(nums)
        assert nums == original
    
    def test_input_preservation_hash_set(self):
        """Test hash set implementation doesn't modify input."""
        nums = [1, 2, 3, 2, 1]
        original = nums.copy()
        single_number_hash_set(nums)
        assert nums == original
    
    def test_input_preservation_counter(self):
        """Test counter implementation doesn't modify input."""
        nums = [1, 2, 3, 2, 1]
        original = nums.copy()
        single_number_counter(nums)
        assert nums == original
    
    def test_input_preservation_sum_trick(self):
        """Test sum trick implementation doesn't modify input."""
        nums = [1, 2, 3, 2, 1]
        original = nums.copy()
        single_number_sum_trick(nums)
        assert nums == original
    
    def test_input_modification_sorting(self):
        """Test sorting implementation properly modifies input."""
        nums = [3, 1, 3, 2, 1]
        original = nums.copy()
        result = single_number_sorting(nums)
        assert result == 2
        assert nums != original
        assert nums == sorted(original)


class TestConsistencyAcrossImplementations:
    """Test that all implementations give consistent results."""
    
    def test_consistency_random_cases(self):
        """Test consistency across implementations for various cases."""
        test_cases = [
            [1],
            [1, 2, 1],
            [4, 1, 2, 1, 2],
            [0, 1, 0],
            [-1, -2, -1],
            [100, 200, 300, 200, 100],
            [-5, 10, -5, -8, 10],
            [42, 10, 20, 30, 10, 20, 30]
        ]
        
        functions = [
            single_number,
            single_number_hash_set,
            single_number_counter,
            single_number_sum_trick,
            single_number_sorting
        ]
        
        for nums in test_cases:
            results = []
            for func in functions:
                nums_copy = copy.deepcopy(nums)
                results.append(func(nums_copy))
            
            # All results should be the same
            assert len(set(results)) == 1, f"Inconsistent results for {nums}: {results}"
    
    def test_consistency_edge_cases(self):
        """Test consistency for edge cases."""
        edge_cases = [
            [0],
            [-1],
            [30000, -30000, 30000],
            [-30000, 30000, -30000],
            [1, 1, 2, 2, 0]
        ]
        
        functions = [
            single_number,
            single_number_hash_set,
            single_number_counter,
            single_number_sum_trick,
            single_number_sorting
        ]
        
        for nums in edge_cases:
            results = []
            for func in functions:
                nums_copy = copy.deepcopy(nums)
                results.append(func(nums_copy))
            
            # All results should be the same
            assert len(set(results)) == 1, f"Inconsistent results for {nums}: {results}"


class TestMemoryEfficiency:
    """Test memory usage characteristics."""
    
    def test_xor_constant_space(self):
        """Test XOR implementation uses constant space."""
        # This is more of a conceptual test - XOR should use O(1) space
        nums = list(range(1000)) + list(range(1, 1000))  # 0 is single
        result = single_number(nums)
        assert result == 0
    
    def test_space_complexity_differences(self):
        """Test that different implementations have different space requirements."""
        # While we can't directly measure memory, we can verify they work
        # with larger datasets and trust their documented complexity
        nums = [i for i in range(1, 1000)] + [i for i in range(1, 1000)] + [0]
        
        # All should find the single number (0)
        assert single_number(nums.copy()) == 0
        assert single_number_hash_set(nums.copy()) == 0
        assert single_number_counter(nums.copy()) == 0
        assert single_number_sum_trick(nums.copy()) == 0
        assert single_number_sorting(nums.copy()) == 0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
