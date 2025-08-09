import pytest
from leetcode_problems.find_first_and_last_position import Solution


class TestSearchRange:
    """Test suite for the searchRange method with comprehensive coverage."""
    
    def setup_method(self):
        """Setup test fixture."""
        self.solution = Solution()
    
    # Basic functionality tests
    def test_empty_array(self):
        """Test empty array returns [-1, -1]."""
        assert self.solution.searchRange([], 5) == [-1, -1]
        assert self.solution.searchRange([], 0) == [-1, -1]
    
    def test_single_element_found(self):
        """Test single element array when target is found."""
        assert self.solution.searchRange([5], 5) == [0, 0]
        assert self.solution.searchRange([1], 1) == [0, 0]
        assert self.solution.searchRange([0], 0) == [0, 0]
    
    def test_single_element_not_found(self):
        """Test single element array when target is not found."""
        assert self.solution.searchRange([5], 3) == [-1, -1]
        assert self.solution.searchRange([1], 2) == [-1, -1]
        assert self.solution.searchRange([0], 1) == [-1, -1]
    
    def test_target_not_in_array(self):
        """Test when target is not in the array."""
        assert self.solution.searchRange([1, 2, 3, 4, 5], 6) == [-1, -1]
        assert self.solution.searchRange([1, 2, 3, 4, 5], 0) == [-1, -1]
        assert self.solution.searchRange([2, 4, 6, 8], 3) == [-1, -1]
        assert self.solution.searchRange([2, 4, 6, 8], 5) == [-1, -1]
    
    def test_single_occurrence(self):
        """Test when target appears exactly once."""
        assert self.solution.searchRange([1, 2, 3, 4, 5], 3) == [2, 2]
        assert self.solution.searchRange([1, 2, 3, 4, 5], 1) == [0, 0]
        assert self.solution.searchRange([1, 2, 3, 4, 5], 5) == [4, 4]
        assert self.solution.searchRange([10, 20, 30], 20) == [1, 1]
    
    def test_multiple_occurrences(self):
        """Test when target appears multiple times."""
        assert self.solution.searchRange([5, 7, 7, 8, 8, 10], 8) == [3, 4]
        assert self.solution.searchRange([5, 7, 7, 8, 8, 10], 7) == [1, 2]
        assert self.solution.searchRange([1, 1, 1, 1, 1], 1) == [0, 4]
        assert self.solution.searchRange([2, 2, 3, 3, 3, 4], 3) == [2, 4]
    
    # Edge cases and boundary conditions
    def test_target_at_boundaries(self):
        """Test when target is at array boundaries."""
        assert self.solution.searchRange([1, 2, 3, 4, 5], 1) == [0, 0]  # First element
        assert self.solution.searchRange([1, 2, 3, 4, 5], 5) == [4, 4]  # Last element
        assert self.solution.searchRange([1, 1, 2, 3, 4], 1) == [0, 1]  # Multiple at start
        assert self.solution.searchRange([1, 2, 3, 4, 4], 4) == [3, 4]  # Multiple at end
    
    def test_all_elements_same(self):
        """Test when all elements are the same."""
        assert self.solution.searchRange([3, 3, 3, 3], 3) == [0, 3]
        assert self.solution.searchRange([1, 1, 1], 1) == [0, 2]
        assert self.solution.searchRange([5, 5], 5) == [0, 1]
        assert self.solution.searchRange([7, 7, 7, 7, 7], 7) == [0, 4]
    
    def test_two_element_arrays(self):
        """Test two-element arrays."""
        assert self.solution.searchRange([1, 2], 1) == [0, 0]
        assert self.solution.searchRange([1, 2], 2) == [1, 1]
        assert self.solution.searchRange([1, 1], 1) == [0, 1]
        assert self.solution.searchRange([1, 2], 3) == [-1, -1]
    
    def test_large_ranges(self):
        """Test large ranges of duplicate elements."""
        nums = [1, 2, 2, 2, 2, 2, 2, 3, 4]
        assert self.solution.searchRange(nums, 2) == [1, 6]
        
        nums = [0, 0, 0, 1, 1, 1, 1, 2]
        assert self.solution.searchRange(nums, 1) == [3, 6]
        assert self.solution.searchRange(nums, 0) == [0, 2]
    
    def test_negative_numbers(self):
        """Test with negative numbers."""
        assert self.solution.searchRange([-3, -2, -1, 0, 1], -2) == [1, 1]
        assert self.solution.searchRange([-5, -3, -3, -1, 0], -3) == [1, 2]
        assert self.solution.searchRange([-10, -5, -5, -5, 0], -5) == [1, 3]
    
    def test_mixed_positive_negative(self):
        """Test with mixed positive and negative numbers."""
        assert self.solution.searchRange([-2, -1, 0, 1, 2], 0) == [2, 2]
        assert self.solution.searchRange([-3, -1, -1, 1, 3], -1) == [1, 2]
        assert self.solution.searchRange([-5, -2, 0, 2, 5], 2) == [3, 3]
    
    # Performance and stress tests
    def test_large_array_single_target(self):
        """Test performance with large array and single target."""
        nums = list(range(1000)) + [500] + list(range(1000, 2000))
        result = self.solution.searchRange(nums, 500)
        assert result == [500, 1000]  # Original 500 at index 500, duplicate at 1000
    
    def test_large_array_multiple_targets(self):
        """Test performance with large array and multiple targets."""
        nums = [1] * 500 + [2] * 500 + [3] * 500
        assert self.solution.searchRange(nums, 2) == [500, 999]
        assert self.solution.searchRange(nums, 1) == [0, 499]
        assert self.solution.searchRange(nums, 3) == [1000, 1499]
    
    def test_worst_case_binary_search(self):
        """Test worst-case scenario for binary search."""
        nums = list(range(1000))
        # Target at various positions to test binary search efficiency
        assert self.solution.searchRange(nums, 0) == [0, 0]
        assert self.solution.searchRange(nums, 999) == [999, 999]
        assert self.solution.searchRange(nums, 500) == [500, 500]
    
    # Algorithm-specific tests
    def test_first_position_search_logic(self):
        """Test first position search logic specifically."""
        # Test cases that exercise the first position binary search
        assert self.solution.searchRange([1, 2, 2, 2, 3], 2) == [1, 3]
        assert self.solution.searchRange([2, 2, 2, 2, 2], 2) == [0, 4]
        assert self.solution.searchRange([1, 2, 3, 3, 3], 3) == [2, 4]
    
    def test_last_position_search_logic(self):
        """Test last position search logic specifically."""
        # Test cases that exercise the last position binary search
        assert self.solution.searchRange([1, 1, 1, 2, 3], 1) == [0, 2]
        assert self.solution.searchRange([1, 2, 3, 3, 3], 3) == [2, 4]
        assert self.solution.searchRange([3, 3, 3, 3, 4], 3) == [0, 3]
    
    def test_binary_search_boundaries(self):
        """Test binary search boundary conditions."""
        # Test mid calculation and boundary updates
        assert self.solution.searchRange([1, 3, 3, 3, 5], 3) == [1, 3]
        assert self.solution.searchRange([1, 2, 4, 4, 4, 4, 5], 4) == [2, 5]
    
    def test_early_termination_logic(self):
        """Test early termination when target not found."""
        # These should terminate early in first search
        assert self.solution.searchRange([1, 2, 3, 4, 5], 0) == [-1, -1]
        assert self.solution.searchRange([1, 2, 3, 4, 5], 6) == [-1, -1]
        assert self.solution.searchRange([2, 4, 6, 8], 3) == [-1, -1]
    
    # Specific edge cases for binary search
    def test_off_by_one_scenarios(self):
        """Test scenarios that might cause off-by-one errors."""
        assert self.solution.searchRange([1, 2], 1) == [0, 0]
        assert self.solution.searchRange([1, 2], 2) == [1, 1]
        assert self.solution.searchRange([1, 1], 1) == [0, 1]
        assert self.solution.searchRange([2, 2], 2) == [0, 1]
    
    def test_mid_calculation_edge_cases(self):
        """Test edge cases in mid calculation."""
        # Test arrays where mid calculation is critical
        nums = [1, 2, 2, 2, 2, 2, 3]
        assert self.solution.searchRange(nums, 2) == [1, 5]
        
        nums = [1, 1, 1, 1, 2, 3, 4]
        assert self.solution.searchRange(nums, 1) == [0, 3]
    
    def test_left_right_pointer_logic(self):
        """Test left and right pointer movement logic."""
        # Test cases that exercise pointer movement in both searches
        assert self.solution.searchRange([5, 7, 7, 8, 8, 10], 7) == [1, 2]
        assert self.solution.searchRange([5, 7, 7, 8, 8, 10], 8) == [3, 4]
        assert self.solution.searchRange([5, 7, 7, 8, 8, 10], 5) == [0, 0]
        assert self.solution.searchRange([5, 7, 7, 8, 8, 10], 10) == [5, 5]
    
    # Comprehensive test cases
    def test_leetcode_examples(self):
        """Test known LeetCode examples."""
        assert self.solution.searchRange([5, 7, 7, 8, 8, 10], 8) == [3, 4]
        assert self.solution.searchRange([5, 7, 7, 8, 8, 10], 6) == [-1, -1]
        assert self.solution.searchRange([], 0) == [-1, -1]
    
    def test_zero_values(self):
        """Test with zero values."""
        assert self.solution.searchRange([0, 0, 0], 0) == [0, 2]
        assert self.solution.searchRange([-1, 0, 0, 1], 0) == [1, 2]
        assert self.solution.searchRange([0, 1, 2, 3], 0) == [0, 0]
    
    def test_duplicate_patterns(self):
        """Test various duplicate patterns."""
        # Alternating duplicates
        assert self.solution.searchRange([1, 1, 2, 2, 3, 3], 2) == [2, 3]
        
        # Clustered duplicates
        assert self.solution.searchRange([1, 2, 2, 2, 3, 4, 4], 2) == [1, 3]
        assert self.solution.searchRange([1, 2, 2, 2, 3, 4, 4], 4) == [5, 6]
        
        # Mixed patterns
        assert self.solution.searchRange([1, 1, 1, 2, 3, 3, 4], 1) == [0, 2]
        assert self.solution.searchRange([1, 1, 1, 2, 3, 3, 4], 3) == [4, 5]
    
    def test_comprehensive_edge_matrix(self):
        """Comprehensive test matrix for edge cases."""
        test_cases = [
            ([], 1, [-1, -1]),
            ([1], 1, [0, 0]),
            ([1], 2, [-1, -1]),
            ([1, 2], 1, [0, 0]),
            ([1, 2], 2, [1, 1]),
            ([1, 1], 1, [0, 1]),
            ([1, 2, 3], 2, [1, 1]),
            ([1, 1, 1], 1, [0, 2]),
            ([1, 2, 2], 2, [1, 2]),
            ([2, 2, 3], 2, [0, 1]),
        ]
        
        for nums, target, expected in test_cases:
            result = self.solution.searchRange(nums, target)
            assert result == expected, f"Failed for nums={nums}, target={target}: expected {expected}, got {result}"


# Performance benchmark tests
class TestPerformance:
    """Performance tests for the searchRange algorithm."""
    
    def setup_method(self):
        self.solution = Solution()
    
    @pytest.mark.performance
    def test_large_array_performance(self):
        """Test performance with large arrays."""
        import time
        
        # Create large array with duplicates
        nums = [1] * 10000 + [2] * 10000 + [3] * 10000
        
        start_time = time.time()
        result = self.solution.searchRange(nums, 2)
        end_time = time.time()
        
        # Should complete quickly with O(log n) complexity
        assert end_time - start_time < 0.1
        assert result == [10000, 19999]
    
    @pytest.mark.performance
    def test_worst_case_binary_search_performance(self):
        """Test worst-case binary search performance."""
        import time
        
        # Large sorted array
        nums = list(range(100000))
        
        start_time = time.time()
        # Test various positions
        results = [
            self.solution.searchRange(nums, 0),
            self.solution.searchRange(nums, 50000),
            self.solution.searchRange(nums, 99999),
            self.solution.searchRange(nums, -1),  # Not found
        ]
        end_time = time.time()
        
        assert end_time - start_time < 0.1
        assert results == [[0, 0], [50000, 50000], [99999, 99999], [-1, -1]]
    
    @pytest.mark.performance
    def test_all_duplicates_performance(self):
        """Test performance when all elements are duplicates."""
        import time
        
        # Array with all same elements
        nums = [42] * 50000
        
        start_time = time.time()
        result = self.solution.searchRange(nums, 42)
        end_time = time.time()
        
        assert end_time - start_time < 0.1
        assert result == [0, 49999]


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v", "--tb=short"])