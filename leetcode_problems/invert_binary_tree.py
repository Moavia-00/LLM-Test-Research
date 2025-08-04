"""
LeetCode Problem 226: Invert Binary Tree
Difficulty: Easy

Given the root of a binary tree, invert the tree, and return its root.

Example 1:
    Input: root = [4,2,7,1,3,6,9]
    Output: [4,7,2,9,6,3,1]

Example 2:
    Input: root = [2,1,3]
    Output: [2,3,1]

Example 3:
    Input: root = []
    Output: []

Constraints:
    - The number of nodes in the tree is in the range [0, 100].
    - -100 <= Node.val <= 100
"""

from typing import Optional
from collections import deque


class TreeNode:
    """Definition for a binary tree node."""
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def invert_tree(root: Optional[TreeNode]) -> Optional[TreeNode]:
    """
    Invert binary tree using recursive approach.
    
    Recursively swaps left and right children of each node.
    
    Time complexity: O(n) where n is number of nodes
    Space complexity: O(h) where h is height of tree (recursion stack)
    
    Args:
        root: Root of the binary tree to invert
        
    Returns:
        Root of the inverted binary tree
    """
    if not root:
        return None
    
    # Recursively invert left and right subtrees
    left_subtree = invert_tree(root.left)
    right_subtree = invert_tree(root.right)
    
    # Swap the subtrees
    root.left = right_subtree
    root.right = left_subtree
    
    return root


def invert_tree_iterative(root: Optional[TreeNode]) -> Optional[TreeNode]:
    """
    Invert binary tree using iterative approach with queue (BFS).
    
    Time complexity: O(n)
    Space complexity: O(w) where w is maximum width of tree
    
    Args:
        root: Root of the binary tree to invert
        
    Returns:
        Root of the inverted binary tree
    """
    if not root:
        return None
    
    queue = deque([root])
    
    while queue:
        current = queue.popleft()
        
        # Swap left and right children
        current.left, current.right = current.right, current.left
        
        # Add children to queue for processing
        if current.left:
            queue.append(current.left)
        if current.right:
            queue.append(current.right)
    
    return root


def invert_tree_iterative_stack(root: Optional[TreeNode]) -> Optional[TreeNode]:
    """
    Invert binary tree using iterative approach with stack (DFS).
    
    Args:
        root: Root of the binary tree to invert
        
    Returns:
        Root of the inverted binary tree
    """
    if not root:
        return None
    
    stack = [root]
    
    while stack:
        current = stack.pop()
        
        # Swap left and right children
        current.left, current.right = current.right, current.left
        
        # Add children to stack for processing
        if current.left:
            stack.append(current.left)
        if current.right:
            stack.append(current.right)
    
    return root
