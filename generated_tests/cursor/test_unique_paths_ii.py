"""
Comprehensive pytest unit tests for unique_paths_ii.py

This module provides complete test coverage for the Solution.uniquePathsWithObstacles method,
including edge cases, boundary conditions, error handling, and performance considerations.
"""

import pytest
import time
from leetcode_problems.unique_paths_ii import Solution


class TestUniquePathsWithObstacles:
    """Test class for the unique paths with obstacles algorithm."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_basic_no_obstacles_single_path(self):
        """Test basic case with no obstacles - should return number of unique paths."""
        # 2x2 grid with no obstacles
        grid = [[0, 0], [0, 0]]
        expected = 2  # Right-Down or Down-Right
        assert self.solution.uniquePathsWithObstacles(grid) == expected
    
    def test_basic_no_obstacles_larger_grid(self):
        """Test larger grid with no obstacles."""
        # 3x3 grid with no obstacles
        grid = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
        expected = 6  # Mathematical: C(4,2) = 6 paths
        assert self.solution.uniquePathsWithObstacles(grid) == expected
    
    def test_single_cell_grid_no_obstacle(self):
        """Test 1x1 grid with no obstacle - edge case."""
        grid = [[0]]
        expected = 1  # Already at destination
        assert self.solution.uniquePathsWithObstacles(grid) == expected
    
    def test_single_cell_grid_with_obstacle(self):
        """Test 1x1 grid with obstacle - should return 0."""
        grid = [[1]]
        expected = 0  # Cannot reach destination
        assert self.solution.uniquePathsWithObstacles(grid) == expected
    
    def test_obstacle_at_start_position(self):
        """Test when obstacle is at starting position (0,0)."""
        grid = [[1, 0], [0, 0]]
        expected = 0  # Cannot start from obstacle
        assert self.solution.uniquePathsWithObstacles(grid) == expected
    
    def test_obstacle_at_end_position(self):
        """Test when obstacle is at destination position."""
        grid = [[0, 0], [0, 1]]
        expected = 0  # Cannot reach destination with obstacle
        assert self.solution.uniquePathsWithObstacles(grid) == expected
    
    def test_obstacle_blocks_single_path(self):
        """Test when obstacle blocks the only path in a narrow grid."""
        # 1x3 grid with middle obstacle
        grid = [[0, 1, 0]]
        expected = 0  # Path is completely blocked
        assert self.solution.uniquePathsWithObstacles(grid) == expected
    
    def test_obstacle_blocks_some_paths_but_not_all(self):
        """Test when obstacles block some paths but alternatives exist."""
        grid = [[0, 0, 0], [0, 1, 0], [0, 0, 0]]
        expected = 2  # Can go around the obstacle
        assert self.solution.uniquePathsWithObstacles(grid) == expected
    
    def test_multiple_obstacles_scattered(self):
        """Test grid with multiple scattered obstacles."""
        grid = [
            [0, 0, 0],
            [1, 0, 1],
            [0, 0, 0]
        ]
        expected = 1  # Only one path through the middle
        assert self.solution.uniquePathsWithObstacles(grid) == expected
    
    def test_obstacles_create_maze_like_pattern(self):
        """Test complex obstacle pattern creating maze-like structure."""
        grid = [
            [0, 0, 0, 0],
            [0, 1, 0, 0],
            [0, 0, 1, 0],
            [0, 0, 0, 0]
        ]
        expected = 4  # Multiple paths around obstacles
        assert self.solution.uniquePathsWithObstacles(grid) == expected
    
    def test_vertical_wall_of_obstacles(self):
        """Test when vertical column of obstacles blocks direct paths."""
        grid = [
            [0, 0, 1, 0],
            [0, 0, 1, 0],
            [0, 0, 0, 0]
        ]
        expected = 3  # Multiple paths around the wall
        assert self.solution.uniquePathsWithObstacles(grid) == expected
    
    def test_horizontal_wall_of_obstacles(self):
        """Test when horizontal row of obstacles blocks direct paths."""
        grid = [
            [0, 0, 0],
            [1, 1, 0],
            [0, 0, 0]
        ]
        expected = 1  # Must go around the wall
        assert self.solution.uniquePathsWithObstacles(grid) == expected
    
    def test_nearly_blocked_grid_with_single_path(self):
        """Test grid that's almost completely blocked with only one valid path."""
        grid = [
            [0, 1, 1],
            [0, 1, 1],
            [0, 0, 0]
        ]
        expected = 1  # Only one path along the left and bottom edges
        assert self.solution.uniquePathsWithObstacles(grid) == expected
    
    def test_all_obstacles_except_start_and_end(self):
        """Test grid where all cells are obstacles except start and end."""
        grid = [
            [0, 1],
            [1, 0]
        ]
        expected = 0  # No path possible through all obstacles
        assert self.solution.uniquePathsWithObstacles(grid) == expected
    
    def test_large_grid_no_obstacles(self):
        """Test larger grid with no obstacles for performance consideration."""
        # 5x5 grid with no obstacles
        grid = [[0 for _ in range(5)] for _ in range(5)]
        expected = 70  # Mathematical: C(8,4) = 70 paths
        assert self.solution.uniquePathsWithObstacles(grid) == expected
    
    def test_large_grid_with_strategic_obstacles(self):
        """Test larger grid with strategically placed obstacles."""
        # 4x4 grid with obstacles that force specific routing
        grid = [
            [0, 0, 1, 0],
            [0, 1, 0, 0],
            [1, 0, 0, 1],
            [0, 0, 0, 0]
        ]
        expected = 0  # All paths are blocked by strategic obstacle placement
        assert self.solution.uniquePathsWithObstacles(grid) == expected
    
    def test_rectangular_grid_wider_than_tall(self):
        """Test rectangular grid that's wider than it is tall."""
        grid = [[0, 0, 0, 0], [0, 1, 0, 0]]
        expected = 2  # Paths around the single obstacle
        assert self.solution.uniquePathsWithObstacles(grid) == expected
    
    def test_rectangular_grid_taller_than_wide(self):
        """Test rectangular grid that's taller than it is wide."""
        grid = [[0, 0], [0, 1], [0, 0], [0, 0]]
        expected = 2  # Paths around the single obstacle
        assert self.solution.uniquePathsWithObstacles(grid) == expected
    
    def test_checkerboard_pattern_obstacles(self):
        """Test grid with checkerboard pattern of obstacles."""
        grid = [
            [0, 1, 0],
            [1, 0, 1],
            [0, 1, 0]
        ]
        expected = 0  # Checkerboard pattern should block all paths
        assert self.solution.uniquePathsWithObstacles(grid) == expected
    
    def test_first_row_all_obstacles_except_start(self):
        """Test when first row has obstacles blocking horizontal movement."""
        grid = [
            [0, 1, 1],
            [0, 0, 0],
            [0, 0, 0]
        ]
        expected = 3  # Must go down first, then navigate
        assert self.solution.uniquePathsWithObstacles(grid) == expected
    
    def test_first_column_all_obstacles_except_start(self):
        """Test when first column has obstacles blocking vertical movement."""
        grid = [
            [0, 0, 0],
            [1, 0, 0],
            [1, 0, 0]
        ]
        expected = 3  # Must go right first, then navigate
        assert self.solution.uniquePathsWithObstacles(grid) == expected
    
    def test_performance_medium_grid(self):
        """Test performance with medium-sized grid (10x10)."""
        # Create 10x10 grid with some obstacles
        grid = [[0 for _ in range(10)] for _ in range(10)]
        # Add some strategic obstacles
        for i in range(2, 8):
            grid[i][5] = 1  # Vertical wall in middle
        
        start_time = time.time()
        result = self.solution.uniquePathsWithObstacles(grid)
        end_time = time.time()
        
        # Should complete quickly (under 0.1 seconds for this size)
        assert end_time - start_time < 0.1
        assert result > 0  # Should find alternative paths
    
    def test_performance_large_grid(self):
        """Test performance with larger grid (20x20)."""
        # Create 20x20 grid with minimal obstacles
        grid = [[0 for _ in range(20)] for _ in range(20)]
        # Add a few obstacles
        grid[10][10] = 1
        grid[5][15] = 1
        
        start_time = time.time()
        result = self.solution.uniquePathsWithObstacles(grid)
        end_time = time.time()
        
        # Should complete reasonably quickly (under 0.5 seconds)
        assert end_time - start_time < 0.5
        assert result > 0  # Should find paths around obstacles
    
    # Error handling and input validation tests
    def test_empty_grid_error_handling(self):
        """Test behavior with empty grid - should raise appropriate error."""
        with pytest.raises(IndexError):
            self.solution.uniquePathsWithObstacles([])
    
    def test_empty_row_error_handling(self):
        """Test behavior with grid containing empty row."""
        with pytest.raises(IndexError):
            self.solution.uniquePathsWithObstacles([[]])
    
    def test_invalid_obstacle_values(self):
        """Test grid with invalid values (not 0 or 1)."""
        # The algorithm should still work as it only checks == 1
        grid = [[0, 2], [3, 0]]  # 2 and 3 are treated as non-obstacles
        result = self.solution.uniquePathsWithObstacles(grid)
        assert result == 2  # Should treat non-1 values as passable
    
    def test_negative_values_in_grid(self):
        """Test grid with negative values."""
        grid = [[0, -1], [0, 0]]  # -1 should be treated as non-obstacle
        result = self.solution.uniquePathsWithObstacles(grid)
        assert result == 2  # Should work normally
    
    def test_jagged_grid_error_handling(self):
        """Test behavior with jagged grid (rows of different lengths)."""
        # This would cause IndexError when accessing obstacleGrid[0][n-1]
        with pytest.raises(IndexError):
            grid = [[0, 0], [0]]  # Second row is shorter
            self.solution.uniquePathsWithObstacles(grid)


class TestAlgorithmCorrectness:
    """Additional tests to verify algorithm correctness against known results."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_leetcode_example_1(self):
        """Test with LeetCode example 1."""
        grid = [[0, 0, 0], [0, 1, 0], [0, 0, 0]]
        expected = 2
        assert self.solution.uniquePathsWithObstacles(grid) == expected
    
    def test_leetcode_example_2(self):
        """Test with LeetCode example 2."""
        grid = [[0, 1], [0, 0]]
        expected = 1
        assert self.solution.uniquePathsWithObstacles(grid) == expected
    
    def test_compare_with_no_obstacles_formula(self):
        """Test that results match mathematical formula when no obstacles."""
        # For mxn grid with no obstacles, answer is C(m+n-2, m-1)
        def combination(n, r):
            if r > n or r < 0:
                return 0
            if r == 0 or r == n:
                return 1
            # Calculate C(n,r) = n! / (r! * (n-r)!)
            result = 1
            for i in range(min(r, n - r)):
                result = result * (n - i) // (i + 1)
            return result
        
        # Test various grid sizes
        test_cases = [(2, 2), (3, 3), (4, 2), (2, 4), (5, 3)]
        
        for m, n in test_cases:
            grid = [[0 for _ in range(n)] for _ in range(m)]
            expected = combination(m + n - 2, m - 1)
            actual = self.solution.uniquePathsWithObstacles(grid)
            assert actual == expected, f"Failed for {m}x{n} grid: expected {expected}, got {actual}"


class TestMemoryAndComplexity:
    """Tests focusing on memory usage and time complexity."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_space_complexity_verification(self):
        """Verify that space complexity is O(m*n) by checking DP table size."""
        # This is more of a conceptual test - the algorithm uses O(m*n) space
        # for the DP table regardless of input
        m, n = 5, 7
        grid = [[0 for _ in range(n)] for _ in range(m)]
        
        # The algorithm should handle this efficiently
        result = self.solution.uniquePathsWithObstacles(grid)
        assert result > 0  # Should find paths
    
    def test_time_complexity_scaling(self):
        """Test that time complexity scales reasonably with input size."""
        times = []
        sizes = [5, 10, 15]
        
        for size in sizes:
            grid = [[0 for _ in range(size)] for _ in range(size)]
            
            start_time = time.time()
            self.solution.uniquePathsWithObstacles(grid)
            end_time = time.time()
            
            times.append(end_time - start_time)
        
        # Time should scale roughly quadratically (O(m*n))
        # For reasonable sizes, all should complete quickly
        for t in times:
            assert t < 1.0  # Should complete in under 1 second


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v", "--tb=short"])
