import pytest
import time
from leetcode_problems.remove_element import remove_element


class TestRemoveElement:
    """Test suite for remove_element function"""
    
    # Basic functionality tests
    def test_empty_array(self):
        """Test empty array returns 0"""
        nums = []
        result = remove_element(nums, 1)
        assert result == 0
        assert nums == []
    
    def test_single_element_match(self):
        """Test single element that matches val"""
        nums = [3]
        result = remove_element(nums, 3)
        assert result == 0
        # First 0 elements should not contain val (vacuously true)
    
    def test_single_element_no_match(self):
        """Test single element that doesn't match val"""
        nums = [3]
        result = remove_element(nums, 5)
        assert result == 1
        assert nums[0] == 3
    
    def test_no_occurrences(self):
        """Test array with no occurrences of val"""
        nums = [1, 2, 4, 5]
        original = nums.copy()
        result = remove_element(nums, 3)
        assert result == 4
        assert nums[:result] == original
    
    def test_all_occurrences(self):
        """Test array where all elements equal val"""
        nums = [2, 2, 2, 2]
        result = remove_element(nums, 2)
        assert result == 0
        # No elements should remain
    
    def test_mixed_occurrences(self):
        """Test array with some occurrences of val"""
        nums = [1, 2, 3, 2, 4]
        result = remove_element(nums, 2)
        assert result == 3
        # First 3 elements should not contain 2
        remaining = nums[:result]
        assert 2 not in remaining
        assert set(remaining).issubset({1, 3, 4})
    
    # LeetCode examples
    def test_leetcode_example_1(self):
        """Test LeetCode example 1: [3,2,2,3], val=3 -> 2"""
        nums = [3, 2, 2, 3]
        result = remove_element(nums, 3)
        assert result == 2
        remaining = nums[:result]
        assert 3 not in remaining
        assert remaining.count(2) == 2
    
    def test_leetcode_example_2(self):
        """Test LeetCode example 2: [0,1,2,2,3,0,4,2], val=2 -> 5"""
        nums = [0, 1, 2, 2, 3, 0, 4, 2]
        result = remove_element(nums, 2)
        assert result == 5
        remaining = nums[:result]
        assert 2 not in remaining
        assert set(remaining) == {0, 1, 3, 4}
        assert remaining.count(0) == 2  # Two zeros should remain
    
    # Edge cases with different positions
    def test_val_at_beginning(self):
        """Test val occurrences at the beginning"""
        nums = [3, 3, 1, 2, 4]
        result = remove_element(nums, 3)
        assert result == 3
        remaining = nums[:result]
        assert 3 not in remaining
        assert set(remaining) == {1, 2, 4}
    
    def test_val_at_end(self):
        """Test val occurrences at the end"""
        nums = [1, 2, 4, 3, 3]
        result = remove_element(nums, 3)
        assert result == 3
        remaining = nums[:result]
        assert 3 not in remaining
        assert set(remaining) == {1, 2, 4}
    
    def test_val_in_middle(self):
        """Test val occurrences in the middle"""
        nums = [1, 3, 3, 2, 4]
        result = remove_element(nums, 3)
        assert result == 3
        remaining = nums[:result]
        assert 3 not in remaining
        assert set(remaining) == {1, 2, 4}
    
    def test_alternating_pattern(self):
        """Test alternating val and non-val elements"""
        nums = [1, 3, 2, 3, 4, 3, 5]
        result = remove_element(nums, 3)
        assert result == 4
        remaining = nums[:result]
        assert 3 not in remaining
        assert set(remaining) == {1, 2, 4, 5}
    
    def test_consecutive_vals(self):
        """Test consecutive occurrences of val"""
        nums = [1, 3, 3, 3, 2, 4]
        result = remove_element(nums, 3)
        assert result == 3
        remaining = nums[:result]
        assert 3 not in remaining
        assert set(remaining) == {1, 2, 4}
    
    # Boundary value tests
    def test_minimum_constraint_values(self):
        """Test with minimum constraint values"""
        nums = [0, 0, 1, 2]
        result = remove_element(nums, 0)
        assert result == 2
        remaining = nums[:result]
        assert 0 not in remaining
        assert set(remaining) == {1, 2}
    
    def test_maximum_constraint_values(self):
        """Test with maximum constraint values"""
        nums = [50, 49, 50, 48]
        result = remove_element(nums, 50)
        assert result == 2
        remaining = nums[:result]
        assert 50 not in remaining
        assert set(remaining) == {49, 48}
    
    def test_val_outside_array_range(self):
        """Test val that's outside the range of array elements"""
        nums = [1, 2, 3, 4, 5]
        original = nums.copy()
        result = remove_element(nums, 100)  # val > max array element
        assert result == 5
        assert nums[:result] == original
    
    def test_val_below_array_range(self):
        """Test val that's below the range of array elements"""
        nums = [10, 20, 30, 40]
        original = nums.copy()
        result = remove_element(nums, 5)  # val < min array element
        assert result == 4
        assert nums[:result] == original
    
    # Maximum length tests
    def test_maximum_length_no_matches(self):
        """Test with maximum length array and no matches"""
        nums = list(range(100))  # [0, 1, 2, ..., 99]
        original = nums.copy()
        result = remove_element(nums, 100)  # val not in array
        assert result == 100
        assert nums[:result] == original
    
    def test_maximum_length_all_matches(self):
        """Test with maximum length array where all elements match"""
        nums = [42] * 100
        result = remove_element(nums, 42)
        assert result == 0
    
    def test_maximum_length_mixed(self):
        """Test with maximum length array with mixed matches"""
        nums = [i % 10 for i in range(100)]  # [0,1,2,...,9,0,1,2,...,9,...]
        result = remove_element(nums, 5)
        assert result == 90  # Remove 10 occurrences of 5
        remaining = nums[:result]
        assert 5 not in remaining
    
    # Performance tests
    def test_performance_large_no_matches(self):
        """Test performance with large array and no matches"""
        nums = list(range(10000))
        
        start_time = time.time()
        result = remove_element(nums, 10000)
        end_time = time.time()
        
        assert result == 10000
        assert end_time - start_time < 0.1  # Should be fast
    
    def test_performance_large_all_matches(self):
        """Test performance with large array where all match"""
        nums = [1] * 10000
        
        start_time = time.time()
        result = remove_element(nums, 1)
        end_time = time.time()
        
        assert result == 0
        assert end_time - start_time < 0.1
    
    def test_performance_large_alternating(self):
        """Test performance with large alternating pattern"""
        nums = [1, 2] * 5000  # [1,2,1,2,1,2,...]
        
        start_time = time.time()
        result = remove_element(nums, 1)
        end_time = time.time()
        
        assert result == 5000  # Half the elements remain
        assert end_time - start_time < 0.1
    
    # Array modification validation
    def test_in_place_modification(self):
        """Test that array is modified in-place"""
        nums = [1, 2, 3, 2, 4]
        original_id = id(nums)
        result = remove_element(nums, 2)
        
        # Should modify the same array object
        assert id(nums) == original_id
        assert result == 3
        remaining = nums[:result]
        assert 2 not in remaining
    
    def test_order_may_change(self):
        """Test that order of remaining elements may change"""
        nums = [1, 2, 3, 2, 4, 2, 5]
        result = remove_element(nums, 2)
        
        assert result == 4
        remaining = nums[:result]
        assert 2 not in remaining
        assert set(remaining) == {1, 3, 4, 5}
        # Order may or may not be preserved - that's allowed
    
    def test_beyond_k_elements_ignored(self):
        """Test that elements beyond k don't affect result"""
        nums = [1, 2, 3, 2, 4]
        result = remove_element(nums, 2)
        
        # Modify elements beyond result length
        if len(nums) > result:
            nums[result:] = [999] * (len(nums) - result)
        
        # First k elements should still be correct
        remaining = nums[:result]
        assert 2 not in remaining
        assert set(remaining).issubset({1, 3, 4})
    
    # Specific value tests
    def test_remove_zero(self):
        """Test removing zero values"""
        nums = [0, 1, 0, 2, 0, 3]
        result = remove_element(nums, 0)
        assert result == 3
        remaining = nums[:result]
        assert 0 not in remaining
        assert set(remaining) == {1, 2, 3}
    
    def test_remove_negative_val(self):
        """Test with negative val (outside constraint but test robustness)"""
        nums = [1, 2, 3, 4, 5]
        original = nums.copy()
        result = remove_element(nums, -1)
        assert result == 5
        assert nums[:result] == original
    
    def test_remove_large_val(self):
        """Test with val larger than constraint maximum"""
        nums = [1, 2, 3, 4, 5]
        original = nums.copy()
        result = remove_element(nums, 200)
        assert result == 5
        assert nums[:result] == original
    
    # Duplicate handling tests
    def test_multiple_duplicates(self):
        """Test with multiple different duplicates"""
        nums = [1, 1, 2, 2, 3, 3]
        result = remove_element(nums, 2)
        assert result == 4
        remaining = nums[:result]
        assert 2 not in remaining
        assert remaining.count(1) == 2
        assert remaining.count(3) == 2
    
    def test_many_duplicates_of_val(self):
        """Test with many duplicates of the value to remove"""
        nums = [1, 5, 5, 5, 5, 5, 2, 5, 3]
        result = remove_element(nums, 5)
        assert result == 3
        remaining = nums[:result]
        assert 5 not in remaining
        assert set(remaining) == {1, 2, 3}
    
    # Edge cases for array bounds
    def test_single_element_arrays(self):
        """Test various single element scenarios"""
        # Match
        nums = [7]
        assert remove_element(nums, 7) == 0
        
        # No match
        nums = [7]
        assert remove_element(nums, 3) == 1
        assert nums[0] == 7
    
    def test_two_element_arrays(self):
        """Test two element arrays with different scenarios"""
        # Both match
        nums = [3, 3]
        assert remove_element(nums, 3) == 0
        
        # One matches
        nums = [3, 5]
        result = remove_element(nums, 3)
        assert result == 1
        assert nums[0] == 5
        
        # Neither matches
        nums = [3, 5]
        result = remove_element(nums, 7)
        assert result == 2
        assert set(nums[:result]) == {3, 5}
    
    # Stress tests
    def test_stress_worst_case_pattern(self):
        """Test worst case pattern for the algorithm"""
        # Pattern where every other element needs to be removed
        nums = []
        for i in range(1000):
            nums.extend([1, 2])  # [1,2,1,2,1,2,...]
        
        result = remove_element(nums, 1)
        assert result == 1000
        remaining = nums[:result]
        assert 1 not in remaining
        assert all(x == 2 for x in remaining)
    
    def test_stress_best_case_pattern(self):
        """Test best case pattern for the algorithm"""
        # All elements at the beginning need to be kept
        nums = [1] * 500 + [2] * 500
        
        result = remove_element(nums, 2)
        assert result == 500
        remaining = nums[:result]
        assert 2 not in remaining
        assert all(x == 1 for x in remaining)
    
    # Input validation and robustness
    def test_none_array_handling(self):
        """Test handling of None array"""
        try:
            remove_element(None, 1)
            assert False, "Should raise exception for None array"
        except (TypeError, AttributeError):
            pass  # Expected
    
    def test_non_list_input_handling(self):
        """Test handling of non-list input"""
        try:
            remove_element("not a list", 1)
            assert False, "Should raise exception for non-list input"
        except (TypeError, AttributeError):
            pass  # Expected
    
    def test_non_integer_val(self):
        """Test handling of non-integer val"""
        nums = [1, 2, 3]
        # Function doesn't validate val type, just uses != comparison
        # String "not an int" != any integer, so no elements removed
        result = remove_element(nums, "not an int")
        assert result == 3
        assert nums[:result] == [1, 2, 3]
    
    # Memory efficiency tests
    def test_memory_usage_constant_space(self):
        """Test that algorithm uses constant extra space"""
        nums = [1, 2, 1, 3, 1, 4] * 100  # Large array
        original_length = len(nums)
        
        result = remove_element(nums, 1)
        
        # Array length should remain the same (in-place modification)
        assert len(nums) == original_length
        assert result <= original_length
    
    # Comprehensive integration tests
    def test_all_constraint_combinations(self):
        """Test various combinations within constraints"""
        test_cases = [
            ([], 0, 0),
            ([0], 0, 0),
            ([0], 1, 1),
            ([50], 50, 0),
            ([50], 49, 1),
            ([0, 25, 50], 25, 2),
            ([0] * 50 + [50] * 50, 0, 50),
            ([0] * 50 + [50] * 50, 50, 50),
            ([0] * 50 + [50] * 50, 25, 100),
        ]
        
        for nums, val, expected_count in test_cases:
            nums_copy = nums.copy()
            result = remove_element(nums_copy, val)
            assert result == expected_count
            
            # Verify that first 'result' elements don't contain val
            if result > 0:
                remaining = nums_copy[:result]
                assert val not in remaining
    
    def test_constraint_compliance(self):
        """Test compliance with problem constraints"""
        # Test constraint: 0 <= nums.length <= 100
        nums = []  # Minimum length
        result = remove_element(nums, 1)
        assert result == 0
        
        nums = list(range(100))  # Maximum length
        result = remove_element(nums, 50)
        assert result == 99
        
        # Test constraint: 0 <= nums[i] <= 50
        nums = [0, 25, 50]
        result = remove_element(nums, 25)
        remaining = nums[:result]
        assert all(0 <= x <= 50 for x in remaining)
        
        # Test constraint: 0 <= val <= 100
        nums = [1, 2, 3]
        result = remove_element(nums, 0)  # Minimum val
        assert result == 3
        
        result = remove_element(nums, 100)  # Maximum val
        assert result == 3
    
    def test_return_value_correctness(self):
        """Test that return value correctly represents remaining count"""
        test_cases = [
            ([1, 2, 3, 4, 5], 3, 4),
            ([1, 1, 1, 1], 1, 0),
            ([1, 2, 1, 3, 1], 1, 2),
            ([5, 5, 5, 5, 5], 6, 5),
            ([], 1, 0),
        ]
        
        for nums, val, expected_count in test_cases:
            nums_copy = nums.copy()
            result = remove_element(nums_copy, val)
            assert result == expected_count
            
            # Verify count is accurate
            if result > 0:
                remaining = nums_copy[:result]
                assert len(remaining) == result
                assert val not in remaining
    
    def test_element_preservation(self):
        """Test that non-val elements are preserved correctly"""
        nums = [1, 2, 3, 2, 4, 2, 5]
        original_non_val = [x for x in nums if x != 2]
        
        result = remove_element(nums, 2)
        remaining = nums[:result]
        
        # All non-val elements should be preserved
        assert len(remaining) == len(original_non_val)
        assert set(remaining) == set(original_non_val)
        
        # Count of each non-val element should be preserved
        from collections import Counter
        assert Counter(remaining) == Counter(original_non_val)