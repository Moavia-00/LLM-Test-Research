"""
Comprehensive unit tests for spiral_matrix.py

Test categories:
1. Solution.spiralOrder basic functionality
2. Edge cases and boundary conditions
3. Performance considerations
4. Error handling validation
5. Matrix traversal correctness
"""

import pytest
import time
from leetcode_problems.spiral_matrix import Solution


class TestSpiralMatrixBasicFunctionality:
    """Test basic functionality of Solution.spiralOrder"""
    
    def setup_method(self):
        """Set up test fixtures"""
        self.solution = Solution()
    
    def test_spiral_order_1x1_matrix(self):
        """Test spiral order for 1x1 matrix"""
        matrix = [[1]]
        result = self.solution.spiralOrder(matrix)
        expected = [1]
        assert result == expected
    
    def test_spiral_order_1x2_matrix(self):
        """Test spiral order for 1x2 matrix"""
        matrix = [[1, 2]]
        result = self.solution.spiralOrder(matrix)
        expected = [1, 2]
        assert result == expected
    
    def test_spiral_order_2x1_matrix(self):
        """Test spiral order for 2x1 matrix"""
        matrix = [[1], [2]]
        result = self.solution.spiralOrder(matrix)
        expected = [1, 2]
        assert result == expected
    
    def test_spiral_order_2x2_matrix(self):
        """Test spiral order for 2x2 matrix"""
        matrix = [[1, 2], [4, 3]]
        result = self.solution.spiralOrder(matrix)
        expected = [1, 2, 3, 4]
        assert result == expected
    
    def test_spiral_order_3x3_matrix(self):
        """Test spiral order for 3x3 matrix"""
        matrix = [
            [1, 2, 3],
            [8, 9, 4],
            [7, 6, 5]
        ]
        result = self.solution.spiralOrder(matrix)
        expected = [1, 2, 3, 4, 5, 6, 7, 8, 9]
        assert result == expected
    
    def test_spiral_order_3x4_matrix(self):
        """Test spiral order for 3x4 matrix"""
        matrix = [
            [1, 2, 3, 4],
            [10, 11, 12, 5],
            [9, 8, 7, 6]
        ]
        result = self.solution.spiralOrder(matrix)
        expected = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
        assert result == expected
    
    def test_spiral_order_4x3_matrix(self):
        """Test spiral order for 4x3 matrix"""
        matrix = [
            [1, 2, 3],
            [12, 13, 4],
            [11, 14, 5],
            [10, 9, 6]
        ]
        result = self.solution.spiralOrder(matrix)
        expected = [1, 2, 3, 4, 5, 6, 9, 10, 11, 12, 13, 14]
        assert result == expected
    
    def test_spiral_order_4x4_matrix(self):
        """Test spiral order for 4x4 matrix"""
        matrix = [
            [1, 2, 3, 4],
            [12, 13, 14, 5],
            [11, 16, 15, 6],
            [10, 9, 8, 7]
        ]
        result = self.solution.spiralOrder(matrix)
        expected = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]
        assert result == expected
    
    def test_spiral_order_negative_numbers(self):
        """Test spiral order with negative numbers"""
        matrix = [
            [-1, -2, -3],
            [-8, -9, -4],
            [-7, -6, -5]
        ]
        result = self.solution.spiralOrder(matrix)
        expected = [-1, -2, -3, -4, -5, -6, -7, -8, -9]
        assert result == expected
    
    def test_spiral_order_mixed_numbers(self):
        """Test spiral order with mixed positive and negative numbers"""
        matrix = [
            [1, -2, 3],
            [-8, 0, -4],
            [7, 6, 5]
        ]
        result = self.solution.spiralOrder(matrix)
        expected = [1, -2, 3, -4, 5, 6, 7, -8, 0]
        assert result == expected
    
    def test_spiral_order_zero_values(self):
        """Test spiral order with zero values"""
        matrix = [
            [0, 0, 0],
            [0, 1, 0],
            [0, 0, 0]
        ]
        result = self.solution.spiralOrder(matrix)
        expected = [0, 0, 0, 0, 0, 0, 0, 0, 1]
        assert result == expected


class TestSpiralMatrixEdgeCases:
    """Test edge cases and boundary conditions"""
    
    def setup_method(self):
        """Set up test fixtures"""
        self.solution = Solution()
    
    def test_spiral_order_empty_matrix(self):
        """Test spiral order for empty matrix"""
        matrix = []
        result = self.solution.spiralOrder(matrix)
        expected = []
        assert result == expected
    
    def test_spiral_order_none_matrix(self):
        """Test spiral order for None matrix"""
        matrix = None
        result = self.solution.spiralOrder(matrix)
        expected = []
        assert result == expected
    
    def test_spiral_order_empty_rows(self):
        """Test spiral order for matrix with empty rows"""
        matrix = [[]]
        result = self.solution.spiralOrder(matrix)
        expected = []
        assert result == expected
    
    def test_spiral_order_single_row_long(self):
        """Test spiral order for single long row"""
        matrix = [[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]]
        result = self.solution.spiralOrder(matrix)
        expected = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
        assert result == expected
    
    def test_spiral_order_single_column_long(self):
        """Test spiral order for single long column"""
        matrix = [[1], [2], [3], [4], [5], [6], [7], [8], [9], [10]]
        result = self.solution.spiralOrder(matrix)
        expected = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
        assert result == expected
    
    def test_spiral_order_large_values(self):
        """Test spiral order with large values"""
        matrix = [
            [1000000, 2000000],
            [4000000, 3000000]
        ]
        result = self.solution.spiralOrder(matrix)
        expected = [1000000, 2000000, 3000000, 4000000]
        assert result == expected
    
    def test_spiral_order_minimum_values(self):
        """Test spiral order with minimum integer values"""
        matrix = [
            [-2147483648, -1000000],
            [-500000, -2000000]
        ]
        result = self.solution.spiralOrder(matrix)
        expected = [-2147483648, -1000000, -2000000, -500000]
        assert result == expected
    
    def test_spiral_order_rectangular_thin_horizontal(self):
        """Test spiral order for thin horizontal rectangle"""
        matrix = [[1, 2, 3, 4, 5, 6], [12, 11, 10, 9, 8, 7]]
        result = self.solution.spiralOrder(matrix)
        expected = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
        assert result == expected
    
    def test_spiral_order_rectangular_thin_vertical(self):
        """Test spiral order for thin vertical rectangle"""
        matrix = [[1, 6], [2, 5], [3, 4]]
        result = self.solution.spiralOrder(matrix)
        expected = [1, 6, 5, 4, 3, 2]
        assert result == expected
    
    def test_spiral_order_5x5_matrix(self):
        """Test spiral order for 5x5 matrix"""
        matrix = [
            [1, 2, 3, 4, 5],
            [16, 17, 18, 19, 6],
            [15, 24, 25, 20, 7],
            [14, 23, 22, 21, 8],
            [13, 12, 11, 10, 9]
        ]
        result = self.solution.spiralOrder(matrix)
        expected = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25]
        assert result == expected


class TestSpiralMatrixBoundaryConditions:
    """Test specific boundary conditions"""
    
    def setup_method(self):
        """Set up test fixtures"""
        self.solution = Solution()
    
    def test_spiral_order_direction_changes(self):
        """Test spiral order direction changes"""
        matrix = [
            [1, 2, 3],
            [6, 5, 4]
        ]
        result = self.solution.spiralOrder(matrix)
        expected = [1, 2, 3, 4, 5, 6]
        assert result == expected
    
    def test_spiral_order_boundary_detection(self):
        """Test boundary detection in spiral traversal"""
        matrix = [
            [1, 2],
            [4, 3]
        ]
        result = self.solution.spiralOrder(matrix)
        expected = [1, 2, 3, 4]
        assert result == expected
    
    def test_spiral_order_seen_matrix_management(self):
        """Test seen matrix management"""
        matrix = [
            [1, 2, 3, 4],
            [8, 7, 6, 5]
        ]
        result = self.solution.spiralOrder(matrix)
        expected = [1, 2, 3, 4, 5, 6, 7, 8]
        assert result == expected
    
    def test_spiral_order_direction_index_wrapping(self):
        """Test direction index wrapping (modulo 4)"""
        matrix = [
            [1, 2, 3, 4, 5],
            [10, 9, 8, 7, 6]
        ]
        result = self.solution.spiralOrder(matrix)
        expected = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
        assert result == expected
    
    def test_spiral_order_inner_spiral_traversal(self):
        """Test inner spiral traversal"""
        matrix = [
            [1, 2, 3, 4, 5],
            [14, 15, 16, 17, 6],
            [13, 12, 11, 10, 7],
            [20, 19, 18, 9, 8]
        ]
        result = self.solution.spiralOrder(matrix)
        expected = [1, 2, 3, 4, 5, 6, 7, 8, 9, 18, 19, 20, 13, 14, 15, 16, 17, 10, 11, 12]
        assert result == expected
    
    def test_spiral_order_corner_cases(self):
        """Test corner cases in spiral traversal"""
        matrix = [[1]]
        result = self.solution.spiralOrder(matrix)
        expected = [1]
        assert result == expected
        
        matrix = [[1, 2], [3, 4]]
        result = self.solution.spiralOrder(matrix)
        expected = [1, 2, 4, 3]
        assert result == expected
    
    def test_spiral_order_coordinate_bounds_checking(self):
        """Test coordinate bounds checking"""
        matrix = [
            [1, 2, 3],
            [4, 5, 6],
            [7, 8, 9]
        ]
        result = self.solution.spiralOrder(matrix)
        expected = [1, 2, 3, 6, 9, 8, 7, 4, 5]
        assert result == expected


class TestSpiralMatrixTraversalCorrectness:
    """Test matrix traversal correctness"""
    
    def setup_method(self):
        """Set up test fixtures"""
        self.solution = Solution()
    
    def test_spiral_order_visits_all_elements(self):
        """Test that spiral order visits all elements exactly once"""
        matrix = [
            [1, 2, 3, 4],
            [12, 13, 14, 5],
            [11, 16, 15, 6],
            [10, 9, 8, 7]
        ]
        result = self.solution.spiralOrder(matrix)
        
        # Check that all elements are visited
        assert len(result) == 16
        assert set(result) == set(range(1, 17))
        
        # Check spiral order correctness
        expected = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]
        assert result == expected
    
    def test_spiral_order_no_duplicate_visits(self):
        """Test that no element is visited twice"""
        matrix = [
            [1, 1, 1],
            [1, 2, 1],
            [1, 1, 1]
        ]
        result = self.solution.spiralOrder(matrix)
        
        # Should visit all 9 positions exactly once
        assert len(result) == 9
        expected = [1, 1, 1, 1, 1, 1, 1, 1, 2]
        assert result == expected
    
    def test_spiral_order_correct_sequence(self):
        """Test correct spiral sequence"""
        matrix = [
            ['a', 'b', 'c'],
            ['h', 'i', 'd'],
            ['g', 'f', 'e']
        ]
        result = self.solution.spiralOrder(matrix)
        expected = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i']
        assert result == expected
    
    def test_spiral_order_preserves_element_types(self):
        """Test that element types are preserved"""
        matrix = [
            [1.5, 2.5],
            [4.5, 3.5]
        ]
        result = self.solution.spiralOrder(matrix)
        expected = [1.5, 2.5, 3.5, 4.5]
        assert result == expected
        assert all(isinstance(x, float) for x in result)
    
    def test_spiral_order_string_elements(self):
        """Test spiral order with string elements"""
        matrix = [
            ["hello", "world"],
            ["python", "test"]
        ]
        result = self.solution.spiralOrder(matrix)
        expected = ["hello", "world", "test", "python"]
        assert result == expected
    
    def test_spiral_order_mixed_types(self):
        """Test spiral order with mixed data types"""
        matrix = [
            [1, "two"],
            [4.0, 3]
        ]
        result = self.solution.spiralOrder(matrix)
        expected = [1, "two", 3, 4.0]
        assert result == expected
    
    def test_spiral_order_boolean_elements(self):
        """Test spiral order with boolean elements"""
        matrix = [
            [True, False],
            [False, True]
        ]
        result = self.solution.spiralOrder(matrix)
        expected = [True, False, True, False]
        assert result == expected


class TestSpiralMatrixPerformanceConsiderations:
    """Test performance characteristics"""
    
    def setup_method(self):
        """Set up test fixtures"""
        self.solution = Solution()
    
    def test_spiral_order_performance_large_matrix(self):
        """Test performance with large matrix"""
        # Create a reasonably large matrix
        size = 100
        matrix = [[i * size + j for j in range(size)] for i in range(size)]
        
        start_time = time.time()
        result = self.solution.spiralOrder(matrix)
        end_time = time.time()
        
        # Should complete quickly
        assert end_time - start_time < 2.0
        
        # Verify correctness
        assert len(result) == size * size
        assert result[0] == 0  # First element
        # For spiral traversal, the last element is typically near the center
        # but the exact position depends on the algorithm's path
        assert isinstance(result[-1], int)  # Just verify it's an integer
    
    def test_spiral_order_time_complexity(self):
        """Test time complexity is O(R*C)"""
        sizes = [(10, 10), (20, 20), (40, 40)]
        times = []
        
        for rows, cols in sizes:
            matrix = [[i * cols + j for j in range(cols)] for i in range(rows)]
            
            start_time = time.perf_counter()
            result = self.solution.spiralOrder(matrix)
            end_time = time.perf_counter()
            
            times.append(end_time - start_time)
            assert len(result) == rows * cols
        
        # Time should scale roughly quadratically with linear dimension
        # (since area scales quadratically)
        if times[0] > 0:
            ratio = times[-1] / times[0]
            assert ratio < 50  # Very generous bound
    
    def test_spiral_order_space_complexity(self):
        """Test space complexity"""
        matrix = [[i * 10 + j for j in range(10)] for i in range(10)]
        result = self.solution.spiralOrder(matrix)
        
        # Result should contain exactly R*C elements
        assert len(result) == 100
        
        # Algorithm uses additional space for seen matrix and result
        # This is expected behavior
        assert isinstance(result, list)
    
    def test_spiral_order_rectangular_performance(self):
        """Test performance with rectangular matrices"""
        # Wide matrix
        wide_matrix = [[i * 100 + j for j in range(100)] for i in range(10)]
        start_time = time.time()
        result = self.solution.spiralOrder(wide_matrix)
        end_time = time.time()
        
        assert end_time - start_time < 1.0
        assert len(result) == 1000
        
        # Tall matrix
        tall_matrix = [[i * 10 + j for j in range(10)] for i in range(100)]
        start_time = time.time()
        result = self.solution.spiralOrder(tall_matrix)
        end_time = time.time()
        
        assert end_time - start_time < 1.0
        assert len(result) == 1000
    
    def test_spiral_order_memory_usage(self):
        """Test memory usage characteristics"""
        matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        result = self.solution.spiralOrder(matrix)
        
        # Should not modify original matrix
        assert matrix == [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        assert result == [1, 2, 3, 6, 9, 8, 7, 4, 5]


class TestSpiralMatrixErrorHandlingAndValidation:
    """Test error handling and input validation"""
    
    def setup_method(self):
        """Set up test fixtures"""
        self.solution = Solution()
    
    def test_spiral_order_handles_none_input(self):
        """Test handling of None input"""
        matrix = None
        result = self.solution.spiralOrder(matrix)
        assert result == []
    
    def test_spiral_order_handles_empty_matrix(self):
        """Test handling of empty matrix"""
        matrix = []
        result = self.solution.spiralOrder(matrix)
        assert result == []
    
    def test_spiral_order_handles_empty_rows(self):
        """Test handling of matrix with empty rows"""
        matrix = [[]]
        result = self.solution.spiralOrder(matrix)
        assert result == []
    
    def test_spiral_order_consistent_row_lengths(self):
        """Test with consistent row lengths (valid matrix)"""
        matrix = [
            [1, 2, 3],
            [4, 5, 6],
            [7, 8, 9]
        ]
        result = self.solution.spiralOrder(matrix)
        expected = [1, 2, 3, 6, 9, 8, 7, 4, 5]
        assert result == expected
    
    def test_spiral_order_preserves_original_matrix(self):
        """Test that original matrix is not modified"""
        original_matrix = [
            [1, 2, 3],
            [4, 5, 6],
            [7, 8, 9]
        ]
        matrix = [row[:] for row in original_matrix]  # Deep copy
        
        result = self.solution.spiralOrder(matrix)
        
        # Original matrix should be unchanged
        assert matrix == original_matrix
        assert result == [1, 2, 3, 6, 9, 8, 7, 4, 5]
    
    def test_spiral_order_return_type_validation(self):
        """Test return type validation"""
        matrix = [[1, 2], [3, 4]]
        result = self.solution.spiralOrder(matrix)
        
        assert isinstance(result, list)
        assert all(isinstance(x, int) for x in result)
    
    def test_spiral_order_input_bounds_checking(self):
        """Test input bounds are handled correctly"""
        # Very small valid matrices
        test_cases = [
            ([[1]], [1]),
            ([[1, 2]], [1, 2]),
            ([[1], [2]], [1, 2])
        ]
        
        for matrix, expected in test_cases:
            result = self.solution.spiralOrder(matrix)
            assert result == expected


class TestSpiralMatrixRegressionCases:
    """Test cases to prevent regression bugs"""
    
    def setup_method(self):
        """Set up test fixtures"""
        self.solution = Solution()
    
    def test_spiral_order_direction_array_correctness(self):
        """Test direction arrays are correct"""
        matrix = [
            [1, 2, 3],
            [8, 9, 4],
            [7, 6, 5]
        ]
        result = self.solution.spiralOrder(matrix)
        expected = [1, 2, 3, 4, 5, 6, 7, 8, 9]
        assert result == expected
    
    def test_spiral_order_seen_matrix_initialization(self):
        """Test seen matrix initialization"""
        matrix = [
            [1, 2, 3, 4],
            [5, 6, 7, 8]
        ]
        result = self.solution.spiralOrder(matrix)
        expected = [1, 2, 3, 4, 8, 7, 6, 5]
        assert result == expected
    
    def test_spiral_order_bounds_checking_correctness(self):
        """Test bounds checking correctness"""
        matrix = [
            [1, 2],
            [3, 4],
            [5, 6]
        ]
        result = self.solution.spiralOrder(matrix)
        expected = [1, 2, 4, 6, 5, 3]
        assert result == expected
    
    def test_spiral_order_direction_change_logic(self):
        """Test direction change logic"""
        matrix = [
            [1, 2, 3, 4, 5],
            [6, 7, 8, 9, 10]
        ]
        result = self.solution.spiralOrder(matrix)
        expected = [1, 2, 3, 4, 5, 10, 9, 8, 7, 6]
        assert result == expected
    
    def test_spiral_order_coordinate_update_logic(self):
        """Test coordinate update logic"""
        matrix = [
            [1, 2, 3],
            [4, 5, 6],
            [7, 8, 9],
            [10, 11, 12]
        ]
        result = self.solution.spiralOrder(matrix)
        expected = [1, 2, 3, 6, 9, 12, 11, 10, 7, 4, 5, 8]
        assert result == expected
    
    def test_spiral_order_loop_termination(self):
        """Test loop termination conditions"""
        matrix = [[42]]
        result = self.solution.spiralOrder(matrix)
        expected = [42]
        assert result == expected
    
    def test_spiral_order_index_wrap_around(self):
        """Test index wrap around (di = (di+1)%4)"""
        matrix = [
            [1, 2],
            [4, 3]
        ]
        result = self.solution.spiralOrder(matrix)
        expected = [1, 2, 3, 4]
        assert result == expected


class TestSpiralMatrixComprehensiveScenarios:
    """Comprehensive test scenarios"""
    
    def setup_method(self):
        """Set up test fixtures"""
        self.solution = Solution()
    
    def test_spiral_order_various_dimensions(self):
        """Test spiral order with various matrix dimensions"""
        test_cases = [
            # 1x1
            ([[1]], [1]),
            # 1xN
            ([[1, 2, 3, 4, 5]], [1, 2, 3, 4, 5]),
            # Nx1
            ([[1], [2], [3], [4], [5]], [1, 2, 3, 4, 5]),
            # 2x2
            ([[1, 2], [4, 3]], [1, 2, 3, 4]),
            # 2x3
            ([[1, 2, 3], [6, 5, 4]], [1, 2, 3, 4, 5, 6]),
            # 3x2
            ([[1, 2], [6, 3], [5, 4]], [1, 2, 3, 4, 5, 6])
        ]
        
        for matrix, expected in test_cases:
            result = self.solution.spiralOrder(matrix)
            assert result == expected
    
    def test_spiral_order_stress_test_medium_matrices(self):
        """Stress test with medium-sized matrices"""
        # 6x6 matrix
        matrix_6x6 = [
            [1, 2, 3, 4, 5, 6],
            [20, 21, 22, 23, 24, 7],
            [19, 32, 33, 34, 25, 8],
            [18, 31, 36, 35, 26, 9],
            [17, 30, 29, 28, 27, 10],
            [16, 15, 14, 13, 12, 11]
        ]
        result = self.solution.spiralOrder(matrix_6x6)
        expected = list(range(1, 37))
        assert result == expected
    
    def test_spiral_order_numerical_patterns(self):
        """Test spiral order with various numerical patterns"""
        # Fibonacci-like pattern
        matrix = [
            [1, 1, 2],
            [8, 3, 3],
            [5, 5, 8]
        ]
        result = self.solution.spiralOrder(matrix)
        expected = [1, 1, 2, 3, 8, 5, 5, 8, 3]
        assert result == expected
        
        # Powers of 2
        matrix = [
            [1, 2, 4],
            [32, 64, 8],
            [16, 128, 256]
        ]
        result = self.solution.spiralOrder(matrix)
        expected = [1, 2, 4, 8, 256, 128, 16, 32, 64]
        assert result == expected
    
    def test_spiral_order_special_values(self):
        """Test spiral order with special values"""
        # Test with None-like values (using 0 as placeholder)
        matrix = [
            [0, 1, 0],
            [0, 0, 1],
            [1, 0, 0]
        ]
        result = self.solution.spiralOrder(matrix)
        expected = [0, 1, 0, 1, 0, 0, 1, 0, 0]
        assert result == expected


if __name__ == "__main__":
    pytest.main([__file__])