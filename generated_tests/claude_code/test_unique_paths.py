import pytest
import time
import math
from leetcode_problems.unique_paths import Solution


class TestUniquePathsBasicFunctionality:
    """Test basic functionality of uniquePaths method."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_classic_3x3_grid(self):
        m, n = 3, 3
        result = self.solution.uniquePaths(m, n)
        assert result == 6  # Classic 3x3 grid has 6 unique paths
    
    def test_classic_3x7_grid(self):
        # Example from LeetCode problem
        m, n = 3, 7
        result = self.solution.uniquePaths(m, n)
        assert result == 28  # Known result for 3x7 grid
    
    def test_2x2_grid(self):
        m, n = 2, 2
        result = self.solution.uniquePaths(m, n)
        assert result == 2  # Only 2 paths: right-down or down-right
    
    def test_2x3_grid(self):
        m, n = 2, 3
        result = self.solution.uniquePaths(m, n)
        assert result == 3  # 2x3 grid has 3 unique paths
    
    def test_3x2_grid(self):
        m, n = 3, 2
        result = self.solution.uniquePaths(m, n)
        assert result == 3  # 3x2 grid has 3 unique paths (symmetric to 2x3)
    
    def test_4x4_grid(self):
        m, n = 4, 4
        result = self.solution.uniquePaths(m, n)
        assert result == 20  # 4x4 grid has 20 unique paths
    
    def test_5x5_grid(self):
        m, n = 5, 5
        result = self.solution.uniquePaths(m, n)
        assert result == 70  # 5x5 grid has 70 unique paths


class TestUniquePathsEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_1x1_grid(self):
        m, n = 1, 1
        result = self.solution.uniquePaths(m, n)
        assert result == 1  # Only one "path" (staying in place)
    
    def test_1x2_grid(self):
        m, n = 1, 2
        result = self.solution.uniquePaths(m, n)
        assert result == 1  # Only one path: right
    
    def test_2x1_grid(self):
        m, n = 2, 1
        result = self.solution.uniquePaths(m, n)
        assert result == 1  # Only one path: down
    
    def test_1x10_grid(self):
        m, n = 1, 10
        result = self.solution.uniquePaths(m, n)
        assert result == 1  # Only one path: right-right-...-right
    
    def test_10x1_grid(self):
        m, n = 10, 1
        result = self.solution.uniquePaths(m, n)
        assert result == 1  # Only one path: down-down-...-down
    
    def test_1x100_grid(self):
        m, n = 1, 100
        result = self.solution.uniquePaths(m, n)
        assert result == 1  # Only one path regardless of length
    
    def test_100x1_grid(self):
        m, n = 100, 1
        result = self.solution.uniquePaths(m, n)
        assert result == 1  # Only one path regardless of height


class TestUniquePathsBoundaryConditions:
    """Test boundary conditions with various grid sizes."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_large_square_grid(self):
        m, n = 10, 10
        result = self.solution.uniquePaths(m, n)
        # 10x10 grid should have C(18, 9) = 48620 paths
        expected = math.comb(18, 9)
        assert result == expected
    
    def test_very_large_square_grid(self):
        m, n = 15, 15
        result = self.solution.uniquePaths(m, n)
        # 15x15 grid should have C(28, 14) paths
        expected = math.comb(28, 14)
        assert result == expected
    
    def test_rectangular_grid_wide(self):
        m, n = 3, 20
        result = self.solution.uniquePaths(m, n)
        # 3x20 grid should have C(21, 2) = 210 paths
        expected = math.comb(21, 2)
        assert result == expected
    
    def test_rectangular_grid_tall(self):
        m, n = 20, 3
        result = self.solution.uniquePaths(m, n)
        # 20x3 grid should have C(21, 2) = 210 paths (symmetric)
        expected = math.comb(21, 2)
        assert result == expected
    
    def test_maximum_reasonable_size(self):
        # Test with reasonably large grid (constraint-wise)
        m, n = 23, 12
        result = self.solution.uniquePaths(m, n)
        # Should have C(33, 11) paths
        expected = math.comb(33, 11)
        assert result == expected


class TestUniquePathsDynamicProgrammingLogic:
    """Test the dynamic programming implementation logic."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_first_row_initialization(self):
        # Test that first row is correctly initialized to all 1s
        m, n = 3, 5
        result = self.solution.uniquePaths(m, n)
        assert result == 15  # Expected result for 3x5 grid
    
    def test_first_column_initialization(self):
        # Test that first column is correctly initialized to all 1s
        m, n = 5, 3
        result = self.solution.uniquePaths(m, n)
        assert result == 15  # Expected result for 5x3 grid (symmetric)
    
    def test_dp_calculation_correctness(self):
        # Test the main DP loop calculation
        m, n = 4, 3
        result = self.solution.uniquePaths(m, n)
        assert result == 10  # C(5, 2) = 10
    
    def test_symmetry_property(self):
        # Test that uniquePaths(m, n) == uniquePaths(n, m)
        test_cases = [(2, 3), (3, 4), (5, 7), (8, 3)]
        for m, n in test_cases:
            result1 = self.solution.uniquePaths(m, n)
            result2 = self.solution.uniquePaths(n, m)
            assert result1 == result2, f"Symmetry failed for ({m}, {n})"
    
    def test_additive_property(self):
        # Test that dp[i][j] = dp[i-1][j] + dp[i][j-1]
        # We can't directly access the DP table, but we can verify results
        m, n = 4, 4
        result = self.solution.uniquePaths(m, n)
        assert result == 20  # Known correct result


class TestUniquePathsMathematicalCorrectness:
    """Test mathematical correctness using combinatorial formula."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_combinatorial_formula_small_grids(self):
        # Test against combinatorial formula C(m+n-2, m-1)
        test_cases = [
            (2, 2, 2),    # C(2, 1) = 2
            (3, 3, 6),    # C(4, 2) = 6
            (4, 3, 10),   # C(5, 2) = 10
            (3, 4, 10),   # C(5, 2) = 10
            (5, 4, 35),   # C(7, 3) = 35
        ]
        
        for m, n, expected in test_cases:
            result = self.solution.uniquePaths(m, n)
            combinatorial_result = math.comb(m + n - 2, m - 1)
            assert result == expected
            assert result == combinatorial_result
    
    def test_combinatorial_formula_medium_grids(self):
        # Test with medium-sized grids
        test_cases = [
            (6, 6),   # C(10, 5) = 252
            (7, 5),   # C(10, 4) = 210
            (8, 4),   # C(10, 3) = 120
            (9, 3),   # C(10, 2) = 45
        ]
        
        for m, n in test_cases:
            result = self.solution.uniquePaths(m, n)
            expected = math.comb(m + n - 2, m - 1)
            assert result == expected
    
    def test_combinatorial_formula_large_grids(self):
        # Test with larger grids
        test_cases = [
            (10, 8),  # C(16, 7)
            (12, 6),  # C(16, 5)
            (15, 4),  # C(17, 3)
        ]
        
        for m, n in test_cases:
            result = self.solution.uniquePaths(m, n)
            expected = math.comb(m + n - 2, m - 1)
            assert result == expected
    
    def test_pascal_triangle_relationship(self):
        # Test relationship with Pascal's triangle
        # uniquePaths(m, n) should equal the (m-1)th element in the (m+n-2)th row
        m, n = 5, 4
        result = self.solution.uniquePaths(m, n)
        # This is C(7, 3) = 35
        assert result == 35
        assert result == math.comb(7, 3)


class TestUniquePathsErrorHandlingAndValidation:
    """Test error handling and input validation."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_zero_rows(self):
        # Test with zero rows
        with pytest.raises((ValueError, IndexError)):
            self.solution.uniquePaths(0, 5)
    
    def test_zero_columns(self):
        # Test with zero columns
        with pytest.raises((ValueError, IndexError)):
            self.solution.uniquePaths(5, 0)
    
    def test_both_zero(self):
        # Test with both dimensions zero
        with pytest.raises((ValueError, IndexError)):
            self.solution.uniquePaths(0, 0)
    
    def test_negative_rows(self):
        # Test with negative rows
        with pytest.raises((ValueError, IndexError)):
            self.solution.uniquePaths(-1, 5)
    
    def test_negative_columns(self):
        # Test with negative columns
        with pytest.raises((ValueError, IndexError)):
            self.solution.uniquePaths(5, -1)
    
    def test_both_negative(self):
        # Test with both dimensions negative
        with pytest.raises((ValueError, IndexError)):
            self.solution.uniquePaths(-3, -4)
    
    def test_float_inputs(self):
        # Test with float inputs - should work or raise appropriate error
        try:
            result = self.solution.uniquePaths(3.0, 4.0)
            # If it works, should give correct result
            assert result == 10
        except (TypeError, ValueError):
            # Acceptable to raise error for non-integer inputs
            pass
    
    def test_string_inputs(self):
        # Test with string inputs
        with pytest.raises((TypeError, ValueError)):
            self.solution.uniquePaths("3", "4")
    
    def test_none_inputs(self):
        # Test with None inputs
        with pytest.raises((TypeError, ValueError)):
            self.solution.uniquePaths(None, 4)
        with pytest.raises((TypeError, ValueError)):
            self.solution.uniquePaths(3, None)


class TestUniquePathsPerformanceAndScalability:
    """Test performance characteristics and scalability."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_small_grid_performance(self):
        # Test performance with small grids
        m, n = 5, 5
        start_time = time.time()
        result = self.solution.uniquePaths(m, n)
        end_time = time.time()
        
        assert result == 70
        assert end_time - start_time < 0.1  # Should be very fast
    
    def test_medium_grid_performance(self):
        # Test performance with medium grids
        m, n = 15, 15
        start_time = time.time()
        result = self.solution.uniquePaths(m, n)
        end_time = time.time()
        
        assert isinstance(result, int)
        assert result > 0
        assert end_time - start_time < 1.0  # Should complete quickly
    
    def test_large_grid_performance(self):
        # Test performance with larger grids
        m, n = 25, 25
        start_time = time.time()
        result = self.solution.uniquePaths(m, n)
        end_time = time.time()
        
        assert isinstance(result, int)
        assert result > 0
        assert end_time - start_time < 2.0  # Should still be reasonable
    
    def test_rectangular_grid_performance(self):
        # Test performance with very rectangular grids
        m, n = 50, 5
        start_time = time.time()
        result = self.solution.uniquePaths(m, n)
        end_time = time.time()
        
        assert isinstance(result, int)
        assert result > 0
        assert end_time - start_time < 1.0
    
    def test_memory_usage_large_dp_table(self):
        # Test that large DP tables don't cause memory issues
        m, n = 30, 30
        result = self.solution.uniquePaths(m, n)
        assert isinstance(result, int)
        assert result > 0
    
    def test_time_complexity_analysis(self):
        # Test that time complexity appears to be O(m*n)
        small_time = 0
        large_time = 0
        
        # Small grid
        start_time = time.time()
        self.solution.uniquePaths(10, 10)
        small_time = time.time() - start_time
        
        # Large grid (4x the area)
        start_time = time.time()
        self.solution.uniquePaths(20, 20)
        large_time = time.time() - start_time
        
        # Large grid should take roughly 4x longer (allowing for variance)
        # But both should be fast enough that this might not be measurable
        assert large_time < 1.0  # Should still be fast


class TestUniquePathsSpecialProperties:
    """Test special mathematical properties and patterns."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_fibonacci_relationship(self):
        # For 2xN grids, the result follows pattern: 1, 2, 3, 5, 8, 13, ...
        # This is actually C(n, 1) = n for 2xN grids
        test_cases = [
            (2, 1, 1),  # uniquePaths(2, 1) = 1
            (2, 2, 2),  # uniquePaths(2, 2) = 2  
            (2, 3, 3),  # uniquePaths(2, 3) = 3
            (2, 4, 4),  # uniquePaths(2, 4) = 4
            (2, 5, 5),  # uniquePaths(2, 5) = 5
        ]
        
        for m, n, expected in test_cases:
            result = self.solution.uniquePaths(m, n)
            assert result == expected, f"Failed for uniquePaths({m}, {n})"
    
    def test_central_binomial_coefficient(self):
        # For square grids, test relationship to central binomial coefficients
        test_cases = [
            (2, 2),   # C(2, 1) = 2
            (3, 3),   # C(4, 2) = 6
            (4, 4),   # C(6, 3) = 20
            (5, 5),   # C(8, 4) = 70
        ]
        
        for m, n in test_cases:
            result = self.solution.uniquePaths(m, n)
            expected = math.comb(m + n - 2, m - 1)
            assert result == expected
    
    def test_monotonic_property(self):
        # Test that increasing grid size increases number of paths
        base_result = self.solution.uniquePaths(3, 3)
        
        # Increasing m should increase paths
        larger_m_result = self.solution.uniquePaths(4, 3)
        assert larger_m_result > base_result
        
        # Increasing n should increase paths
        larger_n_result = self.solution.uniquePaths(3, 4)
        assert larger_n_result > base_result
        
        # Increasing both should increase paths even more
        larger_both_result = self.solution.uniquePaths(4, 4)
        assert larger_both_result > larger_m_result
        assert larger_both_result > larger_n_result
    
    def test_additive_property_verification(self):
        # Verify that paths to (m,n) = paths to (m-1,n) + paths to (m,n-1)
        # This is the fundamental recurrence relation
        m, n = 4, 5
        total_paths = self.solution.uniquePaths(m, n)
        
        # Paths coming from above
        from_above = self.solution.uniquePaths(m - 1, n)
        # Paths coming from left
        from_left = self.solution.uniquePaths(m, n - 1)
        
        assert total_paths == from_above + from_left


class TestUniquePathsRegressionCases:
    """Test cases that might reveal specific bugs or regressions."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_off_by_one_errors(self):
        # Test cases that might trigger off-by-one errors
        test_cases = [
            (1, 1, 1),
            (1, 2, 1),
            (2, 1, 1),
            (2, 2, 2),
            (2, 3, 3),
            (3, 2, 3),
        ]
        
        for m, n, expected in test_cases:
            result = self.solution.uniquePaths(m, n)
            assert result == expected, f"Failed for uniquePaths({m}, {n})"
    
    def test_dp_table_boundaries(self):
        # Test that DP table boundaries are handled correctly
        result = self.solution.uniquePaths(3, 3)
        assert result == 6
    
    def test_integer_overflow_resistance(self):
        # Test with sizes that might cause integer overflow
        # In Python, integers can be arbitrarily large, so this mainly tests algorithm stability
        m, n = 20, 20
        result = self.solution.uniquePaths(m, n)
        expected = math.comb(38, 19)
        assert result == expected
    
    def test_algorithm_consistency(self):
        # Test that multiple calls return consistent results
        m, n = 5, 7
        result1 = self.solution.uniquePaths(m, n)
        result2 = self.solution.uniquePaths(m, n)
        result3 = self.solution.uniquePaths(m, n)
        
        assert result1 == result2 == result3
        assert result1 == 210  # C(10, 4) = 210


class TestUniquePathsReturnValueValidation:
    """Test that return values have correct format and properties."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_return_type_is_integer(self):
        m, n = 3, 4
        result = self.solution.uniquePaths(m, n)
        assert isinstance(result, int)
    
    def test_return_value_positive(self):
        test_cases = [(1, 1), (2, 3), (5, 5), (10, 2)]
        for m, n in test_cases:
            result = self.solution.uniquePaths(m, n)
            assert result > 0, f"Result should be positive for ({m}, {n})"
    
    def test_return_value_reasonable_bounds(self):
        # Test that results are within reasonable bounds
        m, n = 3, 3
        result = self.solution.uniquePaths(m, n)
        # For 3x3 grid, result should be greater than min path (1) 
        # and less than total cells (9)
        assert 1 <= result <= 100  # Reasonable upper bound
    
    def test_minimum_result_cases(self):
        # Test cases that should return minimum values
        test_cases = [
            (1, 1, 1),
            (1, 2, 1),
            (2, 1, 1),
            (1, 10, 1),
            (10, 1, 1),
        ]
        
        for m, n, expected in test_cases:
            result = self.solution.uniquePaths(m, n)
            assert result == expected
    
    def test_result_deterministic(self):
        # Test that results are deterministic
        m, n = 4, 6
        results = [self.solution.uniquePaths(m, n) for _ in range(5)]
        assert all(r == results[0] for r in results)


class TestUniquePathsComplexScenarios:
    """Test complex real-world scenarios and patterns."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_chess_board_scenarios(self):
        # Test with chess board-like dimensions
        result_8x8 = self.solution.uniquePaths(8, 8)
        expected_8x8 = math.comb(14, 7)
        assert result_8x8 == expected_8x8
    
    def test_tic_tac_toe_grid(self):
        # Test with tic-tac-toe grid
        result = self.solution.uniquePaths(3, 3)
        assert result == 6
    
    def test_smartphone_screen_ratio(self):
        # Test with smartphone-like aspect ratios
        # Approximate 16:9 ratio scaled down
        result = self.solution.uniquePaths(9, 16)
        expected = math.comb(23, 8)
        assert result == expected
    
    def test_building_floor_navigation(self):
        # Simulate navigating a building floor
        # 20 rooms wide, 10 rooms deep
        result = self.solution.uniquePaths(10, 20)
        expected = math.comb(28, 9)
        assert result == expected
    
    def test_city_block_navigation(self):
        # Simulate navigating city blocks
        result = self.solution.uniquePaths(12, 8)
        expected = math.comb(18, 7)
        assert result == expected
    
    def test_grid_paper_scenarios(self):
        # Test with common grid paper dimensions
        test_cases = [
            (5, 5),   # Small grid
            (10, 10), # Medium grid
            (8, 12),  # Rectangle
        ]
        
        for m, n in test_cases:
            result = self.solution.uniquePaths(m, n)
            expected = math.comb(m + n - 2, m - 1)
            assert result == expected
    
    def test_extreme_aspect_ratios(self):
        # Test with very wide or very tall grids
        test_cases = [
            (1, 50),  # Very wide
            (50, 1),  # Very tall
            (2, 25),  # Wide rectangle
            (25, 2),  # Tall rectangle
        ]
        
        for m, n in test_cases:
            result = self.solution.uniquePaths(m, n)
            expected = math.comb(m + n - 2, m - 1)
            assert result == expected