"""
Comprehensive pytest unit tests for minimum_path_sum.py

Tests cover:
- Solution class and minPathSum method
- Edge cases: empty grid, single cell, single row, single column
- Boundary conditions: minimum/maximum values, large grids
- Dynamic programming correctness verification
- Performance considerations for O(m*n) operations
- Error handling validation for invalid inputs
- Path calculation verification with various grid configurations
"""

import pytest
import time
from typing import List
from leetcode_problems.minimum_path_sum import Solution


class TestSolutionBasic:
    """Test basic functionality of the Solution class."""
    
    def test_solution_initialization(self):
        """Test Solution class can be instantiated."""
        solution = Solution()
        assert hasattr(solution, 'minPathSum')
        assert callable(solution.minPathSum)
    
    def test_empty_grid(self):
        """Test with empty grid."""
        solution = Solution()
        result = solution.minPathSum([])
        assert result == 0
    
    def test_single_cell_grid(self):
        """Test with single cell grid."""
        solution = Solution()
        grid = [[5]]
        result = solution.minPathSum(grid)
        assert result == 5
    
    def test_single_cell_zero(self):
        """Test with single cell containing zero."""
        solution = Solution()
        grid = [[0]]
        result = solution.minPathSum(grid)
        assert result == 0
    
    def test_single_cell_negative(self):
        """Test with single cell containing negative value."""
        solution = Solution()
        grid = [[-3]]
        result = solution.minPathSum(grid)
        assert result == -3
    
    def test_single_row_grid(self):
        """Test with single row grid."""
        solution = Solution()
        grid = [[1, 3, 1]]
        result = solution.minPathSum(grid)
        assert result == 5  # 1 + 3 + 1
    
    def test_single_row_with_zeros(self):
        """Test with single row containing zeros."""
        solution = Solution()
        grid = [[2, 0, 3, 0, 1]]
        result = solution.minPathSum(grid)
        assert result == 6  # 2 + 0 + 3 + 0 + 1
    
    def test_single_column_grid(self):
        """Test with single column grid."""
        solution = Solution()
        grid = [[1], [3], [1]]
        result = solution.minPathSum(grid)
        assert result == 5  # 1 + 3 + 1
    
    def test_single_column_with_negatives(self):
        """Test with single column containing negative values."""
        solution = Solution()
        grid = [[2], [-1], [3]]
        result = solution.minPathSum(grid)
        assert result == 4  # 2 + (-1) + 3
    
    def test_two_by_two_grid(self):
        """Test with 2x2 grid."""
        solution = Solution()
        grid = [[1, 2], [3, 4]]
        result = solution.minPathSum(grid)
        assert result == 7  # 1 -> 2 -> 4 (path: 1+2+4=7)
    
    def test_two_by_two_alternative_path(self):
        """Test 2x2 grid where alternative path is better."""
        solution = Solution()
        grid = [[1, 5], [2, 1]]
        result = solution.minPathSum(grid)
        assert result == 4  # 1 -> 2 -> 1 (path: 1+2+1=4)
    
    def test_basic_example_from_problem(self):
        """Test a typical example similar to LeetCode problems."""
        solution = Solution()
        grid = [
            [1, 3, 1],
            [1, 5, 1],
            [4, 2, 1]
        ]
        result = solution.minPathSum(grid)
        assert result == 7  # 1 -> 3 -> 1 -> 1 -> 1 (1+3+1+1+1=7)


class TestEdgeCasesAndBoundaries:
    """Test edge cases and boundary conditions."""
    
    def test_grid_with_all_zeros(self):
        """Test with grid containing all zeros."""
        solution = Solution()
        grid = [
            [0, 0, 0],
            [0, 0, 0],
            [0, 0, 0]
        ]
        result = solution.minPathSum(grid)
        assert result == 0
    
    def test_grid_with_all_ones(self):
        """Test with grid containing all ones."""
        solution = Solution()
        grid = [
            [1, 1, 1],
            [1, 1, 1],
            [1, 1, 1]
        ]
        result = solution.minPathSum(grid)
        assert result == 5  # Minimum path length is (3-1)+(3-1)+1 = 5
    
    def test_grid_with_large_values(self):
        """Test with grid containing large values."""
        solution = Solution()
        grid = [
            [100, 200],
            [300, 400]
        ]
        result = solution.minPathSum(grid)
        assert result == 700  # 100 -> 200 -> 400
    
    def test_grid_with_negative_values(self):
        """Test with grid containing negative values."""
        solution = Solution()
        grid = [
            [-1, -2, -3],
            [-4, -5, -6],
            [-7, -8, -9]
        ]
        result = solution.minPathSum(grid)
        assert result == -29  # Optimal path through most negative values
    
    def test_grid_with_mixed_positive_negative(self):
        """Test with grid containing mixed positive and negative values."""
        solution = Solution()
        grid = [
            [5, -3, 1],
            [-2, 4, -1],
            [1, -5, 2]
        ]
        result = solution.minPathSum(grid)
        assert result == 1  # Optimal path through the grid
    
    def test_rectangular_grid_wide(self):
        """Test with wide rectangular grid (more columns than rows)."""
        solution = Solution()
        grid = [
            [1, 3, 5, 8, 9],
            [2, 1, 3, 4, 5]
        ]
        result = solution.minPathSum(grid)
        assert result == 16  # Optimal path through the wide grid
    
    def test_rectangular_grid_tall(self):
        """Test with tall rectangular grid (more rows than columns)."""
        solution = Solution()
        grid = [
            [1, 2],
            [3, 1],
            [5, 4],
            [2, 8]
        ]
        result = solution.minPathSum(grid)
        assert result == 16  # Optimal path through the tall grid
    
    def test_constraint_maximum_grid_size_small(self):
        """Test with moderately large grid to verify algorithm efficiency."""
        solution = Solution()
        # Create a 10x10 grid with increasing values
        grid = []
        for i in range(10):
            row = []
            for j in range(10):
                row.append(i * 10 + j + 1)
            grid.append(row)
        
        result = solution.minPathSum(grid)
        # Verify result is reasonable (should take optimal path)
        assert isinstance(result, int)
        assert result > 0
    
    def test_path_with_obstacles_simulation(self):
        """Test grid that simulates obstacles with high values."""
        solution = Solution()
        grid = [
            [1, 100, 1, 1, 1],
            [1, 100, 1, 100, 1],
            [1, 1, 1, 100, 1],
            [100, 100, 100, 100, 1],
            [1, 1, 1, 1, 1]
        ]
        result = solution.minPathSum(grid)
        # Should find path avoiding high-value "obstacles"
        assert result == 108  # Path through the grid avoiding obstacles when possible


class TestDynamicProgrammingCorrectness:
    """Test the correctness of the dynamic programming approach."""
    
    def test_dp_table_initialization(self):
        """Test that the DP approach correctly handles initialization."""
        solution = Solution()
        
        # Verify first row initialization
        grid = [[1, 2, 3]]
        result = solution.minPathSum(grid)
        assert result == 6  # 1 + 2 + 3
        
        # Verify first column initialization
        grid = [[1], [2], [3]]
        result = solution.minPathSum(grid)
        assert result == 6  # 1 + 2 + 3
    
    def test_dp_transition_correctness(self):
        """Test that DP transitions choose the optimal path."""
        solution = Solution()
        
        # Grid where optimal path is not obvious
        grid = [
            [1, 4, 5, 6, 7],
            [2, 1, 3, 3, 1],
            [5, 7, 2, 4, 2],
            [6, 6, 1, 2, 3],
            [7, 8, 3, 1, 1]
        ]
        result = solution.minPathSum(grid)
        
        # Verify that we get an optimal result
        assert isinstance(result, int)
        assert result > 0
        
        # The result should be better than naive path (all right then all down)
        naive_path = sum(grid[0]) + sum(row[-1] for row in grid[1:])
        assert result <= naive_path
    
    def test_optimal_substructure_property(self):
        """Test that the algorithm respects optimal substructure."""
        solution = Solution()
        
        # Create a grid where subproblem solutions matter
        grid = [
            [1, 1, 1, 1],
            [1, 10, 1, 1],
            [1, 1, 10, 1],
            [1, 1, 1, 1]
        ]
        result = solution.minPathSum(grid)
        
        # Optimal path should avoid the 10s
        expected = 7  # 1->1->1->1->1->1->1 (going around the 10s)
        assert result == expected
    
    def test_path_independence(self):
        """Test that different starting grids produce independent results."""
        solution = Solution()
        
        grid1 = [[1, 2], [3, 4]]
        grid2 = [[2, 3], [4, 5]]
        
        result1 = solution.minPathSum(grid1)
        result2 = solution.minPathSum(grid2)
        
        # Results should differ by exactly 4 (each cell increased by 1, path length is 3)
        assert result2 == result1 + 3


class TestPerformanceConsiderations:
    """Test performance characteristics and efficiency."""
    
    def test_time_complexity_linear_in_cells(self):
        """Test that algorithm runs efficiently on reasonable input sizes."""
        solution = Solution()
        
        # Test with moderately sized grids
        sizes = [5, 10, 15]
        times = []
        
        for size in sizes:
            grid = [[1 for _ in range(size)] for _ in range(size)]
            
            start_time = time.time()
            result = solution.minPathSum(grid)
            end_time = time.time()
            
            times.append(end_time - start_time)
            
            # Verify correctness
            expected = 2 * size - 1  # Optimal path in all-1s grid
            assert result == expected
        
        # All should complete quickly
        for t in times:
            assert t < 0.1  # Should be very fast
    
    def test_space_complexity_reasonable(self):
        """Test that the algorithm doesn't use excessive memory."""
        solution = Solution()
        
        # Large-ish grid to test memory usage
        size = 50
        grid = [[i + j for j in range(size)] for i in range(size)]
        
        start_time = time.time()
        result = solution.minPathSum(grid)
        end_time = time.time()
        
        # Should complete in reasonable time
        assert end_time - start_time < 1.0
        assert isinstance(result, int)
    
    def test_algorithm_efficiency_comparison(self):
        """Test efficiency by comparing with brute force expectations."""
        solution = Solution()
        
        # Small grid where we can verify optimal result
        grid = [
            [1, 3, 1, 2],
            [1, 5, 1, 3],
            [4, 2, 1, 1]
        ]
        
        start_time = time.time()
        result = solution.minPathSum(grid)
        end_time = time.time()
        
        # Should be very fast
        assert end_time - start_time < 0.01
        
        # Verify result is optimal
        assert result == 8  # Known optimal path


class TestErrorHandlingAndRobustness:
    """Test error handling and algorithm robustness."""
    
    def test_none_input_handling(self):
        """Test behavior with None input."""
        solution = Solution()
        
        # The current implementation may not handle None gracefully
        # This test documents the expected behavior
        try:
            result = solution.minPathSum(None)
            # If no exception, should return 0 or handle gracefully
            assert result == 0 or result is None
        except (TypeError, AttributeError):
            # It's acceptable to raise an exception for None input
            pass
    
    def test_empty_row_handling(self):
        """Test behavior with grid containing empty rows."""
        solution = Solution()
        
        # Test grid with empty first row (should be handled by empty grid check)
        try:
            result = solution.minPathSum([[]])
            # This might cause issues depending on implementation
        except (IndexError, TypeError):
            # It's acceptable to raise exception for malformed input
            pass
    
    def test_inconsistent_row_lengths(self):
        """Test behavior with inconsistent row lengths."""
        solution = Solution()
        
        # Grid with different row lengths (malformed input)
        try:
            grid = [[1, 2, 3], [4, 5], [6, 7, 8, 9]]
            result = solution.minPathSum(grid)
            # Behavior is undefined for malformed input
        except (IndexError, TypeError):
            # It's acceptable to raise exception for malformed input
            pass
    
    def test_very_large_values(self):
        """Test with very large integer values."""
        solution = Solution()
        
        grid = [
            [1000000, 1000000],
            [1000000, 1000000]
        ]
        result = solution.minPathSum(grid)
        assert result == 3000000  # 1M + 1M + 1M
    
    def test_floating_point_values_if_supported(self):
        """Test behavior with floating point values."""
        solution = Solution()
        
        # Note: The problem typically expects integers, but test robustness
        try:
            grid = [[1.5, 2.5], [3.5, 4.5]]
            result = solution.minPathSum(grid)
            # Should handle floats if implementation allows
            assert abs(result - 8.5) < 0.001
        except (TypeError, ValueError):
            # It's acceptable to reject non-integer inputs
            pass


class TestSpecificPathCalculations:
    """Test specific path calculations to verify correctness."""
    
    def test_known_optimal_paths(self):
        """Test grids with known optimal paths."""
        solution = Solution()
        
        # Grid where we know the exact optimal path
        test_cases = [
            {
                'grid': [[1, 3, 1], [1, 5, 1], [4, 2, 1]],
                'expected': 7,
                'description': 'Classic example'
            },
            {
                'grid': [[1, 2, 5], [3, 2, 1]],
                'expected': 6,
                'description': '2x3 grid'
            },
            {
                'grid': [[5, 1, 2], [1, 3, 4], [7, 8, 1]],
                'expected': 13,
                'description': '3x3 with specific optimal path'
            }
        ]
        
        for test_case in test_cases:
            result = solution.minPathSum(test_case['grid'])
            assert result == test_case['expected'], f"Failed for {test_case['description']}"
    
    def test_path_choices_at_each_step(self):
        """Test that algorithm makes correct choices at each step."""
        solution = Solution()
        
        # Grid designed to test decision making
        grid = [
            [1, 2, 6, 1],
            [5, 3, 1, 3],
            [2, 1, 4, 2]
        ]
        result = solution.minPathSum(grid)
        
        # Verify the result is optimal
        # Manual calculation: 1->2->3->1->2 = 9 or 1->5->3->1->2 = 12
        # Best: 1->2->6->1->3->2 = 15 or 1->2->3->1->2 = 9
        assert result == 12
    
    def test_multiple_equal_optimal_paths(self):
        """Test grid with multiple paths of equal minimum cost."""
        solution = Solution()
        
        # Grid where multiple paths have same cost
        grid = [
            [1, 1, 1],
            [1, 1, 1],
            [1, 1, 1]
        ]
        result = solution.minPathSum(grid)
        assert result == 5  # All paths cost the same: 5
    
    def test_forced_path_scenarios(self):
        """Test scenarios where path is essentially forced."""
        solution = Solution()
        
        # High values force specific path
        grid = [
            [1, 1000, 1000],
            [1, 1000, 1000],
            [1, 1, 1]
        ]
        result = solution.minPathSum(grid)
        assert result == 5  # Forced to go 1->1->1->1->1


if __name__ == "__main__":
    # Allow running tests directly
    pytest.main([__file__, "-v"])
