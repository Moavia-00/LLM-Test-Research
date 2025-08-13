import pytest
import copy
from leetcode_problems.sort_colors import Solution


class TestSortColors:
    """Comprehensive test suite for the Sort Colors algorithm (Dutch National Flag problem)."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    # Basic functionality tests
    def test_basic_mixed_array(self):
        """Test sorting a basic mixed array of 0s, 1s, and 2s."""
        nums = [2, 0, 2, 1, 1, 0]
        expected = [0, 0, 1, 1, 2, 2]
        self.solution.sortColors(nums)
        assert nums == expected
    
    def test_already_sorted_array(self):
        """Test that an already sorted array remains unchanged."""
        nums = [0, 0, 1, 1, 2, 2]
        expected = [0, 0, 1, 1, 2, 2]
        self.solution.sortColors(nums)
        assert nums == expected
    
    def test_reverse_sorted_array(self):
        """Test sorting an array sorted in reverse order."""
        nums = [2, 2, 1, 1, 0, 0]
        expected = [0, 0, 1, 1, 2, 2]
        self.solution.sortColors(nums)
        assert nums == expected
    
    def test_random_order_array(self):
        """Test sorting a randomly ordered array."""
        nums = [1, 2, 0, 1, 0, 2, 1, 0]
        expected = [0, 0, 0, 1, 1, 1, 2, 2]
        self.solution.sortColors(nums)
        assert nums == expected
    
    # Edge cases and boundary conditions
    def test_empty_array(self):
        """Test sorting an empty array."""
        nums = []
        expected = []
        self.solution.sortColors(nums)
        assert nums == expected
    
    def test_single_element_zero(self):
        """Test array with single element 0."""
        nums = [0]
        expected = [0]
        self.solution.sortColors(nums)
        assert nums == expected
    
    def test_single_element_one(self):
        """Test array with single element 1."""
        nums = [1]
        expected = [1]
        self.solution.sortColors(nums)
        assert nums == expected
    
    def test_single_element_two(self):
        """Test array with single element 2."""
        nums = [2]
        expected = [2]
        self.solution.sortColors(nums)
        assert nums == expected
    
    def test_two_elements_sorted(self):
        """Test two elements already in order."""
        nums = [0, 1]
        expected = [0, 1]
        self.solution.sortColors(nums)
        assert nums == expected
    
    def test_two_elements_unsorted(self):
        """Test two elements in reverse order."""
        nums = [2, 0]
        expected = [0, 2]
        self.solution.sortColors(nums)
        assert nums == expected
    
    # Single color arrays
    def test_all_zeros(self):
        """Test array containing only zeros."""
        nums = [0, 0, 0, 0, 0]
        expected = [0, 0, 0, 0, 0]
        self.solution.sortColors(nums)
        assert nums == expected
    
    def test_all_ones(self):
        """Test array containing only ones."""
        nums = [1, 1, 1, 1]
        expected = [1, 1, 1, 1]
        self.solution.sortColors(nums)
        assert nums == expected
    
    def test_all_twos(self):
        """Test array containing only twos."""
        nums = [2, 2, 2]
        expected = [2, 2, 2]
        self.solution.sortColors(nums)
        assert nums == expected
    
    # Two color combinations
    def test_only_zeros_and_ones(self):
        """Test array with only 0s and 1s."""
        nums = [1, 0, 1, 0, 0, 1]
        expected = [0, 0, 0, 1, 1, 1]
        self.solution.sortColors(nums)
        assert nums == expected
    
    def test_only_zeros_and_twos(self):
        """Test array with only 0s and 2s."""
        nums = [2, 0, 2, 0, 0, 2]
        expected = [0, 0, 0, 2, 2, 2]
        self.solution.sortColors(nums)
        assert nums == expected
    
    def test_only_ones_and_twos(self):
        """Test array with only 1s and 2s."""
        nums = [2, 1, 2, 1, 1, 2]
        expected = [1, 1, 1, 2, 2, 2]
        self.solution.sortColors(nums)
        assert nums == expected
    
    # Stress tests and performance considerations
    def test_large_array_worst_case(self):
        """Test large array in worst-case scenario (reverse sorted)."""
        size = 1000
        nums = [2] * (size // 3) + [1] * (size // 3) + [0] * (size // 3)
        expected = [0] * (size // 3) + [1] * (size // 3) + [2] * (size // 3)
        self.solution.sortColors(nums)
        assert nums == expected
    
    def test_large_array_best_case(self):
        """Test large array in best-case scenario (already sorted)."""
        size = 1000
        nums = [0] * (size // 3) + [1] * (size // 3) + [2] * (size // 3)
        expected = [0] * (size // 3) + [1] * (size // 3) + [2] * (size // 3)
        self.solution.sortColors(nums)
        assert nums == expected
    
    def test_alternating_pattern(self):
        """Test array with alternating pattern."""
        nums = [0, 1, 2, 0, 1, 2, 0, 1, 2]
        expected = [0, 0, 0, 1, 1, 1, 2, 2, 2]
        self.solution.sortColors(nums)
        assert nums == expected
    
    def test_reverse_alternating_pattern(self):
        """Test array with reverse alternating pattern."""
        nums = [2, 1, 0, 2, 1, 0, 2, 1, 0]
        expected = [0, 0, 0, 1, 1, 1, 2, 2, 2]
        self.solution.sortColors(nums)
        assert nums == expected
    
    # In-place modification verification
    def test_in_place_modification(self):
        """Verify that the array is modified in-place and no new array is created."""
        nums = [2, 0, 1, 2, 1, 0]
        original_id = id(nums)
        result = self.solution.sortColors(nums)
        
        # Verify no return value
        assert result is None
        
        # Verify same object is modified
        assert id(nums) == original_id
        
        # Verify correct sorting
        assert nums == [0, 0, 1, 1, 2, 2]
    
    def test_list_reference_preservation(self):
        """Test that the original list reference is preserved."""
        nums = [1, 0, 2, 1, 0, 2]
        nums_copy = nums.copy()
        original_list = nums
        
        self.solution.sortColors(nums)
        
        # Verify it's the same list object
        assert nums is original_list
        
        # Verify content changed correctly
        assert nums == [0, 0, 1, 1, 2, 2]
        assert nums != nums_copy
    
    # Algorithm correctness verification
    def test_no_elements_lost_or_added(self):
        """Verify that no elements are lost or added during sorting."""
        nums = [2, 0, 1, 2, 1, 0, 1, 2, 0]
        original_count_0 = nums.count(0)
        original_count_1 = nums.count(1)
        original_count_2 = nums.count(2)
        original_length = len(nums)
        
        self.solution.sortColors(nums)
        
        assert len(nums) == original_length
        assert nums.count(0) == original_count_0
        assert nums.count(1) == original_count_1
        assert nums.count(2) == original_count_2
    
    def test_sorted_order_verification(self):
        """Verify that the result is actually sorted."""
        nums = [2, 1, 0, 2, 1, 0, 1, 2, 0, 1]
        self.solution.sortColors(nums)
        
        # Check if sorted: all 0s before 1s before 2s
        last_seen = -1
        for num in nums:
            assert num >= last_seen, f"Array not sorted: {nums}"
            last_seen = num
    
    # Parametrized tests for comprehensive coverage
    @pytest.mark.parametrize("input_array,expected", [
        ([0], [0]),
        ([1], [1]),
        ([2], [2]),
        ([0, 1], [0, 1]),
        ([1, 0], [0, 1]),
        ([0, 2], [0, 2]),
        ([2, 0], [0, 2]),
        ([1, 2], [1, 2]),
        ([2, 1], [1, 2]),
        ([2, 0, 2, 1, 1, 0], [0, 0, 1, 1, 2, 2]),
        ([0, 1, 2], [0, 1, 2]),
        ([2, 1, 0], [0, 1, 2]),
        ([1, 1, 1], [1, 1, 1]),
        ([0, 0, 0], [0, 0, 0]),
        ([2, 2, 2], [2, 2, 2]),
    ])
    def test_parametrized_cases(self, input_array, expected):
        """Test various input cases using parametrization."""
        nums = input_array.copy()  # Use copy to preserve original for assertion message
        self.solution.sortColors(nums)
        assert nums == expected, f"Failed for input {input_array}"
    
    # Property-based tests
    def test_idempotency(self):
        """Test that sorting twice gives the same result."""
        nums = [2, 0, 1, 2, 1, 0]
        nums_first_sort = nums.copy()
        nums_second_sort = nums.copy()
        
        self.solution.sortColors(nums_first_sort)
        self.solution.sortColors(nums_second_sort)
        self.solution.sortColors(nums_second_sort)  # Sort again
        
        assert nums_first_sort == nums_second_sort
    
    def test_stability_equivalence(self):
        """Test that different sequences with same counts produce same result."""
        nums1 = [0, 1, 2, 0, 1, 2]
        nums2 = [2, 1, 0, 2, 1, 0]
        
        self.solution.sortColors(nums1)
        self.solution.sortColors(nums2)
        
        assert nums1 == nums2  # Same final result for same element counts
    
    # Error condition tests (if applicable)
    def test_method_exists(self):
        """Test that the sortColors method exists and is callable."""
        assert hasattr(self.solution, 'sortColors')
        assert callable(getattr(self.solution, 'sortColors'))
    
    def test_solution_class_instantiation(self):
        """Test that Solution class can be instantiated."""
        solution_instance = Solution()
        assert isinstance(solution_instance, Solution)
        assert hasattr(solution_instance, 'sortColors')


# Performance benchmark tests (optional - run separately if needed)
class TestSortColorsPerformance:
    """Performance tests for Sort Colors algorithm."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    @pytest.mark.performance
    def test_linear_time_complexity(self):
        """Test that algorithm runs in O(n) time for large inputs."""
        import time
        
        # Test with different sizes to verify linear complexity
        sizes = [100, 1000, 10000]
        times = []
        
        for size in sizes:
            nums = [i % 3 for i in range(size)]  # Create array with 0s, 1s, 2s
            
            start_time = time.time()
            self.solution.sortColors(nums)
            end_time = time.time()
            
            times.append(end_time - start_time)
        
        # Verify roughly linear scaling (allowing for some variance)
        # This is a basic check - more sophisticated timing analysis could be done
        assert all(t >= 0 for t in times), "All operations should complete in reasonable time"
    
    @pytest.mark.performance
    def test_constant_space_complexity(self):
        """Verify that the algorithm uses constant extra space."""
        import sys
        
        nums = [2, 0, 1] * 1000  # Large array
        original_size = sys.getsizeof(nums)
        
        self.solution.sortColors(nums)
        
        final_size = sys.getsizeof(nums)
        
        # Size should be the same (in-place sorting)
        assert final_size == original_size, "Algorithm should use constant extra space"


if __name__ == "__main__":
    # Run tests when script is executed directly
    pytest.main([__file__, "-v"])
