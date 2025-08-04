"""
LeetCode Problem 101: Symmetric Tree
Difficulty: Easy

Given the root of a binary tree, check whether it is a mirror of itself 
(i.e., symmetric around its center).

Example 1:
    Input: root = [1,2,2,3,4,4,3]
    Output: true

Example 2:
    Input: root = [1,2,2,null,3,null,3]
    Output: false

Constraints:
    - The number of nodes in the tree is in the range [1, 1000].
    - -100 <= Node.val <= 100
"""

from typing import Optional


class TreeNode:
    """Definition for a binary tree node."""
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def is_symmetric(root: Optional[TreeNode]) -> bool:
    """
    Check if binary tree is symmetric using recursive approach.
    
    A tree is symmetric if the left subtree is a mirror reflection of the
    right subtree. This is checked by comparing corresponding nodes.
    
    Args:
        root: Root of the binary tree
        
    Returns:
        Boolean indicating whether the tree is symmetric
    """
    if not root:
        return True
    
    def is_mirror(left: Optional[TreeNode], right: Optional[TreeNode]) -> bool:
        """Helper function to check if two subtrees are mirrors."""
        if not left and not right:
            return True
        if not left or not right:
            return False
        
        return (left.val == right.val and 
                is_mirror(left.left, right.right) and 
                is_mirror(left.right, right.left))
    
    return is_mirror(root.left, root.right)


def is_symmetric_iterative(root: Optional[TreeNode]) -> bool:
    """
    Alternative iterative solution using queue.
    
    Args:
        root: Root of the binary tree
        
    Returns:
        Boolean indicating whether the tree is symmetric
    """
    if not root:
        return True
    
    queue = [root.left, root.right]
    
    while queue:
        left = queue.pop(0)
        right = queue.pop(0)
        
        if not left and not right:
            continue
        if not left or not right:
            return False
        if left.val != right.val:
            return False
        
        queue.append(left.left)
        queue.append(right.right)
        queue.append(left.right)
        queue.append(right.left)
    
    return True
