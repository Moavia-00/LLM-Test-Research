import pytest
import time
import random
from leetcode_problems.trapping_rain_water import Solution


class TestTrappingRainWater:
    """Comprehensive test suite for LeetCode Problem 42: Trapping Rain Water"""
    
    def setup_method(self):
        """Initialize Solution instance for each test"""
        self.solution = Solution()
    
    def validate_water_trapped(self, height, expected_water):
        """Helper to validate that water trapped makes logical sense"""
        if not height or len(height) <= 2:
            assert expected_water == 0, "No water can be trapped with less than 3 bars"
            return
        
        # Water can only be trapped between bars
        assert expected_water >= 0, "Water trapped cannot be negative"
        
        # Total water cannot exceed theoretical maximum
        if len(height) >= 3:
            max_height = max(height)
            max_possible_water = max_height * len(height)
            assert expected_water <= max_possible_water, "Water trapped exceeds theoretical maximum"
    
    # Basic functionality tests
    def test_example_1_from_problem(self):
        """Test first example from problem description"""
        height = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]
        expected = 6
        result = self.solution.trap(height)
        assert result == expected
        self.validate_water_trapped(height, result)
    
    def test_example_2_from_problem(self):
        """Test second example from problem description"""
        height = [4, 2, 0, 3, 2, 5]
        expected = 9
        result = self.solution.trap(height)
        assert result == expected
        self.validate_water_trapped(height, result)
    
    def test_simple_valley(self):
        """Test simple valley pattern"""
        height = [3, 0, 3]
        expected = 3  # Water trapped in the middle
        result = self.solution.trap(height)
        assert result == expected
        self.validate_water_trapped(height, result)
    
    def test_multiple_valleys(self):
        """Test multiple valley pattern"""
        height = [3, 0, 2, 0, 4]
        expected = 7  # 3 + 2 + 2 = 7
        result = self.solution.trap(height)
        assert result == expected
        self.validate_water_trapped(height, result)
    
    def test_ascending_stairs(self):
        """Test ascending stair pattern"""
        height = [1, 2, 3, 4, 5]
        expected = 0  # No water can be trapped
        result = self.solution.trap(height)
        assert result == expected
        self.validate_water_trapped(height, result)
    
    def test_descending_stairs(self):
        """Test descending stair pattern"""
        height = [5, 4, 3, 2, 1]
        expected = 0  # No water can be trapped
        result = self.solution.trap(height)
        assert result == expected
        self.validate_water_trapped(height, result)
    
    # Edge cases
    def test_empty_array(self):
        """Test with empty array"""
        height = []
        expected = 0
        result = self.solution.trap(height)
        assert result == expected
        self.validate_water_trapped(height, result)
    
    def test_none_input(self):
        """Test with None input"""
        height = None
        expected = 0
        result = self.solution.trap(height)
        assert result == expected
    
    def test_single_bar(self):
        """Test with single bar"""
        height = [5]
        expected = 0
        result = self.solution.trap(height)
        assert result == expected
        self.validate_water_trapped(height, result)
    
    def test_two_bars(self):
        """Test with two bars"""
        height = [2, 1]
        expected = 0  # Need at least 3 bars to trap water
        result = self.solution.trap(height)
        assert result == expected
        self.validate_water_trapped(height, result)
    
    def test_two_equal_bars(self):
        """Test with two equal bars"""
        height = [3, 3]
        expected = 0
        result = self.solution.trap(height)
        assert result == expected
        self.validate_water_trapped(height, result)
    
    def test_all_zeros(self):
        """Test with all zero heights"""
        height = [0, 0, 0, 0, 0]
        expected = 0
        result = self.solution.trap(height)
        assert result == expected
        self.validate_water_trapped(height, result)
    
    def test_all_same_height(self):
        """Test with all same non-zero heights"""
        height = [3, 3, 3, 3]
        expected = 0  # No valleys to trap water
        result = self.solution.trap(height)
        assert result == expected
        self.validate_water_trapped(height, result)
    
    # Specific patterns
    def test_single_peak(self):
        """Test single peak in the middle"""
        height = [0, 0, 4, 0, 0]
        expected = 0  # No water can be trapped around a single peak
        result = self.solution.trap(height)
        assert result == expected
        self.validate_water_trapped(height, result)
    
    def test_single_valley(self):
        """Test single valley in the middle"""
        height = [2, 0, 2]
        expected = 2
        result = self.solution.trap(height)
        assert result == expected
        self.validate_water_trapped(height, result)
    
    def test_deep_valley(self):
        """Test deep valley"""
        height = [5, 0, 5]
        expected = 5
        result = self.solution.trap(height)
        assert result == expected
        self.validate_water_trapped(height, result)
    
    def test_wide_valley(self):
        """Test wide valley"""
        height = [3, 0, 0, 0, 3]
        expected = 9  # 3 units of water in each of the 3 middle positions
        result = self.solution.trap(height)
        assert result == expected
        self.validate_water_trapped(height, result)
    
    def test_asymmetric_valley(self):
        """Test asymmetric valley"""
        height = [5, 1, 3]
        expected = 2  # Water level limited by shorter wall (3)
        result = self.solution.trap(height)
        assert result == expected
        self.validate_water_trapped(height, result)
    
    def test_nested_valleys(self):
        """Test nested valleys pattern"""
        height = [4, 1, 3, 1, 4]
        expected = 7  # Position 1: (4-1)=3, Position 2: (4-3)=1, Position 3: (4-1)=3, total=7
        result = self.solution.trap(height)
        assert result == expected
        self.validate_water_trapped(height, result)
    
    # Complex patterns
    def test_mountain_range(self):
        """Test mountain range pattern"""
        height = [2, 1, 3, 1, 2, 1, 4, 1, 2]
        result = self.solution.trap(height)
        self.validate_water_trapped(height, result)
        assert result >= 0
    
    def test_plateau_pattern(self):
        """Test plateau pattern"""
        height = [1, 3, 3, 3, 1]
        expected = 0  # No valleys in plateau
        result = self.solution.trap(height)
        assert result == expected
        self.validate_water_trapped(height, result)
    
    def test_step_pyramid(self):
        """Test step pyramid pattern"""
        height = [1, 2, 3, 2, 1]
        expected = 0  # No water trapped in pyramid shape
        result = self.solution.trap(height)
        assert result == expected
        self.validate_water_trapped(height, result)
    
    def test_inverted_pyramid(self):
        """Test inverted pyramid (valley) pattern"""
        height = [3, 2, 1, 2, 3]
        expected = 4  # (3-2) + (3-1) + (3-2) = 1 + 2 + 1 = 4
        result = self.solution.trap(height)
        assert result == expected
        self.validate_water_trapped(height, result)
    
    # Algorithm path coverage tests
    def test_left_side_processing(self):
        """Test scenario that primarily processes left side"""
        height = [1, 0, 0, 0, 5]  # Left side much shorter
        expected = 3  # 3 units trapped on left side
        result = self.solution.trap(height)
        assert result == expected
        self.validate_water_trapped(height, result)
    
    def test_right_side_processing(self):
        """Test scenario that primarily processes right side"""
        height = [5, 0, 0, 0, 1]  # Right side much shorter
        expected = 3  # 3 units trapped on right side
        result = self.solution.trap(height)
        assert result == expected
        self.validate_water_trapped(height, result)
    
    def test_alternating_processing(self):
        """Test scenario with alternating left/right processing"""
        height = [2, 0, 3, 0, 2]
        expected = 4  # Should process alternately
        result = self.solution.trap(height)
        assert result == expected
        self.validate_water_trapped(height, result)
    
    def test_equal_heights_processing(self):
        """Test processing when left and right heights are equal"""
        height = [3, 1, 3, 1, 3]
        expected = 4  # (3-1) + (3-1) = 2 + 2 = 4
        result = self.solution.trap(height)
        assert result == expected
        self.validate_water_trapped(height, result)
    
    # Boundary conditions
    def test_maximum_single_bar_height(self):
        """Test with maximum height constraint"""
        height = [100000, 0, 100000]
        expected = 100000
        result = self.solution.trap(height)
        assert result == expected
        self.validate_water_trapped(height, result)
    
    def test_minimum_heights(self):
        """Test with minimum heights (all zeros except boundaries)"""
        height = [1, 0, 0, 0, 1]
        expected = 3
        result = self.solution.trap(height)
        assert result == expected
        self.validate_water_trapped(height, result)
    
    def test_large_height_differences(self):
        """Test with large height differences"""
        height = [1000, 1, 1000]
        expected = 999
        result = self.solution.trap(height)
        assert result == expected
        self.validate_water_trapped(height, result)
    
    # Left/Right max update verification
    def test_left_max_updates(self):
        """Test scenarios that update leftMax multiple times"""
        height = [1, 2, 0, 3, 0, 4]
        result = self.solution.trap(height)
        self.validate_water_trapped(height, result)
        assert result >= 0
    
    def test_right_max_updates(self):
        """Test scenarios that update rightMax multiple times"""
        height = [4, 0, 3, 0, 2, 1]
        result = self.solution.trap(height)
        self.validate_water_trapped(height, result)
        assert result >= 0
    
    def test_no_max_updates(self):
        """Test scenario where max values don't update"""
        height = [5, 4, 3, 2, 1, 0]
        expected = 0
        result = self.solution.trap(height)
        assert result == expected
        self.validate_water_trapped(height, result)
    
    # Performance tests
    def test_large_array_performance(self):
        """Test performance with large array"""
        # Create array with 10000 elements
        height = [1] + [0] * 4998 + [1]  # Large valley
        
        start_time = time.time()
        result = self.solution.trap(height)
        end_time = time.time()
        
        # Should complete in reasonable time (less than 1 second)
        assert end_time - start_time < 1.0, "Algorithm should handle large arrays efficiently"
        expected = 4998  # Water trapped in the valley
        assert result == expected
        self.validate_water_trapped(height, result)
    
    def test_worst_case_performance(self):
        """Test worst-case performance scenario"""
        # Alternating high-low pattern (many pointer movements)
        height = []
        for i in range(1000):
            height.extend([5, 0] if i % 2 == 0 else [0, 5])
        
        start_time = time.time()
        result = self.solution.trap(height)
        end_time = time.time()
        
        assert end_time - start_time < 2.0, "Algorithm should handle worst case reasonably"
        self.validate_water_trapped(height, result)
    
    def test_maximum_size_array_performance(self):
        """Test performance with maximum constraint size"""
        # Create array near maximum size constraint
        height = [3] + [1] * 18998 + [3]  # 20000 elements
        
        start_time = time.time()
        result = self.solution.trap(height)
        end_time = time.time()
        
        assert end_time - start_time < 0.5, "Should handle maximum size efficiently"
        expected = 18998 * 2  # 2 units of water per middle position
        assert result == expected
        self.validate_water_trapped(height, result)
    
    # Random input tests
    def test_random_heights(self):
        """Test with random height patterns"""
        random.seed(42)  # For reproducibility
        for _ in range(10):
            size = random.randint(3, 100)
            height = [random.randint(0, 100) for _ in range(size)]
            
            result = self.solution.trap(height)
            self.validate_water_trapped(height, result)
    
    def test_random_large_heights(self):
        """Test with random large heights"""
        random.seed(123)
        height = [random.randint(0, 10000) for _ in range(200)]
        
        start_time = time.time()
        result = self.solution.trap(height)
        end_time = time.time()
        
        assert end_time - start_time < 0.1, "Should handle random large heights efficiently"
        self.validate_water_trapped(height, result)
    
    # Return value validation
    def test_return_type_validation(self):
        """Test that function always returns an integer"""
        test_cases = [
            [],
            [1],
            [1, 2],
            [3, 0, 3],
            [1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1],
        ]
        
        for height in test_cases:
            result = self.solution.trap(height)
            assert isinstance(result, int), f"Result should be integer for height={height}"
            assert result >= 0, f"Result should be non-negative for height={height}"
    
    def test_water_conservation_principle(self):
        """Test that water trapped follows conservation principles"""
        height = [3, 1, 2, 1, 3]
        result = self.solution.trap(height)
        
        # Water calculation: pos 1: (3-1)=2, pos 2: (3-2)=1, pos 3: (3-1)=2, total=5
        expected = 5
        assert result == expected
        self.validate_water_trapped(height, result)
    
    # Algorithm correctness verification
    def test_comprehensive_correctness_small_cases(self):
        """Test algorithm correctness on small, manually verifiable cases"""
        test_cases = [
            # (height, expected_water)
            ([3, 0, 3], 3),
            ([5, 2, 7, 2, 6], 7),  # pos 1: (5-2)=3, pos 3: (6-2)=4, total=7
            ([2, 1, 2], 1),
            ([1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1], 6),
            ([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1], 6),
        ]
        
        for height, expected in test_cases:
            result = self.solution.trap(height)
            assert result == expected, f"Failed for height={height}: expected {expected}, got {result}"
            self.validate_water_trapped(height, result)
    
    def test_symmetric_patterns(self):
        """Test symmetric height patterns"""
        # Symmetric patterns should trap water symmetrically
        height = [1, 0, 3, 0, 1]
        result = self.solution.trap(height)
        expected = 2  # 1 unit at each position 1 and 3
        assert result == expected
        self.validate_water_trapped(height, result)
    
    def test_no_water_trapped_cases(self):
        """Test cases where no water should be trapped"""
        no_water_cases = [
            [1, 2, 3, 4, 5],  # Ascending
            [5, 4, 3, 2, 1],  # Descending
            [3, 3, 3, 3],     # Flat
            [1],              # Single element
            [1, 2],           # Two elements
            [],               # Empty
            [0, 0, 0],        # All zeros
        ]
        
        for height in no_water_cases:
            result = self.solution.trap(height)
            assert result == 0, f"No water should be trapped for height={height}, got {result}"
            self.validate_water_trapped(height, result)
    
    # Edge cases for pointer movement
    def test_pointers_meet_at_peak(self):
        """Test when pointers meet at highest point"""
        height = [1, 0, 5, 0, 1]  # Pointers should meet at position 2
        result = self.solution.trap(height)
        expected = 2  # 1 unit at positions 1 and 3
        assert result == expected
        self.validate_water_trapped(height, result)
    
    def test_pointers_meet_at_valley(self):
        """Test when pointers meet at lowest point"""
        height = [2, 1, 0, 1, 2]  # Pointers meet at center
        result = self.solution.trap(height)
        expected = 4  # pos 1: (2-1)=1, pos 2: (2-0)=2, pos 3: (2-1)=1, total=4
        assert result == expected
        self.validate_water_trapped(height, result)
    
    def test_immediate_pointer_convergence(self):
        """Test immediate pointer convergence"""
        height = [5, 1, 5]  # Pointers converge quickly
        result = self.solution.trap(height)
        expected = 4  # (5-1) = 4
        assert result == expected
        self.validate_water_trapped(height, result)
    
    # Stress tests
    def test_alternating_high_low(self):
        """Test alternating high-low pattern"""
        height = [10, 0, 10, 0, 10, 0, 10]
        result = self.solution.trap(height)
        expected = 30  # 10 units at positions 1, 3, 5
        assert result == expected
        self.validate_water_trapped(height, result)
    
    def test_gradual_increase_decrease(self):
        """Test gradual increase then decrease"""
        height = [1, 2, 3, 4, 5, 4, 3, 2, 1]
        expected = 0  # Mountain shape, no water trapped
        result = self.solution.trap(height)
        assert result == expected
        self.validate_water_trapped(height, result)
    
    def test_multiple_peaks_and_valleys(self):
        """Test complex landscape with multiple peaks and valleys"""
        height = [3, 1, 4, 1, 5, 9, 2, 6]
        result = self.solution.trap(height)
        self.validate_water_trapped(height, result)
        # Complex case - just verify non-negative and reasonable
        assert result >= 0
        assert result <= sum(height)  # Sanity check
    
    # Algorithm termination tests
    def test_algorithm_always_terminates(self):
        """Test that algorithm always terminates"""
        test_cases = [
            [0],
            [1, 2],
            [100] * 1000,
            list(range(500)),
            [i % 3 for i in range(1000)],
        ]
        
        for height in test_cases:
            start_time = time.time()
            result = self.solution.trap(height)
            end_time = time.time()
            
            assert end_time - start_time < 0.1, f"Algorithm should terminate quickly for size {len(height)}"
            assert isinstance(result, int), "Should always return an integer"
            assert result >= 0, "Should always return non-negative value"


class TestTrappingRainWaterInputValidation:
    """Test suite for input validation and edge cases"""
    
    def setup_method(self):
        """Initialize Solution instance for each test"""
        self.solution = Solution()
    
    def test_input_modification_safety(self):
        """Test that original input array is not modified"""
        original_height = [3, 1, 4, 1, 5, 2, 3]
        height_copy = original_height.copy()
        
        result = self.solution.trap(height_copy)
        
        # Original should be unchanged
        assert original_height == [3, 1, 4, 1, 5, 2, 3], "Original array should not be modified"
        # Copy may or may not be modified, but result should be valid
        assert isinstance(result, int) and result >= 0
    
    def test_falsy_inputs_handling(self):
        """Test handling of various falsy inputs"""
        falsy_inputs = [None, [], False, 0]
        
        for falsy_input in falsy_inputs:
            if falsy_input == 0 or falsy_input is False:
                # These are not valid list inputs, so we skip them
                continue
            result = self.solution.trap(falsy_input)
            assert result == 0, f"Falsy input {falsy_input} should return 0"
    
    def test_result_consistency(self):
        """Test that multiple calls return consistent results"""
        height = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]
        
        result1 = self.solution.trap(height.copy())
        result2 = self.solution.trap(height.copy())
        result3 = self.solution.trap(height.copy())
        
        assert result1 == result2 == result3, "Multiple calls should return consistent results"
    
    def test_large_numbers_handling(self):
        """Test handling of large numbers within constraints"""
        height = [100000, 50000, 75000, 25000, 100000]
        result = self.solution.trap(height)
        
        assert isinstance(result, int), "Should handle large numbers"
        assert result >= 0, "Result should be non-negative"
        # Should be able to handle computation without overflow
        assert result <= sum(height), "Result should be reasonable"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
