"""
Comprehensive pytest unit tests for missing_number.py

Tests cover:
- All code paths and edge cases
- Boundary conditions
- Performance considerations
- Error handling validation
"""

import pytest
import time
from typing import List
from leetcode_problems.missing_number import (
    missing_number,
    missing_number_xor,
    missing_number_set
)


class TestMissingNumberMathSum:
    """Test cases for missing_number (mathematical sum approach)."""
    
    def test_empty_array(self):
        """Test with empty array."""
        # Empty array means n=0, range is [0,0], missing number is 0
        assert missing_number([]) == 0
    
    def test_single_element_missing_zero(self):
        """Test single element array missing zero."""
        assert missing_number([1]) == 0
    
    def test_single_element_missing_one(self):
        """Test single element array missing one."""
        assert missing_number([0]) == 1
    
    def test_leetcode_example_1(self):
        """Test LeetCode example 1: [3,0,1] -> 2."""
        assert missing_number([3, 0, 1]) == 2
    
    def test_leetcode_example_2(self):
        """Test LeetCode example 2: [0,1] -> 2."""
        assert missing_number([0, 1]) == 2
    
    def test_leetcode_example_3(self):
        """Test LeetCode example 3: [9,6,4,2,3,5,7,0,1] -> 8."""
        assert missing_number([9, 6, 4, 2, 3, 5, 7, 0, 1]) == 8
    
    def test_missing_first_number(self):
        """Test when missing number is 0."""
        assert missing_number([1, 2, 3, 4]) == 0
        assert missing_number([1, 2, 3, 4, 5]) == 0
    
    def test_missing_last_number(self):
        """Test when missing number is the largest."""
        assert missing_number([0, 1, 2, 3]) == 4
        assert missing_number([0, 1, 2, 3, 4]) == 5
    
    def test_missing_middle_number(self):
        """Test when missing number is in the middle."""
        assert missing_number([0, 1, 3, 4]) == 2
        assert missing_number([0, 1, 2, 4, 5]) == 3
        assert missing_number([0, 2, 3, 4, 5]) == 1
    
    def test_two_element_arrays(self):
        """Test all possible two-element arrays."""
        assert missing_number([0, 2]) == 1
        assert missing_number([1, 2]) == 0
        assert missing_number([0, 1]) == 2
    
    def test_three_element_arrays(self):
        """Test various three-element arrays."""
        assert missing_number([0, 1, 3]) == 2
        assert missing_number([0, 2, 3]) == 1
        assert missing_number([1, 2, 3]) == 0
        assert missing_number([0, 1, 2]) == 3
    
    def test_unordered_arrays(self):
        """Test with unordered arrays."""
        assert missing_number([3, 1, 0]) == 2
        assert missing_number([4, 2, 0, 1]) == 3
        assert missing_number([5, 3, 1, 4, 0]) == 2
    
    def test_large_numbers(self):
        """Test with larger numbers."""
        # Array of size 100 missing number 50
        nums = list(range(100))
        nums.remove(50)
        assert missing_number(nums) == 50
        
        # Array of size 1000 missing number 999
        nums = list(range(999))
        assert missing_number(nums) == 999
    
    def test_sequential_arrays(self):
        """Test with sequential arrays missing different positions."""
        # Missing from beginning
        assert missing_number(list(range(1, 11))) == 0
        
        # Missing from end
        assert missing_number(list(range(10))) == 10
        
        # Missing from middle
        nums = list(range(20))
        nums.remove(10)
        assert missing_number(nums) == 10


class TestMissingNumberXOR:
    """Test cases for missing_number_xor (XOR approach)."""
    
    def test_empty_array_xor(self):
        """Test XOR approach with empty array."""
        assert missing_number_xor([]) == 0
    
    def test_single_element_xor(self):
        """Test XOR approach with single element."""
        assert missing_number_xor([1]) == 0
        assert missing_number_xor([0]) == 1
    
    def test_leetcode_examples_xor(self):
        """Test LeetCode examples with XOR approach."""
        assert missing_number_xor([3, 0, 1]) == 2
        assert missing_number_xor([0, 1]) == 2
        assert missing_number_xor([9, 6, 4, 2, 3, 5, 7, 0, 1]) == 8
    
    def test_missing_positions_xor(self):
        """Test XOR approach with missing numbers at different positions."""
        assert missing_number_xor([1, 2, 3, 4]) == 0  # Missing first
        assert missing_number_xor([0, 1, 2, 3]) == 4  # Missing last
        assert missing_number_xor([0, 1, 3, 4]) == 2  # Missing middle
    
    def test_unordered_arrays_xor(self):
        """Test XOR approach with unordered arrays."""
        assert missing_number_xor([3, 1, 0]) == 2
        assert missing_number_xor([4, 2, 0, 1]) == 3
        assert missing_number_xor([5, 3, 1, 4, 0]) == 2
    
    def test_large_arrays_xor(self):
        """Test XOR approach with large arrays."""
        nums = list(range(100))
        nums.remove(50)
        assert missing_number_xor(nums) == 50
    
    def test_xor_properties(self):
        """Test XOR properties with specific cases."""
        # XOR of identical numbers is 0
        # XOR with 0 returns the original number
        assert missing_number_xor([1, 0, 3]) == 2
        assert missing_number_xor([2, 0, 1]) == 3


class TestMissingNumberSet:
    """Test cases for missing_number_set (set difference approach)."""
    
    def test_empty_array_set(self):
        """Test set approach with empty array."""
        assert missing_number_set([]) == 0
    
    def test_single_element_set(self):
        """Test set approach with single element."""
        assert missing_number_set([1]) == 0
        assert missing_number_set([0]) == 1
    
    def test_leetcode_examples_set(self):
        """Test LeetCode examples with set approach."""
        assert missing_number_set([3, 0, 1]) == 2
        assert missing_number_set([0, 1]) == 2
        assert missing_number_set([9, 6, 4, 2, 3, 5, 7, 0, 1]) == 8
    
    def test_missing_positions_set(self):
        """Test set approach with missing numbers at different positions."""
        assert missing_number_set([1, 2, 3, 4]) == 0  # Missing first
        assert missing_number_set([0, 1, 2, 3]) == 4  # Missing last
        assert missing_number_set([0, 1, 3, 4]) == 2  # Missing middle
    
    def test_unordered_arrays_set(self):
        """Test set approach with unordered arrays."""
        assert missing_number_set([3, 1, 0]) == 2
        assert missing_number_set([4, 2, 0, 1]) == 3
        assert missing_number_set([5, 3, 1, 4, 0]) == 2
    
    def test_large_arrays_set(self):
        """Test set approach with large arrays."""
        nums = list(range(100))
        nums.remove(50)
        assert missing_number_set(nums) == 50
    
    def test_set_operations(self):
        """Test set operations with specific cases."""
        assert missing_number_set([0, 2, 3]) == 1
        assert missing_number_set([1, 3, 4]) == 0 or missing_number_set([1, 3, 4]) == 2


class TestAlgorithmConsistency:
    """Test that all algorithms produce the same results."""
    
    @pytest.mark.parametrize("test_array", [
        [],
        [0],
        [1],
        [0, 1],
        [1, 0],
        [0, 2],
        [1, 2],
        [3, 0, 1],
        [0, 1, 3],
        [9, 6, 4, 2, 3, 5, 7, 0, 1],
        [0, 1, 2, 3, 5],
        [1, 2, 3, 4, 5],
        list(range(1, 11)),  # Missing 0
        list(range(10)),     # Missing 10
    ])
    def test_all_algorithms_consistency(self, test_array):
        """Test that all three algorithms produce the same results."""
        result_sum = missing_number(test_array)
        result_xor = missing_number_xor(test_array)
        result_set = missing_number_set(test_array)
        
        assert result_sum == result_xor == result_set, \
            f"Results differ for {test_array}: Sum={result_sum}, XOR={result_xor}, Set={result_set}"
    
    def test_consistency_with_generated_arrays(self):
        """Test consistency with various generated arrays."""
        # Test arrays of different sizes with missing numbers at different positions
        for size in [5, 10, 20, 50]:
            for missing in [0, size//2, size]:
                nums = list(range(size + 1))
                nums.remove(missing)
                
                result_sum = missing_number(nums)
                result_xor = missing_number_xor(nums)
                result_set = missing_number_set(nums)
                
                assert result_sum == result_xor == result_set == missing
    
    def test_consistency_random_order(self):
        """Test consistency with randomly ordered arrays."""
        import random
        
        for _ in range(10):  # Test multiple random cases
            size = random.randint(5, 20)
            missing = random.randint(0, size)
            
            nums = list(range(size + 1))
            nums.remove(missing)
            random.shuffle(nums)
            
            result_sum = missing_number(nums)
            result_xor = missing_number_xor(nums)
            result_set = missing_number_set(nums)
            
            assert result_sum == result_xor == result_set == missing


class TestEdgeCasesAndBoundaries:
    """Test edge cases and boundary conditions."""
    
    def test_minimum_constraint_size(self):
        """Test with minimum constraint size (n=1)."""
        # According to constraints: 1 <= n <= 10^4
        assert missing_number([0]) == 1
        assert missing_number([1]) == 0
    
    def test_maximum_reasonable_size(self):
        """Test with larger arrays (reduced from 10^4 for test performance)."""
        # Test with size 1000
        nums = list(range(1000))
        nums.remove(500)  # Remove middle element
        
        assert missing_number(nums) == 500
        assert missing_number_xor(nums) == 500
        assert missing_number_set(nums) == 500
    
    def test_boundary_missing_numbers(self):
        """Test when missing number is at boundaries."""
        # Missing 0 (minimum possible)
        assert missing_number([1, 2, 3, 4, 5]) == 0
        
        # Missing maximum possible number
        assert missing_number([0, 1, 2, 3, 4]) == 5
    
    def test_all_possible_positions_small_array(self):
        """Test all possible missing positions for small arrays."""
        # For array of size 3 (range [0,3])
        assert missing_number([1, 2, 3]) == 0  # Missing 0
        assert missing_number([0, 2, 3]) == 1  # Missing 1
        assert missing_number([0, 1, 3]) == 2  # Missing 2
        assert missing_number([0, 1, 2]) == 3  # Missing 3
    
    def test_constraint_validation(self):
        """Test that inputs satisfy problem constraints."""
        # All numbers should be unique and in range [0, n]
        test_cases = [
            [0, 1, 3],      # Missing 2
            [0, 2, 3],      # Missing 1
            [1, 2, 3],      # Missing 0
            [0, 1, 2],      # Missing 3
        ]
        
        for nums in test_cases:
            n = len(nums)
            # Verify all numbers are in range [0, n]
            assert all(0 <= num <= n for num in nums)
            # Verify all numbers are unique
            assert len(nums) == len(set(nums))
            
            # All algorithms should work
            result = missing_number(nums)
            assert 0 <= result <= n


class TestPerformance:
    """Performance tests for missing number algorithms."""
    
    def test_math_sum_performance(self):
        """Test mathematical sum approach performance."""
        # Create large array
        nums = list(range(5000))
        nums.remove(2500)  # Remove middle element
        
        start_time = time.time()
        result = missing_number(nums)
        end_time = time.time()
        
        assert result == 2500
        assert end_time - start_time < 1.0  # Should complete quickly
    
    def test_xor_performance(self):
        """Test XOR approach performance."""
        nums = list(range(5000))
        nums.remove(2500)
        
        start_time = time.time()
        result = missing_number_xor(nums)
        end_time = time.time()
        
        assert result == 2500
        assert end_time - start_time < 1.0
    
    def test_set_performance(self):
        """Test set approach performance."""
        nums = list(range(5000))
        nums.remove(2500)
        
        start_time = time.time()
        result = missing_number_set(nums)
        end_time = time.time()
        
        assert result == 2500
        assert end_time - start_time < 1.0
    
    def test_performance_comparison(self):
        """Compare performance of all three approaches."""
        nums = list(range(1000))
        nums.remove(500)
        
        # Test mathematical sum
        start_time = time.time()
        result_sum = missing_number(nums)
        sum_time = time.time() - start_time
        
        # Test XOR
        start_time = time.time()
        result_xor = missing_number_xor(nums)
        xor_time = time.time() - start_time
        
        # Test set
        start_time = time.time()
        result_set = missing_number_set(nums)
        set_time = time.time() - start_time
        
        # All should produce same result
        assert result_sum == result_xor == result_set == 500
        
        # All should complete quickly
        assert sum_time < 1.0
        assert xor_time < 1.0
        assert set_time < 1.0
    
    def test_worst_case_performance(self):
        """Test worst-case performance scenarios."""
        # Missing last element (might be worst case for some algorithms)
        nums = list(range(1000))
        
        start_time = time.time()
        result = missing_number(nums)
        end_time = time.time()
        
        assert result == 1000
        assert end_time - start_time < 1.0


class TestErrorHandling:
    """Test error handling and input validation."""
    
    def test_none_input(self):
        """Test behavior with None input."""
        with pytest.raises(TypeError):
            missing_number(None)
        
        with pytest.raises(TypeError):
            missing_number_xor(None)
        
        with pytest.raises(TypeError):
            missing_number_set(None)
    
    def test_non_list_input(self):
        """Test behavior with non-list input."""
        with pytest.raises(TypeError):
            missing_number("not a list")
        
        # XOR raises TypeError when trying to XOR int with string
        with pytest.raises(TypeError):
            missing_number_xor("not a list")
        
        # Set approach works with iterables but gives unexpected results
        result = missing_number_set("abc")
        assert isinstance(result, int)  # Should not crash
    
    def test_invalid_number_types(self):
        """Test behavior with invalid number types."""
        # Float numbers - actually work with the math approach
        result = missing_number([0, 1.5, 2])
        assert isinstance(result, (int, float))
        
        # String numbers will cause TypeError in sum()
        with pytest.raises(TypeError):
            missing_number([0, "1", 2])
    
    def test_duplicate_numbers(self):
        """Test behavior with duplicate numbers (violates constraints)."""
        # This violates the constraint that all numbers are unique
        # The algorithms might still work but give unexpected results
        nums_with_duplicates = [0, 1, 1, 3]
        
        # Results might be unpredictable with duplicates
        result_sum = missing_number(nums_with_duplicates)
        result_xor = missing_number_xor(nums_with_duplicates)
        result_set = missing_number_set(nums_with_duplicates)
        
        # We can't assert specific values since input violates constraints
        # But functions should not crash
        assert isinstance(result_sum, int)
        assert isinstance(result_xor, int)
        assert isinstance(result_set, int)
    
    def test_out_of_range_numbers(self):
        """Test behavior with numbers outside valid range."""
        # Numbers outside [0, n] range
        nums_out_of_range = [0, 1, 5]  # 5 is outside [0, 3] for n=3
        
        # Algorithms might still work but results are undefined
        result_sum = missing_number(nums_out_of_range)
        result_xor = missing_number_xor(nums_out_of_range)
        result_set = missing_number_set(nums_out_of_range)
        
        # Functions should not crash
        assert isinstance(result_sum, int)
        assert isinstance(result_xor, int)
        assert isinstance(result_set, int)


class TestSpecialCases:
    """Test special cases and patterns."""
    
    def test_reverse_order_arrays(self):
        """Test with arrays in reverse order."""
        assert missing_number([4, 3, 2, 0]) == 1
        assert missing_number([5, 4, 3, 2, 1]) == 0
        assert missing_number([4, 3, 2, 1, 0]) == 5
    
    def test_alternating_patterns(self):
        """Test with alternating patterns."""
        assert missing_number([0, 2, 4, 1, 5]) == 3
        assert missing_number([1, 3, 5, 0, 2]) == 4
    
    def test_clustered_numbers(self):
        """Test with numbers that violate the constraint (out of range)."""
        # Note: These violate the constraint that numbers should be in [0, n]
        # Numbers clustered at beginning with out-of-range value
        # [0, 1, 2, 6] has n=4, so valid range is [0,4], but 6 is outside
        # Math: expected_sum = 4*5//2 = 10, actual_sum = 9, missing = 1
        assert missing_number([0, 1, 2, 6]) == 1
        
        # Numbers clustered at end with out-of-range values
        # [0, 4, 5, 6] has n=4, so valid range is [0,4], but 5,6 are outside
        # Math: expected_sum = 10, actual_sum = 15, missing = -5
        assert missing_number([0, 4, 5, 6]) == -5
    
    def test_single_gap_patterns(self):
        """Test patterns with single gaps."""
        # Gap at different positions
        assert missing_number([1, 2, 3, 4, 5]) == 0  # Gap at start
        assert missing_number([0, 2, 3, 4, 5]) == 1  # Gap at position 1
        assert missing_number([0, 1, 3, 4, 5]) == 2  # Gap at position 2
        assert missing_number([0, 1, 2, 4, 5]) == 3  # Gap at position 3
        assert missing_number([0, 1, 2, 3, 5]) == 4  # Gap at position 4
        assert missing_number([0, 1, 2, 3, 4]) == 5  # Gap at end
    
    def test_mathematical_properties(self):
        """Test mathematical properties of the algorithms."""
        # Sum approach: expected_sum - actual_sum = missing
        nums = [0, 1, 3, 4]
        n = len(nums)
        expected_sum = n * (n + 1) // 2  # 4 * 5 // 2 = 10
        actual_sum = sum(nums)  # 0 + 1 + 3 + 4 = 8
        expected_missing = expected_sum - actual_sum  # 10 - 8 = 2
        
        assert missing_number(nums) == expected_missing == 2
    
    def test_xor_properties_detailed(self):
        """Test XOR properties in detail."""
        # XOR properties: a ^ a = 0, a ^ 0 = a
        # For [0, 1, 3], missing 2:
        # result = 3 (length)
        # result ^= 0 ^ 0 = 3 ^ 0 = 3
        # result ^= 1 ^ 1 = 3 ^ 0 = 3  
        # result ^= 2 ^ 3 = 3 ^ 2 ^ 3 = 2
        
        nums = [0, 1, 3]
        assert missing_number_xor(nums) == 2


class TestDataIntegrity:
    """Test that algorithms don't modify input data."""
    
    def test_input_array_unchanged(self):
        """Test that input array is not modified."""
        original = [3, 0, 1]
        test_array = original.copy()
        
        result_sum = missing_number(test_array)
        assert test_array == original
        
        result_xor = missing_number_xor(test_array)
        assert test_array == original
        
        result_set = missing_number_set(test_array)
        assert test_array == original
        
        # All should give same result
        assert result_sum == result_xor == result_set == 2
    
    def test_multiple_calls_consistency(self):
        """Test that multiple calls give consistent results."""
        nums = [9, 6, 4, 2, 3, 5, 7, 0, 1]
        
        # Multiple calls should give same result
        results_sum = [missing_number(nums) for _ in range(5)]
        results_xor = [missing_number_xor(nums) for _ in range(5)]
        results_set = [missing_number_set(nums) for _ in range(5)]
        
        assert all(r == 8 for r in results_sum)
        assert all(r == 8 for r in results_xor)
        assert all(r == 8 for r in results_set)
    
    def test_different_list_objects_same_content(self):
        """Test with different list objects containing same content."""
        content = [0, 1, 3, 4]
        
        list1 = content.copy()
        list2 = list(content)
        list3 = [x for x in content]
        
        result1 = missing_number(list1)
        result2 = missing_number(list2)
        result3 = missing_number(list3)
        
        assert result1 == result2 == result3 == 2


if __name__ == "__main__":
    pytest.main([__file__, "-v"])