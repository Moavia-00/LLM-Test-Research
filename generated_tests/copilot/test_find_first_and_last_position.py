"""
Comprehensive pytest unit tests for Find First and Last Position of Element in Sorted Array

This test suite provides complete coverage of all code paths, edge cases,
and boundary conditions for the searchRange method.
"""

import pytest
import time
from leetcode_problems.find_first_and_last_position import Solution


class TestFindFirstAndLastPosition:
    """Test class for the Find First and Last Position solution."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    # ==================== BASIC FUNCTIONALITY TESTS ====================
    
    def test_basic_example_multiple_occurrences(self):
        """Test the classic example with multiple occurrences."""
        nums = [5, 7, 7, 8, 8, 10]
        target = 8
        expected = [3, 4]
        result = self.solution.searchRange(nums, target)
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_basic_example_single_occurrence(self):
        """Test with single occurrence of target."""
        nums = [5, 7, 7, 8, 8, 10]
        target = 6
        expected = [-1, -1]
        result = self.solution.searchRange(nums, target)
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_single_element_found(self):
        """Test single element array where target is found."""
        nums = [1]
        target = 1
        expected = [0, 0]
        result = self.solution.searchRange(nums, target)
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_single_element_not_found(self):
        """Test single element array where target is not found."""
        nums = [1]
        target = 2
        expected = [-1, -1]
        result = self.solution.searchRange(nums, target)
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_two_elements_both_target(self):
        """Test two elements array where both are target."""
        nums = [2, 2]
        target = 2
        expected = [0, 1]
        result = self.solution.searchRange(nums, target)
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_two_elements_first_is_target(self):
        """Test two elements array where first is target."""
        nums = [2, 3]
        target = 2
        expected = [0, 0]
        result = self.solution.searchRange(nums, target)
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_two_elements_second_is_target(self):
        """Test two elements array where second is target."""
        nums = [1, 2]
        target = 2
        expected = [1, 1]
        result = self.solution.searchRange(nums, target)
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_two_elements_neither_is_target(self):
        """Test two elements array where neither is target."""
        nums = [1, 3]
        target = 2
        expected = [-1, -1]
        result = self.solution.searchRange(nums, target)
        assert result == expected, f"Expected {expected}, got {result}"
    
    # ==================== EDGE CASES AND BOUNDARY CONDITIONS ====================
    
    def test_empty_array(self):
        """Test empty array."""
        nums = []
        target = 1
        expected = [-1, -1]
        result = self.solution.searchRange(nums, target)
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_target_at_beginning(self):
        """Test target at the beginning of array."""
        nums = [1, 1, 1, 2, 3, 4, 5]
        target = 1
        expected = [0, 2]
        result = self.solution.searchRange(nums, target)
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_target_at_end(self):
        """Test target at the end of array."""
        nums = [1, 2, 3, 4, 5, 5, 5]
        target = 5
        expected = [4, 6]
        result = self.solution.searchRange(nums, target)
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_target_in_middle(self):
        """Test target in the middle of array."""
        nums = [1, 2, 3, 3, 3, 4, 5]
        target = 3
        expected = [2, 4]
        result = self.solution.searchRange(nums, target)
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_entire_array_is_target(self):
        """Test when entire array consists of target values."""
        nums = [7, 7, 7, 7, 7]
        target = 7
        expected = [0, 4]
        result = self.solution.searchRange(nums, target)
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_target_smaller_than_all_elements(self):
        """Test target smaller than all elements in array."""
        nums = [5, 6, 7, 8, 9]
        target = 3
        expected = [-1, -1]
        result = self.solution.searchRange(nums, target)
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_target_larger_than_all_elements(self):
        """Test target larger than all elements in array."""
        nums = [1, 2, 3, 4, 5]
        target = 10
        expected = [-1, -1]
        result = self.solution.searchRange(nums, target)
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_target_between_elements(self):
        """Test target that falls between existing elements."""
        nums = [1, 3, 5, 7, 9]
        target = 4
        expected = [-1, -1]
        result = self.solution.searchRange(nums, target)
        assert result == expected, f"Expected {expected}, got {result}"
    
    # ==================== COMPLEX PATTERN TESTS ====================
    
    def test_alternating_pattern_target_found(self):
        """Test alternating pattern where target is found."""
        nums = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]
        target = 3
        expected = [3, 5]
        result = self.solution.searchRange(nums, target)
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_alternating_pattern_target_not_found(self):
        """Test alternating pattern where target is not found."""
        nums = [1, 2, 2, 4, 4, 4, 5, 5, 5, 5]
        target = 3
        expected = [-1, -1]
        result = self.solution.searchRange(nums, target)
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_large_range_of_duplicates(self):
        """Test large range of duplicate values."""
        nums = [1, 2, 3, 4, 4, 4, 4, 4, 4, 4, 4, 4, 5, 6, 7]
        target = 4
        expected = [3, 11]
        result = self.solution.searchRange(nums, target)
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_multiple_groups_of_duplicates(self):
        """Test multiple groups of duplicate values."""
        nums = [1, 1, 2, 2, 2, 3, 3, 4, 4, 4, 4]
        target = 2
        expected = [2, 4]
        result = self.solution.searchRange(nums, target)
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_sparse_duplicates(self):
        """Test duplicates separated by other values."""
        nums = [1, 3, 3, 5, 5, 5, 7, 7, 9]
        target = 5
        expected = [3, 5]
        result = self.solution.searchRange(nums, target)
        assert result == expected, f"Expected {expected}, got {result}"
    
    # ==================== NEGATIVE NUMBERS TESTS ====================
    
    def test_negative_numbers_target_found(self):
        """Test with negative numbers where target is found."""
        nums = [-5, -3, -3, -1, 0, 2, 4]
        target = -3
        expected = [1, 2]
        result = self.solution.searchRange(nums, target)
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_negative_numbers_target_not_found(self):
        """Test with negative numbers where target is not found."""
        nums = [-5, -3, -1, 0, 2, 4]
        target = -2
        expected = [-1, -1]
        result = self.solution.searchRange(nums, target)
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_all_negative_numbers(self):
        """Test with all negative numbers."""
        nums = [-10, -8, -6, -6, -6, -4, -2]
        target = -6
        expected = [2, 4]
        result = self.solution.searchRange(nums, target)
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_mixed_positive_negative_zero(self):
        """Test with mix of positive, negative, and zero."""
        nums = [-2, -1, 0, 0, 0, 1, 2]
        target = 0
        expected = [2, 4]
        result = self.solution.searchRange(nums, target)
        assert result == expected, f"Expected {expected}, got {result}"
    
    # ==================== PERFORMANCE TESTS ====================
    
    def test_performance_large_array_target_found(self):
        """Test performance with large array where target is found."""
        # Create array with target in the middle
        nums = list(range(1000)) + [1000] * 100 + list(range(1001, 2000))
        target = 1000
        
        start_time = time.time()
        result = self.solution.searchRange(nums, target)
        end_time = time.time()
        
        assert end_time - start_time < 0.1, "Performance test failed: took too long"
        assert result == [1000, 1099], f"Expected [1000, 1099], got {result}"
    
    def test_performance_large_array_target_not_found(self):
        """Test performance with large array where target is not found."""
        nums = list(range(0, 10000, 2))  # Even numbers only
        target = 5001  # Odd number not in array
        
        start_time = time.time()
        result = self.solution.searchRange(nums, target)
        end_time = time.time()
        
        assert end_time - start_time < 0.1, "Performance test failed: took too long"
        assert result == [-1, -1], f"Expected [-1, -1], got {result}"
    
    def test_performance_worst_case_all_duplicates(self):
        """Test performance worst case with all elements being target."""
        nums = [42] * 10000
        target = 42
        
        start_time = time.time()
        result = self.solution.searchRange(nums, target)
        end_time = time.time()
        
        assert end_time - start_time < 0.1, "Performance test failed: took too long"
        assert result == [0, 9999], f"Expected [0, 9999], got {result}"
    
    # ==================== BOUNDARY INDEXING TESTS ====================
    
    def test_boundary_first_element_single(self):
        """Test boundary case with first element as single occurrence."""
        nums = [1, 2, 3, 4, 5]
        target = 1
        expected = [0, 0]
        result = self.solution.searchRange(nums, target)
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_boundary_last_element_single(self):
        """Test boundary case with last element as single occurrence."""
        nums = [1, 2, 3, 4, 5]
        target = 5
        expected = [4, 4]
        result = self.solution.searchRange(nums, target)
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_boundary_middle_element_single(self):
        """Test boundary case with middle element as single occurrence."""
        nums = [1, 2, 3, 4, 5]
        target = 3
        expected = [2, 2]
        result = self.solution.searchRange(nums, target)
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_boundary_adjacent_duplicates_beginning(self):
        """Test adjacent duplicates at the beginning."""
        nums = [1, 1, 2, 3, 4, 5]
        target = 1
        expected = [0, 1]
        result = self.solution.searchRange(nums, target)
        assert result == expected, f"Expected {expected}, got {result}"
    
    def test_boundary_adjacent_duplicates_end(self):
        """Test adjacent duplicates at the end."""
        nums = [1, 2, 3, 4, 5, 5]
        target = 5
        expected = [4, 5]
        result = self.solution.searchRange(nums, target)
        assert result == expected, f"Expected {expected}, got {result}"
    
    # ==================== ALGORITHM CORRECTNESS TESTS ====================
    
    def test_binary_search_correctness_left_bias(self):
        """Test that left search correctly finds first occurrence."""
        nums = [1, 2, 2, 2, 2, 2, 3]
        target = 2
        result = self.solution.searchRange(nums, target)
        assert result[0] == 1, f"First occurrence should be at index 1, got {result[0]}"
        assert result[1] == 5, f"Last occurrence should be at index 5, got {result[1]}"
    
    def test_binary_search_correctness_right_bias(self):
        """Test that right search correctly finds last occurrence."""
        nums = [1, 3, 3, 3, 3, 3, 4]
        target = 3
        result = self.solution.searchRange(nums, target)
        assert result[0] == 1, f"First occurrence should be at index 1, got {result[0]}"
        assert result[1] == 5, f"Last occurrence should be at index 5, got {result[1]}"
    
    def test_search_consistency(self):
        """Test that first position is always <= last position when found."""
        test_cases = [
            ([1, 2, 2, 3], 2),
            ([5, 5, 5, 5], 5),
            ([1, 2, 3, 4, 5], 3),
            ([7, 7, 8, 8, 8, 9], 8),
        ]
        for nums, target in test_cases:
            result = self.solution.searchRange(nums, target)
            if result != [-1, -1]:
                assert result[0] <= result[1], f"First position {result[0]} should be <= last position {result[1]} for {nums}, target {target}"
    
    # ==================== REGRESSION TESTS ====================
    
    def test_regression_off_by_one_errors(self):
        """Test for potential off-by-one errors in indexing."""
        test_cases = [
            ([0], 0, [0, 0]),
            ([0, 0], 0, [0, 1]),
            ([0, 1], 0, [0, 0]),
            ([0, 1], 1, [1, 1]),
            ([1, 2, 3], 2, [1, 1]),
        ]
        
        for nums, target, expected in test_cases:
            result = self.solution.searchRange(nums, target)
            assert result == expected, f"Regression test failed for nums={nums}, target={target}: expected {expected}, got {result}"
    
    def test_regression_empty_array_handling(self):
        """Test for correct empty array handling."""
        result = self.solution.searchRange([], 5)
        assert result == [-1, -1], f"Empty array should return [-1, -1], got {result}"
    
    def test_regression_none_array_handling(self):
        """Test for None array handling (if applicable)."""
        # Note: The current implementation checks 'if not nums' which covers None
        result = self.solution.searchRange(None, 5)
        assert result == [-1, -1], f"None array should return [-1, -1], got {result}"


# ==================== PARAMETRIZED TESTS ====================

class TestFindFirstAndLastPositionParametrized:
    """Parametrized tests for comprehensive coverage."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    @pytest.mark.parametrize("nums,target,expected", [
        # Basic cases
        ([], 1, [-1, -1]),
        ([1], 1, [0, 0]),
        ([1], 2, [-1, -1]),
        ([1, 2], 1, [0, 0]),
        ([1, 2], 2, [1, 1]),
        ([1, 2], 3, [-1, -1]),
        
        # LeetCode examples
        ([5, 7, 7, 8, 8, 10], 8, [3, 4]),
        ([5, 7, 7, 8, 8, 10], 6, [-1, -1]),
        
        # Multiple occurrences
        ([1, 1, 1, 1], 1, [0, 3]),
        ([2, 2, 3, 3, 3, 4], 3, [2, 4]),
        ([1, 2, 3, 3, 3, 3, 4], 3, [2, 5]),
        
        # Edge positions
        ([1, 2, 3, 4, 5], 1, [0, 0]),
        ([1, 2, 3, 4, 5], 5, [4, 4]),
        ([1, 2, 3, 4, 5], 3, [2, 2]),
        
        # Not found cases
        ([1, 3, 5], 2, [-1, -1]),
        ([1, 3, 5], 0, [-1, -1]),
        ([1, 3, 5], 6, [-1, -1]),
        
        # Negative numbers
        ([-5, -3, -1, 0, 2], -3, [1, 1]),
        ([-5, -3, -3, -1, 0], -3, [1, 2]),
        
        # Zeros
        ([0, 0, 0], 0, [0, 2]),
        ([-1, 0, 1], 0, [1, 1]),
    ])
    def test_parametrized_cases(self, nums, target, expected):
        """Test multiple cases using parametrization."""
        result = self.solution.searchRange(nums, target)
        assert result == expected, f"Failed for nums={nums}, target={target}: expected {expected}, got {result}"


# ==================== PROPERTY-BASED TESTS ====================

class TestFindFirstAndLastPositionProperties:
    """Property-based tests to verify algorithmic properties."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_property_result_format(self):
        """Property: result should always be a list of two integers."""
        test_cases = [
            ([], 1),
            ([1], 1),
            ([1, 2, 3], 2),
            ([5, 7, 7, 8, 8, 10], 8),
        ]
        for nums, target in test_cases:
            result = self.solution.searchRange(nums, target)
            assert isinstance(result, list), f"Result should be a list, got {type(result)}"
            assert len(result) == 2, f"Result should have length 2, got {len(result)}"
            assert all(isinstance(x, int) for x in result), f"Result should contain integers, got {result}"
    
    def test_property_not_found_format(self):
        """Property: when not found, should return [-1, -1]."""
        not_found_cases = [
            ([], 1),
            ([1], 2),
            ([1, 3, 5], 2),
            ([1, 3, 5], 0),
            ([1, 3, 5], 6),
        ]
        for nums, target in not_found_cases:
            result = self.solution.searchRange(nums, target)
            assert result == [-1, -1], f"Not found should return [-1, -1], got {result} for nums={nums}, target={target}"
    
    def test_property_found_valid_indices(self):
        """Property: when found, indices should be valid and in correct order."""
        found_cases = [
            ([1], 1),
            ([1, 2, 3], 2),
            ([5, 7, 7, 8, 8, 10], 8),
            ([2, 2, 2, 2], 2),
        ]
        for nums, target in found_cases:
            result = self.solution.searchRange(nums, target)
            if result != [-1, -1]:
                first, last = result
                assert 0 <= first < len(nums), f"First index {first} should be valid for array length {len(nums)}"
                assert 0 <= last < len(nums), f"Last index {last} should be valid for array length {len(nums)}"
                assert first <= last, f"First index {first} should be <= last index {last}"
                assert nums[first] == target, f"Element at first index should be target: nums[{first}]={nums[first]}, target={target}"
                assert nums[last] == target, f"Element at last index should be target: nums[{last}]={nums[last]}, target={target}"
    
    def test_property_range_completeness(self):
        """Property: all elements in found range should be target."""
        test_cases = [
            ([1, 2, 2, 2, 3], 2),
            ([5, 7, 7, 8, 8, 10], 8),
            ([1, 1, 1, 1], 1),
        ]
        for nums, target in test_cases:
            result = self.solution.searchRange(nums, target)
            if result != [-1, -1]:
                first, last = result
                for i in range(first, last + 1):
                    assert nums[i] == target, f"All elements in range [{first}, {last}] should be target, but nums[{i}]={nums[i]} != {target}"
    
    def test_property_range_maximality(self):
        """Property: found range should be maximal (no target elements outside range)."""
        test_cases = [
            ([1, 2, 2, 2, 3], 2),
            ([5, 7, 7, 8, 8, 10], 8),
            ([2, 2, 2, 2], 2),
        ]
        for nums, target in test_cases:
            result = self.solution.searchRange(nums, target)
            if result != [-1, -1]:
                first, last = result
                # Check elements before first position
                if first > 0:
                    assert nums[first - 1] != target, f"Element before first position should not be target: nums[{first-1}]={nums[first-1]}"
                # Check elements after last position
                if last < len(nums) - 1:
                    assert nums[last + 1] != target, f"Element after last position should not be target: nums[{last+1}]={nums[last+1]}"


if __name__ == "__main__":
    # Run the tests
    pytest.main([__file__, "-v"])
