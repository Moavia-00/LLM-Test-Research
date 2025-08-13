import pytest
import sys
import os

# Add the current directory to the Python path to import the module
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from leetcode_problems.unique_paths_ii import Solution


class TestUniquePathsII:
    """
    Comprehensive test suite for the Unique Paths II problem.
    
    The problem asks to find the number of unique paths from top-left to bottom-right
    in a grid with obstacles (represented by 1s), where you can only move right or down.
    """
    
    def setup_method(self):
        """Setup method to create a fresh Solution instance for each test."""
        self.solution = Solution()
    
    # Basic functionality tests
    def test_simple_path_no_obstacles(self):
        """Test basic grid with no obstacles."""
        obstacle_grid = [
            [0, 0, 0],
            [0, 0, 0],
            [0, 0, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result == 6, f"Expected 6 paths but got {result}"
    
    def test_simple_path_with_one_obstacle(self):
        """Test basic grid with one obstacle in the middle."""
        obstacle_grid = [
            [0, 0, 0],
            [0, 1, 0],
            [0, 0, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result == 2, f"Expected 2 paths but got {result}"
    
    def test_leetcode_example_1(self):
        """Test first example from LeetCode problem."""
        obstacle_grid = [
            [0, 0, 0],
            [0, 1, 0],
            [0, 0, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result == 2, f"Expected 2 paths but got {result}"
    
    def test_leetcode_example_2(self):
        """Test second example from LeetCode problem."""
        obstacle_grid = [
            [0, 1],
            [0, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result == 1, f"Expected 1 path but got {result}"
    
    # Edge cases
    def test_single_cell_no_obstacle(self):
        """Test single cell grid with no obstacle."""
        obstacle_grid = [[0]]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result == 1, f"Expected 1 path but got {result}"
    
    def test_single_cell_with_obstacle(self):
        """Test single cell grid with obstacle."""
        obstacle_grid = [[1]]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result == 0, f"Expected 0 paths but got {result}"
    
    def test_start_position_blocked(self):
        """Test when starting position (top-left) has an obstacle."""
        obstacle_grid = [
            [1, 0, 0],
            [0, 0, 0],
            [0, 0, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result == 0, f"Expected 0 paths when start is blocked but got {result}"
    
    def test_end_position_blocked(self):
        """Test when ending position (bottom-right) has an obstacle."""
        obstacle_grid = [
            [0, 0, 0],
            [0, 0, 0],
            [0, 0, 1]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result == 0, f"Expected 0 paths when end is blocked but got {result}"
    
    def test_both_start_and_end_blocked(self):
        """Test when both start and end positions have obstacles."""
        obstacle_grid = [
            [1, 0, 0],
            [0, 0, 0],
            [0, 0, 1]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result == 0, f"Expected 0 paths when both start and end are blocked but got {result}"
    
    def test_single_row_no_obstacles(self):
        """Test single row grid with no obstacles."""
        obstacle_grid = [[0, 0, 0, 0]]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result == 1, f"Expected 1 path in single row but got {result}"
    
    def test_single_row_with_obstacle(self):
        """Test single row grid with obstacle in the middle."""
        obstacle_grid = [[0, 1, 0, 0]]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result == 0, f"Expected 0 paths when row is blocked but got {result}"
    
    def test_single_column_no_obstacles(self):
        """Test single column grid with no obstacles."""
        obstacle_grid = [[0], [0], [0], [0]]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result == 1, f"Expected 1 path in single column but got {result}"
    
    def test_single_column_with_obstacle(self):
        """Test single column grid with obstacle in the middle."""
        obstacle_grid = [[0], [1], [0], [0]]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result == 0, f"Expected 0 paths when column is blocked but got {result}"
    
    # Boundary condition tests
    def test_all_obstacles_except_start_and_end(self):
        """Test grid where all cells except start and end are obstacles."""
        obstacle_grid = [
            [0, 1, 1],
            [1, 1, 1],
            [1, 1, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result == 0, f"Expected 0 paths when path is completely blocked but got {result}"
    
    def test_no_obstacles_2x2(self):
        """Test 2x2 grid with no obstacles."""
        obstacle_grid = [
            [0, 0],
            [0, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result == 2, f"Expected 2 paths in 2x2 grid but got {result}"
    
    def test_obstacles_blocking_first_row(self):
        """Test when first row is completely blocked except start."""
        obstacle_grid = [
            [0, 1, 1, 1],
            [0, 0, 0, 0],
            [0, 0, 0, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result == 4, f"Expected 4 paths when first row is mostly blocked but got {result}"
    
    def test_obstacles_blocking_first_column(self):
        """Test when first column is completely blocked except start."""
        obstacle_grid = [
            [0, 0, 0],
            [1, 0, 0],
            [1, 0, 0],
            [1, 0, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result == 4, f"Expected 4 paths when first column is mostly blocked but got {result}"
    
    def test_zigzag_pattern_obstacles(self):
        """Test with obstacles in a zigzag pattern."""
        obstacle_grid = [
            [0, 0, 1, 0],
            [0, 1, 0, 0],
            [1, 0, 0, 0],
            [0, 0, 0, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        # Calculate expected result manually - the zigzag blocks all paths
        expected = 0  # No valid paths due to zigzag blocking
        assert result == expected, f"Expected {expected} paths with zigzag obstacles but got {result}"
    
    def test_large_grid_no_obstacles(self):
        """Test larger grid with no obstacles for performance."""
        size = 10
        obstacle_grid = [[0 for _ in range(size)] for _ in range(size)]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        # Expected result for 10x10 grid is C(18,9) = 48620
        expected = 48620
        assert result == expected, f"Expected {expected} paths in 10x10 grid but got {result}"
    
    def test_checkerboard_pattern(self):
        """Test with checkerboard pattern of obstacles."""
        obstacle_grid = [
            [0, 1, 0, 1],
            [1, 0, 1, 0],
            [0, 1, 0, 1],
            [1, 0, 1, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result == 0, f"Expected 0 paths with checkerboard pattern but got {result}"
    
    def test_only_one_valid_path(self):
        """Test grid where only one specific path is valid."""
        obstacle_grid = [
            [0, 1, 1, 1],
            [0, 1, 1, 1],
            [0, 1, 1, 1],
            [0, 0, 0, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result == 1, f"Expected 1 path when only one route exists but got {result}"
    
    # Error handling and robustness tests
    def test_minimum_grid_size(self):
        """Test minimum possible grid size (1x1)."""
        obstacle_grid = [[0]]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result == 1, f"Expected 1 path for 1x1 grid but got {result}"
    
    def test_rectangular_grid_wider(self):
        """Test rectangular grid that's wider than it is tall."""
        obstacle_grid = [
            [0, 0, 0, 0, 0],
            [0, 1, 0, 1, 0],
            [0, 0, 0, 0, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result == 3, f"Expected 3 paths in wide rectangular grid but got {result}"
    
    def test_rectangular_grid_taller(self):
        """Test rectangular grid that's taller than it is wide."""
        obstacle_grid = [
            [0, 0, 0],
            [0, 1, 0],
            [0, 0, 0],
            [1, 0, 0],
            [0, 0, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result == 4, f"Expected 4 paths in tall rectangular grid but got {result}"
    
    # Performance and stress tests
    def test_large_grid_with_scattered_obstacles(self):
        """Test performance with larger grid and scattered obstacles."""
        size = 8
        obstacle_grid = [[0 for _ in range(size)] for _ in range(size)]
        # Add some scattered obstacles
        obstacle_grid[2][2] = 1
        obstacle_grid[3][5] = 1
        obstacle_grid[5][1] = 1
        obstacle_grid[6][6] = 1
        
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result > 0, f"Expected positive number of paths but got {result}"
        assert isinstance(result, int), f"Expected integer result but got {type(result)}"
    
    def test_grid_with_many_obstacles(self):
        """Test grid with many obstacles but still having valid paths."""
        obstacle_grid = [
            [0, 0, 0, 0, 0],
            [1, 1, 0, 1, 0],
            [0, 0, 0, 1, 0],
            [0, 1, 1, 1, 0],
            [0, 0, 0, 0, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result > 0, f"Expected positive number of paths but got {result}"
    
    # Type validation tests
    def test_return_type_is_integer(self):
        """Verify that the function returns an integer."""
        obstacle_grid = [[0, 0], [0, 0]]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert isinstance(result, int), f"Expected integer return type but got {type(result)}"
    
    def test_return_value_non_negative(self):
        """Verify that the function always returns a non-negative integer."""
        test_cases = [
            [[0, 0], [0, 0]],
            [[1, 0], [0, 0]],
            [[0, 0], [0, 1]],
            [[1, 1], [1, 1]],
            [[0]]
        ]
        
        for obstacle_grid in test_cases:
            result = self.solution.uniquePathsWithObstacles(obstacle_grid)
            assert result >= 0, f"Expected non-negative result but got {result} for grid {obstacle_grid}"


# Additional test class for specific algorithm verification
class TestUniquePathsIIAlgorithm:
    """
    Test class specifically for algorithm correctness and edge case validation.
    """
    
    def setup_method(self):
        """Setup method to create a fresh Solution instance for each test."""
        self.solution = Solution()
    
    def test_dynamic_programming_correctness(self):
        """Test that the DP solution correctly builds up the path count."""
        obstacle_grid = [
            [0, 0, 0],
            [0, 0, 0],
            [0, 0, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        # For 3x3 grid: paths = C(4,2) = 6
        assert result == 6, f"DP algorithm failed: expected 6 but got {result}"
    
    def test_obstacle_blocking_effect(self):
        """Test that obstacles properly block path calculations."""
        # Grid with obstacle that should reduce paths from 6 to 2
        obstacle_grid = [
            [0, 0, 0],
            [0, 1, 0],
            [0, 0, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result == 2, f"Obstacle blocking failed: expected 2 but got {result}"
    
    def test_first_row_initialization(self):
        """Test that first row is properly initialized with obstacles."""
        obstacle_grid = [
            [0, 1, 0, 0],
            [0, 0, 0, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        # Should be 1 because there is still a path going down and then right
        assert result == 1, f"First row initialization failed: expected 1 but got {result}"
    
    def test_first_column_initialization(self):
        """Test that first column is properly initialized with obstacles."""
        obstacle_grid = [
            [0, 0],
            [1, 0],
            [0, 0],
            [0, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        # Should be 1 because there is still a path going right and then down
        assert result == 1, f"First column initialization failed: expected 1 but got {result}"


if __name__ == "__main__":
    # Run the tests
    pytest.main([__file__, "-v", "--tb=short"])
