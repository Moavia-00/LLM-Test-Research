"""
LeetCode Problem 23: Merge k Sorted Lists
Difficulty: Hard

You are given an array of k linked-lists lists, each linked-list is sorted in 
ascending order. Merge all the linked-lists into one sorted linked-list and return it.

Example 1:
    Input: lists = [[1,4,5],[1,3,4],[2,6]]
    Output: [1,1,2,3,4,4,5,6]
    Explanation: The linked-lists are:
    [
      1->4->5,
      1->3->4,
      2->6
    ]
    merging them into one sorted list:
    1->1->2->3->4->4->5->6

Example 2:
    Input: lists = []
    Output: []

Example 3:
    Input: lists = [[]]
    Output: []

Constraints:
    - k == lists.length
    - 0 <= k <= 10^4
    - 0 <= lists[i].length <= 500
    - -10^4 <= lists[i][j] <= 10^4
    - lists[i] is sorted in ascending order.
    - The sum of lists[i].length will not exceed 10^4.
"""

from typing import List, Optional
import heapq


class ListNode:
    """Definition for singly-linked list."""
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def merge_k_lists(lists: List[Optional[ListNode]]) -> Optional[ListNode]:
    """
    Merge k sorted lists using divide and conquer approach.
    
    Recursively merges pairs of lists until only one remains.
    This approach has better time complexity than comparing all heads repeatedly.
    
    Time complexity: O(N log k) where N is total number of nodes, k is number of lists
    Space complexity: O(log k) for recursion stack
    
    Args:
        lists: Array of sorted linked list heads
        
    Returns:
        Head of merged sorted linked list
    """
    if not lists:
        return None
    
    def merge_two_lists(l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        """Helper function to merge two sorted lists."""
        dummy = ListNode(0)
        current = dummy
        
        while l1 and l2:
            if l1.val <= l2.val:
                current.next = l1
                l1 = l1.next
            else:
                current.next = l2
                l2 = l2.next
            current = current.next
        
        current.next = l1 if l1 else l2
        return dummy.next
    
    def merge_helper(start: int, end: int) -> Optional[ListNode]:
        """Divide and conquer helper function."""
        if start == end:
            return lists[start]
        if start > end:
            return None
        
        mid = (start + end) // 2
        left = merge_helper(start, mid)
        right = merge_helper(mid + 1, end)
        
        return merge_two_lists(left, right)
    
    return merge_helper(0, len(lists) - 1)


def merge_k_lists_heap(lists: List[Optional[ListNode]]) -> Optional[ListNode]:
    """
    Merge k sorted lists using min heap (priority queue).
    
    Time complexity: O(N log k)
    Space complexity: O(k) for the heap
    
    Args:
        lists: Array of sorted linked list heads
        
    Returns:
        Head of merged sorted linked list
    """
    if not lists:
        return None
    
    # Min heap to store (value, index, node)
    heap = []
    
    # Initialize heap with first node from each list
    for i, head in enumerate(lists):
        if head:
            heapq.heappush(heap, (head.val, i, head))
    
    dummy = ListNode(0)
    current = dummy
    
    while heap:
        val, list_idx, node = heapq.heappop(heap)
        
        # Add current node to result
        current.next = node
        current = current.next
        
        # Add next node from same list to heap
        if node.next:
            heapq.heappush(heap, (node.next.val, list_idx, node.next))
    
    return dummy.next


def merge_k_lists_iterative(lists: List[Optional[ListNode]]) -> Optional[ListNode]:
    """
    Iterative approach merging lists pairwise.
    
    Args:
        lists: Array of sorted linked list heads
        
    Returns:
        Head of merged sorted linked list
    """
    if not lists:
        return None
    
    def merge_two(l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0)
        current = dummy
        
        while l1 and l2:
            if l1.val <= l2.val:
                current.next = l1
                l1 = l1.next
            else:
                current.next = l2
                l2 = l2.next
            current = current.next
        
        current.next = l1 or l2
        return dummy.next
    
    # Merge lists pairwise until only one remains
    while len(lists) > 1:
        merged_lists = []
        
        # Merge pairs of lists
        for i in range(0, len(lists), 2):
            l1 = lists[i]
            l2 = lists[i + 1] if i + 1 < len(lists) else None
            merged_lists.append(merge_two(l1, l2))
        
        lists = merged_lists
    
    return lists[0] if lists else None


def merge_k_lists_brute_force(lists: List[Optional[ListNode]]) -> Optional[ListNode]:
    """
    Brute force approach: collect all values, sort, and rebuild list.
    
    Time complexity: O(N log N)
    Space complexity: O(N)
    
    Args:
        lists: Array of sorted linked list heads
        
    Returns:
        Head of merged sorted linked list
    """
    values = []
    
    # Collect all values
    for head in lists:
        current = head
        while current:
            values.append(current.val)
            current = current.next
    
    # Sort values
    values.sort()
    
    # Build new linked list
    dummy = ListNode(0)
    current = dummy
    
    for val in values:
        current.next = ListNode(val)
        current = current.next
    
    return dummy.next
