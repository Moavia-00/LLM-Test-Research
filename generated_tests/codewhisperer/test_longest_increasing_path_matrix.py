import pytest
from leetcode_problems.longest_increasing_path_matrix import Solution


class TestLongestIncreasingPath:
    
    def setup_method(self):
        """Setup method to initialize Solution instance for each test."""
        self.solution = Solution()
    
    def test_basic_increasing_path(self):
        """Test basic increasing path in a simple matrix."""
        matrix = [[9, 9, 4], [6, 6, 8], [2, 1, 1]]
        assert self.solution.longestIncreasingPath(matrix) == 4
    
    def test_single_element_matrix(self):
        """Test matrix with single element."""
        matrix = [[1]]
        assert self.solution.longestIncreasingPath(matrix) == 1
    
    def test_single_row_increasing(self):
        """Test single row with increasing values."""
        matrix = [[1, 2, 3, 4, 5]]
        assert self.solution.longestIncreasingPath(matrix) == 5
    
    def test_single_row_decreasing(self):
        """Test single row with decreasing values."""
        matrix = [[5, 4, 3, 2, 1]]
        assert self.solution.longestIncreasingPath(matrix) == 5
    
    def test_single_column_increasing(self):
        """Test single column with increasing values."""
        matrix = [[1], [2], [3], [4]]
        assert self.solution.longestIncreasingPath(matrix) == 4
    
    def test_all_same_values(self):
        """Test matrix where all elements are the same."""
        matrix = [[5, 5, 5], [5, 5, 5], [5, 5, 5]]
        assert self.solution.longestIncreasingPath(matrix) == 1
    
    def test_decreasing_path(self):
        """Test matrix with decreasing values (algorithm finds decreasing paths)."""
        matrix = [[3, 2, 1], [2, 1, 0], [1, 0, -1]]
        assert self.solution.longestIncreasingPath(matrix) == 5
    
    def test_spiral_pattern(self):
        """Test matrix with spiral increasing pattern."""
        matrix = [[1, 17, 5], [8, 2, 6], [4, 3, 15]]
        assert self.solution.longestIncreasingPath(matrix) == 4
    
    def test_large_values(self):
        """Test matrix with large integer values."""
        matrix = [[1000000, 999999], [999998, 999997]]
        assert self.solution.longestIncreasingPath(matrix) == 3
    
    def test_negative_values(self):
        """Test matrix with negative values."""
        matrix = [[-5, -3, -1], [-4, -2, 0], [-3, -1, 1]]
        assert self.solution.longestIncreasingPath(matrix) == 5
    
    def test_mixed_positive_negative(self):
        """Test matrix with mixed positive and negative values."""
        matrix = [[-1, 0, 1], [-2, -1, 2], [-3, -2, 3]]
        assert self.solution.longestIncreasingPath(matrix) == 7
    
    def test_two_by_two_matrix(self):
        """Test 2x2 matrix edge case."""
        matrix = [[1, 2], [4, 3]]
        assert self.solution.longestIncreasingPath(matrix) == 4
    
    def test_rectangular_matrix_wide(self):
        """Test wide rectangular matrix."""
        matrix = [[1, 2, 3, 4, 5, 6]]
        assert self.solution.longestIncreasingPath(matrix) == 6
    
    def test_rectangular_matrix_tall(self):
        """Test tall rectangular matrix."""
        matrix = [[1], [3], [2], [4], [6], [5]]
        assert self.solution.longestIncreasingPath(matrix) == 3
    
    def test_zigzag_pattern(self):
        """Test matrix with zigzag pattern."""
        matrix = [[1, 3, 5], [2, 4, 6], [7, 8, 9]]
        assert self.solution.longestIncreasingPath(matrix) == 5
    
    def test_multiple_equal_length_paths(self):
        """Test matrix with multiple paths of equal maximum length."""
        matrix = [[1, 2], [3, 4]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 3  # Multiple paths: 1->2->4 or 1->3->4
    
    def test_cross_pattern(self):
        """Test matrix with cross-shaped pattern."""
        matrix = [[3, 4, 5], [2, 1, 6], [1, 2, 7]]
        assert self.solution.longestIncreasingPath(matrix) == 7
    
    def test_performance_medium_matrix(self):
        """Test performance with medium-sized matrix."""
        # Create a 10x10 matrix with increasing values
        matrix = [[i * 10 + j for j in range(10)] for i in range(10)]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 19  # Longest decreasing path
    
    def test_worst_case_performance(self):
        """Test worst-case scenario for memoization."""
        # Matrix where each cell can only go to one neighbor
        matrix = [[i + j for j in range(5)] for i in range(5)]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 9  # Diagonal path from (0,0) to (4,4)
    
    def test_empty_matrix_handling(self):
        """Test handling for empty matrix."""
        assert self.solution.longestIncreasingPath([]) == 0
    
    def test_empty_row_handling(self):
        """Test handling for matrix with empty rows."""
        assert self.solution.longestIncreasingPath([[]]) == 0
    
    def test_memoization_effectiveness(self):
        """Test that memoization is working by checking dp array state."""
        matrix = [[1, 2], [3, 4]]
        # Create dp array to verify memoization
        dp = [[0 for _ in range(len(matrix[0]))] for _ in range(len(matrix))]
        
        # Call dfs directly to test memoization
        result1 = self.solution.dfs(matrix, dp, 0, 0)
        result2 = self.solution.dfs(matrix, dp, 0, 0)  # Should use memoized result
        
        assert result1 == result2
        assert dp[0][0] > 0  # Verify memoization occurred
    
    def test_boundary_conditions(self):
        """Test all boundary conditions and edge movements."""
        matrix = [[1, 2, 3], [8, 9, 4], [7, 6, 5]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 9  # Should traverse entire matrix in spiral
    
    def test_duplicate_values_scattered(self):
        """Test matrix with duplicate values in different positions."""
        matrix = [[1, 2, 2], [2, 3, 2], [2, 2, 4]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 3  # Path like 1->2->3->4 or 1->3->4
    
    def test_large_matrix_structure(self):
        """Test larger matrix with known structure."""
        # 6x6 matrix with predictable pattern
        matrix = [
            [1, 2, 3, 4, 5, 6],
            [12, 13, 14, 15, 16, 7],
            [11, 20, 21, 22, 17, 8],
            [10, 19, 24, 23, 18, 9],
            [25, 26, 27, 28, 29, 30],
            [36, 35, 34, 33, 32, 31]
        ]
        result = self.solution.longestIncreasingPath(matrix)
        assert result >= 10  # Should find a substantial increasing path
    
    def test_matrix_with_zeros(self):
        """Test matrix containing zero values."""
        matrix = [[0, 1, 2], [-1, 0, 3], [-2, -1, 4]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 7  # Path from -2 to 4
    
    def test_dfs_direct_call(self):
        """Test direct DFS method call for specific coordinates."""
        matrix = [[1, 2], [3, 4]]
        dp = [[0, 0], [0, 0]]
        
        # Test DFS from each position
        result_00 = self.solution.dfs(matrix, dp, 0, 0)
        result_01 = self.solution.dfs(matrix, dp, 0, 1)
        result_10 = self.solution.dfs(matrix, dp, 1, 0)
        result_11 = self.solution.dfs(matrix, dp, 1, 1)
        
        assert result_00 == 1  # Cannot go anywhere from 1 (smallest)
        assert result_01 == 2  # Can go 2->1
        assert result_10 == 2  # Can go 3->1 or 3->2
        assert result_11 == 3  # Can go 4->3->1 or 4->2->1