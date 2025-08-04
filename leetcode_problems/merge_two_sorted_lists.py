"""
LeetCode Problem 21: Merge Two Sorted Lists
Difficulty: Easy

You are given the heads of two sorted linked lists list1 and list2.
Merge the two lists into one sorted list. The list should be made by splicing 
together the nodes of the first two lists.

Return the head of the merged linked list.

Example 1:
    Input: list1 = [1,2,4], list2 = [1,3,4]
    Output: [1,1,2,3,4,4]

Example 2:
    Input: list1 = [], list2 = []
    Output: []

Example 3:
    Input: list1 = [], list2 = [0]
    Output: [0]

Constraints:
    - The number of nodes in both lists is in the range [0, 50].
    - -100 <= Node.val <= 100
    - Both list1 and list2 are sorted in non-decreasing order.
"""

from typing import Optional


class ListNode:
    """Definition for singly-linked list."""
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def merge_two_lists(list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
    """
    Merge two sorted linked lists using iterative approach.
    
    Uses a dummy head to simplify edge cases and two pointers to
    traverse both lists, always choosing the smaller value.
    
    Time complexity: O(m + n) where m, n are lengths of the lists
    Space complexity: O(1) - only using a few pointers
    
    Args:
        list1: Head of the first sorted linked list
        list2: Head of the second sorted linked list
        
    Returns:
        Head of the merged sorted linked list
    """
    # Create a dummy head to simplify logic
    dummy = ListNode(0)
    current = dummy
    
    # Merge lists while both have nodes
    while list1 and list2:
        if list1.val <= list2.val:
            current.next = list1
            list1 = list1.next
        else:
            current.next = list2
            list2 = list2.next
        current = current.next
    
    # Attach remaining nodes (at most one list has remaining nodes)
    current.next = list1 if list1 else list2
    
    return dummy.next


def merge_two_lists_recursive(list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
    """
    Merge two sorted linked lists using recursive approach.
    
    Time complexity: O(m + n)
    Space complexity: O(m + n) due to recursion stack
    
    Args:
        list1: Head of the first sorted linked list
        list2: Head of the second sorted linked list
        
    Returns:
        Head of the merged sorted linked list
    """
    # Base cases
    if not list1:
        return list2
    if not list2:
        return list1
    
    # Choose the smaller head and recursively merge the rest
    if list1.val <= list2.val:
        list1.next = merge_two_lists_recursive(list1.next, list2)
        return list1
    else:
        list2.next = merge_two_lists_recursive(list1, list2.next)
        return list2


def merge_two_lists_in_place(list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
    """
    In-place merge without dummy node for space optimization.
    
    Args:
        list1: Head of the first sorted linked list
        list2: Head of the second sorted linked list
        
    Returns:
        Head of the merged sorted linked list
    """
    if not list1:
        return list2
    if not list2:
        return list1
    
    # Ensure list1 starts with the smaller value
    if list1.val > list2.val:
        list1, list2 = list2, list1
    
    head = list1
    
    while list1.next and list2:
        if list1.next.val <= list2.val:
            list1 = list1.next
        else:
            # Insert list2 node between list1 and list1.next
            temp = list2.next
            list2.next = list1.next
            list1.next = list2
            list2 = temp
            list1 = list1.next
    
    # Attach remaining nodes from list2
    if list2:
        list1.next = list2
    
    return head
