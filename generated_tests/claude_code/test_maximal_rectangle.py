import pytest
import time
from leetcode_problems.maximal_rectangle import Solution


class TestLargestRectangleArea:
    def setup_method(self):
        self.solution = Solution()

    def test_empty_heights_array(self):
        assert self.solution.largestRectangleArea([]) == 0

    def test_none_heights_array(self):
        assert self.solution.largestRectangleArea(None) == 0

    def test_single_height_zero(self):
        assert self.solution.largestRectangleArea([0]) == 0

    def test_single_height_positive(self):
        assert self.solution.largestRectangleArea([5]) == 5

    def test_two_equal_heights(self):
        assert self.solution.largestRectangleArea([3, 3]) == 6

    def test_two_increasing_heights(self):
        assert self.solution.largestRectangleArea([2, 4]) == 4

    def test_two_decreasing_heights(self):
        assert self.solution.largestRectangleArea([4, 2]) == 4

    def test_all_same_heights(self):
        assert self.solution.largestRectangleArea([3, 3, 3, 3]) == 12

    def test_strictly_increasing_heights(self):
        assert self.solution.largestRectangleArea([1, 2, 3, 4, 5]) == 9

    def test_strictly_decreasing_heights(self):
        assert self.solution.largestRectangleArea([5, 4, 3, 2, 1]) == 9

    def test_mountain_pattern_heights(self):
        assert self.solution.largestRectangleArea([1, 2, 3, 2, 1]) == 6

    def test_valley_pattern_heights(self):
        assert self.solution.largestRectangleArea([3, 1, 2, 1, 3]) == 5

    def test_plateau_pattern_heights(self):
        # Rectangle of width 5 and height 2, or width 3 and height 3
        # Algorithm finds max(5*2, 3*3) = max(10, 9) = 10
        assert self.solution.largestRectangleArea([2, 3, 3, 3, 2]) == 10

    def test_heights_with_zeros(self):
        assert self.solution.largestRectangleArea([2, 0, 3, 0, 4]) == 4

    def test_heights_all_zeros(self):
        assert self.solution.largestRectangleArea([0, 0, 0, 0]) == 0

    def test_heights_with_single_peak(self):
        assert self.solution.largestRectangleArea([1, 1, 5, 1, 1]) == 5

    def test_histogram_leetcode_example(self):
        # Classic example: [2,1,5,6,2,3]
        assert self.solution.largestRectangleArea([2, 1, 5, 6, 2, 3]) == 10

    def test_large_single_height(self):
        assert self.solution.largestRectangleArea([100]) == 100

    def test_irregular_pattern(self):
        assert self.solution.largestRectangleArea([6, 2, 5, 4, 5, 1, 6]) == 12


class TestMaximalRectangle:
    def setup_method(self):
        self.solution = Solution()

    def test_empty_matrix(self):
        assert self.solution.maximalRectangle([]) == 0

    def test_none_matrix(self):
        # Implementation handles None gracefully by returning 0
        assert self.solution.maximalRectangle(None) == 0

    def test_single_cell_zero(self):
        assert self.solution.maximalRectangle([["0"]]) == 0

    def test_single_cell_one(self):
        assert self.solution.maximalRectangle([["1"]]) == 1

    def test_single_row_all_zeros(self):
        assert self.solution.maximalRectangle([["0", "0", "0"]]) == 0

    def test_single_row_all_ones(self):
        assert self.solution.maximalRectangle([["1", "1", "1"]]) == 3

    def test_single_row_mixed(self):
        assert self.solution.maximalRectangle([["1", "0", "1", "1"]]) == 2

    def test_single_column_all_zeros(self):
        matrix = [["0"], ["0"], ["0"]]
        assert self.solution.maximalRectangle(matrix) == 0

    def test_single_column_all_ones(self):
        matrix = [["1"], ["1"], ["1"]]
        assert self.solution.maximalRectangle(matrix) == 3

    def test_single_column_mixed(self):
        matrix = [["1"], ["0"], ["1"], ["1"]]
        assert self.solution.maximalRectangle(matrix) == 2

    def test_2x2_all_zeros(self):
        matrix = [["0", "0"], ["0", "0"]]
        assert self.solution.maximalRectangle(matrix) == 0

    def test_2x2_all_ones(self):
        matrix = [["1", "1"], ["1", "1"]]
        assert self.solution.maximalRectangle(matrix) == 4

    def test_2x2_diagonal_ones(self):
        matrix = [["1", "0"], ["0", "1"]]
        assert self.solution.maximalRectangle(matrix) == 1

    def test_2x2_anti_diagonal_ones(self):
        matrix = [["0", "1"], ["1", "0"]]
        assert self.solution.maximalRectangle(matrix) == 1

    def test_leetcode_example_case(self):
        matrix = [
            ["1", "0", "1", "0", "0"],
            ["1", "0", "1", "1", "1"],
            ["1", "1", "1", "1", "1"],
            ["1", "0", "0", "1", "0"]
        ]
        assert self.solution.maximalRectangle(matrix) == 6

    def test_rectangular_all_ones(self):
        matrix = [
            ["1", "1", "1"],
            ["1", "1", "1"],
            ["1", "1", "1"],
            ["1", "1", "1"]
        ]
        assert self.solution.maximalRectangle(matrix) == 12

    def test_L_shaped_pattern(self):
        matrix = [
            ["1", "0", "0"],
            ["1", "0", "0"],
            ["1", "1", "1"]
        ]
        assert self.solution.maximalRectangle(matrix) == 3

    def test_T_shaped_pattern(self):
        matrix = [
            ["1", "1", "1"],
            ["0", "1", "0"],
            ["0", "1", "0"]
        ]
        assert self.solution.maximalRectangle(matrix) == 3

    def test_checkerboard_pattern(self):
        matrix = [
            ["1", "0", "1"],
            ["0", "1", "0"],
            ["1", "0", "1"]
        ]
        assert self.solution.maximalRectangle(matrix) == 1

    def test_horizontal_stripes(self):
        matrix = [
            ["1", "1", "1", "1"],
            ["0", "0", "0", "0"],
            ["1", "1", "1", "1"],
            ["0", "0", "0", "0"]
        ]
        assert self.solution.maximalRectangle(matrix) == 4

    def test_vertical_stripes(self):
        matrix = [
            ["1", "0", "1", "0"],
            ["1", "0", "1", "0"],
            ["1", "0", "1", "0"]
        ]
        assert self.solution.maximalRectangle(matrix) == 3


class TestMaximalRectangleComplexCases:
    def setup_method(self):
        self.solution = Solution()

    def test_staircase_pattern_ascending(self):
        matrix = [
            ["1", "0", "0", "0"],
            ["1", "1", "0", "0"],
            ["1", "1", "1", "0"],
            ["1", "1", "1", "1"]
        ]
        # Best rectangle is 3x2 in bottom-left area = 6
        assert self.solution.maximalRectangle(matrix) == 6

    def test_staircase_pattern_descending(self):
        matrix = [
            ["1", "1", "1", "1"],
            ["1", "1", "1", "0"],
            ["1", "1", "0", "0"],
            ["1", "0", "0", "0"]
        ]
        # Best rectangle is 3x2 in top-left area = 6
        assert self.solution.maximalRectangle(matrix) == 6

    def test_pyramid_pattern(self):
        matrix = [
            ["0", "1", "0"],
            ["1", "1", "1"],
            ["0", "1", "0"]
        ]
        assert self.solution.maximalRectangle(matrix) == 3

    def test_hollow_rectangle(self):
        matrix = [
            ["1", "1", "1", "1"],
            ["1", "0", "0", "1"],
            ["1", "0", "0", "1"],
            ["1", "1", "1", "1"]
        ]
        assert self.solution.maximalRectangle(matrix) == 4

    def test_multiple_rectangles_same_size(self):
        matrix = [
            ["1", "1", "0", "1", "1"],
            ["1", "1", "0", "1", "1"],
            ["0", "0", "0", "0", "0"],
            ["1", "1", "0", "1", "1"]
        ]
        assert self.solution.maximalRectangle(matrix) == 4

    def test_nested_rectangles(self):
        matrix = [
            ["1", "1", "1", "1", "1"],
            ["1", "0", "0", "0", "1"],
            ["1", "0", "1", "0", "1"],
            ["1", "0", "0", "0", "1"],
            ["1", "1", "1", "1", "1"]
        ]
        assert self.solution.maximalRectangle(matrix) == 5

    def test_sparse_ones_pattern(self):
        matrix = [
            ["1", "0", "0", "0", "1"],
            ["0", "0", "1", "0", "0"],
            ["0", "1", "1", "1", "0"],
            ["1", "0", "0", "0", "1"]
        ]
        assert self.solution.maximalRectangle(matrix) == 3

    def test_corner_rectangles(self):
        matrix = [
            ["1", "1", "0", "1", "1"],
            ["1", "1", "0", "1", "1"],
            ["0", "0", "0", "0", "0"],
            ["1", "1", "0", "1", "1"],
            ["1", "1", "0", "1", "1"]
        ]
        assert self.solution.maximalRectangle(matrix) == 4


class TestMaximalRectangleEdgeCases:
    def setup_method(self):
        self.solution = Solution()

    def test_very_wide_matrix(self):
        # 1x10 matrix
        matrix = [["1"] * 10]
        assert self.solution.maximalRectangle(matrix) == 10

    def test_very_tall_matrix(self):
        # 10x1 matrix
        matrix = [["1"] for _ in range(10)]
        assert self.solution.maximalRectangle(matrix) == 10

    def test_large_square_matrix(self):
        # 5x5 all ones
        matrix = [["1"] * 5 for _ in range(5)]
        assert self.solution.maximalRectangle(matrix) == 25

    def test_alternating_rows(self):
        matrix = [
            ["1", "1", "1", "1"],
            ["0", "0", "0", "0"],
            ["1", "1", "1", "1"],
            ["0", "0", "0", "0"],
            ["1", "1", "1", "1"]
        ]
        assert self.solution.maximalRectangle(matrix) == 4

    def test_alternating_columns(self):
        matrix = [
            ["1", "0", "1", "0", "1"],
            ["1", "0", "1", "0", "1"],
            ["1", "0", "1", "0", "1"]
        ]
        assert self.solution.maximalRectangle(matrix) == 3

    def test_matrix_with_irregular_shape(self):
        # Test what happens if matrix rows have different lengths
        # This should not occur per problem statement, but tests robustness
        matrix = [
            ["1", "1", "1"],
            ["1", "1"],  # Shorter row
            ["1", "1", "1"]
        ]
        # This may cause index errors - depends on implementation
        with pytest.raises(IndexError):
            self.solution.maximalRectangle(matrix)

    def test_non_binary_values(self):
        # Matrix with values other than "0" and "1"
        matrix = [
            ["2", "1"],
            ["1", "0"]
        ]
        # Implementation treats non-"0" as "1"
        assert self.solution.maximalRectangle(matrix) == 2

    def test_integer_matrix_instead_of_strings(self):
        # Test with integer matrix instead of string matrix
        matrix = [
            [1, 1, 0],
            [1, 1, 1],
            [0, 1, 1]
        ]
        # All non-zero integers are treated as '1', so entire matrix becomes effectively all 1s
        # Resulting in a 3x3 rectangle = 9
        assert self.solution.maximalRectangle(matrix) == 9


class TestMaximalRectanglePerformance:
    def setup_method(self):
        self.solution = Solution()

    def test_large_matrix_all_ones_performance(self):
        # Test with reasonably large matrix
        size = 50
        matrix = [["1"] * size for _ in range(size)]
        
        start_time = time.time()
        result = self.solution.maximalRectangle(matrix)
        end_time = time.time()
        
        assert result == size * size
        assert end_time - start_time < 1.0  # Should complete quickly

    def test_large_matrix_all_zeros_performance(self):
        # Test with large matrix of all zeros
        size = 50
        matrix = [["0"] * size for _ in range(size)]
        
        start_time = time.time()
        result = self.solution.maximalRectangle(matrix)
        end_time = time.time()
        
        assert result == 0
        assert end_time - start_time < 1.0  # Should complete quickly

    def test_worst_case_performance(self):
        # Staircase pattern - potentially worst case for algorithm
        size = 30
        matrix = []
        for i in range(size):
            row = ["1"] * (i + 1) + ["0"] * (size - i - 1)
            matrix.append(row)
        
        start_time = time.time()
        result = self.solution.maximalRectangle(matrix)
        end_time = time.time()
        
        assert result >= 1  # Should find at least one rectangle
        assert end_time - start_time < 2.0  # Should complete reasonably quickly

    def test_checkerboard_performance(self):
        # Checkerboard pattern - many small rectangles
        size = 40
        matrix = []
        for i in range(size):
            row = []
            for j in range(size):
                row.append("1" if (i + j) % 2 == 0 else "0")
            matrix.append(row)
        
        start_time = time.time()
        result = self.solution.maximalRectangle(matrix)
        end_time = time.time()
        
        assert result == 1  # Only single cell rectangles possible
        assert end_time - start_time < 1.0


class TestLargestRectangleAreaEdgeCases:
    def setup_method(self):
        self.solution = Solution()

    def test_very_large_heights(self):
        # Test with large height values
        heights = [1000000, 999999, 1000000]
        result = self.solution.largestRectangleArea(heights)
        # Best rectangle: width=3, height=999999 = 2999997
        assert result == 2999997

    def test_long_histogram_equal_heights(self):
        # Test with very long histogram of equal heights
        heights = [5] * 1000
        result = self.solution.largestRectangleArea(heights)
        assert result == 5000

    def test_long_histogram_increasing(self):
        # Test with long increasing sequence
        heights = list(range(1, 101))  # [1, 2, 3, ..., 100]
        result = self.solution.largestRectangleArea(heights)
        # Maximum area will be at some middle point
        assert result > 0

    def test_single_tall_bar(self):
        # One very tall bar among short ones
        heights = [1, 1, 100, 1, 1]
        result = self.solution.largestRectangleArea(heights)
        assert result == 100

    def test_height_with_duplicate_values(self):
        heights = [3, 3, 1, 1, 1, 3, 3]
        result = self.solution.largestRectangleArea(heights)
        assert result >= 5  # At least the middle section of 1's


class TestMaximalRectangleBoundaryConditions:
    def setup_method(self):
        self.solution = Solution()

    def test_minimum_valid_matrix(self):
        # Smallest possible matrix
        assert self.solution.maximalRectangle([["1"]]) == 1
        assert self.solution.maximalRectangle([["0"]]) == 0

    def test_rectangle_at_edges(self):
        # Rectangle at top-left corner
        matrix = [
            ["1", "1", "0"],
            ["1", "1", "0"],
            ["0", "0", "0"]
        ]
        assert self.solution.maximalRectangle(matrix) == 4

        # Rectangle at bottom-right corner
        matrix = [
            ["0", "0", "0"],
            ["0", "1", "1"],
            ["0", "1", "1"]
        ]
        assert self.solution.maximalRectangle(matrix) == 4

    def test_rectangle_spanning_full_matrix(self):
        # Rectangle that spans the entire matrix
        matrix = [
            ["1", "1", "1"],
            ["1", "1", "1"]
        ]
        assert self.solution.maximalRectangle(matrix) == 6

    def test_no_rectangle_possible(self):
        # Matrix where no rectangle > 1 is possible
        matrix = [
            ["1", "0", "1"],
            ["0", "1", "0"],
            ["1", "0", "1"]
        ]
        assert self.solution.maximalRectangle(matrix) == 1


if __name__ == "__main__":
    pytest.main([__file__, "-v"])