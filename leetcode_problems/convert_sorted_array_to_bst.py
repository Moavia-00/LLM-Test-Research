"""
LeetCode Problem 108: Convert Sorted Array to Binary Search Tree
Difficulty: Easy

Given an integer array nums where the elements are sorted in ascending order, 
convert it to a height-balanced binary search tree.

A height-balanced binary tree is a binary tree in which the depth of the two 
subtrees of every node never differs by more than one.

Example 1:
    Input: nums = [-10,-3,0,5,9]
    Output: [0,-3,9,-10,null,5]
    Explanation: [0,-10,5,null,-3,null,9] is also accepted

Example 2:
    Input: nums = [1,3]
    Output: [3,1] or [1,null,3]

Constraints:
    - 1 <= nums.length <= 10^4
    - -10^4 <= nums[i] <= 10^4
    - nums is sorted in a strictly increasing order.
"""

from typing import List, Optional


class TreeNode:
    """Definition for a binary tree node."""
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def sorted_array_to_bst(nums: List[int]) -> Optional[TreeNode]:
    """
    Convert sorted array to height-balanced BST.
    
    The key insight is to always choose the middle element as root
    to ensure the tree remains balanced. This approach guarantees
    that the left and right subtrees differ in height by at most 1.
    
    Time complexity: O(n) where n is the length of nums
    Space complexity: O(log n) for recursion stack in balanced tree
    
    Args:
        nums: Sorted array in ascending order
        
    Returns:
        Root of the height-balanced BST
    """
    def construct_tree(nums: List[int], start: int, end: int) -> Optional[TreeNode]:
        """Helper function to recursively construct BST."""
        if start > end:
            return None
        
        # Choose middle element as root to maintain balance
        mid = (start + end) // 2
        node = TreeNode(nums[mid])
        
        if start == end:
            return node
        
        # Recursively construct left and right subtrees
        node.left = construct_tree(nums, start, mid - 1)
        node.right = construct_tree(nums, mid + 1, end)
        
        return node
    
    return construct_tree(nums, 0, len(nums) - 1)


def sorted_array_to_bst_iterative(nums: List[int]) -> Optional[TreeNode]:
    """
    Iterative approach using stack to convert sorted array to BST.
    
    Args:
        nums: Sorted array in ascending order
        
    Returns:
        Root of the height-balanced BST
    """
    if not nums:
        return None
    
    # Stack stores (node, start_index, end_index)
    mid = len(nums) // 2
    root = TreeNode(nums[mid])
    stack = [(root, 0, len(nums) - 1)]
    
    while stack:
        node, start, end = stack.pop()
        mid = (start + end) // 2
        
        # Process left subtree
        if start < mid:
            left_mid = (start + mid - 1) // 2
            node.left = TreeNode(nums[left_mid])
            stack.append((node.left, start, mid - 1))
        
        # Process right subtree
        if mid < end:
            right_mid = (mid + 1 + end) // 2
            node.right = TreeNode(nums[right_mid])
            stack.append((node.right, mid + 1, end))
    
    return root


def tree_to_array(root: Optional[TreeNode]) -> List[Optional[int]]:
    """
    Helper function to convert BST to array representation for testing.
    
    Args:
        root: Root of the binary tree
        
    Returns:
        Level-order array representation of the tree
    """
    if not root:
        return []
    
    result = []
    queue = [root]
    
    while queue:
        node = queue.pop(0)
        if node:
            result.append(node.val)
            queue.append(node.left)
            queue.append(node.right)
        else:
            result.append(None)
    
    # Remove trailing None values
    while result and result[-1] is None:
        result.pop()
    
    return result


def is_balanced(root: Optional[TreeNode]) -> bool:
    """
    Helper function to verify if tree is height-balanced.
    
    Args:
        root: Root of the binary tree
        
    Returns:
        True if tree is height-balanced, False otherwise
    """
    def height(node):
        if not node:
            return 0
        
        left_height = height(node.left)
        right_height = height(node.right)
        
        if left_height == -1 or right_height == -1:
            return -1
        
        if abs(left_height - right_height) > 1:
            return -1
        
        return max(left_height, right_height) + 1
    
    return height(root) != -1