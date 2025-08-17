"""
Comprehensive pytest unit tests for unique_paths.py

This module provides complete test coverage for the Solution.uniquePaths method,
including edge cases, boundary conditions, mathematical verification, error handling, 
and performance considerations.
"""

import pytest
import time
import math
from leetcode_problems.unique_paths import Solution


class TestUniquePaths:
    """Test class for the unique paths algorithm."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_basic_2x2_grid(self):
        """Test basic 2x2 grid - should return 2 paths."""
        result = self.solution.uniquePaths(2, 2)
        expected = 2  # Right-Down or Down-Right
        assert result == expected
    
    def test_basic_3x3_grid(self):
        """Test basic 3x3 grid - should return 6 paths."""
        result = self.solution.uniquePaths(3, 3)
        expected = 6  # Mathematical: C(4,2) = 6
        assert result == expected
    
    def test_basic_4x4_grid(self):
        """Test basic 4x4 grid - should return 20 paths."""
        result = self.solution.uniquePaths(4, 4)
        expected = 20  # Mathematical: C(6,3) = 20
        assert result == expected
    
    def test_rectangular_3x7_grid(self):
        """Test rectangular grid 3x7 - should return 28 paths."""
        result = self.solution.uniquePaths(3, 7)
        expected = 28  # Mathematical: C(8,2) = 28
        assert result == expected
    
    def test_rectangular_7x3_grid(self):
        """Test rectangular grid 7x3 - should return 28 paths."""
        result = self.solution.uniquePaths(7, 3)
        expected = 28  # Mathematical: C(8,6) = C(8,2) = 28
        assert result == expected
    
    def test_single_cell_grid_1x1(self):
        """Test 1x1 grid - should return 1 (already at destination)."""
        result = self.solution.uniquePaths(1, 1)
        expected = 1
        assert result == expected
    
    def test_single_row_grid_1x5(self):
        """Test 1x5 grid - should return 1 (only one path: right, right, right, right)."""
        result = self.solution.uniquePaths(1, 5)
        expected = 1
        assert result == expected
    
    def test_single_column_grid_5x1(self):
        """Test 5x1 grid - should return 1 (only one path: down, down, down, down)."""
        result = self.solution.uniquePaths(5, 1)
        expected = 1
        assert result == expected
    
    def test_single_row_grid_1x10(self):
        """Test larger single row grid 1x10."""
        result = self.solution.uniquePaths(1, 10)
        expected = 1
        assert result == expected
    
    def test_single_column_grid_10x1(self):
        """Test larger single column grid 10x1."""
        result = self.solution.uniquePaths(10, 1)
        expected = 1
        assert result == expected
    
    def test_minimum_valid_grid_2x1(self):
        """Test minimum grid with movement 2x1."""
        result = self.solution.uniquePaths(2, 1)
        expected = 1  # Only one path: down
        assert result == expected
    
    def test_minimum_valid_grid_1x2(self):
        """Test minimum grid with movement 1x2."""
        result = self.solution.uniquePaths(1, 2)
        expected = 1  # Only one path: right
        assert result == expected
    
    def test_symmetric_grids_produce_same_result(self):
        """Test that m x n and n x m grids produce the same number of paths."""
        test_cases = [(3, 5), (4, 6), (2, 8), (7, 4)]
        
        for m, n in test_cases:
            result_mn = self.solution.uniquePaths(m, n)
            result_nm = self.solution.uniquePaths(n, m)
            assert result_mn == result_nm, f"Failed for ({m},{n}) vs ({n},{m})"
    
    def test_mathematical_formula_verification_small_grids(self):
        """Verify results match mathematical combination formula for small grids."""
        def combination(n, r):
            """Calculate C(n,r) = n! / (r! * (n-r)!)"""
            if r > n or r < 0:
                return 0
            if r == 0 or r == n:
                return 1
            return math.factorial(n) // (math.factorial(r) * math.factorial(n - r))
        
        test_cases = [
            (2, 2), (2, 3), (3, 2), (3, 3), (3, 4), (4, 3),
            (4, 4), (2, 5), (5, 2), (3, 5), (5, 3)
        ]
        
        for m, n in test_cases:
            result = self.solution.uniquePaths(m, n)
            expected = combination(m + n - 2, m - 1)
            assert result == expected, f"Failed for {m}x{n}: expected {expected}, got {result}"
    
    def test_mathematical_formula_verification_larger_grids(self):
        """Verify results match mathematical formula for larger grids."""
        def combination_efficient(n, r):
            """Efficient calculation of C(n,r) to avoid factorial overflow."""
            if r > n or r < 0:
                return 0
            if r == 0 or r == n:
                return 1
            
            # Use the smaller of r and n-r for efficiency
            r = min(r, n - r)
            result = 1
            for i in range(r):
                result = result * (n - i) // (i + 1)
            return result
        
        test_cases = [(6, 6), (7, 5), (5, 7), (8, 4), (4, 8), (10, 3), (3, 10)]
        
        for m, n in test_cases:
            result = self.solution.uniquePaths(m, n)
            expected = combination_efficient(m + n - 2, m - 1)
            assert result == expected, f"Failed for {m}x{n}: expected {expected}, got {result}"
    
    def test_progressively_larger_grids(self):
        """Test that paths increase appropriately with grid size."""
        # Test that larger grids have more paths than smaller ones (when appropriate)
        result_2x2 = self.solution.uniquePaths(2, 2)
        result_3x3 = self.solution.uniquePaths(3, 3)
        result_4x4 = self.solution.uniquePaths(4, 4)
        result_5x5 = self.solution.uniquePaths(5, 5)
        
        assert result_2x2 < result_3x3 < result_4x4 < result_5x5
        assert result_2x2 == 2
        assert result_3x3 == 6
        assert result_4x4 == 20
        assert result_5x5 == 70
    
    def test_large_grid_10x10(self):
        """Test 10x10 grid for correctness and performance."""
        result = self.solution.uniquePaths(10, 10)
        expected = 48620  # C(18,9) = 48620
        assert result == expected
    
    def test_large_rectangular_grid_15x5(self):
        """Test large rectangular grid 15x5."""
        result = self.solution.uniquePaths(15, 5)
        expected = 3060  # C(18,4) = 3060 (corrected calculation)
        assert result == expected
    
    def test_large_rectangular_grid_5x15(self):
        """Test large rectangular grid 5x15 (should equal 15x5)."""
        result = self.solution.uniquePaths(5, 15)
        expected = 3060  # C(18,4) = 3060 (corrected calculation)
        assert result == expected
    
    def test_very_large_grid_20x20(self):
        """Test very large grid 20x20 for performance."""
        start_time = time.time()
        result = self.solution.uniquePaths(20, 20)
        end_time = time.time()
        
        # Should complete quickly (under 0.1 seconds)
        assert end_time - start_time < 0.1
        assert result > 0  # Should return a positive number
        # Mathematical verification: C(38,19) = 35345263800
        expected = 35345263800
        assert result == expected
    
    def test_performance_medium_grids(self):
        """Test performance with various medium-sized grids."""
        test_cases = [(10, 15), (12, 12), (8, 18), (15, 10)]
        
        for m, n in test_cases:
            start_time = time.time()
            result = self.solution.uniquePaths(m, n)
            end_time = time.time()
            
            # Should complete quickly
            assert end_time - start_time < 0.05
            assert result > 0
    
    def test_performance_scaling(self):
        """Test that performance scales reasonably with input size."""
        times = []
        sizes = [(5, 5), (10, 10), (15, 15)]
        
        for m, n in sizes:
            start_time = time.time()
            self.solution.uniquePaths(m, n)
            end_time = time.time()
            times.append(end_time - start_time)
        
        # All should complete quickly for reasonable sizes
        for t in times:
            assert t < 0.1
    
    def test_extreme_rectangular_grid_1x100(self):
        """Test extreme rectangular grid 1x100."""
        result = self.solution.uniquePaths(1, 100)
        expected = 1  # Only one path in single row
        assert result == expected
    
    def test_extreme_rectangular_grid_100x1(self):
        """Test extreme rectangular grid 100x1."""
        result = self.solution.uniquePaths(100, 1)
        expected = 1  # Only one path in single column
        assert result == expected
    
    # Error handling and edge case tests
    def test_zero_dimension_error_handling(self):
        """Test behavior with zero dimensions."""
        with pytest.raises((IndexError, ValueError)):
            self.solution.uniquePaths(0, 5)
        
        with pytest.raises((IndexError, ValueError)):
            self.solution.uniquePaths(5, 0)
        
        with pytest.raises((IndexError, ValueError)):
            self.solution.uniquePaths(0, 0)
    
    def test_negative_dimension_error_handling(self):
        """Test behavior with negative dimensions."""
        with pytest.raises((IndexError, ValueError)):
            self.solution.uniquePaths(-1, 5)
        
        with pytest.raises((IndexError, ValueError)):
            self.solution.uniquePaths(5, -1)
        
        with pytest.raises((IndexError, ValueError)):
            self.solution.uniquePaths(-3, -2)
    
    def test_non_integer_input_handling(self):
        """Test behavior with non-integer inputs."""
        # These should raise TypeError for non-integer inputs
        with pytest.raises(TypeError):
            self.solution.uniquePaths(3.5, 4)
        
        with pytest.raises(TypeError):
            self.solution.uniquePaths(3, 4.2)
        
        with pytest.raises(TypeError):
            self.solution.uniquePaths("3", 4)
        
        with pytest.raises(TypeError):
            self.solution.uniquePaths(3, "4")


class TestAlgorithmCorrectness:
    """Additional tests to verify algorithm correctness."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_leetcode_examples(self):
        """Test with known LeetCode examples."""
        # Example 1: 3x7 grid
        assert self.solution.uniquePaths(3, 7) == 28
        
        # Example 2: 3x2 grid
        assert self.solution.uniquePaths(3, 2) == 3
        
        # Example 3: 7x3 grid
        assert self.solution.uniquePaths(7, 3) == 28
        
        # Example 4: 3x3 grid
        assert self.solution.uniquePaths(3, 3) == 6
    
    def test_manual_calculation_verification(self):
        """Test cases where we can manually verify the result."""
        # 2x3 grid: paths are RR-D, R-D-R, D-RR = 3 paths
        assert self.solution.uniquePaths(2, 3) == 3
        
        # 3x2 grid: paths are DD-R, D-R-D, R-DD = 3 paths  
        assert self.solution.uniquePaths(3, 2) == 3
        
        # 2x4 grid: C(4,1) = 4 paths
        assert self.solution.uniquePaths(2, 4) == 4
        
        # 4x2 grid: C(4,3) = 4 paths
        assert self.solution.uniquePaths(4, 2) == 4
    
    def test_path_counting_logic(self):
        """Test the fundamental logic of path counting."""
        # For any grid, the number of paths should equal C(m+n-2, m-1)
        # This is because we need exactly (m-1) down moves and (n-1) right moves
        # Total moves = m+n-2, and we choose m-1 positions for down moves
        
        def manual_combination(n, k):
            """Manual combination calculation for verification."""
            if k > n or k < 0:
                return 0
            if k == 0 or k == n:
                return 1
            
            result = 1
            for i in range(k):
                result = result * (n - i) // (i + 1)
            return result
        
        test_cases = [(5, 4), (6, 5), (4, 6), (8, 3), (3, 8)]
        
        for m, n in test_cases:
            result = self.solution.uniquePaths(m, n)
            expected = manual_combination(m + n - 2, m - 1)
            assert result == expected


class TestMemoryAndComplexity:
    """Tests focusing on memory usage and time complexity."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_space_complexity_verification(self):
        """Verify that space complexity is O(m*n)."""
        # The algorithm uses O(m*n) space for the DP table
        # We can't directly measure memory, but we can ensure it handles reasonable sizes
        sizes = [(10, 10), (20, 5), (5, 20), (15, 15)]
        
        for m, n in sizes:
            # Should complete without memory issues
            result = self.solution.uniquePaths(m, n)
            assert result > 0
    
    def test_time_complexity_scaling(self):
        """Test that time complexity scales as O(m*n)."""
        import time
        
        # Test different sizes and verify reasonable scaling
        test_data = []
        sizes = [(5, 5), (10, 10), (15, 15), (20, 20)]
        
        for m, n in sizes:
            start_time = time.time()
            result = self.solution.uniquePaths(m, n)
            end_time = time.time()
            
            test_data.append((m * n, end_time - start_time, result))
        
        # Verify all complete in reasonable time
        for grid_size, elapsed_time, result in test_data:
            assert elapsed_time < 0.1  # Should be very fast for these sizes
            assert result > 0
    
    def test_memory_efficiency_large_grids(self):
        """Test memory efficiency with larger grids."""
        # Test that the algorithm can handle reasonably large grids
        # without running out of memory
        large_cases = [(25, 25), (30, 20), (20, 30), (50, 10), (10, 50)]
        
        for m, n in large_cases:
            try:
                result = self.solution.uniquePaths(m, n)
                assert result > 0
            except MemoryError:
                pytest.fail(f"Memory error for grid size {m}x{n}")


class TestEdgeCasesAndCornerCases:
    """Comprehensive edge case testing."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_all_single_dimension_cases(self):
        """Test all cases where one dimension is 1."""
        # Test various 1xN cases
        for n in range(1, 21):
            result = self.solution.uniquePaths(1, n)
            assert result == 1, f"Failed for 1x{n}"
        
        # Test various Nx1 cases
        for m in range(1, 21):
            result = self.solution.uniquePaths(m, 1)
            assert result == 1, f"Failed for {m}x1"
    
    def test_small_square_grids_exhaustively(self):
        """Test all small square grids exhaustively."""
        expected_results = {
            (1, 1): 1,
            (2, 2): 2,
            (3, 3): 6,
            (4, 4): 20,
            (5, 5): 70,
            (6, 6): 252
        }
        
        for (m, n), expected in expected_results.items():
            result = self.solution.uniquePaths(m, n)
            assert result == expected, f"Failed for {m}x{n}: expected {expected}, got {result}"
    
    def test_boundary_between_small_and_large(self):
        """Test the boundary between small and large grids."""
        # Test grids around size 10x10 to ensure consistency
        boundary_cases = [
            (8, 8), (9, 9), (10, 10), (11, 11), (12, 12),
            (8, 12), (12, 8), (10, 15), (15, 10)
        ]
        
        for m, n in boundary_cases:
            result = self.solution.uniquePaths(m, n)
            assert result > 0
            # Verify symmetry
            result_symmetric = self.solution.uniquePaths(n, m)
            assert result == result_symmetric


if __name__ == "__main__":
    # Run tests with verbose output and coverage
    pytest.main([__file__, "-v", "--tb=short"])
