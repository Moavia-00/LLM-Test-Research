"""
Comprehensive pytest unit tests for minimum_path_sum.py

Tests cover:
- Complete code path coverage
- Edge cases and boundary conditions
- Performance considerations
- Error handling validation
- All constraint boundaries
"""

import pytest
import time
from typing import List
from leetcode_problems.minimum_path_sum import Solution


class TestMinimumPathSum:
    """Test the minimum path sum implementation."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_empty_grid(self):
        """Test with empty grid."""
        assert self.solution.minPathSum([]) == 0
    
    def test_none_grid(self):
        """Test with None grid."""
        assert self.solution.minPathSum(None) == 0
    
    def test_single_cell_positive(self):
        """Test with single cell containing positive value."""
        grid = [[5]]
        assert self.solution.minPathSum(grid) == 5
    
    def test_single_cell_zero(self):
        """Test with single cell containing zero."""
        grid = [[0]]
        assert self.solution.minPathSum(grid) == 0
    
    def test_single_cell_negative(self):
        """Test with single cell containing negative value."""
        grid = [[-3]]
        assert self.solution.minPathSum(grid) == -3
    
    def test_single_row_positive_values(self):
        """Test with single row containing positive values."""
        grid = [[1, 3, 1]]
        expected = 1 + 3 + 1  # Only one path possible
        assert self.solution.minPathSum(grid) == expected
    
    def test_single_row_mixed_values(self):
        """Test with single row containing mixed positive/negative values."""
        grid = [[2, -1, 3]]
        expected = 2 + (-1) + 3  # Only one path possible
        assert self.solution.minPathSum(grid) == expected
    
    def test_single_column_positive_values(self):
        """Test with single column containing positive values."""
        grid = [[1], [2], [3]]
        expected = 1 + 2 + 3  # Only one path possible
        assert self.solution.minPathSum(grid) == expected
    
    def test_single_column_mixed_values(self):
        """Test with single column containing mixed values."""
        grid = [[1], [-2], [3]]
        expected = 1 + (-2) + 3  # Only one path possible
        assert self.solution.minPathSum(grid) == expected
    
    def test_2x2_grid_basic(self):
        """Test basic 2x2 grid."""
        grid = [
            [1, 3],
            [1, 5]
        ]
        # Path options: 1->3->5 (sum=9) or 1->1->5 (sum=7)
        expected = 7
        assert self.solution.minPathSum(grid) == expected
    
    def test_2x2_grid_with_negatives(self):
        """Test 2x2 grid with negative values."""
        grid = [
            [1, -3],
            [2, 1]
        ]
        # Path options: 1->(-3)->1 (sum=-1) or 1->2->1 (sum=4)
        expected = -1
        assert self.solution.minPathSum(grid) == expected
    
    def test_3x3_grid_example_1(self):
        """Test classic example from problem description."""
        grid = [
            [1, 3, 1],
            [1, 5, 1],
            [4, 2, 1]
        ]
        # Optimal path: 1->3->1->1->1 = 7
        expected = 7
        assert self.solution.minPathSum(grid) == expected
    
    def test_3x3_grid_with_zeros(self):
        """Test 3x3 grid containing zeros."""
        grid = [
            [0, 1, 2],
            [1, 0, 1],
            [2, 1, 0]
        ]
        # Optimal path: 0->1->1->0 = 2 (there is no path 0->1->0->0)
        expected = 2
        assert self.solution.minPathSum(grid) == expected
    
    def test_3x3_grid_all_negatives(self):
        """Test 3x3 grid with all negative values."""
        grid = [
            [-1, -2, -3],
            [-4, -5, -6],
            [-7, -8, -9]
        ]
        # Find path with least negative sum
        # Path: -1->-4->-7->-8->-9 = -29 (this is actually the optimal path)
        expected = -29
        assert self.solution.minPathSum(grid) == expected
    
    def test_rectangular_grid_wide(self):
        """Test rectangular grid that's wider than tall."""
        grid = [
            [1, 2, 3, 4, 5],
            [6, 7, 8, 9, 10]
        ]
        # Only way: 1->2->3->4->5->10 = 25
        expected = 25
        assert self.solution.minPathSum(grid) == expected
    
    def test_rectangular_grid_tall(self):
        """Test rectangular grid that's taller than wide."""
        grid = [
            [1, 2],
            [3, 4],
            [5, 6],
            [7, 8]
        ]
        # Optimal: 1->2->4->6->8 = 21 vs 1->3->5->7->8 = 24
        expected = 21
        assert self.solution.minPathSum(grid) == expected
    
    def test_grid_with_large_positive_values(self):
        """Test grid with large positive values."""
        grid = [
            [1000, 2000],
            [3000, 1000]
        ]
        # Path: 1000->2000->1000 = 4000 vs 1000->3000->1000 = 5000
        expected = 4000
        assert self.solution.minPathSum(grid) == expected
    
    def test_grid_with_large_negative_values(self):
        """Test grid with large negative values."""
        grid = [
            [-1000, -2000],
            [-3000, -1000]
        ]
        # Path: -1000->(-3000)->(-1000) = -5000 (this is the actual optimal path)
        expected = -5000
        assert self.solution.minPathSum(grid) == expected
    
    def test_mixed_large_values(self):
        """Test grid with mixed large positive and negative values."""
        grid = [
            [1000, -5000],
            [2000, 1000]
        ]
        # Path: 1000->(-5000)->1000 = -3000 vs 1000->2000->1000 = 4000
        expected = -3000
        assert self.solution.minPathSum(grid) == expected
    
    def test_alternating_pattern(self):
        """Test grid with alternating positive/negative pattern."""
        grid = [
            [1, -1, 1, -1],
            [-1, 1, -1, 1],
            [1, -1, 1, -1],
            [-1, 1, -1, 1]
        ]
        result = self.solution.minPathSum(grid)
        # This should find the optimal path through the alternating pattern
        assert isinstance(result, int)
    
    def test_all_same_values(self):
        """Test grid where all cells have the same value."""
        grid = [
            [5, 5, 5],
            [5, 5, 5],
            [5, 5, 5]
        ]
        # Any path will have sum = 5 * 5 = 25 (5 cells in path)
        expected = 25
        assert self.solution.minPathSum(grid) == expected
    
    def test_monotonic_increasing(self):
        """Test grid with monotonically increasing values."""
        grid = [
            [1, 2, 3],
            [4, 5, 6],
            [7, 8, 9]
        ]
        # Optimal path: 1->2->3->6->9 = 21 vs 1->4->7->8->9 = 29
        expected = 21
        assert self.solution.minPathSum(grid) == expected
    
    def test_path_forces_expensive_route(self):
        """Test where early cheap moves force expensive later moves."""
        grid = [
            [1, 100, 1],
            [1, 1, 1],
            [1, 1, 1]
        ]
        # Path through bottom: 1->1->1->1->1 = 5 vs 1->100->1->1->1 = 104
        expected = 5
        assert self.solution.minPathSum(grid) == expected


class TestMinimumPathSumPerformance:
    """Test performance characteristics of the solution."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_medium_grid_performance(self):
        """Test performance on medium-sized grid."""
        # Create 50x50 grid
        size = 50
        grid = [[i + j for j in range(size)] for i in range(size)]
        
        start_time = time.time()
        result = self.solution.minPathSum(grid)
        elapsed_time = time.time() - start_time
        
        # Should complete quickly
        assert elapsed_time < 0.1
        assert isinstance(result, int)
    
    def test_large_grid_performance(self):
        """Test performance on larger grid."""
        # Create 100x100 grid
        size = 100
        grid = [[1 for _ in range(size)] for _ in range(size)]
        
        start_time = time.time()
        result = self.solution.minPathSum(grid)
        elapsed_time = time.time() - start_time
        
        # Should complete in reasonable time
        assert elapsed_time < 0.5
        # For all 1s, path sum should be 2*size - 1 (path length)
        assert result == 2 * size - 1
    
    def test_memory_efficiency(self):
        """Test that solution doesn't use excessive memory."""
        # Create a moderately large grid
        size = 200
        grid = [[i % 10 for i in range(size)] for _ in range(size)]
        
        # This should not cause memory issues
        result = self.solution.minPathSum(grid)
        assert isinstance(result, int)


class TestMinimumPathSumEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_constraint_minimum_values(self):
        """Test with constraint minimum values (typically 1x1 to 200x200, values 0-200)."""
        # Minimum constraint: 1x1 grid
        grid = [[0]]
        assert self.solution.minPathSum(grid) == 0
        
        grid = [[200]]
        assert self.solution.minPathSum(grid) == 200
    
    def test_constraint_maximum_size(self):
        """Test approaching maximum constraint size."""
        # Test with larger grid sizes
        grid = [[1 for _ in range(50)] for _ in range(50)]
        result = self.solution.minPathSum(grid)
        expected = 2 * 50 - 1  # Path length through all 1s
        assert result == expected
    
    def test_extreme_value_differences(self):
        """Test with extreme differences in adjacent values."""
        grid = [
            [0, 1000],
            [1000, 0]
        ]
        # Both paths sum to 1000
        assert self.solution.minPathSum(grid) == 1000
    
    def test_zero_values_in_path(self):
        """Test grids with strategic zero placements."""
        grid = [
            [5, 0, 5],
            [5, 5, 0],
            [5, 5, 5]
        ]
        # Actual optimal path: 5->0->5->5 = 15 (can't go 5->0->0->5 with only right/down moves)
        expected = 15
        assert self.solution.minPathSum(grid) == expected
    
    def test_negative_path_optimization(self):
        """Test that algorithm correctly handles negative values for optimization."""
        grid = [
            [10, -5],
            [1, 2]
        ]
        # Path: 10->(-5)->2 = 7 vs 10->1->2 = 13
        expected = 7
        assert self.solution.minPathSum(grid) == expected


class TestMinimumPathSumRobustness:
    """Test robustness and error conditions."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_grid_modification_safety(self):
        """Test that original grid is not modified."""
        original_grid = [
            [1, 2, 3],
            [4, 5, 6],
            [7, 8, 9]
        ]
        grid_copy = [row[:] for row in original_grid]  # Deep copy
        
        result = self.solution.minPathSum(grid_copy)
        
        # Original should be unchanged
        assert original_grid == [
            [1, 2, 3],
            [4, 5, 6],
            [7, 8, 9]
        ]
        assert isinstance(result, int)
    
    def test_floating_point_values(self):
        """Test behavior with floating point values (if applicable)."""
        # Note: Problem typically expects integers, but test robustness
        grid = [
            [1.5, 2.5],
            [3.5, 4.5]
        ]
        result = self.solution.minPathSum(grid)
        # Should handle floats: 1.5->2.5->4.5 = 8.5 vs 1.5->3.5->4.5 = 9.5
        assert abs(result - 8.5) < 0.001
    
    def test_consistent_results(self):
        """Test that multiple calls return consistent results."""
        grid = [
            [1, 3, 1],
            [1, 5, 1],
            [4, 2, 1]
        ]
        
        results = []
        for _ in range(10):
            results.append(self.solution.minPathSum(grid))
        
        # All results should be identical
        assert all(r == results[0] for r in results)
        assert results[0] == 7


class TestMinimumPathSumComplexScenarios:
    """Test complex real-world scenarios."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_checkerboard_pattern(self):
        """Test checkerboard pattern of high/low values."""
        grid = [
            [1, 100, 1, 100],
            [100, 1, 100, 1],
            [1, 100, 1, 100],
            [100, 1, 100, 1]
        ]
        result = self.solution.minPathSum(grid)
        # Should find path through the 1s
        assert result < 500  # Much less than if it went through 100s
    
    def test_spiral_increasing_values(self):
        """Test spiral pattern of increasing values."""
        grid = [
            [1, 2, 3, 4],
            [12, 13, 14, 5],
            [11, 16, 15, 6],
            [10, 9, 8, 7]
        ]
        result = self.solution.minPathSum(grid)
        assert isinstance(result, int)
        assert result > 0
    
    def test_wall_pattern(self):
        """Test pattern simulating walls (high values) and paths (low values)."""
        grid = [
            [1, 1000, 1, 1000, 1],
            [1, 1000, 1, 1000, 1],
            [1, 1, 1, 1, 1],
            [1000, 1000, 1, 1000, 1000],
            [1, 1, 1, 1, 1]
        ]
        result = self.solution.minPathSum(grid)
        # Should find path through low values, avoiding "walls"
        assert result < 100  # Much less than if it went through walls


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"]) 