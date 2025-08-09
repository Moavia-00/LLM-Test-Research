"""
Comprehensive pytest unit tests for best_time_buy_sell_stock.py

Tests cover:
- All code paths and branches
- Edge cases and boundary conditions
- Performance considerations
- Error handling validation
- Cross-validation between different implementations
"""

import pytest
import time
from typing import List
from leetcode_problems.best_time_buy_sell_stock import (
    max_profit,
    max_profit_brute_force,
    max_profit_kadane_style,
    max_profit_with_indices
)


class TestMaxProfit:
    """Test cases for the main max_profit function."""
    
    def test_basic_profit_case(self):
        """Test basic case with clear buy-sell opportunity."""
        prices = [7, 1, 5, 3, 6, 4]
        assert max_profit(prices) == 5  # Buy at 1, sell at 6
    
    def test_no_profit_decreasing_prices(self):
        """Test case where prices only decrease."""
        prices = [7, 6, 4, 3, 1]
        assert max_profit(prices) == 0
    
    def test_single_element(self):
        """Test edge case with single price."""
        prices = [5]
        assert max_profit(prices) == 0
    
    def test_empty_list(self):
        """Test edge case with empty price list."""
        prices = []
        assert max_profit(prices) == 0
    
    def test_two_elements_profit(self):
        """Test minimum valid case with profit."""
        prices = [1, 5]
        assert max_profit(prices) == 4
    
    def test_two_elements_no_profit(self):
        """Test minimum valid case with no profit."""
        prices = [5, 1]
        assert max_profit(prices) == 0
    
    def test_all_same_prices(self):
        """Test case where all prices are identical."""
        prices = [3, 3, 3, 3, 3]
        assert max_profit(prices) == 0
    
    def test_increasing_prices(self):
        """Test case with strictly increasing prices."""
        prices = [1, 2, 3, 4, 5]
        assert max_profit(prices) == 4  # Buy at 1, sell at 5
    
    def test_v_shaped_prices(self):
        """Test V-shaped price pattern."""
        prices = [5, 3, 1, 4, 6]
        assert max_profit(prices) == 5  # Buy at 1, sell at 6
    
    def test_multiple_peaks(self):
        """Test case with multiple local maxima."""
        prices = [1, 5, 2, 6, 3, 7]
        assert max_profit(prices) == 6  # Buy at 1, sell at 7
    
    def test_zero_prices(self):
        """Test case with zero prices."""
        prices = [0, 1, 0, 2, 0]
        assert max_profit(prices) == 2  # Buy at 0, sell at 2
    
    def test_large_numbers(self):
        """Test case with maximum constraint values."""
        prices = [10000, 1, 10000]
        assert max_profit(prices) == 9999


class TestMaxProfitBruteForce:
    """Test cases for brute force implementation."""
    
    def test_brute_force_basic(self):
        """Test brute force with basic case."""
        prices = [7, 1, 5, 3, 6, 4]
        assert max_profit_brute_force(prices) == 5
    
    def test_brute_force_no_profit(self):
        """Test brute force with no profit case."""
        prices = [7, 6, 4, 3, 1]
        assert max_profit_brute_force(prices) == 0
    
    def test_brute_force_edge_cases(self):
        """Test brute force with edge cases."""
        assert max_profit_brute_force([]) == 0
        assert max_profit_brute_force([5]) == 0
        assert max_profit_brute_force([1, 5]) == 4


class TestMaxProfitKadaneStyle:
    """Test cases for Kadane's algorithm style implementation."""
    
    def test_kadane_basic(self):
        """Test Kadane style with basic case."""
        prices = [7, 1, 5, 3, 6, 4]
        assert max_profit_kadane_style(prices) == 5
    
    def test_kadane_no_profit(self):
        """Test Kadane style with no profit case."""
        prices = [7, 6, 4, 3, 1]
        assert max_profit_kadane_style(prices) == 0
    
    def test_kadane_edge_cases(self):
        """Test Kadane style with edge cases."""
        assert max_profit_kadane_style([]) == 0
        assert max_profit_kadane_style([5]) == 0
        assert max_profit_kadane_style([1, 5]) == 4


class TestMaxProfitWithIndices:
    """Test cases for implementation that returns indices."""
    
    def test_with_indices_basic(self):
        """Test indices version with basic case."""
        prices = [7, 1, 5, 3, 6, 4]
        profit, buy_day, sell_day = max_profit_with_indices(prices)
        assert profit == 5
        assert buy_day == 1  # Index of price 1
        assert sell_day == 4  # Index of price 6
    
    def test_with_indices_no_profit(self):
        """Test indices version with no profit case."""
        prices = [7, 6, 4, 3, 1]
        profit, buy_day, sell_day = max_profit_with_indices(prices)
        assert profit == 0
        assert buy_day == -1
        assert sell_day == -1
    
    def test_with_indices_edge_cases(self):
        """Test indices version with edge cases."""
        # Empty list
        profit, buy_day, sell_day = max_profit_with_indices([])
        assert (profit, buy_day, sell_day) == (0, -1, -1)
        
        # Single element
        profit, buy_day, sell_day = max_profit_with_indices([5])
        assert (profit, buy_day, sell_day) == (0, -1, -1)
        
        # Two elements with profit
        profit, buy_day, sell_day = max_profit_with_indices([1, 5])
        assert profit == 4
        assert buy_day == 0
        assert sell_day == 1


class TestCrossValidation:
    """Cross-validate all implementations produce same results."""
    
    @pytest.mark.parametrize("prices", [
        [7, 1, 5, 3, 6, 4],
        [7, 6, 4, 3, 1],
        [1, 2, 3, 4, 5],
        [5, 4, 3, 2, 1],
        [1, 5, 2, 6, 3, 7],
        [3, 3, 3, 3],
        [1, 2],
        [2, 1],
        [],
        [5]
    ])
    def test_all_implementations_agree(self, prices):
        """Verify all implementations return same result."""
        result1 = max_profit(prices)
        result2 = max_profit_brute_force(prices)
        result3 = max_profit_kadane_style(prices)
        result4 = max_profit_with_indices(prices)[0]
        
        assert result1 == result2 == result3 == result4


class TestErrorHandling:
    """Test error handling and input validation."""
    
    def test_none_input(self):
        """Test handling of None input."""
        assert max_profit(None) == 0
        assert max_profit_brute_force(None) == 0
        assert max_profit_kadane_style(None) == 0
        assert max_profit_with_indices(None) == (0, -1, -1)
    
    def test_negative_prices(self):
        """Test handling of negative prices (edge case)."""
        # While constraints say prices >= 0, test robustness
        prices = [-1, -2, -3]
        result = max_profit(prices)
        assert result >= 0  # Should not return negative profit


class TestPerformance:
    """Performance tests for large inputs."""
    
    def test_large_input_performance(self):
        """Test performance with large input (10^5 elements)."""
        # Create large test case
        prices = list(range(100000, 0, -1)) + list(range(1, 100001))
        
        # Test main implementation
        start_time = time.time()
        result = max_profit(prices)
        end_time = time.time()
        
        assert result == 99999  # Buy at 1, sell at 100000
        assert end_time - start_time < 1.0  # Should complete in under 1 second
    
    def test_worst_case_performance(self):
        """Test performance with worst-case scenario."""
        # Decreasing prices - worst case for profit but should still be fast
        prices = list(range(10000, 0, -1))
        
        start_time = time.time()
        result = max_profit(prices)
        end_time = time.time()
        
        assert result == 0
        assert end_time - start_time < 0.1  # Should be very fast
    
    def test_brute_force_performance_limit(self):
        """Test that brute force is slower on larger inputs."""
        # Small input where brute force is acceptable
        prices = list(range(1000, 0, -1))
        
        # Time both implementations
        start_time = time.time()
        result1 = max_profit(prices)
        optimal_time = time.time() - start_time
        
        start_time = time.time()
        result2 = max_profit_brute_force(prices)
        brute_force_time = time.time() - start_time
        
        assert result1 == result2 == 0
        # Brute force should be significantly slower
        assert brute_force_time > optimal_time * 10


class TestBoundaryConditions:
    """Test boundary conditions and constraints."""
    
    def test_minimum_constraint_values(self):
        """Test minimum values per constraints."""
        # Minimum length (1 element)
        assert max_profit([0]) == 0
        assert max_profit([10000]) == 0
        
        # Minimum prices (0)
        assert max_profit([0, 0]) == 0
        assert max_profit([0, 1]) == 1
    
    def test_maximum_constraint_values(self):
        """Test maximum values per constraints."""
        # Maximum price (10^4)
        assert max_profit([0, 10000]) == 10000
        assert max_profit([10000, 0]) == 0
    
    def test_maximum_length_simulation(self):
        """Simulate maximum length constraint (10^5)."""
        # Create pattern that ensures we test the algorithm thoroughly
        prices = [1] * 50000 + [2] * 50000
        result = max_profit(prices)
        assert result == 1  # Buy at 1, sell at 2


class TestSpecialCases:
    """Test special cases and patterns."""
    
    def test_alternating_pattern(self):
        """Test alternating high-low pattern."""
        prices = [1, 10, 1, 10, 1, 10]
        assert max_profit(prices) == 9  # Buy at first 1, sell at any 10
    
    def test_plateau_pattern(self):
        """Test plateau patterns."""
        prices = [1, 1, 1, 5, 5, 5, 1, 1]
        assert max_profit(prices) == 4  # Buy at 1, sell at 5
    
    def test_single_spike(self):
        """Test single price spike."""
        prices = [5, 5, 10, 5, 5]
        assert max_profit(prices) == 5  # Buy at 5, sell at 10
    
    def test_late_minimum(self):
        """Test case where minimum comes late."""
        prices = [10, 8, 6, 4, 2, 1, 3]
        assert max_profit(prices) == 2  # Buy at 1, sell at 3


if __name__ == "__main__":
    pytest.main([__file__, "-v"])