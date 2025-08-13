import pytest
import time
from leetcode_problems.spiral_matrix import Solution


class TestSpiralMatrix:
    """Comprehensive test suite for the spiralOrder method."""
    
    def setup_method(self):
        """Setup method to initialize Solution instance for each test."""
        self.solution = Solution()
    
    # Basic functionality tests
    def test_spiral_order_3x3_matrix(self):
        """Test basic 3x3 matrix spiral traversal."""
        matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        result = self.solution.spiralOrder(matrix)
        assert result == [1, 2, 3, 6, 9, 8, 7, 4, 5]
    
    def test_spiral_order_3x4_matrix(self):
        """Test rectangular 3x4 matrix spiral traversal."""
        matrix = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]
        result = self.solution.spiralOrder(matrix)
        assert result == [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]
    
    def test_spiral_order_4x3_matrix(self):
        """Test rectangular 4x3 matrix spiral traversal."""
        matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12]]
        result = self.solution.spiralOrder(matrix)
        assert result == [1, 2, 3, 6, 9, 12, 11, 10, 7, 4, 5, 8]
    
    def test_spiral_order_2x2_matrix(self):
        """Test small 2x2 matrix spiral traversal."""
        matrix = [[1, 2], [3, 4]]
        result = self.solution.spiralOrder(matrix)
        assert result == [1, 2, 4, 3]
    
    # Edge cases and boundary conditions
    def test_spiral_order_empty_matrix(self):
        """Test empty matrix edge case."""
        matrix = []
        result = self.solution.spiralOrder(matrix)
        assert result == []
    
    def test_spiral_order_single_element(self):
        """Test single element matrix."""
        matrix = [[42]]
        result = self.solution.spiralOrder(matrix)
        assert result == [42]
    
    def test_spiral_order_single_row(self):
        """Test single row matrices of different lengths."""
        # Single row with multiple elements
        matrix = [[1, 2, 3, 4, 5]]
        result = self.solution.spiralOrder(matrix)
        assert result == [1, 2, 3, 4, 5]
        
        # Single row with two elements
        matrix = [[1, 2]]
        result = self.solution.spiralOrder(matrix)
        assert result == [1, 2]
    
    def test_spiral_order_single_column(self):
        """Test single column matrices of different lengths."""
        # Single column with multiple elements
        matrix = [[1], [2], [3], [4], [5]]
        result = self.solution.spiralOrder(matrix)
        assert result == [1, 2, 3, 4, 5]
        
        # Single column with two elements
        matrix = [[1], [2]]
        result = self.solution.spiralOrder(matrix)
        assert result == [1, 2]
    
    def test_spiral_order_large_square_matrix(self):
        """Test larger square matrix (4x4)."""
        matrix = [
            [1, 2, 3, 4],
            [5, 6, 7, 8],
            [9, 10, 11, 12],
            [13, 14, 15, 16]
        ]
        result = self.solution.spiralOrder(matrix)
        expected = [1, 2, 3, 4, 8, 12, 16, 15, 14, 13, 9, 5, 6, 7, 11, 10]
        assert result == expected
    
    def test_spiral_order_5x5_matrix(self):
        """Test 5x5 matrix with center element."""
        matrix = [
            [1, 2, 3, 4, 5],
            [6, 7, 8, 9, 10],
            [11, 12, 13, 14, 15],
            [16, 17, 18, 19, 20],
            [21, 22, 23, 24, 25]
        ]
        result = self.solution.spiralOrder(matrix)
        expected = [1, 2, 3, 4, 5, 10, 15, 20, 25, 24, 23, 22, 21, 16, 11, 6, 7, 8, 9, 14, 19, 18, 17, 12, 13]
        assert result == expected
    
    # Rectangular matrices with different aspect ratios
    def test_spiral_order_wide_matrix(self):
        """Test wide rectangular matrix (2x5)."""
        matrix = [[1, 2, 3, 4, 5], [6, 7, 8, 9, 10]]
        result = self.solution.spiralOrder(matrix)
        assert result == [1, 2, 3, 4, 5, 10, 9, 8, 7, 6]
    
    def test_spiral_order_tall_matrix(self):
        """Test tall rectangular matrix (5x2)."""
        matrix = [[1, 2], [3, 4], [5, 6], [7, 8], [9, 10]]
        result = self.solution.spiralOrder(matrix)
        assert result == [1, 2, 4, 6, 8, 10, 9, 7, 5, 3]
    
    def test_spiral_order_very_wide_matrix(self):
        """Test very wide matrix (1x6)."""
        matrix = [[1, 2, 3, 4, 5, 6]]
        result = self.solution.spiralOrder(matrix)
        assert result == [1, 2, 3, 4, 5, 6]
    
    def test_spiral_order_very_tall_matrix(self):
        """Test very tall matrix (6x1)."""
        matrix = [[1], [2], [3], [4], [5], [6]]
        result = self.solution.spiralOrder(matrix)
        assert result == [1, 2, 3, 4, 5, 6]
    
    # Value validation tests
    def test_spiral_order_negative_values(self):
        """Test matrix with negative values."""
        matrix = [[-1, -2, -3], [-4, -5, -6], [-7, -8, -9]]
        result = self.solution.spiralOrder(matrix)
        assert result == [-1, -2, -3, -6, -9, -8, -7, -4, -5]
    
    def test_spiral_order_mixed_values(self):
        """Test matrix with mixed positive and negative values."""
        matrix = [[1, -2, 3], [-4, 5, -6], [7, -8, 9]]
        result = self.solution.spiralOrder(matrix)
        assert result == [1, -2, 3, -6, 9, -8, 7, -4, 5]
    
    def test_spiral_order_zero_values(self):
        """Test matrix with zero values."""
        matrix = [[0, 1, 0], [2, 0, 3], [0, 4, 0]]
        result = self.solution.spiralOrder(matrix)
        assert result == [0, 1, 0, 3, 0, 4, 0, 2, 0]
    
    def test_spiral_order_duplicate_values(self):
        """Test matrix with duplicate values."""
        matrix = [[1, 1, 1], [2, 2, 2], [3, 3, 3]]
        result = self.solution.spiralOrder(matrix)
        assert result == [1, 1, 1, 2, 3, 3, 3, 2, 2]
    
    # Comprehensive validation tests
    def test_spiral_order_element_count(self):
        """Test that all elements are included exactly once."""
        matrix = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]
        result = self.solution.spiralOrder(matrix)
        
        # Check count
        assert len(result) == 12
        
        # Check all original elements are present
        original_elements = []
        for row in matrix:
            original_elements.extend(row)
        
        assert sorted(result) == sorted(original_elements)
    
    def test_spiral_order_no_duplicates_in_result(self):
        """Test that spiral traversal doesn't create duplicates for unique matrix."""
        matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        result = self.solution.spiralOrder(matrix)
        
        # All elements should be unique
        assert len(result) == len(set(result))
    
    def test_spiral_order_maintains_original_matrix(self):
        """Test that original matrix is not modified."""
        original = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        matrix = [row[:] for row in original]  # Deep copy
        
        self.solution.spiralOrder(matrix)
        
        assert matrix == original
    
    # Performance tests
    def test_spiral_order_large_matrix_performance(self):
        """Test performance with larger matrix."""
        # Create 50x50 matrix
        size = 50
        matrix = [[i * size + j for j in range(size)] for i in range(size)]
        
        start_time = time.time()
        result = self.solution.spiralOrder(matrix)
        end_time = time.time()
        
        assert len(result) == size * size
        assert end_time - start_time < 1.0  # Should complete within 1 second
    
    def test_spiral_order_time_complexity(self):
        """Test that algorithm runs in O(m*n) time."""
        sizes = [(10, 10), (20, 20), (30, 30)]
        times = []
        
        for rows, cols in sizes:
            matrix = [[i * cols + j for j in range(cols)] for i in range(rows)]
            
            start_time = time.time()
            self.solution.spiralOrder(matrix)
            end_time = time.time()
            
            times.append(end_time - start_time)
        
        # Verify reasonable time growth
        if times[0] > 0:
            ratio = times[2] / times[0]
            assert ratio < 50, f"Time complexity appears non-linear: {ratio}"
    
    # Direction change validation
    def test_spiral_order_direction_changes(self):
        """Test that direction changes happen correctly."""
        matrix = [[1, 2, 3, 4]]
        result = self.solution.spiralOrder(matrix)
        assert result == [1, 2, 3, 4]  # Only right direction
        
        matrix = [[1], [2], [3], [4]]
        result = self.solution.spiralOrder(matrix)
        assert result == [1, 2, 3, 4]  # Only down direction
    
    def test_spiral_order_complex_path(self):
        """Test complex spiral path with multiple direction changes."""
        matrix = [
            [1, 2, 3, 4, 5, 6],
            [7, 8, 9, 10, 11, 12],
            [13, 14, 15, 16, 17, 18]
        ]
        result = self.solution.spiralOrder(matrix)
        expected = [1, 2, 3, 4, 5, 6, 12, 18, 17, 16, 15, 14, 13, 7, 8, 9, 10, 11]
        assert result == expected
    
    # Error handling and robustness
    def test_spiral_order_return_type(self):
        """Test that method returns a list."""
        matrix = [[1, 2], [3, 4]]
        result = self.solution.spiralOrder(matrix)
        assert isinstance(result, list)
    
    def test_spiral_order_immutable_result(self):
        """Test that returned list is independent of internal state."""
        matrix = [[1, 2], [3, 4]]
        result1 = self.solution.spiralOrder(matrix)
        result2 = self.solution.spiralOrder(matrix)
        
        assert result1 == result2
        assert result1 is not result2  # Different objects
    
    # Comprehensive integration test
    def test_spiral_order_comprehensive(self):
        """Comprehensive test with various matrix configurations."""
        test_cases = [
            # (matrix, expected_result)
            ([[1]], [1]),
            ([[1, 2]], [1, 2]),
            ([[1], [2]], [1, 2]),
            ([[1, 2], [3, 4]], [1, 2, 4, 3]),
            ([[1, 2, 3], [4, 5, 6]], [1, 2, 3, 6, 5, 4]),
            ([[1, 2], [3, 4], [5, 6]], [1, 2, 4, 6, 5, 3]),
        ]
        
        for matrix, expected in test_cases:
            result = self.solution.spiralOrder(matrix)
            assert result == expected, f"Failed for matrix: {matrix}"
    
    def test_spiral_order_stress_test(self):
        """Stress test with various matrix sizes and patterns."""
        for rows in range(1, 6):
            for cols in range(1, 6):
                matrix = [[i * cols + j + 1 for j in range(cols)] for i in range(rows)]
                result = self.solution.spiralOrder(matrix)
                
                # Verify correct number of elements
                assert len(result) == rows * cols
                
                # Verify all elements are from original matrix
                original_elements = []
                for row in matrix:
                    original_elements.extend(row)
                assert sorted(result) == sorted(original_elements)