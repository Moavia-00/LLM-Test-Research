"""
Comprehensive pytest unit tests for LeetCode Problem 27: Remove Element

This test suite provides complete coverage including:
- All code paths and normal operation
- Edge cases and boundary conditions  
- Performance considerations
- Error handling validation
- Clear, descriptive test names
"""

import pytest
from typing import List
import time
import copy
from leetcode_problems.remove_element import remove_element


class TestRemoveElement:
    """Test class for remove_element function with comprehensive coverage."""
    
    # Normal operation tests
    def test_remove_element_basic_case_example_1(self):
        """Test example 1 from problem description: [3,2,2,3], val=3."""
        nums = [3, 2, 2, 3]
        original_nums = copy.deepcopy(nums)
        result = remove_element(nums, 3)
        
        assert result == 2
        # First k elements should not contain val
        assert all(nums[i] != 3 for i in range(result))
        # Should contain the expected elements (order may vary)
        expected_elements = [x for x in original_nums if x != 3]
        actual_elements = sorted(nums[:result])
        assert sorted(expected_elements) == actual_elements
    
    def test_remove_element_basic_case_example_2(self):
        """Test example 2 from problem description: [0,1,2,2,3,0,4,2], val=2."""
        nums = [0, 1, 2, 2, 3, 0, 4, 2]
        original_nums = copy.deepcopy(nums)
        result = remove_element(nums, 2)
        
        assert result == 5
        # First k elements should not contain val
        assert all(nums[i] != 2 for i in range(result))
        # Should contain the expected elements
        expected_elements = [x for x in original_nums if x != 2]
        actual_elements = sorted(nums[:result])
        assert sorted(expected_elements) == actual_elements
    
    def test_remove_element_no_occurrences(self):
        """Test when val is not present in the array."""
        nums = [1, 2, 3, 4, 5]
        original_nums = copy.deepcopy(nums)
        result = remove_element(nums, 9)
        
        assert result == 5
        assert nums[:result] == original_nums
    
    def test_remove_element_partial_occurrences(self):
        """Test removing some but not all elements."""
        nums = [1, 2, 1, 3, 1, 4]
        result = remove_element(nums, 1)
        
        assert result == 3
        expected_remaining = [2, 3, 4]
        assert sorted(nums[:result]) == sorted(expected_remaining)
    
    def test_remove_element_mixed_values(self):
        """Test with mixed positive and zero values."""
        nums = [0, 1, 0, 2, 0, 3]
        result = remove_element(nums, 0)
        
        assert result == 3
        expected_remaining = [1, 2, 3]
        assert sorted(nums[:result]) == sorted(expected_remaining)
    
    # Edge cases
    def test_remove_element_empty_array(self):
        """Test with empty array."""
        nums = []
        result = remove_element(nums, 5)
        
        assert result == 0
        assert nums == []
    
    def test_remove_element_single_element_match(self):
        """Test single element array where element equals val."""
        nums = [5]
        result = remove_element(nums, 5)
        
        assert result == 0
    
    def test_remove_element_single_element_no_match(self):
        """Test single element array where element does not equal val."""
        nums = [5]
        original_nums = copy.deepcopy(nums)
        result = remove_element(nums, 3)
        
        assert result == 1
        assert nums[:result] == original_nums
    
    def test_remove_element_all_elements_same_match(self):
        """Test when all elements equal val."""
        nums = [7, 7, 7, 7, 7]
        result = remove_element(nums, 7)
        
        assert result == 0
    
    def test_remove_element_all_elements_same_no_match(self):
        """Test when all elements are same but don't equal val."""
        nums = [7, 7, 7, 7, 7]
        original_nums = copy.deepcopy(nums)
        result = remove_element(nums, 3)
        
        assert result == 5
        assert nums[:result] == original_nums
    
    def test_remove_element_alternating_pattern(self):
        """Test with alternating pattern of val and non-val."""
        nums = [1, 2, 1, 2, 1, 2]
        result = remove_element(nums, 1)
        
        assert result == 3
        assert all(nums[i] == 2 for i in range(result))
    
    # Boundary condition tests based on constraints
    def test_remove_element_maximum_array_length(self):
        """Test with maximum array length (100 elements)."""
        nums = list(range(100))  # [0, 1, 2, ..., 99]
        result = remove_element(nums, 50)
        
        assert result == 99
        assert 50 not in nums[:result]
        assert len(set(nums[:result])) == 99  # All unique values except 50
    
    def test_remove_element_maximum_value(self):
        """Test with maximum value (50) in array and as val."""
        nums = [0, 25, 50, 30, 50, 10]
        result = remove_element(nums, 50)
        
        assert result == 4
        assert 50 not in nums[:result]
    
    def test_remove_element_maximum_val_parameter(self):
        """Test with maximum val parameter (100)."""
        nums = [0, 25, 50, 30, 45, 10]
        original_nums = copy.deepcopy(nums)
        result = remove_element(nums, 100)
        
        assert result == 6
        assert nums[:result] == original_nums
    
    def test_remove_element_minimum_values(self):
        """Test with minimum values (all zeros)."""
        nums = [0, 0, 0, 0]
        result = remove_element(nums, 0)
        
        assert result == 0
    
    def test_remove_element_val_zero(self):
        """Test removing zero values."""
        nums = [0, 1, 0, 2, 0, 3]
        result = remove_element(nums, 0)
        
        assert result == 3
        expected_remaining = [1, 2, 3]
        assert sorted(nums[:result]) == sorted(expected_remaining)
    
    # Performance tests
    def test_remove_element_performance_large_array_no_matches(self):
        """Test performance with large array where no elements match val."""
        nums = list(range(100))
        start_time = time.time()
        result = remove_element(nums, 999)
        end_time = time.time()
        
        assert result == 100
        assert (end_time - start_time) < 0.01  # Should complete in < 10ms
    
    def test_remove_element_performance_large_array_all_matches(self):
        """Test performance with large array where all elements match val."""
        nums = [42] * 100
        start_time = time.time()
        result = remove_element(nums, 42)
        end_time = time.time()
        
        assert result == 0
        assert (end_time - start_time) < 0.01  # Should complete in < 10ms
    
    def test_remove_element_performance_worst_case(self):
        """Test performance worst case: alternating pattern."""
        nums = [1, 2] * 50  # 100 elements alternating between 1 and 2
        start_time = time.time()
        result = remove_element(nums, 1)
        end_time = time.time()
        
        assert result == 50
        assert all(nums[i] == 2 for i in range(result))
        assert (end_time - start_time) < 0.01  # Should complete in < 10ms
    
    # Error handling and input validation tests
    def test_remove_element_type_validation_nums_not_list(self):
        """Test that function handles non-list input gracefully."""
        with pytest.raises((TypeError, AttributeError)):
            remove_element("not_a_list", 5)
    
    def test_remove_element_type_validation_val_not_int(self):
        """Test that function handles non-integer val gracefully."""
        nums = [1, 2, 3]
        # This should work with type coercion or raise TypeError
        try:
            result = remove_element(nums, "5")
            # If it works, val was coerced to int
            assert isinstance(result, int)
        except TypeError:
            # Expected behavior if strict type checking
            pass
    
    def test_remove_element_none_input_nums(self):
        """Test handling of None as nums parameter."""
        with pytest.raises((TypeError, AttributeError)):
            remove_element(None, 5)
    
    def test_remove_element_nums_with_none_elements(self):
        """Test array containing None values."""
        nums = [1, None, 2, None, 3]
        # This should either work or raise TypeError
        try:
            result = remove_element(nums, None)
            assert result == 3  # Should remove the None values
            assert None not in nums[:result]
        except TypeError:
            # Expected if function doesn't handle None elements
            pass
    
    # Additional edge cases for thorough coverage
    def test_remove_element_duplicate_consecutive_elements(self):
        """Test with multiple consecutive duplicates."""
        nums = [1, 1, 1, 2, 2, 3, 3, 3, 3]
        result = remove_element(nums, 1)
        
        assert result == 6
        assert 1 not in nums[:result]
        expected_count = {2: 2, 3: 4}
        actual_elements = nums[:result]
        for val, count in expected_count.items():
            assert actual_elements.count(val) == count
    
    def test_remove_element_maintains_relative_order(self):
        """Test that relative order of non-removed elements is maintained."""
        nums = [1, 2, 3, 1, 4, 1, 5]
        result = remove_element(nums, 1)
        
        assert result == 4
        assert nums[:result] == [2, 3, 4, 5]
    
    def test_remove_element_modifies_array_in_place(self):
        """Test that the function modifies the array in-place."""
        nums = [1, 2, 3, 4, 5]
        original_id = id(nums)
        result = remove_element(nums, 3)
        
        assert id(nums) == original_id  # Same object
        assert result == 4
        assert nums[:result] == [1, 2, 4, 5]
    
    def test_remove_element_return_type_is_int(self):
        """Test that return value is always an integer."""
        nums = [1, 2, 3]
        result = remove_element(nums, 2)
        
        assert isinstance(result, int)
        assert result >= 0
    
    # Parametrized tests for comprehensive coverage
    @pytest.mark.parametrize("nums,val,expected_length", [
        ([3, 2, 2, 3], 3, 2),
        ([0, 1, 2, 2, 3, 0, 4, 2], 2, 5),
        ([1], 1, 0),
        ([1], 2, 1),
        ([], 1, 0),
        ([1, 1, 1], 1, 0),
        ([1, 2, 3], 4, 3),
        ([0, 0, 0, 0, 0], 0, 0),
        ([1, 2, 1, 3, 1, 4, 1], 1, 3),
    ])
    def test_remove_element_parametrized(self, nums, val, expected_length):
        """Parametrized test covering various scenarios."""
        original_nums = copy.deepcopy(nums)
        result = remove_element(nums, val)
        
        assert result == expected_length
        if result > 0:
            assert all(nums[i] != val for i in range(result))
            # Check that remaining elements are from original array
            remaining_elements = nums[:result]
            original_without_val = [x for x in original_nums if x != val]
            assert sorted(remaining_elements) == sorted(original_without_val) 