import pytest
import time
from leetcode_problems.search_in_rotated_sorted_array import Solution


class TestSearchInRotatedSortedArray:
    
    def setup_method(self):
        """Setup for each test method"""
        self.solution = Solution()
    
    # Basic functionality tests
    def test_empty_array(self):
        """Test empty array returns -1"""
        assert self.solution.search([], 1) == -1
        assert self.solution.search([], 0) == -1
        assert self.solution.search([], -1) == -1
    
    def test_single_element_found(self):
        """Test single element array when target is found"""
        assert self.solution.search([1], 1) == 0
        assert self.solution.search([5], 5) == 0
        assert self.solution.search([0], 0) == 0
        assert self.solution.search([-1], -1) == 0
    
    def test_single_element_not_found(self):
        """Test single element array when target is not found"""
        assert self.solution.search([1], 2) == -1
        assert self.solution.search([5], 3) == -1
        assert self.solution.search([0], 1) == -1
        assert self.solution.search([-1], 0) == -1
    
    def test_two_elements_no_rotation(self):
        """Test two element array with no rotation"""
        assert self.solution.search([1, 2], 1) == 0
        assert self.solution.search([1, 2], 2) == 1
        assert self.solution.search([1, 2], 3) == -1
        assert self.solution.search([1, 2], 0) == -1
    
    def test_two_elements_with_rotation(self):
        """Test two element array with rotation"""
        assert self.solution.search([2, 1], 1) == 1
        assert self.solution.search([2, 1], 2) == 0
        assert self.solution.search([2, 1], 3) == -1
        assert self.solution.search([2, 1], 0) == -1
    
    def test_no_rotation_sorted_array(self):
        """Test normal sorted array (no rotation)"""
        nums = [1, 2, 3, 4, 5, 6, 7]
        assert self.solution.search(nums, 1) == 0
        assert self.solution.search(nums, 4) == 3
        assert self.solution.search(nums, 7) == 6
        assert self.solution.search(nums, 8) == -1
        assert self.solution.search(nums, 0) == -1
    
    def test_rotation_at_beginning(self):
        """Test array rotated at the beginning"""
        nums = [7, 1, 2, 3, 4, 5, 6]
        assert self.solution.search(nums, 7) == 0
        assert self.solution.search(nums, 1) == 1
        assert self.solution.search(nums, 6) == 6
        assert self.solution.search(nums, 8) == -1
    
    def test_rotation_at_middle(self):
        """Test array rotated at middle"""
        nums = [4, 5, 6, 7, 0, 1, 2]
        assert self.solution.search(nums, 0) == 4
        assert self.solution.search(nums, 3) == -1
        assert self.solution.search(nums, 4) == 0
        assert self.solution.search(nums, 7) == 3
        assert self.solution.search(nums, 2) == 6
    
    def test_rotation_at_end(self):
        """Test array rotated near the end"""
        nums = [2, 3, 4, 5, 6, 7, 1]
        assert self.solution.search(nums, 1) == 6
        assert self.solution.search(nums, 2) == 0
        assert self.solution.search(nums, 7) == 5
        assert self.solution.search(nums, 8) == -1
    
    # Edge cases and boundary conditions
    def test_duplicate_elements_no_rotation(self):
        """Test array with duplicate elements, no rotation"""
        nums = [1, 1, 1, 2, 2, 3]
        assert self.solution.search(nums, 1) in [0, 1, 2]  # Any valid index
        assert self.solution.search(nums, 2) in [3, 4]
        assert self.solution.search(nums, 3) == 5
        assert self.solution.search(nums, 4) == -1
    
    def test_duplicate_elements_with_rotation(self):
        """Test array with duplicate elements and rotation"""
        nums = [2, 2, 3, 1, 1, 1]
        assert self.solution.search(nums, 1) in [3, 4, 5]
        assert self.solution.search(nums, 2) in [0, 1]
        assert self.solution.search(nums, 3) == 2
        assert self.solution.search(nums, 4) == -1
    
    def test_all_same_elements(self):
        """Test array with all same elements"""
        nums = [1, 1, 1, 1, 1]
        assert self.solution.search(nums, 1) in [0, 1, 2, 3, 4]
        assert self.solution.search(nums, 2) == -1
    
    def test_negative_numbers(self):
        """Test array with negative numbers"""
        nums = [-1, 0, 1, 2, -3, -2]
        assert self.solution.search(nums, -3) == 4
        assert self.solution.search(nums, 0) == 1
        assert self.solution.search(nums, 2) == 3
        assert self.solution.search(nums, -4) == -1
    
    def test_large_numbers(self):
        """Test array with large numbers"""
        nums = [1000, 2000, 3000, 100, 200, 300]
        assert self.solution.search(nums, 100) == 3
        assert self.solution.search(nums, 3000) == 2
        assert self.solution.search(nums, 4000) == -1
    
    def test_target_at_rotation_point(self):
        """Test when target is at the rotation point"""
        nums = [4, 5, 6, 7, 0, 1, 2]
        assert self.solution.search(nums, 0) == 4  # Minimum element
        
        nums = [6, 7, 0, 1, 2, 4, 5]
        assert self.solution.search(nums, 0) == 2  # Minimum element
    
    def test_target_is_maximum(self):
        """Test when target is the maximum element"""
        nums = [4, 5, 6, 7, 0, 1, 2]
        assert self.solution.search(nums, 7) == 3
        
        nums = [2, 4, 5, 6, 7, 0, 1]
        assert self.solution.search(nums, 7) == 4
    
    def test_target_is_minimum(self):
        """Test when target is the minimum element"""
        nums = [4, 5, 6, 7, 0, 1, 2]
        assert self.solution.search(nums, 0) == 4
        
        nums = [2, 4, 5, 6, 7, 0, 1]
        assert self.solution.search(nums, 0) == 5
    
    # Comprehensive rotation tests
    def test_all_rotation_positions(self):
        """Test array rotated at all possible positions"""
        original = [1, 2, 3, 4, 5]
        
        # Test each rotation position
        for rotation in range(len(original)):
            rotated = original[rotation:] + original[:rotation]
            for target in original:
                result = self.solution.search(rotated, target)
                assert result != -1, f"Failed to find {target} in {rotated}"
                assert rotated[result] == target
    
    def test_rotation_with_different_sizes(self):
        """Test rotations with different array sizes"""
        for size in range(3, 8):
            original = list(range(1, size + 1))
            for rotation in range(size):
                rotated = original[rotation:] + original[:rotation]
                for target in original:
                    result = self.solution.search(rotated, target)
                    assert result != -1
                    assert rotated[result] == target
    
    # Performance tests
    def test_performance_large_array(self):
        """Test performance with large array"""
        size = 10000
        # Create rotated array
        original = list(range(size))
        rotation_point = size // 3
        nums = original[rotation_point:] + original[:rotation_point]
        
        # Test search performance
        start_time = time.time()
        result = self.solution.search(nums, size // 2)
        end_time = time.time()
        
        assert result != -1
        assert nums[result] == size // 2
        assert end_time - start_time < 0.1  # Should be very fast (O(log n))
    
    def test_performance_worst_case(self):
        """Test performance in worst case scenarios"""
        size = 1000
        nums = list(range(size))
        
        # Test multiple searches
        start_time = time.time()
        for target in [0, size//4, size//2, 3*size//4, size-1]:
            result = self.solution.search(nums, target)
            assert result == target
        end_time = time.time()
        
        assert end_time - start_time < 0.1
    
    def test_performance_many_searches(self):
        """Test performance with many searches on same array"""
        nums = [4, 5, 6, 7, 0, 1, 2]
        
        start_time = time.time()
        for _ in range(1000):
            for target in nums:
                result = self.solution.search(nums, target)
                assert result != -1
        end_time = time.time()
        
        assert end_time - start_time < 1.0
    
    # Binary search logic tests
    def test_left_half_sorted(self):
        """Test when left half is sorted"""
        nums = [4, 5, 6, 7, 0, 1, 2]
        # Left half [4,5,6,7] is sorted
        assert self.solution.search(nums, 5) == 1  # In left sorted half
        assert self.solution.search(nums, 1) == 5  # In right half
    
    def test_right_half_sorted(self):
        """Test when right half is sorted"""
        nums = [6, 7, 0, 1, 2, 4, 5]
        # Right half [1,2,4,5] is sorted
        assert self.solution.search(nums, 2) == 4  # In right sorted half
        assert self.solution.search(nums, 7) == 1  # In left half
    
    def test_target_in_sorted_half(self):
        """Test when target is in the sorted half"""
        nums = [4, 5, 6, 7, 0, 1, 2]
        # Target in left sorted half
        assert self.solution.search(nums, 6) == 2
        # Target in right half (when right is sorted)
        
        nums = [6, 7, 0, 1, 2, 4, 5]
        assert self.solution.search(nums, 4) == 5
    
    def test_target_in_unsorted_half(self):
        """Test when target is in the unsorted half"""
        nums = [4, 5, 6, 7, 0, 1, 2]
        # Target in right unsorted half
        assert self.solution.search(nums, 1) == 5
        
        nums = [6, 7, 0, 1, 2, 4, 5]
        # Target in left unsorted half
        assert self.solution.search(nums, 7) == 1
    
    # Boundary value tests
    def test_boundary_indices(self):
        """Test targets at boundary indices"""
        nums = [4, 5, 6, 7, 0, 1, 2]
        assert self.solution.search(nums, 4) == 0  # First element
        assert self.solution.search(nums, 2) == 6  # Last element
    
    def test_mid_point_targets(self):
        """Test targets at mid points"""
        nums = [4, 5, 6, 7, 0, 1, 2]
        mid = len(nums) // 2
        assert self.solution.search(nums, nums[mid]) == mid
    
    # Error handling and robustness
    def test_none_array(self):
        """Test None array input"""
        try:
            result = self.solution.search(None, 1)
            assert result == -1
        except (TypeError, AttributeError):
            # Either return -1 or raise exception is acceptable
            pass
    
    def test_extreme_values(self):
        """Test with extreme integer values"""
        import sys
        max_int = sys.maxsize
        min_int = -sys.maxsize - 1
        
        nums = [max_int, min_int, 0]
        assert self.solution.search(nums, max_int) == 0
        assert self.solution.search(nums, min_int) == 1
        assert self.solution.search(nums, 0) == 2
    
    # Algorithm correctness tests
    def test_binary_search_properties(self):
        """Test that binary search properties are maintained"""
        nums = [4, 5, 6, 7, 0, 1, 2]
        
        # Each search should eliminate half the search space
        # This is implicit in the O(log n) time complexity
        for target in nums:
            result = self.solution.search(nums, target)
            assert result != -1
            assert nums[result] == target
    
    def test_search_space_reduction(self):
        """Test that search space is properly reduced"""
        # Test with known array where we can trace the algorithm
        nums = [4, 5, 6, 7, 0, 1, 2]
        
        # Test various targets to ensure proper space reduction
        test_cases = [
            (0, 4),  # Target in right half
            (7, 3),  # Target in left half
            (5, 1),  # Target in left half
            (1, 5),  # Target in right half
        ]
        
        for target, expected_index in test_cases:
            result = self.solution.search(nums, target)
            assert result == expected_index
    
    # Stress tests
    def test_alternating_pattern(self):
        """Test with alternating high-low pattern"""
        nums = [100, 200, 1, 2, 3, 50, 75]
        for target in nums:
            result = self.solution.search(nums, target)
            assert result != -1
            assert nums[result] == target
    
    def test_fibonacci_like_sequence(self):
        """Test with Fibonacci-like rotated sequence"""
        nums = [8, 13, 21, 1, 1, 2, 3, 5]
        for target in nums:
            result = self.solution.search(nums, target)
            assert result != -1
            assert nums[result] == target
    
    def test_geometric_sequence(self):
        """Test with geometric sequence"""
        nums = [16, 32, 64, 1, 2, 4, 8]
        for target in nums:
            result = self.solution.search(nums, target)
            assert result != -1
            assert nums[result] == target
    
    # Regression tests
    def test_known_edge_cases(self):
        """Test known problematic cases"""
        # Cases that might cause off-by-one errors
        test_cases = [
            ([3, 1], 1, 1),
            ([1, 3], 3, 1),
            ([5, 1, 3], 3, 2),
            ([4, 5, 6, 7, 0, 1, 2], 0, 4),
            ([1], 0, -1),
        ]
        
        for nums, target, expected in test_cases:
            result = self.solution.search(nums, target)
            assert result == expected, f"Failed for nums={nums}, target={target}"
    
    def test_comparison_operators(self):
        """Test that comparison operators work correctly"""
        nums = [4, 5, 6, 7, 0, 1, 2]
        
        # Test boundary conditions for comparisons
        assert self.solution.search(nums, 4) == 0  # nums[left] == target
        assert self.solution.search(nums, 7) == 3  # nums[mid] in left sorted part
        assert self.solution.search(nums, 0) == 4  # nums[mid] in right part
    
    def test_integer_overflow_safety(self):
        """Test safety against integer overflow in mid calculation"""
        # Python handles big integers automatically, but test the logic
        large_array = list(range(1000))
        rotation_point = 500
        nums = large_array[rotation_point:] + large_array[:rotation_point]
        
        result = self.solution.search(nums, 750)
        assert result != -1
        assert nums[result] == 750
    
    def test_memory_efficiency(self):
        """Test that algorithm uses O(1) space"""
        import gc
        
        nums = [4, 5, 6, 7, 0, 1, 2]
        
        gc.collect()
        initial_objects = len(gc.get_objects())
        
        # Perform multiple searches
        for target in nums:
            self.solution.search(nums, target)
        
        gc.collect()
        final_objects = len(gc.get_objects())
        
        # Should not create many new objects
        assert final_objects - initial_objects < 50