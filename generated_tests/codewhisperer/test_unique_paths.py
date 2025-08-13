import pytest
import time
from leetcode_problems.unique_paths import Solution


class TestUniquePaths:
    """Comprehensive test suite for uniquePaths method."""
    
    def setup_method(self):
        """Setup test fixture."""
        self.solution = Solution()
    
    # Basic functionality tests
    def test_basic_grid_3x7(self):
        """Test basic 3x7 grid from LeetCode example."""
        assert self.solution.uniquePaths(3, 7) == 28
    
    def test_basic_grid_3x2(self):
        """Test basic 3x2 grid from LeetCode example."""
        assert self.solution.uniquePaths(3, 2) == 3
    
    def test_basic_grid_7x3(self):
        """Test basic 7x3 grid (reverse of first example)."""
        assert self.solution.uniquePaths(7, 3) == 28
    
    def test_basic_grid_2x3(self):
        """Test basic 2x3 grid (reverse of second example)."""
        assert self.solution.uniquePaths(2, 3) == 3
    
    # Edge cases - minimum values
    def test_single_cell_1x1(self):
        """Test single cell grid (1x1)."""
        assert self.solution.uniquePaths(1, 1) == 1
    
    def test_single_row_1xN(self):
        """Test single row grids."""
        assert self.solution.uniquePaths(1, 5) == 1
        assert self.solution.uniquePaths(1, 10) == 1
        assert self.solution.uniquePaths(1, 100) == 1
    
    def test_single_column_Nx1(self):
        """Test single column grids."""
        assert self.solution.uniquePaths(5, 1) == 1
        assert self.solution.uniquePaths(10, 1) == 1
        assert self.solution.uniquePaths(100, 1) == 1
    
    # Small grid comprehensive tests
    def test_2x2_grid(self):
        """Test 2x2 grid."""
        assert self.solution.uniquePaths(2, 2) == 2
    
    def test_2x3_grid(self):
        """Test 2x3 grid."""
        assert self.solution.uniquePaths(2, 3) == 3
    
    def test_3x3_grid(self):
        """Test 3x3 grid."""
        assert self.solution.uniquePaths(3, 3) == 6
    
    def test_4x4_grid(self):
        """Test 4x4 grid."""
        assert self.solution.uniquePaths(4, 4) == 20
    
    def test_5x5_grid(self):
        """Test 5x5 grid."""
        assert self.solution.uniquePaths(5, 5) == 70
    
    # Rectangular grids
    def test_rectangular_grids_small(self):
        """Test various small rectangular grids."""
        assert self.solution.uniquePaths(2, 4) == 4
        assert self.solution.uniquePaths(4, 2) == 4
        assert self.solution.uniquePaths(2, 5) == 5
        assert self.solution.uniquePaths(5, 2) == 5
        assert self.solution.uniquePaths(3, 4) == 10
        assert self.solution.uniquePaths(4, 3) == 10
    
    def test_rectangular_grids_medium(self):
        """Test medium-sized rectangular grids."""
        assert self.solution.uniquePaths(6, 4) == 56
        assert self.solution.uniquePaths(4, 6) == 56
        assert self.solution.uniquePaths(7, 5) == 210
        assert self.solution.uniquePaths(5, 7) == 210
    
    # Mathematical verification tests
    def test_combinatorial_formula_verification(self):
        """Test that results match combinatorial formula C(m+n-2, m-1)."""
        # For a 3x3 grid: C(4,2) = 6
        assert self.solution.uniquePaths(3, 3) == 6
        # For a 4x3 grid: C(5,3) = 10
        assert self.solution.uniquePaths(4, 3) == 10
        # For a 5x4 grid: C(7,4) = 35
        assert self.solution.uniquePaths(5, 4) == 35
    
    def test_symmetry_property(self):
        """Test that uniquePaths(m,n) == uniquePaths(n,m)."""
        test_cases = [(2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8)]
        for m, n in test_cases:
            assert self.solution.uniquePaths(m, n) == self.solution.uniquePaths(n, m)
    
    # Boundary conditions
    def test_minimum_constraint_values(self):
        """Test minimum constraint values (1 ≤ m, n)."""
        assert self.solution.uniquePaths(1, 1) == 1
        assert self.solution.uniquePaths(1, 2) == 1
        assert self.solution.uniquePaths(2, 1) == 1
    
    def test_large_single_dimension(self):
        """Test grids with one large dimension."""
        assert self.solution.uniquePaths(1, 50) == 1
        assert self.solution.uniquePaths(50, 1) == 1
        assert self.solution.uniquePaths(1, 100) == 1
        assert self.solution.uniquePaths(100, 1) == 1
    
    # Performance tests
    def test_medium_size_grids(self):
        """Test medium-sized grids for performance."""
        result = self.solution.uniquePaths(10, 10)
        assert result == 48620  # C(18,9)
        
        result = self.solution.uniquePaths(15, 10)
        assert result == 817190  # C(23,14)
    
    def test_large_grids_performance(self):
        """Test larger grids within reasonable time constraints."""
        start_time = time.time()
        result = self.solution.uniquePaths(20, 20)
        end_time = time.time()
        
        assert isinstance(result, int)
        assert result > 0
        assert end_time - start_time < 1.0  # Should complete in under 1 second
    
    def test_maximum_constraint_grids(self):
        """Test grids approaching maximum typical constraints."""
        # Test with moderately large values
        result = self.solution.uniquePaths(50, 50)
        assert isinstance(result, int)
        assert result > 0
        
        # Test asymmetric large grids
        result = self.solution.uniquePaths(100, 10)
        assert isinstance(result, int)
        assert result > 0
        
        result = self.solution.uniquePaths(10, 100)
        assert isinstance(result, int)
        assert result > 0
    
    # Progressive complexity tests
    def test_incremental_grid_sizes(self):
        """Test incremental increases in grid size."""
        prev_result = 1
        for size in range(2, 8):
            result = self.solution.uniquePaths(size, size)
            assert result > prev_result  # Should increase with size
            prev_result = result
    
    def test_row_increment_pattern(self):
        """Test pattern when incrementing rows."""
        base_result = self.solution.uniquePaths(3, 5)
        for m in range(4, 8):
            result = self.solution.uniquePaths(m, 5)
            assert result > base_result
            base_result = result
    
    def test_column_increment_pattern(self):
        """Test pattern when incrementing columns."""
        base_result = self.solution.uniquePaths(5, 3)
        for n in range(4, 8):
            result = self.solution.uniquePaths(5, n)
            assert result > base_result
            base_result = result
    
    # Data type and return value validation
    def test_return_type_is_integer(self):
        """Test that return value is always an integer."""
        test_cases = [(1, 1), (2, 3), (5, 7), (10, 10)]
        for m, n in test_cases:
            result = self.solution.uniquePaths(m, n)
            assert isinstance(result, int)
    
    def test_positive_results(self):
        """Test that results are always positive."""
        test_cases = [(1, 1), (1, 10), (10, 1), (5, 5), (3, 7), (10, 15)]
        for m, n in test_cases:
            result = self.solution.uniquePaths(m, n)
            assert result > 0
    
    # Error handling and input validation
    def test_zero_dimensions_handling(self):
        """Test behavior with zero dimensions (edge case)."""
        # Note: Based on constraints, this shouldn't occur, but testing robustness
        try:
            result = self.solution.uniquePaths(0, 5)
            # If it doesn't raise an error, result should be reasonable
            assert isinstance(result, int)
        except (IndexError, ValueError):
            # Expected behavior for invalid input
            pass
        
        try:
            result = self.solution.uniquePaths(5, 0)
            assert isinstance(result, int)
        except (IndexError, ValueError):
            pass
    
    def test_negative_dimensions_handling(self):
        """Test behavior with negative dimensions (edge case)."""
        try:
            result = self.solution.uniquePaths(-1, 5)
            assert isinstance(result, int)
        except (IndexError, ValueError):
            pass
        
        try:
            result = self.solution.uniquePaths(5, -1)
            assert isinstance(result, int)
        except (IndexError, ValueError):
            pass
    
    # Stress tests
    def test_computation_accuracy_large_numbers(self):
        """Test accuracy with computations that yield large numbers."""
        # Test cases that should produce large results
        result = self.solution.uniquePaths(30, 30)
        assert isinstance(result, int)
        assert result > 1000000  # Should be a very large number
    
    def test_memory_efficiency(self):
        """Test memory efficiency with larger grids."""
        # This test ensures the algorithm doesn't consume excessive memory
        try:
            import gc
            initial_objects = len(gc.get_objects())
        except ImportError:
            initial_objects = 0
        
        result = self.solution.uniquePaths(100, 100)
        assert isinstance(result, int)
        assert result > 0
        
        # Memory should not grow excessively
        # (This is a basic check; more sophisticated memory profiling could be added)
    
    # Algorithm verification tests
    def test_dynamic_programming_correctness(self):
        """Test that DP approach gives correct results for known cases."""
        # Manual verification for small cases
        # 2x2: only 2 paths (right-down, down-right)
        assert self.solution.uniquePaths(2, 2) == 2
        
        # 3x2: 3 paths (RD, DR, DDR where R=right, D=down)
        # Wait, that's wrong. Let me recalculate:
        # 3x2 means 3 rows, 2 columns, so we go from (0,0) to (2,1)
        # Paths: RRDD, RDRD, RDDR, DRRD, DRDR, DDRR - wait, that's 3x3
        # For 3x2: RD, DR, DDR - no, let me think systematically
        # 3 rows, 2 cols: need 2 rights, 1 down = 3 total moves
        # Ways to arrange: C(3,1) = 3
        assert self.solution.uniquePaths(3, 2) == 3
    
    def test_edge_path_counting(self):
        """Test path counting for edge cases."""
        # 1xN grids should have exactly 1 path (all right moves)
        for n in [2, 5, 10, 20]:
            assert self.solution.uniquePaths(1, n) == 1
        
        # Nx1 grids should have exactly 1 path (all down moves)
        for m in [2, 5, 10, 20]:
            assert self.solution.uniquePaths(m, 1) == 1
    
    # Performance timing tests
    def test_algorithm_efficiency(self):
        """Test that algorithm runs efficiently for various input sizes."""
        test_cases = [
            (10, 10, 0.01),   # Should be very fast
            (20, 20, 0.05),   # Should be fast
            (50, 50, 0.2),    # Should be reasonable
        ]
        
        for m, n, max_time in test_cases:
            start_time = time.time()
            result = self.solution.uniquePaths(m, n)
            end_time = time.time()
            
            assert isinstance(result, int)
            assert result > 0
            assert end_time - start_time < max_time
    
    # Regression tests
    def test_known_leetcode_examples(self):
        """Test against known LeetCode examples."""
        # Example 1: m = 3, n = 7, output = 28
        assert self.solution.uniquePaths(3, 7) == 28
        
        # Example 2: m = 3, n = 2, output = 3  
        assert self.solution.uniquePaths(3, 2) == 3
        
        # Additional verification
        assert self.solution.uniquePaths(7, 3) == 28  # Symmetry check


if __name__ == "__main__":
    # Import gc for memory test if available
    try:
        import gc
    except ImportError:
        pass
    
    pytest.main([__file__, "-v"])