"""
Comprehensive pytest unit tests for spiral_matrix.py

This test suite provides complete coverage of all functions with focus on:
- Complete code path coverage
- Edge cases and boundary conditions
- Clear, descriptive test names
- Robust assertions for bug detection
- Performance validation
- Error handling verification
- Matrix shape validation (rectangular, square, single row/column)
- Spiral traversal correctness validation

Tests cover multiple spiral matrix implementations:
1. Direction-based approach (original with seen matrix)
2. Layer-by-layer approach
3. Boundary manipulation approach
4. Recursive approach
"""

import pytest
import time
from typing import List, Tuple
from copy import deepcopy
from leetcode_problems.spiral_matrix import Solution


class EnhancedSpiralMatrix:
    """Enhanced spiral matrix implementations for comprehensive testing."""
    
    @staticmethod
    def spiral_order_layer_by_layer(matrix: List[List[int]]) -> List[int]:
        """
        Layer-by-layer approach for spiral matrix traversal.
        
        Time complexity: O(m * n)
        Space complexity: O(1) excluding output
        """
        if not matrix or not matrix[0]:
            return []
        
        result = []
        top, bottom = 0, len(matrix) - 1
        left, right = 0, len(matrix[0]) - 1
        
        while top <= bottom and left <= right:
            # Traverse right across top row
            for col in range(left, right + 1):
                result.append(matrix[top][col])
            top += 1
            
            # Traverse down right column
            for row in range(top, bottom + 1):
                result.append(matrix[row][right])
            right -= 1
            
            # Traverse left across bottom row (if we still have rows)
            if top <= bottom:
                for col in range(right, left - 1, -1):
                    result.append(matrix[bottom][col])
                bottom -= 1
            
            # Traverse up left column (if we still have columns)
            if left <= right:
                for row in range(bottom, top - 1, -1):
                    result.append(matrix[row][left])
                left += 1
        
        return result
    
    @staticmethod
    def spiral_order_boundary_manipulation(matrix: List[List[int]]) -> List[int]:
        """
        Boundary manipulation approach for spiral matrix traversal.
        
        Time complexity: O(m * n)
        Space complexity: O(1) excluding output
        """
        if not matrix or not matrix[0]:
            return []
        
        result = []
        rows, cols = len(matrix), len(matrix[0])
        row_start, row_end = 0, rows - 1
        col_start, col_end = 0, cols - 1
        
        while row_start <= row_end and col_start <= col_end:
            # Right
            for j in range(col_start, col_end + 1):
                result.append(matrix[row_start][j])
            row_start += 1
            
            # Down
            for i in range(row_start, row_end + 1):
                result.append(matrix[i][col_end])
            col_end -= 1
            
            # Left (only if we have rows left)
            if row_start <= row_end:
                for j in range(col_end, col_start - 1, -1):
                    result.append(matrix[row_end][j])
                row_end -= 1
            
            # Up (only if we have columns left)
            if col_start <= col_end:
                for i in range(row_end, row_start - 1, -1):
                    result.append(matrix[i][col_start])
                col_start += 1
        
        return result
    
    @staticmethod
    def spiral_order_recursive(matrix: List[List[int]]) -> List[int]:
        """
        Recursive approach for spiral matrix traversal.
        
        Time complexity: O(m * n)
        Space complexity: O(min(m, n)) for recursion stack
        """
        if not matrix or not matrix[0]:
            return []
        
        def spiral_helper(top: int, bottom: int, left: int, right: int) -> List[int]:
            if top > bottom or left > right:
                return []
            
            result = []
            
            # Single row
            if top == bottom:
                return [matrix[top][col] for col in range(left, right + 1)]
            
            # Single column
            if left == right:
                return [matrix[row][left] for row in range(top, bottom + 1)]
            
            # Traverse the outer layer
            # Right
            for col in range(left, right):
                result.append(matrix[top][col])
            
            # Down
            for row in range(top, bottom):
                result.append(matrix[row][right])
            
            # Left
            for col in range(right, left, -1):
                result.append(matrix[bottom][col])
            
            # Up
            for row in range(bottom, top, -1):
                result.append(matrix[row][left])
            
            # Recurse for inner matrix
            result.extend(spiral_helper(top + 1, bottom - 1, left + 1, right - 1))
            
            return result
        
        return spiral_helper(0, len(matrix) - 1, 0, len(matrix[0]) - 1)
    
    @staticmethod
    def spiral_order_direction_simple(matrix: List[List[int]]) -> List[int]:
        """
        Simplified direction-based approach without seen matrix.
        
        Time complexity: O(m * n)
        Space complexity: O(1) excluding output
        """
        if not matrix or not matrix[0]:
            return []
        
        result = []
        rows, cols = len(matrix), len(matrix[0])
        row, col = 0, 0
        direction = 0  # 0: right, 1: down, 2: left, 3: up
        
        # Boundaries
        top, bottom = 0, rows - 1
        left, right = 0, cols - 1
        
        for _ in range(rows * cols):
            result.append(matrix[row][col])
            
            if direction == 0:  # Moving right
                if col == right:
                    direction = 1
                    top += 1
                    row += 1
                else:
                    col += 1
            elif direction == 1:  # Moving down
                if row == bottom:
                    direction = 2
                    right -= 1
                    col -= 1
                else:
                    row += 1
            elif direction == 2:  # Moving left
                if col == left:
                    direction = 3
                    bottom -= 1
                    row -= 1
                else:
                    col -= 1
            else:  # Moving up
                if row == top:
                    direction = 0
                    left += 1
                    col += 1
                else:
                    row -= 1
        
        return result


class TestHelperFunctions:
    """Helper functions and utilities for testing."""
    
    @staticmethod
    def create_matrix(rows: int, cols: int, start_value: int = 1) -> List[List[int]]:
        """Create a matrix with sequential values starting from start_value."""
        matrix = []
        value = start_value
        for i in range(rows):
            row = []
            for j in range(cols):
                row.append(value)
                value += 1
            matrix.append(row)
        return matrix
    
    @staticmethod
    def create_custom_matrix(values: List[List[int]]) -> List[List[int]]:
        """Create matrix from nested list of values."""
        return [row[:] for row in values]  # Deep copy
    
    @staticmethod
    def is_valid_spiral_order(matrix: List[List[int]], result: List[int]) -> bool:
        """Validate that result contains exactly all matrix elements."""
        if not matrix:
            return result == []
        
        # Flatten matrix and sort both lists for comparison
        flat_matrix = []
        for row in matrix:
            flat_matrix.extend(row)
        
        return sorted(flat_matrix) == sorted(result) and len(flat_matrix) == len(result)
    
    @staticmethod
    def get_expected_spiral_manual(matrix: List[List[int]]) -> List[int]:
        """Manually compute expected spiral order for small matrices (for validation)."""
        if not matrix or not matrix[0]:
            return []
        
        rows, cols = len(matrix), len(matrix[0])
        
        # Special cases for manual computation
        if rows == 1:
            return matrix[0][:]
        elif cols == 1:
            return [matrix[i][0] for i in range(rows)]
        elif rows == 2 and cols == 2:
            return [matrix[0][0], matrix[0][1], matrix[1][1], matrix[1][0]]
        elif rows == 3 and cols == 3:
            return [matrix[0][0], matrix[0][1], matrix[0][2], 
                   matrix[1][2], matrix[2][2], matrix[2][1], 
                   matrix[2][0], matrix[1][0], matrix[1][1]]
        else:
            # For larger matrices, use the layer-by-layer approach as reference
            return EnhancedSpiralMatrix.spiral_order_layer_by_layer(matrix)
    
    @staticmethod
    def generate_test_matrix(pattern: str, size: Tuple[int, int] = (3, 3)) -> List[List[int]]:
        """Generate test matrices with different patterns."""
        rows, cols = size
        matrix = []
        
        if pattern == "sequential":
            return TestHelperFunctions.create_matrix(rows, cols, 1)
        elif pattern == "negative":
            return TestHelperFunctions.create_matrix(rows, cols, -rows * cols)
        elif pattern == "zeros":
            return [[0] * cols for _ in range(rows)]
        elif pattern == "ones":
            return [[1] * cols for _ in range(rows)]
        elif pattern == "alternating":
            matrix = []
            for i in range(rows):
                row = []
                for j in range(cols):
                    row.append(1 if (i + j) % 2 == 0 else -1)
                matrix.append(row)
            return matrix
        elif pattern == "large_numbers":
            return TestHelperFunctions.create_matrix(rows, cols, 1000000)
        else:
            raise ValueError(f"Unknown pattern: {pattern}")


class TestSolutionSpiralOrder:
    """Test suite for the original Solution.spiralOrder method."""
    
    def test_empty_matrix(self):
        """Test with empty matrix."""
        solution = Solution()
        assert solution.spiralOrder([]) == []
    
    def test_empty_rows(self):
        """Test with matrix containing empty rows."""
        solution = Solution()
        # Note: matrix[0] check in original code prevents this case
        # This tests the edge case handling
        assert solution.spiralOrder([[]]) == []
    
    def test_single_element(self):
        """Test with 1x1 matrix."""
        solution = Solution()
        matrix = [[5]]
        result = solution.spiralOrder(matrix)
        assert result == [5]
        assert TestHelperFunctions.is_valid_spiral_order(matrix, result)
    
    def test_single_row(self):
        """Test with single row matrices."""
        solution = Solution()
        
        test_cases = [
            ([[1]], [1]),
            ([[1, 2]], [1, 2]),
            ([[1, 2, 3]], [1, 2, 3]),
            ([[1, 2, 3, 4, 5]], [1, 2, 3, 4, 5])
        ]
        
        for matrix, expected in test_cases:
            result = solution.spiralOrder(matrix)
            assert result == expected
            assert TestHelperFunctions.is_valid_spiral_order(matrix, result)
    
    def test_single_column(self):
        """Test with single column matrices."""
        solution = Solution()
        
        test_cases = [
            ([[1]], [1]),
            ([[1], [2]], [1, 2]),
            ([[1], [2], [3]], [1, 2, 3]),
            ([[1], [2], [3], [4]], [1, 2, 3, 4])
        ]
        
        for matrix, expected in test_cases:
            result = solution.spiralOrder(matrix)
            assert result == expected
            assert TestHelperFunctions.is_valid_spiral_order(matrix, result)
    
    def test_square_matrices(self):
        """Test with square matrices of different sizes."""
        solution = Solution()
        
        # 2x2 matrix
        matrix_2x2 = [[1, 2], [4, 3]]
        expected_2x2 = [1, 2, 3, 4]
        result = solution.spiralOrder(matrix_2x2)
        assert result == expected_2x2
        
        # 3x3 matrix
        matrix_3x3 = [[1, 2, 3], [8, 9, 4], [7, 6, 5]]
        expected_3x3 = [1, 2, 3, 4, 5, 6, 7, 8, 9]
        result = solution.spiralOrder(matrix_3x3)
        assert result == expected_3x3
        
        # 4x4 matrix
        matrix_4x4 = TestHelperFunctions.create_matrix(4, 4)
        result = solution.spiralOrder(matrix_4x4)
        expected_4x4 = [1, 2, 3, 4, 8, 12, 16, 15, 14, 13, 9, 5, 6, 7, 11, 10]
        assert result == expected_4x4
    
    def test_rectangular_matrices_more_rows(self):
        """Test with rectangular matrices (more rows than columns)."""
        solution = Solution()
        
        # 3x2 matrix
        matrix_3x2 = [[1, 2], [3, 4], [5, 6]]
        expected_3x2 = [1, 2, 4, 6, 5, 3]
        result = solution.spiralOrder(matrix_3x2)
        assert result == expected_3x2
        
        # 4x2 matrix
        matrix_4x2 = [[1, 2], [3, 4], [5, 6], [7, 8]]
        expected_4x2 = [1, 2, 4, 6, 8, 7, 5, 3]
        result = solution.spiralOrder(matrix_4x2)
        assert result == expected_4x2
        
        # 4x3 matrix
        matrix_4x3 = TestHelperFunctions.create_matrix(4, 3)
        result = solution.spiralOrder(matrix_4x3)
        expected_4x3 = [1, 2, 3, 6, 9, 12, 11, 10, 7, 4, 5, 8]
        assert result == expected_4x3
    
    def test_rectangular_matrices_more_cols(self):
        """Test with rectangular matrices (more columns than rows)."""
        solution = Solution()
        
        # 2x3 matrix
        matrix_2x3 = [[1, 2, 3], [6, 5, 4]]
        expected_2x3 = [1, 2, 3, 4, 5, 6]
        result = solution.spiralOrder(matrix_2x3)
        assert result == expected_2x3
        
        # 2x4 matrix
        matrix_2x4 = [[1, 2, 3, 4], [8, 7, 6, 5]]
        expected_2x4 = [1, 2, 3, 4, 5, 6, 7, 8]
        result = solution.spiralOrder(matrix_2x4)
        assert result == expected_2x4
        
        # 3x4 matrix
        matrix_3x4 = TestHelperFunctions.create_matrix(3, 4)
        result = solution.spiralOrder(matrix_3x4)
        expected_3x4 = [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]
        assert result == expected_3x4
    
    def test_negative_numbers(self):
        """Test with matrices containing negative numbers."""
        solution = Solution()
        
        matrix = [[-1, -2, -3], [-8, -9, -4], [-7, -6, -5]]
        result = solution.spiralOrder(matrix)
        expected = [-1, -2, -3, -4, -5, -6, -7, -8, -9]
        assert result == expected
        assert TestHelperFunctions.is_valid_spiral_order(matrix, result)
    
    def test_mixed_positive_negative(self):
        """Test with matrices containing mixed positive and negative numbers."""
        solution = Solution()
        
        matrix = [[-1, 2, -3], [4, -5, 6], [-7, 8, -9]]
        result = solution.spiralOrder(matrix)
        expected = [-1, 2, -3, 6, -9, 8, -7, 4, -5]
        assert result == expected
        assert TestHelperFunctions.is_valid_spiral_order(matrix, result)
    
    def test_zeros_and_large_numbers(self):
        """Test with zeros and large numbers."""
        solution = Solution()
        
        # Matrix with zeros
        matrix_zeros = [[0, 0, 0], [0, 1, 0], [0, 0, 0]]
        result = solution.spiralOrder(matrix_zeros)
        expected = [0, 0, 0, 0, 0, 0, 0, 0, 1]
        assert result == expected
        
        # Matrix with large numbers
        matrix_large = [[1000000, 2000000], [4000000, 3000000]]
        result = solution.spiralOrder(matrix_large)
        expected = [1000000, 2000000, 3000000, 4000000]
        assert result == expected
    
    def test_duplicate_values(self):
        """Test with matrices containing duplicate values."""
        solution = Solution()
        
        matrix = [[1, 1, 1], [1, 2, 1], [1, 1, 1]]
        result = solution.spiralOrder(matrix)
        expected = [1, 1, 1, 1, 1, 1, 1, 1, 2]
        assert result == expected
        assert TestHelperFunctions.is_valid_spiral_order(matrix, result)


class TestEnhancedImplementations:
    """Test suite for enhanced spiral matrix implementations."""
    
    def test_layer_by_layer_basic_cases(self):
        """Test layer-by-layer algorithm with basic cases."""
        test_matrices = [
            [],
            [[]],
            [[1]],
            [[1, 2]],
            [[1], [2]],
            [[1, 2], [4, 3]],
            [[1, 2, 3], [8, 9, 4], [7, 6, 5]]
        ]
        
        for matrix in test_matrices:
            result = EnhancedSpiralMatrix.spiral_order_layer_by_layer(matrix)
            if matrix and matrix[0]:  # Non-empty matrix
                assert TestHelperFunctions.is_valid_spiral_order(matrix, result)
            else:
                assert result == []
    
    def test_boundary_manipulation_basic_cases(self):
        """Test boundary manipulation algorithm with basic cases."""
        test_matrices = [
            [],
            [[]],
            [[1]],
            [[1, 2]],
            [[1], [2]],
            [[1, 2], [4, 3]],
            [[1, 2, 3], [8, 9, 4], [7, 6, 5]]
        ]
        
        for matrix in test_matrices:
            result = EnhancedSpiralMatrix.spiral_order_boundary_manipulation(matrix)
            if matrix and matrix[0]:  # Non-empty matrix
                assert TestHelperFunctions.is_valid_spiral_order(matrix, result)
            else:
                assert result == []
    
    def test_recursive_basic_cases(self):
        """Test recursive algorithm with basic cases."""
        test_matrices = [
            [],
            [[]],
            [[1]],
            [[1, 2]],
            [[1], [2]],
            [[1, 2], [4, 3]],
            [[1, 2, 3], [8, 9, 4], [7, 6, 5]]
        ]
        
        for matrix in test_matrices:
            result = EnhancedSpiralMatrix.spiral_order_recursive(matrix)
            if matrix and matrix[0]:  # Non-empty matrix
                assert TestHelperFunctions.is_valid_spiral_order(matrix, result)
            else:
                assert result == []
    
    def test_direction_simple_basic_cases(self):
        """Test simplified direction algorithm with basic cases."""
        test_matrices = [
            [],
            [[]],
            [[1]],
            [[1, 2]],
            [[1], [2]],
            [[1, 2], [4, 3]],
            [[1, 2, 3], [8, 9, 4], [7, 6, 5]]
        ]
        
        for matrix in test_matrices:
            result = EnhancedSpiralMatrix.spiral_order_direction_simple(matrix)
            if matrix and matrix[0]:  # Non-empty matrix
                assert TestHelperFunctions.is_valid_spiral_order(matrix, result)
            else:
                assert result == []


class TestBoundaryConditionsAndConstraints:
    """Test boundary conditions and constraint validation."""
    
    def test_minimum_matrix_sizes(self):
        """Test with minimum valid matrix sizes."""
        algorithms = [
            ("solution", lambda x: Solution().spiralOrder(x)),
            ("layer_by_layer", EnhancedSpiralMatrix.spiral_order_layer_by_layer),
            ("boundary_manipulation", EnhancedSpiralMatrix.spiral_order_boundary_manipulation),
            ("recursive", EnhancedSpiralMatrix.spiral_order_recursive),
            ("direction_simple", EnhancedSpiralMatrix.spiral_order_direction_simple)
        ]
        
        test_cases = [
            [[1]],  # 1x1
            [[1, 2]],  # 1x2
            [[1], [2]]  # 2x1
        ]
        
        for matrix in test_cases:
            for name, algorithm in algorithms:
                result = algorithm(matrix)
                assert TestHelperFunctions.is_valid_spiral_order(matrix, result), \
                    f"{name} failed for matrix {matrix}"
    
    def test_large_matrices(self):
        """Test with large matrices approaching typical constraints."""
        # Test with moderately large matrix for efficiency
        sizes = [(10, 10), (5, 20), (20, 5), (15, 8), (8, 15)]
        
        algorithms = [
            ("solution", lambda x: Solution().spiralOrder(x)),
            ("layer_by_layer", EnhancedSpiralMatrix.spiral_order_layer_by_layer),
            ("boundary_manipulation", EnhancedSpiralMatrix.spiral_order_boundary_manipulation),
            ("direction_simple", EnhancedSpiralMatrix.spiral_order_direction_simple)
        ]
        
        for rows, cols in sizes:
            matrix = TestHelperFunctions.create_matrix(rows, cols)
            
            for name, algorithm in algorithms:
                result = algorithm(matrix)
                assert len(result) == rows * cols, f"{name} wrong result length"
                assert TestHelperFunctions.is_valid_spiral_order(matrix, result), \
                    f"{name} failed for {rows}x{cols} matrix"
    
    def test_extreme_aspect_ratios(self):
        """Test with extreme aspect ratios."""
        test_cases = [
            (1, 50),  # Very wide
            (50, 1),  # Very tall
            (2, 25),  # Wide
            (25, 2)   # Tall
        ]
        
        algorithms = [
            EnhancedSpiralMatrix.spiral_order_layer_by_layer,
            EnhancedSpiralMatrix.spiral_order_boundary_manipulation,
            EnhancedSpiralMatrix.spiral_order_direction_simple
        ]
        
        for rows, cols in test_cases:
            matrix = TestHelperFunctions.create_matrix(rows, cols)
            
            for algorithm in algorithms:
                result = algorithm(matrix)
                assert len(result) == rows * cols
                assert TestHelperFunctions.is_valid_spiral_order(matrix, result)
    
    def test_constraint_boundary_values(self):
        """Test with values at constraint boundaries."""
        # Test with extreme values
        matrix_max = [[2**31 - 1, -2**31], [-2**31, 2**31 - 1]]
        matrix_zero = [[0, 0], [0, 0]]
        
        algorithms = [
            ("solution", lambda x: Solution().spiralOrder(x)),
            ("layer_by_layer", EnhancedSpiralMatrix.spiral_order_layer_by_layer),
            ("boundary_manipulation", EnhancedSpiralMatrix.spiral_order_boundary_manipulation)
        ]
        
        for matrix in [matrix_max, matrix_zero]:
            for name, algorithm in algorithms:
                result = algorithm(matrix)
                assert TestHelperFunctions.is_valid_spiral_order(matrix, result), \
                    f"{name} failed for extreme values"


class TestPerformanceAndComplexity:
    """Test performance characteristics and time complexity requirements."""
    
    def test_solution_performance(self):
        """Test original Solution performance (should be O(m*n))."""
        size = 100
        matrix = TestHelperFunctions.create_matrix(size, size)
        
        solution = Solution()
        start_time = time.time()
        result = solution.spiralOrder(matrix)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert execution_time < 2.0, f"Solution too slow: {execution_time:.3f}s"
        assert len(result) == size * size
        assert TestHelperFunctions.is_valid_spiral_order(matrix, result)
    
    def test_layer_by_layer_performance(self):
        """Test layer-by-layer performance (should be O(m*n))."""
        size = 100
        matrix = TestHelperFunctions.create_matrix(size, size)
        
        start_time = time.time()
        result = EnhancedSpiralMatrix.spiral_order_layer_by_layer(matrix)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert execution_time < 2.0, f"Layer-by-layer too slow: {execution_time:.3f}s"
        assert len(result) == size * size
        assert TestHelperFunctions.is_valid_spiral_order(matrix, result)
    
    def test_boundary_manipulation_performance(self):
        """Test boundary manipulation performance (should be O(m*n))."""
        size = 100
        matrix = TestHelperFunctions.create_matrix(size, size)
        
        start_time = time.time()
        result = EnhancedSpiralMatrix.spiral_order_boundary_manipulation(matrix)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert execution_time < 2.0, f"Boundary manipulation too slow: {execution_time:.3f}s"
        assert len(result) == size * size
        assert TestHelperFunctions.is_valid_spiral_order(matrix, result)
    
    def test_recursive_performance(self):
        """Test recursive performance (should be O(m*n) but with recursion overhead)."""
        # Use smaller size for recursive due to stack depth
        size = 50
        matrix = TestHelperFunctions.create_matrix(size, size)
        
        start_time = time.time()
        result = EnhancedSpiralMatrix.spiral_order_recursive(matrix)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert execution_time < 3.0, f"Recursive too slow: {execution_time:.3f}s"
        assert len(result) == size * size
        assert TestHelperFunctions.is_valid_spiral_order(matrix, result)
    
    def test_performance_comparison(self):
        """Compare performance of different algorithms."""
        size = 50
        matrix = TestHelperFunctions.create_matrix(size, size)
        
        algorithms = [
            ("solution", lambda x: Solution().spiralOrder(x)),
            ("layer_by_layer", EnhancedSpiralMatrix.spiral_order_layer_by_layer),
            ("boundary_manipulation", EnhancedSpiralMatrix.spiral_order_boundary_manipulation),
            ("direction_simple", EnhancedSpiralMatrix.spiral_order_direction_simple),
            ("recursive", EnhancedSpiralMatrix.spiral_order_recursive)
        ]
        
        times = {}
        
        for name, algorithm in algorithms:
            matrix_copy = [row[:] for row in matrix]  # Deep copy
            start_time = time.time()
            result = algorithm(matrix_copy)
            end_time = time.time()
            
            times[name] = end_time - start_time
            
            # Verify correctness
            assert len(result) == size * size
            assert TestHelperFunctions.is_valid_spiral_order(matrix, result)
        
        # All should complete in reasonable time
        for name, exec_time in times.items():
            assert exec_time < 3.0, f"{name} too slow: {exec_time:.3f}s"
    
    def test_space_complexity_validation(self):
        """Test space complexity (should be O(1) for most algorithms, excluding output)."""
        # This is more of a design verification test
        matrix = TestHelperFunctions.create_matrix(10, 10)
        
        # Test that algorithms don't modify input
        original_matrix = [row[:] for row in matrix]
        
        algorithms = [
            EnhancedSpiralMatrix.spiral_order_layer_by_layer,
            EnhancedSpiralMatrix.spiral_order_boundary_manipulation,
            EnhancedSpiralMatrix.spiral_order_direction_simple
        ]
        
        for algorithm in algorithms:
            result = algorithm(matrix)
            
            # Matrix should remain unchanged
            assert matrix == original_matrix
            assert TestHelperFunctions.is_valid_spiral_order(matrix, result)


class TestCrossImplementationConsistency:
    """Test that all implementations produce consistent results."""
    
    @pytest.mark.parametrize("test_case", [
        # Basic cases
        [],
        [[]],
        [[1]],
        [[1, 2]],
        [[1], [2]],
        
        # Square matrices
        [[1, 2], [4, 3]],
        [[1, 2, 3], [8, 9, 4], [7, 6, 5]],
        
        # Rectangular matrices
        [[1, 2, 3], [6, 5, 4]],
        [[1, 2], [3, 4], [5, 6]],
        
        # Edge cases
        [[0]],
        [[-1, -2], [-4, -3]],
        [[1, 1, 1], [1, 1, 1]],
        
        # Medium size
        [[1, 2, 3, 4], [12, 13, 14, 5], [11, 16, 15, 6], [10, 9, 8, 7]],
        
        # Different aspect ratios
        [[1, 2, 3, 4, 5]],
        [[1], [2], [3], [4], [5]]
    ])
    def test_all_implementations_consistent(self, test_case):
        """Parametrized test ensuring all implementations give identical results."""
        algorithms = [
            ("solution", lambda x: Solution().spiralOrder(x)),
            ("layer_by_layer", EnhancedSpiralMatrix.spiral_order_layer_by_layer),
            ("boundary_manipulation", EnhancedSpiralMatrix.spiral_order_boundary_manipulation),
            ("direction_simple", EnhancedSpiralMatrix.spiral_order_direction_simple),
            ("recursive", EnhancedSpiralMatrix.spiral_order_recursive)
        ]
        
        results = {}
        for name, algorithm in algorithms:
            matrix_copy = [row[:] for row in test_case] if test_case else test_case
            results[name] = algorithm(matrix_copy)
        
        # All implementations should produce the same result
        first_result = results["layer_by_layer"]  # Use layer_by_layer as reference
        for name, result in results.items():
            assert result == first_result, \
                f"{name} produced different result for {test_case}: {result} vs {first_result}"
        
        # Verify result is valid
        if test_case and test_case[0]:  # Non-empty matrix
            assert TestHelperFunctions.is_valid_spiral_order(test_case, first_result)
    
    def test_consistency_with_generated_data(self):
        """Test consistency with various generated test patterns."""
        patterns = ["sequential", "negative", "zeros", "ones", "alternating"]
        sizes = [(3, 3), (2, 4), (4, 2), (5, 1), (1, 5)]
        
        algorithms = [
            ("layer_by_layer", EnhancedSpiralMatrix.spiral_order_layer_by_layer),
            ("boundary_manipulation", EnhancedSpiralMatrix.spiral_order_boundary_manipulation),
            ("direction_simple", EnhancedSpiralMatrix.spiral_order_direction_simple),
            ("recursive", EnhancedSpiralMatrix.spiral_order_recursive)
        ]
        
        for pattern in patterns:
            for size in sizes:
                matrix = TestHelperFunctions.generate_test_matrix(pattern, size)
                
                results = {}
                for name, algorithm in algorithms:
                    matrix_copy = [row[:] for row in matrix]
                    results[name] = algorithm(matrix_copy)
                
                # All should produce the same result
                first_result = results["layer_by_layer"]
                for name, result in results.items():
                    assert result == first_result, \
                        f"Inconsistent results for {pattern} {size}: {name} vs layer_by_layer"
                
                # Verify result is valid
                assert TestHelperFunctions.is_valid_spiral_order(matrix, first_result)


class TestErrorHandlingAndValidation:
    """Test error handling and edge cases."""
    
    def test_none_input_handling(self):
        """Test handling of None input."""
        # All implementations handle None gracefully by returning empty list
        # They all have `if not matrix` checks at the beginning
        algorithms = [
            ("solution", lambda x: Solution().spiralOrder(x)),
            ("layer_by_layer", EnhancedSpiralMatrix.spiral_order_layer_by_layer),
            ("boundary_manipulation", EnhancedSpiralMatrix.spiral_order_boundary_manipulation),
            ("direction_simple", EnhancedSpiralMatrix.spiral_order_direction_simple),
            ("recursive", EnhancedSpiralMatrix.spiral_order_recursive)
        ]
        
        for name, algorithm in algorithms:
            result = algorithm(None)
            assert result == [], f"{name} should return [] for None input, got {result}"
    
    def test_empty_matrix_variations(self):
        """Test various empty matrix configurations."""
        empty_cases = [
            [],
            [[]],
            [[], []],
            [[], [], []]
        ]
        
        algorithms = [
            ("solution", lambda x: Solution().spiralOrder(x)),
            ("layer_by_layer", EnhancedSpiralMatrix.spiral_order_layer_by_layer),
            ("boundary_manipulation", EnhancedSpiralMatrix.spiral_order_boundary_manipulation),
            ("direction_simple", EnhancedSpiralMatrix.spiral_order_direction_simple),
            ("recursive", EnhancedSpiralMatrix.spiral_order_recursive)
        ]
        
        for matrix in empty_cases:
            for name, algorithm in algorithms:
                result = algorithm(matrix)
                assert result == [], f"{name} should return [] for {matrix}"
    
    def test_matrix_integrity(self):
        """Test that input matrix is not modified during processing."""
        matrix = [[1, 2, 3], [8, 9, 4], [7, 6, 5]]
        original = [row[:] for row in matrix]  # Deep copy
        
        algorithms = [
            ("solution", lambda x: Solution().spiralOrder(x)),
            ("layer_by_layer", EnhancedSpiralMatrix.spiral_order_layer_by_layer),
            ("boundary_manipulation", EnhancedSpiralMatrix.spiral_order_boundary_manipulation),
            ("direction_simple", EnhancedSpiralMatrix.spiral_order_direction_simple),
            ("recursive", EnhancedSpiralMatrix.spiral_order_recursive)
        ]
        
        for name, algorithm in algorithms:
            matrix_copy = [row[:] for row in matrix]
            result = algorithm(matrix_copy)
            
            # Matrix should remain unchanged
            assert matrix_copy == original, f"{name} modified input matrix"
            assert TestHelperFunctions.is_valid_spiral_order(matrix, result)
    
    def test_type_validation(self):
        """Test that functions work with valid integer matrices."""
        # Test with different valid number types
        test_cases = [
            [[1, 2], [3, 4]],  # Regular integers
            [[0, -1], [2, -3]],  # Mixed positive/negative
            [[int(x) for x in [1.0, 2.0]], [int(x) for x in [3.0, 4.0]]]  # Converted floats
        ]
        
        algorithms = [
            EnhancedSpiralMatrix.spiral_order_layer_by_layer,
            EnhancedSpiralMatrix.spiral_order_boundary_manipulation,
            EnhancedSpiralMatrix.spiral_order_direction_simple
        ]
        
        for matrix in test_cases:
            for algorithm in algorithms:
                result = algorithm(matrix)
                assert TestHelperFunctions.is_valid_spiral_order(matrix, result)


class TestSpiralTraversalCorrectness:
    """Test spiral traversal correctness with known patterns."""
    
    def test_clockwise_spiral_pattern(self):
        """Test that traversal follows correct clockwise spiral pattern."""
        # Test with manually verified cases
        matrix_3x3 = [[1, 2, 3], [8, 9, 4], [7, 6, 5]]
        expected_3x3 = [1, 2, 3, 4, 5, 6, 7, 8, 9]
        
        matrix_4x4 = [[1, 2, 3, 4], [12, 13, 14, 5], [11, 16, 15, 6], [10, 9, 8, 7]]
        expected_4x4 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]
        
        algorithms = [
            ("solution", lambda x: Solution().spiralOrder(x)),
            ("layer_by_layer", EnhancedSpiralMatrix.spiral_order_layer_by_layer),
            ("boundary_manipulation", EnhancedSpiralMatrix.spiral_order_boundary_manipulation)
        ]
        
        test_cases = [(matrix_3x3, expected_3x3), (matrix_4x4, expected_4x4)]
        
        for matrix, expected in test_cases:
            for name, algorithm in algorithms:
                result = algorithm(matrix)
                assert result == expected, f"{name} failed spiral pattern test"
    
    def test_layer_progression(self):
        """Test that spiral progresses correctly through layers."""
        # Create a matrix where we can verify layer-by-layer progression
        matrix = [[1, 2, 3, 4, 5],
                 [16, 17, 18, 19, 6],
                 [15, 24, 25, 20, 7],
                 [14, 23, 22, 21, 8],
                 [13, 12, 11, 10, 9]]
        
        result = Solution().spiralOrder(matrix)
        
        # Outer layer: 1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16
        # Next layer: 17,18,19,20,21,22,23,24
        # Center: 25
        
        expected = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16,
                   17, 18, 19, 20, 21, 22, 23, 24, 25]
        
        assert result == expected
    
    def test_direction_changes(self):
        """Test that direction changes occur at correct boundaries."""
        # This is implicitly tested by correctness, but we verify specific transitions
        matrix = [[1, 2, 3], [8, 9, 4], [7, 6, 5]]
        result = Solution().spiralOrder(matrix)
        
        # Verify specific transitions:
        # Right: 1 -> 2 -> 3
        # Down: 3 -> 4 -> 5  
        # Left: 5 -> 6 -> 7
        # Up: 7 -> 8
        # Right: 8 -> 9
        
        expected_transitions = [1, 2, 3, 4, 5, 6, 7, 8, 9]
        assert result == expected_transitions


if __name__ == "__main__":
    # Run the tests
    pytest.main([__file__, "-v", "--tb=short"])
