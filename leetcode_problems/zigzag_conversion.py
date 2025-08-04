"""
LeetCode Problem 6: ZigZag Conversion
Difficulty: Medium  

The string "PAYPALISHIRING" is written in a zigzag pattern on a given number of rows like this:

P   A   H   R
A P L S I I G
Y   I   N

And then read line by line: "PAHNAPLSIIGYIR"

Write the code that will take a string and make this conversion given a number of rows.

Example 1:
    Input: s = "PAYPALISHIRING", numRows = 3
    Output: "PAHNAPLSIIGYIR"

Example 2:
    Input: s = "PAYPALISHIRING", numRows = 4
    Output: "PINALSIGYAHRPI"
    Explanation:
    P     I    N
    A   L S  I G
    Y A   H R
    P     I

Example 3:
    Input: s = "A", numRows = 1
    Output: "A"

Constraints:
    - 1 <= s.length <= 1000
    - s consists of English letters (lower-case and upper-case), ',' and '.'.
    - 1 <= numRows <= 1000
"""

from typing import List


def convert(s: str, num_rows: int) -> str:
    """
    Convert string to zigzag pattern using row-by-row construction.
    
    Creates separate strings for each row and fills them by simulating
    the zigzag movement (down then up).
    
    Time complexity: O(n) where n is length of string
    Space complexity: O(n) for storing the rows
    
    Args:
        s: Input string to convert
        num_rows: Number of rows in zigzag pattern
        
    Returns:
        String read line by line from zigzag pattern
    """
    if num_rows == 1 or num_rows >= len(s):
        return s
    
    # Create a list to store characters for each row
    rows: List[str] = [''] * num_rows
    
    current_row = 0
    going_down = True
    
    # Place each character in the appropriate row
    for char in s:
        rows[current_row] += char
        
        # Change direction at top and bottom rows
        if current_row == 0:
            going_down = True
        elif current_row == num_rows - 1:
            going_down = False
        
        # Move to next row
        if going_down:
            current_row += 1
        else:
            current_row -= 1
    
    # Concatenate all rows
    return ''.join(rows)


def convert_mathematical(s: str, num_rows: int) -> str:
    """
    Mathematical approach using cycle pattern.
    
    Calculates the position of each character based on the cyclic
    pattern of the zigzag without explicitly building rows.
    
    Args:
        s: Input string to convert
        num_rows: Number of rows in zigzag pattern
        
    Returns:
        String read line by line from zigzag pattern
    """
    if num_rows == 1 or num_rows >= len(s):
        return s
    
    result = []
    cycle_len = 2 * num_rows - 2
    
    for row in range(num_rows):
        for i in range(row, len(s), cycle_len):
            # Add character from current cycle
            result.append(s[i])
            
            # For middle rows, add the diagonal character
            if row != 0 and row != num_rows - 1:
                diagonal_index = i + cycle_len - 2 * row
                if diagonal_index < len(s):
                    result.append(s[diagonal_index])
    
    return ''.join(result)


def convert_optimized(s: str, num_rows: int) -> str:
    """
    Optimized version with early termination and edge case handling.
    
    Args:
        s: Input string to convert
        num_rows: Number of rows in zigzag pattern
        
    Returns:
        String read line by line from zigzag pattern
    """
    # Handle edge cases
    if not s or num_rows <= 0:
        return ""
    if num_rows == 1:
        return s
    if len(s) <= num_rows:
        return s
    
    # Use list of lists for better performance
    rows: List[List[str]] = [[] for _ in range(min(num_rows, len(s)))]
    
    current_row = 0
    direction = 1  # 1 for down, -1 for up
    
    for char in s:
        rows[current_row].append(char)
        
        # Update direction and row
        if current_row == 0:
            direction = 1
        elif current_row == num_rows - 1:
            direction = -1
        
        current_row += direction
    
    # Join all rows
    return ''.join(''.join(row) for row in rows)
