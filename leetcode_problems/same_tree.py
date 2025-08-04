"""
LeetCode Problem 100: Same Tree
Difficulty: Easy

Given the roots of two binary trees p and q, write a function to check if they are the same or not.
Two binary trees are considered the same if they are structurally identical, and the nodes have the same value.

Example 1:
    Input: p = [1,2,3], q = [1,2,3]
    Output: true

Example 2:
    Input: p = [1,2], q = [1,null,2]
    Output: false

Example 3:
    Input: p = [1,2,1], q = [1,1,2]
    Output: false

Constraints:
    - The number of nodes in both trees is in the range [0, 100].
    - -10^4 <= Node.val <= 10^4
"""

from typing import Optional


class TreeNode:
    """Definition for a binary tree node."""
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def is_same_tree(p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
    """
    Check if two binary trees are identical using iterative approach.
    
    This implementation uses a stack to traverse both trees simultaneously,
    comparing nodes at each step. Time complexity is O(n) where n is the
    number of nodes, and space complexity is O(h) where h is the height.
    
    Args:
        p: Root of the first binary tree
        q: Root of the second binary tree
        
    Returns:
        Boolean indicating whether the trees are identical
    """
    if not p and not q:
        return True
    
    stack = [(p, q)]
    
    while stack:
        node1, node2 = stack.pop()
        
        if node1 and node2 and node1.val == node2.val:
            stack.append((node1.left, node2.left))
            stack.append((node1.right, node2.right))
        else:
            if node1 != node2:  # One is None, other is not
                return False
    
    return True


def is_same_tree_recursive(p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
    """
    Alternative recursive solution for comparison.
    
    Args:
        p: Root of the first binary tree
        q: Root of the second binary tree
        
    Returns:
        Boolean indicating whether the trees are identical
    """
    if not p and not q:
        return True
    if not p or not q:
        return False
    if p.val != q.val:
        return False
    
    return (is_same_tree_recursive(p.left, q.left) and 
            is_same_tree_recursive(p.right, q.right))
