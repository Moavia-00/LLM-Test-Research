"""
LeetCode Problem 118: Pascal's Triangle
Difficulty: Easy

Given an integer numRows, return the first numRows of Pascal's triangle.
In Pascal's triangle, each number is the sum of the two numbers directly above it.

Example 1:
    Input: numRows = 5
    Output: [[1],[1,1],[1,2,1],[1,3,3,1],[1,4,6,4,1]]

Example 2:
    Input: numRows = 1
    Output: [[1]]

Constraints:
    - 1 <= numRows <= 30
"""

from typing import List


def generate(num_rows: int) -> List[List[int]]:
    """
    Generate Pascal's triangle with given number of rows.
    
    Each row is constructed by adding adjacent elements from the previous row.
    The first and last elements of each row are always 1.
    
    Time complexity: O(numRows^2) - we generate numRows^2/2 elements total
    Space complexity: O(numRows^2) - storage for the triangle
    
    Args:
        num_rows: Number of rows to generate
        
    Returns:
        List of lists representing Pascal's triangle
    """
    if num_rows <= 0:
        return []
    
    triangle = []
    
    for row_num in range(num_rows):
        # Initialize row with zeros, then set first and last to 1
        row = [0] * (row_num + 1)
        row[0] = row[-1] = 1
        
        # Fill in the middle elements
        for col in range(1, row_num):
            row[col] = triangle[row_num - 1][col - 1] + triangle[row_num - 1][col]
        
        triangle.append(row)
    
    return triangle


def generate_optimized(num_rows: int) -> List[List[int]]:
    """
    Optimized version that constructs each row directly.
    
    Args:
        num_rows: Number of rows to generate
        
    Returns:
        List of lists representing Pascal's triangle
    """
    triangle = []
    
    for i in range(num_rows):
        if i == 0:
            triangle.append([1])
        else:
            prev_row = triangle[i - 1]
            new_row = [1]  # First element is always 1
            
            # Add adjacent elements from previous row
            for j in range(1, i):
                new_row.append(prev_row[j - 1] + prev_row[j])
            
            new_row.append(1)  # Last element is always 1
            triangle.append(new_row)
    
    return triangle


def generate_mathematical(num_rows: int) -> List[List[int]]:
    """
    Generate using mathematical formula: C(n,k) = n! / (k! * (n-k)!)
    
    Args:
        num_rows: Number of rows to generate
        
    Returns:
        List of lists representing Pascal's triangle
    """
    triangle = []
    
    for n in range(num_rows):
        row = []
        for k in range(n + 1):
            # Calculate C(n,k) using multiplicative formula
            if k == 0 or k == n:
                val = 1
            else:
                val = 1
                for i in range(min(k, n - k)):
                    val = val * (n - i) // (i + 1)
            row.append(val)
        triangle.append(row)
    
    return triangle
