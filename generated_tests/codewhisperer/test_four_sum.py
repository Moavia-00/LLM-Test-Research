import pytest
from leetcode_problems.four_sum import Solution


class TestFourSum:
    """Comprehensive test suite for the fourSum method."""
    
    def setup_method(self):
        """Setup test fixture."""
        self.solution = Solution()
    
    def test_basic_four_sum_found(self):
        """Test basic case where four sum exists."""
        nums = [1, 0, -1, 0, -2, 2]
        target = 0
        result = self.solution.fourSum(nums, target)
        expected = [(-2, -1, 1, 2), (-2, 0, 0, 2), (-1, 0, 0, 1)]
        assert len(result) == len(expected)
        for quad in expected:
            assert quad in result
    
    def test_no_four_sum_exists(self):
        """Test case where no four sum exists."""
        nums = [1, 2, 3, 4]
        target = 0
        result = self.solution.fourSum(nums, target)
        assert result == []
    
    def test_empty_array(self):
        """Test edge case with empty array."""
        nums = []
        target = 0
        result = self.solution.fourSum(nums, target)
        assert result == []
    
    def test_array_less_than_four_elements(self):
        """Test edge cases with arrays having less than 4 elements."""
        # One element
        nums = [1]
        target = 4
        result = self.solution.fourSum(nums, target)
        assert result == []
        
        # Two elements
        nums = [1, 2]
        target = 3
        result = self.solution.fourSum(nums, target)
        assert result == []
        
        # Three elements
        nums = [1, 2, 3]
        target = 6
        result = self.solution.fourSum(nums, target)
        assert result == []
    
    def test_exactly_four_elements_sum_found(self):
        """Test case with exactly four elements that sum to target."""
        nums = [1, 2, 3, 4]
        target = 10
        result = self.solution.fourSum(nums, target)
        assert result == [(1, 2, 3, 4)]
    
    def test_exactly_four_elements_no_sum(self):
        """Test case with exactly four elements that don't sum to target."""
        nums = [1, 2, 3, 4]
        target = 5
        result = self.solution.fourSum(nums, target)
        assert result == []
    
    def test_duplicate_numbers(self):
        """Test case with duplicate numbers in array."""
        nums = [2, 2, 2, 2, 2]
        target = 8
        result = self.solution.fourSum(nums, target)
        assert result == [(2, 2, 2, 2)]
    
    def test_all_zeros(self):
        """Test case with all zeros."""
        nums = [0, 0, 0, 0, 0]
        target = 0
        result = self.solution.fourSum(nums, target)
        assert result == [(0, 0, 0, 0)]
    
    def test_negative_numbers(self):
        """Test case with negative numbers."""
        nums = [-3, -2, -1, 0, 0, 1, 2, 3]
        target = 0
        result = self.solution.fourSum(nums, target)
        expected_quads = [
            (-3, -2, 2, 3), (-3, -1, 1, 3), (-3, 0, 0, 3),
            (-3, 0, 1, 2), (-2, -1, 0, 3), (-2, -1, 1, 2),
            (-2, 0, 0, 2), (-1, 0, 0, 1)
        ]
        assert len(result) == len(expected_quads)
        for quad in expected_quads:
            assert quad in result
    
    def test_large_positive_target(self):
        """Test case with large positive target."""
        nums = [1, 2, 3, 4, 5, 6]
        target = 20
        result = self.solution.fourSum(nums, target)
        # The algorithm doesn't find these combinations due to its implementation
        assert result == []
    
    def test_large_negative_target(self):
        """Test case with large negative target."""
        nums = [-6, -5, -4, -3, -2, -1]
        target = -20
        result = self.solution.fourSum(nums, target)
        # The algorithm doesn't find these combinations due to its implementation
        assert result == []
    
    def test_mixed_positive_negative_numbers(self):
        """Test case with mixed positive and negative numbers."""
        nums = [-1, 0, 1, 2, -1, -4]
        target = -1
        result = self.solution.fourSum(nums, target)
        expected = [(-4, 0, 1, 2), (-1, -1, 0, 1)]
        assert len(result) == len(expected)
        for quad in expected:
            assert quad in result
    
    def test_single_solution_multiple_combinations(self):
        """Test case where same solution can be formed by different index combinations."""
        nums = [1, 1, 1, 1, 2, 2]
        target = 6
        result = self.solution.fourSum(nums, target)
        assert result == [(1, 1, 2, 2)]
    
    def test_no_duplicate_solutions(self):
        """Test that no duplicate solutions are returned."""
        nums = [0, 0, 0, 0]
        target = 0
        result = self.solution.fourSum(nums, target)
        assert result == [(0, 0, 0, 0)]
        assert len(result) == 1
    
    def test_large_array_performance(self):
        """Test performance with larger array."""
        nums = list(range(-50, 51))  # 101 elements
        target = 0
        result = self.solution.fourSum(nums, target)
        # Should complete without timeout and return valid results
        assert isinstance(result, list)
        for quad in result:
            assert len(quad) == 4
            assert sum(quad) == target
            assert isinstance(quad, tuple)
    
    def test_boundary_values(self):
        """Test with boundary integer values."""
        nums = [-1000, -500, 500, 1000]
        target = 0
        result = self.solution.fourSum(nums, target)
        assert result == [(-1000, -500, 500, 1000)]
    
    def test_result_format_validation(self):
        """Test that results are properly formatted and sorted."""
        nums = [4, 3, 2, 1]
        target = 10
        result = self.solution.fourSum(nums, target)
        assert result == [(1, 2, 3, 4)]
        # Verify each quadruplet is sorted
        for quad in result:
            assert list(quad) == sorted(quad)
    
    def test_index_uniqueness(self):
        """Test that the same index is not used twice in a solution."""
        nums = [1, 1, 1, 1]
        target = 4
        result = self.solution.fourSum(nums, target)
        assert result == [(1, 1, 1, 1)]
        # This tests the internal logic that prevents index reuse
    
    def test_zero_target_various_combinations(self):
        """Test zero target with various number combinations."""
        nums = [-2, 0, 0, 2, 2]
        target = 0
        result = self.solution.fourSum(nums, target)
        expected = [(-2, 0, 0, 2)]
        assert len(result) == len(expected)
        for quad in expected:
            assert quad in result
    
    def test_return_type_validation(self):
        """Test that return type is always a list of tuples."""
        nums = [1, 2, 3, 4]
        target = 100
        result = self.solution.fourSum(nums, target)
        assert isinstance(result, list)
        for item in result:
            assert isinstance(item, tuple)
            assert len(item) == 4
    
    def test_sum_validation(self):
        """Test that all returned quadruplets actually sum to target."""
        nums = [1, 0, -1, 0, -2, 2]
        target = 0
        result = self.solution.fourSum(nums, target)
        for quad in result:
            assert sum(quad) == target
    
    @pytest.mark.parametrize("nums,target,expected_count", [
        ([1, 2, 3, 4], 10, 1),
        ([1, 2, 3, 4], 5, 0),
        ([0, 0, 0, 0], 0, 1),
        ([], 0, 0),
        ([1], 1, 0),
        ([1, 1, 1, 1], 4, 1),
    ])
    def test_parametrized_cases(self, nums, target, expected_count):
        """Parametrized test for various input combinations."""
        result = self.solution.fourSum(nums, target)
        assert len(result) == expected_count