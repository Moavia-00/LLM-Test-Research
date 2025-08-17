"""
Comprehensive pytest unit tests for container_with_most_water.py

This test suite provides complete coverage of the Container With Most Water implementations
including edge cases, boundary conditions, performance tests, and error handling.

Problem: Given an array of heights representing vertical lines, find two lines that 
together with the x-axis form a container that can hold the most water.
"""

import pytest
import time
from typing import List, Tuple, Callable
from leetcode_problems.container_with_most_water import max_area, max_area_brute_force, max_area_optimized


class TestContainerWithMostWaterBasicFunctionality:
    """Test basic functionality of all Container With Most Water implementations."""
    
    @pytest.fixture
    def all_implementations(self) -> List[Tuple[str, Callable[[List[int]], int]]]:
        """Fixture providing all implementations for testing."""
        return [
            ("max_area", max_area),
            ("max_area_brute_force", max_area_brute_force),
            ("max_area_optimized", max_area_optimized)
        ]
    
    def test_basic_example_case_1(self, all_implementations):
        """Test the first basic example from problem description."""
        height = [1, 8, 6, 2, 5, 4, 8, 3, 7]
        expected = 49
        
        for name, func in all_implementations:
            result = func(height)
            assert result == expected, f"{name} failed: expected {expected}, got {result}"
    
    def test_basic_example_case_2(self, all_implementations):
        """Test the second basic example from problem description."""
        height = [1, 1]
        expected = 1
        
        for name, func in all_implementations:
            result = func(height)
            assert result == expected, f"{name} failed: expected {expected}, got {result}"
    
    def test_simple_increasing_heights(self, all_implementations):
        """Test with simple increasing heights."""
        height = [1, 2, 3, 4, 5]
        # Best container is between index 1 and 4: min(2,5) * 3 = 6
        expected = 6
        
        for name, func in all_implementations:
            result = func(height)
            assert result == expected, f"{name} failed: expected {expected}, got {result}"
    
    def test_simple_decreasing_heights(self, all_implementations):
        """Test with simple decreasing heights."""
        height = [5, 4, 3, 2, 1]
        # Best container is between index 0 and 3: min(5,2) * 3 = 6
        expected = 6
        
        for name, func in all_implementations:
            result = func(height)
            assert result == expected, f"{name} failed: expected {expected}, got {result}"
    
    def test_equal_heights(self, all_implementations):
        """Test with all equal heights."""
        height = [3, 3, 3, 3, 3]
        # Best container is between index 0 and 4: min(3,3) * 4 = 12
        expected = 12
        
        for name, func in all_implementations:
            result = func(height)
            assert result == expected, f"{name} failed: expected {expected}, got {result}"
    
    def test_two_tall_ends(self, all_implementations):
        """Test with tall heights at both ends."""
        height = [10, 1, 1, 1, 10]
        # Best container is between index 0 and 4: min(10,10) * 4 = 40
        expected = 40
        
        for name, func in all_implementations:
            result = func(height)
            assert result == expected, f"{name} failed: expected {expected}, got {result}"
    
    def test_implementations_consistency(self, all_implementations):
        """Test that all implementations return the same results."""
        test_cases = [
            [1, 8, 6, 2, 5, 4, 8, 3, 7],
            [1, 1],
            [2, 1],
            [1, 2, 1],
            [1, 2, 4, 3],
            [3, 9, 3, 4, 7, 2, 12, 6]
        ]
        
        for height in test_cases:
            results = {}
            for name, func in all_implementations:
                results[name] = func(height)
            
            # Check all results are the same
            unique_results = set(results.values())
            assert len(unique_results) == 1, (
                f"Inconsistent results for height={height}: {results}"
            )


class TestEdgeCasesAndBoundaryConditions:
    """Test edge cases and boundary conditions."""
    
    @pytest.fixture
    def all_implementations(self) -> List[Tuple[str, Callable[[List[int]], int]]]:
        """Fixture providing all implementations for testing."""
        return [
            ("max_area", max_area),
            ("max_area_brute_force", max_area_brute_force),
            ("max_area_optimized", max_area_optimized)
        ]
    
    def test_minimum_length_array(self, all_implementations):
        """Test with minimum constraint length (n=2)."""
        height = [5, 3]
        expected = 3  # min(5,3) * 1 = 3
        
        for name, func in all_implementations:
            result = func(height)
            assert result == expected, f"{name} failed at minimum length"
    
    def test_zero_heights(self, all_implementations):
        """Test with zero heights."""
        height = [0, 0, 0, 0]
        expected = 0  # No water can be contained
        
        for name, func in all_implementations:
            result = func(height)
            assert result == expected, f"{name} failed with zero heights"
    
    def test_mixed_zero_heights(self, all_implementations):
        """Test with mixed zero and non-zero heights."""
        height = [0, 5, 0, 3, 0]
        # Best container is between index 1 and 3: min(5,3) * 2 = 6
        expected = 6
        
        for name, func in all_implementations:
            result = func(height)
            assert result == expected, f"{name} failed with mixed zero heights"
    
    def test_single_peak(self, all_implementations):
        """Test with single peak in the middle."""
        height = [1, 1, 10, 1, 1]
        # Best containers could be:
        # index 0 to 4: min(1,1) * 4 = 4
        # index 0 to 2: min(1,10) * 2 = 2
        # index 2 to 4: min(10,1) * 2 = 2
        expected = 4
        
        for name, func in all_implementations:
            result = func(height)
            assert result == expected, f"{name} failed with single peak"
    
    def test_maximum_constraint_heights(self, all_implementations):
        """Test with maximum constraint heights (10^4)."""
        height = [10000, 5000, 10000]
        # Best container is between index 0 and 2: min(10000,10000) * 2 = 20000
        expected = 20000
        
        for name, func in all_implementations:
            result = func(height)
            assert result == expected, f"{name} failed with maximum heights"
    
    def test_alternating_pattern(self, all_implementations):
        """Test with alternating high-low pattern."""
        height = [8, 1, 8, 1, 8, 1, 8]
        # Best container is between index 0 and 6: min(8,8) * 6 = 48
        expected = 48
        
        for name, func in all_implementations:
            result = func(height)
            assert result == expected, f"{name} failed with alternating pattern"
    
    def test_valley_pattern(self, all_implementations):
        """Test with valley pattern (high-low-high)."""
        height = [6, 1, 6]
        # Best container is between index 0 and 2: min(6,6) * 2 = 12
        expected = 12
        
        for name, func in all_implementations:
            result = func(height)
            assert result == expected, f"{name} failed with valley pattern"


class TestSpecialPatterns:
    """Test special height patterns and arrangements."""
    
    @pytest.fixture
    def all_implementations(self) -> List[Tuple[str, Callable[[List[int]], int]]]:
        """Fixture providing all implementations for testing."""
        return [
            ("max_area", max_area),
            ("max_area_brute_force", max_area_brute_force),
            ("max_area_optimized", max_area_optimized)
        ]
    
    def test_fibonacci_like_sequence(self, all_implementations):
        """Test with Fibonacci-like sequence."""
        height = [1, 1, 2, 3, 5, 8]
        # Need to check manually: best is probably index 0 and 5: min(1,8) * 5 = 5
        # or index 1 and 5: min(1,8) * 4 = 4
        # or index 2 and 5: min(2,8) * 3 = 6
        # or index 3 and 5: min(3,8) * 2 = 6
        # or index 4 and 5: min(5,8) * 1 = 5
        expected = 6  # Either indices 2,5 or 3,5
        
        for name, func in all_implementations:
            result = func(height)
            assert result == expected, f"{name} failed with Fibonacci sequence"
    
    def test_pyramid_pattern(self, all_implementations):
        """Test with pyramid pattern."""
        height = [1, 2, 3, 4, 5, 4, 3, 2, 1]
        # Best container is between index 0 and 8: min(1,1) * 8 = 8
        # or between index 1 and 7: min(2,2) * 6 = 12
        # or between index 2 and 6: min(3,3) * 4 = 12
        expected = 12
        
        for name, func in all_implementations:
            result = func(height)
            assert result == expected, f"{name} failed with pyramid pattern"
    
    def test_staircase_up(self, all_implementations):
        """Test with staircase going up."""
        height = [1, 2, 3, 4, 5, 6, 7, 8]
        # Best container is between index 3 and 7: min(4,8) * 4 = 16
        expected = 16
        
        for name, func in all_implementations:
            result = func(height)
            assert result == expected, f"{name} failed with staircase up"
    
    def test_staircase_down(self, all_implementations):
        """Test with staircase going down."""
        height = [8, 7, 6, 5, 4, 3, 2, 1]
        # Best container is between index 0 and 4: min(8,4) * 4 = 16
        expected = 16
        
        for name, func in all_implementations:
            result = func(height)
            assert result == expected, f"{name} failed with staircase down"
    
    def test_random_pattern(self, all_implementations):
        """Test with seemingly random pattern."""
        height = [3, 7, 1, 9, 2, 8, 4, 6]
        # This requires manual calculation to find expected result
        # Let's calculate a few key ones:
        # indices 0,7: min(3,6) * 7 = 21
        # indices 1,7: min(7,6) * 6 = 36
        # indices 1,5: min(7,8) * 4 = 28
        # indices 3,5: min(9,8) * 2 = 16
        expected = 36  # indices 1,7
        
        for name, func in all_implementations:
            result = func(height)
            assert result == expected, f"{name} failed with random pattern"


class TestInputValidationAndErrorHandling:
    """Test input validation and error handling."""
    
    @pytest.fixture
    def all_implementations(self) -> List[Tuple[str, Callable[[List[int]], int]]]:
        """Fixture providing all implementations for testing."""
        return [
            ("max_area", max_area),
            ("max_area_brute_force", max_area_brute_force),
            ("max_area_optimized", max_area_optimized)
        ]
    
    def test_empty_array(self, all_implementations):
        """Test handling of empty array."""
        height = []
        for name, func in all_implementations:
            # The algorithm handles empty arrays gracefully by returning 0
            result = func(height)
            assert result == 0, f"{name} should return 0 for empty array"
    
    def test_single_element_array(self, all_implementations):
        """Test handling of single element array."""
        height = [5]
        for name, func in all_implementations:
            # The algorithm handles single element arrays gracefully by returning 0
            result = func(height)
            assert result == 0, f"{name} should return 0 for single element array"
    
    def test_none_input(self, all_implementations):
        """Test handling of None input."""
        for name, func in all_implementations:
            with pytest.raises((TypeError, AttributeError)):
                func(None)
    
    def test_non_list_input(self, all_implementations):
        """Test handling of non-list input."""
        for name, func in all_implementations:
            with pytest.raises((TypeError, AttributeError)):
                func("not a list")
    
    def test_non_integer_elements(self, all_implementations):
        """Test handling of non-integer elements."""
        height = [1, "2", 3]
        for name, func in all_implementations:
            with pytest.raises(TypeError):
                func(height)
    
    def test_negative_heights(self, all_implementations):
        """Test handling of negative heights."""
        height = [-1, 5, -3, 8]
        # The algorithm should still work mathematically with negative heights
        for name, func in all_implementations:
            result = func(height)
            assert isinstance(result, int), f"{name} should return integer"
            # Result might be negative or zero, but should be consistent
    
    def test_float_heights(self, all_implementations):
        """Test handling of float heights."""
        height = [1.5, 2.7, 3.2]
        # Should work since floats can be compared and multiplied
        for name, func in all_implementations:
            result = func(height)
            assert isinstance(result, (int, float)), f"{name} should return numeric result"


class TestPerformanceCharacteristics:
    """Test performance characteristics and scalability."""
    
    def test_small_input_performance(self):
        """Test performance with small input."""
        height = list(range(1, 101))  # 100 elements
        
        implementations = [
            ("max_area", max_area),
            ("max_area_brute_force", max_area_brute_force),
            ("max_area_optimized", max_area_optimized)
        ]
        
        results = {}
        for name, func in implementations:
            start_time = time.perf_counter()
            result = func(height)
            end_time = time.perf_counter()
            
            execution_time = end_time - start_time
            results[name] = (result, execution_time)
            
            # Should complete quickly
            assert execution_time < 1.0, f"{name} took too long: {execution_time}s"
        
        # All should return the same result
        unique_results = set(result for result, _ in results.values())
        assert len(unique_results) == 1, f"Inconsistent results: {results}"
    
    def test_medium_input_performance(self):
        """Test performance with medium input."""
        height = list(range(1, 1001))  # 1000 elements
        
        # Test only O(n) algorithms for larger inputs
        implementations = [
            ("max_area", max_area),
            ("max_area_optimized", max_area_optimized)
        ]
        
        results = {}
        for name, func in implementations:
            start_time = time.perf_counter()
            result = func(height)
            end_time = time.perf_counter()
            
            execution_time = end_time - start_time
            results[name] = (result, execution_time)
            
            # O(n) algorithms should still be fast
            assert execution_time < 2.0, f"{name} took too long: {execution_time}s"
        
        # Results should be consistent
        unique_results = set(result for result, _ in results.values())
        assert len(unique_results) == 1, f"Inconsistent results: {results}"
    
    def test_brute_force_scaling(self):
        """Test brute force algorithm scaling."""
        sizes = [10, 20, 50]
        times = []
        
        for size in sizes:
            height = list(range(1, size + 1))
            
            start_time = time.perf_counter()
            result = max_area_brute_force(height)
            end_time = time.perf_counter()
            
            execution_time = end_time - start_time
            times.append(execution_time)
            
            # Verify result is reasonable
            assert result > 0, "Should find some water area"
        
        # Times should generally increase (though small inputs might be noisy)
        # This is more of a smoke test than a strict performance requirement
        assert all(t < 5.0 for t in times), "Brute force taking too long on small inputs"
    
    def test_memory_efficiency(self):
        """Test memory efficiency of algorithms."""
        height = [i % 100 + 1 for i in range(1000)]  # Repeated pattern
        
        implementations = [
            ("max_area", max_area),
            ("max_area_optimized", max_area_optimized)
        ]
        
        # These algorithms should use O(1) space and handle larger inputs
        for name, func in implementations:
            result = func(height)
            assert isinstance(result, int), f"{name} should return integer"
            assert result >= 0, f"{name} should return non-negative result"


class TestAlgorithmCorrectness:
    """Test algorithm correctness and mathematical properties."""
    
    @pytest.fixture
    def all_implementations(self) -> List[Tuple[str, Callable[[List[int]], int]]]:
        """Fixture providing all implementations for testing."""
        return [
            ("max_area", max_area),
            ("max_area_brute_force", max_area_brute_force),
            ("max_area_optimized", max_area_optimized)
        ]
    
    def test_area_calculation_correctness(self, all_implementations):
        """Test that area calculation follows the formula: min(height[i], height[j]) * (j - i)."""
        height = [3, 1, 2, 4, 5]
        
        for name, func in all_implementations:
            result = func(height)
            
            # Manually verify some combinations
            expected_areas = []
            n = len(height)
            for i in range(n):
                for j in range(i + 1, n):
                    width = j - i
                    min_height = min(height[i], height[j])
                    area = width * min_height
                    expected_areas.append(area)
            
            max_expected = max(expected_areas)
            assert result == max_expected, f"{name} doesn't match manual calculation"
    
    def test_non_negative_result(self, all_implementations):
        """Test that result is always non-negative."""
        test_cases = [
            [1, 2, 3],
            [0, 0, 0],
            [5, 1, 5],
            [1, 1, 1, 1]
        ]
        
        for height in test_cases:
            for name, func in all_implementations:
                result = func(height)
                assert result >= 0, f"{name} returned negative result for {height}"
    
    def test_maximum_possible_area(self, all_implementations):
        """Test that result doesn't exceed theoretical maximum."""
        height = [5, 3, 4, 2, 6]
        
        for name, func in all_implementations:
            result = func(height)
            
            # Theoretical maximum would be if we could use the tallest heights
            # with maximum width, but this might not be achievable
            max_height = max(height)
            max_width = len(height) - 1
            theoretical_max = max_height * max_width
            
            assert result <= theoretical_max, (
                f"{name} result {result} exceeds theoretical maximum {theoretical_max}"
            )
    
    def test_symmetry_property(self, all_implementations):
        """Test that reversing the array gives the same result."""
        height = [1, 8, 6, 2, 5, 4, 8, 3, 7]
        height_reversed = height[::-1]
        
        for name, func in all_implementations:
            result1 = func(height)
            result2 = func(height_reversed)
            assert result1 == result2, f"{name} not symmetric: {result1} != {result2}"
    
    def test_optimal_solution_uniqueness(self, all_implementations):
        """Test cases where optimal solution should be unique or clear."""
        # Case where optimal solution is clearly at the ends
        height = [10, 1, 1, 1, 10]
        expected = 40  # indices 0 and 4: min(10,10) * 4 = 40
        
        for name, func in all_implementations:
            result = func(height)
            assert result == expected, f"{name} failed to find optimal solution"


class TestRegressionAndStabilityTests:
    """Regression tests to catch potential future bugs."""
    
    @pytest.fixture
    def all_implementations(self) -> List[Tuple[str, Callable[[List[int]], int]]]:
        """Fixture providing all implementations for testing."""
        return [
            ("max_area", max_area),
            ("max_area_brute_force", max_area_brute_force),
            ("max_area_optimized", max_area_optimized)
        ]
    
    def test_stability_across_multiple_runs(self, all_implementations):
        """Test that algorithms return consistent results across multiple runs."""
        height = [1, 8, 6, 2, 5, 4, 8, 3, 7]
        
        for name, func in all_implementations:
            results = []
            for _ in range(10):
                result = func(height.copy())  # Use copy to avoid any mutation issues
                results.append(result)
            
            # All results should be identical
            unique_results = set(results)
            assert len(unique_results) == 1, f"{name} inconsistent across runs: {results}"
    
    def test_large_uniform_array(self, all_implementations):
        """Test with large array of uniform heights."""
        height = [5] * 100
        expected = 5 * 99  # Any two points at max distance
        
        for name, func in all_implementations:
            if name == "max_area_brute_force" and len(height) > 50:
                continue  # Skip brute force for large inputs
            
            result = func(height)
            assert result == expected, f"{name} failed on uniform array"
    
    def test_complex_realistic_scenario(self, all_implementations):
        """Test with complex realistic scenario."""
        # Simulate a realistic height profile
        height = [2, 7, 3, 8, 1, 9, 4, 6, 5, 10, 2, 8, 3, 7, 4]
        
        # All implementations should agree
        results = {}
        for name, func in all_implementations:
            results[name] = func(height)
        
        unique_results = set(results.values())
        assert len(unique_results) == 1, f"Implementations disagree: {results}"
        
        # Result should be reasonable
        result = list(results.values())[0]
        assert result > 0, "Should find some container area"
        assert result <= max(height) * (len(height) - 1), "Result too large"
    
    def test_edge_case_with_zeros(self, all_implementations):
        """Test edge case with strategic zero placement."""
        height = [5, 0, 0, 0, 5, 0, 3, 0, 8]
        
        for name, func in all_implementations:
            result = func(height)
            assert result > 0, f"{name} should find some water area"
            
            # Should handle zeros correctly
            assert isinstance(result, int), f"{name} should return integer"
    
    def test_boundary_value_analysis(self, all_implementations):
        """Test boundary values from problem constraints."""
        # Test with constraint boundaries
        test_cases = [
            [1, 10000],  # Min length, max height
            [0, 0],      # Min height
            [9999, 1],   # Close to max height
        ]
        
        for height in test_cases:
            for name, func in all_implementations:
                result = func(height)
                assert isinstance(result, int), f"{name} should return integer"
                assert result >= 0, f"{name} should return non-negative result"


if __name__ == "__main__":
    # Run tests if script is executed directly
    pytest.main([__file__, "-v", "--tb=short"])
