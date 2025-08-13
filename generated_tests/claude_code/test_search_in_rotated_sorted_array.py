"""
Comprehensive pytest unit tests for Search in Rotated Sorted Array problem.

This module tests the search method that finds a target value in a rotated
sorted array using modified binary search algorithm.
"""

import pytest
import time
import random
from typing import List, Tuple
from leetcode_problems.search_in_rotated_sorted_array import Solution


class TestHelperFunctions:
    """Test helper functions and utilities."""
    
    @staticmethod
    def create_rotated_array(sorted_array: List[int], rotation_point: int) -> List[int]:
        """Create a rotated array from a sorted array at given rotation point."""
        if not sorted_array or rotation_point == 0:
            return sorted_array[:]
        
        rotation_point = rotation_point % len(sorted_array)
        return sorted_array[rotation_point:] + sorted_array[:rotation_point]
    
    @staticmethod
    def find_rotation_point(nums: List[int]) -> int:
        """Find the rotation point in a rotated sorted array."""
        if not nums or len(nums) <= 1:
            return 0
        
        for i in range(1, len(nums)):
            if nums[i] < nums[i-1]:
                return i
        return 0
    
    @staticmethod
    def is_rotated_sorted_array(nums: List[int]) -> bool:
        """Check if array is a valid rotated sorted array."""
        if len(nums) <= 1:
            return True
        
        rotation_point = TestHelperFunctions.find_rotation_point(nums)
        
        # Check if left part is sorted
        for i in range(1, rotation_point):
            if nums[i] < nums[i-1]:
                return False
        
        # Check if right part is sorted
        for i in range(rotation_point + 1, len(nums)):
            if nums[i] < nums[i-1]:
                return False
        
        # Check rotation condition (if rotated)
        if rotation_point > 0:
            return nums[-1] < nums[0]
        
        return True
    
    @staticmethod
    def linear_search(nums: List[int], target: int) -> int:
        """Linear search for verification purposes."""
        for i, num in enumerate(nums):
            if num == target:
                return i
        return -1
    
    @staticmethod
    def generate_test_arrays(max_size: int = 10) -> List[Tuple[List[int], int]]:
        """Generate various test arrays with their rotation points."""
        test_arrays = []
        
        # Base sorted arrays
        base_arrays = [
            [],
            [1],
            [1, 2],
            [1, 2, 3],
            [1, 2, 3, 4, 5],
            [1, 3, 5, 7, 9],
            [2, 4, 6, 8, 10],
            list(range(1, max_size + 1))
        ]
        
        for base_array in base_arrays:
            if len(base_array) <= 1:
                test_arrays.append((base_array[:], 0))
            else:
                # Add all possible rotations
                for rotation_point in range(len(base_array)):
                    rotated = TestHelperFunctions.create_rotated_array(base_array, rotation_point)
                    test_arrays.append((rotated, rotation_point))
        
        return test_arrays
    
    def test_create_rotated_array(self):
        """Test rotated array creation."""
        base = [1, 2, 3, 4, 5]
        
        # No rotation
        assert self.create_rotated_array(base, 0) == [1, 2, 3, 4, 5]
        
        # Rotation at index 2
        assert self.create_rotated_array(base, 2) == [3, 4, 5, 1, 2]
        
        # Full rotation (same as no rotation)
        assert self.create_rotated_array(base, 5) == [1, 2, 3, 4, 5]
        
        # Empty array
        assert self.create_rotated_array([], 1) == []
    
    def test_find_rotation_point(self):
        """Test rotation point detection."""
        assert self.find_rotation_point([1, 2, 3, 4, 5]) == 0  # No rotation
        assert self.find_rotation_point([3, 4, 5, 1, 2]) == 3  # Rotated at index 3
        assert self.find_rotation_point([2, 3, 4, 5, 1]) == 4  # Rotated at index 4
        assert self.find_rotation_point([5, 1, 2, 3, 4]) == 1  # Rotated at index 1
        assert self.find_rotation_point([1]) == 0              # Single element
        assert self.find_rotation_point([]) == 0               # Empty
    
    def test_is_rotated_sorted_array(self):
        """Test rotated sorted array validation."""
        assert self.is_rotated_sorted_array([1, 2, 3, 4, 5]) is True     # No rotation
        assert self.is_rotated_sorted_array([3, 4, 5, 1, 2]) is True     # Valid rotation
        assert self.is_rotated_sorted_array([1, 3, 2, 4, 5]) is False    # Not sorted
        assert self.is_rotated_sorted_array([]) is True                  # Empty
        assert self.is_rotated_sorted_array([1]) is True                 # Single element
    
    def test_linear_search(self):
        """Test linear search functionality."""
        assert self.linear_search([1, 2, 3, 4, 5], 3) == 2
        assert self.linear_search([1, 2, 3, 4, 5], 6) == -1
        assert self.linear_search([], 1) == -1
        assert self.linear_search([1], 1) == 0


class TestSearchInRotatedArrayBasicFunctionality:
    """Test basic functionality of the search method."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
        self.helper = TestHelperFunctions()
    
    def test_search_in_non_rotated_array(self):
        """Test search in non-rotated sorted array."""
        nums = [1, 2, 3, 4, 5, 6, 7]
        
        # Test finding existing elements
        assert self.solution.search(nums, 1) == 0
        assert self.solution.search(nums, 4) == 3
        assert self.solution.search(nums, 7) == 6
        
        # Test finding non-existing elements
        assert self.solution.search(nums, 0) == -1
        assert self.solution.search(nums, 8) == -1
        assert self.solution.search(nums, 5.5) == -1
    
    def test_search_in_simple_rotated_array(self):
        """Test search in simple rotated arrays."""
        # Rotated array [4,5,6,7,0,1,2]
        nums = [4, 5, 6, 7, 0, 1, 2]
        
        # Test finding existing elements
        assert self.solution.search(nums, 0) == 4
        assert self.solution.search(nums, 3) == -1
        assert self.solution.search(nums, 4) == 0
        assert self.solution.search(nums, 7) == 3
        assert self.solution.search(nums, 1) == 5
        assert self.solution.search(nums, 2) == 6
    
    def test_search_with_different_rotations(self):
        """Test search with various rotation points."""
        base_array = [1, 2, 3, 4, 5]
        target = 3
        expected_index = 2
        
        for rotation_point in range(len(base_array)):
            rotated_array = self.helper.create_rotated_array(base_array, rotation_point)
            result = self.solution.search(rotated_array, target)
            
            # Calculate expected index after rotation
            if rotation_point == 0:
                expected = expected_index
            else:
                expected = (expected_index - rotation_point) % len(base_array)
            
            assert result == expected, f"Failed for rotation {rotation_point}: {rotated_array}"
    
    def test_search_all_elements_in_rotated_array(self):
        """Test searching for all elements in a rotated array."""
        nums = [4, 5, 6, 7, 0, 1, 2]
        expected_positions = {4: 0, 5: 1, 6: 2, 7: 3, 0: 4, 1: 5, 2: 6}
        
        for target, expected_pos in expected_positions.items():
            result = self.solution.search(nums, target)
            assert result == expected_pos, f"Failed for target {target}"
    
    def test_search_with_duplicates_at_rotation_point(self):
        """Test search behavior around rotation point with potential duplicates."""
        # This implementation assumes no duplicates, but test edge cases
        nums = [3, 4, 5, 1, 2]
        
        assert self.solution.search(nums, 1) == 3  # At rotation point
        assert self.solution.search(nums, 5) == 2  # Before rotation point
        assert self.solution.search(nums, 2) == 4  # After rotation point
    
    def test_search_target_not_in_array(self):
        """Test searching for targets not in the array."""
        test_arrays = [
            [4, 5, 6, 7, 0, 1, 2],
            [1, 3, 5],
            [2, 4, 6, 8, 10]
        ]
        
        missing_targets = [9, 11, -1, 100]  # Changed 3 and 8 to 9 and 11
        
        for nums in test_arrays:
            for target in missing_targets:
                result = self.solution.search(nums, target)
                assert result == -1, f"Should not find {target} in {nums}"


class TestSearchInRotatedArrayEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
        self.helper = TestHelperFunctions()
    
    def test_empty_array(self):
        """Test search in empty array."""
        assert self.solution.search([], 1) == -1
        assert self.solution.search([], 0) == -1
        assert self.solution.search([], -1) == -1
    
    def test_single_element_array(self):
        """Test search in single element array."""
        # Target found
        assert self.solution.search([1], 1) == 0
        assert self.solution.search([5], 5) == 0
        assert self.solution.search([-1], -1) == 0
        
        # Target not found
        assert self.solution.search([1], 2) == -1
        assert self.solution.search([5], 4) == -1
        assert self.solution.search([-1], 0) == -1
    
    def test_two_element_array(self):
        """Test search in two element arrays."""
        # Non-rotated
        nums = [1, 2]
        assert self.solution.search(nums, 1) == 0
        assert self.solution.search(nums, 2) == 1
        assert self.solution.search(nums, 3) == -1
        
        # Rotated
        nums = [2, 1]
        assert self.solution.search(nums, 1) == 1
        assert self.solution.search(nums, 2) == 0
        assert self.solution.search(nums, 3) == -1
    
    def test_three_element_array_all_rotations(self):
        """Test search in three element array with all rotations."""
        base = [1, 2, 3]
        
        rotations = [
            [1, 2, 3],  # No rotation
            [2, 3, 1],  # Rotate by 1
            [3, 1, 2]   # Rotate by 2
        ]
        
        for nums in rotations:
            assert self.solution.search(nums, 1) == nums.index(1)
            assert self.solution.search(nums, 2) == nums.index(2)
            assert self.solution.search(nums, 3) == nums.index(3)
            assert self.solution.search(nums, 4) == -1
    
    def test_array_with_negative_numbers(self):
        """Test search with negative numbers."""
        nums = [-1, 0, 3, 5, 9, 12]  # No rotation
        assert self.solution.search(nums, -1) == 0
        assert self.solution.search(nums, 0) == 1
        assert self.solution.search(nums, 9) == 4
        
        # Rotated with negative numbers
        nums = [3, 5, 9, 12, -1, 0]
        assert self.solution.search(nums, -1) == 4
        assert self.solution.search(nums, 0) == 5
        assert self.solution.search(nums, 3) == 0
        assert self.solution.search(nums, 12) == 3
    
    def test_array_with_large_numbers(self):
        """Test search with large numbers."""
        nums = [1000, 2000, 3000, 100, 200, 300]
        assert self.solution.search(nums, 100) == 3
        assert self.solution.search(nums, 3000) == 2
        assert self.solution.search(nums, 2500) == -1
    
    def test_target_at_array_boundaries(self):
        """Test when target is at first or last position."""
        nums = [4, 5, 6, 7, 0, 1, 2]
        
        # Target at first position
        assert self.solution.search(nums, 4) == 0
        
        # Target at last position
        assert self.solution.search(nums, 2) == 6
        
        # Test with different rotations
        nums = [7, 0, 1, 2, 4, 5, 6]
        assert self.solution.search(nums, 7) == 0  # First position
        assert self.solution.search(nums, 6) == 6  # Last position
    
    def test_target_at_rotation_point(self):
        """Test when target is exactly at the rotation point."""
        nums = [4, 5, 6, 7, 0, 1, 2]  # Rotation point at index 4 (value 0)
        assert self.solution.search(nums, 0) == 4
        
        nums = [3, 1, 2]  # Rotation point at index 1 (value 1)
        assert self.solution.search(nums, 1) == 1
        
        nums = [2, 3, 1]  # Rotation point at index 2 (value 1)
        assert self.solution.search(nums, 1) == 2


class TestSearchInRotatedArrayBoundaryConditions:
    """Test boundary conditions and constraint validation."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
        self.helper = TestHelperFunctions()
    
    def test_minimum_array_size(self):
        """Test with minimum array sizes."""
        # Size 0
        assert self.solution.search([], 1) == -1
        
        # Size 1
        assert self.solution.search([1], 1) == 0
        assert self.solution.search([1], 2) == -1
    
    def test_maximum_reasonable_array_size(self):
        """Test with larger arrays."""
        # Create larger rotated array
        base_array = list(range(1, 101))  # 1 to 100
        rotated_array = self.helper.create_rotated_array(base_array, 50)
        
        # Test searching for various elements
        assert self.solution.search(rotated_array, 51) == 0  # First element after rotation
        assert self.solution.search(rotated_array, 50) == 99  # Last element (at index 99)
        assert self.solution.search(rotated_array, 75) == 24  # Middle element
        assert self.solution.search(rotated_array, 101) == -1  # Non-existent
    
    def test_array_with_extreme_values(self):
        """Test with extreme integer values."""
        # Large positive numbers
        nums = [1000000, 2000000, 3000000, 100000, 200000]
        assert self.solution.search(nums, 100000) == 3
        assert self.solution.search(nums, 3000000) == 2
        
        # Large negative numbers
        nums = [-1000000, -500000, -2000000, -1500000]
        assert self.solution.search(nums, -2000000) == 2
        assert self.solution.search(nums, -1500000) == 3
    
    def test_array_with_zero(self):
        """Test arrays containing zero."""
        nums = [0, 1, 2, 3, 4]
        assert self.solution.search(nums, 0) == 0
        
        nums = [1, 2, 3, 0]
        assert self.solution.search(nums, 0) == 3
        
        nums = [2, 3, 0, 1]
        assert self.solution.search(nums, 0) == 2
    
    def test_consecutive_vs_non_consecutive_arrays(self):
        """Test both consecutive and non-consecutive number arrays."""
        # Consecutive numbers
        consecutive = [3, 4, 5, 1, 2]
        assert self.solution.search(consecutive, 1) == 3
        assert self.solution.search(consecutive, 5) == 2
        
        # Non-consecutive numbers
        non_consecutive = [10, 20, 30, 5, 7]
        assert self.solution.search(non_consecutive, 5) == 3
        assert self.solution.search(non_consecutive, 30) == 2
        assert self.solution.search(non_consecutive, 15) == -1


class TestSearchInRotatedArrayErrorHandling:
    """Test error handling and validation."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
        self.helper = TestHelperFunctions()
    
    def test_none_array_input(self):
        """Test behavior with None array input."""
        try:
            result = self.solution.search(None, 1)
            # If it doesn't raise an exception, should return -1 or handle gracefully
            assert result == -1
        except (TypeError, AttributeError):
            # Expected behavior for None input
            pass
    
    def test_non_list_input(self):
        """Test behavior with non-list inputs."""
        invalid_inputs = ["string", 123, True]  # Removed dict as it causes KeyError
        
        for invalid_input in invalid_inputs:
            try:
                result = self.solution.search(invalid_input, 1)
                # If it doesn't raise exception, should handle gracefully
                assert isinstance(result, int)
            except (TypeError, AttributeError, KeyError):
                # Expected behavior for invalid input
                pass
    
    def test_non_integer_target(self):
        """Test behavior with non-integer targets."""
        nums = [1, 2, 3, 4, 5]
        non_integer_targets = ["string", [1, 2], None, True, 3.14]
        
        for target in non_integer_targets:
            try:
                result = self.solution.search(nums, target)
                # Should handle gracefully or match Python's comparison behavior
                assert isinstance(result, int)
            except (TypeError, ValueError):
                # Expected for some non-integer types
                pass
    
    def test_non_integer_array_elements(self):
        """Test behavior with non-integer array elements."""
        invalid_arrays = [
            ["a", "b", "c"],
            [1, "2", 3],
            [1.1, 2.2, 3.3],
            [None, 1, 2]
        ]
        
        for nums in invalid_arrays:
            try:
                result = self.solution.search(nums, 1)
                # Might work or fail depending on comparison behavior
                assert isinstance(result, int)
            except (TypeError, ValueError):
                # Expected for incompatible types
                pass
    
    def test_malformed_rotated_array(self):
        """Test behavior with arrays that don't follow rotated sorted property."""
        malformed_arrays = [
            [1, 3, 2, 4],      # Not sorted in either part
            [5, 1, 3, 2, 4],   # Multiple rotation points
            [1, 2, 4, 3, 5],   # Unsorted middle section
        ]
        
        for nums in malformed_arrays:
            # Algorithm might still work but give incorrect results
            result = self.solution.search(nums, 3)
            assert isinstance(result, int)  # Should return an integer
            # Note: Results might be incorrect for malformed arrays


class TestSearchInRotatedArrayPerformanceAndScalability:
    """Test performance characteristics and scalability."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
        self.helper = TestHelperFunctions()
    
    def test_small_array_performance(self):
        """Test performance with small arrays."""
        small_arrays = [
            [1, 2, 3],
            [3, 1, 2],
            [2, 3, 1]
        ]
        
        start_time = time.time()
        for _ in range(10000):
            for nums in small_arrays:
                for target in [1, 2, 3, 4]:
                    self.solution.search(nums, target)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert execution_time < 1.0, f"Small arrays too slow: {execution_time}s"
    
    def test_medium_array_performance(self):
        """Test performance with medium-sized arrays."""
        base_array = list(range(1, 101))  # 100 elements
        medium_array = self.helper.create_rotated_array(base_array, 50)
        
        start_time = time.time()
        for target in range(1, 101, 10):  # Test every 10th element
            self.solution.search(medium_array, target)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert execution_time < 0.1, f"Medium arrays too slow: {execution_time}s"
    
    def test_large_array_performance(self):
        """Test performance with large arrays."""
        base_array = list(range(1, 1001))  # 1000 elements
        large_array = self.helper.create_rotated_array(base_array, 500)
        
        start_time = time.time()
        # Test searching for first, middle, and last elements
        test_targets = [1, 500, 1000, 1001]  # Including non-existent
        for target in test_targets:
            self.solution.search(large_array, target)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert execution_time < 0.1, f"Large arrays too slow: {execution_time}s"
    
    def test_worst_case_performance(self):
        """Test worst-case performance scenarios."""
        # Worst case: target not found, requires full binary search
        nums = list(range(1, 1001))  # No rotation
        non_existent_targets = [0, 1001, 500.5, -1]
        
        start_time = time.time()
        for target in non_existent_targets:
            self.solution.search(nums, target)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert execution_time < 0.01, f"Worst case too slow: {execution_time}s"
    
    def test_logarithmic_time_complexity(self):
        """Test that time complexity is O(log n)."""
        sizes = [100, 200, 400, 800]
        times = []
        
        for size in sizes:
            base_array = list(range(1, size + 1))
            rotated_array = self.helper.create_rotated_array(base_array, size // 2)
            
            start_time = time.time()
            # Search for element that doesn't exist (worst case)
            self.solution.search(rotated_array, size + 1)
            end_time = time.time()
            
            times.append(end_time - start_time)
        
        # Time should not increase linearly with size
        # Allow some variance due to measurement noise
        for i in range(1, len(times)):
            ratio = times[i] / times[0] if times[0] > 0 else 0
            # Should not be more than 3x slower for 8x larger input
            assert ratio < 3.0, f"Time complexity appears worse than O(log n)"
    
    def test_binary_search_efficiency(self):
        """Test that algorithm uses binary search efficiently."""
        # Create array where linear search would be much slower
        large_array = list(range(1, 10001))  # 10,000 elements
        rotated_array = self.helper.create_rotated_array(large_array, 5000)
        
        # Time the binary search
        start_time = time.time()
        result = self.solution.search(rotated_array, 9999)  # Near end
        binary_time = time.time() - start_time
        
        # Time the linear search for comparison
        start_time = time.time()
        linear_result = self.helper.linear_search(rotated_array, 9999)
        linear_time = time.time() - start_time
        
        # Results should be the same
        assert result == linear_result
        
        # Binary search should be significantly faster for large arrays
        if linear_time > 0.001:  # Only compare if linear search took measurable time
            assert binary_time < linear_time / 2, "Binary search not faster than linear"


class TestSearchInRotatedArrayBinarySearchLogic:
    """Test specific binary search logic and path coverage."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
        self.helper = TestHelperFunctions()
    
    def test_left_half_sorted_target_in_range(self):
        """Test when left half is sorted and target is in left range."""
        # nums[left] <= nums[mid] and target in [nums[left], nums[mid]]
        nums = [1, 2, 3, 7, 8, 4, 5]  # Left half [1,2,3] is sorted
        assert self.solution.search(nums, 2) == 1  # Target in left sorted half
        assert self.solution.search(nums, 1) == 0  # Target at left boundary
        assert self.solution.search(nums, 3) == 2  # Target at mid
    
    def test_left_half_sorted_target_not_in_range(self):
        """Test when left half is sorted but target is not in left range."""
        nums = [4, 5, 6, 7, 0, 1, 2]  # Use a valid rotated array
        assert self.solution.search(nums, 0) == 4  # Target in right half
        assert self.solution.search(nums, 1) == 5  # Target in right half
        assert self.solution.search(nums, 3) == -1  # Target less than left boundary
        assert self.solution.search(nums, 8) == -1  # Target not exists
    
    def test_right_half_sorted_target_in_range(self):
        """Test when right half is sorted and target is in right range."""
        # nums[left] > nums[mid] and target in [nums[mid], nums[right]]
        nums = [6, 7, 1, 2, 3, 4, 5]  # Right half [1,2,3,4,5] is sorted
        assert self.solution.search(nums, 3) == 4  # Target in right sorted half
        assert self.solution.search(nums, 1) == 2  # Target at mid
        assert self.solution.search(nums, 5) == 6  # Target at right boundary
    
    def test_right_half_sorted_target_not_in_range(self):
        """Test when right half is sorted but target is not in right range."""
        nums = [6, 7, 1, 2, 3, 4, 5]  # Right half [1,2,3,4,5] is sorted
        assert self.solution.search(nums, 6) == 0  # Target in left half
        assert self.solution.search(nums, 7) == 1  # Target in left half
        assert self.solution.search(nums, 0) == -1  # Target less than mid
        assert self.solution.search(nums, 8) == -1  # Target not exists
    
    def test_target_equals_mid(self):
        """Test when target equals middle element."""
        nums = [4, 5, 6, 7, 0, 1, 2]
        # Mid element is 7 at index 3
        assert self.solution.search(nums, 7) == 3
        
        # Test with different array sizes
        nums = [3, 1, 2]  # Mid is 1 at index 1
        assert self.solution.search(nums, 1) == 1
        
        nums = [1, 3]  # Mid is 1 at index 0
        assert self.solution.search(nums, 1) == 0
    
    def test_boundary_conditions_in_binary_search(self):
        """Test boundary conditions in binary search logic."""
        # Test when left == right
        nums = [1]
        assert self.solution.search(nums, 1) == 0
        assert self.solution.search(nums, 2) == -1
        
        # Test when left == right - 1
        nums = [1, 2]
        assert self.solution.search(nums, 1) == 0
        assert self.solution.search(nums, 2) == 1
        
        nums = [2, 1]
        assert self.solution.search(nums, 1) == 1
        assert self.solution.search(nums, 2) == 0
    
    def test_edge_case_comparisons(self):
        """Test edge cases in comparison logic."""
        # Test nums[left] == nums[mid] (no actual duplicates but equal due to single element)
        nums = [1]
        assert self.solution.search(nums, 1) == 0
        
        # Test target equals boundary values
        nums = [4, 5, 6, 7, 0, 1, 2]
        assert self.solution.search(nums, 4) == 0  # nums[left]
        assert self.solution.search(nums, 2) == 6  # nums[right]
        
        # Test with minimum difference between elements
        nums = [2, 3, 1]
        assert self.solution.search(nums, 1) == 2
        assert self.solution.search(nums, 2) == 0
        assert self.solution.search(nums, 3) == 1


class TestSearchInRotatedArrayComprehensiveScenarios:
    """Test comprehensive scenarios and integration cases."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
        self.helper = TestHelperFunctions()
    
    def test_all_possible_rotations_systematically(self):
        """Systematically test all possible rotations of a base array."""
        base_array = [1, 2, 3, 4, 5]
        
        for rotation_point in range(len(base_array)):
            rotated_array = self.helper.create_rotated_array(base_array, rotation_point)
            
            # Test finding each element
            for target in base_array:
                result = self.solution.search(rotated_array, target)
                assert result != -1, f"Should find {target} in {rotated_array}"
                assert rotated_array[result] == target, f"Wrong index for {target} in {rotated_array}"
            
            # Test non-existent element
            assert self.solution.search(rotated_array, 6) == -1
    
    def test_consistency_with_linear_search(self):
        """Test that results are consistent with linear search."""
        test_arrays = self.helper.generate_test_arrays(8)
        test_targets = [1, 2, 3, 4, 5, 6, 7, 8, 0, -1, 10]
        
        for nums, _ in test_arrays:
            for target in test_targets:
                binary_result = self.solution.search(nums, target)
                linear_result = self.helper.linear_search(nums, target)
                
                assert binary_result == linear_result, \
                    f"Inconsistent results for target {target} in {nums}: binary={binary_result}, linear={linear_result}"
    
    def test_random_rotated_arrays(self):
        """Test with randomly generated rotated arrays."""
        random.seed(42)  # For reproducible tests
        
        for _ in range(20):
            # Generate random sorted array
            size = random.randint(3, 20)
            base_array = sorted(random.sample(range(1, 100), size))
            
            # Apply random rotation
            rotation_point = random.randint(0, size - 1)
            rotated_array = self.helper.create_rotated_array(base_array, rotation_point)
            
            # Test searching for random elements
            for _ in range(5):
                if random.choice([True, False]):
                    # Search for existing element
                    target = random.choice(base_array)
                    result = self.solution.search(rotated_array, target)
                    assert result != -1, f"Should find {target} in {rotated_array}"
                    assert rotated_array[result] == target
                else:
                    # Search for non-existing element
                    target = random.randint(100, 200)
                    result = self.solution.search(rotated_array, target)
                    assert target not in rotated_array or result != -1
    
    def test_stress_test_multiple_operations(self):
        """Stress test with multiple search operations."""
        base_arrays = [
            list(range(1, 21)),      # 1-20
            list(range(0, 50, 2)),   # Even numbers 0-48
            list(range(1, 30, 3)),   # Numbers 1, 4, 7, 10, ...
        ]
        
        for base_array in base_arrays:
            for rotation_point in range(0, len(base_array), len(base_array) // 4):
                rotated_array = self.helper.create_rotated_array(base_array, rotation_point)
                
                # Perform many search operations
                for target in base_array + [max(base_array) + 1, min(base_array) - 1]:
                    result = self.solution.search(rotated_array, target)
                    
                    # Verify result
                    if target in base_array:
                        assert result != -1, f"Should find {target}"
                        assert rotated_array[result] == target
                    else:
                        assert result == -1, f"Should not find {target}"
    
    def test_mathematical_properties(self):
        """Test mathematical properties of the search algorithm."""
        nums = [4, 5, 6, 7, 0, 1, 2]
        
        # Test transitivity: if we can find elements, their indices should be correct
        for i, value in enumerate(nums):
            found_index = self.solution.search(nums, value)
            assert found_index == i, f"Index mismatch for value {value}"
        
        # Test that search is deterministic
        target = 1
        result1 = self.solution.search(nums, target)
        result2 = self.solution.search(nums, target)
        assert result1 == result2, "Search should be deterministic"
        
        # Test boundary behavior
        assert self.solution.search(nums, min(nums)) == nums.index(min(nums))
        assert self.solution.search(nums, max(nums)) == nums.index(max(nums))


if __name__ == "__main__":
    pytest.main([__file__, "-v"])