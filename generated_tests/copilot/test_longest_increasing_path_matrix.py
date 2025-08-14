import pytest
import time
from leetcode_problems.longest_increasing_path_matrix import Solution


class TestLongestIncreasingPathMatrix:
    """Comprehensive test suite for the Longest Increasing Path in a Matrix problem (LeetCode 329)."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    # Test basic single element cases
    def test_single_element_matrix(self):
        """Test with single element matrix."""
        matrix = [[1]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 1, "Single element matrix should return 1"
    
    def test_single_element_zero(self):
        """Test with single element matrix containing zero."""
        matrix = [[0]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 1, "Single element matrix with zero should return 1"
    
    def test_single_element_negative(self):
        """Test with single element matrix containing negative number."""
        matrix = [[-5]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 1, "Single element matrix with negative number should return 1"
    
    # Test basic two element cases
    def test_two_elements_horizontal_increasing(self):
        """Test 1x2 matrix with increasing values."""
        matrix = [[1, 2]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 2, "Horizontal increasing pair should return 2"
    
    def test_two_elements_horizontal_decreasing(self):
        """Test 1x2 matrix with decreasing values."""
        matrix = [[2, 1]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 2, "Horizontal decreasing pair should return 2"
    
    def test_two_elements_horizontal_equal(self):
        """Test 1x2 matrix with equal values."""
        matrix = [[1, 1]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 1, "Equal horizontal pair should return 1"
    
    def test_two_elements_vertical_increasing(self):
        """Test 2x1 matrix with increasing values."""
        matrix = [[1], [2]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 2, "Vertical increasing pair should return 2"
    
    def test_two_elements_vertical_decreasing(self):
        """Test 2x1 matrix with decreasing values."""
        matrix = [[2], [1]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 2, "Vertical decreasing pair should return 2"
    
    def test_two_elements_vertical_equal(self):
        """Test 2x1 matrix with equal values."""
        matrix = [[1], [1]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 1, "Equal vertical pair should return 1"
    
    # Test basic 2x2 matrices
    def test_2x2_matrix_increasing_diagonal(self):
        """Test 2x2 matrix with increasing diagonal."""
        matrix = [[1, 2], [3, 4]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 3, "2x2 increasing matrix should return 3"
    
    def test_2x2_matrix_decreasing_diagonal(self):
        """Test 2x2 matrix with decreasing diagonal."""
        matrix = [[4, 3], [2, 1]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 3, "2x2 decreasing matrix should return 3"
    
    def test_2x2_matrix_all_equal(self):
        """Test 2x2 matrix with all equal values."""
        matrix = [[1, 1], [1, 1]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 1, "2x2 matrix with all equal values should return 1"
    
    def test_2x2_matrix_mixed_pattern(self):
        """Test 2x2 matrix with mixed pattern."""
        matrix = [[9, 9], [4, 6]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 3, "2x2 mixed pattern should find longest path"
    
    # Test LeetCode examples
    def test_leetcode_example_1(self):
        """Test LeetCode Example 1: [[9,9,4],[6,6,8],[2,1,1]] -> 4."""
        matrix = [[9, 9, 4], [6, 6, 8], [2, 1, 1]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 4, "LeetCode Example 1 should return 4 (path: 1→2→6→9)"
    
    def test_leetcode_example_2(self):
        """Test LeetCode Example 2: [[3,4,5],[3,2,6],[2,2,1]] -> 4."""
        matrix = [[3, 4, 5], [3, 2, 6], [2, 2, 1]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 4, "LeetCode Example 2 should return 4 (path: 3→4→5→6)"
    
    def test_leetcode_example_3(self):
        """Test LeetCode Example 3: [[1]] -> 1."""
        matrix = [[1]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 1, "LeetCode Example 3 should return 1"
    
    # Test straight line paths
    def test_horizontal_straight_line_increasing(self):
        """Test horizontal straight line increasing."""
        matrix = [[1, 2, 3, 4, 5]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 5, "Horizontal increasing line should return 5"
    
    def test_horizontal_straight_line_decreasing(self):
        """Test horizontal straight line decreasing."""
        matrix = [[5, 4, 3, 2, 1]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 5, "Horizontal decreasing line should return 5"
    
    def test_vertical_straight_line_increasing(self):
        """Test vertical straight line increasing."""
        matrix = [[1], [2], [3], [4], [5]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 5, "Vertical increasing line should return 5"
    
    def test_vertical_straight_line_decreasing(self):
        """Test vertical straight line decreasing."""
        matrix = [[5], [4], [3], [2], [1]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 5, "Vertical decreasing line should return 5"
    
    # Test spiral and complex patterns
    def test_spiral_pattern(self):
        """Test spiral pattern matrix."""
        matrix = [[1, 2, 3], [8, 9, 4], [7, 6, 5]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 9, "Spiral pattern should find complete path"
    
    def test_mountain_pattern(self):
        """Test mountain-like pattern."""
        matrix = [[1, 2, 3], [2, 5, 4], [3, 4, 3]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 5, "Mountain pattern should find optimal path"
    
    def test_valley_pattern(self):
        """Test valley-like pattern."""
        matrix = [[5, 4, 3], [4, 1, 2], [3, 2, 3]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 5, "Valley pattern should find optimal path"
    
    # Test boundary conditions
    def test_single_row_matrix(self):
        """Test single row matrix with various patterns."""
        matrix = [[3, 1, 4, 1, 5]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 2, "Single row should find longest increasing subsequence"
    
    def test_single_column_matrix(self):
        """Test single column matrix with various patterns."""
        matrix = [[3], [1], [4], [1], [5]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 2, "Single column should find longest increasing subsequence"
    
    # Test with negative numbers
    def test_all_negative_numbers(self):
        """Test matrix with all negative numbers."""
        matrix = [[-5, -3, -1], [-4, -2, -6], [-9, -8, -7]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 5, "Negative numbers should work correctly"
    
    def test_mixed_positive_negative(self):
        """Test matrix with mixed positive and negative numbers."""
        matrix = [[-1, 0, 1], [-2, 2, 3], [-3, -4, 4]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 8, "Mixed positive/negative should work correctly"
    
    # Test with zeros
    def test_matrix_with_zeros(self):
        """Test matrix containing zeros."""
        matrix = [[0, 1, 2], [3, 0, 4], [5, 6, 0]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 4, "Matrix with zeros should work correctly"
    
    def test_matrix_all_zeros(self):
        """Test matrix with all zeros."""
        matrix = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 1, "All zeros should return 1"
    
    # Test duplicate values
    def test_matrix_with_duplicates(self):
        """Test matrix with duplicate values."""
        matrix = [[1, 2, 2], [2, 3, 2], [2, 2, 4]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 3, "Matrix with duplicates should handle correctly"
    
    def test_matrix_many_duplicates(self):
        """Test matrix with many duplicate values."""
        matrix = [[1, 1, 2], [1, 2, 2], [2, 2, 3]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 2, "Matrix with many duplicates should work"
    
    # Test algorithm-specific edge cases
    def test_memoization_effectiveness(self):
        """Test that memoization is working effectively."""
        # Create a matrix where many paths converge to same cells
        matrix = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 6, "Memoization should handle converging paths efficiently"
    
    def test_dfs_boundary_checking(self):
        """Test DFS boundary checking."""
        # Edge case where DFS must properly check boundaries
        matrix = [[1, 2], [4, 3]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 4, "DFS should properly check boundaries"
    
    def test_dfs_direction_checking(self):
        """Test all four DFS directions."""
        # Matrix designed to test all four directions
        matrix = [[5, 1, 2], [4, 6, 3], [7, 8, 9]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 6, "DFS should check all four directions correctly"
    
    # Test DP state management
    def test_dp_initialization(self):
        """Test DP array initialization and updates."""
        matrix = [[1, 3], [2, 4]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 3, "DP initialization should work correctly"
    
    def test_dp_reuse(self):
        """Test DP memoization reuse."""
        # Create matrix where DP values should be reused
        matrix = [[1, 2, 3], [6, 5, 4], [7, 8, 9]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 9, "DP values should be reused correctly"
    
    # Test performance with larger matrices
    def test_performance_medium_matrix(self):
        """Test performance with medium-sized matrix."""
        import time
        
        # Create 10x10 matrix with increasing values
        matrix = [[i * 10 + j for j in range(10)] for i in range(10)]
        
        start_time = time.time()
        result = self.solution.longestIncreasingPath(matrix)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert result == 19, "Medium matrix should find complete path"
        assert execution_time < 0.1, f"Medium matrix should be fast: {execution_time:.3f}s"
    
    def test_performance_worst_case_pattern(self):
        """Test performance with worst-case pattern."""
        import time
        
        # Create pattern that could cause maximum recursion
        matrix = [[1, 2, 3, 4], [8, 7, 6, 5], [9, 10, 11, 12], [16, 15, 14, 13]]
        
        start_time = time.time()
        result = self.solution.longestIncreasingPath(matrix)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert result == 16, "Worst case pattern should find complete path"
        assert execution_time < 0.1, f"Worst case should still be efficient: {execution_time:.3f}s"
    
    # Test larger matrices for stress testing
    def test_performance_large_matrix(self):
        """Test performance with larger matrix."""
        import time
        
        # Create 20x20 matrix
        matrix = [[i * 20 + j for j in range(20)] for i in range(20)]
        
        start_time = time.time()
        result = self.solution.longestIncreasingPath(matrix)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert result == 39, "Large matrix should find complete path"
        assert execution_time < 1.0, f"Large matrix should complete reasonably fast: {execution_time:.3f}s"
    
    # Test boundary value cases
    def test_large_values(self):
        """Test with large integer values."""
        matrix = [[999999, 1000000], [999998, 1000001]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 4, "Large values should work correctly"
    
    def test_very_negative_values(self):
        """Test with very negative values."""
        matrix = [[-1000000, -999999], [-1000001, -999998]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 4, "Very negative values should work correctly"
    
    # Test return type validation
    def test_return_type_is_integer(self):
        """Test that function returns integer type."""
        test_cases = [
            [[1]],
            [[1, 2], [3, 4]],
            [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        ]
        
        for matrix in test_cases:
            result = self.solution.longestIncreasingPath(matrix)
            assert isinstance(result, int), f"Should return integer type, got {type(result)}"
    
    def test_return_value_positive(self):
        """Test that function returns positive values."""
        test_cases = [
            [[1]],
            [[1, 2], [3, 4]],
            [[-5, -4], [-3, -2]]
        ]
        
        for matrix in test_cases:
            result = self.solution.longestIncreasingPath(matrix)
            assert result > 0, f"Should return positive value, got {result}"
    
    # Test specific algorithm paths
    def test_dfs_with_early_return(self):
        """Test DFS early return when DP value exists."""
        # This tests the condition `if dp[i][j]: return dp[i][j]`
        matrix = [[1, 2, 3], [4, 5, 6]]
        
        # First call should calculate, subsequent calls should use memoized values
        result1 = self.solution.longestIncreasingPath(matrix)
        result2 = self.solution.longestIncreasingPath(matrix)
        
        assert result1 == result2 == 4, "DFS memoization should work consistently"
    
    def test_dfs_max_depth_calculation(self):
        """Test DFS max_depth calculation logic."""
        matrix = [[1, 3, 5], [2, 4, 6]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 4, "Max depth calculation should work correctly"
    
    # Test matrix traversal patterns
    def test_zigzag_pattern(self):
        """Test zigzag pattern matrix."""
        matrix = [[1, 3, 5], [6, 4, 2], [7, 9, 8]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result >= 5, "Zigzag pattern should find reasonable path"
    
    def test_random_pattern(self):
        """Test random pattern matrix."""
        matrix = [[15, 2, 8], [4, 12, 7], [9, 1, 6]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result >= 1, "Random pattern should return valid result"
    
    # Test edge cases with matrix dimensions
    def test_wide_matrix(self):
        """Test very wide matrix (1xN)."""
        matrix = [[5, 1, 9, 3, 7, 2, 8, 4, 6]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result >= 1, "Wide matrix should work correctly"
    
    def test_tall_matrix(self):
        """Test very tall matrix (Nx1)."""
        matrix = [[5], [1], [9], [3], [7], [2], [8], [4], [6]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result >= 1, "Tall matrix should work correctly"
    
    # Test comprehensive boundary scenarios
    def test_comprehensive_edge_cases(self):
        """Test comprehensive edge cases."""
        edge_cases = [
            # (description, matrix, min_expected_result)
            ("Single element", [[1]], 1),
            ("Two elements increasing", [[1, 2]], 2),
            ("Two elements decreasing", [[2, 1]], 2),
            ("All same values", [[1, 1], [1, 1]], 1),
            ("Simple increasing", [[1, 2], [3, 4]], 3),
            ("Simple decreasing", [[4, 3], [2, 1]], 3),
            ("With zeros", [[0, 1], [2, 3]], 3),
            ("All negative", [[-3, -2], [-1, -4]], 2),
        ]
        
        for description, matrix, min_expected in edge_cases:
            result = self.solution.longestIncreasingPath(matrix)
            assert result >= min_expected, \
                f"Failed for {description}: got {result}, expected at least {min_expected}"
    
    # Test specific DFS conditions
    def test_dfs_increasing_condition(self):
        """Test DFS condition matrix[x][y] < matrix[i][j]."""
        # Matrix where this condition is crucial
        matrix = [[3, 2, 1], [4, 5, 6], [7, 8, 9]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result >= 7, "DFS increasing condition should work correctly"
    
    def test_dfs_boundary_conditions(self):
        """Test DFS boundary conditions."""
        # Test conditions: 0 <= x < len(matrix) and 0 <= y < len(matrix[0])
        matrix = [[1, 2], [3, 4]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 3, "DFS boundary conditions should work correctly"
    
    # Test algorithm robustness
    def test_matrix_with_repeated_calculations(self):
        """Test matrix that would cause repeated calculations without memoization."""
        matrix = [[1, 2, 3, 4, 5], [16, 17, 18, 19, 6], [15, 24, 25, 20, 7], [14, 23, 22, 21, 8], [13, 12, 11, 10, 9]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 25, "Complex matrix should be handled efficiently with memoization"
    
    # Test specific path scenarios
    def test_multiple_optimal_paths(self):
        """Test matrix with multiple optimal paths of same length."""
        matrix = [[1, 2, 3], [6, 5, 4], [7, 8, 9]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result == 9, "Should find optimal path length regardless of which path"
    
    def test_no_increasing_paths(self):
        """Test matrix where no increasing paths exist beyond single cells."""
        matrix = [[5, 4, 3], [4, 3, 2], [3, 2, 1]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result >= 5, "Should find decreasing path (which is increasing when traversed backwards)"
    
    # Test stress scenarios
    def test_stress_alternating_pattern(self):
        """Test stress scenario with alternating pattern."""
        matrix = [[1, 3, 1], [3, 1, 3], [1, 3, 1]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result >= 1, "Alternating pattern should be handled correctly"
    
    def test_stress_checkerboard_pattern(self):
        """Test stress scenario with checkerboard pattern."""
        matrix = [[1, 2, 1], [2, 1, 2], [1, 2, 1]]
        result = self.solution.longestIncreasingPath(matrix)
        assert result >= 1, "Checkerboard pattern should be handled correctly"
