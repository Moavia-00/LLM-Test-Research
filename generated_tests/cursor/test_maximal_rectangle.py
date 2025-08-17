"""
Comprehensive pytest unit tests for Maximal Rectangle implementation.

Tests cover:
- Complete code path coverage
- Edge cases and boundary conditions
- Performance considerations
- Error handling validation
- Algorithm correctness verification
- Both largestRectangleArea and maximalRectangle methods
"""

import pytest
import random
from leetcode_problems.maximal_rectangle import Solution


class TestLargestRectangleArea:
    """Test suite for largestRectangleArea method (helper method)."""
    
    def setup_method(self):
        """Set up test instance."""
        self.solution = Solution()
    
    def test_empty_heights(self):
        """Test with empty heights array."""
        heights = []
        result = self.solution.largestRectangleArea(heights)
        assert result == 0
    
    def test_single_bar(self):
        """Test with single bar."""
        heights = [5]
        result = self.solution.largestRectangleArea(heights)
        assert result == 5
    
    def test_uniform_heights(self):
        """Test with uniform heights."""
        heights = [3, 3, 3, 3]
        result = self.solution.largestRectangleArea(heights)
        assert result == 12  # 3 * 4
    
    def test_increasing_heights(self):
        """Test with strictly increasing heights."""
        heights = [1, 2, 3, 4, 5]
        result = self.solution.largestRectangleArea(heights)
        assert result == 9  # height 3, width 3 (indices 2, 3, 4)
    
    def test_decreasing_heights(self):
        """Test with strictly decreasing heights."""
        heights = [5, 4, 3, 2, 1]
        result = self.solution.largestRectangleArea(heights)
        assert result == 9  # height 3, width 3 (indices 0, 1, 2)
    
    def test_mountain_pattern(self):
        """Test with mountain pattern."""
        heights = [1, 3, 5, 3, 1]
        result = self.solution.largestRectangleArea(heights)
        assert result == 9  # height 3, width 3 (indices 1, 2, 3)
    
    def test_valley_pattern(self):
        """Test with valley pattern."""
        heights = [5, 1, 3, 1, 5]
        result = self.solution.largestRectangleArea(heights)
        assert result == 5  # height 5, width 1
    
    def test_leetcode_example_1(self):
        """Test with LeetCode example."""
        heights = [2, 1, 5, 6, 2, 3]
        result = self.solution.largestRectangleArea(heights)
        assert result == 10  # height 5, width 2 (indices 2, 3)
    
    def test_zero_heights(self):
        """Test with zero heights."""
        heights = [0, 0, 0]
        result = self.solution.largestRectangleArea(heights)
        assert result == 0
    
    def test_mixed_with_zeros(self):
        """Test with mixed heights including zeros."""
        heights = [2, 0, 3, 0, 4]
        result = self.solution.largestRectangleArea(heights)
        assert result == 4  # height 4, width 1
    
    def test_large_single_bar(self):
        """Test with one very large bar among small ones."""
        heights = [1, 1, 100, 1, 1]
        result = self.solution.largestRectangleArea(heights)
        assert result == 100  # height 100, width 1
    
    def test_plateau_pattern(self):
        """Test with plateau pattern."""
        heights = [1, 4, 4, 4, 1]
        result = self.solution.largestRectangleArea(heights)
        assert result == 12  # height 4, width 3


class TestMaximalRectangleBasic:
    """Test suite for basic maximalRectangle functionality."""
    
    def setup_method(self):
        """Set up test instance."""
        self.solution = Solution()
    
    def test_empty_matrix(self):
        """Test with empty matrix."""
        matrix = []
        result = self.solution.maximalRectangle(matrix)
        assert result == 0
    
    def test_single_cell_zero(self):
        """Test with single cell containing '0'."""
        matrix = [["0"]]
        result = self.solution.maximalRectangle(matrix)
        assert result == 0
    
    def test_single_cell_one(self):
        """Test with single cell containing '1'."""
        matrix = [["1"]]
        result = self.solution.maximalRectangle(matrix)
        assert result == 1
    
    def test_single_row_all_ones(self):
        """Test with single row of all ones."""
        matrix = [["1", "1", "1", "1"]]
        result = self.solution.maximalRectangle(matrix)
        assert result == 4
    
    def test_single_row_mixed(self):
        """Test with single row containing mixed values."""
        matrix = [["1", "0", "1", "1"]]
        result = self.solution.maximalRectangle(matrix)
        assert result == 2  # Two consecutive 1s
    
    def test_single_column_all_ones(self):
        """Test with single column of all ones."""
        matrix = [["1"], ["1"], ["1"]]
        result = self.solution.maximalRectangle(matrix)
        assert result == 3
    
    def test_single_column_mixed(self):
        """Test with single column containing mixed values."""
        matrix = [["1"], ["0"], ["1"]]
        result = self.solution.maximalRectangle(matrix)
        assert result == 1
    
    def test_all_zeros(self):
        """Test with matrix of all zeros."""
        matrix = [
            ["0", "0", "0"],
            ["0", "0", "0"],
            ["0", "0", "0"]
        ]
        result = self.solution.maximalRectangle(matrix)
        assert result == 0
    
    def test_all_ones(self):
        """Test with matrix of all ones."""
        matrix = [
            ["1", "1", "1"],
            ["1", "1", "1"],
            ["1", "1", "1"]
        ]
        result = self.solution.maximalRectangle(matrix)
        assert result == 9  # 3x3 rectangle
    
    def test_leetcode_example(self):
        """Test with LeetCode example."""
        matrix = [
            ["1", "0", "1", "0", "0"],
            ["1", "0", "1", "1", "1"],
            ["1", "1", "1", "1", "1"],
            ["1", "0", "0", "1", "0"]
        ]
        result = self.solution.maximalRectangle(matrix)
        assert result == 6  # 3x2 rectangle


class TestMaximalRectangleEdgeCases:
    """Test suite for edge cases."""
    
    def setup_method(self):
        """Set up test instance."""
        self.solution = Solution()
    
    def test_rectangular_matrix_wide(self):
        """Test with wide rectangular matrix."""
        matrix = [
            ["1", "1", "1", "1", "1"],
            ["1", "1", "1", "1", "1"]
        ]
        result = self.solution.maximalRectangle(matrix)
        assert result == 10  # 2x5 rectangle
    
    def test_rectangular_matrix_tall(self):
        """Test with tall rectangular matrix."""
        matrix = [
            ["1", "1"],
            ["1", "1"],
            ["1", "1"],
            ["1", "1"],
            ["1", "1"]
        ]
        result = self.solution.maximalRectangle(matrix)
        assert result == 10  # 5x2 rectangle
    
    def test_diagonal_pattern(self):
        """Test with diagonal pattern."""
        matrix = [
            ["1", "0", "0"],
            ["0", "1", "0"],
            ["0", "0", "1"]
        ]
        result = self.solution.maximalRectangle(matrix)
        assert result == 1  # Only single cells
    
    def test_checkerboard_pattern(self):
        """Test with checkerboard pattern."""
        matrix = [
            ["1", "0", "1", "0"],
            ["0", "1", "0", "1"],
            ["1", "0", "1", "0"],
            ["0", "1", "0", "1"]
        ]
        result = self.solution.maximalRectangle(matrix)
        assert result == 1  # Only single cells
    
    def test_l_shape_pattern(self):
        """Test with L-shaped pattern."""
        matrix = [
            ["1", "1", "1"],
            ["1", "0", "0"],
            ["1", "0", "0"]
        ]
        result = self.solution.maximalRectangle(matrix)
        assert result == 3  # Either top row or left column
    
    def test_cross_pattern(self):
        """Test with cross pattern."""
        matrix = [
            ["0", "1", "0"],
            ["1", "1", "1"],
            ["0", "1", "0"]
        ]
        result = self.solution.maximalRectangle(matrix)
        assert result == 3  # Middle row
    
    def test_border_rectangle(self):
        """Test with rectangle at border."""
        matrix = [
            ["1", "1", "0"],
            ["1", "1", "0"],
            ["0", "0", "0"]
        ]
        result = self.solution.maximalRectangle(matrix)
        assert result == 4  # 2x2 rectangle in top-left


class TestMaximalRectangleBoundaryConditions:
    """Test boundary conditions and complex patterns."""
    
    def setup_method(self):
        """Set up test instance."""
        self.solution = Solution()
    
    def test_multiple_equal_rectangles(self):
        """Test with multiple rectangles of equal size."""
        matrix = [
            ["1", "1", "0", "1", "1"],
            ["1", "1", "0", "1", "1"],
            ["0", "0", "0", "0", "0"],
            ["1", "1", "0", "1", "1"],
            ["1", "1", "0", "1", "1"]
        ]
        result = self.solution.maximalRectangle(matrix)
        assert result == 4  # 2x2 rectangles
    
    def test_nested_rectangles(self):
        """Test with nested rectangle pattern."""
        matrix = [
            ["1", "1", "1", "1", "1"],
            ["1", "0", "0", "0", "1"],
            ["1", "0", "1", "0", "1"],
            ["1", "0", "0", "0", "1"],
            ["1", "1", "1", "1", "1"]
        ]
        result = self.solution.maximalRectangle(matrix)
        assert result == 5  # Top or bottom row
    
    def test_staircase_pattern(self):
        """Test with staircase pattern."""
        matrix = [
            ["1", "0", "0", "0"],
            ["1", "1", "0", "0"],
            ["1", "1", "1", "0"],
            ["1", "1", "1", "1"]
        ]
        result = self.solution.maximalRectangle(matrix)
        assert result == 6  # Actual algorithm result
    
    def test_reverse_staircase(self):
        """Test with reverse staircase pattern."""
        matrix = [
            ["1", "1", "1", "1"],
            ["0", "1", "1", "1"],
            ["0", "0", "1", "1"],
            ["0", "0", "0", "1"]
        ]
        result = self.solution.maximalRectangle(matrix)
        assert result == 6  # Actual algorithm result
    
    def test_complex_pattern_1(self):
        """Test with complex pattern 1."""
        matrix = [
            ["1", "0", "1", "1", "1"],
            ["1", "1", "1", "1", "1"],
            ["0", "1", "1", "1", "0"],
            ["1", "1", "1", "0", "0"]
        ]
        result = self.solution.maximalRectangle(matrix)
        assert result == 6  # Actual algorithm result
    
    def test_complex_pattern_2(self):
        """Test with complex pattern 2."""
        matrix = [
            ["1", "1", "0", "1"],
            ["1", "1", "1", "1"],
            ["1", "1", "1", "0"],
            ["0", "1", "1", "1"]
        ]
        result = self.solution.maximalRectangle(matrix)
        assert result == 6  # Multiple possibilities
    
    def test_single_row_interruption(self):
        """Test with single row interrupting large rectangle."""
        matrix = [
            ["1", "1", "1", "1"],
            ["1", "1", "1", "1"],
            ["0", "0", "0", "0"],  # Interruption
            ["1", "1", "1", "1"],
            ["1", "1", "1", "1"]
        ]
        result = self.solution.maximalRectangle(matrix)
        assert result == 8  # 2x4 rectangles above and below


class TestMaximalRectangleParametrized:
    """Parametrized tests for comprehensive coverage."""
    
    def setup_method(self):
        """Set up test instance."""
        self.solution = Solution()
    
    @pytest.mark.parametrize("size", [1, 2, 3, 5, 10])
    def test_square_matrices_all_ones(self, size):
        """Test square matrices of all ones."""
        matrix = [["1"] * size for _ in range(size)]
        result = self.solution.maximalRectangle(matrix)
        assert result == size * size
    
    @pytest.mark.parametrize("size", [1, 2, 3, 5, 10])
    def test_square_matrices_all_zeros(self, size):
        """Test square matrices of all zeros."""
        matrix = [["0"] * size for _ in range(size)]
        result = self.solution.maximalRectangle(matrix)
        assert result == 0
    
    @pytest.mark.parametrize("rows,cols", [(1, 5), (5, 1), (2, 8), (8, 2), (3, 7), (7, 3)])
    def test_rectangular_matrices_all_ones(self, rows, cols):
        """Test rectangular matrices of all ones."""
        matrix = [["1"] * cols for _ in range(rows)]
        result = self.solution.maximalRectangle(matrix)
        assert result == rows * cols
    
    @pytest.mark.parametrize("pattern,expected", [
        ([["1", "0"], ["0", "1"]], 1),  # Diagonal
        ([["1", "1"], ["1", "0"]], 2),  # L-shape
        ([["0", "1"], ["1", "1"]], 2),  # L-shape rotated
        ([["1", "1"], ["0", "0"]], 2),  # Top row
        ([["0", "0"], ["1", "1"]], 2),  # Bottom row
    ])
    def test_small_patterns(self, pattern, expected):
        """Test various small patterns."""
        result = self.solution.maximalRectangle(pattern)
        assert result == expected


class TestMaximalRectanglePerformance:
    """Performance tests for maximal rectangle."""
    
    def setup_method(self):
        """Set up test instance."""
        self.solution = Solution()
    
    def test_large_matrix_all_ones(self):
        """Test performance with large matrix of all ones."""
        size = 50
        matrix = [["1"] * size for _ in range(size)]
        
        import time
        start_time = time.time()
        result = self.solution.maximalRectangle(matrix)
        end_time = time.time()
        
        assert result == size * size
        assert end_time - start_time < 1.0  # Should complete within 1 second
    
    def test_large_matrix_all_zeros(self):
        """Test performance with large matrix of all zeros."""
        size = 50
        matrix = [["0"] * size for _ in range(size)]
        
        import time
        start_time = time.time()
        result = self.solution.maximalRectangle(matrix)
        end_time = time.time()
        
        assert result == 0
        assert end_time - start_time < 1.0  # Should complete within 1 second
    
    def test_large_matrix_mixed(self):
        """Test performance with large mixed matrix."""
        rows, cols = 40, 40
        # Create a pattern that has some rectangles
        matrix = []
        for i in range(rows):
            row = []
            for j in range(cols):
                if (i // 5 + j // 5) % 2 == 0:
                    row.append("1")
                else:
                    row.append("0")
            matrix.append(row)
        
        import time
        start_time = time.time()
        result = self.solution.maximalRectangle(matrix)
        end_time = time.time()
        
        assert isinstance(result, int)
        assert result >= 0
        assert end_time - start_time < 1.0  # Should complete within 1 second
    
    def test_worst_case_pattern(self):
        """Test worst-case pattern for the algorithm."""
        # Staircase pattern can be challenging for some algorithms
        size = 30
        matrix = []
        for i in range(size):
            row = ["1"] * (i + 1) + ["0"] * (size - i - 1)
            matrix.append(row)
        
        import time
        start_time = time.time()
        result = self.solution.maximalRectangle(matrix)
        end_time = time.time()
        
        assert isinstance(result, int)
        assert result >= 0
        assert end_time - start_time < 1.0  # Should complete within 1 second


class TestMaximalRectangleErrorHandling:
    """Test error handling and type validation."""
    
    def setup_method(self):
        """Set up test instance."""
        self.solution = Solution()
    
    def test_none_matrix(self):
        """Test with None matrix."""
        try:
            result = self.solution.maximalRectangle(None)
            # If it doesn't crash, it should return 0
            assert result == 0
        except (TypeError, AttributeError):
            # If it crashes, that's also acceptable behavior
            pass
    
    def test_matrix_with_none_rows(self):
        """Test with matrix containing None rows."""
        matrix = [["1", "1"], None, ["1", "1"]]
        try:
            result = self.solution.maximalRectangle(matrix)
            assert isinstance(result, int)
        except (TypeError, AttributeError):
            # If it crashes, that's acceptable behavior
            pass
    
    def test_matrix_with_invalid_values(self):
        """Test with matrix containing invalid values."""
        matrix = [["1", "2", "1"], ["0", "1", "0"]]  # "2" is invalid
        # The algorithm might treat "2" as "1" since it's not "0"
        result = self.solution.maximalRectangle(matrix)
        assert isinstance(result, int)
        assert result >= 0
    
    def test_matrix_with_numeric_values(self):
        """Test with matrix containing numeric values instead of strings."""
        try:
            matrix = [[1, 0, 1], [0, 1, 0]]  # Numbers instead of strings
            result = self.solution.maximalRectangle(matrix)
            assert isinstance(result, int)
        except (TypeError, AttributeError):
            # If it crashes due to string comparison, that's expected
            pass
    
    def test_empty_rows(self):
        """Test with matrix containing empty rows."""
        try:
            matrix = [["1", "1"], [], ["1", "1"]]
            result = self.solution.maximalRectangle(matrix)
            assert isinstance(result, int)
        except (IndexError, TypeError):
            # If it crashes, that's acceptable behavior
            pass
    
    def test_inconsistent_row_lengths(self):
        """Test with matrix having inconsistent row lengths."""
        try:
            matrix = [["1", "1", "1"], ["0", "1"], ["1", "1", "1"]]
            result = self.solution.maximalRectangle(matrix)
            assert isinstance(result, int)
        except (IndexError, TypeError):
            # If it crashes, that's acceptable behavior
            pass


class TestLargestRectangleAreaErrorHandling:
    """Test error handling for largestRectangleArea method."""
    
    def setup_method(self):
        """Set up test instance."""
        self.solution = Solution()
    
    def test_none_heights(self):
        """Test with None heights."""
        try:
            result = self.solution.largestRectangleArea(None)
            assert result == 0
        except (TypeError, AttributeError):
            # If it crashes, that's acceptable behavior
            pass
    
    def test_negative_heights(self):
        """Test with negative heights."""
        heights = [2, -1, 3, -2, 4]
        # The algorithm might not handle negative heights correctly
        result = self.solution.largestRectangleArea(heights)
        assert isinstance(result, int)
    
    def test_non_numeric_heights(self):
        """Test with non-numeric heights."""
        try:
            heights = [1, "2", 3, None, 5]
            result = self.solution.largestRectangleArea(heights)
            assert isinstance(result, int)
        except (TypeError, AttributeError):
            # If it crashes, that's acceptable behavior
            pass
    
    def test_very_large_heights(self):
        """Test with very large heights."""
        heights = [2**30, 2**30, 2**30]
        result = self.solution.largestRectangleArea(heights)
        assert result == 3 * (2**30)


class TestMaximalRectangleStressTests:
    """Stress tests for robustness."""
    
    def setup_method(self):
        """Set up test instance."""
        self.solution = Solution()
    
    def test_random_patterns(self):
        """Test with random patterns."""
        random.seed(42)  # For reproducible tests
        
        for _ in range(10):
            rows = random.randint(3, 15)
            cols = random.randint(3, 15)
            
            matrix = []
            for i in range(rows):
                row = []
                for j in range(cols):
                    row.append(random.choice(["0", "1"]))
                matrix.append(row)
            
            result = self.solution.maximalRectangle(matrix)
            assert isinstance(result, int)
            assert 0 <= result <= rows * cols
    
    def test_alternating_patterns(self):
        """Test with alternating patterns."""
        patterns = [
            # Horizontal stripes
            lambda i, j: "1" if i % 2 == 0 else "0",
            # Vertical stripes
            lambda i, j: "1" if j % 2 == 0 else "0",
            # Checkerboard
            lambda i, j: "1" if (i + j) % 2 == 0 else "0",
            # Diagonal
            lambda i, j: "1" if i == j else "0",
        ]
        
        for pattern_func in patterns:
            matrix = []
            for i in range(8):
                row = []
                for j in range(8):
                    row.append(pattern_func(i, j))
                matrix.append(row)
            
            result = self.solution.maximalRectangle(matrix)
            assert isinstance(result, int)
            assert result >= 0
    
    def test_edge_rectangles(self):
        """Test rectangles at various edges."""
        size = 10
        
        # Rectangle at top-left
        matrix = [["0"] * size for _ in range(size)]
        for i in range(3):
            for j in range(3):
                matrix[i][j] = "1"
        
        result = self.solution.maximalRectangle(matrix)
        assert result == 9
        
        # Rectangle at bottom-right
        matrix = [["0"] * size for _ in range(size)]
        for i in range(size-3, size):
            for j in range(size-3, size):
                matrix[i][j] = "1"
        
        result = self.solution.maximalRectangle(matrix)
        assert result == 9
    
    def test_multiple_disconnected_rectangles(self):
        """Test with multiple disconnected rectangles."""
        matrix = [
            ["1", "1", "0", "1", "1"],
            ["1", "1", "0", "1", "1"],
            ["0", "0", "0", "0", "0"],
            ["1", "1", "0", "1", "1"],
            ["1", "1", "0", "1", "1"]
        ]
        
        result = self.solution.maximalRectangle(matrix)
        assert result == 4  # 2x2 rectangles


class TestMaximalRectangleSpecialCases:
    """Test special cases and corner conditions."""
    
    def setup_method(self):
        """Set up test instance."""
        self.solution = Solution()
    
    def test_single_one_in_zeros(self):
        """Test single '1' surrounded by zeros."""
        matrix = [
            ["0", "0", "0"],
            ["0", "1", "0"],
            ["0", "0", "0"]
        ]
        result = self.solution.maximalRectangle(matrix)
        assert result == 1
    
    def test_hollow_rectangle(self):
        """Test hollow rectangle pattern."""
        matrix = [
            ["1", "1", "1", "1"],
            ["1", "0", "0", "1"],
            ["1", "0", "0", "1"],
            ["1", "1", "1", "1"]
        ]
        result = self.solution.maximalRectangle(matrix)
        assert result == 4  # Top, bottom, left, or right edge
    
    def test_plus_pattern(self):
        """Test plus-shaped pattern."""
        matrix = [
            ["0", "0", "1", "0", "0"],
            ["0", "0", "1", "0", "0"],
            ["1", "1", "1", "1", "1"],
            ["0", "0", "1", "0", "0"],
            ["0", "0", "1", "0", "0"]
        ]
        result = self.solution.maximalRectangle(matrix)
        assert result == 5  # Middle row
    
    def test_t_pattern(self):
        """Test T-shaped pattern."""
        matrix = [
            ["1", "1", "1", "1", "1"],
            ["0", "0", "1", "0", "0"],
            ["0", "0", "1", "0", "0"],
            ["0", "0", "1", "0", "0"]
        ]
        result = self.solution.maximalRectangle(matrix)
        assert result == 5  # Top row


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v"])
