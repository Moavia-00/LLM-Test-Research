import pytest
import time
from leetcode_problems.find_first_and_last_position import Solution


class TestFindFirstLastPositionBasic:
    """Test basic functionality of find first and last position algorithm"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_empty_array(self):
        """Test empty array returns [-1, -1]"""
        result = self.solution.searchRange([], 5)
        assert result == [-1, -1]
        
        result = self.solution.searchRange([], 0)
        assert result == [-1, -1]
    
    def test_single_element_found(self):
        """Test single element array when target is found"""
        result = self.solution.searchRange([5], 5)
        assert result == [0, 0]
        
        result = self.solution.searchRange([1], 1)
        assert result == [0, 0]
        
        result = self.solution.searchRange([100], 100)
        assert result == [0, 0]
    
    def test_single_element_not_found(self):
        """Test single element array when target is not found"""
        result = self.solution.searchRange([5], 3)
        assert result == [-1, -1]
        
        result = self.solution.searchRange([1], 2)
        assert result == [-1, -1]
    
    def test_target_not_in_array(self):
        """Test when target is not present in array"""
        result = self.solution.searchRange([1, 3, 5, 7, 9], 4)
        assert result == [-1, -1]
        
        result = self.solution.searchRange([1, 2, 3, 4, 5], 6)
        assert result == [-1, -1]
        
        result = self.solution.searchRange([1, 2, 3, 4, 5], 0)
        assert result == [-1, -1]
    
    def test_basic_examples_from_leetcode(self):
        """Test basic examples from LeetCode problem"""
        result = self.solution.searchRange([5, 7, 7, 8, 8, 10], 8)
        assert result == [3, 4]
        
        result = self.solution.searchRange([5, 7, 7, 8, 8, 10], 6)
        assert result == [-1, -1]
        
        result = self.solution.searchRange([1], 1)
        assert result == [0, 0]


class TestFindFirstLastPositionSingleOccurrence:
    """Test cases with single occurrence of target"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_single_occurrence_at_beginning(self):
        """Test single occurrence at the beginning of array"""
        result = self.solution.searchRange([1, 2, 3, 4, 5], 1)
        assert result == [0, 0]
        
        result = self.solution.searchRange([10, 20, 30, 40], 10)
        assert result == [0, 0]
    
    def test_single_occurrence_at_end(self):
        """Test single occurrence at the end of array"""
        result = self.solution.searchRange([1, 2, 3, 4, 5], 5)
        assert result == [4, 4]
        
        result = self.solution.searchRange([10, 20, 30, 40], 40)
        assert result == [3, 3]
    
    def test_single_occurrence_in_middle(self):
        """Test single occurrence in the middle of array"""
        result = self.solution.searchRange([1, 2, 3, 4, 5], 3)
        assert result == [2, 2]
        
        result = self.solution.searchRange([10, 20, 30, 40, 50], 30)
        assert result == [2, 2]
        
        result = self.solution.searchRange([1, 3, 5, 7, 9, 11], 7)
        assert result == [3, 3]


class TestFindFirstLastPositionMultipleOccurrences:
    """Test cases with multiple occurrences of target"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_two_consecutive_occurrences(self):
        """Test two consecutive occurrences"""
        result = self.solution.searchRange([1, 2, 2, 3, 4], 2)
        assert result == [1, 2]
        
        result = self.solution.searchRange([1, 3, 3, 5, 7], 3)
        assert result == [1, 2]
    
    def test_multiple_consecutive_occurrences(self):
        """Test multiple consecutive occurrences"""
        result = self.solution.searchRange([1, 2, 2, 2, 3], 2)
        assert result == [1, 3]
        
        result = self.solution.searchRange([5, 7, 7, 7, 7, 8], 7)
        assert result == [1, 4]
        
        result = self.solution.searchRange([1, 1, 1, 1, 1], 1)
        assert result == [0, 4]
    
    def test_all_elements_same(self):
        """Test when all elements in array are the same"""
        result = self.solution.searchRange([3, 3, 3, 3], 3)
        assert result == [0, 3]
        
        result = self.solution.searchRange([7, 7, 7, 7, 7, 7], 7)
        assert result == [0, 5]
        
        result = self.solution.searchRange([1, 1], 1)
        assert result == [0, 1]
    
    def test_occurrences_at_boundaries(self):
        """Test occurrences at array boundaries"""
        result = self.solution.searchRange([1, 1, 2, 3, 4], 1)
        assert result == [0, 1]
        
        result = self.solution.searchRange([1, 2, 3, 4, 4], 4)
        assert result == [3, 4]
        
        result = self.solution.searchRange([5, 5, 5, 6, 7, 8, 8, 8], 5)
        assert result == [0, 2]
        
        result = self.solution.searchRange([1, 2, 3, 9, 9, 9], 9)
        assert result == [3, 5]


class TestFindFirstLastPositionEdgeCases:
    """Test edge cases and boundary conditions"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_target_smaller_than_all_elements(self):
        """Test when target is smaller than all elements"""
        result = self.solution.searchRange([5, 6, 7, 8, 9], 3)
        assert result == [-1, -1]
        
        result = self.solution.searchRange([10, 20, 30], 5)
        assert result == [-1, -1]
    
    def test_target_larger_than_all_elements(self):
        """Test when target is larger than all elements"""
        result = self.solution.searchRange([1, 2, 3, 4, 5], 10)
        assert result == [-1, -1]
        
        result = self.solution.searchRange([10, 20, 30], 40)
        assert result == [-1, -1]
    
    def test_two_element_arrays(self):
        """Test various two-element array scenarios"""
        # Both elements same, target found
        result = self.solution.searchRange([2, 2], 2)
        assert result == [0, 1]
        
        # Different elements, target is first
        result = self.solution.searchRange([1, 2], 1)
        assert result == [0, 0]
        
        # Different elements, target is second
        result = self.solution.searchRange([1, 2], 2)
        assert result == [1, 1]
        
        # Target not found
        result = self.solution.searchRange([1, 3], 2)
        assert result == [-1, -1]
    
    def test_large_range_of_duplicates(self):
        """Test large ranges of duplicate values"""
        # Many duplicates in middle
        result = self.solution.searchRange([1, 5, 5, 5, 5, 5, 5, 5, 9], 5)
        assert result == [1, 7]
        
        # Many duplicates at start
        result = self.solution.searchRange([3, 3, 3, 3, 5, 7, 9], 3)
        assert result == [0, 3]
        
        # Many duplicates at end
        result = self.solution.searchRange([1, 3, 8, 8, 8, 8, 8], 8)
        assert result == [2, 6]


class TestFindFirstLastPositionBinarySearchCorrectness:
    """Test binary search algorithm correctness"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_odd_length_arrays(self):
        """Test with odd-length arrays"""
        result = self.solution.searchRange([1, 2, 3, 4, 5], 3)
        assert result == [2, 2]
        
        result = self.solution.searchRange([1, 1, 1, 2, 2, 2, 3], 2)
        assert result == [3, 5]
        
        result = self.solution.searchRange([10, 20, 30, 40, 50, 60, 70], 40)
        assert result == [3, 3]
    
    def test_even_length_arrays(self):
        """Test with even-length arrays"""
        result = self.solution.searchRange([1, 2, 3, 4], 2)
        assert result == [1, 1]
        
        result = self.solution.searchRange([1, 1, 2, 2, 3, 3], 2)
        assert result == [2, 3]
        
        result = self.solution.searchRange([5, 5, 7, 7, 9, 9], 7)
        assert result == [2, 3]
    
    def test_powers_of_two_sizes(self):
        """Test with array sizes that are powers of 2"""
        # Size 2
        result = self.solution.searchRange([1, 2], 1)
        assert result == [0, 0]
        
        # Size 4
        result = self.solution.searchRange([1, 2, 3, 4], 3)
        assert result == [2, 2]
        
        # Size 8
        result = self.solution.searchRange([1, 2, 3, 4, 5, 6, 7, 8], 5)
        assert result == [4, 4]
        
        # Size 16 with duplicates
        arr = [1, 2, 3, 3, 3, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13]
        result = self.solution.searchRange(arr, 3)
        assert result == [2, 5]
    
    def test_mid_calculation_edge_cases(self):
        """Test edge cases for mid calculation in binary search"""
        # Test with large indices to ensure no integer overflow issues
        large_array = list(range(1000))
        result = self.solution.searchRange(large_array, 500)
        assert result == [500, 500]
        
        # Test alternating pattern
        result = self.solution.searchRange([1, 3, 5, 7, 9, 11, 13], 7)
        assert result == [3, 3]


class TestFindFirstLastPositionNegativeNumbers:
    """Test with negative numbers"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_all_negative_numbers(self):
        """Test arrays with all negative numbers"""
        result = self.solution.searchRange([-5, -3, -1], -3)
        assert result == [1, 1]
        
        result = self.solution.searchRange([-10, -5, -5, -1], -5)
        assert result == [1, 2]
    
    def test_mixed_positive_negative(self):
        """Test arrays with both positive and negative numbers"""
        result = self.solution.searchRange([-3, -1, 0, 2, 4], 0)
        assert result == [2, 2]
        
        result = self.solution.searchRange([-5, -2, -2, 3, 7], -2)
        assert result == [1, 2]
    
    def test_negative_target_not_found(self):
        """Test negative target not found"""
        result = self.solution.searchRange([-5, -3, -1, 2, 4], -4)
        assert result == [-1, -1]
        
        result = self.solution.searchRange([1, 2, 3, 4, 5], -1)
        assert result == [-1, -1]


class TestFindFirstLastPositionPerformance:
    """Test performance with various input sizes"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_large_array_performance(self):
        """Test performance with large arrays"""
        # Array with 10,000 elements
        large_array = list(range(10000))
        
        start_time = time.time()
        result = self.solution.searchRange(large_array, 5000)
        end_time = time.time()
        
        # Should find the target quickly with O(log n) complexity
        assert result == [5000, 5000]
        assert end_time - start_time < 0.01  # Should be very fast
    
    def test_large_array_with_many_duplicates_performance(self):
        """Test performance with large arrays containing many duplicates"""
        # Array with many duplicates in the middle
        large_array = [1] * 1000 + [5] * 8000 + [9] * 1000
        
        start_time = time.time()
        result = self.solution.searchRange(large_array, 5)
        end_time = time.time()
        
        # Should find the range of duplicates
        assert result == [1000, 8999]
        assert end_time - start_time < 0.01  # Should be very fast
    
    def test_worst_case_performance(self):
        """Test worst-case performance scenarios"""
        # All elements are the same (worst case for range finding)
        large_array = [42] * 10000
        
        start_time = time.time()
        result = self.solution.searchRange(large_array, 42)
        end_time = time.time()
        
        # Should find the entire range
        assert result == [0, 9999]
        assert end_time - start_time < 0.01  # Should still be fast
    
    def test_target_not_found_performance(self):
        """Test performance when target is not found"""
        large_array = list(range(0, 20000, 2))  # Even numbers only
        
        start_time = time.time()
        result = self.solution.searchRange(large_array, 1001)  # Odd number
        end_time = time.time()
        
        # Should not find the target
        assert result == [-1, -1]
        assert end_time - start_time < 0.01  # Should be very fast


class TestFindFirstLastPositionErrorHandling:
    """Test error handling and invalid inputs"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_none_array_input(self):
        """Test handling of None array input"""
        # The implementation handles None gracefully by returning [-1, -1]
        result = self.solution.searchRange(None, 5)
        assert result == [-1, -1]
    
    def test_non_list_input(self):
        """Test handling of non-list inputs"""
        with pytest.raises((TypeError, AttributeError)):
            self.solution.searchRange("not a list", 5)
        
        with pytest.raises((TypeError, AttributeError)):
            self.solution.searchRange(123, 5)
    
    def test_non_integer_target(self):
        """Test handling of non-integer targets"""
        # String target
        with pytest.raises((TypeError, AttributeError)):
            self.solution.searchRange([1, 2, 3], "2")
        
        # Float target (might work but should be tested)
        result = self.solution.searchRange([1, 2, 3], 2.0)
        assert result == [1, 1]  # Should work if comparison allows it
    
    def test_non_integer_array_elements(self):
        """Test handling of non-integer array elements"""
        # This should raise an error when comparing
        with pytest.raises(TypeError):
            self.solution.searchRange([1, "2", 3], 2)
    
    def test_unsorted_array_behavior(self):
        """Test behavior with unsorted arrays (undefined behavior but should not crash)"""
        # The algorithm assumes sorted input, but should not crash on unsorted
        try:
            result = self.solution.searchRange([3, 1, 4, 1, 5], 1)
            # Result may be incorrect but should be a list of two integers
            assert isinstance(result, list)
            assert len(result) == 2
            assert all(isinstance(x, int) for x in result)
        except:
            # It's acceptable if it raises an exception for invalid input
            pass


class TestFindFirstLastPositionBoundaryConditions:
    """Test boundary conditions and mathematical properties"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_maximum_integer_values(self):
        """Test with maximum integer values"""
        large_val = 10**9
        result = self.solution.searchRange([large_val], large_val)
        assert result == [0, 0]
        
        result = self.solution.searchRange([large_val - 1, large_val, large_val + 1], large_val)
        assert result == [1, 1]
    
    def test_minimum_integer_values(self):
        """Test with minimum integer values"""
        small_val = -10**9
        result = self.solution.searchRange([small_val], small_val)
        assert result == [0, 0]
        
        result = self.solution.searchRange([small_val - 1, small_val, small_val + 1], small_val)
        assert result == [1, 1]
    
    def test_zero_values(self):
        """Test with zero values"""
        result = self.solution.searchRange([0], 0)
        assert result == [0, 0]
        
        result = self.solution.searchRange([-1, 0, 0, 0, 1], 0)
        assert result == [1, 3]
        
        result = self.solution.searchRange([0, 0, 0], 0)
        assert result == [0, 2]
    
    def test_array_size_limits(self):
        """Test with various array size limits"""
        # Minimum non-empty size
        result = self.solution.searchRange([42], 42)
        assert result == [0, 0]
        
        # Test progressively larger sizes
        for size in [2, 3, 5, 10, 100, 1000]:
            arr = [1] * size
            result = self.solution.searchRange(arr, 1)
            assert result == [0, size - 1]


class TestFindFirstLastPositionRegressionTests:
    """Regression tests for common bugs and edge cases"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_off_by_one_errors(self):
        """Test potential off-by-one errors"""
        # Test cases that commonly expose off-by-one errors
        test_cases = [
            ([1, 2, 3], 1, [0, 0]),
            ([1, 2, 3], 3, [2, 2]),
            ([1, 1, 2], 1, [0, 1]),
            ([1, 2, 2], 2, [1, 2]),
            ([1, 2, 2, 2], 2, [1, 3]),
        ]
        
        for nums, target, expected in test_cases:
            result = self.solution.searchRange(nums, target)
            assert result == expected, f"Failed for {nums}, target {target}: got {result}, expected {expected}"
    
    def test_binary_search_boundary_errors(self):
        """Test binary search boundary condition errors"""
        # Cases that test binary search loop termination
        result = self.solution.searchRange([1], 1)
        assert result == [0, 0]
        
        result = self.solution.searchRange([1, 2], 1)
        assert result == [0, 0]
        
        result = self.solution.searchRange([1, 2], 2)
        assert result == [1, 1]
    
    def test_first_and_last_search_consistency(self):
        """Test that first and last search results are consistent"""
        test_arrays = [
            ([1, 2, 2, 2, 3], 2),
            ([5, 7, 7, 8, 8, 10], 8),
            ([1, 1, 1, 1], 1),
            ([1, 3, 5, 7, 9], 5),
        ]
        
        for nums, target in test_arrays:
            result = self.solution.searchRange(nums, target)
            if result != [-1, -1]:
                first, last = result
                # First position should be <= last position
                assert first <= last, f"First position {first} > last position {last}"
                # Elements at first and last positions should equal target
                assert nums[first] == target, f"Element at first position {nums[first]} != target {target}"
                assert nums[last] == target, f"Element at last position {nums[last]} != target {target}"
                # All elements between first and last should equal target
                for i in range(first, last + 1):
                    assert nums[i] == target, f"Element at position {i} is {nums[i]}, expected {target}"


# Parametrized tests for systematic coverage
class TestFindFirstLastPositionParametrized:
    """Parametrized tests for systematic coverage"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    @pytest.mark.parametrize("nums,target,expected", [
        ([], 1, [-1, -1]),
        ([1], 1, [0, 0]),
        ([1], 2, [-1, -1]),
        ([1, 2], 1, [0, 0]),
        ([1, 2], 2, [1, 1]),
        ([1, 2], 3, [-1, -1]),
        ([1, 1], 1, [0, 1]),
        ([5, 7, 7, 8, 8, 10], 8, [3, 4]),
        ([5, 7, 7, 8, 8, 10], 6, [-1, -1]),
        ([1, 2, 3, 3, 3, 4, 5], 3, [2, 4]),
        ([2, 2, 2, 2, 2], 2, [0, 4]),
    ])
    def test_known_cases_systematically(self, nums, target, expected):
        """Test known cases systematically using parametrization"""
        result = self.solution.searchRange(nums, target)
        assert result == expected, f"Failed for nums={nums}, target={target}: got {result}, expected {expected}"
    
    @pytest.mark.parametrize("array_size", [1, 2, 3, 5, 10, 50, 100])
    def test_all_same_elements_various_sizes(self, array_size):
        """Test arrays of various sizes with all same elements"""
        nums = [42] * array_size
        result = self.solution.searchRange(nums, 42)
        assert result == [0, array_size - 1]
    
    @pytest.mark.parametrize("position", [0, 1, 2, 3, 4])
    def test_single_occurrence_at_various_positions(self, position):
        """Test single occurrence at various positions in array"""
        nums = [1, 2, 3, 4, 5]
        target = nums[position]
        result = self.solution.searchRange(nums, target)
        assert result == [position, position]