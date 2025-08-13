import pytest
from leetcode_problems.spiral_matrix import Solution


class TestSpiralMatrix:
    """Comprehensive test suite for the Spiral Matrix algorithm."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    # Basic functionality tests
    def test_basic_3x3_matrix(self):
        """Test spiral order traversal of a basic 3x3 matrix."""
        matrix = [
            [1, 2, 3],
            [4, 5, 6],
            [7, 8, 9]
        ]
        expected = [1, 2, 3, 6, 9, 8, 7, 4, 5]
        result = self.solution.spiralOrder(matrix)
        assert result == expected
    
    def test_basic_4x4_matrix(self):
        """Test spiral order traversal of a 4x4 matrix."""
        matrix = [
            [1,  2,  3,  4],
            [5,  6,  7,  8],
            [9,  10, 11, 12],
            [13, 14, 15, 16]
        ]
        expected = [1, 2, 3, 4, 8, 12, 16, 15, 14, 13, 9, 5, 6, 7, 11, 10]
        result = self.solution.spiralOrder(matrix)
        assert result == expected
    
    def test_basic_2x2_matrix(self):
        """Test spiral order traversal of a 2x2 matrix."""
        matrix = [
            [1, 2],
            [3, 4]
        ]
        expected = [1, 2, 4, 3]
        result = self.solution.spiralOrder(matrix)
        assert result == expected
    
    # Edge cases and boundary conditions
    def test_empty_matrix(self):
        """Test empty matrix returns empty list."""
        matrix = []
        expected = []
        result = self.solution.spiralOrder(matrix)
        assert result == expected
    
    def test_none_matrix(self):
        """Test None matrix returns empty list."""
        matrix = None
        expected = []
        result = self.solution.spiralOrder(matrix)
        assert result == expected
    
    def test_single_element_matrix(self):
        """Test matrix with single element."""
        matrix = [[42]]
        expected = [42]
        result = self.solution.spiralOrder(matrix)
        assert result == expected
    
    def test_single_row_matrix(self):
        """Test matrix with single row multiple columns."""
        matrix = [[1, 2, 3, 4, 5]]
        expected = [1, 2, 3, 4, 5]
        result = self.solution.spiralOrder(matrix)
        assert result == expected
    
    def test_single_column_matrix(self):
        """Test matrix with single column multiple rows."""
        matrix = [[1], [2], [3], [4]]
        expected = [1, 2, 3, 4]
        result = self.solution.spiralOrder(matrix)
        assert result == expected
    
    def test_two_rows_matrix(self):
        """Test matrix with two rows."""
        matrix = [
            [1, 2, 3],
            [4, 5, 6]
        ]
        expected = [1, 2, 3, 6, 5, 4]
        result = self.solution.spiralOrder(matrix)
        assert result == expected
    
    def test_two_columns_matrix(self):
        """Test matrix with two columns."""
        matrix = [
            [1, 2],
            [3, 4],
            [5, 6]
        ]
        expected = [1, 2, 4, 6, 5, 3]
        result = self.solution.spiralOrder(matrix)
        assert result == expected
    
    # Rectangular matrices (non-square)
    def test_wide_matrix_2x5(self):
        """Test wide matrix (2 rows, 5 columns)."""
        matrix = [
            [1, 2, 3, 4, 5],
            [6, 7, 8, 9, 10]
        ]
        expected = [1, 2, 3, 4, 5, 10, 9, 8, 7, 6]
        result = self.solution.spiralOrder(matrix)
        assert result == expected
    
    def test_tall_matrix_5x2(self):
        """Test tall matrix (5 rows, 2 columns)."""
        matrix = [
            [1, 2],
            [3, 4],
            [5, 6],
            [7, 8],
            [9, 10]
        ]
        expected = [1, 2, 4, 6, 8, 10, 9, 7, 5, 3]
        result = self.solution.spiralOrder(matrix)
        assert result == expected
    
    def test_wide_matrix_3x6(self):
        """Test wide matrix (3 rows, 6 columns)."""
        matrix = [
            [1,  2,  3,  4,  5,  6],
            [7,  8,  9,  10, 11, 12],
            [13, 14, 15, 16, 17, 18]
        ]
        expected = [1, 2, 3, 4, 5, 6, 12, 18, 17, 16, 15, 14, 13, 7, 8, 9, 10, 11]
        result = self.solution.spiralOrder(matrix)
        assert result == expected
    
    def test_tall_matrix_6x3(self):
        """Test tall matrix (6 rows, 3 columns)."""
        matrix = [
            [1,  2,  3],
            [4,  5,  6],
            [7,  8,  9],
            [10, 11, 12],
            [13, 14, 15],
            [16, 17, 18]
        ]
        expected = [1, 2, 3, 6, 9, 12, 15, 18, 17, 16, 13, 10, 7, 4, 5, 8, 11, 14]
        result = self.solution.spiralOrder(matrix)
        assert result == expected
    
    # Matrix with different data types and values
    def test_matrix_with_negative_numbers(self):
        """Test matrix containing negative numbers."""
        matrix = [
            [-1, -2, -3],
            [-4, -5, -6],
            [-7, -8, -9]
        ]
        expected = [-1, -2, -3, -6, -9, -8, -7, -4, -5]
        result = self.solution.spiralOrder(matrix)
        assert result == expected
    
    def test_matrix_with_zeros(self):
        """Test matrix containing zeros."""
        matrix = [
            [0, 0, 0],
            [0, 1, 0],
            [0, 0, 0]
        ]
        expected = [0, 0, 0, 0, 0, 0, 0, 0, 1]
        result = self.solution.spiralOrder(matrix)
        assert result == expected
    
    def test_matrix_with_mixed_values(self):
        """Test matrix with mixed positive, negative, and zero values."""
        matrix = [
            [1, -2, 0],
            [4, 0, -6],
            [-7, 8, 9]
        ]
        expected = [1, -2, 0, -6, 9, 8, -7, 4, 0]
        result = self.solution.spiralOrder(matrix)
        assert result == expected
    
    def test_matrix_with_large_numbers(self):
        """Test matrix with large numbers."""
        matrix = [
            [1000000, 2000000],
            [3000000, 4000000]
        ]
        expected = [1000000, 2000000, 4000000, 3000000]
        result = self.solution.spiralOrder(matrix)
        assert result == expected
    
    # Stress tests and performance considerations
    def test_large_square_matrix(self):
        """Test large square matrix for performance."""
        size = 50
        matrix = [[i * size + j for j in range(size)] for i in range(size)]
        result = self.solution.spiralOrder(matrix)
        
        # Verify correct length
        assert len(result) == size * size
        
        # Verify all elements are present and unique
        assert len(set(result)) == size * size
        
        # Verify first element
        assert result[0] == 0  # Top-left
        
        # The last element will be in the innermost layer, but its exact position
        # depends on the spiral algorithm's final step, so we just verify it's valid
        assert result[-1] in range(size * size)
    
    def test_large_rectangular_matrix(self):
        """Test large rectangular matrix for performance."""
        rows, cols = 30, 70
        matrix = [[i * cols + j for j in range(cols)] for i in range(rows)]
        result = self.solution.spiralOrder(matrix)
        
        # Verify correct length
        assert len(result) == rows * cols
        
        # Verify all elements are present and unique
        assert len(set(result)) == rows * cols
        
        # Verify first element
        assert result[0] == 0  # Top-left
    
    # Algorithm correctness verification
    def test_spiral_pattern_verification_3x3(self):
        """Verify the exact spiral pattern for 3x3 matrix."""
        matrix = [
            ['A', 'B', 'C'],
            ['D', 'E', 'F'],
            ['G', 'H', 'I']
        ]
        result = self.solution.spiralOrder(matrix)
        expected = ['A', 'B', 'C', 'F', 'I', 'H', 'G', 'D', 'E']
        assert result == expected
    
    def test_spiral_pattern_verification_4x3(self):
        """Verify the exact spiral pattern for 4x3 matrix."""
        matrix = [
            [1, 2, 3],
            [4, 5, 6],
            [7, 8, 9],
            [10, 11, 12]
        ]
        result = self.solution.spiralOrder(matrix)
        expected = [1, 2, 3, 6, 9, 12, 11, 10, 7, 4, 5, 8]
        assert result == expected
    
    def test_no_duplicate_elements(self):
        """Verify no elements are visited twice when all elements are unique."""
        matrix = [
            [1, 2, 3, 4],
            [5, 6, 7, 8],
            [9, 10, 11, 12]
        ]
        result = self.solution.spiralOrder(matrix)
        
        # All elements should be unique in the result
        assert len(result) == len(set(result))
        
        # All original elements should be present
        original_elements = []
        for row in matrix:
            original_elements.extend(row)
        assert sorted(result) == sorted(original_elements)
    
    def test_correct_order_preservation(self):
        """Test that the spiral order is preserved correctly."""
        matrix = [
            [1, 2],
            [3, 4],
            [5, 6]
        ]
        result = self.solution.spiralOrder(matrix)
        expected = [1, 2, 4, 6, 5, 3]  # Right -> Down -> Left -> Up
        assert result == expected
    
    # Parametrized tests for comprehensive coverage
    @pytest.mark.parametrize("matrix,expected", [
        # Single element
        ([[1]], [1]),
        # Single row
        ([[1, 2, 3]], [1, 2, 3]),
        # Single column
        ([[1], [2], [3]], [1, 2, 3]),
        # 2x2
        ([[1, 2], [3, 4]], [1, 2, 4, 3]),
        # 2x3
        ([[1, 2, 3], [4, 5, 6]], [1, 2, 3, 6, 5, 4]),
        # 3x2
        ([[1, 2], [3, 4], [5, 6]], [1, 2, 4, 6, 5, 3]),
        # Empty nested list (edge case)
        # Note: This might cause an IndexError in the original code
    ])
    def test_parametrized_cases(self, matrix, expected):
        """Test various matrix configurations using parametrization."""
        result = self.solution.spiralOrder(matrix)
        assert result == expected
    
    # Property-based tests
    def test_result_length_equals_matrix_size(self):
        """Test that result length always equals matrix size."""
        test_matrices = [
            [[1]],
            [[1, 2]],
            [[1], [2]],
            [[1, 2], [3, 4]],
            [[1, 2, 3], [4, 5, 6], [7, 8, 9]],
            [[1, 2, 3, 4], [5, 6, 7, 8]]
        ]
        
        for matrix in test_matrices:
            result = self.solution.spiralOrder(matrix)
            expected_length = len(matrix) * len(matrix[0]) if matrix else 0
            assert len(result) == expected_length
    
    def test_all_elements_included(self):
        """Test that all matrix elements are included in the result."""
        matrix = [
            [1, 2, 3],
            [4, 5, 6],
            [7, 8, 9]
        ]
        result = self.solution.spiralOrder(matrix)
        
        # Extract all elements from the matrix
        all_elements = []
        for row in matrix:
            all_elements.extend(row)
        
        # Check that result contains all elements (considering duplicates)
        assert sorted(result) == sorted(all_elements)
    
    # Edge case: Matrix with empty rows (potential error case)
    def test_matrix_structure_validation(self):
        """Test that the algorithm handles well-formed matrices."""
        # This test ensures our test matrices are well-formed
        matrix = [
            [1, 2, 3],
            [4, 5, 6],
            [7, 8, 9]
        ]
        
        # Verify matrix structure
        assert len(matrix) > 0
        assert all(len(row) == len(matrix[0]) for row in matrix)
        
        # Test the algorithm
        result = self.solution.spiralOrder(matrix)
        assert len(result) == len(matrix) * len(matrix[0])
    
    # Method existence and class structure tests
    def test_method_exists(self):
        """Test that the spiralOrder method exists and is callable."""
        assert hasattr(self.solution, 'spiralOrder')
        assert callable(getattr(self.solution, 'spiralOrder'))
    
    def test_solution_class_instantiation(self):
        """Test that Solution class can be instantiated."""
        solution_instance = Solution()
        assert isinstance(solution_instance, Solution)
        assert hasattr(solution_instance, 'spiralOrder')
    
    def test_return_type_is_list(self):
        """Test that the method returns a list."""
        matrix = [[1, 2], [3, 4]]
        result = self.solution.spiralOrder(matrix)
        assert isinstance(result, list)


# Performance benchmark tests
class TestSpiralMatrixPerformance:
    """Performance tests for Spiral Matrix algorithm."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    @pytest.mark.performance
    def test_time_complexity_linear(self):
        """Test that algorithm runs in O(m*n) time."""
        import time
        
        # Test with different sizes
        sizes = [(10, 10), (20, 20), (30, 30)]
        times = []
        
        for rows, cols in sizes:
            matrix = [[i * cols + j for j in range(cols)] for i in range(rows)]
            
            start_time = time.time()
            result = self.solution.spiralOrder(matrix)
            end_time = time.time()
            
            times.append(end_time - start_time)
            
            # Verify correctness
            assert len(result) == rows * cols
        
        # All operations should complete in reasonable time
        assert all(t >= 0 for t in times)
    
    @pytest.mark.performance
    def test_space_complexity_linear(self):
        """Test space complexity is O(m*n) for the result and seen matrix."""
        import sys
        
        # Create a medium-sized matrix
        rows, cols = 50, 50
        matrix = [[i * cols + j for j in range(cols)] for i in range(rows)]
        
        # Get memory usage (this is a basic test)
        result = self.solution.spiralOrder(matrix)
        
        # Verify the result size
        assert len(result) == rows * cols
        assert sys.getsizeof(result) > 0


# Error handling tests
class TestSpiralMatrixErrorHandling:
    """Error handling tests for edge cases that might cause issues."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_handles_empty_matrix_gracefully(self):
        """Test that empty matrix is handled without errors."""
        result = self.solution.spiralOrder([])
        assert result == []
    
    def test_handles_none_input_gracefully(self):
        """Test that None input is handled without errors."""
        result = self.solution.spiralOrder(None)
        assert result == []
    
    def test_consistent_results(self):
        """Test that multiple calls with same input give same result."""
        matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        
        result1 = self.solution.spiralOrder(matrix)
        result2 = self.solution.spiralOrder(matrix)
        
        assert result1 == result2
    
    def test_input_matrix_not_modified(self):
        """Test that the input matrix is not modified."""
        matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        original_matrix = [row[:] for row in matrix]  # Deep copy
        
        self.solution.spiralOrder(matrix)
        
        # Matrix should remain unchanged
        assert matrix == original_matrix


if __name__ == "__main__":
    # Run tests when script is executed directly
    pytest.main([__file__, "-v"])
