import pytest
import time
import copy
from leetcode_problems.rotate_image import Solution


class TestRotateImage:
    
    def setup_method(self):
        """Setup for each test method"""
        self.solution = Solution()
    
    # Basic functionality tests
    def test_rotate_1x1_matrix(self):
        """Test rotating 1x1 matrix"""
        matrix = [[1]]
        expected = [[1]]
        self.solution.rotate(matrix)
        assert matrix == expected
    
    def test_rotate_2x2_matrix(self):
        """Test rotating 2x2 matrix"""
        matrix = [[1, 2], [3, 4]]
        expected = [[3, 1], [4, 2]]
        self.solution.rotate(matrix)
        assert matrix == expected
    
    def test_rotate_3x3_matrix(self):
        """Test rotating 3x3 matrix"""
        matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        expected = [[7, 4, 1], [8, 5, 2], [9, 6, 3]]
        self.solution.rotate(matrix)
        assert matrix == expected
    
    def test_rotate_4x4_matrix(self):
        """Test rotating 4x4 matrix"""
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
        assert matrix == expected
    
    def test_rotate_5x5_matrix(self):
        """Test rotating 5x5 matrix"""
        matrix = [
            [1, 2, 3, 4, 5],
            [6, 7, 8, 9, 10],
            [11, 12, 13, 14, 15],
            [16, 17, 18, 19, 20],
            [21, 22, 23, 24, 25]
        ]
        expected = [
            [21, 16, 11, 6, 1],
            [22, 17, 12, 7, 2],
            [23, 18, 13, 8, 3],
            [24, 19, 14, 9, 4],
            [25, 20, 15, 10, 5]
        ]
        self.solution.rotate(matrix)
        assert matrix == expected
    
    # Edge cases and boundary conditions
    def test_rotate_zeros_matrix(self):
        """Test rotating matrix with all zeros"""
        matrix = [[0, 0], [0, 0]]
        expected = [[0, 0], [0, 0]]
        self.solution.rotate(matrix)
        assert matrix == expected
    
    def test_rotate_negative_values(self):
        """Test rotating matrix with negative values"""
        matrix = [[-1, -2], [-3, -4]]
        expected = [[-3, -1], [-4, -2]]
        self.solution.rotate(matrix)
        assert matrix == expected
    
    def test_rotate_mixed_values(self):
        """Test rotating matrix with mixed positive/negative values"""
        matrix = [[-1, 2], [3, -4]]
        expected = [[3, -1], [-4, 2]]
        self.solution.rotate(matrix)
        assert matrix == expected
    
    def test_rotate_large_values(self):
        """Test rotating matrix with large values"""
        matrix = [[1000, 2000], [3000, 4000]]
        expected = [[3000, 1000], [4000, 2000]]
        self.solution.rotate(matrix)
        assert matrix == expected
    
    def test_rotate_duplicate_values(self):
        """Test rotating matrix with duplicate values"""
        matrix = [[1, 1, 1], [2, 2, 2], [3, 3, 3]]
        expected = [[3, 2, 1], [3, 2, 1], [3, 2, 1]]
        self.solution.rotate(matrix)
        assert matrix == expected
    
    # In-place modification tests
    def test_modifies_original_matrix(self):
        """Test that original matrix is modified in-place"""
        original = [[1, 2], [3, 4]]
        matrix = original
        self.solution.rotate(matrix)
        assert matrix is original
        assert matrix == [[3, 1], [4, 2]]
    
    def test_no_return_value(self):
        """Test that function returns None"""
        matrix = [[1, 2], [3, 4]]
        result = self.solution.rotate(matrix)
        assert result is None
    
    def test_preserves_matrix_dimensions(self):
        """Test that matrix dimensions are preserved"""
        sizes = [1, 2, 3, 4, 5]
        for n in sizes:
            matrix = [[i*n + j for j in range(n)] for i in range(n)]
            original_rows = len(matrix)
            original_cols = len(matrix[0])
            
            self.solution.rotate(matrix)
            
            assert len(matrix) == original_rows
            assert len(matrix[0]) == original_cols
    
    # Multiple rotation tests
    def test_four_rotations_identity(self):
        """Test that four 90-degree rotations return to original"""
        original = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        matrix = copy.deepcopy(original)
        
        # Rotate 4 times
        for _ in range(4):
            self.solution.rotate(matrix)
        
        assert matrix == original
    
    def test_two_rotations_180_degrees(self):
        """Test that two rotations equal 180-degree rotation"""
        matrix = [[1, 2], [3, 4]]
        expected_180 = [[4, 3], [2, 1]]
        
        # Rotate twice
        self.solution.rotate(matrix)
        self.solution.rotate(matrix)
        
        assert matrix == expected_180
    
    def test_three_rotations_270_degrees(self):
        """Test that three rotations equal 270-degree rotation"""
        matrix = [[1, 2], [3, 4]]
        expected_270 = [[2, 4], [1, 3]]
        
        # Rotate three times
        for _ in range(3):
            self.solution.rotate(matrix)
        
        assert matrix == expected_270
    
    # Performance tests
    def test_performance_large_matrix(self):
        """Test performance with large matrix"""
        n = 100
        matrix = [[i*n + j for j in range(n)] for i in range(n)]
        
        start_time = time.time()
        self.solution.rotate(matrix)
        end_time = time.time()
        
        # Should complete in reasonable time
        assert end_time - start_time < 1.0
        
        # Verify correctness for corners
        # After rotation: bottom-left -> top-left, top-left -> top-right
        assert matrix[0][0] == (n-1)*n  # Bottom-left (row n-1, col 0) -> top-left
        assert matrix[0][n-1] == 0  # Top-left (row 0, col 0) -> top-right
    
    def test_performance_multiple_operations(self):
        """Test performance of multiple operations"""
        operations = []
        for size in [10, 20, 30]:
            matrix = [[i*size + j for j in range(size)] for i in range(size)]
            
            start_time = time.time()
            self.solution.rotate(matrix)
            end_time = time.time()
            
            operations.append(end_time - start_time)
        
        # All operations should be fast
        for op_time in operations:
            assert op_time < 0.1
    
    # Memory efficiency tests
    def test_memory_efficiency(self):
        """Test that rotation uses O(1) extra space"""
        import gc
        
        gc.collect()
        initial_objects = len(gc.get_objects())
        
        matrix = [[i*10 + j for j in range(10)] for i in range(10)]
        self.solution.rotate(matrix)
        
        gc.collect()
        final_objects = len(gc.get_objects())
        
        # Should not create many new objects
        assert final_objects - initial_objects < 50
    
    # Correctness validation tests
    def test_corner_elements_rotation(self):
        """Test that corner elements rotate correctly"""
        matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        
        # Store original corners
        top_left = matrix[0][0]      # 1
        top_right = matrix[0][2]     # 3
        bottom_left = matrix[2][0]   # 7
        bottom_right = matrix[2][2]  # 9
        
        self.solution.rotate(matrix)
        
        # Check corner rotation: TL->TR, TR->BR, BR->BL, BL->TL
        assert matrix[0][2] == top_left      # 1 -> top-right
        assert matrix[2][2] == top_right     # 3 -> bottom-right
        assert matrix[2][0] == bottom_right  # 9 -> bottom-left
        assert matrix[0][0] == bottom_left   # 7 -> top-left
    
    def test_center_element_unchanged(self):
        """Test that center element in odd-sized matrix stays in place"""
        matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        center_value = matrix[1][1]  # 5
        
        self.solution.rotate(matrix)
        
        assert matrix[1][1] == center_value
    
    def test_edge_elements_rotation(self):
        """Test that edge elements rotate correctly"""
        matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        
        # Store original edge elements
        top_middle = matrix[0][1]    # 2
        right_middle = matrix[1][2]  # 6
        bottom_middle = matrix[2][1] # 8
        left_middle = matrix[1][0]   # 4
        
        self.solution.rotate(matrix)
        
        # Check edge rotation
        assert matrix[1][2] == top_middle     # 2 -> right
        assert matrix[2][1] == right_middle   # 6 -> bottom
        assert matrix[1][0] == bottom_middle  # 8 -> left
        assert matrix[0][1] == left_middle    # 4 -> top
    
    # Systematic size tests
    def test_various_matrix_sizes(self):
        """Test rotation for various matrix sizes"""
        for n in range(1, 8):
            matrix = [[i*n + j + 1 for j in range(n)] for i in range(n)]
            original = copy.deepcopy(matrix)
            
            # Rotate and verify 4 rotations return to original
            for _ in range(4):
                self.solution.rotate(matrix)
            
            assert matrix == original, f"Failed for size {n}x{n}"
    
    def test_pattern_preservation(self):
        """Test that patterns are preserved during rotation"""
        # Diagonal pattern
        matrix = [[1 if i == j else 0 for j in range(3)] for i in range(3)]
        self.solution.rotate(matrix)
        
        # After rotation, anti-diagonal should be 1s
        for i in range(3):
            assert matrix[i][2-i] == 1
    
    def test_symmetry_properties(self):
        """Test rotation of symmetric matrices"""
        # Symmetric matrix
        matrix = [[1, 2, 3], [2, 4, 5], [3, 5, 6]]
        original = copy.deepcopy(matrix)
        
        self.solution.rotate(matrix)
        
        # Verify rotation occurred (should not be identical unless special case)
        assert matrix != original
        
        # Verify dimensions preserved
        assert len(matrix) == len(original)
        assert len(matrix[0]) == len(original[0])
    
    # Stress tests
    def test_alternating_pattern(self):
        """Test with alternating pattern"""
        matrix = [[1 if (i+j) % 2 == 0 else 0 for j in range(4)] for i in range(4)]
        original = copy.deepcopy(matrix)
        
        # Four rotations should return to original
        for _ in range(4):
            self.solution.rotate(matrix)
        
        assert matrix == original
    
    def test_sequential_values(self):
        """Test with sequential values"""
        n = 6
        matrix = [[i*n + j for j in range(n)] for i in range(n)]
        
        # Store some key positions
        original_top_left = matrix[0][0]
        original_bottom_right = matrix[n-1][n-1]
        
        self.solution.rotate(matrix)
        
        # Verify specific rotations
        assert matrix[0][n-1] == original_top_left
        assert matrix[n-1][0] == original_bottom_right
    
    # Regression tests
    def test_no_side_effects_on_references(self):
        """Test that rotation doesn't affect external references incorrectly"""
        matrix = [[1, 2], [3, 4]]
        row_ref = matrix[0]
        original_row_id = id(row_ref)
        
        self.solution.rotate(matrix)
        
        # Row reference should still point to same object
        assert id(matrix[0]) == original_row_id
    
    def test_maintains_list_structure(self):
        """Test that list structure is maintained"""
        matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        
        # Store references to rows
        row_refs = [id(row) for row in matrix]
        
        self.solution.rotate(matrix)
        
        # Row objects should be the same (only contents changed)
        current_refs = [id(row) for row in matrix]
        assert current_refs == row_refs
    
    def test_integer_division_compatibility(self):
        """Test compatibility with integer division behavior"""
        # Test both even and odd sizes to ensure division works correctly
        for n in [2, 3, 4, 5, 6, 7, 8]:
            matrix = [[i*n + j for j in range(n)] for i in range(n)]
            original = copy.deepcopy(matrix)
            
            # Should not raise any errors
            self.solution.rotate(matrix)
            
            # Verify it's actually rotated (not identity)
            if n > 1:
                assert matrix != original
    
    def test_boundary_index_access(self):
        """Test that all index accesses are within bounds"""
        # This test ensures no IndexError occurs
        for n in range(1, 10):
            matrix = [[i*n + j for j in range(n)] for i in range(n)]
            
            try:
                self.solution.rotate(matrix)
                # If we get here, no IndexError occurred
                assert True
            except IndexError:
                pytest.fail(f"IndexError occurred for {n}x{n} matrix")
    
    def test_value_range_preservation(self):
        """Test that all original values are preserved"""
        matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        original_values = set()
        for row in matrix:
            original_values.update(row)
        
        self.solution.rotate(matrix)
        
        rotated_values = set()
        for row in matrix:
            rotated_values.update(row)
        
        assert original_values == rotated_values
    
    def test_deterministic_behavior(self):
        """Test that rotation is deterministic"""
        matrix1 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        matrix2 = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        
        self.solution.rotate(matrix1)
        self.solution.rotate(matrix2)
        
        assert matrix1 == matrix2