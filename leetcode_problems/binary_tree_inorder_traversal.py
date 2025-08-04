"""
LeetCode Problem 94: Binary Tree Inorder Traversal
Difficulty: Easy

Given the root of a binary tree, return the inorder traversal of its nodes' values.
In inorder traversal, we visit nodes in the order: left subtree, root, right subtree.

Example 1:
    Input: root = [1,null,2,3]
    Output: [1,3,2]
    Explanation: Inorder traversal visits nodes in order: left, root, right

Example 2:
    Input: root = []
    Output: []

Example 3:
    Input: root = [1]
    Output: [1]

Constraints:
    - The number of nodes in the tree is in the range [0, 100]
    - -100 <= Node.val <= 100

Follow up: Recursive solution is trivial, could you do it iteratively?
"""

from typing import List, Optional


class TreeNode:
    """Definition for a binary tree node."""
    def __init__(self, val: int = 0, left: Optional['TreeNode'] = None, right: Optional['TreeNode'] = None):
        self.val = val
        self.left = left
        self.right = right


def inorder_traversal(root: Optional[TreeNode]) -> List[int]:
    """
    Perform inorder traversal using recursive approach.
    
    This is the most intuitive approach for tree traversal. We recursively
    visit the left subtree, process the current node, then visit the right
    subtree. The recursion naturally handles the call stack.
    
    Time Complexity: O(n) where n is the number of nodes
    Space Complexity: O(h) where h is the height of the tree (recursion stack)
    
    Args:
        root: Root node of the binary tree
        
    Returns:
        List of node values in inorder sequence
    """
    result = []
    
    def helper(node: Optional[TreeNode]) -> None:
        if not node:
            return
        
        # Traverse left subtree
        helper(node.left)
        
        # Process current node
        result.append(node.val)
        
        # Traverse right subtree
        helper(node.right)
    
    helper(root)
    return result


def inorder_traversal_iterative(root: Optional[TreeNode]) -> List[int]:
    """
    Perform inorder traversal using iterative approach with explicit stack.
    
    This implementation simulates the recursive call stack using an explicit
    stack data structure. We traverse as far left as possible, then process
    nodes and move to their right subtrees.
    
    Time Complexity: O(n) where n is the number of nodes
    Space Complexity: O(h) where h is the height of the tree (explicit stack)
    
    Args:
        root: Root node of the binary tree
        
    Returns:
        List of node values in inorder sequence
    """
    result = []
    stack = []
    current = root
    
    # Continue until we've processed all nodes
    while stack or current:
        # Go as far left as possible
        while current:
            stack.append(current)
            current = current.left
        
        # Process the node at top of stack
        current = stack.pop()
        result.append(current.val)
        
        # Move to right subtree
        current = current.right
    
    return result


def inorder_traversal_morris(root: Optional[TreeNode]) -> List[int]:
    """
    Perform inorder traversal using Morris traversal (O(1) space).
    
    Morris traversal uses threading to traverse the tree without using extra
    space for stack or recursion. We temporarily modify the tree structure
    by creating links from inorder predecessors to current nodes, then
    restore the original structure.
    
    Time Complexity: O(n) where n is the number of nodes
    Space Complexity: O(1) - no extra space used
    
    Args:
        root: Root node of the binary tree
        
    Returns:
        List of node values in inorder sequence
    """
    result = []
    current = root
    
    while current:
        if not current.left:
            # No left child, process current and move right
            result.append(current.val)
            current = current.right
        else:
            # Find inorder predecessor of current
            predecessor = current.left
            while predecessor.right and predecessor.right != current:
                predecessor = predecessor.right
            
            if not predecessor.right:
                # Create thread from predecessor to current
                predecessor.right = current
                current = current.left
            else:
                # Thread exists, remove it and process current
                predecessor.right = None
                result.append(current.val)
                current = current.right
    
    return result


def inorder_traversal_iterative_simple(root: Optional[TreeNode]) -> List[int]:
    """
    Alternative iterative approach using a different stack management strategy.
    
    This implementation uses a stack to store nodes along with a flag indicating
    whether the node should be processed or its children should be explored.
    This approach is more similar to how recursion works conceptually.
    
    Time Complexity: O(n) where n is the number of nodes
    Space Complexity: O(h) where h is the height of the tree
    
    Args:
        root: Root node of the binary tree
        
    Returns:
        List of node values in inorder sequence
    """
    if not root:
        return []
    
    result = []
    # Stack stores tuples of (node, is_processed)
    # is_processed=False means we need to explore children
    # is_processed=True means we need to add node value to result
    stack = [(root, False)]
    
    while stack:
        node, is_processed = stack.pop()
        
        if is_processed:
            # Node is ready to be processed
            result.append(node.val)
        else:
            # Need to explore children in reverse order (right, node, left)
            # because stack is LIFO
            if node.right:
                stack.append((node.right, False))
            
            # Mark current node for processing
            stack.append((node, True))
            
            if node.left:
                stack.append((node.left, False))
    
    return result