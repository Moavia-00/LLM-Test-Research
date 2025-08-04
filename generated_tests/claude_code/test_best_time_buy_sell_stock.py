"""
Comprehensive pytest unit tests for best_time_buy_sell_stock.py

Tests cover:
- All four implementations (optimal, brute force, kadane style, with indices)
- Edge cases and boundary conditions
- Performance considerations
- Error handling validation
- Complete code path coverage
"""

import pytest
import time
import random
from typing import List, Tuple
from leetcode_problems.best_time_buy_sell_stock import (
    max_profit,
    max_profit_brute_force, 
    max_profit_kadane_style,
    max_profit_with_indices
)


class TestMaxProfit:
    """Test suite for all max_profit implementations."""
    
    @pytest.fixture(params=[
        max_profit,
        max_profit_brute_force,
        max_profit_kadane_style
    ])
    def profit_function(self, request):
        """Parameterized fixture to test the three main implementations."""
        return request.param
    
    def test_example_case_1(self, profit_function):
        """Test the first example from problem description."""
        # Buy at 1, sell at 6, profit = 5
        prices = [7, 1, 5, 3, 6, 4]
        assert profit_function(prices) == 5
    
    def test_example_case_2(self, profit_function):
        """Test the second example - decreasing prices."""
        # No profit possible
        prices = [7, 6, 4, 3, 1]
        assert profit_function(prices) == 0
    
    def test_empty_array(self, profit_function):
        """Test with empty price array."""
        assert profit_function([]) == 0
        assert profit_function(None) == 0 if profit_function.__name__ != 'max_profit_brute_force' else True
    
    def test_single_price(self, profit_function):
        """Test with single price (no transaction possible)."""
        assert profit_function([5]) == 0
        assert profit_function([0]) == 0
        assert profit_function([10000]) == 0
    
    def test_two_prices_profit(self, profit_function):
        """Test with two prices where profit is possible."""
        assert profit_function([1, 5]) == 4
        assert profit_function([3, 8]) == 5
        assert profit_function([0, 10000]) == 10000
    
    def test_two_prices_no_profit(self, profit_function):
        """Test with two prices where no profit is possible."""
        assert profit_function([5, 1]) == 0
        assert profit_function([10, 3]) == 0
        assert profit_function([7, 7]) == 0
    
    def test_all_same_prices(self, profit_function):
        """Test with all identical prices."""
        assert profit_function([5, 5, 5, 5]) == 0
        assert profit_function([0, 0, 0]) == 0
        assert profit_function([10000] * 10) == 0
    
    def test_strictly_increasing_prices(self, profit_function):
        """Test with strictly increasing prices."""
        # Buy at first day, sell at last day
        prices = [1, 2, 3, 4, 5]
        assert profit_function(prices) == 4  # 5 - 1
        
        prices = [1, 3, 5, 7, 9]
        assert profit_function(prices) == 8  # 9 - 1
    
    def test_strictly_decreasing_prices(self, profit_function):
        """Test with strictly decreasing prices."""
        assert profit_function([9, 7, 5, 3, 1]) == 0
        assert profit_function([100, 50, 25, 10, 1]) == 0
    
    def test_valley_pattern(self, profit_function):
        """Test prices that form a valley (high-low-high)."""
        # Buy at valley, sell at peak
        prices = [10, 2, 15]
        assert profit_function(prices) == 13  # 15 - 2
        
        prices = [5, 1, 3, 0, 4]
        assert profit_function(prices) == 4  # 4 - 0
    
    def test_peak_pattern(self, profit_function):
        """Test prices that form a peak (low-high-low)."""
        prices = [1, 10, 2]
        assert profit_function(prices) == 9  # 10 - 1
        
        prices = [3, 15, 8, 1]
        assert profit_function(prices) == 12  # 15 - 3
    
    def test_multiple_peaks_valleys(self, profit_function):
        """Test complex pattern with multiple peaks and valleys."""
        # Should find global maximum profit
        prices = [3, 3, 5, 0, 0, 3, 1, 4]
        assert profit_function(prices) == 4  # 4 - 0
        
        prices = [1, 2, 4, 2, 5, 7, 2, 4, 9, 0]
        assert profit_function(prices) == 8  # 9 - 1
    
    def test_late_minimum_early_maximum(self, profit_function):
        """Test case where minimum comes after maximum."""
        # Cannot buy after selling
        prices = [7, 10, 1, 15]
        assert profit_function(prices) == 14  # 15 - 1 (not 10 - 1)
    
    def test_boundary_price_values(self, profit_function):
        """Test with boundary values from constraints."""
        # Minimum price values
        assert profit_function([0, 0]) == 0
        assert profit_function([0, 1]) == 1
        
        # Maximum price values  
        assert profit_function([10000, 10000]) == 0
        assert profit_function([9999, 10000]) == 1
        
        # Mix of min and max
        assert profit_function([0, 10000]) == 10000
    
    def test_alternating_pattern(self, profit_function):
        """Test alternating high-low pattern."""
        prices = [10, 1, 10, 1, 10]
        assert profit_function(prices) == 9  # 10 - 1
        
        prices = [1, 10, 1, 10, 1]
        assert profit_function(prices) == 9  # 10 - 1
    
    def test_gradual_increase_with_dips(self, profit_function):
        """Test overall increasing trend with temporary dips."""
        prices = [1, 3, 2, 5, 4, 7, 6, 9]
        assert profit_function(prices) == 8  # 9 - 1
    
    def test_long_flat_periods(self, profit_function):
        """Test with long periods of identical prices."""
        prices = [5, 5, 5, 1, 1, 1, 8, 8, 8]
        assert profit_function(prices) == 7  # 8 - 1
    
    def test_profit_at_end(self, profit_function):
        """Test where maximum profit occurs at the very end."""
        prices = [5, 4, 3, 2, 1, 10]
        assert profit_function(prices) == 9  # 10 - 1
    
    def test_profit_at_beginning(self, profit_function):
        """Test where maximum profit occurs early."""
        prices = [1, 10, 9, 8, 7, 6]
        assert profit_function(prices) == 9  # 10 - 1


class TestMaxProfitWithIndices:
    """Test suite specifically for max_profit_with_indices function."""
    
    def test_basic_functionality(self):
        """Test basic functionality of indices tracking."""
        prices = [7, 1, 5, 3, 6, 4]
        profit, buy_day, sell_day = max_profit_with_indices(prices)
        assert profit == 5
        assert buy_day == 1  # day with price 1
        assert sell_day == 4  # day with price 6
    
    def test_no_profit_case(self):
        """Test indices when no profit is possible."""
        prices = [7, 6, 4, 3, 1]
        profit, buy_day, sell_day = max_profit_with_indices(prices)
        assert profit == 0
        assert buy_day == -1
        assert sell_day == -1
    
    def test_empty_array_indices(self):
        """Test indices with empty array."""
        profit, buy_day, sell_day = max_profit_with_indices([])
        assert profit == 0
        assert buy_day == -1
        assert sell_day == -1
    
    def test_single_element_indices(self):
        """Test indices with single element."""
        profit, buy_day, sell_day = max_profit_with_indices([5])
        assert profit == 0
        assert buy_day == -1
        assert sell_day == -1
    
    def test_two_elements_profit_indices(self):
        """Test indices with two elements and profit."""
        profit, buy_day, sell_day = max_profit_with_indices([1, 5])
        assert profit == 4
        assert buy_day == 0
        assert sell_day == 1
    
    def test_two_elements_no_profit_indices(self):
        """Test indices with two elements and no profit."""
        profit, buy_day, sell_day = max_profit_with_indices([5, 1])
        assert profit == 0
        assert buy_day == -1
        assert sell_day == -1
    
    def test_multiple_same_min_price(self):
        """Test indices when minimum price appears multiple times."""
        prices = [3, 1, 4, 1, 5]
        profit, buy_day, sell_day = max_profit_with_indices(prices)
        assert profit == 4  # 5 - 1
        assert buy_day == 1  # first occurrence of minimum price 1
        assert sell_day == 4  # day with price 5
    
    def test_profit_updates_correctly(self):
        """Test that indices update when better profit is found."""
        prices = [10, 2, 8, 1, 9]
        profit, buy_day, sell_day = max_profit_with_indices(prices)
        assert profit == 8  # 9 - 1 (not 8 - 2 = 6)
        assert buy_day == 3  # day with price 1
        assert sell_day == 4  # day with price 9
    
    def test_indices_correctness_complex(self):
        """Test indices correctness with complex price pattern."""
        prices = [3, 2, 6, 5, 0, 3]
        profit, buy_day, sell_day = max_profit_with_indices(prices)
        assert profit == 4  # 6 - 2
        assert buy_day == 1  # day with price 2
        assert sell_day == 2  # day with price 6


class TestEdgeCases:
    """Test edge cases and boundary conditions."""
    
    @pytest.fixture(params=[
        max_profit,
        max_profit_brute_force,
        max_profit_kadane_style
    ])
    def profit_function(self, request):
        """Parameterized fixture for edge case testing."""
        return request.param
    
    def test_maximum_array_length(self, profit_function):
        """Test with maximum allowed array length (10^5)."""
        # Skip brute force for large arrays due to O(n^2) complexity
        if profit_function.__name__ == 'max_profit_brute_force':
            pytest.skip("Skipping brute force for large arrays due to O(n^2) complexity")
        
        # Create array of length 10^5 with known result
        large_prices = [1] * 50000 + [2] * 50000
        assert profit_function(large_prices) == 1
    
    def test_all_zeros(self, profit_function):
        """Test with all zero prices."""
        assert profit_function([0] * 100) == 0
        assert profit_function([0, 0]) == 0
    
    def test_maximum_possible_profit(self, profit_function):
        """Test maximum possible profit scenario."""
        # Buy at 0, sell at 10000
        prices = [0, 10000]
        assert profit_function(prices) == 10000
        
        # More complex scenario
        prices = [0, 5000, 2000, 10000]
        assert profit_function(prices) == 10000
    
    def test_minimum_meaningful_profit(self, profit_function):
        """Test minimum meaningful profit."""
        assert profit_function([0, 1]) == 1
        assert profit_function([9999, 10000]) == 1
    
    def test_large_price_swings(self, profit_function):
        """Test with large price variations."""
        prices = [10000, 0, 5000, 1, 9999]
        assert profit_function(prices) == 9999  # 9999 - 0
    
    def test_repeated_patterns(self, profit_function):
        """Test with repeated price patterns."""
        # Use smaller patterns for brute force to avoid timeout
        if profit_function.__name__ == 'max_profit_brute_force':
            pattern = [1, 5, 3]
            repeated_prices = pattern * 100  # Smaller for brute force
        else:
            pattern = [1, 5, 3]
            repeated_prices = pattern * 1000
        assert profit_function(repeated_prices) == 4  # 5 - 1


class TestErrorHandling:
    """Test error handling and input validation."""
    
    def test_none_input(self):
        """Test behavior with None input."""
        # Most functions should handle None gracefully
        assert max_profit(None) == 0
        assert max_profit_kadane_style(None) == 0
        
        # Test with indices function
        result = max_profit_with_indices(None)
        assert result == (0, -1, -1)
    
    def test_invalid_price_types(self):
        """Test robustness with invalid price types."""
        # These tests verify the functions don't crash with unexpected input
        # In production, you might want to add explicit type checking
        
        try:
            # Test with string prices - should raise TypeError
            max_profit(['1', '2', '3'])
            assert False, "Should have raised TypeError"
        except (TypeError, AttributeError):
            pass  # Expected behavior
    
    def test_negative_prices(self):
        """Test behavior with negative prices (outside problem constraints)."""
        # While problem states prices >= 0, test robustness
        prices = [-5, -1, -3]
        # Should still work mathematically: profit = -1 - (-5) = 4
        assert max_profit(prices) == 4
        
        prices = [-10, 5]
        assert max_profit(prices) == 15  # 5 - (-10)
    
    def test_float_prices(self):
        """Test behavior with floating point prices."""
        prices = [1.5, 2.7, 1.2, 3.8]
        result = max_profit(prices)
        assert abs(result - 2.6) < 1e-10  # 3.8 - 1.2 = 2.6


class TestPerformance:
    """Performance tests for all implementations."""
    
    def create_test_array(self, size: int, pattern: str = 'random') -> List[int]:
        """Helper to create test arrays of various patterns."""
        if pattern == 'random':
            return [random.randint(0, 10000) for _ in range(size)]
        elif pattern == 'increasing':
            return list(range(size))
        elif pattern == 'decreasing':
            return list(range(size, 0, -1))
        elif pattern == 'valley':
            mid = size // 2
            return list(range(size, mid, -1)) + list(range(mid, size))
        else:
            return [1] * size
    
    @pytest.mark.performance
    def test_optimal_vs_brute_force_small(self):
        """Compare optimal and brute force on small arrays."""
        test_arrays = [
            [7, 1, 5, 3, 6, 4],
            [1, 2, 3, 4, 5],
            [5, 4, 3, 2, 1],
            self.create_test_array(50, 'random')
        ]
        
        for prices in test_arrays:
            optimal_result = max_profit(prices)
            brute_force_result = max_profit_brute_force(prices)
            kadane_result = max_profit_kadane_style(prices)
            
            # All methods should give same result
            assert optimal_result == brute_force_result == kadane_result
    
    @pytest.mark.performance
    def test_large_array_performance(self):
        """Test performance with large arrays."""
        # Test with 10^4 elements (smaller than max to keep tests fast)
        large_prices = self.create_test_array(10000, 'random')
        
        # Test optimal algorithm
        start_time = time.time()
        result_optimal = max_profit(large_prices)
        optimal_time = time.time() - start_time
        
        # Test kadane style
        start_time = time.time() 
        result_kadane = max_profit_kadane_style(large_prices)
        kadane_time = time.time() - start_time
        
        # Both should complete quickly (< 0.1 seconds)
        assert optimal_time < 0.1
        assert kadane_time < 0.1
        
        # Results should be identical
        assert result_optimal == result_kadane
    
    @pytest.mark.performance
    def test_worst_case_patterns(self):
        """Test performance on worst-case patterns."""
        # Test patterns that might stress different algorithms
        patterns = [
            ('increasing', self.create_test_array(5000, 'increasing')),
            ('decreasing', self.create_test_array(5000, 'decreasing')), 
            ('valley', self.create_test_array(5000, 'valley')),
            ('constant', self.create_test_array(5000, 'constant'))
        ]
        
        for pattern_name, prices in patterns:
            start_time = time.time()
            result = max_profit(prices)
            execution_time = time.time() - start_time
            
            # Should complete quickly regardless of pattern
            assert execution_time < 0.05, f"Too slow for {pattern_name} pattern"
            assert isinstance(result, int), f"Invalid result type for {pattern_name}"
    
    @pytest.mark.performance
    def test_memory_usage(self):
        """Test memory efficiency of implementations."""
        import gc
        
        # Test that functions don't create excessive objects
        gc.collect()
        initial_objects = len(gc.get_objects())
        
        # Process large array
        large_prices = self.create_test_array(10000, 'random')
        result = max_profit(large_prices)
        
        # Clean up
        del large_prices, result
        gc.collect()
        
        final_objects = len(gc.get_objects())
        object_growth = final_objects - initial_objects
        
        # Should not have excessive object growth (algorithms are O(1) space)
        assert object_growth < 50


class TestAlgorithmConsistency:
    """Test that all implementations produce consistent results."""
    
    def test_consistency_across_implementations(self):
        """Test that all three main implementations agree on results."""
        test_cases = [
            [],
            [5],
            [1, 5],
            [5, 1], 
            [7, 1, 5, 3, 6, 4],
            [7, 6, 4, 3, 1],
            [1, 2, 3, 4, 5],
            [5, 4, 3, 2, 1],
            [3, 3, 5, 0, 0, 3, 1, 4],
            [1] * 10,
            [0, 10000, 0, 5000],
            list(range(100)),
            list(range(100, 0, -1))
        ]
        
        for prices in test_cases:
            result1 = max_profit(prices)
            result2 = max_profit_brute_force(prices)  
            result3 = max_profit_kadane_style(prices)
            
            assert result1 == result2 == result3, f"Inconsistent results for {prices}"
    
    def test_indices_function_consistency(self):
        """Test that max_profit_with_indices profit matches other implementations."""
        test_cases = [
            [7, 1, 5, 3, 6, 4],
            [1, 5],
            [5, 1],
            [1, 2, 3, 4, 5],
            [3, 2, 6, 5, 0, 3]
        ]
        
        for prices in test_cases:
            expected_profit = max_profit(prices)
            actual_profit, buy_day, sell_day = max_profit_with_indices(prices)
            
            assert actual_profit == expected_profit
            
            # If profit > 0, indices should be valid
            if expected_profit > 0:
                assert 0 <= buy_day < len(prices)
                assert 0 <= sell_day < len(prices)
                assert buy_day < sell_day
                assert prices[sell_day] - prices[buy_day] == expected_profit
            else:
                assert buy_day == -1
                assert sell_day == -1


class TestSpecialScenarios:
    """Test special scenarios and corner cases."""
    
    @pytest.fixture(params=[
        max_profit,
        max_profit_brute_force,
        max_profit_kadane_style
    ])
    def profit_function(self, request):
        """Parameterized fixture for special scenario testing."""
        return request.param
    
    def test_identical_adjacent_prices(self, profit_function):
        """Test with many identical adjacent prices."""
        prices = [1, 1, 1, 5, 5, 5, 2, 2, 2]
        assert profit_function(prices) == 4  # 5 - 1
    
    def test_very_small_differences(self, profit_function):
        """Test with very small price differences."""
        prices = [1000, 1001, 1000, 1002]
        assert profit_function(prices) == 2  # 1002 - 1000
    
    def test_single_spike(self, profit_function):
        """Test with single price spike."""
        prices = [5, 5, 5, 10, 5, 5, 5]
        assert profit_function(prices) == 5  # 10 - 5
    
    def test_single_dip(self, profit_function):
        """Test with single price dip."""
        prices = [10, 10, 10, 5, 10, 10, 10]
        assert profit_function(prices) == 5  # 10 - 5
    
    def test_symmetrical_pattern(self, profit_function):
        """Test with symmetrical price patterns."""
        prices = [1, 5, 10, 5, 1]
        assert profit_function(prices) == 9  # 10 - 1
        
        prices = [10, 5, 1, 5, 10]
        assert profit_function(prices) == 9  # 10 - 1 (but different buy/sell days)