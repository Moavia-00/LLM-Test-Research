"""
LeetCode Problem 206: Reverse Linked List
Difficulty: Easy

Given the head of a singly linked list, reverse the list, and return the reversed list.

Example 1:
    Input: head = [1,2,3,4,5]
    Output: [5,4,3,2,1]

Example 2:
    Input: head = [1,2]
    Output: [2,1]

Example 3:
    Input: head = []
    Output: []

Constraints:
    - The number of nodes in the list is the range [0, 5000].
    - -5000 <= Node.val <= 5000
"""

from typing import Optional


class ListNode:
    """Definition for singly-linked list."""
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def reverse_list(head: Optional[ListNode]) -> Optional[ListNode]:
    """
    Reverse linked list using iterative approach.
    
    Uses three pointers to reverse the direction of links:
    - prev: points to the previous node (initially None)
    - curr: points to the current node being processed
    - next_temp: temporarily stores the next node
    
    Time complexity: O(n) where n is the number of nodes
    Space complexity: O(1) - only using a constant amount of extra space
    
    Args:
        head: Head of the original linked list
        
    Returns:
        Head of the reversed linked list
    """
    if not head:
        return None
    
    prev = None
    curr = head
    
    while curr:
        next_temp = curr.next
        curr.next = prev
        prev = curr
        curr = next_temp
    
    return prev


def reverse_list_recursive(head: Optional[ListNode]) -> Optional[ListNode]:
    """
    Reverse linked list using recursive approach.
    
    The recursion goes to the end of the list, then reverses links
    on the way back up the call stack.
    
    Time complexity: O(n)
    Space complexity: O(n) due to recursion stack
    
    Args:
        head: Head of the original linked list
        
    Returns:
        Head of the reversed linked list
    """
    # Base case
    if not head or not head.next:
        return head
    
    # Recursively reverse the rest of the list
    reversed_head = reverse_list_recursive(head.next)
    
    # Reverse the current connection
    head.next.next = head
    head.next = None
    
    return reversed_head


def reverse_list_stack(head: Optional[ListNode]) -> Optional[ListNode]:
    """
    Alternative approach using a stack.
    
    Time complexity: O(n)
    Space complexity: O(n) for the stack
    
    Args:
        head: Head of the original linked list
        
    Returns:
        Head of the reversed linked list
    """
    if not head:
        return None
    
    stack = []
    current = head
    
    # Push all nodes onto stack
    while current:
        stack.append(current)
        current = current.next
    
    # Pop nodes and rebuild connections
    new_head = stack.pop()
    current = new_head
    
    while stack:
        current.next = stack.pop()
        current = current.next
    
    current.next = None
    return new_head
