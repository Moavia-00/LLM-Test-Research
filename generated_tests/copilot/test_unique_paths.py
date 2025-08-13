import pytest
import sys
import os

# Add the current directory to the Python path to import the module
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from leetcode_problems.unique_paths import Solution


class TestUniquePaths:
    """
    Comprehensive test suite for the Unique Paths problem.
    
    The problem asks to find the number of unique paths from top-left to bottom-right
    in an m×n grid, where you can only move right or down.
    """
    
    def setup_method(self):
        """Setup method to create a fresh Solution instance for each test."""
        self.solution = Solution()
    
    # Basic functionality tests
    def test_basic_3x7_grid(self):
        """Test the classic LeetCode example: 3x7 grid."""
        result = self.solution.uniquePaths(3, 7)
        # Expected: C(8,2) = 28
        assert result == 28, f"Expected 28 paths for 3x7 grid but got {result}"
    
    def test_basic_3x2_grid(self):
        """Test another LeetCode example: 3x2 grid."""
        result = self.solution.uniquePaths(3, 2)
        # Expected: C(3,1) = 3
        assert result == 3, f"Expected 3 paths for 3x2 grid but got {result}"
    
    def test_symmetric_3x3_grid(self):
        """Test symmetric 3x3 grid."""
        result = self.solution.uniquePaths(3, 3)
        # Expected: C(4,2) = 6
        assert result == 6, f"Expected 6 paths for 3x3 grid but got {result}"
    
    def test_small_2x2_grid(self):
        """Test smallest meaningful grid: 2x2."""
        result = self.solution.uniquePaths(2, 2)
        # Expected: C(2,1) = 2
        assert result == 2, f"Expected 2 paths for 2x2 grid but got {result}"
    
    def test_4x4_grid(self):
        """Test 4x4 grid."""
        result = self.solution.uniquePaths(4, 4)
        # Expected: C(6,3) = 20
        assert result == 20, f"Expected 20 paths for 4x4 grid but got {result}"
    
    # Edge cases and boundary conditions
    def test_single_cell_1x1(self):
        """Test single cell grid: 1x1."""
        result = self.solution.uniquePaths(1, 1)
        assert result == 1, f"Expected 1 path for 1x1 grid but got {result}"
    
    def test_single_row_1x5(self):
        """Test single row grid: 1x5."""
        result = self.solution.uniquePaths(1, 5)
        # Only one way: right, right, right, right
        assert result == 1, f"Expected 1 path for 1x5 grid but got {result}"
    
    def test_single_column_5x1(self):
        """Test single column grid: 5x1."""
        result = self.solution.uniquePaths(5, 1)
        # Only one way: down, down, down, down
        assert result == 1, f"Expected 1 path for 5x1 grid but got {result}"
    
    def test_single_row_1x10(self):
        """Test longer single row: 1x10."""
        result = self.solution.uniquePaths(1, 10)
        assert result == 1, f"Expected 1 path for 1x10 grid but got {result}"
    
    def test_single_column_10x1(self):
        """Test longer single column: 10x1."""
        result = self.solution.uniquePaths(10, 1)
        assert result == 1, f"Expected 1 path for 10x1 grid but got {result}"
    
    # Rectangular grids (non-square)
    def test_wide_rectangle_2x5(self):
        """Test wide rectangle: 2x5."""
        result = self.solution.uniquePaths(2, 5)
        # Expected: C(5,1) = 5
        assert result == 5, f"Expected 5 paths for 2x5 grid but got {result}"
    
    def test_tall_rectangle_5x2(self):
        """Test tall rectangle: 5x2."""
        result = self.solution.uniquePaths(5, 2)
        # Expected: C(5,1) = 5
        assert result == 5, f"Expected 5 paths for 5x2 grid but got {result}"
    
    def test_wide_rectangle_3x6(self):
        """Test wide rectangle: 3x6."""
        result = self.solution.uniquePaths(3, 6)
        # Expected: C(7,2) = 21
        assert result == 21, f"Expected 21 paths for 3x6 grid but got {result}"
    
    def test_tall_rectangle_6x3(self):
        """Test tall rectangle: 6x3."""
        result = self.solution.uniquePaths(6, 3)
        # Expected: C(7,2) = 21
        assert result == 21, f"Expected 21 paths for 6x3 grid but got {result}"
    
    def test_very_wide_rectangle_2x10(self):
        """Test very wide rectangle: 2x10."""
        result = self.solution.uniquePaths(2, 10)
        # Expected: C(10,1) = 10
        assert result == 10, f"Expected 10 paths for 2x10 grid but got {result}"
    
    def test_very_tall_rectangle_10x2(self):
        """Test very tall rectangle: 10x2."""
        result = self.solution.uniquePaths(10, 2)
        # Expected: C(10,1) = 10
        assert result == 10, f"Expected 10 paths for 10x2 grid but got {result}"
    
    # Mathematical verification tests
    def test_combinatorial_formula_verification_5x5(self):
        """Test 5x5 grid using combinatorial formula verification."""
        result = self.solution.uniquePaths(5, 5)
        # Expected: C(8,4) = 70
        expected = 70
        assert result == expected, f"Expected {expected} paths for 5x5 grid but got {result}"
    
    def test_combinatorial_formula_verification_4x6(self):
        """Test 4x6 grid using combinatorial formula verification."""
        result = self.solution.uniquePaths(4, 6)
        # Expected: C(8,3) = 56
        expected = 56
        assert result == expected, f"Expected {expected} paths for 4x6 grid but got {result}"
    
    def test_pascal_triangle_relationship_3x4(self):
        """Test 3x4 grid - verifies Pascal's triangle relationship."""
        result = self.solution.uniquePaths(3, 4)
        # Expected: C(5,2) = 10
        expected = 10
        assert result == expected, f"Expected {expected} paths for 3x4 grid but got {result}"
    
    # Symmetry tests
    def test_symmetry_property_4x5_vs_5x4(self):
        """Test that uniquePaths(m,n) == uniquePaths(n,m)."""
        result1 = self.solution.uniquePaths(4, 5)
        result2 = self.solution.uniquePaths(5, 4)
        assert result1 == result2, f"Symmetry failed: uniquePaths(4,5)={result1} != uniquePaths(5,4)={result2}"
    
    def test_symmetry_property_3x7_vs_7x3(self):
        """Test symmetry for the classic example."""
        result1 = self.solution.uniquePaths(3, 7)
        result2 = self.solution.uniquePaths(7, 3)
        assert result1 == result2, f"Symmetry failed: uniquePaths(3,7)={result1} != uniquePaths(7,3)={result2}"
    
    def test_symmetry_property_6x8_vs_8x6(self):
        """Test symmetry for larger grids."""
        result1 = self.solution.uniquePaths(6, 8)
        result2 = self.solution.uniquePaths(8, 6)
        assert result1 == result2, f"Symmetry failed: uniquePaths(6,8)={result1} != uniquePaths(8,6)={result2}"
    
    # Performance tests with larger grids
    def test_medium_grid_7x7(self):
        """Test medium-sized grid: 7x7."""
        result = self.solution.uniquePaths(7, 7)
        # Expected: C(12,6) = 924
        expected = 924
        assert result == expected, f"Expected {expected} paths for 7x7 grid but got {result}"
    
    def test_large_grid_10x10(self):
        """Test larger grid for performance: 10x10."""
        result = self.solution.uniquePaths(10, 10)
        # Expected: C(18,9) = 48620
        expected = 48620
        assert result == expected, f"Expected {expected} paths for 10x10 grid but got {result}"
    
    def test_rectangular_large_grid_8x12(self):
        """Test large rectangular grid: 8x12."""
        result = self.solution.uniquePaths(8, 12)
        # Expected: C(18,7) = 31824
        expected = 31824
        assert result == expected, f"Expected {expected} paths for 8x12 grid but got {result}"
    
    def test_performance_stress_15x15(self):
        """Test performance with 15x15 grid."""
        result = self.solution.uniquePaths(15, 15)
        # Expected: C(28,14) = 40116600
        expected = 40116600
        assert result == expected, f"Expected {expected} paths for 15x15 grid but got {result}"
    
    # Type validation and robustness tests
    def test_return_type_is_integer(self):
        """Verify that the function returns an integer."""
        result = self.solution.uniquePaths(3, 3)
        assert isinstance(result, int), f"Expected integer return type but got {type(result)}"
    
    def test_return_value_positive(self):
        """Verify that the function always returns a positive integer."""
        test_cases = [(1, 1), (2, 2), (3, 4), (5, 1), (1, 8)]
        
        for m, n in test_cases:
            result = self.solution.uniquePaths(m, n)
            assert result > 0, f"Expected positive result but got {result} for grid {m}x{n}"
    
    def test_increasing_pattern_with_fixed_width(self):
        """Test that paths increase as height increases with fixed width."""
        width = 3
        prev_result = 0
        
        for height in range(1, 6):
            result = self.solution.uniquePaths(height, width)
            assert result > prev_result, f"Paths should increase: height {height}, result {result}, prev {prev_result}"
            prev_result = result
    
    def test_increasing_pattern_with_fixed_height(self):
        """Test that paths increase as width increases with fixed height."""
        height = 3
        prev_result = 0
        
        for width in range(1, 6):
            result = self.solution.uniquePaths(height, width)
            assert result > prev_result, f"Paths should increase: width {width}, result {result}, prev {prev_result}"
            prev_result = result
    
    # Algorithm correctness tests
    def test_dynamic_programming_consistency_small(self):
        """Test DP consistency for small grids."""
        # For a 3x3 grid, verify manual calculation
        result = self.solution.uniquePaths(3, 3)
        # Manual paths: Right-Right-Down-Down, Right-Down-Right-Down, Right-Down-Down-Right,
        # Down-Right-Right-Down, Down-Right-Down-Right, Down-Down-Right-Right = 6
        assert result == 6, f"DP consistency failed for 3x3: expected 6, got {result}"
    
    def test_base_cases_coverage(self):
        """Test that base cases (first row and column) are handled correctly."""
        # Test various grid sizes to ensure first row/column initialization works
        test_cases = [
            (1, 5, 1), (5, 1, 1), (2, 3, 3), (3, 2, 3),
            (1, 1, 1), (4, 1, 1), (1, 4, 1)
        ]
        
        for m, n, expected in test_cases:
            result = self.solution.uniquePaths(m, n)
            assert result == expected, f"Base case failed for {m}x{n}: expected {expected}, got {result}"
    
    # Boundary value analysis
    def test_minimum_valid_inputs(self):
        """Test minimum valid inputs (1x1 grid)."""
        result = self.solution.uniquePaths(1, 1)
        assert result == 1, f"Minimum input test failed: expected 1, got {result}"
    
    def test_small_grids_exhaustive(self):
        """Test all small grid combinations exhaustively."""
        expected_results = {
            (1, 1): 1, (1, 2): 1, (1, 3): 1, (1, 4): 1,
            (2, 1): 1, (2, 2): 2, (2, 3): 3, (2, 4): 4,
            (3, 1): 1, (3, 2): 3, (3, 3): 6, (3, 4): 10,
            (4, 1): 1, (4, 2): 4, (4, 3): 10, (4, 4): 20
        }
        
        for (m, n), expected in expected_results.items():
            result = self.solution.uniquePaths(m, n)
            assert result == expected, f"Small grid test failed for {m}x{n}: expected {expected}, got {result}"


# Additional test class for mathematical properties
class TestUniquePathsMathematical:
    """
    Test class specifically for mathematical properties and formula verification.
    """
    
    def setup_method(self):
        """Setup method to create a fresh Solution instance for each test."""
        self.solution = Solution()
    
    def test_combinatorial_formula_direct_verification(self):
        """Test that results match the combinatorial formula C(m+n-2, m-1)."""
        import math
        
        test_cases = [
            (2, 3), (3, 2), (4, 5), (5, 4), (3, 7), (7, 3), (6, 6)
        ]
        
        for m, n in test_cases:
            result = self.solution.uniquePaths(m, n)
            # Formula: C(m+n-2, m-1) = (m+n-2)! / ((m-1)! * (n-1)!)
            expected = math.comb(m + n - 2, m - 1)
            assert result == expected, f"Formula verification failed for {m}x{n}: expected {expected}, got {result}"
    
    def test_pascal_triangle_relationship(self):
        """Test relationship to Pascal's triangle."""
        # uniquePaths(m, n) should equal the (m-1)th element in the (m+n-2)th row of Pascal's triangle
        test_cases = [(3, 4), (4, 3), (5, 5), (3, 6)]
        
        for m, n in test_cases:
            result = self.solution.uniquePaths(m, n)
            # This should equal C(m+n-2, m-1)
            import math
            expected = math.comb(m + n - 2, m - 1)
            assert result == expected, f"Pascal's triangle relationship failed for {m}x{n}: expected {expected}, got {result}"
    
    def test_additive_property(self):
        """Test that paths can be decomposed additively."""
        # For a 4x4 grid, paths through (2,2) should equal uniquePaths(2,2) * uniquePaths(3,3)
        # This tests the additive property of dynamic programming
        grid_4x4 = self.solution.uniquePaths(4, 4)
        
        # Paths from (1,1) to (2,2) = uniquePaths(2,2) = 2
        # Paths from (2,2) to (4,4) = uniquePaths(3,3) = 6
        # But this is not a direct multiplication due to different starting points
        # Instead, let's test a simpler additive property
        
        # uniquePaths(m,n) = uniquePaths(m-1,n) + uniquePaths(m,n-1) for m,n > 1
        m, n = 4, 5
        result = self.solution.uniquePaths(m, n)
        left_paths = self.solution.uniquePaths(m - 1, n)
        top_paths = self.solution.uniquePaths(m, n - 1)
        
        assert result == left_paths + top_paths, f"Additive property failed: {result} != {left_paths} + {top_paths}"
    
    def test_monotonic_increase_property(self):
        """Test that increasing grid size always increases path count."""
        base_cases = [(2, 2), (3, 3), (4, 4), (2, 5), (5, 2)]
        
        for base_m, base_n in base_cases:
            base_result = self.solution.uniquePaths(base_m, base_n)
            
            # Increasing height should increase paths
            increased_height = self.solution.uniquePaths(base_m + 1, base_n)
            assert increased_height > base_result, f"Increasing height failed: {increased_height} <= {base_result}"
            
            # Increasing width should increase paths
            increased_width = self.solution.uniquePaths(base_m, base_n + 1)
            assert increased_width > base_result, f"Increasing width failed: {increased_width} <= {base_result}"


if __name__ == "__main__":
    # Run the tests
    pytest.main([__file__, "-v", "--tb=short"])
