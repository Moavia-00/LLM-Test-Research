"""
Comprehensive unit tests for search_insert_position.py

Test categories:
1. Basic functionality - finding existing targets
2. Insertion positions for missing targets  
3. Edge cases and boundary conditions
4. Performance considerations
5. Error handling validation
"""

import pytest
import time
from typing import List
from leetcode_problems.search_insert_position import search_insert


class TestSearchInsertBasicFunctionality:
    """Test basic functionality - finding existing targets"""
    
    def test_find_target_at_beginning(self):
        """Test finding target at the start of array"""
        nums = [1, 3, 5, 6]
        target = 1
        result = search_insert(nums, target)
        assert result == 0
    
    def test_find_target_at_middle(self):
        """Test finding target in the middle of array"""
        nums = [1, 3, 5, 6]
        target = 5
        result = search_insert(nums, target)
        assert result == 2
    
    def test_find_target_at_end(self):
        """Test finding target at the end of array"""
        nums = [1, 3, 5, 6]
        target = 6
        result = search_insert(nums, target)
        assert result == 3
    
    def test_find_target_single_element_match(self):
        """Test finding target in single element array"""
        nums = [5]
        target = 5
        result = search_insert(nums, target)
        assert result == 0
    
    def test_find_target_two_element_first(self):
        """Test finding first element in two element array"""
        nums = [1, 3]
        target = 1
        result = search_insert(nums, target)
        assert result == 0
    
    def test_find_target_two_element_second(self):
        """Test finding second element in two element array"""
        nums = [1, 3]
        target = 3
        result = search_insert(nums, target)
        assert result == 1


class TestSearchInsertMissingTargets:
    """Test insertion positions for missing targets"""
    
    def test_insert_before_all_elements(self):
        """Test insertion position before all elements"""
        nums = [1, 3, 5, 6]
        target = 0
        result = search_insert(nums, target)
        assert result == 0
    
    def test_insert_between_elements_case1(self):
        """Test insertion position between first and second elements"""
        nums = [1, 3, 5, 6]
        target = 2
        result = search_insert(nums, target)
        assert result == 1
    
    def test_insert_between_elements_case2(self):
        """Test insertion position between middle elements"""
        nums = [1, 3, 5, 6]
        target = 4
        result = search_insert(nums, target)
        assert result == 2
    
    def test_insert_after_all_elements(self):
        """Test insertion position after all elements"""
        nums = [1, 3, 5, 6]
        target = 7
        result = search_insert(nums, target)
        assert result == 4
    
    def test_insert_single_element_before(self):
        """Test insertion before single element"""
        nums = [5]
        target = 3
        result = search_insert(nums, target)
        assert result == 0
    
    def test_insert_single_element_after(self):
        """Test insertion after single element"""
        nums = [5]
        target = 7
        result = search_insert(nums, target)
        assert result == 1
    
    def test_insert_two_elements_before(self):
        """Test insertion before first element in two element array"""
        nums = [3, 5]
        target = 1
        result = search_insert(nums, target)
        assert result == 0
    
    def test_insert_two_elements_middle(self):
        """Test insertion between elements in two element array"""
        nums = [3, 5]
        target = 4
        result = search_insert(nums, target)
        assert result == 1
    
    def test_insert_two_elements_after(self):
        """Test insertion after last element in two element array"""
        nums = [3, 5]
        target = 7
        result = search_insert(nums, target)
        assert result == 2


class TestSearchInsertEdgeCases:
    """Test edge cases and boundary conditions"""
    
    def test_minimum_array_size(self):
        """Test with minimum array size (constraint: 1 <= nums.length)"""
        nums = [1]
        target = 1
        result = search_insert(nums, target)
        assert result == 0
    
    def test_minimum_value_constraints(self):
        """Test with minimum values (-10^4)"""
        nums = [-10000, -5000, 0, 5000]
        target = -10000
        result = search_insert(nums, target)
        assert result == 0
    
    def test_maximum_value_constraints(self):
        """Test with maximum values (10^4)"""
        nums = [-5000, 0, 5000, 10000]
        target = 10000
        result = search_insert(nums, target)
        assert result == 3
    
    def test_negative_numbers_only(self):
        """Test with array containing only negative numbers"""
        nums = [-10, -5, -2, -1]
        target = -3
        result = search_insert(nums, target)
        assert result == 2
    
    def test_positive_numbers_only(self):
        """Test with array containing only positive numbers"""
        nums = [1, 5, 10, 15]
        target = 7
        result = search_insert(nums, target)
        assert result == 2
    
    def test_mixed_negative_positive(self):
        """Test with mixed negative and positive numbers"""
        nums = [-5, -1, 0, 3, 7]
        target = 2
        result = search_insert(nums, target)
        assert result == 3
    
    def test_zero_in_array(self):
        """Test with zero in the array"""
        nums = [-2, 0, 2, 4]
        target = 0
        result = search_insert(nums, target)
        assert result == 1
    
    def test_target_zero_not_in_array(self):
        """Test with target zero not in array"""
        nums = [-2, 1, 3, 5]
        target = 0
        result = search_insert(nums, target)
        assert result == 1
    
    def test_consecutive_numbers(self):
        """Test with consecutive numbers"""
        nums = [1, 2, 3, 4, 5]
        target = 3
        result = search_insert(nums, target)
        assert result == 2
    
    def test_large_gaps_between_numbers(self):
        """Test with large gaps between array elements"""
        nums = [1, 100, 1000, 10000]
        target = 500
        result = search_insert(nums, target)
        assert result == 2


class TestSearchInsertBoundaryConditions:
    """Test specific boundary conditions that could cause off-by-one errors"""
    
    def test_boundary_left_equals_right_found(self):
        """Test when left equals right and target is found"""
        nums = [5]
        target = 5
        result = search_insert(nums, target)
        assert result == 0
    
    def test_boundary_left_equals_right_not_found_before(self):
        """Test when left equals right and target should be inserted before"""
        nums = [5]
        target = 3
        result = search_insert(nums, target)
        assert result == 0
    
    def test_boundary_left_equals_right_not_found_after(self):
        """Test when left equals right and target should be inserted after"""
        nums = [5]
        target = 7
        result = search_insert(nums, target)
        assert result == 1
    
    def test_boundary_mid_calculation_even_length(self):
        """Test mid calculation with even length array"""
        nums = [1, 2, 3, 4]
        target = 2
        result = search_insert(nums, target)
        assert result == 1
    
    def test_boundary_mid_calculation_odd_length(self):
        """Test mid calculation with odd length array"""
        nums = [1, 2, 3, 4, 5]
        target = 3
        result = search_insert(nums, target)
        assert result == 2
    
    def test_boundary_target_equals_first_element(self):
        """Test when target equals first element"""
        nums = [10, 20, 30, 40]
        target = 10
        result = search_insert(nums, target)
        assert result == 0
    
    def test_boundary_target_equals_last_element(self):
        """Test when target equals last element"""
        nums = [10, 20, 30, 40]
        target = 40
        result = search_insert(nums, target)
        assert result == 3
    
    def test_boundary_target_one_less_than_first(self):
        """Test when target is one less than first element"""
        nums = [10, 20, 30, 40]
        target = 9
        result = search_insert(nums, target)
        assert result == 0
    
    def test_boundary_target_one_more_than_last(self):
        """Test when target is one more than last element"""
        nums = [10, 20, 30, 40]
        target = 41
        result = search_insert(nums, target)
        assert result == 4


class TestSearchInsertPerformanceConsiderations:
    """Test performance characteristics and scalability"""
    
    def test_large_array_performance(self):
        """Test performance with large array (near constraint limit)"""
        # Create array with 1000 elements (smaller than 10^4 for reasonable test time)
        nums = list(range(1, 2001, 2))  # [1, 3, 5, ..., 1999]
        target = 1001
        
        start_time = time.time()
        result = search_insert(nums, target)
        end_time = time.time()
        
        assert result == 500
        # Should complete quickly due to O(log n) complexity
        assert end_time - start_time < 0.1  # Should complete in under 100ms
    
    def test_performance_worst_case_not_found_beginning(self):
        """Test performance when target should be inserted at beginning"""
        nums = list(range(10, 1010))  # [10, 11, 12, ..., 1009]
        target = 5
        
        start_time = time.time()
        result = search_insert(nums, target)
        end_time = time.time()
        
        assert result == 0
        assert end_time - start_time < 0.1
    
    def test_performance_worst_case_not_found_end(self):
        """Test performance when target should be inserted at end"""
        nums = list(range(1, 1001))  # [1, 2, 3, ..., 1000]
        target = 1500
        
        start_time = time.time()
        result = search_insert(nums, target)
        end_time = time.time()
        
        assert result == 1000
        assert end_time - start_time < 0.1
    
    def test_binary_search_logarithmic_behavior(self):
        """Test that the algorithm exhibits O(log n) behavior"""
        # Test with different array sizes and verify search steps
        test_sizes = [16, 32, 64, 128, 256]
        times = []
        
        for size in test_sizes:
            nums = list(range(1, size + 1))
            target = size + 1  # Target not in array
            
            start_time = time.perf_counter()
            for _ in range(100):  # Run multiple times for more accurate timing
                search_insert(nums, target)
            end_time = time.perf_counter()
            
            times.append(end_time - start_time)
        
        # Verify that time doesn't grow linearly (loose check)
        # Time for 256 elements should be much less than 16x time for 16 elements
        assert times[-1] < times[0] * 5  # Very generous bound for O(log n)
    
    def test_constraint_maximum_array_length(self):
        """Test with array approaching maximum constraint length"""
        # Use smaller size for practical testing
        nums = list(range(0, 2000, 2))  # 1000 elements
        target = 999  # Odd number, should be inserted at index 500
        
        result = search_insert(nums, target)
        assert result == 500


class TestSearchInsertErrorHandling:
    """Test error handling and input validation"""
    
    def test_empty_array_behavior(self):
        """Test behavior with empty array (violates constraint but test robustness)"""
        nums = []
        target = 5
        
        # The function should handle this gracefully
        # Based on the algorithm, it should return 0
        result = search_insert(nums, target)
        assert result == 0
    
    def test_type_validation_nums_list(self):
        """Test that nums parameter accepts List[int]"""
        nums: List[int] = [1, 2, 3, 4]
        target: int = 3
        result = search_insert(nums, target)
        assert result == 2
    
    def test_type_validation_target_int(self):
        """Test that target parameter accepts int"""
        nums = [1, 2, 3, 4]
        target = int(3)
        result = search_insert(nums, target)
        assert result == 2
    
    def test_algorithm_correctness_against_constraints(self):
        """Test that algorithm works correctly within all stated constraints"""
        # Test with constraint boundary values
        nums = [-10000, -1, 0, 1, 10000]
        
        # Test minimum target value
        result_min = search_insert(nums, -10000)
        assert result_min == 0
        
        # Test maximum target value  
        result_max = search_insert(nums, 10000)
        assert result_max == 4
        
        # Test target within range
        result_mid = search_insert(nums, 0)
        assert result_mid == 2


class TestSearchInsertRegressionCases:
    """Test cases that might catch common implementation bugs"""
    
    def test_integer_overflow_protection(self):
        """Test that mid calculation doesn't cause integer overflow"""
        # In Python, integer overflow is not an issue, but test large indices
        nums = list(range(-5000, 5001))  # 10001 elements
        target = 0
        result = search_insert(nums, target)
        assert result == 5000  # 0 is at index 5000
    
    def test_off_by_one_prevention_left_boundary(self):
        """Test prevention of off-by-one errors at left boundary"""
        nums = [2, 4, 6, 8]
        target = 1  # Should insert at index 0
        result = search_insert(nums, target)
        assert result == 0
    
    def test_off_by_one_prevention_right_boundary(self):
        """Test prevention of off-by-one errors at right boundary"""
        nums = [2, 4, 6, 8]
        target = 9  # Should insert at index 4 (after last element)
        result = search_insert(nums, target)
        assert result == 4
    
    def test_infinite_loop_prevention(self):
        """Test that algorithm terminates correctly in all cases"""
        test_cases = [
            ([1], 0),
            ([1], 1), 
            ([1], 2),
            ([1, 3], 0),
            ([1, 3], 1),
            ([1, 3], 2),
            ([1, 3], 3),
            ([1, 3], 4),
        ]
        
        for nums, target in test_cases:
            # Should complete without hanging
            result = search_insert(nums, target)
            assert isinstance(result, int)
            assert 0 <= result <= len(nums)
    
    def test_duplicate_prevention_verification(self):
        """Verify that distinct values constraint is properly handled"""
        # According to constraints, nums contains distinct values
        # Test with various distinct arrays
        test_arrays = [
            [1, 3, 5, 7, 9],
            [-5, -3, -1, 1, 3],
            [100, 200, 300, 400, 500],
        ]
        
        for nums in test_arrays:
            # Test finding each element
            for i, target in enumerate(nums):
                result = search_insert(nums, target)
                assert result == i
            
            # Test insertion positions between elements
            for i in range(len(nums) - 1):
                mid_value = (nums[i] + nums[i + 1]) // 2
                if mid_value != nums[i] and mid_value != nums[i + 1]:
                    result = search_insert(nums, mid_value)
                    assert result == i + 1


class TestSearchInsertComprehensiveScenarios:
    """Comprehensive test scenarios combining multiple aspects"""
    
    def test_leetcode_examples_verification(self):
        """Verify all examples from the problem statement"""
        # Example 1: nums = [1,3,5,6], target = 5, output = 2
        assert search_insert([1, 3, 5, 6], 5) == 2
        
        # Example 2: nums = [1,3,5,6], target = 2, output = 1  
        assert search_insert([1, 3, 5, 6], 2) == 1
        
        # Example 3: nums = [1,3,5,6], target = 7, output = 4
        assert search_insert([1, 3, 5, 6], 7) == 4
    
    def test_comprehensive_array_sizes(self):
        """Test with various array sizes within constraints"""
        sizes_to_test = [1, 2, 3, 5, 8, 13, 21, 50, 100]
        
        for size in sizes_to_test:
            nums = list(range(1, size * 2, 2))  # [1, 3, 5, 7, ...]
            
            # Test finding each element
            for i, target in enumerate(nums):
                assert search_insert(nums, target) == i
            
            # Test insertion at beginning
            assert search_insert(nums, 0) == 0
            
            # Test insertion at end
            assert search_insert(nums, size * 2) == size
    
    def test_stress_test_various_targets(self):
        """Stress test with many different target values"""
        nums = [-100, -50, 0, 25, 50, 75, 100, 150, 200]
        
        # Test targets that should be found
        expected_found = {
            -100: 0, -50: 1, 0: 2, 25: 3, 
            50: 4, 75: 5, 100: 6, 150: 7, 200: 8
        }
        
        for target, expected_idx in expected_found.items():
            assert search_insert(nums, target) == expected_idx
        
        # Test targets that should be inserted
        expected_insert = {
            -150: 0, -75: 1, -25: 2, 10: 3, 37: 4,
            60: 5, 80: 6, 125: 7, 175: 8, 300: 9
        }
        
        for target, expected_idx in expected_insert.items():
            assert search_insert(nums, target) == expected_idx


if __name__ == "__main__":
    pytest.main([__file__])