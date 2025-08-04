"""
LeetCode Problem 124: Binary Tree Maximum Path Sum
Difficulty: Hard

A path in a binary tree is a sequence of nodes where each pair of adjacent nodes 
in the sequence has an edge connecting them. A node can only appear in the sequence 
at most once. Note that the path does not need to pass through the root.

The path sum of a path is the sum of the node's values in the path.
Given the root of a binary tree, return the maximum path sum of any non-empty path.

Example 1:
    Input: root = [1,2,3]
    Output: 6
    Explanation: The optimal path is 2 -> 1 -> 3 with a path sum of 2 + 1 + 3 = 6.

Example 2:
    Input: root = [-10,9,20,null,null,15,7]
    Output: 42
    Explanation: The optimal path is 15 -> 20 -> 7 with a path sum of 15 + 20 + 7 = 42.

Constraints:
    - The number of nodes in the tree is in the range [1, 3 * 10^4].
    - -1000 <= Node.val <= 1000
"""

from typing import Optional


class TreeNode:
    """Definition for a binary tree node."""
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def max_path_sum(root: Optional[TreeNode]) -> int:
    """
    Find the maximum path sum in a binary tree.
    
    This solution uses a recursive DFS approach where for each node, we calculate:
    1. The maximum path sum that can be extended to parent (one-sided path)
    2. The maximum path sum that goes through this node (full path)
    
    The key insight is that a path can either:
    - Go through the current node (left + node + right)
    - Extend from current node to parent (max(left, right) + node)
    
    Time complexity: O(n) where n is the number of nodes
    Space complexity: O(h) where h is the height of the tree
    
    Args:
        root: Root of the binary tree
        
    Returns:
        Maximum path sum in the tree
    """
    max_sum = float('-inf')
    
    def max_path_helper(node: Optional[TreeNode]) -> int:
        """Helper function that returns max path sum extending from this node."""
        nonlocal max_sum
        
        if not node:
            return 0
        
        # Get maximum path sums from left and right subtrees
        # Use max(0, path) to ignore negative paths
        left_max = max(0, max_path_helper(node.left))
        right_max = max(0, max_path_helper(node.right))
        
        # Maximum path sum going through current node
        current_max = node.val + left_max + right_max
        
        # Update global maximum
        max_sum = max(max_sum, current_max)
        
        # Return maximum path sum that can be extended to parent
        return node.val + max(left_max, right_max)
    
    max_path_helper(root)
    return max_sum


class Solution:
    """Class-based solution matching LeetCode format."""
    
    def __init__(self):
        self.max_sum = float('-inf')
    
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        """Public method following LeetCode naming convention."""
        self.max_sum = float('-inf')
        self._dfs(root)
        return self.max_sum
    
    def _dfs(self, node: Optional[TreeNode]) -> int:
        """Private helper method for DFS traversal."""
        if not node:
            return 0
        
        left_gain = max(0, self._dfs(node.left))
        right_gain = max(0, self._dfs(node.right))
        
        # Path sum going through current node
        path_sum = node.val + left_gain + right_gain
        
        # Update maximum path sum
        self.max_sum = max(self.max_sum, path_sum)
        
        # Return gain from current node
        return node.val + max(left_gain, right_gain)
