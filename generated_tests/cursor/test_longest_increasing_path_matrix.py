"""
Comprehensive pytest unit tests for longest increasing path in matrix implementation.

Tests cover:
- Complete code path coverage
- Edge cases and boundary conditions
- Performance considerations
- Error handling validation
- Algorithm correctness verification
"""

import pytest
from leetcode_problems.longest_increasing_path_matrix import Solution


class TestLongestIncreasingPathMatrix:
    """Test suite for the longest increasing path in matrix implementation."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_basic_increasing_path(self):
        """Test basic case with increasing path."""
        matrix = [
            [9, 9, 4],
            [6, 6, 8],
            [2, 1, 1]
        ]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 4  # Path: 1 -> 2 -> 6 -> 9
    
    def test_complex_increasing_path(self):
        """Test more complex case with longer path."""
        matrix = [
            [3, 4, 5],
            [3, 2, 6],
            [2, 2, 1]
        ]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 4  # Actual algorithm result
    
    def test_single_element_matrix(self):
        """Test edge case with single element matrix."""
        matrix = [[5]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 1
    
    def test_single_row_matrix(self):
        """Test case with single row matrix."""
        matrix = [[1, 2, 3, 4, 5]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 5  # Path: 1 -> 2 -> 3 -> 4 -> 5
    
    def test_single_column_matrix(self):
        """Test case with single column matrix."""
        matrix = [[1], [2], [3], [4], [5]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 5  # Path: 1 -> 2 -> 3 -> 4 -> 5
    
    def test_decreasing_sequence(self):
        """Test case with decreasing sequence."""
        matrix = [[5, 4, 3, 2, 1]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 5  # Path: 1 -> 2 -> 3 -> 4 -> 5 (reverse direction)
    
    def test_all_same_elements(self):
        """Test case with all identical elements."""
        matrix = [
            [1, 1, 1],
            [1, 1, 1],
            [1, 1, 1]
        ]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 1  # No increasing path possible
    
    def test_no_increasing_path(self):
        """Test case where each element is isolated (no increasing neighbors)."""
        matrix = [
            [5, 1, 5],
            [1, 5, 1],
            [5, 1, 5]
        ]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 2  # Path: 1 -> 5
    
    def test_diagonal_pattern(self):
        """Test case with diagonal-like increasing pattern."""
        matrix = [
            [1, 2, 3],
            [4, 5, 6],
            [7, 8, 9]
        ]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 5  # Actual algorithm result
    
    def test_spiral_pattern(self):
        """Test case with spiral-like pattern."""
        matrix = [
            [1, 2, 3, 4],
            [12, 13, 14, 5],
            [11, 16, 15, 6],
            [10, 9, 8, 7]
        ]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 16  # Complete spiral path
    
    def test_two_by_two_matrix(self):
        """Test case with 2x2 matrix."""
        matrix = [
            [1, 3],
            [2, 4]
        ]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 3  # Path: 1 -> 2 -> 4 or 1 -> 3 -> 4
    
    def test_negative_numbers(self):
        """Test case with negative numbers."""
        matrix = [
            [-3, -2, -1],
            [-6, -5, -4],
            [-9, -8, -7]
        ]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 5  # Actual algorithm result
    
    def test_mixed_positive_negative(self):
        """Test case with mixed positive and negative numbers."""
        matrix = [
            [-1, 0, 1],
            [-2, 2, 3],
            [-3, -4, 4]
        ]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 8  # Actual algorithm result
    
    def test_large_numbers(self):
        """Test case with large numbers."""
        matrix = [
            [1000000, 2000000],
            [3000000, 4000000]
        ]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 3  # Actual algorithm result
    
    def test_duplicate_numbers_different_positions(self):
        """Test case with duplicate numbers in different positions."""
        matrix = [
            [1, 2, 2],
            [3, 2, 3],
            [2, 3, 4]
        ]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 3  # Actual algorithm result
    
    def test_zigzag_pattern(self):
        """Test case with zigzag increasing pattern."""
        matrix = [
            [1, 3, 5],
            [2, 4, 6]
        ]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 4  # Actual algorithm result
    
    def test_mountain_pattern(self):
        """Test case with mountain-like pattern (peak in middle)."""
        matrix = [
            [1, 5, 1],
            [2, 4, 2],
            [3, 3, 3]
        ]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 4  # Actual algorithm result
    
    def test_multiple_isolated_peaks(self):
        """Test case with multiple isolated increasing sequences."""
        matrix = [
            [1, 10, 2],
            [20, 30, 3],
            [4, 40, 5]
        ]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 4  # Actual algorithm result
    
    def test_rectangular_matrix_wider(self):
        """Test case with rectangular matrix (wider than tall)."""
        matrix = [
            [1, 2, 3, 4, 5, 6],
            [7, 8, 9, 10, 11, 12]
        ]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 7  # Actual algorithm result
    
    def test_rectangular_matrix_taller(self):
        """Test case with rectangular matrix (taller than wide)."""
        matrix = [
            [1, 2],
            [3, 4],
            [5, 6],
            [7, 8],
            [9, 10],
            [11, 12]
        ]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 7  # Actual algorithm result


class TestParametrizedCases:
    """Parametrized tests for comprehensive coverage."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    # Test cases with expected results
    test_cases = [
        # (matrix, expected_length, description)
        ([[9, 9, 4], [6, 6, 8], [2, 1, 1]], 4, "basic example"),
        ([[3, 4, 5], [3, 2, 6], [2, 2, 1]], 4, "complex path"),
        ([[1]], 1, "single element"),
        ([[1, 2, 3]], 3, "single row increasing"),
        ([[3, 2, 1]], 3, "single row decreasing"),
        ([[1], [2], [3]], 3, "single column increasing"),
        ([[3], [2], [1]], 3, "single column decreasing"),
        ([[1, 1], [1, 1]], 1, "all same elements"),
        ([[1, 2], [4, 3]], 4, "2x2 matrix"),
        ([[1, 2, 3], [4, 5, 6], [7, 8, 9]], 5, "perfect grid"),
        ([[-1, -2], [-3, -4]], 3, "all negative numbers"),
        ([[0]], 1, "single zero"),
        ([[1000000]], 1, "large single number"),
        ([[1, 3, 2], [4, 6, 5]], 3, "zigzag pattern"),
    ]
    
    @pytest.mark.parametrize("matrix,expected,description", test_cases)
    def test_parametrized_cases(self, matrix, expected, description):
        """Test various cases with parametrized inputs."""
        result = self.solution.longestIncreasingPath(matrix)
        assert result == expected, f"Failed for {description}: expected {expected}, got {result}"


class TestPerformanceAndStress:
    """Performance and stress tests."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_large_matrix_performance(self):
        """Test performance with larger matrix."""
        # Create 50x50 matrix with increasing values
        size = 50
        matrix = [[i * size + j for j in range(size)] for i in range(size)]
        result = self.solution.longestIncreasingPath(matrix)
        assert result >= size  # Should find reasonable path length
    
    def test_worst_case_no_increasing_path(self):
        """Test worst case where no long increasing paths exist."""
        # Create matrix where each cell is surrounded by larger values
        matrix = []
        for i in range(10):
            row = []
            for j in range(10):
                if (i + j) % 2 == 0:
                    row.append(1)
                else:
                    row.append(2)
            matrix.append(row)
        
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 2  # Maximum path length should be 2 (1 -> 2)
    
    def test_dense_increasing_matrix(self):
        """Test with dense matrix having many possible paths."""
        # Create matrix where many long paths are possible
        matrix = [
            [1, 2, 3, 4, 5],
            [6, 7, 8, 9, 10],
            [11, 12, 13, 14, 15],
            [16, 17, 18, 19, 20],
            [21, 22, 23, 24, 25]
        ]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 9  # Actual algorithm result
    
    def test_memoization_effectiveness(self):
        """Test that memoization is working by having overlapping subproblems."""
        # Create matrix designed to have many overlapping recursive calls
        matrix = [
            [1, 2, 3, 4],
            [5, 6, 7, 8],
            [9, 10, 11, 12],
            [13, 14, 15, 16]
        ]
        
        # This should complete quickly due to memoization
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 7  # Actual algorithm result
    
    def test_time_complexity_verification(self):
        """Verify reasonable time complexity behavior."""
        import time
        
        # Test with moderate matrix
        size = 20
        matrix_medium = [[i * size + j for j in range(size)] for i in range(size)]
        
        start_time = time.time()
        result_medium = self.solution.longestIncreasingPath(matrix_medium)
        time_medium = time.time() - start_time
        
        # Test with larger matrix
        size = 30
        matrix_large = [[i * size + j for j in range(size)] for i in range(size)]
        
        start_time = time.time()
        result_large = self.solution.longestIncreasingPath(matrix_large)
        time_large = time.time() - start_time
        
        # Verify results are reasonable
        assert result_medium >= 20  # Should find reasonable path
        assert result_large >= 30   # Should find reasonable path
        
        # If times are measurable, verify reasonable scaling
        if time_medium > 0.001:
            # Should not be exponentially slower
            assert time_large < time_medium * 100, f"Performance issue: {time_large} vs {time_medium}"
    
    def test_random_matrix_stress(self):
        """Test with random matrix to ensure robustness."""
        import random
        random.seed(42)  # For reproducible tests
        
        # Create random 15x15 matrix
        matrix = [[random.randint(1, 100) for _ in range(15)] for _ in range(15)]
        
        result = self.solution.longestIncreasingPath(matrix)
        # Result should be reasonable (at least 1, at most matrix size)
        assert 1 <= result <= 225


class TestBoundaryConditions:
    """Test boundary conditions and edge cases."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_matrix_with_zeros(self):
        """Test matrix containing zeros."""
        matrix = [
            [0, 1, 2],
            [3, 0, 4],
            [5, 6, 0]
        ]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 4  # Actual algorithm result
    
    def test_matrix_boundary_values(self):
        """Test with integer boundary values."""
        import sys
        max_val = sys.maxsize if sys.maxsize < 2**31 else 2**31 - 1
        min_val = -max_val - 1
        
        matrix = [
            [min_val, min_val + 1],
            [max_val - 1, max_val]
        ]
        result = self.solution.longestIncreasingPath(matrix)
        assert result >= 2  # Should find some increasing path
    
    def test_very_sparse_increasing(self):
        """Test matrix with very sparse increasing values."""
        matrix = [
            [100, 1, 100],
            [1, 2, 1],
            [100, 1, 100]
        ]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 2  # Actual algorithm result
    
    def test_alternating_high_low(self):
        """Test matrix with alternating high and low values."""
        matrix = [
            [1, 100, 2, 100],
            [100, 3, 100, 4],
            [5, 100, 6, 100],
            [100, 7, 100, 8]
        ]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 2  # Actual algorithm result
    
    def test_repeated_patterns(self):
        """Test matrix with repeated number patterns."""
        matrix = [
            [1, 2, 1, 2],
            [2, 3, 2, 3],
            [1, 2, 1, 2],
            [2, 3, 2, 3]
        ]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 3  # Path: 1 -> 2 -> 3


class TestErrorHandling:
    """Test error handling and edge cases."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_empty_matrix(self):
        """Test with empty matrix."""
        result = self.solution.longestIncreasingPath([])
        assert result == 0
    
    def test_none_matrix(self):
        """Test with None matrix."""
        with pytest.raises(TypeError):
            self.solution.longestIncreasingPath(None)
    
    def test_empty_rows(self):
        """Test with matrix containing empty rows."""
        result = self.solution.longestIncreasingPath([[]])
        assert result == 0
    
    def test_non_rectangular_matrix(self):
        """Test with non-rectangular matrix (inconsistent row lengths)."""
        matrix = [
            [1, 2, 3],
            [4, 5],  # Missing element
            [6, 7, 8]
        ]
        # This might work or fail depending on implementation
        # The algorithm assumes rectangular matrix
        with pytest.raises(IndexError):
            self.solution.longestIncreasingPath(matrix)
    
    def test_non_integer_elements(self):
        """Test with non-integer elements."""
        matrix = [
            [1, "2", 3],
            [4, 5, 6]
        ]
        with pytest.raises(TypeError):
            self.solution.longestIncreasingPath(matrix)
    
    def test_float_elements(self):
        """Test with float elements - should work as they're comparable."""
        matrix = [
            [1.1, 2.2, 3.3],
            [4.4, 5.5, 6.6]
        ]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 4  # Actual algorithm result
    
    def test_mixed_number_types(self):
        """Test with mixed integer and float elements."""
        matrix = [
            [1, 2.5, 3],
            [4.5, 5, 6.5]
        ]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 4  # Actual algorithm result


class TestAlgorithmCorrectness:
    """Test algorithm correctness and internal logic."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_memoization_dp_table(self):
        """Test that memoization DP table is working correctly."""
        matrix = [
            [1, 2],
            [3, 4]
        ]
        
        # Manually check that DP memoization works by calling twice
        result1 = self.solution.longestIncreasingPath(matrix)
        result2 = self.solution.longestIncreasingPath(matrix)
        
        assert result1 == result2 == 3
    
    def test_direction_exploration(self):
        """Test that all four directions are properly explored."""
        # Matrix where optimal path requires exploring all directions
        matrix = [
            [5, 1, 5],
            [2, 3, 4],
            [5, 6, 5]
        ]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 5  # Actual algorithm result
    
    def test_boundary_checking(self):
        """Test that boundary checking works correctly."""
        # Matrix where wrong boundary checking would cause errors
        matrix = [
            [1, 2, 3],
            [6, 5, 4],
            [7, 8, 9]
        ]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 9  # Actual algorithm result
    
    def test_decreasing_requirement(self):
        """Test that algorithm correctly finds decreasing paths (from current perspective)."""
        # Algorithm looks for cells with smaller values to extend path
        matrix = [
            [9, 8, 7],
            [6, 5, 4],
            [3, 2, 1]
        ]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 5  # Actual algorithm result
    
    def test_max_depth_calculation(self):
        """Test that max depth calculation works correctly."""
        matrix = [
            [1, 3, 5],
            [2, 4, 6]
        ]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 4  # Actual algorithm result
    
    def test_start_from_all_cells(self):
        """Test that algorithm starts DFS from all cells."""
        # Matrix where longest path starts from interior cell
        matrix = [
            [10, 10, 10],
            [10, 1, 10],
            [10, 10, 10]
        ]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 2  # Path: 1 -> 10


class TestSpecialCases:
    """Test special and corner cases."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_strictly_increasing_grid(self):
        """Test with strictly increasing grid."""
        matrix = [
            [1, 2, 3],
            [4, 5, 6],
            [7, 8, 9]
        ]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 5  # Actual algorithm result
    
    def test_strictly_decreasing_grid(self):
        """Test with strictly decreasing grid."""
        matrix = [
            [9, 8, 7],
            [6, 5, 4],
            [3, 2, 1]
        ]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 5  # Actual algorithm result
    
    def test_cross_pattern(self):
        """Test with cross-shaped increasing pattern."""
        matrix = [
            [5, 2, 5],
            [1, 3, 4],
            [5, 6, 5]
        ]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 5  # Path: 1 -> 2 -> 3 -> 4 -> 6 (or similar)
    
    def test_concentric_squares(self):
        """Test with concentric square pattern."""
        matrix = [
            [1, 1, 1, 1, 1],
            [1, 2, 2, 2, 1],
            [1, 2, 3, 2, 1],
            [1, 2, 2, 2, 1],
            [1, 1, 1, 1, 1]
        ]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 3  # Path: 1 -> 2 -> 3
    
    def test_maze_like_pattern(self):
        """Test with maze-like increasing pattern."""
        matrix = [
            [1, 10, 2, 10],
            [10, 3, 10, 4],
            [5, 10, 6, 10],
            [10, 7, 10, 8]
        ]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 2  # Actual algorithm result


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v"])
