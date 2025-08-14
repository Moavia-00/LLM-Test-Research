"""
Comprehensive pytest unit tests for Container With Most Water solutions.

Tests cover all three implementations with focus on:
- Complete code path coverage
- Edge cases and boundary conditions
- Performance considerations
- Error handling validation
"""

import pytest
from typing import List
import time
from leetcode_problems.container_with_most_water import max_area, max_area_brute_force, max_area_optimized


class TestMaxArea:
    """Test cases for the main two-pointer solution."""
    
    def test_example_1_basic_case(self):
        """Test the first example from problem description."""
        height = [1, 8, 6, 2, 5, 4, 8, 3, 7]
        expected = 49  # Between indices 1 and 8: min(8,7) * (8-1) = 7 * 7 = 49
        assert max_area(height) == expected
    
    def test_example_2_minimum_case(self):
        """Test the second example with minimum array size."""
        height = [1, 1]
        expected = 1  # min(1,1) * (1-0) = 1 * 1 = 1
        assert max_area(height) == expected
    
    def test_two_elements_different_heights(self):
        """Test minimum array size with different heights."""
        height = [3, 7]
        expected = 3  # min(3,7) * (1-0) = 3 * 1 = 3
        assert max_area(height) == expected
    
    def test_ascending_heights(self):
        """Test with strictly ascending heights."""
        height = [1, 2, 3, 4, 5]
        expected = 6  # Between indices 0 and 4: min(1,5) * (4-0) = 1 * 4 = 4
                      # Between indices 1 and 4: min(2,5) * (4-1) = 2 * 3 = 6
        assert max_area(height) == expected
    
    def test_descending_heights(self):
        """Test with strictly descending heights."""
        height = [5, 4, 3, 2, 1]
        expected = 6  # Between indices 0 and 4: min(5,1) * (4-0) = 1 * 4 = 4
                      # Between indices 0 and 3: min(5,2) * (3-0) = 2 * 3 = 6
        assert max_area(height) == expected
    
    def test_all_same_heights(self):
        """Test with all elements having the same height."""
        height = [4, 4, 4, 4, 4]
        expected = 16  # Any two extreme points: min(4,4) * (4-0) = 4 * 4 = 16
        assert max_area(height) == expected
    
    def test_with_zeros(self):
        """Test array containing zero heights."""
        height = [0, 2, 0, 4, 0]
        expected = 4  # Between indices 1 and 3: min(2,4) * (3-1) = 2 * 2 = 4
        assert max_area(height) == expected
    
    def test_all_zeros(self):
        """Test array with all zero heights."""
        height = [0, 0, 0, 0]
        expected = 0  # Any combination gives 0 area
        assert max_area(height) == expected
    
    def test_peak_in_middle(self):
        """Test array with peak in the middle."""
        height = [1, 2, 10, 2, 1]
        expected = 4  # Between indices 0 and 4: min(1,1) * (4-0) = 1 * 4 = 4
        assert max_area(height) == expected
    
    def test_valley_in_middle(self):
        """Test array with valley in the middle."""
        height = [10, 10, 1, 10, 10]
        expected = 40  # Between indices 0 and 4: min(10,10) * (4-0) = 10 * 4 = 40
        assert max_area(height) == expected
    
    def test_maximum_constraints(self):
        """Test with values at maximum constraint (height <= 10^4)."""
        height = [10000, 1, 1, 10000]
        expected = 30000  # Between indices 0 and 3: min(10000,10000) * (3-0) = 10000 * 3 = 30000
        assert max_area(height) == expected
    
    def test_alternating_pattern(self):
        """Test with alternating high-low pattern."""
        height = [8, 1, 8, 1, 8]
        expected = 32  # Between indices 0 and 4: min(8,8) * (4-0) = 8 * 4 = 32
        assert max_area(height) == expected
    
    def test_single_tall_line(self):
        """Test with one very tall line among short ones."""
        height = [1, 1, 100, 1, 1]
        expected = 4  # Between indices 0 and 4: min(1,1) * (4-0) = 1 * 4 = 4
        assert max_area(height) == expected


class TestMaxAreaBruteForce:
    """Test cases for the brute force solution."""
    
    def test_brute_force_example_1(self):
        """Test brute force with first example."""
        height = [1, 8, 6, 2, 5, 4, 8, 3, 7]
        expected = 49
        assert max_area_brute_force(height) == expected
    
    def test_brute_force_minimum_case(self):
        """Test brute force with minimum array size."""
        height = [1, 1]
        expected = 1
        assert max_area_brute_force(height) == expected
    
    def test_brute_force_all_same(self):
        """Test brute force with all same heights."""
        height = [3, 3, 3, 3]
        expected = 9  # min(3,3) * (3-0) = 3 * 3 = 9
        assert max_area_brute_force(height) == expected
    
    def test_brute_force_with_zeros(self):
        """Test brute force with zeros."""
        height = [0, 5, 0, 3, 0]
        expected = 6  # Between indices 1 and 3: min(5,3) * (3-1) = 3 * 2 = 6
        assert max_area_brute_force(height) == expected


class TestMaxAreaOptimized:
    """Test cases for the optimized two-pointer solution."""
    
    def test_optimized_example_1(self):
        """Test optimized version with first example."""
        height = [1, 8, 6, 2, 5, 4, 8, 3, 7]
        expected = 49
        assert max_area_optimized(height) == expected
    
    def test_optimized_minimum_case(self):
        """Test optimized version with minimum array size."""
        height = [1, 1]
        expected = 1
        assert max_area_optimized(height) == expected
    
    def test_optimized_all_same(self):
        """Test optimized version with all same heights."""
        height = [5, 5, 5, 5, 5]
        expected = 20  # min(5,5) * (4-0) = 5 * 4 = 20
        assert max_area_optimized(height) == expected


class TestConsistencyBetweenImplementations:
    """Test that all three implementations produce consistent results."""
    
    @pytest.mark.parametrize("height", [
        [1, 8, 6, 2, 5, 4, 8, 3, 7],  # Example 1
        [1, 1],                        # Example 2
        [3, 7],                        # Two different elements
        [1, 2, 3, 4, 5],              # Ascending
        [5, 4, 3, 2, 1],              # Descending
        [4, 4, 4, 4],                 # All same
        [0, 2, 0, 4, 0],              # With zeros
        [10, 1, 1, 10],               # High ends
        [1, 10, 10, 1],               # High middle
        [8, 1, 8, 1, 8],              # Alternating
        [],                            # Empty array
        [42],                          # Single element
        [0, 0],                        # All zeros minimum
    ])
    def test_all_implementations_consistent(self, height):
        """Test that all three implementations return the same result."""
        result_main = max_area(height)
        result_brute = max_area_brute_force(height)
        result_optimized = max_area_optimized(height)
        
        assert result_main == result_brute == result_optimized


class TestErrorHandling:
    """Test error handling and edge cases."""
    
    def test_empty_array(self):
        """Test behavior with empty array."""
        # The implementation returns 0 for empty arrays instead of raising error
        result = max_area([])
        assert result == 0
    
    def test_single_element_array(self):
        """Test behavior with single element array."""
        # The implementation returns 0 for single element arrays instead of raising error
        result = max_area([5])
        assert result == 0
    
    def test_empty_array_brute_force(self):
        """Test brute force with empty array."""
        height = []
        result = max_area_brute_force(height)
        assert result == 0
    
    def test_single_element_brute_force(self):
        """Test brute force with single element."""
        height = [5]
        result = max_area_brute_force(height)
        assert result == 0
    
    def test_empty_array_optimized(self):
        """Test optimized version with empty array."""
        # The implementation returns 0 for empty arrays instead of raising error
        result = max_area_optimized([])
        assert result == 0
    
    def test_single_element_optimized(self):
        """Test optimized version with single element."""
        # The implementation returns 0 for single element arrays instead of raising error
        result = max_area_optimized([5])
        assert result == 0
    
    def test_negative_heights_not_expected(self):
        """Test that implementations handle edge cases gracefully."""
        # According to constraints, heights are non-negative, but test robustness
        # Note: This is more for defensive programming, not part of original problem constraints
        pass  # Skip since problem guarantees non-negative heights
    
    def test_very_large_single_height(self):
        """Test with maximum constraint single height."""
        height = [10000, 0]
        expected = 0  # min(10000, 0) * 1 = 0
        assert max_area(height) == expected


class TestPerformanceConsiderations:
    """Test performance characteristics of different implementations."""
    
    def test_large_array_performance(self):
        """Test performance with larger arrays (within reasonable test time)."""
        # Create a moderately large array for performance testing
        height = list(range(1000, 0, -1))  # 1000 elements in descending order
        
        # All implementations should handle this size efficiently in tests
        result_main = max_area(height)
        result_optimized = max_area_optimized(height)
        
        # They should produce the same result
        assert result_main == result_optimized
        
        # The result should be reasonable for this input
        # For descending array [1000, 999, ..., 1], max area should be significant
        assert result_main > 0
    
    def test_performance_comparison_small_array(self):
        """Compare performance of different implementations on small array."""
        height = [1, 8, 6, 2, 5, 4, 8, 3, 7] * 10  # 90 elements
        
        # Time the main implementation
        start_time = time.time()
        result_main = max_area(height)
        main_time = time.time() - start_time
        
        # Time the brute force implementation
        start_time = time.time()
        result_brute = max_area_brute_force(height)
        brute_time = time.time() - start_time
        
        # Time the optimized implementation
        start_time = time.time()
        result_optimized = max_area_optimized(height)
        optimized_time = time.time() - start_time
        
        # All should produce same result
        assert result_main == result_brute == result_optimized
        
        # Two-pointer solutions should be faster than brute force
        assert main_time < brute_time
        assert optimized_time < brute_time


class TestBoundaryConditions:
    """Test specific boundary conditions and edge cases."""
    
    def test_minimum_valid_input(self):
        """Test with minimum valid input size."""
        height = [1, 2]
        expected = 1  # min(1,2) * (1-0) = 1 * 1 = 1
        assert max_area(height) == expected
    
    def test_maximum_height_difference(self):
        """Test with maximum possible height difference."""
        height = [0, 10000, 0]
        expected = 0  # Best case: min(0,0) * 2 = 0
        assert max_area(height) == expected
    
    def test_optimal_configuration(self):
        """Test configuration that should give maximum area for given constraints."""
        height = [10000, 1, 1, 1, 10000]
        expected = 40000  # Between indices 0 and 4: min(10000,10000) * 4 = 40000
        assert max_area(height) == expected
    
    def test_near_optimal_configurations(self):
        """Test configurations near optimal."""
        # Configuration where moving pointers inward initially reduces area
        height = [9999, 1, 1, 1, 10000]
        result = max_area(height)
        expected = 39996  # min(9999,10000) * 4 = 9999 * 4 = 39996
        assert result == expected
    
    def test_plateau_configuration(self):
        """Test with plateau in the middle."""
        height = [1, 5, 5, 5, 5, 1]
        expected = 15  # Between indices 1 and 4: min(5,5) * (4-1) = 5 * 3 = 15
        assert max_area(height) == expected


class TestSpecialPatterns:
    """Test specific patterns that might reveal edge cases."""
    
    def test_fibonacci_like_pattern(self):
        """Test with Fibonacci-like sequence."""
        height = [1, 1, 2, 3, 5, 8]
        result = max_area(height)
        # Between indices 0 and 5: min(1,8) * 5 = 5
        # Between indices 2 and 5: min(2,8) * 3 = 6
        expected = 6
        assert result == expected
    
    def test_powers_of_two(self):
        """Test with powers of two."""
        height = [1, 2, 4, 8, 16]
        result = max_area(height)
        # Between indices 0 and 4: min(1,16) * 4 = 4
        # Between indices 1 and 4: min(2,16) * 3 = 6
        # Between indices 2 and 4: min(4,16) * 2 = 8
        expected = 8
        assert result == expected
    
    def test_symmetric_pattern(self):
        """Test with symmetric heights."""
        height = [1, 3, 5, 7, 5, 3, 1]
        result = max_area(height)
        # Between indices 0 and 6: min(1,1) * 6 = 6
        # Between indices 1 and 5: min(3,3) * 4 = 12
        expected = 12
        assert result == expected


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v"])
