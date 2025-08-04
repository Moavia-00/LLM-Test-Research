"""
LeetCode Problem 104: Maximum Depth of Binary Tree
Difficulty: Easy

Given the root of a binary tree, return its maximum depth. A binary tree's 
maximum depth is the number of nodes along the longest path from the root 
node down to the farthest leaf node.

Example 1:
    Input: root = [3,9,20,null,null,15,7]
    Output: 3
    Explanation: The maximum depth is 3 levels: 3 -> 20 -> 7

Example 2:
    Input: root = [1,null,2]
    Output: 2

Constraints:
    - The number of nodes in the tree is in the range [0, 10^4]
    - -100 <= Node.val <= 100
"""

from typing import Optional
from collections import deque


class TreeNode:
    """Definition for a binary tree node."""
    def __init__(self, val: int = 0, left: Optional['TreeNode'] = None, right: Optional['TreeNode'] = None):
        self.val = val
        self.left = left
        self.right = right


def max_depth(root: Optional[TreeNode]) -> int:
    """
    Find the maximum depth of a binary tree using recursive DFS approach.
    
    This implementation uses depth-first search with recursion. For each node,
    we recursively calculate the depth of left and right subtrees, then return
    the maximum of the two plus 1 (for the current node).
    
    Time Complexity: O(n) where n is the number of nodes in the tree
    Space Complexity: O(h) where h is the height of the tree (recursion stack)
    
    Args:
        root: Root node of the binary tree
        
    Returns:
        Maximum depth of the tree as an integer
    """
    # Base case: empty tree has depth 0
    if not root:
        return 0
    
    # Recursively find depth of left and right subtrees
    left_depth = max_depth(root.left)
    right_depth = max_depth(root.right)
    
    # Current depth is 1 + maximum of left and right subtree depths
    return 1 + max(left_depth, right_depth)


def max_depth_iterative(root: Optional[TreeNode]) -> int:
    """
    Alternative iterative solution using level-order traversal (BFS).
    
    This implementation uses a queue to perform breadth-first search, processing
    nodes level by level. We count the number of levels to determine the depth.
    This approach is useful when we want to avoid recursion or need to process
    the tree level by level.
    
    Time Complexity: O(n) where n is the number of nodes in the tree
    Space Complexity: O(w) where w is the maximum width of the tree
    
    Args:
        root: Root node of the binary tree
        
    Returns:
        Maximum depth of the tree as an integer
    """
    if not root:
        return 0
    
    # Queue for level-order traversal, starting with root
    queue = deque([root])
    depth = 0
    
    # Process each level of the tree
    while queue:
        depth += 1
        level_size = len(queue)
        
        # Process all nodes at current level
        for _ in range(level_size):
            node = queue.popleft()
            
            # Add children to queue for next level
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
    
    return depth


def max_depth_dfs_stack(root: Optional[TreeNode]) -> int:
    """
    Alternative iterative DFS solution using explicit stack.
    
    This implementation simulates the recursive approach using an explicit stack
    to avoid recursion. We track both the node and its current depth as we
    traverse the tree depth-first.
    
    Time Complexity: O(n) where n is the number of nodes in the tree
    Space Complexity: O(h) where h is the height of the tree
    
    Args:
        root: Root node of the binary tree
        
    Returns:
        Maximum depth of the tree as an integer
    """
    if not root:
        return 0
    
    # Stack stores tuples of (node, current_depth)
    stack = [(root, 1)]
    max_depth_found = 0
    
    while stack:
        node, current_depth = stack.pop()
        
        # Update maximum depth if current is deeper
        max_depth_found = max(max_depth_found, current_depth)
        
        # Add children to stack with incremented depth
        if node.right:
            stack.append((node.right, current_depth + 1))
        if node.left:
            stack.append((node.left, current_depth + 1))
    
    return max_depth_found