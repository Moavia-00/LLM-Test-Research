"""
Comprehensive pytest unit tests for minimum_depth_binary_tree.py

Tests cover:
- All three implementations (BFS, recursive DFS, iterative DFS)
- Complete code path coverage
- Edge cases and boundary conditions
- Performance considerations
- Error handling validation
"""

import pytest
import time
from typing import Optional, List
from leetcode_problems.minimum_depth_binary_tree import (
    TreeNode, 
    min_depth, 
    min_depth_recursive, 
    min_depth_iterative_dfs
)


class TestTreeNode:
    """Test the TreeNode class constructor and basic functionality."""
    
    def test_tree_node_default_initialization(self):
        """Test TreeNode with default parameters."""
        node = TreeNode()
        assert node.val == 0
        assert node.left is None
        assert node.right is None
    
    def test_tree_node_with_value(self):
        """Test TreeNode with custom value."""
        node = TreeNode(42)
        assert node.val == 42
        assert node.left is None
        assert node.right is None
    
    def test_tree_node_with_children(self):
        """Test TreeNode with left and right children."""
        left_child = TreeNode(1)
        right_child = TreeNode(2)
        parent = TreeNode(0, left_child, right_child)
        
        assert parent.val == 0
        assert parent.left is left_child
        assert parent.right is right_child
    
    def test_tree_node_boundary_values(self):
        """Test TreeNode with boundary values from constraints."""
        min_node = TreeNode(-1000)
        max_node = TreeNode(1000)
        
        assert min_node.val == -1000
        assert max_node.val == 1000


class TestMinDepthBFS:
    """Test the BFS implementation (min_depth function)."""
    
    def test_empty_tree(self):
        """Test with None root."""
        assert min_depth(None) == 0
    
    def test_single_node(self):
        """Test with single node tree."""
        root = TreeNode(1)
        assert min_depth(root) == 1
    
    def test_single_node_boundary_values(self):
        """Test single node with boundary values."""
        min_root = TreeNode(-1000)
        max_root = TreeNode(1000)
        
        assert min_depth(min_root) == 1
        assert min_depth(max_root) == 1
    
    def test_two_nodes_left_child_only(self):
        """Test tree with only left child."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        assert min_depth(root) == 2
    
    def test_two_nodes_right_child_only(self):
        """Test tree with only right child."""
        root = TreeNode(1)
        root.right = TreeNode(2)
        assert min_depth(root) == 2
    
    def test_balanced_tree_depth_2(self):
        """Test balanced tree with depth 2."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        assert min_depth(root) == 2
    
    def test_balanced_tree_depth_3(self):
        """Test balanced tree with depth 3."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        root.left.left = TreeNode(4)
        root.left.right = TreeNode(5)
        root.right.left = TreeNode(6)
        root.right.right = TreeNode(7)
        assert min_depth(root) == 3
    
    def test_left_skewed_tree(self):
        """Test heavily left-skewed tree."""
        root = TreeNode(1)
        current = root
        for i in range(2, 6):
            current.left = TreeNode(i)
            current = current.left
        assert min_depth(root) == 5
    
    def test_right_skewed_tree(self):
        """Test heavily right-skewed tree."""
        root = TreeNode(1)
        current = root
        for i in range(2, 6):
            current.right = TreeNode(i)
            current = current.right
        assert min_depth(root) == 5
    
    def test_unbalanced_tree_min_depth_left(self):
        """Test unbalanced tree where minimum depth is on left side."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        root.right.left = TreeNode(4)
        root.right.right = TreeNode(5)
        root.right.left.left = TreeNode(6)
        assert min_depth(root) == 2  # Left side has leaf at depth 2
    
    def test_unbalanced_tree_min_depth_right(self):
        """Test unbalanced tree where minimum depth is on right side."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        root.left.left = TreeNode(4)
        root.left.right = TreeNode(5)
        root.left.left.left = TreeNode(6)
        assert min_depth(root) == 2  # Right side has leaf at depth 2
    
    def test_example_1_from_problem(self):
        """Test Example 1: root = [3,9,20,null,null,15,7], Output: 2"""
        root = TreeNode(3)
        root.left = TreeNode(9)
        root.right = TreeNode(20)
        root.right.left = TreeNode(15)
        root.right.right = TreeNode(7)
        assert min_depth(root) == 2
    
    def test_example_2_from_problem(self):
        """Test Example 2: root = [2,null,3,null,4,null,5,null,6], Output: 5"""
        root = TreeNode(2)
        root.right = TreeNode(3)
        root.right.right = TreeNode(4)
        root.right.right.right = TreeNode(5)
        root.right.right.right.right = TreeNode(6)
        assert min_depth(root) == 5


class TestMinDepthRecursive:
    """Test the recursive DFS implementation."""
    
    def test_empty_tree(self):
        """Test with None root."""
        assert min_depth_recursive(None) == 0
    
    def test_single_node(self):
        """Test with single node tree."""
        root = TreeNode(1)
        assert min_depth_recursive(root) == 1
    
    def test_two_nodes_left_child_only(self):
        """Test tree with only left child."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        assert min_depth_recursive(root) == 2
    
    def test_two_nodes_right_child_only(self):
        """Test tree with only right child."""
        root = TreeNode(1)
        root.right = TreeNode(2)
        assert min_depth_recursive(root) == 2
    
    def test_balanced_tree_depth_2(self):
        """Test balanced tree with depth 2."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        assert min_depth_recursive(root) == 2
    
    def test_left_skewed_tree(self):
        """Test heavily left-skewed tree."""
        root = TreeNode(1)
        current = root
        for i in range(2, 6):
            current.left = TreeNode(i)
            current = current.left
        assert min_depth_recursive(root) == 5
    
    def test_right_skewed_tree(self):
        """Test heavily right-skewed tree."""
        root = TreeNode(1)
        current = root
        for i in range(2, 6):
            current.right = TreeNode(i)
            current = current.right
        assert min_depth_recursive(root) == 5
    
    def test_example_1_from_problem(self):
        """Test Example 1: root = [3,9,20,null,null,15,7], Output: 2"""
        root = TreeNode(3)
        root.left = TreeNode(9)
        root.right = TreeNode(20)
        root.right.left = TreeNode(15)
        root.right.right = TreeNode(7)
        assert min_depth_recursive(root) == 2
    
    def test_example_2_from_problem(self):
        """Test Example 2: root = [2,null,3,null,4,null,5,null,6], Output: 5"""
        root = TreeNode(2)
        root.right = TreeNode(3)
        root.right.right = TreeNode(4)
        root.right.right.right = TreeNode(5)
        root.right.right.right.right = TreeNode(6)
        assert min_depth_recursive(root) == 5


class TestMinDepthIterativeDFS:
    """Test the iterative DFS implementation."""
    
    def test_empty_tree(self):
        """Test with None root."""
        assert min_depth_iterative_dfs(None) == 0
    
    def test_single_node(self):
        """Test with single node tree."""
        root = TreeNode(1)
        assert min_depth_iterative_dfs(root) == 1
    
    def test_two_nodes_left_child_only(self):
        """Test tree with only left child."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        assert min_depth_iterative_dfs(root) == 2
    
    def test_two_nodes_right_child_only(self):
        """Test tree with only right child."""
        root = TreeNode(1)
        root.right = TreeNode(2)
        assert min_depth_iterative_dfs(root) == 2
    
    def test_balanced_tree_depth_2(self):
        """Test balanced tree with depth 2."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        assert min_depth_iterative_dfs(root) == 2
    
    def test_left_skewed_tree(self):
        """Test heavily left-skewed tree."""
        root = TreeNode(1)
        current = root
        for i in range(2, 6):
            current.left = TreeNode(i)
            current = current.left
        assert min_depth_iterative_dfs(root) == 5
    
    def test_right_skewed_tree(self):
        """Test heavily right-skewed tree."""
        root = TreeNode(1)
        current = root
        for i in range(2, 6):
            current.right = TreeNode(i)
            current = current.right
        assert min_depth_iterative_dfs(root) == 5
    
    def test_example_1_from_problem(self):
        """Test Example 1: root = [3,9,20,null,null,15,7], Output: 2"""
        root = TreeNode(3)
        root.left = TreeNode(9)
        root.right = TreeNode(20)
        root.right.left = TreeNode(15)
        root.right.right = TreeNode(7)
        assert min_depth_iterative_dfs(root) == 2
    
    def test_example_2_from_problem(self):
        """Test Example 2: root = [2,null,3,null,4,null,5,null,6], Output: 5"""
        root = TreeNode(2)
        root.right = TreeNode(3)
        root.right.right = TreeNode(4)
        root.right.right.right = TreeNode(5)
        root.right.right.right.right = TreeNode(6)
        assert min_depth_iterative_dfs(root) == 5


class TestAllImplementationsConsistency:
    """Test that all three implementations produce consistent results."""
    
    @pytest.mark.parametrize("tree_factory", [
        lambda: None,  # Empty tree
        lambda: TreeNode(1),  # Single node
        lambda: _create_balanced_tree(3),  # Balanced tree depth 3
        lambda: _create_left_skewed_tree(4),  # Left skewed tree
        lambda: _create_right_skewed_tree(4),  # Right skewed tree
        lambda: _create_example_1_tree(),  # Problem example 1
        lambda: _create_example_2_tree(),  # Problem example 2
    ])
    def test_all_implementations_consistent(self, tree_factory):
        """Test that all implementations return the same result for various trees."""
        tree = tree_factory()
        
        bfs_result = min_depth(tree)
        recursive_result = min_depth_recursive(tree)
        iterative_result = min_depth_iterative_dfs(tree)
        
        assert bfs_result == recursive_result == iterative_result


class TestPerformance:
    """Test performance characteristics of different implementations."""
    
    def test_bfs_performance_on_wide_tree(self):
        """Test BFS performance on wide tree (should be optimal)."""
        # Create a wide tree where BFS should find answer quickly
        root = TreeNode(1)
        root.left = TreeNode(2)  # This is a leaf at depth 2
        root.right = TreeNode(3)
        
        # Add many nodes to right subtree to make it deep
        current = root.right
        for i in range(4, 20):
            current.left = TreeNode(i)
            current = current.left
        
        start_time = time.time()
        result = min_depth(root)
        bfs_time = time.time() - start_time
        
        assert result == 2
        assert bfs_time < 0.01  # Should be very fast
    
    def test_recursive_performance_balanced_tree(self):
        """Test recursive performance on balanced tree."""
        tree = _create_balanced_tree(4)
        
        start_time = time.time()
        result = min_depth_recursive(tree)
        recursive_time = time.time() - start_time
        
        assert result == 4
        assert recursive_time < 0.01  # Should be reasonably fast
    
    def test_deep_tree_stack_safety(self):
        """Test that recursive implementation handles reasonably deep trees."""
        # Create a tree with depth 100 (left skewed)
        root = TreeNode(1)
        current = root
        for i in range(2, 102):
            current.left = TreeNode(i)
            current = current.left
        
        # All implementations should handle this depth
        assert min_depth(root) == 101
        assert min_depth_recursive(root) == 101
        assert min_depth_iterative_dfs(root) == 101


class TestEdgeCasesAndBoundaryConditions:
    """Test edge cases and boundary conditions."""
    
    def test_tree_with_max_constraint_nodes(self):
        """Test tree with maximum node values."""
        root = TreeNode(1000)
        root.left = TreeNode(-1000)
        root.right = TreeNode(0)
        
        assert min_depth(root) == 2
        assert min_depth_recursive(root) == 2
        assert min_depth_iterative_dfs(root) == 2
    
    def test_asymmetric_tree_complex(self):
        """Test complex asymmetric tree structure."""
        #       1
        #      / \
        #     2   3  <- 3 is a leaf at depth 2
        #    /      
        #   4       
        #  / \     
        # 6   7   
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)  # This is a leaf at depth 2
        root.left.left = TreeNode(4)
        root.left.left.left = TreeNode(6)
        root.left.left.right = TreeNode(7)
        
        # Minimum depth should be 2 (path 1->3)
        assert min_depth(root) == 2
        assert min_depth_recursive(root) == 2
        assert min_depth_iterative_dfs(root) == 2
    
    def test_large_values_small_tree(self):
        """Test small tree with large node values."""
        root = TreeNode(999999)
        root.left = TreeNode(-999999)
        
        assert min_depth(root) == 2
        assert min_depth_recursive(root) == 2
        assert min_depth_iterative_dfs(root) == 2


# Helper functions for creating test trees
def _create_balanced_tree(depth: int) -> Optional[TreeNode]:
    """Create a complete balanced binary tree of given depth."""
    if depth <= 0:
        return None
    
    root = TreeNode(1)
    queue = [(root, 1)]
    node_val = 2
    
    while queue:
        node, current_depth = queue.pop(0)
        
        if current_depth < depth:
            node.left = TreeNode(node_val)
            node.right = TreeNode(node_val + 1)
            node_val += 2
            
            queue.append((node.left, current_depth + 1))
            queue.append((node.right, current_depth + 1))
    
    return root


def _create_left_skewed_tree(depth: int) -> Optional[TreeNode]:
    """Create a left-skewed tree of given depth."""
    if depth <= 0:
        return None
    
    root = TreeNode(1)
    current = root
    
    for i in range(2, depth + 1):
        current.left = TreeNode(i)
        current = current.left
    
    return root


def _create_right_skewed_tree(depth: int) -> Optional[TreeNode]:
    """Create a right-skewed tree of given depth."""
    if depth <= 0:
        return None
    
    root = TreeNode(1)
    current = root
    
    for i in range(2, depth + 1):
        current.right = TreeNode(i)
        current = current.right
    
    return root


def _create_example_1_tree() -> TreeNode:
    """Create the tree from problem Example 1."""
    root = TreeNode(3)
    root.left = TreeNode(9)
    root.right = TreeNode(20)
    root.right.left = TreeNode(15)
    root.right.right = TreeNode(7)
    return root


def _create_example_2_tree() -> TreeNode:
    """Create the tree from problem Example 2."""
    root = TreeNode(2)
    root.right = TreeNode(3)
    root.right.right = TreeNode(4)
    root.right.right.right = TreeNode(5)
    root.right.right.right.right = TreeNode(6)
    return root


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"]) 