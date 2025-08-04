"""
LeetCode Problem 38: Count and Say
Difficulty: Easy

The count-and-say sequence is a sequence of digit strings defined by the recursive formula:
- countAndSay(1) = "1"
- countAndSay(n) is the run-length encoding of countAndSay(n - 1).

Run-length encoding (RLE) is a string compression method that works by replacing 
consecutive identical characters (repeated more than once) with the concatenation 
of the character and the number of times it is repeated.

Example 1:
    Input: n = 4
    Output: "1211"
    Explanation:
    countAndSay(1) = "1"
    countAndSay(2) = "11" (RLE of "1" is "one 1" or "11")
    countAndSay(3) = "21" (RLE of "11" is "two 1s" or "21")
    countAndSay(4) = "1211" (RLE of "21" is "one 2, then one 1" or "1211")

Example 2:
    Input: n = 1
    Output: "1"

Constraints:
    - 1 <= n <= 30
"""


def count_and_say(n: int) -> str:
    """
    Generate the nth term of the count-and-say sequence.
    
    Iteratively builds each term by reading the previous term
    and encoding consecutive identical characters.
    
    Time complexity: O(n * k) where k is the average length of generated strings
    Space complexity: O(k) for storing the current string
    
    Args:
        n: The position in the sequence to generate
        
    Returns:
        The nth term of the count-and-say sequence
    """
    if n == 1:
        return "1"
    
    num = "1"
    
    for count_iter in range(1, n):
        index_i, index_j = 0, 0
        count, new_num = 0, ""
        
        while index_j < len(num):
            if num[index_i] != num[index_j]:
                new_num += str(count) + str(num[index_i])
                count = 0
                index_i = index_j
            else:
                count += 1
                index_j += 1
        
        if count > 0:
            new_num += str(count) + str(num[index_i])
        
        num = new_num
    
    return num


def count_and_say_cleaner(n: int) -> str:
    """
    Alternative cleaner implementation of count-and-say.
    
    Args:
        n: The position in the sequence to generate
        
    Returns:
        The nth term of the count-and-say sequence
    """
    if n == 1:
        return "1"
    
    result = "1"
    
    for _ in range(n - 1):
        new_result = ""
        i = 0
        
        while i < len(result):
            char = result[i]
            count = 1
            
            # Count consecutive identical characters
            while i + count < len(result) and result[i + count] == char:
                count += 1
            
            new_result += str(count) + char
            i += count
        
        result = new_result
    
    return result