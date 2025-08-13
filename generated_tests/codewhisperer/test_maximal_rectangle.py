import pytest
import time
from leetcode_problems.maximal_rectangle import Solution


class TestLargestRectangleArea:
    """Test cases for the largestRectangleArea helper method."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_empty_heights(self):
        """Test with empty heights array."""
        assert self.solution.largestRectangleArea([]) == 0
    
    def test_single_bar(self):
        """Test with single bar."""
        assert self.solution.largestRectangleArea([5]) == 5
        assert self.solution.largestRectangleArea([0]) == 0
        assert self.solution.largestRectangleArea([1]) == 1
    
    def test_ascending_heights(self):
        """Test with ascending heights."""
        assert self.solution.largestRectangleArea([1, 2, 3, 4, 5]) == 9
    
    def test_descending_heights(self):
        """Test with descending heights."""
        assert self.solution.largestRectangleArea([5, 4, 3, 2, 1]) == 9
    
    def test_uniform_heights(self):
        """Test with uniform heights."""
        assert self.solution.largestRectangleArea([3, 3, 3, 3]) == 12
        assert self.solution.largestRectangleArea([1, 1, 1]) == 3
    
    def test_mixed_heights(self):
        """Test with mixed heights pattern."""
        assert self.solution.largestRectangleArea([2, 1, 5, 6, 2, 3]) == 10
        assert self.solution.largestRectangleArea([6, 2, 5, 4, 5, 1, 6]) == 12
    
    def test_zero_heights(self):
        """Test with zero heights in array."""
        assert self.solution.largestRectangleArea([0, 0, 0]) == 0
        assert self.solution.largestRectangleArea([1, 0, 1]) == 1
        assert self.solution.largestRectangleArea([2, 0, 2, 1]) == 2


class TestMaximalRectangle:
    """Comprehensive test cases for maximalRectangle method."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_empty_matrix(self):
        """Test with empty matrix."""
        assert self.solution.maximalRectangle([]) == 0
    
    def test_single_cell_zero(self):
        """Test with single cell containing zero."""
        assert self.solution.maximalRectangle([["0"]]) == 0
    
    def test_single_cell_one(self):
        """Test with single cell containing one."""
        assert self.solution.maximalRectangle([["1"]]) == 1
    
    def test_single_row_all_zeros(self):
        """Test with single row of all zeros."""
        assert self.solution.maximalRectangle([["0", "0", "0"]]) == 0
    
    def test_single_row_all_ones(self):
        """Test with single row of all ones."""
        assert self.solution.maximalRectangle([["1", "1", "1"]]) == 3
    
    def test_single_row_mixed(self):
        """Test with single row of mixed values."""
        assert self.solution.maximalRectangle([["1", "0", "1", "1"]]) == 2
    
    def test_single_column_all_zeros(self):
        """Test with single column of all zeros."""
        assert self.solution.maximalRectangle([["0"], ["0"], ["0"]]) == 0
    
    def test_single_column_all_ones(self):
        """Test with single column of all ones."""
        assert self.solution.maximalRectangle([["1"], ["1"], ["1"]]) == 3
    
    def test_single_column_mixed(self):
        """Test with single column of mixed values."""
        assert self.solution.maximalRectangle([["1"], ["0"], ["1"], ["1"]]) == 2
    
    def test_all_zeros_matrix(self):
        """Test with matrix of all zeros."""
        matrix = [["0", "0"], ["0", "0"]]
        assert self.solution.maximalRectangle(matrix) == 0
    
    def test_all_ones_matrix(self):
        """Test with matrix of all ones."""
        matrix = [["1", "1"], ["1", "1"]]
        assert self.solution.maximalRectangle(matrix) == 4
        
        matrix = [["1", "1", "1"], ["1", "1", "1"]]
        assert self.solution.maximalRectangle(matrix) == 6
    
    def test_leetcode_example_1(self):
        """Test with LeetCode example 1."""
        matrix = [
            ["1", "0", "1", "0", "0"],
            ["1", "0", "1", "1", "1"],
            ["1", "1", "1", "1", "1"],
            ["1", "0", "0", "1", "0"]
        ]
        assert self.solution.maximalRectangle(matrix) == 6
    
    def test_rectangle_at_top_left(self):
        """Test with rectangle at top-left corner."""
        matrix = [
            ["1", "1", "0"],
            ["1", "1", "0"],
            ["0", "0", "0"]
        ]
        assert self.solution.maximalRectangle(matrix) == 4
    
    def test_rectangle_at_bottom_right(self):
        """Test with rectangle at bottom-right corner."""
        matrix = [
            ["0", "0", "0"],
            ["0", "1", "1"],
            ["0", "1", "1"]
        ]
        assert self.solution.maximalRectangle(matrix) == 4
    
    def test_l_shaped_pattern(self):
        """Test with L-shaped pattern."""
        matrix = [
            ["1", "0", "0"],
            ["1", "0", "0"],
            ["1", "1", "1"]
        ]
        assert self.solution.maximalRectangle(matrix) == 3
    
    def test_diagonal_pattern(self):
        """Test with diagonal pattern."""
        matrix = [
            ["1", "0", "0"],
            ["0", "1", "0"],
            ["0", "0", "1"]
        ]
        assert self.solution.maximalRectangle(matrix) == 1
    
    def test_checkerboard_pattern(self):
        """Test with checkerboard pattern."""
        matrix = [
            ["1", "0", "1"],
            ["0", "1", "0"],
            ["1", "0", "1"]
        ]
        assert self.solution.maximalRectangle(matrix) == 1
    
    def test_vertical_rectangle(self):
        """Test with tall vertical rectangle."""
        matrix = [
            ["0", "1", "0"],
            ["0", "1", "0"],
            ["0", "1", "0"],
            ["0", "1", "0"]
        ]
        assert self.solution.maximalRectangle(matrix) == 4
    
    def test_horizontal_rectangle(self):
        """Test with wide horizontal rectangle."""
        matrix = [
            ["0", "0", "0", "0"],
            ["1", "1", "1", "1"],
            ["0", "0", "0", "0"]
        ]
        assert self.solution.maximalRectangle(matrix) == 4
    
    def test_multiple_rectangles(self):
        """Test with multiple separate rectangles."""
        matrix = [
            ["1", "1", "0", "1"],
            ["1", "1", "0", "1"],
            ["0", "0", "0", "0"],
            ["1", "0", "0", "1"]
        ]
        assert self.solution.maximalRectangle(matrix) == 4
    
    def test_complex_pattern(self):
        """Test with complex pattern."""
        matrix = [
            ["1", "1", "1", "1", "0"],
            ["1", "1", "1", "1", "0"],
            ["1", "1", "1", "0", "0"],
            ["1", "1", "0", "0", "0"]
        ]
        # The actual maximum rectangle is 3x3 = 9
        assert self.solution.maximalRectangle(matrix) == 9
    
    def test_large_square(self):
        """Test with large square matrix."""
        matrix = [
            ["1", "1", "1", "1"],
            ["1", "1", "1", "1"],
            ["1", "1", "1", "1"],
            ["1", "1", "1", "1"]
        ]
        assert self.solution.maximalRectangle(matrix) == 16
    
    def test_interrupted_rectangle(self):
        """Test with rectangle interrupted by zero."""
        matrix = [
            ["1", "1", "1"],
            ["1", "0", "1"],
            ["1", "1", "1"]
        ]
        # The maximum rectangle is the top row: 1x3 = 3
        assert self.solution.maximalRectangle(matrix) == 3


class TestEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_very_large_matrix_all_ones(self):
        """Test performance with large matrix of all ones."""
        size = 100
        matrix = [["1"] * size for _ in range(size)]
        result = self.solution.maximalRectangle(matrix)
        assert result == size * size
    
    def test_very_large_matrix_all_zeros(self):
        """Test performance with large matrix of all zeros."""
        size = 100
        matrix = [["0"] * size for _ in range(size)]
        result = self.solution.maximalRectangle(matrix)
        assert result == 0
    
    def test_wide_matrix(self):
        """Test with very wide matrix."""
        matrix = [["1"] * 1000]
        result = self.solution.maximalRectangle(matrix)
        assert result == 1000
    
    def test_tall_matrix(self):
        """Test with very tall matrix."""
        matrix = [["1"] for _ in range(1000)]
        result = self.solution.maximalRectangle(matrix)
        assert result == 1000
    
    def test_alternating_rows(self):
        """Test with alternating row patterns."""
        matrix = [
            ["1", "1", "1", "1"],
            ["0", "0", "0", "0"],
            ["1", "1", "1", "1"],
            ["0", "0", "0", "0"]
        ]
        assert self.solution.maximalRectangle(matrix) == 4
    
    def test_alternating_columns(self):
        """Test with alternating column patterns."""
        matrix = [
            ["1", "0", "1", "0"],
            ["1", "0", "1", "0"],
            ["1", "0", "1", "0"]
        ]
        assert self.solution.maximalRectangle(matrix) == 3


class TestPerformance:
    """Performance-focused test cases."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_performance_large_histogram(self):
        """Test performance with large histogram."""
        heights = list(range(1000, 0, -1))  # Descending heights
        
        start_time = time.time()
        result = self.solution.largestRectangleArea(heights)
        end_time = time.time()
        
        assert result > 0
        assert end_time - start_time < 1.0  # Should complete in under 1 second
    
    def test_performance_large_matrix(self):
        """Test performance with moderately large matrix."""
        # Create a 50x50 matrix with pattern
        matrix = []
        for i in range(50):
            row = []
            for j in range(50):
                if (i + j) % 3 == 0:
                    row.append("0")
                else:
                    row.append("1")
            matrix.append(row)
        
        start_time = time.time()
        result = self.solution.maximalRectangle(matrix)
        end_time = time.time()
        
        assert result >= 0
        assert end_time - start_time < 2.0  # Should complete in under 2 seconds
    
    def test_worst_case_performance(self):
        """Test worst-case performance scenario."""
        # Pyramid pattern - worst case for histogram algorithm
        size = 100
        matrix = []
        for i in range(size):
            row = ["0"] * (size - i - 1) + ["1"] * (2 * i + 1) + ["0"] * (size - i - 1)
            if len(row) > size:
                row = row[:size]
            elif len(row) < size:
                row.extend(["0"] * (size - len(row)))
            matrix.append(row)
        
        start_time = time.time()
        result = self.solution.maximalRectangle(matrix)
        end_time = time.time()
        
        assert result > 0
        assert end_time - start_time < 3.0  # Should complete in reasonable time


class TestInputValidation:
    """Test input validation and error handling."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_none_input(self):
        """Test with None input."""
        assert self.solution.maximalRectangle(None) == 0
    
    def test_empty_rows(self):
        """Test with empty rows in matrix."""
        matrix = [[]]
        # Current implementation handles empty rows gracefully
        result = self.solution.maximalRectangle(matrix)
        assert result == 0
    
    def test_inconsistent_row_lengths(self):
        """Test behavior with inconsistent row lengths."""
        matrix = [
            ["1", "1"],
            ["1", "1", "1"],  # Different length
            ["1", "1"]
        ]
        # Current implementation uses first row length, may cause issues
        # but doesn't necessarily raise IndexError immediately
        try:
            result = self.solution.maximalRectangle(matrix)
            assert result >= 0  # Should return some valid result
        except IndexError:
            # If it does raise IndexError, that's also acceptable behavior
            pass


class TestSpecialCases:
    """Test special mathematical cases."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_maximum_possible_rectangle(self):
        """Test with maximum possible rectangle in small matrix."""
        matrix = [["1"] * 10 for _ in range(10)]
        assert self.solution.maximalRectangle(matrix) == 100
    
    def test_minimum_possible_rectangle(self):
        """Test with minimum possible rectangle."""
        matrix = [
            ["0", "0", "0"],
            ["0", "1", "0"],
            ["0", "0", "0"]
        ]
        assert self.solution.maximalRectangle(matrix) == 1
    
    def test_no_rectangle_possible(self):
        """Test when no rectangle is possible."""
        matrix = [["0"] * 5 for _ in range(5)]
        assert self.solution.maximalRectangle(matrix) == 0


if __name__ == "__main__":
    pytest.main([__file__, "-v"])