import pytest
import time
import copy
from typing import List
from leetcode_problems.remove_element import remove_element


class TestRemoveElement:
    """Comprehensive test suite for LeetCode Problem 27: Remove Element"""
    
    def setup_method(self):
        """Setup method to prepare test environment"""
        pass
    
    # ==================== BASIC FUNCTIONALITY TESTS ====================
    
    def test_empty_array(self):
        """Test remove_element with empty array"""
        nums = []
        result = remove_element(nums, 5)
        assert result == 0, "Empty array should return 0"
        assert nums == [], "Empty array should remain empty"
    
    def test_single_element_match(self):
        """Test remove_element with single element that matches val"""
        nums = [3]
        result = remove_element(nums, 3)
        assert result == 0, "Single matching element should return 0"
    
    def test_single_element_no_match(self):
        """Test remove_element with single element that doesn't match val"""
        nums = [5]
        result = remove_element(nums, 3)
        assert result == 1, "Single non-matching element should return 1"
        assert nums[0] == 5, "Non-matching element should remain unchanged"
    
    def test_no_elements_to_remove(self):
        """Test remove_element when no elements match val"""
        nums = [1, 2, 4, 5]
        original = copy.deepcopy(nums)
        result = remove_element(nums, 3)
        assert result == 4, "Should return original length when no matches"
        assert nums[:result] == original, "Array should remain unchanged"
    
    def test_all_elements_to_remove(self):
        """Test remove_element when all elements match val"""
        nums = [3, 3, 3, 3]
        result = remove_element(nums, 3)
        assert result == 0, "Should return 0 when all elements match"
    
    # ==================== LEETCODE EXAMPLE TESTS ====================
    
    def test_leetcode_example_1(self):
        """Test LeetCode Example 1: nums = [3,2,2,3], val = 3"""
        nums = [3, 2, 2, 3]
        result = remove_element(nums, 3)
        assert result == 2, "Should return 2 remaining elements"
        # Check that first k elements don't contain val
        for i in range(result):
            assert nums[i] != 3, f"Element at index {i} should not be 3"
        # Check that we have the right elements (order doesn't matter)
        remaining_elements = sorted(nums[:result])
        expected_elements = sorted([2, 2])
        assert remaining_elements == expected_elements, "Should have [2, 2] in some order"
    
    def test_leetcode_example_2(self):
        """Test LeetCode Example 2: nums = [0,1,2,2,3,0,4,2], val = 2"""
        nums = [0, 1, 2, 2, 3, 0, 4, 2]
        result = remove_element(nums, 2)
        assert result == 5, "Should return 5 remaining elements"
        # Check that first k elements don't contain val
        for i in range(result):
            assert nums[i] != 2, f"Element at index {i} should not be 2"
        # Check that we have the right elements (order doesn't matter)
        remaining_elements = sorted(nums[:result])
        expected_elements = sorted([0, 1, 3, 0, 4])
        assert remaining_elements == expected_elements, "Should have [0,1,3,0,4] in some order"
    
    # ==================== PATTERN TESTS ====================
    
    def test_target_at_beginning(self):
        """Test remove_element with target elements at the beginning"""
        nums = [3, 3, 3, 1, 2, 4]
        result = remove_element(nums, 3)
        assert result == 3, "Should return 3 remaining elements"
        remaining_elements = sorted(nums[:result])
        expected_elements = sorted([1, 2, 4])
        assert remaining_elements == expected_elements, "Should have [1, 2, 4] in some order"
    
    def test_target_at_end(self):
        """Test remove_element with target elements at the end"""
        nums = [1, 2, 4, 3, 3, 3]
        result = remove_element(nums, 3)
        assert result == 3, "Should return 3 remaining elements"
        remaining_elements = sorted(nums[:result])
        expected_elements = sorted([1, 2, 4])
        assert remaining_elements == expected_elements, "Should have [1, 2, 4] in some order"
    
    def test_target_in_middle(self):
        """Test remove_element with target elements in the middle"""
        nums = [1, 3, 2, 3, 4, 3, 5]
        result = remove_element(nums, 3)
        assert result == 4, "Should return 4 remaining elements"
        remaining_elements = sorted(nums[:result])
        expected_elements = sorted([1, 2, 4, 5])
        assert remaining_elements == expected_elements, "Should have [1, 2, 4, 5] in some order"
    
    def test_alternating_pattern(self):
        """Test remove_element with alternating target and non-target elements"""
        nums = [3, 1, 3, 2, 3, 4, 3, 5]
        result = remove_element(nums, 3)
        assert result == 4, "Should return 4 remaining elements"
        remaining_elements = sorted(nums[:result])
        expected_elements = sorted([1, 2, 4, 5])
        assert remaining_elements == expected_elements, "Should have [1, 2, 4, 5] in some order"
    
    def test_consecutive_targets(self):
        """Test remove_element with consecutive target elements"""
        nums = [1, 3, 3, 3, 3, 2, 4]
        result = remove_element(nums, 3)
        assert result == 3, "Should return 3 remaining elements"
        remaining_elements = sorted(nums[:result])
        expected_elements = sorted([1, 2, 4])
        assert remaining_elements == expected_elements, "Should have [1, 2, 4] in some order"
    
    # ==================== EDGE CASES AND BOUNDARY CONDITIONS ====================
    
    def test_two_elements_both_match(self):
        """Test remove_element with two elements that both match val"""
        nums = [3, 3]
        result = remove_element(nums, 3)
        assert result == 0, "Should return 0 when both elements match"
    
    def test_two_elements_one_match(self):
        """Test remove_element with two elements where one matches val"""
        nums = [3, 5]
        result = remove_element(nums, 3)
        assert result == 1, "Should return 1 when one element matches"
        assert nums[0] == 5, "Remaining element should be 5"
    
    def test_two_elements_none_match(self):
        """Test remove_element with two elements where none match val"""
        nums = [1, 5]
        result = remove_element(nums, 3)
        assert result == 2, "Should return 2 when no elements match"
        remaining_elements = sorted(nums[:result])
        assert remaining_elements == [1, 5], "Should have [1, 5]"
    
    def test_constraint_boundary_values(self):
        """Test remove_element with constraint boundary values"""
        # Test with nums[i] = 0 and val = 0
        nums = [0, 1, 0, 2, 0]
        result = remove_element(nums, 0)
        assert result == 2, "Should return 2 when removing zeros"
        remaining_elements = sorted(nums[:result])
        assert remaining_elements == [1, 2], "Should have [1, 2]"
        
        # Test with nums[i] = 50 and val = 50
        nums = [50, 25, 50, 10, 50]
        result = remove_element(nums, 50)
        assert result == 2, "Should return 2 when removing 50s"
        remaining_elements = sorted(nums[:result])
        assert remaining_elements == [10, 25], "Should have [10, 25]"
    
    def test_val_outside_array_range(self):
        """Test remove_element with val outside array element range"""
        nums = [1, 2, 3, 4, 5]
        original = copy.deepcopy(nums)
        result = remove_element(nums, 100)  # val = 100, but max constraint is 50
        assert result == 5, "Should return original length when val not in array"
        assert nums[:result] == original, "Array should remain unchanged"
    
    def test_val_larger_than_constraint(self):
        """Test remove_element with val at maximum constraint (100)"""
        nums = [0, 1, 2, 3, 4]
        original = copy.deepcopy(nums)
        result = remove_element(nums, 100)
        assert result == 5, "Should return original length"
        assert nums[:result] == original, "Array should remain unchanged"
    
    def test_maximum_array_length(self):
        """Test remove_element with maximum constraint array length (100)"""
        nums = list(range(100))  # [0, 1, 2, ..., 99]
        result = remove_element(nums, 50)
        assert result == 99, "Should return 99 after removing one element"
        assert 50 not in nums[:result], "50 should not be in remaining elements"
    
    def test_array_with_duplicates_of_target(self):
        """Test remove_element with many duplicates of target value"""
        nums = [3, 1, 3, 3, 2, 3, 3, 4, 3]
        result = remove_element(nums, 3)
        assert result == 3, "Should return 3 remaining elements"
        remaining_elements = sorted(nums[:result])
        expected_elements = sorted([1, 2, 4])
        assert remaining_elements == expected_elements, "Should have [1, 2, 4] in some order"
    
    # ==================== PERFORMANCE AND STRESS TESTS ====================
    
    def test_large_array_no_target(self):
        """Test remove_element performance with large array without target"""
        large_nums = list(range(100))  # [0, 1, 2, ..., 99]
        original = copy.deepcopy(large_nums)
        
        start_time = time.time()
        result = remove_element(large_nums, 200)  # Value not in array
        end_time = time.time()
        
        assert result == 100, "Should return original length"
        assert large_nums[:result] == original, "Array should remain unchanged"
        assert (end_time - start_time) < 0.01, "Should complete quickly"
    
    def test_large_array_all_target(self):
        """Test remove_element performance with large array of all target values"""
        large_nums = [42] * 100  # [42, 42, 42, ..., 42] (100 times)
        
        start_time = time.time()
        result = remove_element(large_nums, 42)
        end_time = time.time()
        
        assert result == 0, "Should return 0 when all elements are target"
        assert (end_time - start_time) < 0.01, "Should complete quickly"
    
    def test_large_array_alternating_pattern(self):
        """Test remove_element performance with large alternating pattern"""
        large_nums = []
        for i in range(50):
            large_nums.extend([i, 99])  # [0, 99, 1, 99, 2, 99, ...]
        
        start_time = time.time()
        result = remove_element(large_nums, 99)
        end_time = time.time()
        
        assert result == 50, "Should return 50 after removing all 99s"
        expected_remaining = list(range(50))
        assert sorted(large_nums[:result]) == expected_remaining, "Should have [0, 1, 2, ..., 49]"
        assert (end_time - start_time) < 0.01, "Should complete quickly"
    
    def test_worst_case_performance(self):
        """Test remove_element with worst-case performance scenario"""
        # Worst case: every other element is target, requiring many writes
        worst_case = []
        for i in range(50):
            worst_case.extend([i, 100])  # [0, 100, 1, 100, ...]
        
        start_time = time.time()
        result = remove_element(worst_case, 100)
        end_time = time.time()
        
        assert result == 50, "Should return 50 remaining elements"
        expected_remaining = list(range(50))
        assert sorted(worst_case[:result]) == expected_remaining, "Should have [0, 1, 2, ..., 49]"
        assert (end_time - start_time) < 0.01, "Should complete in reasonable time"
    
    # ==================== IN-PLACE MODIFICATION TESTS ====================
    
    def test_in_place_modification_verification(self):
        """Test that function properly modifies array in-place"""
        nums = [3, 2, 2, 3, 1, 4]
        original_id = id(nums)
        result = remove_element(nums, 3)
        
        # Verify same object is modified
        assert id(nums) == original_id, "Should modify array in-place"
        
        # Verify correct modification
        assert result == 4, "Should return 4 remaining elements"
        remaining_elements = sorted(nums[:result])
        expected_elements = sorted([2, 2, 1, 4])
        assert remaining_elements == expected_elements, "Should have correct remaining elements"
    
    def test_array_beyond_k_elements(self):
        """Test that elements beyond k position are handled correctly"""
        nums = [3, 1, 2, 3, 4, 5]
        original_length = len(nums)
        result = remove_element(nums, 3)
        
        # Array length should remain the same
        assert len(nums) == original_length, "Array length should not change"
        
        # First k elements should not contain target
        for i in range(result):
            assert nums[i] != 3, f"Element at index {i} should not be target value"
        
        # Elements beyond k can be anything (implementation dependent)
        assert len(nums[result:]) == original_length - result, "Should not truncate array"
    
    def test_no_unnecessary_writes(self):
        """Test that function doesn't perform unnecessary writes"""
        # Create array where no target elements need to be moved
        nums = [1, 2, 4, 5, 3, 3, 3]  # Non-targets at beginning
        original_non_targets = nums[:4].copy()
        
        result = remove_element(nums, 3)
        
        assert result == 4, "Should return 4 remaining elements"
        # First 4 elements should remain in their original positions
        assert nums[:4] == original_non_targets, "Non-targets at beginning should not move"
    
    # ==================== MEMORY AND OBJECT INTEGRITY TESTS ====================
    
    def test_no_additional_memory_allocation(self):
        """Test that function doesn't allocate significant additional memory"""
        import tracemalloc
        
        large_nums = [i % 10 for i in range(100)]  # Mix of values 0-9
        
        tracemalloc.start()
        result = remove_element(large_nums, 5)
        current, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        
        # Should use minimal additional memory (less than 1KB)
        assert peak < 1024, f"Used too much memory: {peak} bytes"
        assert result == 90, "Should remove all 5s (10 occurrences)"
    
    def test_function_return_type_verification(self):
        """Test that function returns integer type"""
        nums = [1, 2, 3, 4, 5]
        result = remove_element(nums, 3)
        assert isinstance(result, int), f"Should return integer, got {type(result)}"
        assert result >= 0, f"Should return non-negative integer, got {result}"
        assert result <= len(nums), f"Should not return more than array length"
    
    def test_array_element_integrity(self):
        """Test that array elements maintain their values during processing"""
        original_nums = [1, 3, 2, 3, 4, 3, 5]
        nums = copy.deepcopy(original_nums)
        
        result = remove_element(nums, 3)
        
        # All remaining elements should be from original array
        remaining_elements = nums[:result]
        original_non_targets = [x for x in original_nums if x != 3]
        
        assert sorted(remaining_elements) == sorted(original_non_targets), "Remaining elements should match original non-targets"
    
    # ==================== PARAMETRIZED TESTS ====================
    
    @pytest.mark.parametrize("input_array,val,expected_count", [
        # Basic cases
        ([], 5, 0),
        ([1], 1, 0),
        ([1], 2, 1),
        ([1, 2], 1, 1),
        ([1, 2], 3, 2),
        
        # LeetCode examples
        ([3, 2, 2, 3], 3, 2),
        ([0, 1, 2, 2, 3, 0, 4, 2], 2, 5),
        
        # Various patterns
        ([1, 1, 1], 1, 0),
        ([1, 2, 3], 2, 2),
        ([1, 2, 3, 2, 4], 2, 3),
        
        # Edge values
        ([0, 0, 1, 0], 0, 1),
        ([50, 25, 50], 50, 1),
        ([1, 2, 3], 100, 3),
        
        # All same elements
        ([5, 5, 5, 5], 5, 0),
        ([5, 5, 5, 5], 3, 4),
        
        # Mixed patterns
        ([1, 3, 2, 3, 4, 3, 5], 3, 4),
        ([3, 3, 1, 2, 3, 4], 3, 3),
    ])
    def test_parametrized_cases(self, input_array, val, expected_count):
        """Parametrized test covering various input combinations"""
        nums = input_array.copy()
        result = remove_element(nums, val)
        
        assert result == expected_count, f"Wrong count for input {input_array}, val {val}"
        
        # Verify no target values in first k elements
        for i in range(result):
            assert nums[i] != val, f"Target value found at index {i} in result"
        
        # Verify remaining elements are from original (excluding target)
        if result > 0:
            remaining_elements = sorted(nums[:result])
            original_non_targets = sorted([x for x in input_array if x != val])
            assert remaining_elements == original_non_targets, f"Remaining elements don't match expected"
    
    # ==================== PROPERTY-BASED TESTS ====================
    
    def test_result_count_property(self):
        """Property test: result count should be <= input length"""
        test_cases = [
            ([1, 2, 3, 4, 5], 3),
            ([3, 3, 3, 3], 3),
            ([1, 2, 4, 5], 3),
            ([], 5),
            ([1], 1)
        ]
        
        for nums, val in test_cases:
            original_nums = nums.copy()
            result = remove_element(nums, val)
            assert result <= len(original_nums), f"Result count {result} > input length {len(original_nums)}"
    
    def test_no_target_in_result_property(self):
        """Property test: result should not contain target value"""
        test_cases = [
            ([1, 3, 2, 3, 4], 3),
            ([2, 2, 2, 1, 4], 2),
            ([5, 1, 5, 2, 5], 5),
        ]
        
        for nums, val in test_cases:
            result = remove_element(nums, val)
            for i in range(result):
                assert nums[i] != val, f"Target value {val} found at index {i} in result"
    
    def test_element_preservation_property(self):
        """Property test: non-target elements should be preserved"""
        test_cases = [
            ([1, 3, 2, 4, 3, 5], 3),
            ([2, 1, 2, 4, 2], 2),
            ([1, 2, 3, 4, 5], 6),  # No target in array
        ]
        
        for original_nums, val in test_cases:
            nums = original_nums.copy()
            result = remove_element(nums, val)
            
            remaining_elements = sorted(nums[:result])
            expected_elements = sorted([x for x in original_nums if x != val])
            assert remaining_elements == expected_elements, f"Non-target elements not preserved correctly"
    
    # ==================== ERROR HANDLING AND ROBUSTNESS TESTS ====================
    
    def test_extreme_constraint_values(self):
        """Test with extreme constraint values"""
        # Test with val = 0 (minimum)
        nums = [0, 1, 0, 2, 0]
        result = remove_element(nums, 0)
        assert result == 2, "Should handle val = 0 correctly"
        assert sorted(nums[:result]) == [1, 2], "Should have [1, 2]"
        
        # Test with val = 100 (maximum for val)
        nums = [1, 2, 3, 4, 5]
        original = copy.deepcopy(nums)
        result = remove_element(nums, 100)
        assert result == 5, "Should handle val = 100 correctly"
        assert nums[:result] == original, "Array should remain unchanged"
    
    def test_array_with_constraint_boundary_elements(self):
        """Test array containing constraint boundary elements"""
        nums = [0, 25, 50, 0, 25, 50]  # Mix of boundary values
        
        # Remove minimum value
        nums_copy1 = nums.copy()
        result1 = remove_element(nums_copy1, 0)
        assert result1 == 4, "Should remove two 0s"
        assert sorted(nums_copy1[:result1]) == [25, 25, 50, 50], "Should have remaining elements"
        
        # Remove maximum array element value
        nums_copy2 = nums.copy()
        result2 = remove_element(nums_copy2, 50)
        assert result2 == 4, "Should remove two 50s"
        assert sorted(nums_copy2[:result2]) == [0, 0, 25, 25], "Should have remaining elements"
    
    def test_large_array_stress_test(self):
        """Stress test with maximum constraint array"""
        # Create array of length 100 with mix of values
        nums = []
        for i in range(100):
            nums.append(i % 10)  # Values 0-9 repeated
        
        # Remove value that appears 10 times
        result = remove_element(nums, 5)
        assert result == 90, "Should remove 10 occurrences of 5"
        
        # Verify no 5s in result
        for i in range(result):
            assert nums[i] != 5, f"Found target value 5 at index {i}"
        
        # Verify correct count of remaining elements
        expected_remaining = [x for x in range(100) if (x % 10) != 5]
        assert len(expected_remaining) == 90, "Should have 90 remaining elements"


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v", "--tb=short"])
