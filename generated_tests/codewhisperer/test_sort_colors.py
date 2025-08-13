import pytest
import time
from leetcode_problems.sort_colors import Solution


class TestSortColors:
    """Comprehensive test suite for the sortColors method."""
    
    def setup_method(self):
        """Setup method to initialize Solution instance for each test."""
        self.solution = Solution()
    
    # Basic functionality tests
    def test_sort_colors_basic_case(self):
        """Test basic sorting with all three colors."""
        nums = [2, 0, 2, 1, 1, 0]
        self.solution.sortColors(nums)
        assert nums == [0, 0, 1, 1, 2, 2]
    
    def test_sort_colors_already_sorted(self):
        """Test array that is already sorted."""
        nums = [0, 0, 1, 1, 2, 2]
        self.solution.sortColors(nums)
        assert nums == [0, 0, 1, 1, 2, 2]
    
    def test_sort_colors_reverse_sorted(self):
        """Test array sorted in reverse order."""
        nums = [2, 2, 1, 1, 0, 0]
        self.solution.sortColors(nums)
        assert nums == [0, 0, 1, 1, 2, 2]
    
    def test_sort_colors_random_order(self):
        """Test array with random color distribution."""
        nums = [1, 2, 0, 1, 0, 2]
        self.solution.sortColors(nums)
        assert nums == [0, 0, 1, 1, 2, 2]
    
    # Edge cases and boundary conditions
    def test_sort_colors_empty_array(self):
        """Test empty array edge case."""
        nums = []
        self.solution.sortColors(nums)
        assert nums == []
    
    def test_sort_colors_single_element(self):
        """Test single element arrays for each color."""
        for color in [0, 1, 2]:
            nums = [color]
            self.solution.sortColors(nums)
            assert nums == [color]
    
    def test_sort_colors_two_elements(self):
        """Test two-element arrays with different combinations."""
        test_cases = [
            ([0, 1], [0, 1]),
            ([1, 0], [0, 1]),
            ([0, 2], [0, 2]),
            ([2, 0], [0, 2]),
            ([1, 2], [1, 2]),
            ([2, 1], [1, 2]),
            ([0, 0], [0, 0]),
            ([1, 1], [1, 1]),
            ([2, 2], [2, 2])
        ]
        for input_nums, expected in test_cases:
            nums = input_nums.copy()
            self.solution.sortColors(nums)
            assert nums == expected
    
    def test_sort_colors_single_color_arrays(self):
        """Test arrays containing only one type of color."""
        # All zeros
        nums = [0, 0, 0, 0]
        self.solution.sortColors(nums)
        assert nums == [0, 0, 0, 0]
        
        # All ones
        nums = [1, 1, 1, 1]
        self.solution.sortColors(nums)
        assert nums == [1, 1, 1, 1]
        
        # All twos
        nums = [2, 2, 2, 2]
        self.solution.sortColors(nums)
        assert nums == [2, 2, 2, 2]
    
    def test_sort_colors_two_color_combinations(self):
        """Test arrays with only two types of colors."""
        # Only 0s and 1s
        nums = [1, 0, 1, 0, 0, 1]
        self.solution.sortColors(nums)
        assert nums == [0, 0, 0, 1, 1, 1]
        
        # Only 0s and 2s
        nums = [2, 0, 2, 0, 0, 2]
        self.solution.sortColors(nums)
        assert nums == [0, 0, 0, 2, 2, 2]
        
        # Only 1s and 2s
        nums = [2, 1, 2, 1, 1, 2]
        self.solution.sortColors(nums)
        assert nums == [1, 1, 1, 2, 2, 2]
    
    def test_sort_colors_alternating_pattern(self):
        """Test alternating color patterns."""
        nums = [0, 1, 2, 0, 1, 2, 0, 1, 2]
        self.solution.sortColors(nums)
        assert nums == [0, 0, 0, 1, 1, 1, 2, 2, 2]
    
    def test_sort_colors_worst_case_pattern(self):
        """Test pattern that requires maximum swaps."""
        nums = [2, 1, 0, 2, 1, 0]
        self.solution.sortColors(nums)
        assert nums == [0, 0, 1, 1, 2, 2]
    
    # Validation tests
    def test_sort_colors_maintains_count(self):
        """Test that sorting maintains the count of each color."""
        nums = [2, 0, 1, 2, 1, 0, 1, 2, 0]
        original_counts = [nums.count(i) for i in range(3)]
        
        self.solution.sortColors(nums)
        
        sorted_counts = [nums.count(i) for i in range(3)]
        assert original_counts == sorted_counts
        assert nums == [0, 0, 0, 1, 1, 1, 2, 2, 2]
    
    def test_sort_colors_in_place_modification(self):
        """Test that the array is modified in-place."""
        nums = [2, 0, 1]
        original_id = id(nums)
        
        result = self.solution.sortColors(nums)
        
        assert result is None  # Method should not return anything
        assert id(nums) == original_id  # Same object reference
        assert nums == [0, 1, 2]
    
    def test_sort_colors_stability_check(self):
        """Test sorting correctness with multiple test cases."""
        test_cases = [
            [2, 0, 2, 1, 1, 0],
            [2, 0, 1],
            [0],
            [1],
            [2],
            [1, 0],
            [2, 1],
            [0, 2],
            [1, 2, 0, 0, 1, 2, 1, 0, 2]
        ]
        
        for test_case in test_cases:
            nums = test_case.copy()
            expected = sorted(test_case)
            self.solution.sortColors(nums)
            assert nums == expected
    
    # Performance tests
    def test_sort_colors_large_array_performance(self):
        """Test performance with larger arrays."""
        # Create array with 10000 elements
        import random
        random.seed(42)  # For reproducible results
        nums = [random.randint(0, 2) for _ in range(10000)]
        expected = sorted(nums.copy())
        
        start_time = time.time()
        self.solution.sortColors(nums)
        end_time = time.time()
        
        assert nums == expected
        assert end_time - start_time < 1.0  # Should complete within 1 second
    
    def test_sort_colors_linear_time_complexity(self):
        """Test that algorithm runs in O(n) time."""
        sizes = [100, 1000, 5000]
        times = []
        
        for size in sizes:
            nums = [i % 3 for i in range(size)]
            
            start_time = time.time()
            self.solution.sortColors(nums)
            end_time = time.time()
            
            times.append(end_time - start_time)
        
        # Verify linear growth (allowing for some variance)
        # Time for 5000 should be less than 100x time for 100
        if times[0] > 0:  # Avoid division by zero
            ratio = times[2] / times[0]
            assert ratio < 100, f"Time complexity appears non-linear: {ratio}"
    
    # Error handling and type validation
    def test_sort_colors_with_list_reference(self):
        """Test that original list reference is maintained."""
        original_nums = [2, 0, 1, 2, 1, 0]
        nums = original_nums
        
        self.solution.sortColors(nums)
        
        assert nums is original_nums
        assert nums == [0, 0, 1, 1, 2, 2]
    
    def test_sort_colors_boundary_values(self):
        """Test with boundary color values (0, 1, 2)."""
        nums = [0, 1, 2]
        self.solution.sortColors(nums)
        assert nums == [0, 1, 2]
        
        nums = [2, 1, 0]
        self.solution.sortColors(nums)
        assert nums == [0, 1, 2]
    
    # Comprehensive integration test
    def test_sort_colors_comprehensive(self):
        """Comprehensive test with various patterns and sizes."""
        test_patterns = [
            # Different sizes
            [],
            [1],
            [0, 1],
            [2, 1, 0],
            [1, 0, 2, 1],
            [2, 0, 2, 1, 1, 0],
            
            # Special patterns
            [0] * 5 + [1] * 5 + [2] * 5,  # Already sorted
            [2] * 5 + [1] * 5 + [0] * 5,  # Reverse sorted
            [0, 2] * 10,  # Alternating 0,2
            [1, 2] * 10,  # Alternating 1,2
            [0, 1] * 10,  # Alternating 0,1
        ]
        
        for pattern in test_patterns:
            nums = pattern.copy()
            expected = sorted(pattern)
            self.solution.sortColors(nums)
            assert nums == expected, f"Failed for pattern: {pattern}"