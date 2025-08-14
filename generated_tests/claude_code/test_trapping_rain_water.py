import pytest
import time
from leetcode_problems.trapping_rain_water import Solution


class TestTrappingRainWaterBasicFunctionality:
    """Test basic functionality of trap method."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_classic_example_case(self):
        # Example from LeetCode: [0,1,0,2,1,0,1,3,2,1,2,1]
        height = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]
        result = self.solution.trap(height)
        assert result == 6
    
    def test_simple_valley_case(self):
        height = [3, 0, 2]
        result = self.solution.trap(height)
        assert result == 2  # Water trapped between heights 3 and 2
    
    def test_no_water_trapped(self):
        height = [1, 2, 3, 4, 5]  # Strictly increasing
        result = self.solution.trap(height)
        assert result == 0
    
    def test_decreasing_heights(self):
        height = [5, 4, 3, 2, 1]  # Strictly decreasing
        result = self.solution.trap(height)
        assert result == 0
    
    def test_single_valley(self):
        height = [2, 0, 2]
        result = self.solution.trap(height)
        assert result == 2
    
    def test_multiple_valleys(self):
        height = [3, 0, 2, 0, 4]
        result = self.solution.trap(height)
        assert result == 7  # 2 in first valley + 2 in middle + 3 before peak
    
    def test_symmetric_pattern(self):
        height = [1, 2, 1, 2, 1]
        result = self.solution.trap(height)
        assert result == 1  # Water trapped in middle valley


class TestTrappingRainWaterEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_empty_array(self):
        height = []
        result = self.solution.trap(height)
        assert result == 0
    
    def test_single_element(self):
        height = [5]
        result = self.solution.trap(height)
        assert result == 0
    
    def test_two_elements_equal(self):
        height = [2, 2]
        result = self.solution.trap(height)
        assert result == 0
    
    def test_two_elements_different(self):
        height = [1, 3]
        result = self.solution.trap(height)
        assert result == 0
    
    def test_all_zeros(self):
        height = [0, 0, 0, 0, 0]
        result = self.solution.trap(height)
        assert result == 0
    
    def test_all_same_height(self):
        height = [3, 3, 3, 3]
        result = self.solution.trap(height)
        assert result == 0
    
    def test_single_peak(self):
        height = [0, 5, 0]
        result = self.solution.trap(height)
        assert result == 0  # No water can be trapped
    
    def test_minimum_trapping_case(self):
        height = [1, 0, 1]
        result = self.solution.trap(height)
        assert result == 1


class TestTrappingRainWaterBoundaryConditions:
    """Test boundary conditions with extreme values."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_large_heights(self):
        height = [10000, 0, 10000]
        result = self.solution.trap(height)
        assert result == 10000
    
    def test_very_large_heights(self):
        height = [100000, 50000, 100000]
        result = self.solution.trap(height)
        assert result == 50000
    
    def test_mixed_large_small(self):
        height = [10000, 1, 2, 1, 10000]
        result = self.solution.trap(height)
        assert result == 9999 + 9998 + 9999  # Water above each position
    
    def test_zero_heights_with_peaks(self):
        height = [5, 0, 0, 0, 5]
        result = self.solution.trap(height)
        assert result == 15  # 5 + 5 + 5 = 15
    
    def test_constraint_maximum_values(self):
        # Test with maximum constraint values
        height = [20000] * 3
        result = self.solution.trap(height)
        assert result == 0


class TestTrappingRainWaterAlgorithmPaths:
    """Test different algorithm execution paths."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_left_pointer_movement_path(self):
        # This should trigger height[left] < height[right] path
        height = [1, 0, 3]  # Left side is lower
        result = self.solution.trap(height)
        assert result == 1
    
    def test_right_pointer_movement_path(self):
        # This should trigger height[left] >= height[right] path
        height = [3, 0, 1]  # Right side is lower
        result = self.solution.trap(height)
        assert result == 1
    
    def test_alternating_pointer_movements(self):
        # Test case that causes both left and right pointer movements
        height = [2, 0, 1, 0, 3]
        result = self.solution.trap(height)
        assert result == 5  # 2 + 1 + 2 = 5
    
    def test_left_max_update_path(self):
        # Test height[left] > leftMax path
        height = [1, 3, 0, 2]
        result = self.solution.trap(height)
        assert result == 2  # Water trapped: 2 units at position 2
    
    def test_right_max_update_path(self):
        # Test height[right] > rightMax path
        height = [2, 0, 3, 1]
        result = self.solution.trap(height)
        assert result == 2  # Water trapped: 2 units at position 1
    
    def test_water_accumulation_path(self):
        # Test the else branches where water is actually added
        height = [3, 1, 2, 1, 3]
        result = self.solution.trap(height)
        assert result == 5  # Water: 2 at pos 1, 1 at pos 2, 2 at pos 3


class TestTrappingRainWaterWaterCalculation:
    """Test water calculation accuracy."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_precise_water_calculation(self):
        height = [4, 2, 3]
        result = self.solution.trap(height)
        assert result == 1  # Min(4,3) - 2 = 1
    
    def test_multiple_levels_water(self):
        height = [5, 1, 3, 1, 5]
        result = self.solution.trap(height)
        # Water: 4 at pos 1, 2 at pos 2, 4 at pos 3
        assert result == 10
    
    def test_deep_valley_calculation(self):
        height = [6, 0, 6]
        result = self.solution.trap(height)
        assert result == 6
    
    def test_step_pattern_calculation(self):
        height = [3, 2, 1, 2, 3]
        result = self.solution.trap(height)
        assert result == 4  # Water: 1 at pos 1, 2 at pos 2, 1 at pos 3
    
    def test_irregular_pattern_calculation(self):
        height = [4, 1, 3, 0, 2, 1, 4]
        result = self.solution.trap(height)
        # Complex calculation based on two-pointer algorithm
        expected = 13  # Calculated manually
        assert result == expected
    
    def test_narrow_valleys(self):
        height = [2, 0, 2, 0, 2]
        result = self.solution.trap(height)
        assert result == 4  # 2 + 2 = 4


class TestTrappingRainWaterErrorHandlingAndValidation:
    """Test error handling and input validation."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_none_input(self):
        result = self.solution.trap(None)
        assert result == 0  # The algorithm handles None as falsy
    
    def test_non_list_input(self):
        with pytest.raises(TypeError):
            self.solution.trap("not a list")
    
    def test_list_with_negative_values(self):
        # Heights should be non-negative, but test robustness
        height = [1, -1, 1]
        # The algorithm might not handle negative values correctly
        # but we test it doesn't crash
        result = self.solution.trap(height)
        assert isinstance(result, int)
    
    def test_list_with_floats(self):
        height = [1.5, 0.5, 1.5]
        result = self.solution.trap(height)
        assert result == 1.0
    
    def test_very_large_array(self):
        # Test that algorithm doesn't crash with larger arrays
        height = [1, 0] * 1000 + [1]  # 2001 elements
        result = self.solution.trap(height)
        assert isinstance(result, (int, float))
        assert result >= 0


class TestTrappingRainWaterPerformanceAndScalability:
    """Test performance characteristics and scalability."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_medium_array_performance(self):
        # Test with medium-sized array
        height = [i % 3 for i in range(100)]  # Pattern: 0,1,2,0,1,2,...
        start_time = time.time()
        result = self.solution.trap(height)
        end_time = time.time()
        
        assert isinstance(result, (int, float))
        assert end_time - start_time < 1.0  # Should complete in reasonable time
    
    def test_large_array_performance(self):
        # Test with larger array (within reasonable bounds for testing)
        height = [i % 5 for i in range(1000)]  # 1000 elements
        start_time = time.time()
        result = self.solution.trap(height)
        end_time = time.time()
        
        assert isinstance(result, (int, float))
        assert end_time - start_time < 2.0  # Should complete in reasonable time
    
    def test_worst_case_performance(self):
        # Alternating high-low pattern - potential worst case
        height = [100 if i % 2 == 0 else 0 for i in range(200)]
        start_time = time.time()
        result = self.solution.trap(height)
        end_time = time.time()
        
        assert isinstance(result, (int, float))
        assert end_time - start_time < 1.0
    
    def test_best_case_performance(self):
        # Monotonic array - best case
        height = list(range(500))  # [0, 1, 2, ..., 499]
        start_time = time.time()
        result = self.solution.trap(height)
        end_time = time.time()
        
        assert result == 0  # No water trapped in monotonic increasing
        assert end_time - start_time < 1.0


class TestTrappingRainWaterSpecialPatterns:
    """Test special patterns and arrangements."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_plateau_pattern(self):
        height = [1, 1, 0, 0, 1, 1]
        result = self.solution.trap(height)
        assert result == 2  # Water trapped in the middle valley
    
    def test_staircase_up_pattern(self):
        height = [0, 1, 2, 3, 4]
        result = self.solution.trap(height)
        assert result == 0
    
    def test_staircase_down_pattern(self):
        height = [4, 3, 2, 1, 0]
        result = self.solution.trap(height)
        assert result == 0
    
    def test_mountain_pattern(self):
        height = [0, 1, 2, 3, 2, 1, 0]
        result = self.solution.trap(height)
        assert result == 0  # No water trapped in mountain shape
    
    def test_valley_pattern(self):
        height = [3, 2, 1, 0, 1, 2, 3]
        result = self.solution.trap(height)
        assert result == 9  # Significant water trapped in valley
    
    def test_zigzag_pattern(self):
        height = [3, 1, 3, 1, 3]
        result = self.solution.trap(height)
        assert result == 4  # 2 + 2 = 4
    
    def test_double_peak_pattern(self):
        height = [3, 0, 3, 0, 3]
        result = self.solution.trap(height)
        assert result == 6  # 3 + 3 = 6


class TestTrappingRainWaterRegressionCases:
    """Test cases that might reveal specific bugs or regressions."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_pointer_collision_edge_case(self):
        # Test when left and right pointers are about to meet
        height = [2, 0, 2]
        result = self.solution.trap(height)
        assert result == 2
    
    def test_immediate_convergence(self):
        # Test when pointers converge immediately
        height = [1, 2]
        result = self.solution.trap(height)
        assert result == 0
    
    def test_equal_heights_throughout(self):
        height = [2, 2, 2, 2, 2]
        result = self.solution.trap(height)
        assert result == 0
    
    def test_single_dip_pattern(self):
        height = [1, 0, 1]
        result = self.solution.trap(height)
        assert result == 1
    
    def test_multiple_equal_peaks(self):
        height = [3, 1, 3, 1, 3, 1, 3]
        result = self.solution.trap(height)
        assert result == 6  # 2+2+2 = 6
    
    def test_gradual_increase_decrease(self):
        height = [1, 2, 3, 2, 1]
        result = self.solution.trap(height)
        assert result == 0
    
    def test_asymmetric_valley(self):
        height = [5, 1, 3]
        result = self.solution.trap(height)
        assert result == 2  # Water level limited by min(5,3) = 3


class TestTrappingRainWaterReturnValueValidation:
    """Test that return values have correct format and properties."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_return_type_is_number(self):
        height = [1, 0, 1]
        result = self.solution.trap(height)
        assert isinstance(result, (int, float))
    
    def test_return_value_non_negative(self):
        height = [3, 2, 1]
        result = self.solution.trap(height)
        assert result >= 0
    
    def test_return_value_reasonable_bounds(self):
        height = [1, 0, 1]
        result = self.solution.trap(height)
        # Water trapped should not exceed total possible volume
        max_possible = len(height) * max(height) if height else 0
        assert result <= max_possible
    
    def test_zero_result_for_no_trapping(self):
        height = [1, 2, 3, 4]
        result = self.solution.trap(height)
        assert result == 0
    
    def test_consistent_results_multiple_calls(self):
        height = [2, 1, 2]
        result1 = self.solution.trap(height)
        result2 = self.solution.trap(height)
        assert result1 == result2
    
    def test_integer_result_for_integer_input(self):
        height = [3, 0, 3]
        result = self.solution.trap(height)
        assert isinstance(result, int)


class TestTrappingRainWaterComplexScenarios:
    """Test complex real-world scenarios."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_realistic_terrain_profile(self):
        # Simulate realistic terrain
        height = [2, 1, 3, 0, 1, 2, 0, 3, 1, 2]
        result = self.solution.trap(height)
        assert isinstance(result, (int, float))
        assert result > 0  # Should trap some water
    
    def test_building_heights_scenario(self):
        # Simulate building heights
        height = [5, 2, 7, 1, 6, 3, 8]
        result = self.solution.trap(height)
        assert isinstance(result, (int, float))
        assert result >= 0
    
    def test_dam_like_structure(self):
        # High walls with valley in between
        height = [10, 0, 0, 0, 10]
        result = self.solution.trap(height)
        assert result == 30  # 10 + 10 + 10 = 30
    
    def test_stepped_reservoir(self):
        # Multiple step levels
        height = [4, 2, 4, 2, 4]
        result = self.solution.trap(height)
        assert result == 4  # 2 + 2 = 4
    
    def test_irregular_landscape(self):
        # Very irregular pattern
        height = [1, 4, 2, 6, 1, 3, 2, 5]
        result = self.solution.trap(height)
        assert isinstance(result, (int, float))
        assert result >= 0
    
    def test_micro_valleys(self):
        # Many small valleys
        height = [2, 1, 2, 1, 2, 1, 2]
        result = self.solution.trap(height)
        assert result == 3  # 1 + 1 + 1 = 3
    
    def test_macro_and_micro_patterns(self):
        # Both large and small scale patterns
        height = [6, 1, 2, 1, 6, 1, 2, 1, 6]
        result = self.solution.trap(height)
        assert isinstance(result, (int, float))
        assert result > 0  # Should trap water at multiple scales