"""
LeetCode Problem 83: Remove Duplicates from Sorted List
Difficulty: Easy

Given the head of a sorted linked list, delete all duplicates such that each 
element appears only once. Return the linked list sorted as well.

Example 1:
    Input: head = [1,1,2]
    Output: [1,2]

Example 2:
    Input: head = [1,1,2,3,3]
    Output: [1,2,3]

Constraints:
    - The number of nodes in the list is in the range [0, 300].
    - -100 <= Node.val <= 100
    - The list is guaranteed to be sorted in ascending order.
"""

from typing import Optional


class ListNode:
    """Definition for singly-linked list."""
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def delete_duplicates(head: Optional[ListNode]) -> Optional[ListNode]:
    """
    Remove duplicate nodes from a sorted linked list.
    
    Since the list is sorted, duplicates will be consecutive.
    We traverse the list and skip nodes with duplicate values.
    
    Time complexity: O(n) where n is the number of nodes
    Space complexity: O(1) - only using constant extra space
    
    Args:
        head: Head of the sorted linked list
        
    Returns:
        Head of the modified list with duplicates removed
    """
    if not head:
        return None
    
    curr = head
    while curr and curr.next:
        if curr.val == curr.next.val:
            # Skip the duplicate node
            curr.next = curr.next.next
        else:
            # Move to next node only when no duplicate found
            curr = curr.next
    
    return head


def delete_duplicates_recursive(head: Optional[ListNode]) -> Optional[ListNode]:
    """
    Recursive approach to remove duplicates from sorted linked list.
    
    Args:
        head: Head of the sorted linked list
        
    Returns:
        Head of the modified list with duplicates removed
    """
    if not head or not head.next:
        return head
    
    # Recursively process the rest of the list
    head.next = delete_duplicates_recursive(head.next)
    
    # If current node has same value as next, skip current
    if head.val == head.next.val:
        return head.next
    
    return head


def list_to_array(head: Optional[ListNode]) -> list[int]:
    """
    Helper function to convert linked list to array for testing.
    
    Args:
        head: Head of the linked list
        
    Returns:
        Array representation of the linked list
    """
    result = []
    curr = head
    while curr:
        result.append(curr.val)
        curr = curr.next
    return result


def array_to_list(arr: list[int]) -> Optional[ListNode]:
    """
    Helper function to create linked list from array for testing.
    
    Args:
        arr: Array of integers
        
    Returns:
        Head of the created linked list
    """
    if not arr:
        return None
    
    head = ListNode(arr[0])
    curr = head
    for val in arr[1:]:
        curr.next = ListNode(val)
        curr = curr.next
    
    return head