"""
Comprehensive pytest unit tests for rotate_image.py
Tests the Solution.rotate() method for rotating a matrix 90 degrees clockwise in-place.
"""

import pytest
import copy
import time
from leetcode_problems.rotate_image import Solution


class TestRotateImage:
    """Test class for matrix rotation functionality."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    # Basic functionality tests
    def test_rotate_1x1_matrix(self):
        """Test rotation of 1x1 matrix - smallest valid case."""
        matrix = [[1]]
        expected = [[1]]
        self.solution.rotate(matrix)
        assert matrix == expected, "1x1 matrix should remain unchanged"
    
    def test_rotate_2x2_matrix(self):
        """Test rotation of 2x2 matrix - even dimension case."""
        matrix = [[1, 2],
                  [3, 4]]
        expected = [[3, 1],
                    [4, 2]]
        self.solution.rotate(matrix)
        assert matrix == expected, "2x2 matrix rotation failed"
    
    def test_rotate_3x3_matrix(self):
        """Test rotation of 3x3 matrix - odd dimension case."""
        matrix = [[1, 2, 3],
                  [4, 5, 6],
                  [7, 8, 9]]
        expected = [[7, 4, 1],
                    [8, 5, 2],
                    [9, 6, 3]]
        self.solution.rotate(matrix)
        assert matrix == expected, "3x3 matrix rotation failed"
    
    def test_rotate_4x4_matrix(self):
        """Test rotation of 4x4 matrix - larger even dimension case."""
        matrix = [[1,  2,  3,  4],
                  [5,  6,  7,  8],
                  [9,  10, 11, 12],
                  [13, 14, 15, 16]]
        expected = [[13, 9,  5, 1],
                    [14, 10, 6, 2],
                    [15, 11, 7, 3],
                    [16, 12, 8, 4]]
        self.solution.rotate(matrix)
        assert matrix == expected, "4x4 matrix rotation failed"
    
    def test_rotate_5x5_matrix(self):
        """Test rotation of 5x5 matrix - larger odd dimension case."""
        matrix = [[1,  2,  3,  4,  5],
                  [6,  7,  8,  9,  10],
                  [11, 12, 13, 14, 15],
                  [16, 17, 18, 19, 20],
                  [21, 22, 23, 24, 25]]
        expected = [[21, 16, 11, 6,  1],
                    [22, 17, 12, 7,  2],
                    [23, 18, 13, 8,  3],
                    [24, 19, 14, 9,  4],
                    [25, 20, 15, 10, 5]]
        self.solution.rotate(matrix)
        assert matrix == expected, "5x5 matrix rotation failed"
    
    # Edge cases and boundary conditions
    def test_rotate_matrix_with_zeros(self):
        """Test rotation with zero values to ensure they're handled correctly."""
        matrix = [[0, 1],
                  [2, 0]]
        expected = [[2, 0],
                    [0, 1]]
        self.solution.rotate(matrix)
        assert matrix == expected, "Matrix with zeros rotation failed"
    
    def test_rotate_matrix_with_negative_numbers(self):
        """Test rotation with negative numbers."""
        matrix = [[-1, -2],
                  [-3, -4]]
        expected = [[-3, -1],
                    [-4, -2]]
        self.solution.rotate(matrix)
        assert matrix == expected, "Matrix with negative numbers rotation failed"
    
    def test_rotate_matrix_with_large_numbers(self):
        """Test rotation with large numbers to check for overflow issues."""
        matrix = [[999999, 1000000],
                  [1000001, 1000002]]
        expected = [[1000001, 999999],
                    [1000002, 1000000]]
        self.solution.rotate(matrix)
        assert matrix == expected, "Matrix with large numbers rotation failed"
    
    def test_rotate_matrix_with_duplicate_values(self):
        """Test rotation with duplicate values."""
        matrix = [[1, 1, 1],
                  [2, 2, 2],
                  [3, 3, 3]]
        expected = [[3, 2, 1],
                    [3, 2, 1],
                    [3, 2, 1]]
        self.solution.rotate(matrix)
        assert matrix == expected, "Matrix with duplicate values rotation failed"
    
    def test_rotate_matrix_all_same_values(self):
        """Test rotation with all identical values."""
        matrix = [[5, 5, 5],
                  [5, 5, 5],
                  [5, 5, 5]]
        expected = [[5, 5, 5],
                    [5, 5, 5],
                    [5, 5, 5]]
        self.solution.rotate(matrix)
        assert matrix == expected, "Matrix with all same values should remain unchanged"
    
    # In-place modification verification
    def test_matrix_modified_in_place(self):
        """Test that the matrix is modified in-place and not creating a new matrix."""
        original_matrix = [[1, 2], [3, 4]]
        matrix_id = id(original_matrix)
        self.solution.rotate(original_matrix)
        assert id(original_matrix) == matrix_id, "Matrix should be modified in-place"
    
    def test_inner_lists_modified_in_place(self):
        """Test that inner lists are also modified in-place."""
        matrix = [[1, 2], [3, 4]]
        row_ids = [id(row) for row in matrix]
        self.solution.rotate(matrix)
        new_row_ids = [id(row) for row in matrix]
        assert row_ids == new_row_ids, "Inner lists should be modified in-place"
    
    # Multiple rotations test
    def test_four_rotations_return_to_original(self):
        """Test that four 90-degree rotations return to the original matrix."""
        original = [[1, 2, 3],
                   [4, 5, 6],
                   [7, 8, 9]]
        matrix = copy.deepcopy(original)
        
        # Perform 4 rotations
        for _ in range(4):
            self.solution.rotate(matrix)
        
        assert matrix == original, "Four rotations should return to original matrix"
    
    def test_two_rotations_equal_180_degree_rotation(self):
        """Test that two rotations equal a 180-degree rotation."""
        matrix = [[1, 2], [3, 4]]
        expected_180 = [[4, 3], [2, 1]]  # 180-degree rotation
        
        self.solution.rotate(matrix)
        self.solution.rotate(matrix)
        
        assert matrix == expected_180, "Two 90-degree rotations should equal 180-degree rotation"
    
    # Error handling and edge cases
    def test_empty_matrix_handling(self):
        """Test behavior with empty matrix - should handle gracefully."""
        matrix = []
        try:
            self.solution.rotate(matrix)
            # If no exception, check that matrix is still empty
            assert matrix == [], "Empty matrix should remain empty"
        except (IndexError, ValueError):
            # This is acceptable behavior for empty matrix
            pass
    
    def test_matrix_with_empty_rows(self):
        """Test behavior with matrix containing empty rows."""
        matrix = [[], []]
        try:
            self.solution.rotate(matrix)
        except (IndexError, ValueError):
            # This is expected behavior for malformed matrix
            pass
    
    # Performance tests
    def test_performance_large_matrix(self):
        """Test performance with a reasonably large matrix."""
        size = 100
        matrix = [[i * size + j for j in range(size)] for i in range(size)]
        
        start_time = time.time()
        self.solution.rotate(matrix)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert execution_time < 1.0, f"Large matrix rotation took too long: {execution_time:.4f}s"
    
    def test_time_complexity_consistency(self):
        """Test that time complexity is consistent for different sizes."""
        times = []
        sizes = [10, 20, 30]
        
        for size in sizes:
            matrix = [[i * size + j for j in range(size)] for i in range(size)]
            start_time = time.time()
            self.solution.rotate(matrix)
            end_time = time.time()
            times.append(end_time - start_time)
        
        # Check that the algorithm scales reasonably (not exponentially)
        # For O(n²) algorithm, 4x size should take roughly 16x time
        ratio = times[-1] / times[0] if times[0] > 0 else float('inf')
        expected_ratio = (sizes[-1] / sizes[0]) ** 2
        assert ratio < expected_ratio * 5, f"Performance scaling issue: {ratio:.2f} vs expected ~{expected_ratio:.2f}"
    
    # Data integrity tests
    def test_no_data_loss(self):
        """Test that no data is lost during rotation."""
        matrix = [[1, 2, 3],
                  [4, 5, 6],
                  [7, 8, 9]]
        original_elements = set()
        for row in matrix:
            original_elements.update(row)
        
        self.solution.rotate(matrix)
        
        rotated_elements = set()
        for row in matrix:
            rotated_elements.update(row)
        
        assert original_elements == rotated_elements, "Elements should be preserved during rotation"
    
    def test_element_count_preservation(self):
        """Test that the count of each element is preserved."""
        matrix = [[1, 1, 2],
                  [2, 3, 3],
                  [3, 1, 2]]
        
        from collections import Counter
        original_count = Counter()
        for row in matrix:
            original_count.update(row)
        
        self.solution.rotate(matrix)
        
        rotated_count = Counter()
        for row in matrix:
            rotated_count.update(row)
        
        assert original_count == rotated_count, "Element counts should be preserved"
    
    # Correctness verification through mathematical properties
    def test_corner_elements_rotation(self):
        """Test that corner elements move to their correct positions."""
        matrix = [[1, 2, 3],
                  [4, 5, 6],
                  [7, 8, 9]]
        
        # Store corner positions before rotation
        top_left = matrix[0][0]      # 1
        top_right = matrix[0][2]     # 3
        bottom_left = matrix[2][0]   # 7
        bottom_right = matrix[2][2]  # 9
        
        self.solution.rotate(matrix)
        
        # After 90° clockwise rotation:
        # top_left -> top_right position
        # top_right -> bottom_right position  
        # bottom_right -> bottom_left position
        # bottom_left -> top_left position
        assert matrix[0][2] == top_left, "Top-left should move to top-right"
        assert matrix[2][2] == top_right, "Top-right should move to bottom-right"
        assert matrix[2][0] == bottom_right, "Bottom-right should move to bottom-left"
        assert matrix[0][0] == bottom_left, "Bottom-left should move to top-left"
    
    def test_center_element_unchanged_odd_matrix(self):
        """Test that center element in odd-sized matrix remains in place."""
        matrix = [[1, 2, 3],
                  [4, 5, 6],
                  [7, 8, 9]]
        center_value = matrix[1][1]  # 5
        
        self.solution.rotate(matrix)
        
        assert matrix[1][1] == center_value, "Center element in odd matrix should remain unchanged"
    
    # Edge case: Non-square matrix (if the algorithm should handle it)
    def test_non_square_matrix_behavior(self):
        """Test behavior with non-square matrix (should fail gracefully)."""
        matrix = [[1, 2, 3],
                  [4, 5, 6]]  # 2x3 matrix
        
        try:
            self.solution.rotate(matrix)
            # If it doesn't raise an exception, verify it doesn't corrupt data
            assert len(matrix) == 2, "Should not change matrix dimensions"
            assert all(len(row) == 3 for row in matrix), "Should not change row lengths"
        except (IndexError, ValueError):
            # This is acceptable - rotation only makes sense for square matrices
            pass


# Parametrized tests for systematic testing
class TestRotateImageParametrized:
    """Parametrized tests for comprehensive matrix size coverage."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    @pytest.mark.parametrize("size", [1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
    def test_various_matrix_sizes(self, size):
        """Test rotation for various matrix sizes systematically."""
        # Generate a matrix with unique values
        matrix = [[i * size + j + 1 for j in range(size)] for i in range(size)]
        original = copy.deepcopy(matrix)
        
        # Rotate the matrix
        self.solution.rotate(matrix)
        
        # Verify basic properties
        assert len(matrix) == size, f"Matrix size should remain {size}x{size}"
        assert all(len(row) == size for row in matrix), f"All rows should have length {size}"
        
        # Verify no data loss
        original_elements = set()
        for row in original:
            original_elements.update(row)
        
        rotated_elements = set()
        for row in matrix:
            rotated_elements.update(row)
        
        assert original_elements == rotated_elements, f"No data should be lost for {size}x{size} matrix"
    
    @pytest.mark.parametrize("value", [0, -1, 1, 100, -100, 999999, -999999])
    def test_various_value_ranges(self, value):
        """Test rotation with various value ranges."""
        matrix = [[value, value + 1],
                  [value + 2, value + 3]]
        expected = [[value + 2, value],
                    [value + 3, value + 1]]
        
        self.solution.rotate(matrix)
        assert matrix == expected, f"Rotation failed for values around {value}"


if __name__ == "__main__":
    # Run the tests
    pytest.main([__file__, "-v"])
