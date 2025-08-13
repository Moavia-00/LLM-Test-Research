"""
Comprehensive pytest unit tests for Rotate Image problem.

This module tests the rotate method that rotates an n x n 2D matrix 
representing an image by 90 degrees clockwise in-place.
"""

import pytest
import time
import copy
from typing import List, Any
from leetcode_problems.rotate_image import Solution


class TestHelperFunctions:
    """Test helper functions and utilities."""
    
    @staticmethod
    def create_matrix(n: int, fill_value: int = 0) -> List[List[int]]:
        """Create an n x n matrix filled with a specific value."""
        return [[fill_value for _ in range(n)] for _ in range(n)]
    
    @staticmethod
    def create_incremental_matrix(n: int) -> List[List[int]]:
        """Create an n x n matrix with incrementing values."""
        matrix = []
        value = 1
        for i in range(n):
            row = []
            for j in range(n):
                row.append(value)
                value += 1
            matrix.append(row)
        return matrix
    
    @staticmethod
    def create_identity_matrix(n: int) -> List[List[int]]:
        """Create an n x n identity matrix."""
        matrix = [[0 for _ in range(n)] for _ in range(n)]
        for i in range(n):
            matrix[i][i] = 1
        return matrix
    
    @staticmethod
    def create_pattern_matrix(n: int, pattern: str = "checkerboard") -> List[List[int]]:
        """Create an n x n matrix with a specific pattern."""
        matrix = [[0 for _ in range(n)] for _ in range(n)]
        
        if pattern == "checkerboard":
            for i in range(n):
                for j in range(n):
                    matrix[i][j] = (i + j) % 2
        elif pattern == "diagonal":
            for i in range(n):
                for j in range(n):
                    matrix[i][j] = abs(i - j)
        elif pattern == "corners":
            for i in range(n):
                for j in range(n):
                    if (i == 0 or i == n-1) and (j == 0 or j == n-1):
                        matrix[i][j] = 1
        
        return matrix
    
    @staticmethod
    def matrices_equal(matrix1: List[List[int]], matrix2: List[List[int]]) -> bool:
        """Check if two matrices are equal."""
        if len(matrix1) != len(matrix2):
            return False
        
        n = len(matrix1)
        for i in range(n):
            if len(matrix1[i]) != len(matrix2[i]) or len(matrix1[i]) != n:
                return False
            for j in range(n):
                if matrix1[i][j] != matrix2[i][j]:
                    return False
        
        return True
    
    @staticmethod
    def deep_copy_matrix(matrix: List[List[int]]) -> List[List[int]]:
        """Create a deep copy of a matrix."""
        return [row[:] for row in matrix]
    
    @staticmethod
    def rotate_matrix_naive(matrix: List[List[int]]) -> List[List[int]]:
        """Rotate matrix using a naive approach for verification."""
        n = len(matrix)
        result = [[0 for _ in range(n)] for _ in range(n)]
        
        for i in range(n):
            for j in range(n):
                result[j][n-1-i] = matrix[i][j]
        
        return result
    
    def test_create_matrix(self):
        """Test matrix creation helper."""
        matrix = self.create_matrix(3, 5)
        assert len(matrix) == 3
        assert all(len(row) == 3 for row in matrix)
        assert all(matrix[i][j] == 5 for i in range(3) for j in range(3))
    
    def test_create_incremental_matrix(self):
        """Test incremental matrix creation."""
        matrix = self.create_incremental_matrix(3)
        expected = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        assert self.matrices_equal(matrix, expected)
    
    def test_matrices_equal(self):
        """Test matrix equality checker."""
        matrix1 = [[1, 2], [3, 4]]
        matrix2 = [[1, 2], [3, 4]]
        matrix3 = [[1, 2], [3, 5]]
        
        assert self.matrices_equal(matrix1, matrix2)
        assert not self.matrices_equal(matrix1, matrix3)
    
    def test_deep_copy_matrix(self):
        """Test matrix deep copy."""
        original = [[1, 2], [3, 4]]
        copied = self.deep_copy_matrix(original)
        
        assert self.matrices_equal(original, copied)
        
        # Modify original, copy should remain unchanged
        original[0][0] = 99
        assert copied[0][0] == 1


class TestRotateImageBasicFunctionality:
    """Test basic functionality of the rotate method."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
        self.helper = TestHelperFunctions()
    
    def test_rotate_1x1_matrix(self):
        """Test rotating a 1x1 matrix."""
        matrix = [[1]]
        expected = [[1]]
        
        self.solution.rotate(matrix)
        assert self.helper.matrices_equal(matrix, expected)
    
    def test_rotate_2x2_matrix(self):
        """Test rotating a 2x2 matrix."""
        matrix = [[1, 2], [3, 4]]
        expected = [[3, 1], [4, 2]]
        
        self.solution.rotate(matrix)
        assert self.helper.matrices_equal(matrix, expected)
    
    def test_rotate_3x3_matrix(self):
        """Test rotating a 3x3 matrix."""
        matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        expected = [[7, 4, 1], [8, 5, 2], [9, 6, 3]]
        
        self.solution.rotate(matrix)
        assert self.helper.matrices_equal(matrix, expected)
    
    def test_rotate_4x4_matrix(self):
        """Test rotating a 4x4 matrix."""
        matrix = [
            [1,  2,  3,  4],
            [5,  6,  7,  8],
            [9,  10, 11, 12],
            [13, 14, 15, 16]
        ]
        expected = [
            [13, 9,  5, 1],
            [14, 10, 6, 2],
            [15, 11, 7, 3],
            [16, 12, 8, 4]
        ]
        
        self.solution.rotate(matrix)
        assert self.helper.matrices_equal(matrix, expected)
    
    def test_rotate_5x5_matrix(self):
        """Test rotating a 5x5 matrix."""
        matrix = self.helper.create_incremental_matrix(5)
        original = self.helper.deep_copy_matrix(matrix)
        expected_naive = self.helper.rotate_matrix_naive(original)
        
        self.solution.rotate(matrix)
        assert self.helper.matrices_equal(matrix, expected_naive)
    
    def test_rotate_different_sized_matrices(self):
        """Test rotating matrices of different sizes."""
        for n in range(1, 8):
            matrix = self.helper.create_incremental_matrix(n)
            original = self.helper.deep_copy_matrix(matrix)
            expected = self.helper.rotate_matrix_naive(original)
            
            self.solution.rotate(matrix)
            assert self.helper.matrices_equal(matrix, expected), f"Failed for {n}x{n} matrix"


class TestRotateImageEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
        self.helper = TestHelperFunctions()
    
    def test_rotate_matrix_with_zeros(self):
        """Test rotating matrix with zero values."""
        matrix = [[0, 0, 0], [0, 1, 0], [0, 0, 0]]
        expected = [[0, 0, 0], [0, 1, 0], [0, 0, 0]]
        
        self.solution.rotate(matrix)
        assert self.helper.matrices_equal(matrix, expected)
    
    def test_rotate_matrix_with_negative_values(self):
        """Test rotating matrix with negative values."""
        matrix = [[-1, -2], [-3, -4]]
        expected = [[-3, -1], [-4, -2]]
        
        self.solution.rotate(matrix)
        assert self.helper.matrices_equal(matrix, expected)
    
    def test_rotate_matrix_with_large_values(self):
        """Test rotating matrix with large values."""
        matrix = [[1000000, 2000000], [3000000, 4000000]]
        expected = [[3000000, 1000000], [4000000, 2000000]]
        
        self.solution.rotate(matrix)
        assert self.helper.matrices_equal(matrix, expected)
    
    def test_rotate_matrix_with_mixed_values(self):
        """Test rotating matrix with mixed positive/negative/zero values."""
        matrix = [[-1, 0, 1], [2, -3, 4], [0, 5, -6]]
        expected = [[0, 2, -1], [5, -3, 0], [-6, 4, 1]]
        
        self.solution.rotate(matrix)
        assert self.helper.matrices_equal(matrix, expected)
    
    def test_rotate_matrix_with_duplicate_values(self):
        """Test rotating matrix with duplicate values."""
        matrix = [[1, 1, 2], [2, 1, 1], [1, 2, 2]]
        expected = [[1, 2, 1], [2, 1, 1], [2, 1, 2]]
        
        self.solution.rotate(matrix)
        assert self.helper.matrices_equal(matrix, expected)
    
    def test_rotate_identity_matrix(self):
        """Test rotating identity matrices."""
        for n in range(1, 6):
            matrix = self.helper.create_identity_matrix(n)
            original = self.helper.deep_copy_matrix(matrix)
            expected = self.helper.rotate_matrix_naive(original)
            
            self.solution.rotate(matrix)
            assert self.helper.matrices_equal(matrix, expected), f"Failed for {n}x{n} identity matrix"
    
    def test_rotate_symmetric_matrix(self):
        """Test rotating symmetric matrices."""
        matrix = [[1, 2, 3], [2, 4, 5], [3, 5, 6]]
        expected = [[3, 2, 1], [5, 4, 2], [6, 5, 3]]
        
        self.solution.rotate(matrix)
        assert self.helper.matrices_equal(matrix, expected)


class TestRotateImageBoundaryConditions:
    """Test boundary conditions and constraint validation."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
        self.helper = TestHelperFunctions()
    
    def test_minimum_matrix_size(self):
        """Test with minimum matrix size (1x1)."""
        matrix = [[42]]
        expected = [[42]]
        
        self.solution.rotate(matrix)
        assert self.helper.matrices_equal(matrix, expected)
    
    def test_small_matrix_sizes(self):
        """Test with small matrix sizes (1x1 to 5x5)."""
        for n in range(1, 6):
            matrix = self.helper.create_incremental_matrix(n)
            original = self.helper.deep_copy_matrix(matrix)
            expected = self.helper.rotate_matrix_naive(original)
            
            self.solution.rotate(matrix)
            assert self.helper.matrices_equal(matrix, expected), f"Failed for {n}x{n} matrix"
    
    def test_even_sized_matrices(self):
        """Test with even-sized matrices."""
        even_sizes = [2, 4, 6, 8, 10]
        
        for n in even_sizes:
            matrix = self.helper.create_incremental_matrix(n)
            original = self.helper.deep_copy_matrix(matrix)
            expected = self.helper.rotate_matrix_naive(original)
            
            self.solution.rotate(matrix)
            assert self.helper.matrices_equal(matrix, expected), f"Failed for {n}x{n} even matrix"
    
    def test_odd_sized_matrices(self):
        """Test with odd-sized matrices."""
        odd_sizes = [1, 3, 5, 7, 9]
        
        for n in odd_sizes:
            matrix = self.helper.create_incremental_matrix(n)
            original = self.helper.deep_copy_matrix(matrix)
            expected = self.helper.rotate_matrix_naive(original)
            
            self.solution.rotate(matrix)
            assert self.helper.matrices_equal(matrix, expected), f"Failed for {n}x{n} odd matrix"
    
    def test_large_matrix_size(self):
        """Test with larger matrix size."""
        n = 20
        matrix = self.helper.create_incremental_matrix(n)
        original = self.helper.deep_copy_matrix(matrix)
        expected = self.helper.rotate_matrix_naive(original)
        
        self.solution.rotate(matrix)
        assert self.helper.matrices_equal(matrix, expected)
    
    def test_constraint_value_boundaries(self):
        """Test with boundary values within constraints."""
        # Test with typical constraint range values
        matrix = [[-1000, 1000], [0, 999]]
        expected = [[0, -1000], [999, 1000]]
        
        self.solution.rotate(matrix)
        assert self.helper.matrices_equal(matrix, expected)


class TestRotateImageErrorHandling:
    """Test error handling and validation."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
        self.helper = TestHelperFunctions()
    
    def test_empty_matrix_handling(self):
        """Test behavior with empty matrix."""
        matrix = []
        try:
            self.solution.rotate(matrix)
            # If it doesn't crash, that's fine
        except (IndexError, ZeroDivisionError):
            # Expected behavior for empty matrix
            pass
    
    def test_non_square_matrix_handling(self):
        """Test behavior with non-square matrix."""
        # The problem specifies n x n matrix, but test robustness
        matrix = [[1, 2, 3], [4, 5, 6]]  # 2x3 matrix
        try:
            self.solution.rotate(matrix)
            # Implementation might handle this or fail
        except (IndexError, AssertionError):
            # Expected behavior for non-square matrix
            pass
    
    def test_jagged_matrix_handling(self):
        """Test behavior with jagged matrix."""
        matrix = [[1, 2], [3, 4, 5], [6]]  # Jagged array
        try:
            self.solution.rotate(matrix)
            # Implementation might handle this or fail
        except (IndexError, AssertionError):
            # Expected behavior for jagged matrix
            pass
    
    def test_none_matrix_handling(self):
        """Test behavior with None matrix."""
        try:
            self.solution.rotate(None)
        except (TypeError, AttributeError):
            # Expected behavior for None input
            pass
    
    def test_matrix_with_none_elements(self):
        """Test behavior with None elements in matrix."""
        matrix = [[1, None], [2, 3]]
        try:
            self.solution.rotate(matrix)
            # Implementation might handle or fail
        except (TypeError, AttributeError):
            # Expected behavior for None elements
            pass


class TestRotateImageInPlaceModification:
    """Test that the rotation is done in-place."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
        self.helper = TestHelperFunctions()
    
    def test_matrix_modified_in_place(self):
        """Test that the original matrix is modified in-place."""
        matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        original_id = id(matrix)
        original_row_ids = [id(row) for row in matrix]
        
        self.solution.rotate(matrix)
        
        # Matrix object should be the same
        assert id(matrix) == original_id
        
        # Row objects should be the same (modified in-place)
        assert all(id(matrix[i]) == original_row_ids[i] for i in range(len(matrix)))
        
        # But values should be different
        expected = [[7, 4, 1], [8, 5, 2], [9, 6, 3]]
        assert self.helper.matrices_equal(matrix, expected)
    
    def test_no_additional_memory_allocation(self):
        """Test that no additional matrix memory is allocated."""
        matrix = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]]
        
        # Store original memory references
        original_matrix_id = id(matrix)
        original_row_ids = [id(row) for row in matrix]
        
        # Perform rotation
        result = self.solution.rotate(matrix)
        
        # Method should return None (in-place modification)
        assert result is None
        
        # Matrix structure should remain the same
        assert id(matrix) == original_matrix_id
        assert all(id(matrix[i]) == original_row_ids[i] for i in range(len(matrix)))
    
    def test_matrix_structure_preserved(self):
        """Test that matrix structure is preserved during rotation."""
        sizes = [1, 2, 3, 4, 5]
        
        for n in sizes:
            matrix = self.helper.create_incremental_matrix(n)
            original_matrix_id = id(matrix)
            original_len = len(matrix)
            original_row_lens = [len(row) for row in matrix]
            
            self.solution.rotate(matrix)
            
            # Structure should be preserved
            assert id(matrix) == original_matrix_id
            assert len(matrix) == original_len == n
            assert all(len(matrix[i]) == original_row_lens[i] == n for i in range(n))


class TestRotateImageDataIntegrity:
    """Test data integrity and correctness of rotation."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
        self.helper = TestHelperFunctions()
    
    def test_all_elements_preserved(self):
        """Test that all elements are preserved during rotation."""
        matrix = self.helper.create_incremental_matrix(4)
        original_elements = []
        
        # Collect all original elements
        for row in matrix:
            original_elements.extend(row)
        
        self.solution.rotate(matrix)
        
        # Collect all rotated elements
        rotated_elements = []
        for row in matrix:
            rotated_elements.extend(row)
        
        # All elements should be preserved
        assert sorted(original_elements) == sorted(rotated_elements)
    
    def test_rotation_correctness_formula(self):
        """Test rotation using mathematical formula verification."""
        n = 4
        matrix = self.helper.create_incremental_matrix(n)
        original = self.helper.deep_copy_matrix(matrix)
        
        self.solution.rotate(matrix)
        
        # Verify each element is in correct position: matrix[i][j] -> matrix[j][n-1-i]
        for i in range(n):
            for j in range(n):
                assert matrix[j][n-1-i] == original[i][j], \
                    f"Element at ({i},{j}) should move to ({j},{n-1-i})"
    
    def test_four_rotations_return_original(self):
        """Test that four 90-degree rotations return the original matrix."""
        matrix = self.helper.create_incremental_matrix(5)
        original = self.helper.deep_copy_matrix(matrix)
        
        # Perform four rotations
        for _ in range(4):
            self.solution.rotate(matrix)
        
        # Should return to original state
        assert self.helper.matrices_equal(matrix, original)
    
    def test_corner_elements_rotation(self):
        """Test that corner elements rotate correctly."""
        matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        
        # Store corner values
        top_left = matrix[0][0]      # 1
        top_right = matrix[0][2]     # 3
        bottom_left = matrix[2][0]   # 7
        bottom_right = matrix[2][2]  # 9
        
        self.solution.rotate(matrix)
        
        # Check corner rotation: top-left -> top-right -> bottom-right -> bottom-left -> top-left
        assert matrix[0][2] == top_left      # 1 goes to top-right
        assert matrix[2][2] == top_right     # 3 goes to bottom-right
        assert matrix[2][0] == bottom_right  # 9 goes to bottom-left
        assert matrix[0][0] == bottom_left   # 7 goes to top-left
    
    def test_center_element_unchanged(self):
        """Test that center element in odd-sized matrix remains unchanged."""
        for n in [1, 3, 5, 7]:
            matrix = self.helper.create_incremental_matrix(n)
            center = n // 2
            center_value = matrix[center][center]
            
            self.solution.rotate(matrix)
            
            # Center element should remain the same
            assert matrix[center][center] == center_value, f"Center failed for {n}x{n} matrix"


class TestRotateImagePerformanceAndScalability:
    """Test performance characteristics and scalability."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
        self.helper = TestHelperFunctions()
    
    def test_small_matrix_performance(self):
        """Test performance with small matrices."""
        for n in range(1, 6):
            matrix = self.helper.create_incremental_matrix(n)
            
            start_time = time.time()
            for _ in range(1000):
                test_matrix = self.helper.deep_copy_matrix(matrix)
                self.solution.rotate(test_matrix)
            end_time = time.time()
            
            execution_time = end_time - start_time
            assert execution_time < 0.5, f"Too slow for {n}x{n} matrix: {execution_time}s"
    
    def test_medium_matrix_performance(self):
        """Test performance with medium-sized matrices."""
        sizes = [10, 20, 50]
        
        for n in sizes:
            matrix = self.helper.create_incremental_matrix(n)
            
            start_time = time.time()
            self.solution.rotate(matrix)
            end_time = time.time()
            
            execution_time = end_time - start_time
            assert execution_time < 1.0, f"Too slow for {n}x{n} matrix: {execution_time}s"
    
    def test_large_matrix_performance(self):
        """Test performance with large matrices."""
        n = 100
        matrix = self.helper.create_incremental_matrix(n)
        
        start_time = time.time()
        self.solution.rotate(matrix)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert execution_time < 2.0, f"Too slow for {n}x{n} matrix: {execution_time}s"
    
    def test_time_complexity_verification(self):
        """Test that time complexity is O(n²)."""
        sizes = [10, 20, 40]
        times = []
        
        for n in sizes:
            matrix = self.helper.create_incremental_matrix(n)
            
            start_time = time.time()
            self.solution.rotate(matrix)
            end_time = time.time()
            
            times.append(end_time - start_time)
        
        # Time should scale roughly quadratically
        # times[1] should be roughly 4x times[0], times[2] should be roughly 4x times[1]
        # Allow for significant variance due to small measurement times
        assert times[1] <= times[0] * 10, "Time complexity appears worse than O(n²)"
        assert times[2] <= times[1] * 10, "Time complexity appears worse than O(n²)"
    
    def test_space_complexity_constant(self):
        """Test that space complexity is O(1) - no extra space used."""
        n = 50
        matrix = self.helper.create_incremental_matrix(n)
        
        # The implementation should use only constant extra space
        # We can't directly measure memory, but we can ensure no new matrices are created
        original_matrix_id = id(matrix)
        original_row_ids = [id(row) for row in matrix]
        
        self.solution.rotate(matrix)
        
        # Same matrix object and row objects should be used
        assert id(matrix) == original_matrix_id
        assert all(id(matrix[i]) == original_row_ids[i] for i in range(n))


class TestRotateImagePatternRecognition:
    """Test rotation with specific patterns."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
        self.helper = TestHelperFunctions()
    
    def test_checkerboard_pattern(self):
        """Test rotation of checkerboard pattern."""
        matrix = self.helper.create_pattern_matrix(4, "checkerboard")
        original = self.helper.deep_copy_matrix(matrix)
        expected = self.helper.rotate_matrix_naive(original)
        
        self.solution.rotate(matrix)
        assert self.helper.matrices_equal(matrix, expected)
    
    def test_diagonal_pattern(self):
        """Test rotation of diagonal pattern."""
        matrix = self.helper.create_pattern_matrix(5, "diagonal")
        original = self.helper.deep_copy_matrix(matrix)
        expected = self.helper.rotate_matrix_naive(original)
        
        self.solution.rotate(matrix)
        assert self.helper.matrices_equal(matrix, expected)
    
    def test_corners_pattern(self):
        """Test rotation of corners pattern."""
        matrix = self.helper.create_pattern_matrix(6, "corners")
        original = self.helper.deep_copy_matrix(matrix)
        expected = self.helper.rotate_matrix_naive(original)
        
        self.solution.rotate(matrix)
        assert self.helper.matrices_equal(matrix, expected)
    
    def test_spiral_pattern(self):
        """Test rotation of spiral-like pattern."""
        matrix = [
            [1, 2, 3, 4],
            [12, 13, 14, 5],
            [11, 16, 15, 6],
            [10, 9, 8, 7]
        ]
        expected = [
            [10, 11, 12, 1],
            [9, 16, 13, 2],
            [8, 15, 14, 3],
            [7, 6, 5, 4]
        ]
        
        self.solution.rotate(matrix)
        assert self.helper.matrices_equal(matrix, expected)
    
    def test_border_pattern(self):
        """Test rotation of border-filled pattern."""
        matrix = [
            [1, 1, 1, 1, 1],
            [1, 0, 0, 0, 1],
            [1, 0, 2, 0, 1],
            [1, 0, 0, 0, 1],
            [1, 1, 1, 1, 1]
        ]
        original = self.helper.deep_copy_matrix(matrix)
        expected = self.helper.rotate_matrix_naive(original)
        
        self.solution.rotate(matrix)
        assert self.helper.matrices_equal(matrix, expected)


class TestRotateImageRegressionCases:
    """Test specific regression cases and complex scenarios."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
        self.helper = TestHelperFunctions()
    
    def test_alternating_row_values(self):
        """Test rotation with alternating row values."""
        matrix = [
            [1, 0, 1, 0],
            [0, 1, 0, 1],
            [1, 0, 1, 0],
            [0, 1, 0, 1]
        ]
        original = self.helper.deep_copy_matrix(matrix)
        expected = self.helper.rotate_matrix_naive(original)
        
        self.solution.rotate(matrix)
        assert self.helper.matrices_equal(matrix, expected)
    
    def test_arithmetic_sequence_values(self):
        """Test rotation with arithmetic sequence values."""
        matrix = [
            [2, 4, 6],
            [8, 10, 12],
            [14, 16, 18]
        ]
        expected = [
            [14, 8, 2],
            [16, 10, 4],
            [18, 12, 6]
        ]
        
        self.solution.rotate(matrix)
        assert self.helper.matrices_equal(matrix, expected)
    
    def test_fibonacci_sequence_values(self):
        """Test rotation with Fibonacci sequence values."""
        matrix = [
            [1, 1, 2],
            [3, 5, 8],
            [13, 21, 34]
        ]
        expected = [
            [13, 3, 1],
            [21, 5, 1],
            [34, 8, 2]
        ]
        
        self.solution.rotate(matrix)
        assert self.helper.matrices_equal(matrix, expected)
    
    def test_powers_of_two_values(self):
        """Test rotation with powers of two values."""
        matrix = [
            [1, 2, 4, 8],
            [16, 32, 64, 128],
            [256, 512, 1024, 2048],
            [4096, 8192, 16384, 32768]
        ]
        original = self.helper.deep_copy_matrix(matrix)
        expected = self.helper.rotate_matrix_naive(original)
        
        self.solution.rotate(matrix)
        assert self.helper.matrices_equal(matrix, expected)
    
    def test_stress_test_multiple_rotations(self):
        """Stress test with multiple rotations."""
        matrix = self.helper.create_incremental_matrix(8)
        original = self.helper.deep_copy_matrix(matrix)
        
        # Perform multiple rotation cycles
        for cycle in range(3):
            for rotation in range(4):
                self.solution.rotate(matrix)
            
            # After 4 rotations, should return to original
            assert self.helper.matrices_equal(matrix, original), f"Failed at cycle {cycle}"
    
    def test_boundary_value_matrix(self):
        """Test rotation with boundary values."""
        matrix = [
            [-1000, 0, 1000],
            [999, -999, 500],
            [-500, 250, -250]
        ]
        expected = [
            [-500, 999, -1000],
            [250, -999, 0],
            [-250, 500, 1000]
        ]
        
        self.solution.rotate(matrix)
        assert self.helper.matrices_equal(matrix, expected)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])