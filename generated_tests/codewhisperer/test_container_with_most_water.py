"""
Comprehensive pytest unit tests for container_with_most_water.py

Tests cover:
- All code paths and branches
- Edge cases and boundary conditions
- Performance considerations
- Error handling validation
- Cross-validation between different implementations
"""

import pytest
import time
from leetcode_problems.container_with_most_water import (
    max_area,
    max_area_brute_force,
    max_area_optimized
)


class TestMaxArea:
    """Test cases for the main max_area function."""
    
    def test_example_case_1(self):
        """Test LeetCode example 1."""
        height = [1, 8, 6, 2, 5, 4, 8, 3, 7]
        assert max_area(height) == 49
    
    def test_example_case_2(self):
        """Test LeetCode example 2."""
        height = [1, 1]
        assert max_area(height) == 1
    
    def test_minimum_input_size(self):
        """Test minimum valid input size (2 elements)."""
        height = [2, 3]
        assert max_area(height) == 2  # min(2,3) * 1 = 2
    
    def test_increasing_heights(self):
        """Test with strictly increasing heights."""
        height = [1, 2, 3, 4, 5]
        assert max_area(height) == 6  # min(1,5) * 4 = 4, but min(2,4) * 2 = 4, min(1,4) * 3 = 3, best is min(2,5) * 3 = 6
    
    def test_decreasing_heights(self):
        """Test with strictly decreasing heights."""
        height = [5, 4, 3, 2, 1]
        assert max_area(height) == 6  # min(5,1) * 4 = 4, but min(5,2) * 3 = 6
    
    def test_all_same_heights(self):
        """Test with all heights being the same."""
        height = [3, 3, 3, 3, 3]
        assert max_area(height) == 12  # 3 * 4 = 12
    
    def test_two_tall_ends(self):
        """Test with tall heights at both ends."""
        height = [10, 1, 1, 1, 10]
        assert max_area(height) == 40  # min(10,10) * 4 = 40
    
    def test_single_peak_in_middle(self):
        """Test with single peak in the middle."""
        height = [1, 1, 10, 1, 1]
        assert max_area(height) == 4  # Best is between the ends: min(1,1) * 4 = 4
    
    def test_zero_heights(self):
        """Test with zero heights."""
        height = [0, 5, 0, 3, 0]
        assert max_area(height) == 6  # min(5,3) * 2 = 6
    
    def test_all_zeros(self):
        """Test with all zero heights."""
        height = [0, 0, 0, 0]
        assert max_area(height) == 0
    
    def test_large_numbers(self):
        """Test with large height values."""
        height = [10000, 1, 10000]
        assert max_area(height) == 20000  # min(10000,10000) * 2 = 20000


class TestMaxAreaBruteForce:
    """Test cases for brute force implementation."""
    
    def test_brute_force_example_1(self):
        """Test brute force with LeetCode example 1."""
        height = [1, 8, 6, 2, 5, 4, 8, 3, 7]
        assert max_area_brute_force(height) == 49
    
    def test_brute_force_example_2(self):
        """Test brute force with LeetCode example 2."""
        height = [1, 1]
        assert max_area_brute_force(height) == 1
    
    def test_brute_force_small_input(self):
        """Test brute force with small input."""
        height = [2, 1, 3]
        assert max_area_brute_force(height) == 4  # min(2,3) * 2 = 4


class TestMaxAreaOptimized:
    """Test cases for optimized implementation."""
    
    def test_optimized_example_1(self):
        """Test optimized version with LeetCode example 1."""
        height = [1, 8, 6, 2, 5, 4, 8, 3, 7]
        assert max_area_optimized(height) == 49
    
    def test_optimized_example_2(self):
        """Test optimized version with LeetCode example 2."""
        height = [1, 1]
        assert max_area_optimized(height) == 1
    
    def test_optimized_small_input(self):
        """Test optimized version with small input."""
        height = [3, 1, 2, 4]
        result = max_area_optimized(height)
        assert result > 0


class TestCrossValidation:
    """Cross-validate all implementations produce same results."""
    
    @pytest.mark.parametrize("height", [
        [1, 8, 6, 2, 5, 4, 8, 3, 7],
        [1, 1],
        [2, 3],
        [1, 2, 3, 4, 5],
        [5, 4, 3, 2, 1],
        [3, 3, 3, 3],
        [10, 1, 1, 1, 10],
        [0, 5, 0, 3, 0],
        [1, 2, 1],
        [2, 1, 3, 4, 2]
    ])
    def test_all_implementations_agree(self, height):
        """Verify all implementations return same result."""
        result1 = max_area(height)
        result2 = max_area_brute_force(height)
        result3 = max_area_optimized(height)
        
        assert result1 == result2 == result3


class TestBoundaryConditions:
    """Test boundary conditions and constraints."""
    
    def test_minimum_array_length(self):
        """Test minimum array length (n=2)."""
        height = [1, 2]
        assert max_area(height) == 1
        assert max_area_brute_force(height) == 1
        assert max_area_optimized(height) == 1
    
    def test_maximum_height_values(self):
        """Test maximum height values per constraints."""
        height = [10000, 10000]
        expected = 10000  # min(10000,10000) * 1 = 10000
        assert max_area(height) == expected
        assert max_area_brute_force(height) == expected
        assert max_area_optimized(height) == expected
    
    def test_minimum_height_values(self):
        """Test minimum height values (0)."""
        height = [0, 0, 0]
        assert max_area(height) == 0
        assert max_area_brute_force(height) == 0
        assert max_area_optimized(height) == 0
    
    def test_mixed_boundary_values(self):
        """Test mix of minimum and maximum values."""
        height = [0, 10000, 0, 10000, 0]
        expected = 20000  # min(10000,10000) * 2 = 20000 (distance between indices 1 and 3)
        assert max_area(height) == expected


class TestSpecialCases:
    """Test special cases and patterns."""
    
    def test_alternating_pattern(self):
        """Test alternating high-low pattern."""
        height = [1, 10, 1, 10, 1]
        result = max_area(height)
        # Best should be between the two 10s: min(10,10) * 2 = 20
        assert result == 20
    
    def test_pyramid_pattern(self):
        """Test pyramid-like pattern."""
        height = [1, 2, 3, 4, 3, 2, 1]
        result = max_area(height)
        # Should find optimal container
        assert result > 0
    
    def test_valley_pattern(self):
        """Test valley-like pattern."""
        height = [4, 3, 2, 1, 2, 3, 4]
        result = max_area(height)
        # Best should be between the ends: min(4,4) * 6 = 24
        assert result == 24
    
    def test_single_tall_line(self):
        """Test with one very tall line among short ones."""
        height = [1, 1, 100, 1, 1]
        result = max_area(height)
        # Best is between ends: min(1,1) * 4 = 4
        assert result == 4
    
    def test_two_peaks(self):
        """Test with two distinct peaks."""
        height = [1, 5, 1, 1, 1, 8, 1]
        result = max_area(height)
        # Best should be between peaks: min(5,8) * 4 = 20
        assert result == 20


class TestPerformance:
    """Performance tests for different implementations."""
    
    def test_optimized_performance_large_input(self):
        """Test performance of optimized solution with large input."""
        height = list(range(1, 1001))  # 1000 elements
        
        start_time = time.time()
        result = max_area(height)
        end_time = time.time()
        
        assert result > 0
        assert end_time - start_time < 0.1  # Should be very fast
    
    def test_optimized_vs_brute_force_performance(self):
        """Compare performance between optimized and brute force."""
        height = list(range(1, 101))  # 100 elements
        
        # Test optimized version
        start_time = time.time()
        result1 = max_area(height)
        optimized_time = time.time() - start_time
        
        # Test brute force version
        start_time = time.time()
        result2 = max_area_brute_force(height)
        brute_force_time = time.time() - start_time
        
        assert result1 == result2
        # Optimized should be significantly faster
        assert optimized_time < brute_force_time or optimized_time < 0.01
    
    def test_worst_case_performance(self):
        """Test performance in worst-case scenario."""
        # Decreasing heights - worst case for two-pointer approach
        height = list(range(1000, 0, -1))
        
        start_time = time.time()
        result = max_area(height)
        end_time = time.time()
        
        assert result > 0
        assert end_time - start_time < 0.1


class TestAlgorithmCorrectness:
    """Test algorithm correctness and mathematical properties."""
    
    def test_area_calculation_correctness(self):
        """Test that area calculation is mathematically correct."""
        height = [3, 1, 2, 4, 5]
        result = max_area(height)
        
        # Manually verify some areas
        # Between index 0 and 4: min(3,5) * 4 = 12
        # Between index 0 and 3: min(3,4) * 3 = 9
        # Between index 3 and 4: min(4,5) * 1 = 4
        
        assert result >= 12  # Should at least find the 12 area
    
    def test_two_pointer_logic(self):
        """Test that two-pointer logic is sound."""
        height = [2, 1, 3]
        result = max_area(height)
        
        # Should correctly identify that moving from shorter side is optimal
        # Areas: (0,1): min(2,1)*1=1, (0,2): min(2,3)*2=4, (1,2): min(1,3)*1=1
        assert result == 4
    
    def test_optimal_solution_found(self):
        """Test that optimal solution is found."""
        height = [1, 8, 6, 2, 5, 4, 8, 3, 7]
        result = max_area(height)
        
        # Known optimal is 49 (between indices 1 and 8: min(8,7)*7=49)
        assert result == 49
    
    def test_symmetry_property(self):
        """Test that symmetric arrays produce same result."""
        height1 = [1, 2, 3, 4, 5]
        height2 = [5, 4, 3, 2, 1]
        
        result1 = max_area(height1)
        result2 = max_area(height2)
        
        assert result1 == result2


class TestErrorHandling:
    """Test error handling and edge cases."""
    
    def test_empty_array_behavior(self):
        """Test behavior with empty array."""
        try:
            result = max_area([])
            # If no exception, should return 0 or handle gracefully
            assert result == 0
        except (IndexError, ValueError):
            # It's acceptable to raise an error for invalid input
            pass
    
    def test_single_element_array(self):
        """Test behavior with single element array."""
        try:
            result = max_area([5])
            # If no exception, should return 0 (can't form container)
            assert result == 0
        except (IndexError, ValueError):
            # It's acceptable to raise an error for invalid input
            pass
    
    def test_none_input(self):
        """Test behavior with None input."""
        try:
            result = max_area(None)
            # If no exception, should handle gracefully
            assert result == 0
        except (TypeError, AttributeError):
            # It's acceptable to raise an error for invalid input
            pass
    
    def test_non_integer_heights(self):
        """Test behavior with non-integer heights."""
        try:
            result = max_area([1.5, 2.5, 3.5])
            # If no exception, should work with floats
            assert result >= 0
        except (TypeError, ValueError):
            # It's acceptable to raise an error for invalid input
            pass


class TestMathematicalProperties:
    """Test mathematical properties of the container problem."""
    
    def test_area_never_negative(self):
        """Test that area is never negative."""
        test_cases = [
            [1, 2, 3],
            [0, 0, 0],
            [5, 1, 3, 2, 4],
            [10, 1, 1, 1, 10]
        ]
        
        for height in test_cases:
            result = max_area(height)
            assert result >= 0
    
    def test_monotonicity_property(self):
        """Test that adding more lines doesn't decrease maximum area."""
        height_small = [1, 3, 2]
        height_large = [1, 3, 2, 4, 1]
        
        result_small = max_area(height_small)
        result_large = max_area(height_large)
        
        # Adding more lines should not decrease the maximum possible area
        assert result_large >= result_small
    
    def test_scaling_property(self):
        """Test behavior when scaling all heights."""
        height = [1, 2, 3, 2, 1]
        height_scaled = [2, 4, 6, 4, 2]
        
        result = max_area(height)
        result_scaled = max_area(height_scaled)
        
        # Scaling all heights by factor k should scale area by factor k
        assert result_scaled == 2 * result
    
    def test_width_vs_height_tradeoff(self):
        """Test the tradeoff between width and height."""
        # Wide container with short heights
        height1 = [2, 1, 1, 1, 1, 1, 2]
        
        # Narrow container with tall heights
        height2 = [10, 10]
        
        result1 = max_area(height1)  # 2 * 6 = 12
        result2 = max_area(height2)  # 10 * 1 = 10
        
        # Verify calculations are correct
        assert result1 == 12
        assert result2 == 10


if __name__ == "__main__":
    pytest.main([__file__, "-v"])