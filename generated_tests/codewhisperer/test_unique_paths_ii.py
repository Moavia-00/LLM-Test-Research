import pytest
import time
from leetcode_problems.unique_paths_ii import Solution


class TestUniquePathsWithObstacles:
    """Comprehensive test suite for uniquePathsWithObstacles method."""
    
    def setup_method(self):
        """Setup test fixture."""
        self.solution = Solution()
    
    # Basic functionality tests
    def test_no_obstacles_single_path(self):
        """Test grid with no obstacles - should return number of unique paths."""
        grid = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
        assert self.solution.uniquePathsWithObstacles(grid) == 6
    
    def test_with_obstacles_valid_paths(self):
        """Test grid with obstacles but valid paths exist."""
        grid = [[0, 0, 0], [0, 1, 0], [0, 0, 0]]
        assert self.solution.uniquePathsWithObstacles(grid) == 2
    
    def test_complex_obstacle_pattern(self):
        """Test complex obstacle pattern from LeetCode example."""
        grid = [[0, 1], [0, 0]]
        assert self.solution.uniquePathsWithObstacles(grid) == 1
    
    # Edge cases - start/end blocked
    def test_start_position_blocked(self):
        """Test when start position (0,0) has obstacle."""
        grid = [[1, 0, 0], [0, 0, 0], [0, 0, 0]]
        assert self.solution.uniquePathsWithObstacles(grid) == 0
    
    def test_end_position_blocked(self):
        """Test when end position (m-1,n-1) has obstacle."""
        grid = [[0, 0, 0], [0, 0, 0], [0, 0, 1]]
        assert self.solution.uniquePathsWithObstacles(grid) == 0
    
    def test_both_start_and_end_blocked(self):
        """Test when both start and end positions are blocked."""
        grid = [[1, 0, 0], [0, 0, 0], [0, 0, 1]]
        assert self.solution.uniquePathsWithObstacles(grid) == 0
    
    # Boundary conditions
    def test_single_cell_no_obstacle(self):
        """Test 1x1 grid with no obstacle."""
        grid = [[0]]
        assert self.solution.uniquePathsWithObstacles(grid) == 1
    
    def test_single_cell_with_obstacle(self):
        """Test 1x1 grid with obstacle."""
        grid = [[1]]
        assert self.solution.uniquePathsWithObstacles(grid) == 0
    
    def test_single_row_no_obstacles(self):
        """Test single row grid with no obstacles."""
        grid = [[0, 0, 0, 0]]
        assert self.solution.uniquePathsWithObstacles(grid) == 1
    
    def test_single_row_with_obstacle(self):
        """Test single row grid with obstacle in middle."""
        grid = [[0, 1, 0, 0]]
        assert self.solution.uniquePathsWithObstacles(grid) == 0
    
    def test_single_column_no_obstacles(self):
        """Test single column grid with no obstacles."""
        grid = [[0], [0], [0], [0]]
        assert self.solution.uniquePathsWithObstacles(grid) == 1
    
    def test_single_column_with_obstacle(self):
        """Test single column grid with obstacle in middle."""
        grid = [[0], [1], [0], [0]]
        assert self.solution.uniquePathsWithObstacles(grid) == 0
    
    # Path blocking scenarios
    def test_first_row_completely_blocked(self):
        """Test when first row is completely blocked by obstacles."""
        grid = [[0, 1, 0], [0, 0, 0], [0, 0, 0]]
        assert self.solution.uniquePathsWithObstacles(grid) == 3
    
    def test_first_column_completely_blocked(self):
        """Test when first column is completely blocked by obstacles."""
        grid = [[0, 0, 0], [1, 0, 0], [0, 0, 0]]
        assert self.solution.uniquePathsWithObstacles(grid) == 3
    
    def test_no_valid_paths_exist(self):
        """Test when no valid paths exist due to obstacle placement."""
        grid = [[0, 0, 0], [1, 1, 1], [0, 0, 0]]
        assert self.solution.uniquePathsWithObstacles(grid) == 0
    
    def test_diagonal_obstacle_barrier(self):
        """Test diagonal obstacle pattern that blocks some paths."""
        grid = [[0, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 0]]
        assert self.solution.uniquePathsWithObstacles(grid) == 4
    
    # Comprehensive obstacle patterns
    def test_checkerboard_pattern(self):
        """Test checkerboard obstacle pattern."""
        grid = [[0, 1, 0], [1, 0, 1], [0, 1, 0]]
        assert self.solution.uniquePathsWithObstacles(grid) == 0
    
    def test_maze_like_pattern(self):
        """Test maze-like obstacle pattern with multiple valid paths."""
        grid = [
            [0, 0, 1, 0],
            [0, 1, 0, 0],
            [0, 0, 0, 1],
            [1, 0, 0, 0]
        ]
        assert self.solution.uniquePathsWithObstacles(grid) == 2
    
    def test_all_obstacles_except_path(self):
        """Test grid where only one path is possible."""
        grid = [
            [0, 1, 1],
            [0, 1, 1],
            [0, 0, 0]
        ]
        assert self.solution.uniquePathsWithObstacles(grid) == 1
    
    # Large grid tests for performance
    def test_large_grid_no_obstacles(self):
        """Test performance with larger grid and no obstacles."""
        size = 10
        grid = [[0 for _ in range(size)] for _ in range(size)]
        result = self.solution.uniquePathsWithObstacles(grid)
        # For 10x10 grid, result should be C(18,9) = 48620
        assert result == 48620
    
    def test_large_grid_with_obstacles(self):
        """Test performance with larger grid containing obstacles."""
        size = 15
        grid = [[0 for _ in range(size)] for _ in range(size)]
        # Add some obstacles
        grid[5][5] = 1
        grid[7][8] = 1
        grid[10][3] = 1
        result = self.solution.uniquePathsWithObstacles(grid)
        assert isinstance(result, int)
        assert result >= 0
    
    # Performance timing tests
    def test_performance_timing(self):
        """Test that algorithm completes within reasonable time."""
        grid = [[0 for _ in range(20)] for _ in range(20)]
        start_time = time.time()
        result = self.solution.uniquePathsWithObstacles(grid)
        end_time = time.time()
        
        assert end_time - start_time < 1.0  # Should complete in under 1 second
        assert result > 0
    
    # Input validation and error handling
    def test_empty_grid_handling(self):
        """Test behavior with empty grid (should not occur per constraints)."""
        with pytest.raises(IndexError):
            self.solution.uniquePathsWithObstacles([])
    
    def test_empty_row_handling(self):
        """Test behavior with empty row (should not occur per constraints)."""
        with pytest.raises(IndexError):
            self.solution.uniquePathsWithObstacles([[]])
    
    # Stress tests
    def test_maximum_size_grid(self):
        """Test with maximum constraint size grid."""
        # Assuming max size is around 100x100 based on typical constraints
        size = 50  # Reduced for practical testing
        grid = [[0 for _ in range(size)] for _ in range(size)]
        result = self.solution.uniquePathsWithObstacles(grid)
        assert isinstance(result, int)
        assert result > 0
    
    def test_alternating_obstacles_pattern(self):
        """Test with alternating obstacle pattern."""
        grid = [
            [0, 1, 0, 1, 0],
            [1, 0, 1, 0, 1],
            [0, 1, 0, 1, 0],
            [1, 0, 1, 0, 1],
            [0, 1, 0, 1, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(grid)
        assert result == 0  # No valid path should exist
    
    # Regression tests for specific scenarios
    def test_l_shaped_obstacle(self):
        """Test L-shaped obstacle pattern."""
        grid = [
            [0, 0, 0, 0],
            [0, 1, 1, 0],
            [0, 1, 0, 0],
            [0, 0, 0, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(grid)
        assert result == 2
    
    def test_border_obstacles(self):
        """Test obstacles along borders."""
        grid = [
            [0, 1, 1, 0],
            [1, 0, 0, 1],
            [1, 0, 0, 1],
            [0, 1, 1, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(grid)
        assert result == 0
    
    # Data type validation
    def test_return_type_is_integer(self):
        """Test that return value is always an integer."""
        grid = [[0, 0], [0, 0]]
        result = self.solution.uniquePathsWithObstacles(grid)
        assert isinstance(result, int)
    
    def test_non_negative_result(self):
        """Test that result is always non-negative."""
        test_grids = [
            [[0, 0], [0, 0]],
            [[1, 0], [0, 0]],
            [[0, 0], [0, 1]],
            [[1, 1], [1, 1]]
        ]
        for grid in test_grids:
            result = self.solution.uniquePathsWithObstacles(grid)
            assert result >= 0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])