import pytest
import time
import copy
from typing import List
from leetcode_problems.rotate_image import Solution


class TestHelpers:
    """Helper functions for matrix testing and validation"""
    
    @staticmethod
    def create_matrix(n: int, pattern: str = "sequence") -> List[List[int]]:
        """Create test matrices with different patterns"""
        if pattern == "sequence":
            # Create matrix with sequential numbers 1, 2, 3, ...
            return [[i * n + j + 1 for j in range(n)] for i in range(n)]
        elif pattern == "zeros":
            # Create matrix filled with zeros
            return [[0 for _ in range(n)] for _ in range(n)]
        elif pattern == "ones":
            # Create matrix filled with ones
            return [[1 for _ in range(n)] for _ in range(n)]
        elif pattern == "identity":
            # Create identity matrix
            return [[1 if i == j else 0 for j in range(n)] for i in range(n)]
        elif pattern == "alternating":
            # Create alternating pattern
            return [[(i + j) % 2 for j in range(n)] for i in range(n)]
        elif pattern == "negative":
            # Create matrix with negative numbers
            return [[-((i * n + j + 1)) for j in range(n)] for i in range(n)]
        else:
            raise ValueError(f"Unknown pattern: {pattern}")
    
    @staticmethod
    def rotate_90_clockwise_reference(matrix: List[List[int]]) -> List[List[int]]:
        """Reference implementation for 90-degree clockwise rotation (creates new matrix)"""
        n = len(matrix)
        return [[matrix[n - 1 - j][i] for j in range(n)] for i in range(n)]
    
    @staticmethod
    def assert_matrices_equal(actual: List[List[int]], expected: List[List[int]], message: str = ""):
        """Assert that two matrices are equal with detailed error message"""
        assert len(actual) == len(expected), f"{message}: Matrix dimensions differ"
        for i in range(len(actual)):
            assert len(actual[i]) == len(expected[i]), f"{message}: Row {i} length differs"
            for j in range(len(actual[i])):
                assert actual[i][j] == expected[i][j], \
                    f"{message}: Element at ({i},{j}) differs: got {actual[i][j]}, expected {expected[i][j]}"
    
    @staticmethod
    def print_matrix(matrix: List[List[int]], title: str = "Matrix"):
        """Print matrix for debugging purposes"""
        print(f"\n{title}:")
        for row in matrix:
            print(row)
    
    @staticmethod
    def is_valid_matrix(matrix: List[List[int]]) -> bool:
        """Check if matrix is valid (square and non-empty)"""
        if not matrix or not matrix[0]:
            return False
        n = len(matrix)
        return all(len(row) == n for row in matrix)


class TestRotateImageBasic:
    """Test basic functionality of the rotate method"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.solution = Solution()
        self.helpers = TestHelpers()
    
    def test_1x1_matrix(self):
        """Test rotating a 1x1 matrix"""
        matrix = [[1]]
        original = copy.deepcopy(matrix)
        self.solution.rotate(matrix)
        # 1x1 matrix should remain unchanged
        self.helpers.assert_matrices_equal(matrix, original, "1x1 matrix rotation")
    
    def test_2x2_matrix_sequence(self):
        """Test rotating a 2x2 matrix with sequential numbers"""
        matrix = [[1, 2], [3, 4]]
        expected = [[3, 1], [4, 2]]
        self.solution.rotate(matrix)
        self.helpers.assert_matrices_equal(matrix, expected, "2x2 matrix rotation")
    
    def test_3x3_matrix_sequence(self):
        """Test rotating a 3x3 matrix with sequential numbers"""
        matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        expected = [[7, 4, 1], [8, 5, 2], [9, 6, 3]]
        self.solution.rotate(matrix)
        self.helpers.assert_matrices_equal(matrix, expected, "3x3 matrix rotation")
    
    def test_4x4_matrix_sequence(self):
        """Test rotating a 4x4 matrix with sequential numbers"""
        matrix = [
            [1, 2, 3, 4],
            [5, 6, 7, 8],
            [9, 10, 11, 12],
            [13, 14, 15, 16]
        ]
        expected = [
            [13, 9, 5, 1],
            [14, 10, 6, 2],
            [15, 11, 7, 3],
            [16, 12, 8, 4]
        ]
        self.solution.rotate(matrix)
        self.helpers.assert_matrices_equal(matrix, expected, "4x4 matrix rotation")
    
    def test_5x5_matrix_sequence(self):
        """Test rotating a 5x5 matrix (odd dimension)"""
        matrix = self.helpers.create_matrix(5, "sequence")
        expected = self.helpers.rotate_90_clockwise_reference(copy.deepcopy(matrix))
        self.solution.rotate(matrix)
        self.helpers.assert_matrices_equal(matrix, expected, "5x5 matrix rotation")
    
    def test_6x6_matrix_sequence(self):
        """Test rotating a 6x6 matrix (even dimension)"""
        matrix = self.helpers.create_matrix(6, "sequence")
        expected = self.helpers.rotate_90_clockwise_reference(copy.deepcopy(matrix))
        self.solution.rotate(matrix)
        self.helpers.assert_matrices_equal(matrix, expected, "6x6 matrix rotation")


class TestRotateImageEdgeCases:
    """Test edge cases and boundary conditions"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.solution = Solution()
        self.helpers = TestHelpers()
    
    def test_all_zeros_matrix(self):
        """Test rotating matrix filled with zeros"""
        for n in [2, 3, 4, 5]:
            matrix = self.helpers.create_matrix(n, "zeros")
            expected = copy.deepcopy(matrix)  # All zeros should remain all zeros
            self.solution.rotate(matrix)
            self.helpers.assert_matrices_equal(matrix, expected, f"{n}x{n} zeros matrix")
    
    def test_all_ones_matrix(self):
        """Test rotating matrix filled with ones"""
        for n in [2, 3, 4, 5]:
            matrix = self.helpers.create_matrix(n, "ones")
            expected = copy.deepcopy(matrix)  # All ones should remain all ones
            self.solution.rotate(matrix)
            self.helpers.assert_matrices_equal(matrix, expected, f"{n}x{n} ones matrix")
    
    def test_identity_matrix(self):
        """Test rotating identity matrices"""
        for n in [2, 3, 4, 5]:
            matrix = self.helpers.create_matrix(n, "identity")
            expected = self.helpers.rotate_90_clockwise_reference(copy.deepcopy(matrix))
            self.solution.rotate(matrix)
            self.helpers.assert_matrices_equal(matrix, expected, f"{n}x{n} identity matrix")
    
    def test_alternating_pattern(self):
        """Test rotating matrix with alternating 0s and 1s"""
        for n in [2, 3, 4, 5, 6]:
            matrix = self.helpers.create_matrix(n, "alternating")
            expected = self.helpers.rotate_90_clockwise_reference(copy.deepcopy(matrix))
            self.solution.rotate(matrix)
            self.helpers.assert_matrices_equal(matrix, expected, f"{n}x{n} alternating pattern")
    
    def test_negative_numbers(self):
        """Test rotating matrix with negative numbers"""
        for n in [2, 3, 4, 5]:
            matrix = self.helpers.create_matrix(n, "negative")
            expected = self.helpers.rotate_90_clockwise_reference(copy.deepcopy(matrix))
            self.solution.rotate(matrix)
            self.helpers.assert_matrices_equal(matrix, expected, f"{n}x{n} negative numbers")
    
    def test_large_numbers(self):
        """Test rotating matrix with large numbers"""
        matrix = [[1000000, 2000000], [3000000, 4000000]]
        expected = [[3000000, 1000000], [4000000, 2000000]]
        self.solution.rotate(matrix)
        self.helpers.assert_matrices_equal(matrix, expected, "Large numbers matrix")
    
    def test_mixed_positive_negative(self):
        """Test rotating matrix with mixed positive and negative numbers"""
        matrix = [[-1, 2, -3], [4, -5, 6], [-7, 8, -9]]
        expected = [[-7, 4, -1], [8, -5, 2], [-9, 6, -3]]
        self.solution.rotate(matrix)
        self.helpers.assert_matrices_equal(matrix, expected, "Mixed positive/negative matrix")


class TestRotateImageSizes:
    """Test different matrix sizes to ensure algorithm works for all dimensions"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.solution = Solution()
        self.helpers = TestHelpers()
    
    def test_even_sized_matrices(self):
        """Test all even-sized matrices from 2x2 to 10x10"""
        for n in [2, 4, 6, 8, 10]:
            matrix = self.helpers.create_matrix(n, "sequence")
            expected = self.helpers.rotate_90_clockwise_reference(copy.deepcopy(matrix))
            self.solution.rotate(matrix)
            self.helpers.assert_matrices_equal(matrix, expected, f"{n}x{n} even-sized matrix")
    
    def test_odd_sized_matrices(self):
        """Test all odd-sized matrices from 1x1 to 11x11"""
        for n in [1, 3, 5, 7, 9, 11]:
            matrix = self.helpers.create_matrix(n, "sequence")
            expected = self.helpers.rotate_90_clockwise_reference(copy.deepcopy(matrix))
            self.solution.rotate(matrix)
            self.helpers.assert_matrices_equal(matrix, expected, f"{n}x{n} odd-sized matrix")
    
    def test_medium_matrices(self):
        """Test medium-sized matrices (12x12 to 20x20)"""
        for n in [12, 15, 18, 20]:
            matrix = self.helpers.create_matrix(n, "sequence")
            expected = self.helpers.rotate_90_clockwise_reference(copy.deepcopy(matrix))
            self.solution.rotate(matrix)
            self.helpers.assert_matrices_equal(matrix, expected, f"{n}x{n} medium-sized matrix")


class TestRotateImageAlgorithm:
    """Test specific algorithm behavior and edge cases"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.solution = Solution()
        self.helpers = TestHelpers()
    
    def test_in_place_modification(self):
        """Test that rotation is done in-place (no new matrix created)"""
        matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        original_id = id(matrix)
        original_row_ids = [id(row) for row in matrix]
        
        self.solution.rotate(matrix)
        
        # Matrix object should be the same
        assert id(matrix) == original_id, "Matrix object should not change"
        # Row objects should be the same
        for i, row in enumerate(matrix):
            assert id(row) == original_row_ids[i], f"Row {i} object should not change"
    
    def test_four_rotations_return_original(self):
        """Test that four 90-degree rotations return to original matrix"""
        original = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        matrix = copy.deepcopy(original)
        
        # Apply rotation 4 times
        for i in range(4):
            self.solution.rotate(matrix)
        
        self.helpers.assert_matrices_equal(matrix, original, "Four rotations should return original")
    
    def test_rotation_steps(self):
        """Test each step of rotation progression"""
        original = [[1, 2], [3, 4]]
        matrix = copy.deepcopy(original)
        
        # First rotation: 90 degrees
        self.solution.rotate(matrix)
        expected_90 = [[3, 1], [4, 2]]
        self.helpers.assert_matrices_equal(matrix, expected_90, "90-degree rotation")
        
        # Second rotation: 180 degrees
        self.solution.rotate(matrix)
        expected_180 = [[4, 3], [2, 1]]
        self.helpers.assert_matrices_equal(matrix, expected_180, "180-degree rotation")
        
        # Third rotation: 270 degrees
        self.solution.rotate(matrix)
        expected_270 = [[2, 4], [1, 3]]
        self.helpers.assert_matrices_equal(matrix, expected_270, "270-degree rotation")
        
        # Fourth rotation: 360 degrees (back to original)
        self.solution.rotate(matrix)
        self.helpers.assert_matrices_equal(matrix, original, "360-degree rotation")
    
    def test_center_element_odd_matrix(self):
        """Test that center element stays in place for odd-sized matrices"""
        matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        center_value = matrix[1][1]  # Center element (5)
        
        self.solution.rotate(matrix)
        
        # Center should remain the same
        assert matrix[1][1] == center_value, "Center element should not move in odd-sized matrix"
    
    def test_corner_elements_movement(self):
        """Test that corner elements move to correct positions"""
        matrix = [[1, 2], [3, 4]]
        
        # Record corner positions
        top_left = matrix[0][0]      # 1
        top_right = matrix[0][1]     # 2
        bottom_left = matrix[1][0]   # 3
        bottom_right = matrix[1][1]  # 4
        
        self.solution.rotate(matrix)
        
        # After 90-degree clockwise rotation:
        # top_left -> top_right
        # top_right -> bottom_right
        # bottom_right -> bottom_left
        # bottom_left -> top_left
        assert matrix[0][1] == top_left, "Top-left should move to top-right"
        assert matrix[1][1] == top_right, "Top-right should move to bottom-right"
        assert matrix[1][0] == bottom_right, "Bottom-right should move to bottom-left"
        assert matrix[0][0] == bottom_left, "Bottom-left should move to top-left"


class TestRotateImagePerformance:
    """Performance tests for the rotation algorithm"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.solution = Solution()
        self.helpers = TestHelpers()
    
    def test_small_matrix_performance(self):
        """Test performance on small matrices (10x10)"""
        matrix = self.helpers.create_matrix(10, "sequence")
        
        start_time = time.time()
        self.solution.rotate(matrix)
        execution_time = time.time() - start_time
        
        # Should complete very quickly
        assert execution_time < 0.1, f"Small matrix rotation too slow: {execution_time}s"
    
    def test_medium_matrix_performance(self):
        """Test performance on medium matrices (50x50)"""
        matrix = self.helpers.create_matrix(50, "sequence")
        
        start_time = time.time()
        self.solution.rotate(matrix)
        execution_time = time.time() - start_time
        
        # Should complete reasonably quickly
        assert execution_time < 1.0, f"Medium matrix rotation too slow: {execution_time}s"
    
    def test_large_matrix_performance(self):
        """Test performance on large matrices (100x100)"""
        matrix = self.helpers.create_matrix(100, "sequence")
        
        start_time = time.time()
        self.solution.rotate(matrix)
        execution_time = time.time() - start_time
        
        # Should complete in reasonable time
        assert execution_time < 2.0, f"Large matrix rotation too slow: {execution_time}s"
    
    def test_repeated_rotations_performance(self):
        """Test performance of repeated rotations"""
        matrix = self.helpers.create_matrix(20, "sequence")
        
        start_time = time.time()
        # Perform 100 rotations
        for _ in range(100):
            self.solution.rotate(matrix)
        execution_time = time.time() - start_time
        
        # Should complete batch rotations efficiently
        assert execution_time < 5.0, f"Repeated rotations too slow: {execution_time}s"
    
    def test_memory_efficiency(self):
        """Test that rotation doesn't create unnecessary objects"""
        import gc
        
        matrix = self.helpers.create_matrix(20, "sequence")
        
        # Force garbage collection and measure
        gc.collect()
        objects_before = len(gc.get_objects())
        
        self.solution.rotate(matrix)
        
        gc.collect()
        objects_after = len(gc.get_objects())
        
        # Should not create many new objects (allowing some tolerance)
        object_increase = objects_after - objects_before
        assert object_increase < 100, f"Too many objects created: {object_increase}"


class TestRotateImageErrorHandling:
    """Test error handling and edge cases"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.solution = Solution()
        self.helpers = TestHelpers()
    
    def test_empty_matrix_handling(self):
        """Test behavior with empty matrix"""
        try:
            matrix = []
            self.solution.rotate(matrix)
            # If it doesn't crash, that's acceptable
        except (IndexError, ZeroDivisionError):
            # These exceptions are acceptable for empty input
            pass
    
    def test_single_empty_row(self):
        """Test behavior with matrix containing empty row"""
        try:
            matrix = [[]]
            self.solution.rotate(matrix)
            # If it doesn't crash, that's acceptable
        except (IndexError, ZeroDivisionError):
            # These exceptions are acceptable for malformed input
            pass
    
    def test_integer_division_behavior(self):
        """Test that integer division works correctly for both even and odd n"""
        # This tests the specific lines: n/2 and m = n/2 or n/2 + 1
        
        # Test even n (n = 4)
        matrix = self.helpers.create_matrix(4, "sequence")
        expected = self.helpers.rotate_90_clockwise_reference(copy.deepcopy(matrix))
        self.solution.rotate(matrix)
        self.helpers.assert_matrices_equal(matrix, expected, "Even n integer division")
        
        # Test odd n (n = 5)  
        matrix = self.helpers.create_matrix(5, "sequence")
        expected = self.helpers.rotate_90_clockwise_reference(copy.deepcopy(matrix))
        self.solution.rotate(matrix)
        self.helpers.assert_matrices_equal(matrix, expected, "Odd n integer division")
    
    def test_matrix_bounds_access(self):
        """Test that all matrix accesses are within bounds"""
        # Test with various sizes to ensure no index out of bounds
        for n in range(1, 10):
            matrix = self.helpers.create_matrix(n, "sequence")
            try:
                self.solution.rotate(matrix)
                # Should not raise IndexError
            except IndexError:
                pytest.fail(f"Index out of bounds for {n}x{n} matrix")


class TestRotateImageComplexCases:
    """Test complex and stress cases"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.solution = Solution()
        self.helpers = TestHelpers()
    
    def test_symmetric_matrices(self):
        """Test rotation of symmetric matrices"""
        # Create symmetric matrix
        matrix = [[1, 2, 3], [2, 4, 5], [3, 5, 6]]
        expected = self.helpers.rotate_90_clockwise_reference(copy.deepcopy(matrix))
        self.solution.rotate(matrix)
        self.helpers.assert_matrices_equal(matrix, expected, "Symmetric matrix")
    
    def test_antisymmetric_matrices(self):
        """Test rotation of antisymmetric matrices"""
        matrix = [[0, 1, 2], [-1, 0, 3], [-2, -3, 0]]
        expected = self.helpers.rotate_90_clockwise_reference(copy.deepcopy(matrix))
        self.solution.rotate(matrix)
        self.helpers.assert_matrices_equal(matrix, expected, "Antisymmetric matrix")
    
    def test_sparse_matrices(self):
        """Test rotation of sparse matrices (mostly zeros)"""
        matrix = [[0, 0, 1], [0, 2, 0], [3, 0, 0]]
        expected = self.helpers.rotate_90_clockwise_reference(copy.deepcopy(matrix))
        self.solution.rotate(matrix)
        self.helpers.assert_matrices_equal(matrix, expected, "Sparse matrix")
    
    def test_extreme_values(self):
        """Test rotation with extreme integer values"""
        import sys
        max_int = sys.maxsize
        min_int = -sys.maxsize - 1
        
        matrix = [[max_int, 0], [0, min_int]]
        expected = [[0, max_int], [min_int, 0]]
        self.solution.rotate(matrix)
        self.helpers.assert_matrices_equal(matrix, expected, "Extreme values matrix")
    
    def test_consecutive_rotations_different_sizes(self):
        """Test consecutive rotations on matrices of different sizes"""
        sizes = [2, 3, 4, 5, 6]
        for n in sizes:
            matrix = self.helpers.create_matrix(n, "sequence")
            original = copy.deepcopy(matrix)
            
            # Apply 4 rotations (should return to original)
            for _ in range(4):
                self.solution.rotate(matrix)
            
            self.helpers.assert_matrices_equal(matrix, original, f"Consecutive rotations {n}x{n}")


class TestRotateImagePython2Compatibility:
    """Test Python 2 specific behavior (integer division)"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.solution = Solution()
        self.helpers = TestHelpers()
    
    def test_integer_division_floor_behavior(self):
        """Test that integer division behaves like floor division"""
        # In Python 2, 5/2 = 2 (floor division)
        # This tests the specific behavior of n/2 in the algorithm
        
        # For n=5: n/2 should be 2 (not 2.5)
        matrix = self.helpers.create_matrix(5, "sequence")
        expected = self.helpers.rotate_90_clockwise_reference(copy.deepcopy(matrix))
        
        # Manually verify the algorithm uses correct integer division
        n = len(matrix)
        if n % 2 == 0:
            m = n // 2  # Use // for explicit floor division
        else:
            m = n // 2 + 1
        
        # The algorithm should work with these values
        self.solution.rotate(matrix)
        self.helpers.assert_matrices_equal(matrix, expected, "Integer division behavior")
    
    def test_range_with_integer_division(self):
        """Test that range() works correctly with integer division results"""
        # Test various sizes to ensure range(n//2) works correctly
        for n in range(1, 10):
            matrix = self.helpers.create_matrix(n, "sequence")
            expected = self.helpers.rotate_90_clockwise_reference(copy.deepcopy(matrix))
            self.solution.rotate(matrix)
            self.helpers.assert_matrices_equal(matrix, expected, f"Range with division n={n}")


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v", "--tb=short"]) 