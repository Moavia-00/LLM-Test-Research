"""
LeetCode Problem 239: Sliding Window Maximum
Difficulty: Hard

You are given an array of integers nums, there is a sliding window of size k 
which is moving from the very left of the array to the very right. You can 
only see the k numbers in the window. Each time the sliding window moves 
right by one position.

Return the max sliding window.

Example 1:
    Input: nums = [1,3,-1,-3,5,3,6,7], k = 3
    Output: [3,3,5,5,6,7]
    Explanation: 
    Window position                Max
    ---------------               -----
    [1  3  -1] -3  5  3  6  7       3
     1 [3  -1  -3] 5  3  6  7       3
     1  3 [-1  -3  5] 3  6  7       5
     1  3  -1 [-3  5  3] 6  7       5
     1  3  -1  -3 [5  3  6] 7       6
     1  3  -1  -3  5 [3  6  7]      7

Example 2:
    Input: nums = [1], k = 1
    Output: [1]

Constraints:
    - 1 <= nums.length <= 10^5
    - -10^4 <= nums[i] <= 10^4
    - 1 <= k <= nums.length
"""

from typing import List
from collections import deque
import heapq


def max_sliding_window(nums: List[int], k: int) -> List[int]:
    """
    Find maximum in each sliding window using monotonic deque.
    
    Uses a deque to maintain indices of array elements in decreasing order
    of their values. The front of deque always contains the index of the
    maximum element in current window.
    
    Time complexity: O(n) - each element is added and removed at most once
    Space complexity: O(k) for the deque
    
    Args:
        nums: Input array of integers
        k: Size of the sliding window
        
    Returns:
        List of maximum values in each sliding window
    """
    if not nums or k == 0:
        return []
    
    if k == 1:
        return nums
    
    dq = deque()  # Stores indices
    result = []
    
    for i in range(len(nums)):
        # Remove indices that are out of current window
        while dq and dq[0] <= i - k:
            dq.popleft()
        
        # Remove indices whose corresponding values are smaller than current
        while dq and nums[dq[-1]] <= nums[i]:
            dq.pop()
        
        dq.append(i)
        
        # The front of deque is the maximum of current window
        if i >= k - 1:
            result.append(nums[dq[0]])
    
    return result


def max_sliding_window_heap(nums: List[int], k: int) -> List[int]:
    """
    Alternative solution using max heap (priority queue).
    
    Time complexity: O(n log k)
    Space complexity: O(k)
    
    Args:
        nums: Input array of integers
        k: Size of the sliding window
        
    Returns:
        List of maximum values in each sliding window
    """
    if not nums or k == 0:
        return []
    
    # Max heap (using negative values since heapq is min heap)
    heap = []
    result = []
    
    for i in range(len(nums)):
        # Add current element to heap
        heapq.heappush(heap, (-nums[i], i))
        
        # Remove elements outside current window
        while heap and heap[0][1] <= i - k:
            heapq.heappop(heap)
        
        # Add result for current window
        if i >= k - 1:
            result.append(-heap[0][0])
    
    return result


def max_sliding_window_brute_force(nums: List[int], k: int) -> List[int]:
    """
    Brute force solution for comparison (not recommended for large inputs).
    
    Time complexity: O(n * k)
    Space complexity: O(1)
    
    Args:
        nums: Input array of integers
        k: Size of the sliding window
        
    Returns:
        List of maximum values in each sliding window
    """
    if not nums or k == 0:
        return []
    
    result = []
    
    for i in range(len(nums) - k + 1):
        window_max = max(nums[i:i + k])
        result.append(window_max)
    
    return result
