"""
LeetCode Problem 70: Climbing Stairs
Difficulty: Easy

You are climbing a staircase. It takes n steps to reach the top. Each time 
you can either climb 1 or 2 steps. In how many distinct ways can you climb 
to the top?

Example 1:
    Input: n = 2
    Output: 2
    Explanation: There are two ways to climb to the top:
    1. 1 step + 1 step
    2. 2 steps

Example 2:
    Input: n = 3
    Output: 3
    Explanation: There are three ways to climb to the top:
    1. 1 step + 1 step + 1 step
    2. 1 step + 2 steps
    3. 2 steps + 1 step

Constraints:
    - 1 <= n <= 45
"""

from typing import Dict


def climb_stairs(n: int) -> int:
    """
    Calculate number of distinct ways to climb stairs using dynamic programming.
    
    This problem follows the Fibonacci sequence pattern. To reach step n, we can
    either come from step (n-1) with a 1-step climb, or from step (n-2) with a 
    2-step climb. Therefore: f(n) = f(n-1) + f(n-2).
    
    This implementation uses space-optimized bottom-up approach, storing only
    the last two values instead of the entire array.
    
    Time Complexity: O(n)
    Space Complexity: O(1)
    
    Args:
        n: Number of steps to climb
        
    Returns:
        Number of distinct ways to reach the top
    """
    if n <= 2:
        return n
    
    # Initialize base cases: f(1) = 1, f(2) = 2
    prev_prev = 1  # f(n-2)
    prev = 2       # f(n-1)
    
    # Calculate f(3) through f(n) iteratively
    for i in range(3, n + 1):
        current = prev + prev_prev
        prev_prev = prev
        prev = current
    
    return prev


def climb_stairs_dp_array(n: int) -> int:
    """
    Alternative solution using dynamic programming with array storage.
    
    This implementation stores all computed values in an array, which can be
    useful for debugging or if we need to access intermediate results. However,
    it uses more space than the optimized version.
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    
    Args:
        n: Number of steps to climb
        
    Returns:
        Number of distinct ways to reach the top
    """
    if n <= 2:
        return n
    
    # DP array where dp[i] represents ways to reach step i
    dp = [0] * (n + 1)
    dp[1] = 1  # Base case: 1 way to reach step 1
    dp[2] = 2  # Base case: 2 ways to reach step 2
    
    # Fill the array using the recurrence relation
    for i in range(3, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]
    
    return dp[n]


def climb_stairs_memoization(n: int) -> int:
    """
    Top-down recursive solution with memoization.
    
    This implementation uses recursion with memoization to avoid redundant
    calculations. It's more intuitive as it directly follows the problem's
    recursive nature but uses additional space for the call stack.
    
    Time Complexity: O(n)
    Space Complexity: O(n) for memoization + O(n) for recursion stack
    
    Args:
        n: Number of steps to climb
        
    Returns:
        Number of distinct ways to reach the top
    """
    memo: Dict[int, int] = {}
    
    def helper(steps: int) -> int:
        # Base cases
        if steps <= 2:
            return steps
        
        # Check if already computed
        if steps in memo:
            return memo[steps]
        
        # Compute and memoize result
        memo[steps] = helper(steps - 1) + helper(steps - 2)
        return memo[steps]
    
    return helper(n)


def climb_stairs_matrix_exponentiation(n: int) -> int:
    """
    Advanced solution using matrix exponentiation for O(log n) time complexity.
    
    This approach uses the fact that Fibonacci numbers can be computed using
    matrix exponentiation: [F(n+1), F(n)] = [[1,1],[1,0]]^n * [F(1), F(0)]
    
    Time Complexity: O(log n)
    Space Complexity: O(1)
    
    Args:
        n: Number of steps to climb
        
    Returns:
        Number of distinct ways to reach the top
    """
    if n <= 2:
        return n
    
    def matrix_multiply(A, B):
        """Multiply two 2x2 matrices."""
        return [
            [A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]],
            [A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]]
        ]
    
    def matrix_power(matrix, power):
        """Compute matrix^power using binary exponentiation."""
        if power == 1:
            return matrix
        
        result = [[1, 0], [0, 1]]  # Identity matrix
        base = matrix
        
        while power > 0:
            if power % 2 == 1:
                result = matrix_multiply(result, base)
            base = matrix_multiply(base, base)
            power //= 2
        
        return result
    
    # Base matrix for Fibonacci sequence
    base_matrix = [[1, 1], [1, 0]]
    
    # Compute matrix^(n-1) since we want F(n) and base case is F(2)=2, F(1)=1
    result_matrix = matrix_power(base_matrix, n - 1)
    
    # [F(n), F(n-1)] = result_matrix * [F(2), F(1)] = result_matrix * [2, 1]
    return result_matrix[0][0] * 2 + result_matrix[0][1] * 1