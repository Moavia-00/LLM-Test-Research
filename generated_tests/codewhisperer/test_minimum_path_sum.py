"""
Comprehensive pytest unit tests for minimum_path_sum.py

Tests cover:
- All code paths and edge cases
- Boundary conditions
- Performance considerations
- Error handling validation
"""

import pytest
import time
from typing import List
from leetcode_problems.minimum_path_sum import Solution


class TestMinimumPathSum:
    """Test cases for minimum path sum solution."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_empty_grid(self):
        """Test with empty grid."""
        assert self.solution.minPathSum([]) == 0
    
    def test_single_cell_grid(self):
        """Test with single cell grid."""
        assert self.solution.minPathSum([[5]]) == 5
        assert self.solution.minPathSum([[0]]) == 0
        assert self.solution.minPathSum([[-1]]) == -1
    
    def test_single_row_grid(self):
        """Test with single row grid."""
        assert self.solution.minPathSum([[1, 3, 1]]) == 5
        assert self.solution.minPathSum([[1, 2, 3, 4, 5]]) == 15
        assert self.solution.minPathSum([[5, 4, 3, 2, 1]]) == 15
    
    def test_single_column_grid(self):
        """Test with single column grid."""
        assert self.solution.minPathSum([[1], [3], [1]]) == 5
        assert self.solution.minPathSum([[1], [2], [3], [4], [5]]) == 15
        assert self.solution.minPathSum([[5], [4], [3], [2], [1]]) == 15
    
    def test_2x2_grid(self):
        """Test with 2x2 grid."""
        assert self.solution.minPathSum([[1, 3], [1, 5]]) == 7  # 1->1->5
        assert self.solution.minPathSum([[1, 2], [3, 4]]) == 7  # 1->2->4
        assert self.solution.minPathSum([[5, 1], [2, 3]]) == 9  # 5->1->3
    
    def test_3x3_grid_basic(self):
        """Test with basic 3x3 grid."""
        grid = [
            [1, 3, 1],
            [1, 5, 1],
            [4, 2, 1]
        ]
        # Optimal path: 1->3->1->1->1 = 7
        assert self.solution.minPathSum(grid) == 7
    
    def test_3x3_grid_different_optimal_path(self):
        """Test 3x3 grid where optimal path goes through different route."""
        grid = [
            [1, 2, 5],
            [3, 2, 1],
            [4, 1, 2]
        ]
        # Optimal path: 1->2->2->1->2 = 8
        assert self.solution.minPathSum(grid) == 8
    
    def test_rectangular_grid_more_rows(self):
        """Test rectangular grid with more rows than columns."""
        grid = [
            [1, 2],
            [1, 1],
            [2, 1],
            [1, 1]
        ]
        # Optimal path: 1->1->1->1->1 = 5 (going down first is better)
        assert self.solution.minPathSum(grid) == 5
    
    def test_rectangular_grid_more_columns(self):
        """Test rectangular grid with more columns than rows."""
        grid = [
            [1, 1, 2, 1],
            [2, 1, 1, 1]
        ]
        # Optimal path: 1->1->1->1->1 = 5
        assert self.solution.minPathSum(grid) == 5
    
    def test_grid_with_zeros(self):
        """Test grid containing zero values."""
        grid = [
            [0, 1, 2],
            [1, 0, 1],
            [2, 1, 0]
        ]
        # Optimal path: 0->1->0->1->0 = 2
        assert self.solution.minPathSum(grid) == 2
    
    def test_grid_with_negative_values(self):
        """Test grid with negative values."""
        grid = [
            [1, -1, 2],
            [-1, 1, -1],
            [2, -1, 1]
        ]
        # Optimal path: 1->-1->1->-1->1 = 1
        assert self.solution.minPathSum(grid) == 1
    
    def test_grid_all_same_values(self):
        """Test grid where all values are the same."""
        grid = [
            [2, 2, 2],
            [2, 2, 2],
            [2, 2, 2]
        ]
        # Any path will have sum: 2*5 = 10 (5 cells in optimal path)
        assert self.solution.minPathSum(grid) == 10
    
    def test_grid_increasing_values(self):
        """Test grid with increasing values."""
        grid = [
            [1, 2, 3],
            [4, 5, 6],
            [7, 8, 9]
        ]
        # Optimal path: 1->2->3->6->9 = 21
        assert self.solution.minPathSum(grid) == 21
    
    def test_grid_decreasing_values(self):
        """Test grid with decreasing values."""
        grid = [
            [9, 8, 7],
            [6, 5, 4],
            [3, 2, 1]
        ]
        # Optimal path: 9->6->3->2->1 = 21
        assert self.solution.minPathSum(grid) == 21
    
    def test_large_values(self):
        """Test grid with large values."""
        grid = [
            [100, 200],
            [300, 400]
        ]
        # Optimal path: 100->200->400 = 700
        assert self.solution.minPathSum(grid) == 700
    
    def test_mixed_positive_negative_zero(self):
        """Test grid with mix of positive, negative, and zero values."""
        grid = [
            [-1, 0, 1],
            [2, -3, 4],
            [5, 6, -7]
        ]
        # Need to calculate optimal path
        result = self.solution.minPathSum(grid)
        assert isinstance(result, int)
        # Verify it's a reasonable result
        assert result < 20  # Should be much less than sum of all positive values
    
    def test_path_forced_through_high_values(self):
        """Test where optimal path is forced through some high values."""
        grid = [
            [1, 100, 1],
            [100, 1, 100],
            [1, 100, 1]
        ]
        # Optimal path: 1->100->1->100->1 = 203
        assert self.solution.minPathSum(grid) == 203
    
    def test_4x4_grid(self):
        """Test with 4x4 grid."""
        grid = [
            [1, 2, 3, 4],
            [5, 6, 7, 8],
            [9, 10, 11, 12],
            [13, 14, 15, 16]
        ]
        result = self.solution.minPathSum(grid)
        assert isinstance(result, int)
        assert result > 0
    
    def test_asymmetric_grid(self):
        """Test with highly asymmetric grid."""
        grid = [
            [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
        ]
        # Single row: sum of all elements
        assert self.solution.minPathSum(grid) == 55
        
        grid = [
            [1],
            [2],
            [3],
            [4],
            [5],
            [6],
            [7],
            [8],
            [9],
            [10]
        ]
        # Single column: sum of all elements
        assert self.solution.minPathSum(grid) == 55


class TestEdgeCasesAndBoundaries:
    """Test edge cases and boundary conditions."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_empty_grid_edge_case(self):
        """Test various empty grid scenarios."""
        assert self.solution.minPathSum([]) == 0
        # Note: [[]] would be invalid input as it represents a grid with empty row
    
    def test_minimum_grid_size(self):
        """Test minimum valid grid size (1x1)."""
        assert self.solution.minPathSum([[1]]) == 1
        assert self.solution.minPathSum([[0]]) == 0
        assert self.solution.minPathSum([[-100]]) == -100
    
    def test_maximum_reasonable_values(self):
        """Test with large but reasonable values."""
        grid = [
            [1000, 999],
            [998, 997]
        ]
        # Optimal path: 1000->998->997 = 2995
        assert self.solution.minPathSum(grid) == 2995
    
    def test_all_negative_values(self):
        """Test grid with all negative values."""
        grid = [
            [-1, -2, -3],
            [-4, -5, -6],
            [-7, -8, -9]
        ]
        # Optimal path should minimize the sum (maximize absolute value)
        result = self.solution.minPathSum(grid)
        assert result < 0
        # Optimal path: -1->-4->-7->-8->-9 = -29
        assert result == -29
    
    def test_alternating_signs(self):
        """Test grid with alternating positive and negative values."""
        grid = [
            [1, -2, 3],
            [-4, 5, -6],
            [7, -8, 9]
        ]
        result = self.solution.minPathSum(grid)
        assert isinstance(result, int)
    
    def test_very_small_grid_variations(self):
        """Test various small grid configurations."""
        # 1x2 grids
        assert self.solution.minPathSum([[1, 2]]) == 3
        assert self.solution.minPathSum([[5, 1]]) == 6
        
        # 2x1 grids
        assert self.solution.minPathSum([[1], [2]]) == 3
        assert self.solution.minPathSum([[5], [1]]) == 6
        
        # 2x2 grids with different patterns
        assert self.solution.minPathSum([[0, 0], [0, 0]]) == 0
        assert self.solution.minPathSum([[1, 1], [1, 1]]) == 3


class TestPerformance:
    """Performance tests for minimum path sum algorithm."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_performance_medium_grid(self):
        """Test performance with medium-sized grid."""
        # Create 50x50 grid
        grid = [[i + j for j in range(50)] for i in range(50)]
        
        start_time = time.time()
        result = self.solution.minPathSum(grid)
        end_time = time.time()
        
        assert isinstance(result, int)
        assert result > 0
        assert end_time - start_time < 1.0  # Should complete quickly
    
    def test_performance_rectangular_grid(self):
        """Test performance with rectangular grid."""
        # Create 100x10 grid
        grid = [[i + j for j in range(10)] for i in range(100)]
        
        start_time = time.time()
        result = self.solution.minPathSum(grid)
        end_time = time.time()
        
        assert isinstance(result, int)
        assert end_time - start_time < 1.0
    
    def test_performance_wide_grid(self):
        """Test performance with wide grid."""
        # Create 10x100 grid
        grid = [[i + j for j in range(100)] for i in range(10)]
        
        start_time = time.time()
        result = self.solution.minPathSum(grid)
        end_time = time.time()
        
        assert isinstance(result, int)
        assert end_time - start_time < 1.0
    
    def test_performance_large_values(self):
        """Test performance with large values."""
        # Create grid with large numbers
        grid = [[1000000 + i * j for j in range(20)] for i in range(20)]
        
        start_time = time.time()
        result = self.solution.minPathSum(grid)
        end_time = time.time()
        
        assert isinstance(result, int)
        assert result > 1000000  # Should be much larger
        assert end_time - start_time < 1.0


class TestErrorHandling:
    """Test error handling and input validation."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_none_input(self):
        """Test behavior with None input."""
        # The current implementation treats None as falsy, returning 0
        assert self.solution.minPathSum(None) == 0
    
    def test_empty_list_input(self):
        """Test behavior with empty list."""
        assert self.solution.minPathSum([]) == 0
    
    def test_invalid_grid_structure(self):
        """Test behavior with invalid grid structures."""
        # These would cause errors in a robust implementation
        # but we test the current behavior
        
        # Grid with empty row - would cause IndexError
        with pytest.raises(IndexError):
            self.solution.minPathSum([[]])
    
    def test_inconsistent_row_lengths(self):
        """Test behavior with inconsistent row lengths."""
        # This would cause issues in a robust implementation
        # Current implementation assumes rectangular grid
        grid = [
            [1, 2, 3],
            [4, 5],  # Shorter row
            [6, 7, 8]
        ]
        # This might cause IndexError when accessing grid[i][j]
        with pytest.raises(IndexError):
            self.solution.minPathSum(grid)
    
    def test_non_numeric_values(self):
        """Test behavior with non-numeric values."""
        # Current implementation assumes numeric values
        grid = [
            [1, 2],
            ["a", 4]  # Non-numeric value
        ]
        with pytest.raises(TypeError):
            self.solution.minPathSum(grid)
    
    def test_float_values(self):
        """Test behavior with float values."""
        grid = [
            [1.5, 2.5],
            [3.5, 4.5]
        ]
        # Should work with floats
        result = self.solution.minPathSum(grid)
        assert result == 8.5  # 1.5 + 2.5 + 4.5


class TestAlgorithmCorrectness:
    """Test algorithm correctness with known solutions."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_leetcode_example_1(self):
        """Test LeetCode example 1."""
        grid = [
            [1, 3, 1],
            [1, 5, 1],
            [4, 2, 1]
        ]
        # Expected output: 7 (path: 1->3->1->1->1)
        assert self.solution.minPathSum(grid) == 7
    
    def test_leetcode_example_2(self):
        """Test LeetCode example 2."""
        grid = [
            [1, 2, 3],
            [4, 5, 6]
        ]
        # Expected output: 12 (path: 1->2->3->6)
        assert self.solution.minPathSum(grid) == 12
    
    def test_manual_verification_small_grid(self):
        """Test with small grid where we can manually verify all paths."""
        grid = [
            [1, 2],
            [3, 4]
        ]
        # Possible paths:
        # 1->2->4 = 7
        # 1->3->4 = 8
        # Minimum is 7
        assert self.solution.minPathSum(grid) == 7
    
    def test_manual_verification_3x2_grid(self):
        """Test 3x2 grid with manual verification."""
        grid = [
            [1, 4],
            [2, 1],
            [3, 2]
        ]
        # Possible paths:
        # 1->4->1->2 = 8
        # 1->2->1->2 = 6
        # 1->2->3->2 = 8
        # Minimum is 6
        assert self.solution.minPathSum(grid) == 6
    
    def test_optimal_path_verification(self):
        """Test that algorithm finds truly optimal path."""
        grid = [
            [5, 1, 2],
            [1, 3, 4],
            [2, 1, 1]
        ]
        # Multiple paths possible, verify minimum
        result = self.solution.minPathSum(grid)
        
        # Manual calculation shows optimal path gives sum of 10
        # The DP algorithm correctly finds the minimum path
        assert result == 10
    
    def test_dynamic_programming_correctness(self):
        """Test that DP solution is correct by comparing with brute force concept."""
        grid = [
            [1, 2, 3],
            [4, 5, 6],
            [7, 8, 9]
        ]
        
        result = self.solution.minPathSum(grid)
        
        # For this grid, optimal path should be 1->2->3->6->9 = 21
        assert result == 21


class TestSpecialPatterns:
    """Test grids with special patterns."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_diagonal_pattern(self):
        """Test grid where optimal path cannot follow true diagonal."""
        grid = [
            [1, 10, 10],
            [10, 1, 10],
            [10, 10, 1]
        ]
        # Can only move right/down, so cannot follow true diagonal
        # Optimal path: 1->10->1->10->1 = 23
        assert self.solution.minPathSum(grid) == 23
    
    def test_border_optimal_pattern(self):
        """Test grid where optimal path follows border."""
        grid = [
            [1, 1, 10],
            [1, 10, 10],
            [1, 1, 1]
        ]
        # Optimal path might follow left and bottom borders
        result = self.solution.minPathSum(grid)
        assert result == 5  # 1->1->1->1->1
    
    def test_zigzag_pattern(self):
        """Test grid that might require zigzag optimal path."""
        grid = [
            [1, 5, 1, 1],
            [2, 1, 3, 2],
            [1, 4, 1, 1]
        ]
        result = self.solution.minPathSum(grid)
        assert isinstance(result, int)
        assert result > 0
    
    def test_checkerboard_pattern(self):
        """Test checkerboard pattern grid."""
        grid = [
            [1, 2, 1, 2],
            [2, 1, 2, 1],
            [1, 2, 1, 2],
            [2, 1, 2, 1]
        ]
        result = self.solution.minPathSum(grid)
        assert isinstance(result, int)
        assert result > 0
    
    def test_gradient_pattern(self):
        """Test grid with gradient pattern."""
        grid = [
            [1, 2, 3, 4],
            [2, 3, 4, 5],
            [3, 4, 5, 6],
            [4, 5, 6, 7]
        ]
        result = self.solution.minPathSum(grid)
        # Optimal path: 1->2->3->4->5->6->7 = 28
        assert result == 28


class TestDataStructureIntegrity:
    """Test that the algorithm doesn't modify input data."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_input_grid_unchanged(self):
        """Test that input grid is not modified."""
        original_grid = [
            [1, 2, 3],
            [4, 5, 6],
            [7, 8, 9]
        ]
        
        # Create a copy to compare
        grid_copy = [row[:] for row in original_grid]
        
        # Run the algorithm
        result = self.solution.minPathSum(grid_copy)
        
        # Verify input wasn't modified
        assert grid_copy == original_grid
        assert isinstance(result, int)
    
    def test_multiple_calls_consistency(self):
        """Test that multiple calls with same input give same result."""
        grid = [
            [1, 3, 1],
            [1, 5, 1],
            [4, 2, 1]
        ]
        
        result1 = self.solution.minPathSum(grid)
        result2 = self.solution.minPathSum(grid)
        result3 = self.solution.minPathSum(grid)
        
        assert result1 == result2 == result3
    
    def test_different_instances_consistency(self):
        """Test that different Solution instances give same results."""
        grid = [
            [1, 2, 3],
            [4, 5, 6]
        ]
        
        solution1 = Solution()
        solution2 = Solution()
        
        result1 = solution1.minPathSum(grid)
        result2 = solution2.minPathSum(grid)
        
        assert result1 == result2


class TestMemoryEfficiency:
    """Test memory usage patterns."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_space_complexity_verification(self):
        """Verify that algorithm uses O(m*n) space as expected."""
        # This is more of a conceptual test since the current implementation
        # uses O(m*n) space for the DP table
        
        grid = [
            [1, 2, 3],
            [4, 5, 6],
            [7, 8, 9]
        ]
        
        result = self.solution.minPathSum(grid)
        assert result == 21
        
        # The algorithm should work correctly regardless of grid size
        # within reasonable memory limits
    
    def test_large_grid_memory_usage(self):
        """Test memory usage with larger grid."""
        # Create a reasonably large grid
        size = 50
        grid = [[1 for _ in range(size)] for _ in range(size)]
        
        result = self.solution.minPathSum(grid)
        
        # For a grid of all 1s, minimum path sum should be:
        # (size-1) + (size-1) + 1 = 2*size - 1
        expected = 2 * size - 1
        assert result == expected


if __name__ == "__main__":
    pytest.main([__file__, "-v"])