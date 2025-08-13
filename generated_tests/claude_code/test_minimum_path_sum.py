"""
Comprehensive pytest unit tests for minimum path sum implementation.
Tests the dynamic programming solution for finding minimum path sum in a grid.

Problem: Given a m x n grid filled with non-negative numbers, find a path from 
top left to bottom right, which minimizes the sum of all numbers along its path.
You can only move either down or right at any point in time.
"""

import pytest
import time
from typing import List
from leetcode_problems.minimum_path_sum import Solution


class TestSolutionInitialization:
    """Test the Solution class initialization."""
    
    def test_solution_creation(self):
        """Test Solution class can be instantiated."""
        solution = Solution()
        assert hasattr(solution, 'minPathSum')
        assert callable(solution.minPathSum)


class TestMinPathSumBasicCases:
    """Test basic functionality of minPathSum method."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_empty_grid(self):
        """Test minimum path sum with empty grid."""
        assert self.solution.minPathSum([]) == 0
    
    def test_none_grid(self):
        """Test minimum path sum with None grid."""
        assert self.solution.minPathSum(None) == 0
    
    def test_single_element_grid(self):
        """Test minimum path sum with single element grid."""
        grid = [[5]]
        assert self.solution.minPathSum(grid) == 5
    
    def test_single_row_grid(self):
        """Test minimum path sum with single row grid."""
        grid = [[1, 3, 1]]
        expected = 1 + 3 + 1  # Only one path: right -> right
        assert self.solution.minPathSum(grid) == expected
    
    def test_single_column_grid(self):
        """Test minimum path sum with single column grid."""
        grid = [[1], [5], [2]]
        expected = 1 + 5 + 2  # Only one path: down -> down
        assert self.solution.minPathSum(grid) == expected
    
    def test_2x2_grid_basic(self):
        """Test minimum path sum with 2x2 grid."""
        grid = [
            [1, 3],
            [1, 5]
        ]
        # Path 1: 1 -> 3 -> 5 = 9
        # Path 2: 1 -> 1 -> 5 = 7 (minimum)
        assert self.solution.minPathSum(grid) == 7
    
    def test_3x3_grid_example_1(self):
        """Test minimum path sum with 3x3 grid example."""
        grid = [
            [1, 3, 1],
            [1, 5, 1],
            [4, 2, 1]
        ]
        # Optimal path: 1 -> 3 -> 1 -> 1 -> 1 = 7
        assert self.solution.minPathSum(grid) == 7
    
    def test_3x3_grid_example_2(self):
        """Test minimum path sum with different 3x3 grid."""
        grid = [
            [1, 2, 3],
            [4, 5, 6],
            [7, 8, 9]
        ]
        # Optimal path: 1 -> 2 -> 3 -> 6 -> 9 = 21
        assert self.solution.minPathSum(grid) == 21


class TestMinPathSumEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_grid_with_zeros(self):
        """Test grid containing zero values."""
        grid = [
            [0, 1, 0],
            [1, 0, 1],
            [0, 1, 0]
        ]
        # Optimal path: 0 -> 1 -> 0 -> 1 -> 0 = 2
        assert self.solution.minPathSum(grid) == 2
    
    def test_grid_all_zeros(self):
        """Test grid with all zero values."""
        grid = [
            [0, 0, 0],
            [0, 0, 0]
        ]
        assert self.solution.minPathSum(grid) == 0
    
    def test_grid_all_same_values(self):
        """Test grid with all same non-zero values."""
        grid = [
            [5, 5, 5],
            [5, 5, 5],
            [5, 5, 5]
        ]
        # Any path will have same sum: 5 * 5 = 25 (5 moves total)
        assert self.solution.minPathSum(grid) == 25
    
    def test_large_values_grid(self):
        """Test grid with large values."""
        grid = [
            [1000, 999, 998],
            [997, 996, 995],
            [994, 993, 992]
        ]
        # Let's calculate the actual optimal path:
        # Path 1: 1000 -> 999 -> 998 -> 995 -> 992 = 4984
        # Path 2: 1000 -> 997 -> 996 -> 995 -> 992 = 4980
        # Path 3: 1000 -> 997 -> 994 -> 993 -> 992 = 4976 (optimal)
        assert self.solution.minPathSum(grid) == 4976
    
    def test_ascending_values_grid(self):
        """Test grid with ascending values."""
        grid = [
            [1, 2, 3],
            [4, 5, 6]
        ]
        # Path 1: 1 -> 2 -> 3 -> 6 = 12
        # Path 2: 1 -> 4 -> 5 -> 6 = 16
        assert self.solution.minPathSum(grid) == 12
    
    def test_descending_values_grid(self):
        """Test grid with descending values."""
        grid = [
            [9, 8, 7],
            [6, 5, 4]
        ]
        # Path 1: 9 -> 8 -> 7 -> 4 = 28
        # Path 2: 9 -> 6 -> 5 -> 4 = 24 (minimum)
        assert self.solution.minPathSum(grid) == 24


class TestMinPathSumRectangularGrids:
    """Test grids with different rectangular dimensions."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_wide_grid_2x5(self):
        """Test wide grid (2 rows, 5 columns)."""
        grid = [
            [1, 2, 3, 4, 5],
            [6, 7, 8, 9, 10]
        ]
        # Optimal path: 1 -> 2 -> 3 -> 4 -> 5 -> 10 = 25
        assert self.solution.minPathSum(grid) == 25
    
    def test_tall_grid_5x2(self):
        """Test tall grid (5 rows, 2 columns)."""
        grid = [
            [1, 6],
            [2, 7],
            [3, 8],
            [4, 9],
            [5, 10]
        ]
        # Optimal path: 1 -> 2 -> 3 -> 4 -> 5 -> 10 = 25
        assert self.solution.minPathSum(grid) == 25
    
    def test_rectangular_grid_3x4(self):
        """Test rectangular grid (3 rows, 4 columns)."""
        grid = [
            [1, 3, 1, 2],
            [1, 5, 1, 3],
            [4, 2, 1, 1]
        ]
        # Multiple paths possible, algorithm should find minimum
        result = self.solution.minPathSum(grid)
        assert isinstance(result, int)
        assert result > 0
    
    def test_rectangular_grid_4x3(self):
        """Test rectangular grid (4 rows, 3 columns)."""
        grid = [
            [1, 1, 4],
            [3, 5, 2],
            [1, 1, 1],
            [2, 3, 1]
        ]
        # Multiple paths possible, algorithm should find minimum
        result = self.solution.minPathSum(grid)
        assert isinstance(result, int)
        assert result > 0


class TestMinPathSumPathVerification:
    """Test specific path calculations and verifications."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_forced_right_path(self):
        """Test grid that forces mostly rightward movement."""
        grid = [
            [1, 1, 1, 1],
            [100, 100, 100, 1]
        ]
        # Optimal: 1 -> 1 -> 1 -> 1 -> 1 = 5
        assert self.solution.minPathSum(grid) == 5
    
    def test_forced_down_path(self):
        """Test grid that forces mostly downward movement."""
        grid = [
            [1, 100],
            [1, 100],
            [1, 100],
            [1, 1]
        ]
        # Optimal: 1 -> 1 -> 1 -> 1 -> 1 = 5
        assert self.solution.minPathSum(grid) == 5
    
    def test_diagonal_preference(self):
        """Test grid where diagonal-like movement is optimal."""
        grid = [
            [1, 5, 1],
            [5, 1, 5],
            [1, 5, 1]
        ]
        # Optimal: 1 -> 5 -> 1 -> 5 -> 1 = 13
        assert self.solution.minPathSum(grid) == 13
    
    def test_alternating_pattern(self):
        """Test grid with alternating high/low values."""
        grid = [
            [1, 10, 1, 10],
            [10, 1, 10, 1],
            [1, 10, 1, 10]
        ]
        # Should find path avoiding high values where possible
        result = self.solution.minPathSum(grid)
        assert result < 50  # Much less than sum of all high values


class TestMinPathSumCornerCases:
    """Test corner cases and boundary conditions."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_minimum_possible_values(self):
        """Test grid with minimum possible values (all 0s and 1s)."""
        grid = [
            [0, 1, 0],
            [1, 0, 1],
            [0, 1, 0]
        ]
        result = self.solution.minPathSum(grid)
        assert result >= 0
        assert result <= 5  # Maximum possible with this grid
    
    def test_maximum_single_cell_value(self):
        """Test with large single cell value."""
        grid = [[999999]]
        assert self.solution.minPathSum(grid) == 999999
    
    def test_very_small_grid_variations(self):
        """Test various very small grid configurations."""
        # 1x2 grid
        grid_1x2 = [[3, 7]]
        assert self.solution.minPathSum(grid_1x2) == 10
        
        # 2x1 grid
        grid_2x1 = [[3], [7]]
        assert self.solution.minPathSum(grid_2x1) == 10
        
        # 2x2 all different values
        grid_2x2 = [[1, 4], [2, 3]]
        # Path 1: 1 -> 4 -> 3 = 8
        # Path 2: 1 -> 2 -> 3 = 6 (minimum)
        assert self.solution.minPathSum(grid_2x2) == 6


class TestMinPathSumDataIntegrity:
    """Test data integrity and immutability."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_original_grid_unchanged(self):
        """Test that original grid is not modified."""
        original_grid = [
            [1, 3, 1],
            [1, 5, 1],
            [4, 2, 1]
        ]
        grid_copy = [row[:] for row in original_grid]
        
        result = self.solution.minPathSum(original_grid)
        
        # Verify grid wasn't modified
        assert original_grid == grid_copy
        assert result == 7
    
    def test_multiple_calls_same_grid(self):
        """Test multiple calls with same grid produce same result."""
        grid = [
            [1, 2, 3],
            [4, 5, 6]
        ]
        
        result1 = self.solution.minPathSum(grid)
        result2 = self.solution.minPathSum(grid)
        result3 = self.solution.minPathSum(grid)
        
        assert result1 == result2 == result3
    
    def test_different_instances_same_result(self):
        """Test different Solution instances produce same result."""
        grid = [
            [1, 3, 1],
            [1, 5, 1],
            [4, 2, 1]
        ]
        
        solution1 = Solution()
        solution2 = Solution()
        
        result1 = solution1.minPathSum(grid)
        result2 = solution2.minPathSum(grid)
        
        assert result1 == result2 == 7


class TestMinPathSumPerformanceAndScalability:
    """Test performance characteristics and scalability."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def create_uniform_grid(self, rows: int, cols: int, value: int = 1) -> List[List[int]]:
        """Create a uniform grid with specified dimensions and value."""
        return [[value for _ in range(cols)] for _ in range(rows)]
    
    def create_ascending_grid(self, rows: int, cols: int) -> List[List[int]]:
        """Create a grid with ascending values."""
        grid = []
        value = 1
        for i in range(rows):
            row = []
            for j in range(cols):
                row.append(value)
                value += 1
            grid.append(row)
        return grid
    
    def test_medium_grid_performance(self):
        """Test performance with medium-sized grid."""
        grid = self.create_uniform_grid(10, 10, 1)
        
        start_time = time.time()
        result = self.solution.minPathSum(grid)
        end_time = time.time()
        
        # Should complete quickly
        assert end_time - start_time < 0.1  # Less than 100ms
        # For uniform grid of 1s, result should be rows + cols - 1
        assert result == 10 + 10 - 1
    
    def test_large_grid_scalability(self):
        """Test scalability with larger grid."""
        grid = self.create_uniform_grid(50, 50, 1)
        
        start_time = time.time()
        result = self.solution.minPathSum(grid)
        end_time = time.time()
        
        # Should still complete reasonably quickly
        assert end_time - start_time < 1.0  # Less than 1 second
        assert result == 50 + 50 - 1
    
    def test_rectangular_performance_comparison(self):
        """Test performance with different rectangular dimensions."""
        # Wide grid
        wide_grid = self.create_uniform_grid(5, 20, 1)
        start_time = time.time()
        wide_result = self.solution.minPathSum(wide_grid)
        wide_time = time.time() - start_time
        
        # Tall grid
        tall_grid = self.create_uniform_grid(20, 5, 1)
        start_time = time.time()
        tall_result = self.solution.minPathSum(tall_grid)
        tall_time = time.time() - start_time
        
        # Results should be the same for same total path length
        assert wide_result == tall_result == 5 + 20 - 1
        # Both should complete quickly
        assert wide_time < 0.1 and tall_time < 0.1
    
    @pytest.mark.parametrize("size", [5, 10, 15])
    def test_scalability_square_grids(self, size):
        """Test scalability with different square grid sizes."""
        grid = self.create_uniform_grid(size, size, 1)
        
        start_time = time.time()
        result = self.solution.minPathSum(grid)
        end_time = time.time()
        
        # Verify correct result
        expected = size + size - 1  # For uniform grid of 1s
        assert result == expected
        
        # Should scale reasonably
        assert end_time - start_time < 0.5  # Less than 500ms


class TestMinPathSumErrorHandlingAndRobustness:
    """Test error handling and robustness."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_empty_list_input(self):
        """Test with empty list input."""
        assert self.solution.minPathSum([]) == 0
    
    def test_none_input(self):
        """Test with None input."""
        assert self.solution.minPathSum(None) == 0
    
    def test_list_with_empty_rows(self):
        """Test grid with empty rows (malformed input)."""
        # This tests robustness, though such input violates problem constraints
        try:
            result = self.solution.minPathSum([[]])
            # If it doesn't crash, result should be reasonable
            assert isinstance(result, int)
        except (IndexError, TypeError):
            # It's acceptable for malformed input to raise an exception
            pass
    
    def test_consistent_results_repeated_calls(self):
        """Test that repeated calls give consistent results."""
        test_grids = [
            [[1, 2], [3, 4]],
            [[5]],
            [[1, 1, 1], [1, 1, 1]],
            [[9, 8, 7], [6, 5, 4], [3, 2, 1]]
        ]
        
        for grid in test_grids:
            results = []
            for _ in range(5):  # Call 5 times
                results.append(self.solution.minPathSum(grid))
            
            # All results should be identical
            assert len(set(results)) == 1, f"Inconsistent results for grid {grid}: {results}"


class TestMinPathSumComplexScenarios:
    """Test complex scenarios and real-world-like cases."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_checkerboard_pattern(self):
        """Test grid with checkerboard pattern."""
        grid = [
            [1, 2, 1, 2],
            [2, 1, 2, 1],
            [1, 2, 1, 2],
            [2, 1, 2, 1]
        ]
        result = self.solution.minPathSum(grid)
        assert isinstance(result, int)
        assert result > 0
    
    def test_spiral_increasing_values(self):
        """Test grid with spiral-like increasing values."""
        grid = [
            [1,  2,  3,  4],
            [12, 13, 14, 5],
            [11, 16, 15, 6],
            [10, 9,  8,  7]
        ]
        result = self.solution.minPathSum(grid)
        assert isinstance(result, int)
        assert result > 0
    
    def test_mountain_like_values(self):
        """Test grid with mountain-like value distribution."""
        grid = [
            [1,  2,  3,  2,  1],
            [2,  4,  6,  4,  2],
            [3,  6,  9,  6,  3],
            [2,  4,  6,  4,  2],
            [1,  2,  3,  2,  1]
        ]
        result = self.solution.minPathSum(grid)
        assert isinstance(result, int)
        # Should find path avoiding high center values
        assert result < 30  # Much less than going through center
    
    def test_random_like_values(self):
        """Test grid with pseudo-random values."""
        grid = [
            [7,  3,  8,  1,  9],
            [2,  6,  4,  5,  8],
            [9,  1,  7,  3,  2],
            [4,  8,  2,  6,  1],
            [3,  5,  9,  4,  7]
        ]
        result = self.solution.minPathSum(grid)
        assert isinstance(result, int)
        assert result > 0
        # Result should be reasonable (not too high or too low)
        assert 10 <= result <= 50


if __name__ == "__main__":
    pytest.main([__file__, "-v"])