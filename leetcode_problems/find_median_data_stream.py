"""
LeetCode Problem 295: Find Median from Data Stream
Difficulty: Hard

The median is the middle value in an ordered integer list. If the size of the list 
is even, there is no middle value, and the median is the mean of the two middle values.

Implement the MedianFinder class:
- MedianFinder() initializes the MedianFinder object.
- void addNum(int num) adds the integer num from the data stream to the data structure.
- double findMedian() returns the median of all elements so far.

Example 1:
    Input:
    ["MedianFinder", "addNum", "addNum", "findMedian", "addNum", "findMedian"]
    [[], [1], [2], [], [3], []]
    
    Output:
    [null, null, null, 1.5, null, 2.0]
    
    Explanation:
    MedianFinder medianFinder = new MedianFinder();
    medianFinder.addNum(1);    // arr = [1]
    medianFinder.addNum(2);    // arr = [1, 2]
    medianFinder.findMedian(); // return 1.5 (i.e., (1 + 2) / 2)
    medianFinder.addNum(3);    // arr = [1, 2, 3]
    medianFinder.findMedian(); // return 2.0

Constraints:
    - -10^5 <= num <= 10^5
    - There will be at least one element in the data structure before calling findMedian.
    - At most 5 * 10^4 calls will be made to addNum and findMedian.
"""

import heapq
from typing import List


class MedianFinder:
    """
    Find median from data stream using two heaps approach.
    
    Uses two heaps to maintain the median:
    - max_heap: stores the smaller half (using negative values for max heap)
    - min_heap: stores the larger half
    
    Invariant: len(max_heap) == len(min_heap) or len(max_heap) == len(min_heap) + 1
    """
    
    def __init__(self):
        """Initialize the two heaps for median tracking."""
        self.max_heap: List[int] = []  # Stores smaller half (negated for max heap)
        self.min_heap: List[int] = []  # Stores larger half
    
    def addNum(self, num: int) -> None:
        """
        Add a number to the data structure.
        
        Time complexity: O(log n) where n is the number of elements
        
        Args:
            num: Number to add to the data stream
        """
        # Add to max_heap first (smaller half)
        heapq.heappush(self.max_heap, -num)
        
        # Balance: move largest from max_heap to min_heap
        if self.max_heap:
            largest_small = -heapq.heappop(self.max_heap)
            heapq.heappush(self.min_heap, largest_small)
        
        # Rebalance if min_heap is larger
        if len(self.min_heap) > len(self.max_heap):
            smallest_large = heapq.heappop(self.min_heap)
            heapq.heappush(self.max_heap, -smallest_large)
    
    def findMedian(self) -> float:
        """
        Find the median of all elements added so far.
        
        Time complexity: O(1)
        
        Returns:
            The median value as a float
        """
        if len(self.max_heap) > len(self.min_heap):
            # Odd number of elements, median is in max_heap
            return float(-self.max_heap[0])
        else:
            # Even number of elements, median is average of tops
            return (-self.max_heap[0] + self.min_heap[0]) / 2.0


class MedianFinderAlternative:
    """
    Alternative implementation with clearer heap management.
    """
    
    def __init__(self):
        """Initialize heaps with size tracking."""
        self.small = []  # Max heap (negated values)
        self.large = []  # Min heap
    
    def addNum(self, num: int) -> None:
        """
        Add number with explicit balancing logic.
        
        Args:
            num: Number to add
        """
        if not self.small or num <= -self.small[0]:
            heapq.heappush(self.small, -num)
        else:
            heapq.heappush(self.large, num)
        
        # Rebalance if necessary
        if len(self.small) > len(self.large) + 1:
            val = -heapq.heappop(self.small)
            heapq.heappush(self.large, val)
        elif len(self.large) > len(self.small):
            val = heapq.heappop(self.large)
            heapq.heappush(self.small, -val)
    
    def findMedian(self) -> float:
        """
        Find median with clear logic.
        
        Returns:
            Median value
        """
        if len(self.small) == len(self.large):
            return (-self.small[0] + self.large[0]) / 2.0
        else:
            return float(-self.small[0])


class MedianFinderSorted:
    """
    Naive approach using sorted list (for comparison - not optimal).
    
    This approach has O(n) insertion time but demonstrates the concept clearly.
    """
    
    def __init__(self):
        """Initialize with empty sorted list."""
        self.nums: List[int] = []
    
    def addNum(self, num: int) -> None:
        """
        Add number maintaining sorted order.
        
        Time complexity: O(n)
        
        Args:
            num: Number to add
        """
        # Binary search for insertion position
        left, right = 0, len(self.nums)
        while left < right:
            mid = (left + right) // 2
            if self.nums[mid] < num:
                left = mid + 1
            else:
                right = mid
        
        self.nums.insert(left, num)
    
    def findMedian(self) -> float:
        """
        Find median from sorted list.
        
        Time complexity: O(1)
        
        Returns:
            Median value
        """
        n = len(self.nums)
        if n % 2 == 1:
            return float(self.nums[n // 2])
        else:
            return (self.nums[n // 2 - 1] + self.nums[n // 2]) / 2.0
