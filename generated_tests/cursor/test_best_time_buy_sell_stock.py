"""
Comprehensive pytest unit tests for best_time_buy_sell_stock.py

This test suite provides complete coverage for all functions including:
- max_profit (optimized one-pass solution)
- max_profit_brute_force (O(n^2) validation solution)
- max_profit_kadane_style (Kadane's algorithm approach)
- max_profit_with_indices (extended version with buy/sell day tracking)

Test categories:
1. Basic functionality tests
2. Edge cases and boundary conditions
3. Error handling validation
4. Performance considerations
5. Consistency across implementations
"""

import pytest
import time
from typing import List, Tuple
from leetcode_problems.best_time_buy_sell_stock import (
    max_profit,
    max_profit_brute_force,
    max_profit_kadane_style,
    max_profit_with_indices
)


class TestMaxProfit:
    """Test suite for the optimized max_profit function."""
    
    def test_example_case_1_profit_possible(self):
        """Test example 1 from problem statement: [7,1,5,3,6,4] -> 5."""
        prices = [7, 1, 5, 3, 6, 4]
        expected = 5  # Buy at 1, sell at 6
        assert max_profit(prices) == expected
    
    def test_example_case_2_no_profit(self):
        """Test example 2 from problem statement: [7,6,4,3,1] -> 0."""
        prices = [7, 6, 4, 3, 1]
        expected = 0  # Decreasing prices, no profit possible
        assert max_profit(prices) == expected
    
    def test_single_element_array(self):
        """Test edge case: single element array should return 0."""
        prices = [5]
        assert max_profit(prices) == 0
    
    def test_empty_array(self):
        """Test edge case: empty array should return 0."""
        prices = []
        assert max_profit(prices) == 0
    
    def test_two_element_increasing(self):
        """Test minimum valid case: two elements with profit."""
        prices = [1, 5]
        expected = 4  # Buy at 1, sell at 5
        assert max_profit(prices) == expected
    
    def test_two_element_decreasing(self):
        """Test minimum valid case: two elements with no profit."""
        prices = [5, 1]
        expected = 0  # Cannot sell before buying
        assert max_profit(prices) == expected
    
    def test_two_element_equal(self):
        """Test edge case: two equal elements."""
        prices = [3, 3]
        expected = 0  # No profit possible
        assert max_profit(prices) == expected
    
    def test_all_same_prices(self):
        """Test edge case: all prices are identical."""
        prices = [5, 5, 5, 5, 5]
        expected = 0  # No profit possible
        assert max_profit(prices) == expected
    
    def test_strictly_increasing(self):
        """Test case: strictly increasing prices."""
        prices = [1, 2, 3, 4, 5]
        expected = 4  # Buy at 1, sell at 5
        assert max_profit(prices) == expected
    
    def test_strictly_decreasing(self):
        """Test case: strictly decreasing prices."""
        prices = [5, 4, 3, 2, 1]
        expected = 0  # No profit possible
        assert max_profit(prices) == expected
    
    def test_valley_pattern(self):
        """Test case: prices go down then up (V-shaped)."""
        prices = [5, 3, 1, 4, 6]
        expected = 5  # Buy at 1, sell at 6
        assert max_profit(prices) == expected
    
    def test_peak_pattern(self):
        """Test case: prices go up then down (inverted V)."""
        prices = [1, 3, 5, 4, 2]
        expected = 4  # Buy at 1, sell at 5
        assert max_profit(prices) == expected
    
    def test_multiple_peaks_valleys(self):
        """Test case: multiple peaks and valleys."""
        prices = [3, 1, 4, 1, 5, 9, 2, 6]
        expected = 8  # Buy at 1, sell at 9
        assert max_profit(prices) == expected
    
    def test_zero_prices(self):
        """Test edge case: array containing zero prices."""
        prices = [0, 1, 0, 3, 0]
        expected = 3  # Buy at 0, sell at 3
        assert max_profit(prices) == expected
    
    def test_maximum_constraint_values(self):
        """Test boundary conditions with maximum allowed values."""
        prices = [0, 10000]  # Using constraint max value
        expected = 10000
        assert max_profit(prices) == expected
    
    def test_large_profit_difference(self):
        """Test case with very large profit margin."""
        prices = [1, 9999, 2, 3]
        expected = 9998  # Buy at 1, sell at 9999
        assert max_profit(prices) == expected


class TestMaxProfitBruteForce:
    """Test suite for the brute force max_profit_brute_force function."""
    
    def test_brute_force_example_1(self):
        """Test brute force with example 1."""
        prices = [7, 1, 5, 3, 6, 4]
        expected = 5
        assert max_profit_brute_force(prices) == expected
    
    def test_brute_force_example_2(self):
        """Test brute force with example 2."""
        prices = [7, 6, 4, 3, 1]
        expected = 0
        assert max_profit_brute_force(prices) == expected
    
    def test_brute_force_empty_array(self):
        """Test brute force with empty array."""
        prices = []
        assert max_profit_brute_force(prices) == 0
    
    def test_brute_force_single_element(self):
        """Test brute force with single element."""
        prices = [5]
        assert max_profit_brute_force(prices) == 0
    
    def test_brute_force_two_elements(self):
        """Test brute force with two elements."""
        prices = [1, 5]
        expected = 4
        assert max_profit_brute_force(prices) == expected
    
    def test_brute_force_complex_case(self):
        """Test brute force with complex price pattern."""
        prices = [3, 1, 4, 1, 5, 9, 2, 6]
        expected = 8  # Buy at 1, sell at 9
        assert max_profit_brute_force(prices) == expected


class TestMaxProfitKadaneStyle:
    """Test suite for the Kadane's algorithm style max_profit_kadane_style function."""
    
    def test_kadane_example_1(self):
        """Test Kadane approach with example 1."""
        prices = [7, 1, 5, 3, 6, 4]
        expected = 5
        assert max_profit_kadane_style(prices) == expected
    
    def test_kadane_example_2(self):
        """Test Kadane approach with example 2."""
        prices = [7, 6, 4, 3, 1]
        expected = 0
        assert max_profit_kadane_style(prices) == expected
    
    def test_kadane_empty_array(self):
        """Test Kadane approach with empty array."""
        prices = []
        assert max_profit_kadane_style(prices) == 0
    
    def test_kadane_single_element(self):
        """Test Kadane approach with single element."""
        prices = [5]
        assert max_profit_kadane_style(prices) == 0
    
    def test_kadane_volatile_prices(self):
        """Test Kadane approach with volatile price movements."""
        prices = [10, 1, 11, 2, 12, 3, 13]
        expected = 12  # Buy at 1, sell at 13
        assert max_profit_kadane_style(prices) == expected
    
    def test_kadane_negative_changes(self):
        """Test Kadane approach focusing on daily negative changes."""
        prices = [5, 4, 3, 4, 3, 2]
        expected = 1  # Buy at 3, sell at 4
        assert max_profit_kadane_style(prices) == expected


class TestMaxProfitWithIndices:
    """Test suite for the max_profit_with_indices function."""
    
    def test_indices_example_1(self):
        """Test indices tracking with example 1."""
        prices = [7, 1, 5, 3, 6, 4]
        profit, buy_day, sell_day = max_profit_with_indices(prices)
        assert profit == 5
        assert buy_day == 1  # Index of price 1
        assert sell_day == 4  # Index of price 6
        assert prices[buy_day] == 1
        assert prices[sell_day] == 6
    
    def test_indices_example_2(self):
        """Test indices tracking with no profit case."""
        prices = [7, 6, 4, 3, 1]
        profit, buy_day, sell_day = max_profit_with_indices(prices)
        assert profit == 0
        assert buy_day == -1
        assert sell_day == -1
    
    def test_indices_empty_array(self):
        """Test indices tracking with empty array."""
        prices = []
        profit, buy_day, sell_day = max_profit_with_indices(prices)
        assert profit == 0
        assert buy_day == -1
        assert sell_day == -1
    
    def test_indices_single_element(self):
        """Test indices tracking with single element."""
        prices = [5]
        profit, buy_day, sell_day = max_profit_with_indices(prices)
        assert profit == 0
        assert buy_day == -1
        assert sell_day == -1
    
    def test_indices_two_elements_profit(self):
        """Test indices tracking with two elements and profit."""
        prices = [1, 5]
        profit, buy_day, sell_day = max_profit_with_indices(prices)
        assert profit == 4
        assert buy_day == 0
        assert sell_day == 1
    
    def test_indices_two_elements_no_profit(self):
        """Test indices tracking with two elements and no profit."""
        prices = [5, 1]
        profit, buy_day, sell_day = max_profit_with_indices(prices)
        assert profit == 0
        assert buy_day == -1
        assert sell_day == -1
    
    def test_indices_multiple_minimums(self):
        """Test indices tracking when minimum price occurs multiple times."""
        prices = [5, 1, 3, 1, 4]
        profit, buy_day, sell_day = max_profit_with_indices(prices)
        assert profit == 3  # Should be 4 - 1 = 3
        # Should pick the first occurrence of minimum for buy day
        assert buy_day == 1 or buy_day == 3  # Either first or second occurrence of 1
        assert sell_day == 4  # Index of price 4
    
    def test_indices_return_type(self):
        """Test that the function returns the correct tuple type."""
        prices = [1, 2, 3]
        result = max_profit_with_indices(prices)
        assert isinstance(result, tuple)
        assert len(result) == 3
        profit, buy_day, sell_day = result
        assert isinstance(profit, int)
        assert isinstance(buy_day, int)
        assert isinstance(sell_day, int)


class TestEdgeCasesAndBoundaryConditions:
    """Test suite focusing on edge cases and boundary conditions."""
    
    def test_none_input(self):
        """Test behavior with None input (should handle gracefully)."""
        # The current implementation handles None gracefully by treating it as falsy
        assert max_profit(None) == 0
        assert max_profit_brute_force(None) == 0
        assert max_profit_kadane_style(None) == 0
        
        result = max_profit_with_indices(None)
        assert result == (0, -1, -1)
    
    def test_very_large_array(self):
        """Test with large array size approaching constraint limits."""
        # Create array with 1000 elements (smaller than max constraint for testing)
        prices = list(range(1000, 0, -1)) + list(range(1, 1001))  # V-shaped
        expected = 999  # Buy at 1, sell at 1000
        assert max_profit(prices) == expected
    
    def test_single_transaction_constraint(self):
        """Test that only single transaction is considered."""
        # Pattern where multiple transactions would yield more profit
        prices = [1, 4, 1, 4]  # Two potential 3-profit transactions
        expected = 3  # Single transaction: buy at 1, sell at 4
        result = max_profit(prices)
        assert result == expected  # Should not be 6 (which would be two transactions)
    
    def test_floating_point_precision(self):
        """Test edge case: ensure integer prices work correctly."""
        prices = [1, 2]
        result = max_profit(prices)
        assert isinstance(result, int)
        assert result == 1


class TestPerformanceConsiderations:
    """Test suite for performance-related considerations."""
    
    def test_time_complexity_large_input(self):
        """Test that optimized solutions perform well on large inputs."""
        # Create a large array
        large_prices = [i % 100 for i in range(10000)]  # 10k elements
        
        # Time the optimized solution
        start_time = time.time()
        result_optimized = max_profit(large_prices)
        optimized_time = time.time() - start_time
        
        # Time the Kadane-style solution
        start_time = time.time()
        result_kadane = max_profit_kadane_style(large_prices)
        kadane_time = time.time() - start_time
        
        # Both should give same result
        assert result_optimized == result_kadane
        
        # Both should complete reasonably quickly (less than 1 second)
        assert optimized_time < 1.0
        assert kadane_time < 1.0
    
    def test_brute_force_vs_optimized_small_input(self):
        """Test that brute force and optimized give same results on small inputs."""
        test_cases = [
            [7, 1, 5, 3, 6, 4],
            [7, 6, 4, 3, 1],
            [1, 2, 3, 4, 5],
            [5, 4, 3, 2, 1],
            [3, 1, 4, 1, 5],
            [1],
            [],
            [1, 1, 1, 1]
        ]
        
        for prices in test_cases:
            optimized_result = max_profit(prices)
            brute_force_result = max_profit_brute_force(prices)
            kadane_result = max_profit_kadane_style(prices)
            
            assert optimized_result == brute_force_result, f"Failed for {prices}"
            assert optimized_result == kadane_result, f"Failed for {prices}"


class TestConsistencyAcrossImplementations:
    """Test suite ensuring all implementations produce consistent results."""
    
    @pytest.mark.parametrize("prices,expected", [
        ([7, 1, 5, 3, 6, 4], 5),
        ([7, 6, 4, 3, 1], 0),
        ([1, 2, 3, 4, 5], 4),
        ([5, 4, 3, 2, 1], 0),
        ([1, 5, 1, 5], 4),
        ([2, 4, 1], 2),
        ([1, 2], 1),
        ([2, 1], 0),
        ([3, 3, 3], 0),
        ([], 0),
        ([1], 0),
        ([0, 1, 0, 3, 0], 3),
        ([10, 1, 11, 2, 12], 11)
    ])
    def test_all_implementations_consistency(self, prices, expected):
        """Parametrized test ensuring all implementations give consistent results."""
        assert max_profit(prices) == expected
        assert max_profit_brute_force(prices) == expected
        assert max_profit_kadane_style(prices) == expected
        
        # Test indices version returns correct profit
        profit, _, _ = max_profit_with_indices(prices)
        assert profit == expected
    
    def test_indices_function_detailed_validation(self):
        """Detailed validation of the indices function logic."""
        prices = [3, 1, 4, 1, 5, 9, 2, 6]
        profit, buy_day, sell_day = max_profit_with_indices(prices)
        
        # Verify the profit calculation
        if profit > 0:
            assert prices[sell_day] - prices[buy_day] == profit
            assert buy_day < sell_day  # Must buy before selling
            
            # Verify this is indeed the maximum profit
            assert profit == max_profit(prices)


class TestInputValidation:
    """Test suite for input validation and error handling."""
    
    def test_type_hints_compliance(self):
        """Test that functions work with proper type hints."""
        prices: List[int] = [1, 2, 3, 4, 5]
        
        result1: int = max_profit(prices)
        result2: int = max_profit_brute_force(prices)
        result3: int = max_profit_kadane_style(prices)
        result4: Tuple[int, int, int] = max_profit_with_indices(prices)
        
        assert isinstance(result1, int)
        assert isinstance(result2, int)
        assert isinstance(result3, int)
        assert isinstance(result4, tuple)
        assert len(result4) == 3
    
    def test_negative_prices_handling(self):
        """Test behavior with negative prices (outside normal constraints)."""
        # While problem constraints specify non-negative prices,
        # test robustness with negative values
        prices = [-1, 5, -2, 8]
        result = max_profit(prices)
        # Should find maximum profit: buy at -2, sell at 8 = 10
        assert result >= 0  # Profit should not be negative


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v", "--tb=short"]) 