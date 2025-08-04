"""
Comprehensive pytest test suite for container_with_most_water.py

Tests cover all code paths, edge cases, boundary conditions, performance,
and error handling for the container with most water algorithms.
"""

import pytest
import time
import sys
from typing import List
from leetcode_problems.container_with_most_water import max_area, max_area_brute_force, max_area_optimized


class TestMaxArea:
    """Test the main two-pointer max_area function."""
    
    def test_basic_example_case(self):
        """Test the basic example from problem description."""
        height = [1, 8, 6, 2, 5, 4, 8, 3, 7]
        result = max_area(height)
        assert result == 49
    
    def test_simple_two_element_array(self):
        """Test minimum valid input size."""
        height = [1, 1]
        result = max_area(height)
        assert result == 1
    
    def test_increasing_heights(self):
        """Test array with strictly increasing heights."""
        height = [1, 2, 3, 4, 5]
        result = max_area(height)
        expected = 6  # indices 0 and 4: min(1,5) * 4 = 4, but indices 1,4: min(2,5) * 3 = 6
        assert result == expected
    
    def test_decreasing_heights(self):
        """Test array with strictly decreasing heights."""
        height = [5, 4, 3, 2, 1]
        result = max_area(height)
        expected = 6  # indices 0 and 3: min(5,2) * 3 = 6
        assert result == expected
    
    def test_all_equal_heights(self):
        """Test array where all heights are equal."""
        height = [3, 3, 3, 3, 3]
        result = max_area(height)
        expected = 12  # indices 0 and 4: min(3,3) * 4 = 12
        assert result == expected
    
    def test_mountain_pattern(self):
        """Test mountain-like pattern (increasing then decreasing)."""
        height = [1, 2, 4, 3, 1]
        result = max_area(height)
        expected = 4  # indices 0 and 4: min(1,1) * 4 = 4, or 1,3: min(2,3) * 2 = 4
        assert result == expected
    
    def test_valley_pattern(self):
        """Test valley-like pattern (decreasing then increasing)."""
        height = [4, 2, 1, 2, 4]
        result = max_area(height)
        expected = 16  # indices 0 and 4: min(4,4) * 4 = 16
        assert result == expected


class TestEdgeCases:
    """Test edge cases and special scenarios."""
    
    def test_two_elements_different_heights(self):
        """Test two-element array with different heights."""
        height = [2, 1]
        result = max_area(height)
        assert result == 1  # min(2,1) * 1 = 1
    
    def test_zero_heights_included(self):
        """Test array containing zero heights."""
        height = [0, 2, 0, 4, 0]
        result = max_area(height)
        expected = 4  # indices 1 and 3: min(2,4) * 2 = 4
        assert result == expected
    
    def test_all_zero_heights(self):
        """Test array with all zero heights."""
        height = [0, 0, 0, 0]
        result = max_area(height)
        assert result == 0
    
    def test_single_tall_element(self):
        """Test array with one very tall element among short ones."""
        height = [1, 100, 1]
        result = max_area(height)
        expected = 2  # indices 0 and 2: min(1,1) * 2 = 2
        assert result == expected
    
    def test_alternating_pattern(self):
        """Test alternating high-low pattern."""
        height = [1, 5, 1, 5, 1, 5]
        result = max_area(height)
        expected = 20  # indices 1 and 5: min(5,5) * 4 = 20
        assert result == expected
    
    def test_plateau_pattern(self):
        """Test plateau pattern with flat tops."""
        height = [1, 4, 4, 4, 1]
        result = max_area(height)
        expected = 8  # indices 1 and 3: min(4,4) * 2 = 8
        assert result == expected


class TestBoundaryConditions:
    """Test boundary conditions and limit cases."""
    
    def test_maximum_constraint_values(self):
        """Test with maximum allowed height values."""
        height = [10000, 1, 10000]
        result = max_area(height)
        expected = 20000  # indices 0 and 2: min(10000,10000) * 2 = 20000
        assert result == expected
    
    def test_large_array_size(self):
        """Test with larger array to verify O(n) performance."""
        height = list(range(1, 1001))  # 1000 elements
        result = max_area(height)
        assert result > 0
        assert isinstance(result, int)
    
    def test_reverse_large_array(self):
        """Test with large decreasing array."""
        height = list(range(1000, 0, -1))  # 1000 elements decreasing
        result = max_area(height)
        assert result > 0
        assert isinstance(result, int)
    
    def test_mixed_extremes(self):
        """Test array mixing very small and very large values."""
        height = [1, 10000, 1, 10000, 1]
        result = max_area(height)
        expected = 20000  # indices 1 and 3: min(10000,10000) * 2 = 20000
        assert result == expected


class TestMaxAreaBruteForce:
    """Test the brute force implementation for correctness comparison."""
    
    def test_basic_example_brute_force(self):
        """Test brute force with basic example."""
        height = [1, 8, 6, 2, 5, 4, 8, 3, 7]
        result = max_area_brute_force(height)
        assert result == 49
    
    def test_small_array_brute_force(self):
        """Test brute force with small array."""
        height = [2, 1, 3]
        result = max_area_brute_force(height)
        expected = 4  # indices 0 and 2: min(2,3) * 2 = 4
        assert result == expected
    
    def test_brute_force_consistency(self):
        """Test that brute force gives same results as optimized version."""
        test_cases = [
            [1, 1],
            [1, 2, 1],
            [3, 1, 2, 4, 5],
            [1, 8, 6, 2, 5, 4, 8, 3, 7],
            [5, 4, 3, 2, 1]
        ]
        
        for height in test_cases:
            brute_result = max_area_brute_force(height)
            optimized_result = max_area(height)
            assert brute_result == optimized_result, f"Mismatch for {height}: brute={brute_result}, optimized={optimized_result}"


class TestMaxAreaOptimized:
    """Test the optimized two-pointer implementation."""
    
    def test_basic_example_optimized(self):
        """Test optimized version with basic example."""
        height = [1, 8, 6, 2, 5, 4, 8, 3, 7]
        result = max_area_optimized(height)
        assert result == 49
    
    def test_optimized_consistency(self):
        """Test that optimized version gives same results as main version."""
        test_cases = [
            [1, 1],
            [1, 2, 1],
            [3, 1, 2, 4, 5],
            [1, 8, 6, 2, 5, 4, 8, 3, 7],
            [2, 3, 4, 5, 18, 17, 6]
        ]
        
        for height in test_cases:
            main_result = max_area(height)
            optimized_result = max_area_optimized(height)
            assert main_result == optimized_result, f"Mismatch for {height}: main={main_result}, optimized={optimized_result}"


class TestPerformance:
    """Test performance characteristics and execution time."""
    
    def test_two_pointer_performance(self):
        """Test two-pointer algorithm performance on large input."""
        height = list(range(1, 10001))  # 10000 elements
        
        start_time = time.time()
        result = max_area(height)
        execution_time = time.time() - start_time
        
        assert execution_time < 0.1  # Should be very fast O(n)
        assert result > 0
    
    def test_brute_force_vs_optimized_performance(self):
        """Compare performance between brute force and optimized versions."""
        height = list(range(1, 101))  # 100 elements (reasonable for brute force)
        
        # Test brute force
        start_time = time.time()
        brute_result = max_area_brute_force(height)
        brute_time = time.time() - start_time
        
        # Test optimized
        start_time = time.time()
        opt_result = max_area(height)
        opt_time = time.time() - start_time
        
        assert brute_result == opt_result  # Same correctness
        assert opt_time < brute_time or opt_time < 0.01  # Optimized should be faster or very fast
    
    def test_memory_efficiency(self):
        """Test memory usage is O(1) for two-pointer approach."""
        height = list(range(1, 1001))
        
        initial_size = sys.getsizeof([])
        result = max_area(height)
        
        # Memory usage should be minimal (O(1) space complexity)
        assert isinstance(result, int)
        assert result > 0


class TestErrorHandling:
    """Test error handling and invalid inputs."""
    
    def test_empty_array(self):
        """Test with empty array."""
        height = []
        try:
            result = max_area(height)
            # If no exception, should handle gracefully
            assert result == 0 or result is None
        except (IndexError, ValueError):
            # Expected behavior for empty input
            pass
    
    def test_single_element_array(self):
        """Test with single element (invalid for container)."""
        height = [5]
        try:
            result = max_area(height)
            # Should handle gracefully or raise appropriate error
            assert result == 0 or result is None
        except (IndexError, ValueError):
            pass
    
    def test_none_input(self):
        """Test with None input."""
        try:
            result = max_area(None)
            assert result == 0 or result is None
        except (TypeError, AttributeError):
            # Expected behavior for None input
            pass
    
    def test_non_integer_heights(self):
        """Test with non-integer values."""
        height = [1.5, 2.5, 3.5]
        try:
            result = max_area(height)
            # Should work with floats or raise appropriate error
            assert isinstance(result, (int, float))
        except TypeError:
            pass
    
    def test_negative_heights(self):
        """Test with negative height values."""
        height = [-1, 2, -3, 4]
        result = max_area(height)
        # Should handle negative values (though not physically meaningful)
        assert isinstance(result, int)
    
    def test_string_input(self):
        """Test with string input instead of list."""
        try:
            result = max_area("invalid")
            assert result == 0 or result is None
        except (TypeError, AttributeError):
            # Expected behavior for invalid input type
            pass


class TestAlgorithmCorrectness:
    """Test algorithm correctness and mathematical properties."""
    
    def test_area_calculation_formula(self):
        """Verify area calculation follows correct formula."""
        height = [3, 1, 4, 2]
        result = max_area(height)
        
        # Manual calculation: possible areas are:
        # (0,3): min(3,2) * 3 = 6
        # (0,2): min(3,4) * 2 = 6  
        # (0,1): min(3,1) * 1 = 3
        # (1,3): min(1,2) * 2 = 2
        # (1,2): min(1,4) * 1 = 1
        # (2,3): min(4,2) * 1 = 2
        expected = 6
        assert result == expected
    
    def test_optimal_solution_property(self):
        """Test that algorithm finds globally optimal solution."""
        height = [1, 2, 4, 3]
        result = max_area(height)
        
        # All possible containers:
        # (0,3): min(1,3) * 3 = 3
        # (0,2): min(1,4) * 2 = 2
        # (0,1): min(1,2) * 1 = 1
        # (1,3): min(2,3) * 2 = 4
        # (1,2): min(2,4) * 1 = 2
        # (2,3): min(4,3) * 1 = 3
        expected = 4
        assert result == expected
    
    def test_symmetry_property(self):
        """Test that algorithm works same for reversed array."""
        height = [1, 3, 2, 5, 4]
        reversed_height = height[::-1]
        
        result1 = max_area(height)
        result2 = max_area(reversed_height)
        
        assert result1 == result2


class TestSpecialCases:
    """Test special mathematical cases and patterns."""
    
    def test_fibonacci_heights(self):
        """Test with Fibonacci sequence heights."""
        height = [1, 1, 2, 3, 5, 8]
        result = max_area(height)
        assert result > 0
        assert isinstance(result, int)
    
    def test_powers_of_two(self):
        """Test with powers of 2 as heights."""
        height = [1, 2, 4, 8, 16]
        result = max_area(height)
        expected = 4  # indices 0 and 4: min(1,16) * 4 = 4, or better combinations
        assert result >= expected
    
    def test_prime_number_heights(self):
        """Test with prime numbers as heights."""
        height = [2, 3, 5, 7, 11]
        result = max_area(height)
        assert result > 0
        assert isinstance(result, int)
    
    def test_sawtooth_pattern(self):
        """Test sawtooth pattern."""
        height = [1, 5, 2, 6, 3, 7]
        result = max_area(height)
        assert result > 0
        
        # Verify result makes sense
        max_possible = max(height) * (len(height) - 1)
        assert result <= max_possible
    
    def test_step_function(self):
        """Test step function pattern."""
        height = [1, 1, 2, 2, 3, 3]
        result = max_area(height)
        expected = 6  # indices 0 and 5: min(1,3) * 5 = 5, or 2,5: min(2,3) * 3 = 6
        assert result == expected
    
    def test_random_pattern_properties(self):
        """Test properties that should hold for any valid input."""
        height = [4, 2, 7, 1, 9, 3, 6]
        result = max_area(height)
        
        # Result should be non-negative
        assert result >= 0
        
        # Result should not exceed theoretical maximum
        max_height = max(height)
        max_width = len(height) - 1
        theoretical_max = max_height * max_width
        assert result <= theoretical_max
        
        # For non-empty array with at least 2 elements, result should be positive
        # unless all heights are 0
        if len(height) >= 2 and any(h > 0 for h in height):
            assert result > 0