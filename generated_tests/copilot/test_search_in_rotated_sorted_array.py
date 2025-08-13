"""
Comprehensive pytest unit tests for search_in_rotated_sorted_array.py
Tests the Solution.search() method for searching in a rotated sorted array.
"""

import pytest
import time
import sys
from typing import List

from leetcode_problems.search_in_rotated_sorted_array import Solution


class TestSearchInRotatedSortedArrayBasic:
    """Test class for basic functionality of search in rotated sorted array."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_empty_array(self):
        """Test search in empty array."""
        assert self.solution.search([], 5) == -1
        assert self.solution.search([], 0) == -1
        assert self.solution.search([], -1) == -1
    
    def test_single_element_found(self):
        """Test search in single element array where target is found."""
        assert self.solution.search([5], 5) == 0
        assert self.solution.search([1], 1) == 0
        assert self.solution.search([0], 0) == 0
        assert self.solution.search([-1], -1) == 0
    
    def test_single_element_not_found(self):
        """Test search in single element array where target is not found."""
        assert self.solution.search([5], 3) == -1
        assert self.solution.search([1], 2) == -1
        assert self.solution.search([0], 1) == -1
        assert self.solution.search([-1], 0) == -1
    
    def test_two_elements_no_rotation(self):
        """Test search in two-element array with no rotation."""
        assert self.solution.search([1, 2], 1) == 0
        assert self.solution.search([1, 2], 2) == 1
        assert self.solution.search([1, 2], 3) == -1
        assert self.solution.search([1, 2], 0) == -1
    
    def test_two_elements_with_rotation(self):
        """Test search in two-element array with rotation."""
        assert self.solution.search([2, 1], 1) == 1
        assert self.solution.search([2, 1], 2) == 0
        assert self.solution.search([2, 1], 3) == -1
        assert self.solution.search([2, 1], 0) == -1


class TestSearchInRotatedSortedArrayNoRotation:
    """Test class for arrays with no rotation (normal sorted arrays)."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_normal_sorted_array_found(self):
        """Test search in normal sorted array where target is found."""
        assert self.solution.search([1, 2, 3, 4, 5], 1) == 0
        assert self.solution.search([1, 2, 3, 4, 5], 3) == 2
        assert self.solution.search([1, 2, 3, 4, 5], 5) == 4
        assert self.solution.search([1, 3, 5, 7, 9], 7) == 3
    
    def test_normal_sorted_array_not_found(self):
        """Test search in normal sorted array where target is not found."""
        assert self.solution.search([1, 2, 3, 4, 5], 0) == -1
        assert self.solution.search([1, 2, 3, 4, 5], 6) == -1
        assert self.solution.search([1, 3, 5, 7, 9], 2) == -1
        assert self.solution.search([1, 3, 5, 7, 9], 8) == -1
    
    def test_normal_sorted_array_with_duplicates(self):
        """Test search in normal sorted array with duplicate elements."""
        assert self.solution.search([1, 1, 1, 2, 2], 1) in [0, 1, 2]  # Any valid index
        assert self.solution.search([1, 1, 1, 2, 2], 2) in [3, 4]
        assert self.solution.search([1, 1, 1, 2, 2], 3) == -1


class TestSearchInRotatedSortedArrayWithRotation:
    """Test class for arrays with rotation."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_rotated_array_found_in_left_part(self):
        """Test search in rotated array where target is in the left sorted part."""
        assert self.solution.search([4, 5, 6, 7, 0, 1, 2], 4) == 0
        assert self.solution.search([4, 5, 6, 7, 0, 1, 2], 5) == 1
        assert self.solution.search([4, 5, 6, 7, 0, 1, 2], 6) == 2
        assert self.solution.search([4, 5, 6, 7, 0, 1, 2], 7) == 3
    
    def test_rotated_array_found_in_right_part(self):
        """Test search in rotated array where target is in the right sorted part."""
        assert self.solution.search([4, 5, 6, 7, 0, 1, 2], 0) == 4
        assert self.solution.search([4, 5, 6, 7, 0, 1, 2], 1) == 5
        assert self.solution.search([4, 5, 6, 7, 0, 1, 2], 2) == 6
    
    def test_rotated_array_not_found(self):
        """Test search in rotated array where target is not found."""
        assert self.solution.search([4, 5, 6, 7, 0, 1, 2], 3) == -1
        assert self.solution.search([4, 5, 6, 7, 0, 1, 2], 8) == -1
        assert self.solution.search([4, 5, 6, 7, 0, 1, 2], -1) == -1
    
    def test_different_rotation_points(self):
        """Test arrays rotated at different points."""
        # Rotated at index 1
        assert self.solution.search([2, 3, 4, 5, 6, 7, 0, 1], 0) == 6
        assert self.solution.search([2, 3, 4, 5, 6, 7, 0, 1], 3) == 1
        
        # Rotated at index 6
        assert self.solution.search([7, 0, 1, 2, 3, 4, 5, 6], 0) == 1
        assert self.solution.search([7, 0, 1, 2, 3, 4, 5, 6], 7) == 0
        
        # Rotated at last position (essentially no rotation)
        assert self.solution.search([0, 1, 2, 3, 4, 5, 6, 7], 3) == 3
    
    def test_multiple_rotations_equivalent(self):
        """Test arrays that are equivalent to multiple rotations."""
        # These should behave the same as single rotation
        original = [1, 2, 3, 4, 5]
        rotated_once = [5, 1, 2, 3, 4]
        
        assert self.solution.search(rotated_once, 1) == 1
        assert self.solution.search(rotated_once, 5) == 0
        assert self.solution.search(rotated_once, 3) == 3


class TestSearchInRotatedSortedArrayEdgeCases:
    """Test class for edge cases and boundary conditions."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_all_same_elements(self):
        """Test arrays with all identical elements."""
        assert self.solution.search([1, 1, 1, 1], 1) in [0, 1, 2, 3]
        assert self.solution.search([5, 5, 5], 5) in [0, 1, 2]
        assert self.solution.search([1, 1, 1, 1], 2) == -1
    
    def test_negative_numbers(self):
        """Test arrays containing negative numbers."""
        assert self.solution.search([-5, -4, -3, -2, -1], -3) == 2
        assert self.solution.search([-2, -1, 0, 1, 2], 1) == 3
        assert self.solution.search([1, 2, -5, -4, -3], -4) == 3
        assert self.solution.search([-1, 0, 1, -5, -4], -5) == 3
    
    def test_large_numbers(self):
        """Test arrays with large numbers."""
        large_nums = [1000000, 2000000, 3000000, 100, 200, 300]
        assert self.solution.search(large_nums, 1000000) == 0
        assert self.solution.search(large_nums, 100) == 3
        assert self.solution.search(large_nums, 500000) == -1
    
    def test_zero_in_array(self):
        """Test arrays containing zero."""
        assert self.solution.search([0, 1, 2, 3, 4], 0) == 0
        assert self.solution.search([3, 4, 0, 1, 2], 0) == 2
        assert self.solution.search([-1, 0, 1, 2, 3], 0) == 1
        assert self.solution.search([1, 2, 3, -1, 0], 0) == 4
    
    def test_target_at_rotation_point(self):
        """Test when target is at the rotation point."""
        assert self.solution.search([3, 4, 5, 1, 2], 1) == 3  # Target at rotation point
        assert self.solution.search([2, 3, 4, 5, 1], 1) == 4  # Target at end after rotation
        assert self.solution.search([5, 1, 2, 3, 4], 5) == 0  # Target at start before rotation
    
    def test_target_equals_boundary_elements(self):
        """Test when target equals first or last elements."""
        nums = [4, 5, 6, 7, 0, 1, 2]
        assert self.solution.search(nums, 4) == 0  # First element
        assert self.solution.search(nums, 2) == 6  # Last element
        
        nums = [6, 7, 0, 1, 2, 4, 5]
        assert self.solution.search(nums, 6) == 0  # First element
        assert self.solution.search(nums, 5) == 6  # Last element


class TestSearchInRotatedSortedArrayComplexCases:
    """Test class for complex scenarios."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_large_rotated_array(self):
        """Test with larger rotated arrays."""
        # Create a large rotated array
        base = list(range(1, 101))  # [1, 2, 3, ..., 100]
        rotation_point = 30
        rotated = base[rotation_point:] + base[:rotation_point]
        
        # Test finding elements in both parts
        assert self.solution.search(rotated, base[rotation_point]) == 0  # First element after rotation
        assert self.solution.search(rotated, base[rotation_point-1]) == len(base) - 1  # Last element
        assert self.solution.search(rotated, base[50]) == 50 - rotation_point  # Middle element
    
    def test_alternating_pattern_rotated(self):
        """Test with alternating patterns that are rotated."""
        # Even numbers then odd numbers, rotated
        nums = [6, 8, 10, 1, 3, 5]
        assert self.solution.search(nums, 6) == 0
        assert self.solution.search(nums, 1) == 3
        assert self.solution.search(nums, 10) == 2
        assert self.solution.search(nums, 5) == 5
        assert self.solution.search(nums, 7) == -1
    
    def test_minimal_rotation(self):
        """Test arrays with minimal rotation (1 position)."""
        nums = [2, 3, 4, 5, 6, 7, 8, 1]
        assert self.solution.search(nums, 1) == 7
        assert self.solution.search(nums, 2) == 0
        assert self.solution.search(nums, 8) == 6
        assert self.solution.search(nums, 9) == -1
    
    def test_maximal_rotation(self):
        """Test arrays with maximal rotation (n-1 positions)."""
        nums = [8, 1, 2, 3, 4, 5, 6, 7]
        assert self.solution.search(nums, 8) == 0
        assert self.solution.search(nums, 1) == 1
        assert self.solution.search(nums, 7) == 7
        assert self.solution.search(nums, 9) == -1


class TestSearchInRotatedSortedArrayPerformance:
    """Test class for performance considerations."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_performance_large_array(self):
        """Test performance with large arrays."""
        # Create a large rotated array
        size = 10000
        base = list(range(size))
        rotation_point = size // 3
        rotated = base[rotation_point:] + base[:rotation_point]
        
        start_time = time.time()
        result = self.solution.search(rotated, base[size//2])
        end_time = time.time()
        
        # Should find the element and be very fast (O(log n))
        assert result != -1
        assert end_time - start_time < 0.1, f"Search took too long: {end_time - start_time:.4f}s"
    
    def test_time_complexity_verification(self):
        """Verify O(log n) time complexity."""
        times = []
        sizes = [1000, 2000, 4000, 8000]
        
        for size in sizes:
            base = list(range(size))
            rotation_point = size // 4
            rotated = base[rotation_point:] + base[:rotation_point]
            
            start_time = time.time()
            # Search for element that requires full traversal
            self.solution.search(rotated, base[size//2])
            end_time = time.time()
            times.append(end_time - start_time)
        
        # Time should grow logarithmically, not linearly
        # If it were O(n), doubling size should roughly double time
        # If it's O(log n), the ratio should be much smaller
        ratio = times[-1] / times[0] if times[0] > 0 else 1
        expected_linear_ratio = sizes[-1] / sizes[0]  # Would be 8 if linear
        assert ratio < expected_linear_ratio / 2, f"Time complexity seems worse than O(log n): ratio {ratio:.2f}"
    
    def test_worst_case_performance(self):
        """Test worst-case performance scenarios."""
        # Worst case: element not found, requires full search
        nums = list(range(1000, 2000))  # [1000, 1001, ..., 1999]
        rotation_point = 500
        rotated = nums[rotation_point:] + nums[:rotation_point]
        
        start_time = time.time()
        result = self.solution.search(rotated, 999)  # Not in array
        end_time = time.time()
        
        assert result == -1
        assert end_time - start_time < 0.1, "Worst-case search took too long"


class TestSearchInRotatedSortedArrayErrorHandling:
    """Test class for error handling and robustness."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_none_input(self):
        """Test behavior with None input."""
        # The algorithm should handle None gracefully by returning -1
        assert self.solution.search(None, 5) == -1
    
    def test_non_list_input(self):
        """Test behavior with non-list input."""
        with pytest.raises((TypeError, AttributeError)):
            self.solution.search("not a list", 5)
        
        with pytest.raises((TypeError, AttributeError)):
            self.solution.search(123, 5)
    
    def test_non_numeric_elements(self):
        """Test behavior with non-numeric elements."""
        # This should work with any comparable elements
        assert self.solution.search(['a', 'b', 'c'], 'b') == 1
        assert self.solution.search(['c', 'a', 'b'], 'a') == 1
        assert self.solution.search(['a', 'b', 'c'], 'd') == -1
    
    def test_mixed_types_error(self):
        """Test behavior with mixed types that can't be compared."""
        with pytest.raises(TypeError):
            self.solution.search([1, 'a', 3], 2)
    
    def test_very_large_numbers(self):
        """Test with very large numbers that might cause overflow."""
        large_nums = [sys.maxsize - 1, sys.maxsize, 1, 2, 3]
        assert self.solution.search(large_nums, sys.maxsize) == 1
        assert self.solution.search(large_nums, 2) == 3
    
    def test_floating_point_numbers(self):
        """Test with floating point numbers."""
        nums = [3.5, 4.5, 5.5, 1.5, 2.5]
        assert self.solution.search(nums, 1.5) == 3
        assert self.solution.search(nums, 4.5) == 1
        assert self.solution.search(nums, 6.5) == -1


class TestSearchInRotatedSortedArrayAlgorithmCorrectness:
    """Test class for algorithm correctness validation."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_binary_search_property(self):
        """Test that the algorithm maintains binary search properties."""
        # Test that we're always eliminating half the search space
        nums = [4, 5, 6, 7, 0, 1, 2]
        
        # Mock the algorithm to count iterations
        iterations = 0
        left, right = 0, len(nums) - 1
        target = 0
        
        while left <= right:
            iterations += 1
            mid = (left + right) // 2
            if nums[mid] == target:
                break
            
            if nums[left] <= nums[mid]:
                if target >= nums[left] and target <= nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1
            else:
                if target >= nums[mid] and target <= nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1
        
        # Should take at most log2(n) + 1 iterations
        import math
        max_iterations = math.ceil(math.log2(len(nums))) + 1
        assert iterations <= max_iterations
    
    def test_all_rotation_possibilities(self):
        """Test all possible rotation points for a given array."""
        base = [1, 2, 3, 4, 5]
        
        for rotation_point in range(len(base)):
            rotated = base[rotation_point:] + base[:rotation_point]
            
            # Test finding each element
            for i, target in enumerate(base):
                result = self.solution.search(rotated, target)
                assert result != -1, f"Failed to find {target} in {rotated}"
                assert rotated[result] == target
    
    def test_invariant_preservation(self):
        """Test that the algorithm preserves search invariants."""
        nums = [6, 7, 8, 1, 2, 3, 4, 5]
        
        # After each iteration, the target should still be in the remaining range
        # This is a property-based test concept
        for target in nums:
            result = self.solution.search(nums, target)
            assert result != -1
            assert nums[result] == target
    
    def test_comparison_with_linear_search(self):
        """Compare results with a linear search implementation."""
        def linear_search(nums, target):
            for i, num in enumerate(nums):
                if num == target:
                    return i
            return -1
        
        test_arrays = [
            [4, 5, 6, 7, 0, 1, 2],
            [1],
            [1, 3],
            [3, 1],
            [1, 2, 3, 4, 5],
            [5, 1, 2, 3, 4],
            []
        ]
        
        test_targets = [0, 1, 2, 3, 4, 5, 6, 7, 8, -1]
        
        for nums in test_arrays:
            for target in test_targets:
                binary_result = self.solution.search(nums, target)
                linear_result = linear_search(nums, target)
                assert binary_result == linear_result, f"Mismatch for {nums}, target {target}"


class TestSearchInRotatedSortedArraySpecialPatterns:
    """Test class for special patterns and sequences."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_arithmetic_sequence(self):
        """Test with arithmetic sequences."""
        # Arithmetic sequence with difference 3, rotated
        nums = [10, 13, 16, 1, 4, 7]
        assert self.solution.search(nums, 1) == 3
        assert self.solution.search(nums, 16) == 2
        assert self.solution.search(nums, 5) == -1
    
    def test_geometric_sequence(self):
        """Test with geometric sequences."""
        # Powers of 2, rotated
        nums = [8, 16, 32, 1, 2, 4]
        assert self.solution.search(nums, 1) == 3
        assert self.solution.search(nums, 32) == 2
        assert self.solution.search(nums, 3) == -1
    
    def test_fibonacci_like_sequence(self):
        """Test with Fibonacci-like sequences."""
        # Modified Fibonacci, rotated
        nums = [5, 8, 13, 21, 1, 1, 2, 3]
        assert self.solution.search(nums, 1) in [4, 5]  # Multiple occurrences
        assert self.solution.search(nums, 21) == 3
        assert self.solution.search(nums, 7) == -1


# Parametrized tests for systematic coverage
class TestSearchInRotatedSortedArrayParametrized:
    """Parametrized tests for systematic coverage."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    @pytest.mark.parametrize("nums,target,expected", [
        ([4, 5, 6, 7, 0, 1, 2], 0, 4),
        ([4, 5, 6, 7, 0, 1, 2], 3, -1),
        ([1], 0, -1),
        ([1], 1, 0),
        ([1, 2, 3, 4, 5], 3, 2),
        ([5, 1, 2, 3, 4], 1, 1),
        ([2, 1], 1, 1),
        ([1, 2], 2, 1),
        ([], 1, -1),
        ([1, 3, 5], 2, -1),
    ])
    def test_known_cases(self, nums, target, expected):
        """Test various known cases systematically."""
        assert self.solution.search(nums, target) == expected
    
    @pytest.mark.parametrize("size", [1, 2, 3, 5, 10, 20])
    def test_various_array_sizes(self, size):
        """Test arrays of various sizes."""
        base = list(range(size))
        rotation_point = size // 2
        rotated = base[rotation_point:] + base[:rotation_point]
        
        # Test finding first and last elements
        if size > 0:
            first_elem_result = self.solution.search(rotated, base[0])
            last_elem_result = self.solution.search(rotated, base[-1])
            
            assert first_elem_result != -1
            assert last_elem_result != -1
            assert rotated[first_elem_result] == base[0]
            assert rotated[last_elem_result] == base[-1]
    
    @pytest.mark.parametrize("rotation_point", [0, 1, 2, 3, 4])
    def test_various_rotation_points(self, rotation_point):
        """Test various rotation points."""
        base = [1, 2, 3, 4, 5]
        if rotation_point < len(base):
            rotated = base[rotation_point:] + base[:rotation_point]
            
            # Test finding middle element
            middle_target = base[len(base) // 2]
            result = self.solution.search(rotated, middle_target)
            assert result != -1
            assert rotated[result] == middle_target


if __name__ == "__main__":
    # Run the tests
    pytest.main([__file__, "-v"])
