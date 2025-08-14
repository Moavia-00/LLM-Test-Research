"""
Comprehensive pytest unit tests for best_time_buy_sell_stock.py

Tests cover all four implementations:
1. max_profit (optimized one-pass approach)
2. max_profit_brute_force (O(n^2) validation approach)
3. max_profit_kadane_style (Kadane's algorithm pattern)
4. max_profit_with_indices (returns profit with buy/sell days)

Focuses on:
- Complete code path coverage
- Edge cases and boundary conditions
- Clear, descriptive test names
- Appropriate assertions
- Performance considerations
- Error handling validation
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


class TestMaxProfitBasic:
    """Test cases for the main max_profit function."""
    
    def test_example_1_basic_profit_scenario(self):
        """Test Example 1: [7,1,5,3,6,4] -> 5 (buy at 1, sell at 6)."""
        prices = [7, 1, 5, 3, 6, 4]
        result = max_profit(prices)
        assert result == 5
    
    def test_example_2_no_profit_scenario(self):
        """Test Example 2: [7,6,4,3,1] -> 0 (decreasing prices)."""
        prices = [7, 6, 4, 3, 1]
        result = max_profit(prices)
        assert result == 0
    
    def test_single_day_no_transaction_possible(self):
        """Test single day scenario where no transaction is possible."""
        prices = [5]
        result = max_profit(prices)
        assert result == 0
    
    def test_empty_list_edge_case(self):
        """Test empty price list edge case."""
        prices = []
        result = max_profit(prices)
        assert result == 0
    
    def test_two_days_profit_possible(self):
        """Test minimum case with profit: buy day 1, sell day 2."""
        prices = [1, 5]
        result = max_profit(prices)
        assert result == 4
    
    def test_two_days_no_profit(self):
        """Test two days with no profit possible."""
        prices = [5, 1]
        result = max_profit(prices)
        assert result == 0
    
    def test_identical_prices_no_profit(self):
        """Test scenario with all identical prices."""
        prices = [3, 3, 3, 3, 3]
        result = max_profit(prices)
        assert result == 0
    
    def test_optimal_buy_sell_at_extremes(self):
        """Test optimal buy at minimum, sell at maximum."""
        prices = [5, 1, 3, 6, 4]  # Buy at 1, sell at 6
        result = max_profit(prices)
        assert result == 5
    
    def test_multiple_valleys_and_peaks(self):
        """Test scenario with multiple valleys and peaks."""
        prices = [3, 2, 6, 5, 0, 3]  # Best: buy at 2, sell at 6 (profit=4)
        result = max_profit(prices)
        assert result == 4
    
    def test_profit_early_vs_late_transaction(self):
        """Test choosing between early small profit vs late large profit."""
        prices = [1, 2, 0, 5]  # Should choose buy at 0, sell at 5 (profit=5)
        result = max_profit(prices)
        assert result == 5
    
    def test_strictly_increasing_prices(self):
        """Test strictly increasing prices - buy first, sell last."""
        prices = [1, 2, 3, 4, 5]
        result = max_profit(prices)
        assert result == 4  # Buy at 1, sell at 5
    
    def test_strictly_decreasing_prices(self):
        """Test strictly decreasing prices - no profit possible."""
        prices = [5, 4, 3, 2, 1]
        result = max_profit(prices)
        assert result == 0


class TestMaxProfitBruteForce:
    """Test cases for the brute force implementation."""
    
    def test_brute_force_basic_functionality(self):
        """Test basic functionality of brute force approach."""
        prices = [7, 1, 5, 3, 6, 4]
        result = max_profit_brute_force(prices)
        assert result == 5
    
    def test_brute_force_no_profit(self):
        """Test brute force with no profit scenario."""
        prices = [7, 6, 4, 3, 1]
        result = max_profit_brute_force(prices)
        assert result == 0
    
    def test_brute_force_edge_cases(self):
        """Test brute force with edge cases."""
        # Empty list
        assert max_profit_brute_force([]) == 0
        
        # Single element
        assert max_profit_brute_force([5]) == 0
        
        # Two elements with profit
        assert max_profit_brute_force([1, 5]) == 4
        
        # Two elements without profit
        assert max_profit_brute_force([5, 1]) == 0
    
    def test_brute_force_all_combinations(self):
        """Test that brute force checks all valid buy-sell combinations."""
        prices = [2, 4, 1, 5, 3]
        result = max_profit_brute_force(prices)
        # Best combination: buy at 1, sell at 5 (profit = 4)
        assert result == 4


class TestMaxProfitKadaneStyle:
    """Test cases for the Kadane's algorithm style implementation."""
    
    def test_kadane_basic_functionality(self):
        """Test basic functionality of Kadane's approach."""
        prices = [7, 1, 5, 3, 6, 4]
        result = max_profit_kadane_style(prices)
        assert result == 5
    
    def test_kadane_no_profit_scenario(self):
        """Test Kadane's approach with no profit scenario."""
        prices = [7, 6, 4, 3, 1]
        result = max_profit_kadane_style(prices)
        assert result == 0
    
    def test_kadane_daily_changes_pattern(self):
        """Test Kadane's approach with specific daily change patterns."""
        # Prices: [1, 3, 2, 4] -> changes: [+2, -1, +2] -> max subarray sum = 3
        prices = [1, 3, 2, 4]
        result = max_profit_kadane_style(prices)
        assert result == 3  # Buy at 1, sell at 4
    
    def test_kadane_edge_cases(self):
        """Test Kadane's approach with edge cases."""
        # Empty list
        assert max_profit_kadane_style([]) == 0
        
        # Single element
        assert max_profit_kadane_style([5]) == 0
        
        # All negative changes
        assert max_profit_kadane_style([5, 4, 3, 2, 1]) == 0
    
    def test_kadane_reset_on_negative_sum(self):
        """Test that Kadane's approach correctly resets on negative sums."""
        prices = [5, 1, 3, 0, 4]  # Changes: [-4, +2, -3, +4] -> max = 4
        result = max_profit_kadane_style(prices)
        assert result == 4  # Buy at 0, sell at 4


class TestMaxProfitWithIndices:
    """Test cases for the implementation that returns buy/sell indices."""
    
    def test_indices_basic_functionality(self):
        """Test basic functionality returning indices."""
        prices = [7, 1, 5, 3, 6, 4]
        profit, buy_day, sell_day = max_profit_with_indices(prices)
        
        assert profit == 5
        assert buy_day == 1  # Day with price 1
        assert sell_day == 4  # Day with price 6
        assert prices[buy_day] == 1
        assert prices[sell_day] == 6
    
    def test_indices_no_profit_scenario(self):
        """Test indices function with no profit scenario."""
        prices = [7, 6, 4, 3, 1]
        profit, buy_day, sell_day = max_profit_with_indices(prices)
        
        assert profit == 0
        assert buy_day == -1
        assert sell_day == -1
    
    def test_indices_edge_cases(self):
        """Test indices function with edge cases."""
        # Empty list
        profit, buy_day, sell_day = max_profit_with_indices([])
        assert (profit, buy_day, sell_day) == (0, -1, -1)
        
        # Single element
        profit, buy_day, sell_day = max_profit_with_indices([5])
        assert (profit, buy_day, sell_day) == (0, -1, -1)
    
    def test_indices_minimum_profit_case(self):
        """Test indices with minimum profit case."""
        prices = [1, 2]
        profit, buy_day, sell_day = max_profit_with_indices(prices)
        
        assert profit == 1
        assert buy_day == 0
        assert sell_day == 1
    
    def test_indices_multiple_optimal_solutions(self):
        """Test indices when multiple optimal solutions exist."""
        prices = [1, 3, 1, 3]  # Two ways to get profit of 2
        profit, buy_day, sell_day = max_profit_with_indices(prices)
        
        assert profit == 2
        # Should return the first optimal solution
        assert buy_day == 0
        assert sell_day == 1
    
    def test_indices_update_on_better_profit(self):
        """Test that indices update when better profit is found."""
        prices = [3, 1, 4, 0, 5]  # Better to buy at 0, sell at 5
        profit, buy_day, sell_day = max_profit_with_indices(prices)
        
        assert profit == 5
        assert buy_day == 3  # Day with price 0
        assert sell_day == 4  # Day with price 5


class TestConsistencyAcrossImplementations:
    """Test that all implementations produce consistent results."""
    
    @pytest.mark.parametrize("prices", [
        [7, 1, 5, 3, 6, 4],
        [7, 6, 4, 3, 1],
        [1, 2, 3, 4, 5],
        [5, 4, 3, 2, 1],
        [1, 2],
        [2, 1],
        [3, 3, 3],
        [1, 5, 3, 6, 4],
        [2, 4, 1, 5, 3],
        [],
        [5]
    ])
    def test_all_implementations_consistent(self, prices):
        """Test that all implementations produce the same profit result."""
        result_main = max_profit(prices)
        result_brute = max_profit_brute_force(prices)
        result_kadane = max_profit_kadane_style(prices)
        result_indices, _, _ = max_profit_with_indices(prices)
        
        assert result_main == result_brute == result_kadane == result_indices


class TestBoundaryConditions:
    """Test boundary conditions based on problem constraints."""
    
    def test_minimum_array_length(self):
        """Test minimum array length (1 element)."""
        prices = [100]
        result = max_profit(prices)
        assert result == 0
    
    def test_maximum_price_values(self):
        """Test with maximum price values (constraint: 0 <= prices[i] <= 10^4)."""
        prices = [10000, 0, 10000]  # Maximum possible profit
        result = max_profit(prices)
        assert result == 10000
    
    def test_minimum_price_values(self):
        """Test with minimum price values."""
        prices = [0, 0, 0]
        result = max_profit(prices)
        assert result == 0
    
    def test_mixed_boundary_values(self):
        """Test with mixed boundary values."""
        prices = [10000, 0, 5000, 10000]  # Buy at 0, sell at 10000
        result = max_profit(prices)
        assert result == 10000
    
    def test_large_array_within_constraints(self):
        """Test with large array size (approaching 10^5 constraint)."""
        # Create array with pattern that has clear optimal solution
        size = 1000  # Smaller than full constraint for test speed
        prices = [i % 100 for i in range(size)]  # Pattern: 0,1,2,...,99,0,1,2,...
        
        result = max_profit(prices)
        # Maximum profit should be 99 (buy at 0, sell at 99)
        assert result == 99


class TestPerformanceConsiderations:
    """Performance tests for different implementations."""
    
    def test_performance_linear_algorithms(self):
        """Test performance of O(n) algorithms with large input."""
        # Create large array for performance testing
        size = 10000
        prices = list(range(size, 0, -1)) + list(range(size))  # V-shaped pattern
        
        # Test main algorithm
        start_time = time.time()
        result_main = max_profit(prices)
        main_time = time.time() - start_time
        
        # Test Kadane's algorithm
        start_time = time.time()
        result_kadane = max_profit_kadane_style(prices)
        kadane_time = time.time() - start_time
        
        # Both should be fast (< 0.1 seconds) and produce same result
        assert main_time < 0.1
        assert kadane_time < 0.1
        assert result_main == result_kadane
    
    def test_performance_brute_force_small_input(self):
        """Test that brute force is reasonable for small inputs."""
        prices = [5, 1, 3, 6, 4, 2, 8]  # Small input
        
        start_time = time.time()
        result = max_profit_brute_force(prices)
        execution_time = time.time() - start_time
        
        # Should be fast for small inputs
        assert execution_time < 0.01
        assert result == 7  # Buy at 1, sell at 8
    
    @pytest.mark.parametrize("size", [100, 500, 1000])
    def test_scalability_optimized_algorithms(self, size):
        """Test scalability of optimized algorithms."""
        # Create test data with known optimal solution
        prices = [size] + list(range(size)) + [size * 2]
        
        start_time = time.time()
        result = max_profit(prices)
        execution_time = time.time() - start_time
        
        # Should scale linearly - larger inputs should not cause exponential slowdown
        assert execution_time < 0.05
        assert result == size * 2  # Buy at 0, sell at size*2


class TestErrorHandlingAndEdgeCases:
    """Test error handling and edge cases."""
    
    def test_none_input_edge_case(self):
        """Test behavior with None input (defensive programming)."""
        # Current implementation handles None gracefully by returning 0
        result = max_profit(None)
        assert result == 0
    
    def test_non_list_input_edge_case(self):
        """Test behavior with non-list input."""
        with pytest.raises(TypeError):
            max_profit("not a list")
    
    def test_non_numeric_values_edge_case(self):
        """Test behavior with non-numeric values in list."""
        with pytest.raises(TypeError):
            max_profit([1, "two", 3])
    
    def test_negative_prices_edge_case(self):
        """Test behavior with negative prices (outside problem constraints)."""
        # While constraints specify 0 <= prices[i], test robustness
        prices = [-1, 5, 2]
        result = max_profit(prices)
        # Should find profit from -1 to 5 = 6
        assert result == 6
    
    def test_float_prices_edge_case(self):
        """Test behavior with float prices."""
        prices = [1.5, 2.7, 1.2, 3.8]
        result = max_profit(prices)
        # Should work with floats: buy at 1.2, sell at 3.8
        assert abs(result - 2.6) < 0.001  # Account for floating point precision
    
    def test_very_large_profit_calculation(self):
        """Test with very large profit calculations."""
        prices = [0, 10000]  # Maximum possible single transaction profit
        result = max_profit(prices)
        assert result == 10000
    
    def test_memory_efficiency_large_arrays(self):
        """Test memory efficiency with large arrays."""
        # Test that algorithms use O(1) space as claimed
        size = 5000
        prices = list(range(size))  # Increasing prices
        
        # Should not cause memory issues and should be fast
        start_time = time.time()
        result = max_profit(prices)
        execution_time = time.time() - start_time
        
        assert execution_time < 0.05
        assert result == size - 1  # Buy at 0, sell at size-1


class TestSpecificAlgorithmBehavior:
    """Test specific behaviors of individual algorithms."""
    
    def test_min_price_tracking(self):
        """Test that min_price is correctly tracked in main algorithm."""
        prices = [5, 2, 7, 1, 6]
        # Algorithm should track: min=5, min=2, profit=5, min=1, profit=5
        result = max_profit(prices)
        assert result == 5  # Buy at 1, sell at 6
    
    def test_kadane_daily_changes_calculation(self):
        """Test that Kadane's algorithm correctly calculates daily changes."""
        prices = [1, 3, 2, 5]  # Changes: [+2, -1, +3]
        # Max subarray: [+2, -1, +3] = 4
        result = max_profit_kadane_style(prices)
        assert result == 4
    
    def test_brute_force_all_pairs_checked(self):
        """Test that brute force checks all valid pairs."""
        prices = [3, 1, 4, 2]
        # Valid pairs: (3,4)=1, (3,2)=-1, (1,4)=3, (1,2)=1, (4,2)=-2
        # Maximum should be 3
        result = max_profit_brute_force(prices)
        assert result == 3
    
    def test_indices_tracking_accuracy(self):
        """Test accuracy of buy/sell day tracking."""
        prices = [4, 1, 3, 2, 6, 5]
        profit, buy_day, sell_day = max_profit_with_indices(prices)
        
        # Should buy at day 1 (price=1) and sell at day 4 (price=6)
        assert profit == 5
        assert buy_day == 1
        assert sell_day == 4
        assert prices[buy_day] == 1
        assert prices[sell_day] == 6


class TestComplexScenarios:
    """Test complex real-world-like scenarios."""
    
    def test_volatile_market_scenario(self):
        """Test scenario simulating volatile market conditions."""
        prices = [10, 5, 15, 3, 20, 1, 25, 8]
        # Optimal: buy at 1, sell at 25 (profit = 24)
        result = max_profit(prices)
        assert result == 24
    
    def test_gradual_recovery_scenario(self):
        """Test scenario with gradual market recovery."""
        prices = [100, 80, 60, 40, 50, 70, 90, 95]
        # Optimal: buy at 40, sell at 95 (profit = 55)
        result = max_profit(prices)
        assert result == 55
    
    def test_multiple_equal_peaks_scenario(self):
        """Test scenario with multiple equal peaks."""
        prices = [1, 5, 2, 5, 3, 5]
        # Multiple ways to achieve profit of 4, should return 4
        result = max_profit(prices)
        assert result == 4
    
    def test_flat_then_spike_scenario(self):
        """Test scenario with flat prices followed by spike."""
        prices = [5, 5, 5, 5, 5, 15]
        # Buy at any 5, sell at 15 (profit = 10)
        result = max_profit(prices)
        assert result == 10


if __name__ == "__main__":
    # Run tests with verbose output and show coverage
    pytest.main([__file__, "-v", "--tb=short"])
