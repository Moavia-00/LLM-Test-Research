"""
LeetCode Problem 121: Best Time to Buy and Sell Stock
Difficulty: Easy

You are given an array prices where prices[i] is the price of a given stock 
on the ith day. You want to maximize your profit by choosing a single day to 
buy one stock and choosing a different day in the future to sell that stock.

Return the maximum profit you can achieve from this transaction. If you cannot 
achieve any profit, return 0.

Example 1:
    Input: prices = [7,1,5,3,6,4]
    Output: 5
    Explanation: Buy on day 2 (price = 1) and sell on day 5 (price = 6), 
    profit = 6-1 = 5. Note that buying on day 2 and selling on day 1 is not 
    allowed because you must buy before you sell.

Example 2:
    Input: prices = [7,6,4,3,1]
    Output: 0
    Explanation: In this case, no transactions are done and the max profit = 0.

Constraints:
    - 1 <= prices.length <= 10^5
    - 0 <= prices[i] <= 10^4
"""

from typing import List


def max_profit(prices: List[int]) -> int:
    """
    Find maximum profit from single buy-sell transaction using one-pass approach.
    
    This implementation tracks the minimum price seen so far and calculates the
    maximum profit at each step. The key insight is that for maximum profit,
    we should buy at the lowest price and sell at the highest price after that.
    
    Time Complexity: O(n) where n is the length of prices array
    Space Complexity: O(1) - only using constant extra space
    
    Args:
        prices: List of stock prices on consecutive days
        
    Returns:
        Maximum profit achievable from single buy-sell transaction
    """
    if not prices or len(prices) < 2:
        return 0
    
    min_price = prices[0]  # Minimum price seen so far
    max_profit_value = 0   # Maximum profit achievable so far
    
    # Iterate through prices starting from second day
    for price in prices[1:]:
        # Update maximum profit if selling today gives better profit
        max_profit_value = max(max_profit_value, price - min_price)
        
        # Update minimum price if today's price is lower
        min_price = min(min_price, price)
    
    return max_profit_value


def max_profit_brute_force(prices: List[int]) -> int:
    """
    Brute force solution checking all possible buy-sell pairs.
    
    This implementation checks every possible combination of buy and sell days
    where buy day comes before sell day. Useful for validation and understanding
    the problem, but not efficient for large inputs.
    
    Time Complexity: O(n^2) where n is the length of prices array
    Space Complexity: O(1) - only using constant extra space
    
    Args:
        prices: List of stock prices on consecutive days
        
    Returns:
        Maximum profit achievable from single buy-sell transaction
    """
    if not prices or len(prices) < 2:
        return 0
    
    max_profit_value = 0
    
    # Try all possible buy days
    for buy_day in range(len(prices) - 1):
        # Try all possible sell days after buy day
        for sell_day in range(buy_day + 1, len(prices)):
            profit = prices[sell_day] - prices[buy_day]
            max_profit_value = max(max_profit_value, profit)
    
    return max_profit_value


def max_profit_kadane_style(prices: List[int]) -> int:
    """
    Alternative approach using Kadane's algorithm pattern.
    
    This implementation treats the problem as finding maximum subarray sum
    where we consider the daily price differences. The maximum profit is
    equivalent to finding the maximum sum of consecutive positive differences.
    
    Time Complexity: O(n) where n is the length of prices array
    Space Complexity: O(1) - only using constant extra space
    
    Args:
        prices: List of stock prices on consecutive days
        
    Returns:
        Maximum profit achievable from single buy-sell transaction
    """
    if not prices or len(prices) < 2:
        return 0
    
    max_profit_value = 0
    current_profit = 0
    
    # Calculate profit differences and apply Kadane's algorithm
    for i in range(1, len(prices)):
        daily_change = prices[i] - prices[i - 1]
        
        # Either extend current profit or start fresh
        current_profit = max(0, current_profit + daily_change)
        
        # Update maximum profit seen so far
        max_profit_value = max(max_profit_value, current_profit)
    
    return max_profit_value


def max_profit_with_indices(prices: List[int]) -> tuple[int, int, int]:
    """
    Extended version that returns maximum profit along with buy and sell indices.
    
    This implementation not only finds the maximum profit but also tracks
    the optimal buy and sell days. Useful when we need to know the specific
    days for the transaction.
    
    Time Complexity: O(n) where n is the length of prices array
    Space Complexity: O(1) - only using constant extra space
    
    Args:
        prices: List of stock prices on consecutive days
        
    Returns:
        Tuple of (max_profit, buy_day_index, sell_day_index)
        Returns (0, -1, -1) if no profit is possible
    """
    if not prices or len(prices) < 2:
        return (0, -1, -1)
    
    min_price = prices[0]
    min_price_index = 0
    max_profit_value = 0
    best_buy_day = -1
    best_sell_day = -1
    
    for i in range(1, len(prices)):
        current_profit = prices[i] - min_price
        
        if current_profit > max_profit_value:
            max_profit_value = current_profit
            best_buy_day = min_price_index
            best_sell_day = i
        
        if prices[i] < min_price:
            min_price = prices[i]
            min_price_index = i
    
    return (max_profit_value, best_buy_day, best_sell_day)