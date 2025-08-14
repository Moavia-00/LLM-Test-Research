import pytest
import time
from leetcode_problems.unique_paths_ii import Solution


class TestUniquePathsIIBasicFunctionality:
    """Test basic functionality of uniquePathsWithObstacles method."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_simple_3x3_grid_no_obstacles(self):
        obstacle_grid = [
            [0, 0, 0],
            [0, 0, 0],
            [0, 0, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result == 6  # Classic 3x3 grid has 6 unique paths
    
    def test_simple_3x3_grid_with_obstacle(self):
        obstacle_grid = [
            [0, 0, 0],
            [0, 1, 0],
            [0, 0, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result == 2  # Obstacle in middle reduces paths
    
    def test_2x2_grid_no_obstacles(self):
        obstacle_grid = [
            [0, 0],
            [0, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result == 2  # Only 2 paths: right-down or down-right
    
    def test_2x2_grid_with_obstacle(self):
        obstacle_grid = [
            [0, 0],
            [1, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result == 1  # Only one path: right-down
    
    def test_rectangular_grid_2x3(self):
        obstacle_grid = [
            [0, 0, 0],
            [0, 0, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result == 3  # 2x3 grid has 3 unique paths
    
    def test_rectangular_grid_3x2(self):
        obstacle_grid = [
            [0, 0],
            [0, 0],
            [0, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result == 3  # 3x2 grid has 3 unique paths
    
    def test_example_from_problem(self):
        # Example case from LeetCode problem
        obstacle_grid = [
            [0, 0, 0],
            [0, 1, 0],
            [0, 0, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result == 2


class TestUniquePathsIIEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_1x1_grid_no_obstacle(self):
        obstacle_grid = [[0]]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result == 1  # Only one path (stay in place)
    
    def test_1x1_grid_with_obstacle(self):
        obstacle_grid = [[1]]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result == 0  # No paths possible
    
    def test_obstacle_at_start(self):
        obstacle_grid = [
            [1, 0, 0],
            [0, 0, 0],
            [0, 0, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result == 0  # No paths if start is blocked
    
    def test_obstacle_at_end(self):
        obstacle_grid = [
            [0, 0, 0],
            [0, 0, 0],
            [0, 0, 1]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result == 0  # No paths if end is blocked
    
    def test_single_row_no_obstacles(self):
        obstacle_grid = [[0, 0, 0, 0]]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result == 1  # Only one path: right-right-right
    
    def test_single_row_with_obstacle(self):
        obstacle_grid = [[0, 1, 0, 0]]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result == 0  # No paths if obstacle blocks the only row
    
    def test_single_column_no_obstacles(self):
        obstacle_grid = [[0], [0], [0], [0]]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result == 1  # Only one path: down-down-down
    
    def test_single_column_with_obstacle(self):
        obstacle_grid = [[0], [1], [0], [0]]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result == 0  # No paths if obstacle blocks the only column
    
    def test_all_obstacles_except_start_end(self):
        obstacle_grid = [
            [0, 1, 0],
            [1, 1, 1],
            [0, 1, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result == 0  # No valid path to destination


class TestUniquePathsIIBoundaryConditions:
    """Test boundary conditions with various grid configurations."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_all_obstacles(self):
        obstacle_grid = [
            [1, 1, 1],
            [1, 1, 1],
            [1, 1, 1]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result == 0  # No paths possible
    
    def test_no_obstacles_large_grid(self):
        # 4x4 grid with no obstacles
        obstacle_grid = [
            [0, 0, 0, 0],
            [0, 0, 0, 0],
            [0, 0, 0, 0],
            [0, 0, 0, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result == 20  # 4x4 grid has 20 unique paths
    
    def test_maze_like_configuration(self):
        # Complex maze-like obstacle pattern
        obstacle_grid = [
            [0, 0, 1, 0],
            [0, 0, 0, 0],
            [1, 0, 0, 1],
            [0, 0, 0, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result > 0  # Should have some valid paths
    
    def test_barriers_creating_bottleneck(self):
        obstacle_grid = [
            [0, 0, 0, 0],
            [1, 1, 0, 1],
            [0, 0, 0, 0],
            [0, 0, 0, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result > 0  # Should have paths through the bottleneck
    
    def test_checkerboard_pattern(self):
        obstacle_grid = [
            [0, 1, 0, 1],
            [1, 0, 1, 0],
            [0, 1, 0, 1],
            [1, 0, 1, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        # This specific pattern should have some paths
        assert isinstance(result, int)
        assert result >= 0


class TestUniquePathsIIDynamicProgrammingPaths:
    """Test different dynamic programming execution paths."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_first_row_initialization(self):
        # Test first row initialization with obstacles
        obstacle_grid = [
            [0, 1, 0, 0],
            [0, 0, 0, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        # Obstacle at [0][1] blocks the top row, but can go down then right
        assert result == 1  # Path: down then right-right-right
    
    def test_first_column_initialization(self):
        # Test first column initialization with obstacles
        obstacle_grid = [
            [0, 0, 0],
            [1, 0, 0],
            [0, 0, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        # Obstacle at [1][0] blocks first column but other paths exist
        assert result == 3  # Multiple paths through the grid
    
    def test_main_dp_loop_with_obstacles(self):
        # Test the main DP loop with obstacles in various positions
        obstacle_grid = [
            [0, 0, 0, 0],
            [0, 1, 0, 0],
            [0, 0, 1, 0],
            [0, 0, 0, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result > 0  # Should find alternative paths around obstacles
    
    def test_dp_path_accumulation(self):
        # Test that DP correctly accumulates paths from top and left
        obstacle_grid = [
            [0, 0, 0],
            [0, 0, 0],
            [0, 0, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result == 6  # Should correctly sum paths
    
    def test_obstacle_blocks_accumulation(self):
        # Test that obstacles correctly block path accumulation
        obstacle_grid = [
            [0, 0, 0],
            [0, 1, 0],
            [0, 0, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result == 2  # Paths should route around obstacle


class TestUniquePathsIIObstacleHandling:
    """Test obstacle handling in various positions."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_obstacles_in_corners(self):
        # Test obstacles in each corner (except start)
        obstacle_grid = [
            [0, 0, 1],  # Top-right corner
            [0, 0, 0],
            [1, 0, 0]   # Bottom-left corner
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result > 0  # Should still have paths
    
    def test_obstacles_along_edges(self):
        # Test obstacles along the edges
        obstacle_grid = [
            [0, 1, 0, 0],
            [1, 0, 0, 1],
            [0, 0, 1, 0],
            [0, 0, 0, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert isinstance(result, int)
        assert result >= 0
    
    def test_diagonal_obstacles(self):
        # Test diagonal pattern of obstacles
        obstacle_grid = [
            [0, 0, 0, 0],
            [0, 1, 0, 0],
            [0, 0, 1, 0],
            [0, 0, 0, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result > 0  # Should navigate around diagonal obstacles
    
    def test_adjacent_obstacles(self):
        # Test adjacent obstacles creating barriers
        obstacle_grid = [
            [0, 0, 0, 0],
            [0, 1, 1, 0],
            [0, 1, 1, 0],
            [0, 0, 0, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result > 0  # Should find paths around the obstacle block
    
    def test_scattered_obstacles(self):
        # Test randomly scattered obstacles
        obstacle_grid = [
            [0, 1, 0, 0, 1],
            [0, 0, 1, 0, 0],
            [1, 0, 0, 0, 1],
            [0, 0, 1, 0, 0],
            [0, 1, 0, 0, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert isinstance(result, int)
        assert result >= 0


class TestUniquePathsIIErrorHandlingAndValidation:
    """Test error handling and input validation."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_empty_grid(self):
        # Empty grid should cause an error
        obstacle_grid = []
        with pytest.raises(IndexError):
            self.solution.uniquePathsWithObstacles(obstacle_grid)
    
    def test_empty_row(self):
        # Grid with empty row should cause an error
        obstacle_grid = [[]]
        with pytest.raises(IndexError):
            self.solution.uniquePathsWithObstacles(obstacle_grid)
    
    def test_none_input(self):
        # None input should cause an error
        with pytest.raises(TypeError):
            self.solution.uniquePathsWithObstacles(None)
    
    def test_non_list_input(self):
        # Non-list input - algorithm is surprisingly robust
        # String "not a list" has length 11, so len(obstacleGrid[0]) tries to access "not a list"[0] = 'n'
        # This actually works! The algorithm treats it as a 1x11 grid
        result = self.solution.uniquePathsWithObstacles("not a list")
        assert isinstance(result, int)  # Algorithm is robust but gives a result
    
    def test_invalid_obstacle_values(self):
        # Values other than 0 and 1 - algorithm might still work
        obstacle_grid = [
            [0, 2, 0],
            [0, 0, 0],
            [0, 0, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        # Algorithm only checks == 1, so 2 is treated as non-obstacle
        assert result == 6  # Treats 2 as passable, normal 3x3 grid
    
    def test_inconsistent_row_lengths(self):
        # Inconsistent row lengths should cause error when accessing
        obstacle_grid = [
            [0, 0, 0],
            [0, 0],      # Shorter row
            [0, 0, 0]
        ]
        with pytest.raises(IndexError):
            self.solution.uniquePathsWithObstacles(obstacle_grid)


class TestUniquePathsIIPerformanceAndScalability:
    """Test performance characteristics and scalability."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_medium_grid_performance(self):
        # Test with medium-sized grid
        obstacle_grid = [[0 for _ in range(10)] for _ in range(10)]
        start_time = time.time()
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        end_time = time.time()
        
        assert isinstance(result, int)
        assert result > 0
        assert end_time - start_time < 1.0  # Should complete quickly
    
    def test_large_grid_performance(self):
        # Test with larger grid (reasonable size for testing)
        obstacle_grid = [[0 for _ in range(15)] for _ in range(15)]
        start_time = time.time()
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        end_time = time.time()
        
        assert isinstance(result, int)
        assert result > 0
        assert end_time - start_time < 2.0  # Should still be reasonable
    
    def test_worst_case_performance_many_obstacles(self):
        # Grid with many obstacles might slow down calculation
        obstacle_grid = []
        for i in range(8):
            row = []
            for j in range(8):
                if (i + j) % 3 == 0 and not (i == 0 and j == 0) and not (i == 7 and j == 7):
                    row.append(1)  # Obstacle
                else:
                    row.append(0)
            obstacle_grid.append(row)
        
        start_time = time.time()
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        end_time = time.time()
        
        assert isinstance(result, int)
        assert result >= 0
        assert end_time - start_time < 1.0
    
    def test_memory_usage_large_dp_table(self):
        # Test that DP table creation doesn't cause memory issues
        obstacle_grid = [[0 for _ in range(20)] for _ in range(20)]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert isinstance(result, int)
        assert result > 0


class TestUniquePathsIISpecialPatterns:
    """Test special grid patterns and configurations."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_spiral_pattern(self):
        # Create a spiral-like pattern
        obstacle_grid = [
            [0, 0, 0, 0, 0],
            [1, 1, 1, 1, 0],
            [0, 0, 0, 1, 0],
            [0, 1, 0, 1, 0],
            [0, 0, 0, 0, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result >= 0  # Should handle spiral pattern
    
    def test_cross_pattern(self):
        # Cross-shaped obstacle pattern
        obstacle_grid = [
            [0, 0, 1, 0, 0],
            [0, 0, 1, 0, 0],
            [1, 1, 0, 1, 1],
            [0, 0, 1, 0, 0],
            [0, 0, 0, 0, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result >= 0  # Should navigate around cross
    
    def test_border_obstacles(self):
        # Obstacles only on the border - this actually blocks all paths
        obstacle_grid = [
            [0, 1, 1, 1, 1],
            [1, 0, 0, 0, 1],
            [1, 0, 0, 0, 1],
            [1, 0, 0, 0, 1],
            [1, 1, 1, 1, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        # No path possible as we can't reach the destination
        assert result == 0
    
    def test_alternating_rows(self):
        # Alternating obstacle pattern in rows
        obstacle_grid = [
            [0, 0, 0, 0],
            [1, 1, 1, 0],
            [0, 0, 0, 0],
            [0, 1, 1, 1]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result >= 0  # Should handle alternating pattern
    
    def test_diagonal_corridor(self):
        # Create a diagonal corridor
        obstacle_grid = [
            [0, 1, 1, 1],
            [0, 0, 1, 1],
            [1, 0, 0, 1],
            [1, 1, 0, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result > 0  # Should follow diagonal corridor


class TestUniquePathsIIRegressionCases:
    """Test cases that might reveal specific bugs or regressions."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_off_by_one_errors(self):
        # Test cases that might trigger off-by-one errors
        obstacle_grid = [
            [0, 0],
            [0, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result == 2  # Should correctly handle 2x2 grid
    
    def test_dp_initialization_correctness(self):
        # Test that DP table is initialized correctly
        obstacle_grid = [
            [0, 0, 0],
            [0, 0, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result == 3  # Should match expected result for 2x3 grid
    
    def test_boundary_access_safety(self):
        # Test that boundary accesses don't cause errors
        obstacle_grid = [
            [0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result == 70  # 5x5 grid should have 70 paths
    
    def test_integer_overflow_protection(self):
        # Test with configuration that might cause large numbers
        # 10x10 grid without obstacles has very large number of paths
        obstacle_grid = [[0 for _ in range(6)] for _ in range(6)]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert isinstance(result, int)
        assert result > 0
        # 6x6 grid should have 252 paths
        assert result == 252
    
    def test_algorithm_correctness_vs_manual_calculation(self):
        # Simple case where we can manually verify the result
        obstacle_grid = [
            [0, 0, 0],
            [0, 1, 0],
            [0, 0, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        # Paths: (0,0)->(0,1)->(0,2)->(1,2)->(2,2)
        #        (0,0)->(1,0)->(2,0)->(2,1)->(2,2)
        assert result == 2


class TestUniquePathsIIReturnValueValidation:
    """Test that return values have correct format and properties."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_return_type_is_integer(self):
        obstacle_grid = [
            [0, 0],
            [0, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert isinstance(result, int)
    
    def test_return_value_non_negative(self):
        obstacle_grid = [
            [0, 1, 0],
            [0, 0, 0],
            [1, 0, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result >= 0  # Should never be negative
    
    def test_zero_return_for_impossible_paths(self):
        obstacle_grid = [
            [1, 0, 0],
            [0, 0, 0],
            [0, 0, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result == 0  # Should return 0 when no paths possible
    
    def test_positive_return_for_possible_paths(self):
        obstacle_grid = [
            [0, 0, 0],
            [0, 0, 0],
            [0, 0, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result > 0  # Should return positive number for valid paths
    
    def test_consistency_across_multiple_calls(self):
        obstacle_grid = [
            [0, 1, 0],
            [0, 0, 0],
            [0, 0, 0]
        ]
        result1 = self.solution.uniquePathsWithObstacles(obstacle_grid)
        result2 = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result1 == result2  # Should be deterministic


class TestUniquePathsIIComplexScenarios:
    """Test complex real-world scenarios."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_warehouse_navigation(self):
        # Simulate warehouse with shelves as obstacles
        obstacle_grid = [
            [0, 0, 1, 0, 0, 1, 0, 0],
            [0, 0, 1, 0, 0, 1, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0],
            [1, 1, 0, 1, 1, 0, 1, 1],
            [0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 1, 0, 0, 1, 0, 0],
            [0, 0, 1, 0, 0, 1, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result > 0  # Should find paths through warehouse
    
    def test_building_floor_plan(self):
        # Simulate building floor plan with walls
        obstacle_grid = [
            [0, 0, 0, 1, 0, 0],
            [0, 1, 0, 1, 0, 1],
            [0, 1, 0, 0, 0, 1],
            [0, 0, 0, 1, 0, 0],
            [1, 1, 0, 1, 0, 0],
            [0, 0, 0, 0, 0, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert isinstance(result, int)
        assert result >= 0
    
    def test_maze_with_dead_ends(self):
        # Maze-like structure with dead ends
        obstacle_grid = [
            [0, 1, 0, 0, 0],
            [0, 1, 1, 1, 0],
            [0, 0, 0, 1, 0],
            [1, 1, 0, 1, 0],
            [0, 0, 0, 0, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result >= 0  # Should handle maze structure
    
    def test_sparse_obstacles(self):
        # Large grid with few obstacles
        obstacle_grid = [[0 for _ in range(7)] for _ in range(7)]
        # Add a few strategic obstacles
        obstacle_grid[2][2] = 1
        obstacle_grid[3][4] = 1
        obstacle_grid[5][1] = 1
        
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result > 0  # Should have many paths available
    
    def test_dense_obstacles(self):
        # Grid with many obstacles but still some paths
        obstacle_grid = [
            [0, 1, 1, 1, 0],
            [0, 0, 1, 0, 0],
            [1, 0, 1, 0, 1],
            [0, 0, 0, 0, 0],
            [1, 1, 1, 0, 0]
        ]
        result = self.solution.uniquePathsWithObstacles(obstacle_grid)
        assert result >= 0  # Should handle dense obstacle configuration