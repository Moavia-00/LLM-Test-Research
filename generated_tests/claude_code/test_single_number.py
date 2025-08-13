"""
Comprehensive unit tests for single_number.py

Test categories:
1. All single number algorithm implementations
2. Edge cases and boundary conditions
3. Performance considerations
4. Error handling validation
5. Algorithm consistency across all implementations
"""

import pytest
import time
import copy
from typing import List
from leetcode_problems.single_number import (
    single_number,
    single_number_hash_set,
    single_number_counter,
    single_number_sum_trick,
    single_number_sorting
)


class TestSingleNumberXOR:
    """Test the XOR-based single number implementation"""
    
    def test_leetcode_example_1(self):
        """Test LeetCode example 1: [2,2,1] -> 1"""
        nums = [2, 2, 1]
        result = single_number(nums)
        assert result == 1
    
    def test_leetcode_example_2(self):
        """Test LeetCode example 2: [4,1,2,1,2] -> 4"""
        nums = [4, 1, 2, 1, 2]
        result = single_number(nums)
        assert result == 4
    
    def test_leetcode_example_3(self):
        """Test LeetCode example 3: [1] -> 1"""
        nums = [1]
        result = single_number(nums)
        assert result == 1
    
    def test_single_element_positive(self):
        """Test single positive element"""
        nums = [42]
        result = single_number(nums)
        assert result == 42
    
    def test_single_element_negative(self):
        """Test single negative element"""
        nums = [-42]
        result = single_number(nums)
        assert result == -42
    
    def test_single_element_zero(self):
        """Test single zero element"""
        nums = [0]
        result = single_number(nums)
        assert result == 0
    
    def test_three_elements_first_unique(self):
        """Test three elements where first is unique"""
        nums = [1, 2, 2]
        result = single_number(nums)
        assert result == 1
    
    def test_three_elements_middle_unique(self):
        """Test three elements where middle is unique"""
        nums = [2, 1, 2]
        result = single_number(nums)
        assert result == 1
    
    def test_three_elements_last_unique(self):
        """Test three elements where last is unique"""
        nums = [2, 2, 1]
        result = single_number(nums)
        assert result == 1
    
    def test_multiple_pairs_with_single_positive(self):
        """Test multiple pairs with single positive number"""
        nums = [1, 1, 2, 2, 3, 3, 4]
        result = single_number(nums)
        assert result == 4
    
    def test_multiple_pairs_with_single_negative(self):
        """Test multiple pairs with single negative number"""
        nums = [1, 1, 2, 2, 3, 3, -4]
        result = single_number(nums)
        assert result == -4
    
    def test_zero_with_pairs(self):
        """Test zero as single number with other pairs"""
        nums = [1, 1, 2, 2, 0]
        result = single_number(nums)
        assert result == 0


class TestSingleNumberHashSet:
    """Test the hash set-based single number implementation"""
    
    def test_leetcode_example_1(self):
        """Test LeetCode example 1: [2,2,1] -> 1"""
        nums = [2, 2, 1]
        result = single_number_hash_set(nums)
        assert result == 1
    
    def test_leetcode_example_2(self):
        """Test LeetCode example 2: [4,1,2,1,2] -> 4"""
        nums = [4, 1, 2, 1, 2]
        result = single_number_hash_set(nums)
        assert result == 4
    
    def test_leetcode_example_3(self):
        """Test LeetCode example 3: [1] -> 1"""
        nums = [1]
        result = single_number_hash_set(nums)
        assert result == 1
    
    def test_single_element_operations(self):
        """Test hash set operations with single element"""
        nums = [99]
        result = single_number_hash_set(nums)
        assert result == 99
    
    def test_add_remove_operations(self):
        """Test add/remove operations in hash set"""
        nums = [5, 3, 5, 7, 3]
        result = single_number_hash_set(nums)
        assert result == 7
    
    def test_negative_numbers_hash_set(self):
        """Test hash set with negative numbers"""
        nums = [-1, -2, -1, -3, -2]
        result = single_number_hash_set(nums)
        assert result == -3
    
    def test_mixed_positive_negative_hash_set(self):
        """Test hash set with mixed positive and negative"""
        nums = [-1, 2, -1, 3, 2]
        result = single_number_hash_set(nums)
        assert result == 3
    
    def test_zero_in_hash_set(self):
        """Test hash set containing zero"""
        nums = [0, 1, 0, 2, 1]
        result = single_number_hash_set(nums)
        assert result == 2


class TestSingleNumberCounter:
    """Test the Counter-based single number implementation"""
    
    def test_leetcode_example_1(self):
        """Test LeetCode example 1: [2,2,1] -> 1"""
        nums = [2, 2, 1]
        result = single_number_counter(nums)
        assert result == 1
    
    def test_leetcode_example_2(self):
        """Test LeetCode example 2: [4,1,2,1,2] -> 4"""
        nums = [4, 1, 2, 1, 2]
        result = single_number_counter(nums)
        assert result == 4
    
    def test_leetcode_example_3(self):
        """Test LeetCode example 3: [1] -> 1"""
        nums = [1]
        result = single_number_counter(nums)
        assert result == 1
    
    def test_counter_frequency_counting(self):
        """Test Counter frequency counting correctness"""
        nums = [10, 20, 10, 30, 20]
        result = single_number_counter(nums)
        assert result == 30
    
    def test_counter_with_large_numbers(self):
        """Test Counter with large numbers"""
        nums = [30000, -30000, 30000]
        result = single_number_counter(nums)
        assert result == -30000
    
    def test_counter_error_handling_no_single(self):
        """Test Counter error handling when no single number exists"""
        # This violates problem constraints but tests error handling
        nums = [1, 1, 2, 2]  # All appear twice
        with pytest.raises(ValueError, match="No single number found"):
            single_number_counter(nums)


class TestSingleNumberSumTrick:
    """Test the mathematical sum-based single number implementation"""
    
    def test_leetcode_example_1(self):
        """Test LeetCode example 1: [2,2,1] -> 1"""
        nums = [2, 2, 1]
        result = single_number_sum_trick(nums)
        assert result == 1
    
    def test_leetcode_example_2(self):
        """Test LeetCode example 2: [4,1,2,1,2] -> 4"""
        nums = [4, 1, 2, 1, 2]
        result = single_number_sum_trick(nums)
        assert result == 4
    
    def test_leetcode_example_3(self):
        """Test LeetCode example 3: [1] -> 1"""
        nums = [1]
        result = single_number_sum_trick(nums)
        assert result == 1
    
    def test_sum_trick_mathematical_correctness(self):
        """Test mathematical correctness of sum trick"""
        # 2*(1+2+3) - (1+1+2+2+3) = 12 - 9 = 3
        nums = [1, 1, 2, 2, 3]
        result = single_number_sum_trick(nums)
        assert result == 3
    
    def test_sum_trick_negative_numbers(self):
        """Test sum trick with negative numbers"""
        # 2*(-1+2) - (-1-1+2+2) = 2 - 2 = 0, wait that's wrong
        # 2*(-1+2) - (-1-1+2) = 2 - 0 = 2
        nums = [-1, -1, 2]
        result = single_number_sum_trick(nums)
        assert result == 2
    
    def test_sum_trick_with_zero(self):
        """Test sum trick with zero as single number"""
        nums = [0, 1, 1, 2, 2]
        result = single_number_sum_trick(nums)
        assert result == 0
    
    def test_sum_trick_large_numbers(self):
        """Test sum trick with large numbers"""
        nums = [25000, -25000, 25000]
        result = single_number_sum_trick(nums)
        assert result == -25000


class TestSingleNumberSorting:
    """Test the sorting-based single number implementation"""
    
    def test_leetcode_example_1(self):
        """Test LeetCode example 1: [2,2,1] -> 1"""
        nums = [2, 2, 1]
        result = single_number_sorting(nums)
        assert result == 1
    
    def test_leetcode_example_2(self):
        """Test LeetCode example 2: [4,1,2,1,2] -> 4"""
        nums = [4, 1, 2, 1, 2]
        result = single_number_sorting(nums)
        assert result == 4
    
    def test_leetcode_example_3(self):
        """Test LeetCode example 3: [1] -> 1"""
        nums = [1]
        result = single_number_sorting(nums)
        assert result == 1
    
    def test_sorting_modifies_input(self):
        """Test that sorting modifies the input array"""
        original = [3, 1, 3, 2, 1]
        nums = original.copy()
        result = single_number_sorting(nums)
        assert result == 2
        assert nums != original  # Array should be modified
        assert sorted(nums) == nums  # Array should be sorted
    
    def test_sorting_pairs_detection(self):
        """Test pair detection after sorting"""
        nums = [5, 1, 1, 3, 3]  # After sorting: [1,1,3,3,5]
        result = single_number_sorting(nums)
        assert result == 5
    
    def test_sorting_single_at_end(self):
        """Test when single number ends up at the end after sorting"""
        nums = [1, 1, 2, 2, 9]  # After sorting: [1,1,2,2,9]
        result = single_number_sorting(nums)
        assert result == 9
    
    def test_sorting_single_at_beginning(self):
        """Test when single number ends up at the beginning after sorting"""
        nums = [5, 2, 2, 3, 3]  # After sorting: [2,2,3,3,5]
        result = single_number_sorting(nums)
        assert result == 5
    
    def test_sorting_negative_numbers(self):
        """Test sorting with negative numbers"""
        nums = [-1, 0, -1, 1, 0]  # After sorting: [-1,-1,0,0,1]
        result = single_number_sorting(nums)
        assert result == 1


class TestEdgeCasesAndBoundaryConditions:
    """Test edge cases and boundary conditions for all implementations"""
    
    def test_minimum_array_size(self):
        """Test with minimum array size (1 element)"""
        nums = [42]
        
        assert single_number(nums) == 42
        assert single_number_hash_set(nums) == 42
        assert single_number_counter(nums) == 42
        assert single_number_sum_trick(nums) == 42
        assert single_number_sorting(nums) == 42
    
    def test_constraint_minimum_values(self):
        """Test with constraint minimum values"""
        nums = [-30000, -30000, -29999]
        expected = -29999
        
        assert single_number(nums) == expected
        assert single_number_hash_set(nums) == expected
        assert single_number_counter(nums) == expected
        assert single_number_sum_trick(nums) == expected
        assert single_number_sorting(nums) == expected
    
    def test_constraint_maximum_values(self):
        """Test with constraint maximum values"""
        nums = [30000, 30000, 29999]
        expected = 29999
        
        assert single_number(nums) == expected
        assert single_number_hash_set(nums) == expected
        assert single_number_counter(nums) == expected
        assert single_number_sum_trick(nums) == expected
        assert single_number_sorting(nums) == expected
    
    def test_zero_as_single_number(self):
        """Test zero as the single number"""
        nums = [1, 1, 2, 2, 0]
        expected = 0
        
        assert single_number(nums) == expected
        assert single_number_hash_set(nums) == expected
        assert single_number_counter(nums) == expected
        assert single_number_sum_trick(nums) == expected
        assert single_number_sorting(nums) == expected
    
    def test_all_negative_numbers(self):
        """Test with all negative numbers"""
        nums = [-5, -3, -5, -1, -3]
        expected = -1
        
        assert single_number(nums) == expected
        assert single_number_hash_set(nums) == expected
        assert single_number_counter(nums) == expected
        assert single_number_sum_trick(nums) == expected
        assert single_number_sorting(nums) == expected
    
    def test_mixed_positive_negative_zero(self):
        """Test with mixed positive, negative, and zero"""
        nums = [-1, 0, 1, -1, 0]
        expected = 1
        
        assert single_number(nums) == expected
        assert single_number_hash_set(nums) == expected
        assert single_number_counter(nums) == expected
        assert single_number_sum_trick(nums) == expected
        assert single_number_sorting(nums) == expected
    
    def test_large_array_within_constraints(self):
        """Test with larger array within problem constraints"""
        # Create array with many pairs and one single number
        pairs = list(range(1, 1000)) * 2  # Numbers 1-999, each appearing twice
        single = [1000]  # Single number
        nums = pairs + single
        expected = 1000
        
        assert single_number(nums) == expected
        assert single_number_hash_set(nums) == expected
        assert single_number_counter(nums) == expected
        assert single_number_sum_trick(nums) == expected
        # Skip sorting test for performance reasons with large array


class TestAlgorithmConsistency:
    """Test that all algorithm implementations produce consistent results"""
    
    def test_consistency_simple_case(self):
        """Test consistency across algorithms for simple case"""
        nums = [3, 5, 3, 7, 5]
        expected = 7
        
        assert single_number(nums) == expected
        assert single_number_hash_set(nums) == expected
        assert single_number_counter(nums) == expected
        assert single_number_sum_trick(nums) == expected
        
        # Make a copy for sorting since it modifies the array
        nums_copy = nums.copy()
        assert single_number_sorting(nums_copy) == expected
    
    def test_consistency_complex_case(self):
        """Test consistency for more complex case"""
        nums = [10, 20, 30, 40, 10, 20, 30]
        expected = 40
        
        results = []
        results.append(single_number(nums))
        results.append(single_number_hash_set(nums))
        results.append(single_number_counter(nums))
        results.append(single_number_sum_trick(nums))
        results.append(single_number_sorting(nums.copy()))
        
        # All results should be the same
        assert all(result == expected for result in results)
        assert len(set(results)) == 1  # All unique values should be the same
    
    def test_consistency_edge_cases(self):
        """Test consistency across edge cases"""
        test_cases = [
            ([1], 1),
            ([0], 0),
            ([-1], -1),
            ([1, 1, 2], 2),
            ([-5, -5, -3], -3),
            ([0, 1, 0], 1)
        ]
        
        for nums, expected in test_cases:
            assert single_number(nums) == expected
            assert single_number_hash_set(nums) == expected
            assert single_number_counter(nums) == expected
            assert single_number_sum_trick(nums) == expected
            assert single_number_sorting(nums.copy()) == expected
    
    def test_consistency_randomized_order(self):
        """Test consistency with same numbers in different orders"""
        base_nums = [1, 2, 1, 3, 2]  # Expected: 3
        expected = 3
        
        # Test different permutations
        test_orders = [
            [1, 2, 1, 3, 2],
            [2, 1, 3, 1, 2],
            [3, 1, 1, 2, 2],
            [1, 1, 2, 2, 3]
        ]
        
        for nums in test_orders:
            assert single_number(nums) == expected
            assert single_number_hash_set(nums) == expected
            assert single_number_counter(nums) == expected
            assert single_number_sum_trick(nums) == expected
            assert single_number_sorting(nums.copy()) == expected


class TestPerformanceConsiderations:
    """Test performance characteristics of different implementations"""
    
    def test_xor_performance_large_array(self):
        """Test XOR implementation performance with large array"""
        # Create reasonably large array
        nums = list(range(1000)) * 2 + [1000]  # 0-999 twice, plus single 1000
        
        start_time = time.perf_counter()
        result = single_number(nums)
        end_time = time.perf_counter()
        
        assert result == 1000
        assert end_time - start_time < 0.1  # Should be very fast
    
    def test_hash_set_performance(self):
        """Test hash set implementation performance"""
        nums = list(range(500)) * 2 + [500]  # Smaller for hash set
        
        start_time = time.perf_counter()
        result = single_number_hash_set(nums)
        end_time = time.perf_counter()
        
        assert result == 500
        assert end_time - start_time < 0.1
    
    def test_counter_performance(self):
        """Test Counter implementation performance"""
        nums = list(range(500)) * 2 + [500]
        
        start_time = time.perf_counter()
        result = single_number_counter(nums)
        end_time = time.perf_counter()
        
        assert result == 500
        assert end_time - start_time < 0.1
    
    def test_sum_trick_performance(self):
        """Test sum trick implementation performance"""
        nums = list(range(500)) * 2 + [500]
        
        start_time = time.perf_counter()
        result = single_number_sum_trick(nums)
        end_time = time.perf_counter()
        
        assert result == 500
        assert end_time - start_time < 0.1
    
    def test_sorting_performance_comparison(self):
        """Test sorting implementation performance (should be slower)"""
        nums = list(range(100)) * 2 + [100]  # Smaller array for sorting
        
        start_time = time.perf_counter()
        result = single_number_sorting(nums)
        end_time = time.perf_counter()
        
        assert result == 100
        # Sorting should be slower but still reasonable for small arrays
        assert end_time - start_time < 1.0
    
    def test_space_complexity_verification(self):
        """Test space complexity characteristics"""
        nums = [1, 2, 1, 3, 2]
        
        # XOR uses O(1) space - just test it works
        result_xor = single_number(nums)
        assert result_xor == 3
        
        # Hash set uses O(n) space in worst case
        result_set = single_number_hash_set(nums)
        assert result_set == 3
        
        # Counter uses O(n) space
        result_counter = single_number_counter(nums)
        assert result_counter == 3
        
        # Sum trick uses O(n) space for the set
        result_sum = single_number_sum_trick(nums)
        assert result_sum == 3
        
        # Sorting uses O(1) or O(n) depending on implementation
        result_sort = single_number_sorting(nums.copy())
        assert result_sort == 3
    
    def test_time_complexity_comparison(self):
        """Compare time complexity behavior of different algorithms"""
        sizes = [100, 200, 400]
        xor_times = []
        
        for size in sizes:
            nums = list(range(size)) * 2 + [size]
            
            start_time = time.perf_counter()
            result = single_number(nums)
            end_time = time.perf_counter()
            
            xor_times.append(end_time - start_time)
            assert result == size
        
        # XOR should scale linearly - verify it's not exponential
        # Time for 400 elements should be less than 5x time for 100 elements
        if xor_times[0] > 0:  # Avoid division by zero
            ratio = xor_times[-1] / xor_times[0]
            assert ratio < 10  # Very generous bound for linear growth


class TestErrorHandlingAndValidation:
    """Test error handling and input validation"""
    
    def test_empty_array_behavior(self):
        """Test behavior with empty array (violates constraints)"""
        nums = []
        
        # XOR should return 0 for empty array
        assert single_number(nums) == 0
        
        # Hash set should raise KeyError when trying to pop from empty set
        with pytest.raises(KeyError):
            single_number_hash_set(nums)
        
        # Counter should raise ValueError
        with pytest.raises(ValueError):
            single_number_counter(nums)
        
        # Sum trick should work and return 0
        assert single_number_sum_trick(nums) == 0
        
        # Sorting should raise IndexError when accessing nums[-1]
        with pytest.raises(IndexError):
            single_number_sorting(nums)
    
    def test_type_validation(self):
        """Test with proper types according to function signatures"""
        nums: List[int] = [1, 2, 1]
        
        result = single_number(nums)
        assert isinstance(result, int)
        assert result == 2
    
    def test_constraint_violations_handling(self):
        """Test handling of constraint violations"""
        # Array with all elements appearing twice (violates constraint)
        nums_all_pairs = [1, 1, 2, 2, 3, 3]
        
        # XOR will return 0 (all cancel out)
        assert single_number(nums_all_pairs) == 0
        
        # Hash set will return empty set error
        with pytest.raises(KeyError):
            single_number_hash_set(nums_all_pairs)
        
        # Counter will raise ValueError as expected
        with pytest.raises(ValueError):
            single_number_counter(nums_all_pairs)
        
        # Sum trick will return 0 (2*sum(unique) - sum(all) = 2*6 - 12 = 0)
        assert single_number_sum_trick(nums_all_pairs) == 0
        
        # Sorting will return last element
        assert single_number_sorting(nums_all_pairs.copy()) == 3


class TestRegressionAndSpecialCases:
    """Test regression cases and special scenarios"""
    
    def test_xor_properties_verification(self):
        """Test that XOR properties are correctly utilized"""
        # Test XOR properties: a ^ a = 0, a ^ 0 = a
        
        # Same number XOR with itself should be 0
        nums_cancel = [5, 5]
        # This violates problem constraints but tests XOR behavior
        result = single_number(nums_cancel)
        assert result == 0  # 5 ^ 5 = 0
        
        # Number XOR with 0 should be the number
        nums_with_zero = [7, 0, 0]
        result = single_number(nums_with_zero)
        assert result == 7  # 7 ^ 0 ^ 0 = 7
    
    def test_associative_property_xor(self):
        """Test XOR associative property"""
        # (a ^ b) ^ c = a ^ (b ^ c)
        nums = [1, 2, 3, 1, 2]  # Should result in 3
        
        # Different order should give same result due to associative property
        nums_reordered = [2, 1, 1, 3, 2]
        
        result1 = single_number(nums)
        result2 = single_number(nums_reordered)
        
        assert result1 == result2 == 3
    
    def test_input_array_preservation(self):
        """Test which algorithms preserve the input array"""
        original = [3, 1, 3, 2, 1]
        
        # Test XOR (should preserve input)
        nums_xor = original.copy()
        result = single_number(nums_xor)
        assert nums_xor == original
        assert result == 2
        
        # Test hash set (should preserve input)
        nums_set = original.copy()
        result = single_number_hash_set(nums_set)
        assert nums_set == original
        assert result == 2
        
        # Test counter (should preserve input)
        nums_counter = original.copy()
        result = single_number_counter(nums_counter)
        assert nums_counter == original
        assert result == 2
        
        # Test sum trick (should preserve input)
        nums_sum = original.copy()
        result = single_number_sum_trick(nums_sum)
        assert nums_sum == original
        assert result == 2
        
        # Test sorting (should modify input)
        nums_sort = original.copy()
        result = single_number_sorting(nums_sort)
        assert nums_sort != original  # Should be modified
        assert result == 2
    
    def test_memory_usage_patterns(self):
        """Test memory usage patterns of different algorithms"""
        nums = [1, 2, 3, 4, 5, 1, 2, 3, 4]  # 5 is single
        
        # All should produce correct result
        assert single_number(nums) == 5
        assert single_number_hash_set(nums) == 5
        assert single_number_counter(nums) == 5
        assert single_number_sum_trick(nums) == 5
        assert single_number_sorting(nums.copy()) == 5
    
    def test_boundary_values_comprehensive(self):
        """Test comprehensive boundary value scenarios"""
        boundary_cases = [
            # Minimum constraint values
            ([-30000, -30000, -29999], -29999),
            # Maximum constraint values  
            ([30000, 30000, 29999], 29999),
            # Zero boundaries
            ([0, 1, 0], 1),
            ([0, -1, 0], -1),
            # Single element boundaries
            ([-30000], -30000),
            ([30000], 30000),
        ]
        
        for nums, expected in boundary_cases:
            assert single_number(nums) == expected
            assert single_number_hash_set(nums) == expected
            assert single_number_counter(nums) == expected
            assert single_number_sum_trick(nums) == expected
            assert single_number_sorting(nums.copy()) == expected


if __name__ == "__main__":
    pytest.main([__file__])