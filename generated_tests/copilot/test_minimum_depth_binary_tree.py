"""
Comprehensive pytest unit tests for maximum_depth_binary_tree.py

Tests cover:
- All three max depth algorithms: recursive, iterative BFS, iterative DFS
- TreeNode class functionality
- Edge cases: empty tree, single node, skewed trees
- Boundary conditions: constraint limits, balanced vs unbalanced trees
- Performance considerations for different algorithm approaches
- Complex tree structures and patterns
- Correctness verification across all implementations
"""

import pytest
import time
from typing import List, Optional
from leetcode_problems.maximum_depth_binary_tree import (
    TreeNode,
    max_depth,
    max_depth_iterative,
    max_depth_dfs_stack
)


def create_tree_from_list(values: List[Optional[int]]) -> Optional[TreeNode]:
    """
    Helper function to create a binary tree from a list representation.
    Uses level-order traversal where None represents missing nodes.
    """
    if not values or values[0] is None:
        return None
    
    root = TreeNode(values[0])
    queue = [root]
    i = 1
    
    while queue and i < len(values):
        node = queue.pop(0)
        
        # Add left child
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1
        
        # Add right child
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1
    
    return root


def tree_to_list(root: Optional[TreeNode]) -> List[Optional[int]]:
    """
    Helper function to convert binary tree back to list for verification.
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


class TestTreeNode:
    """Test the TreeNode class functionality."""
    
    def test_treenode_creation_default(self):
        """Test default TreeNode creation."""
        node = TreeNode()
        assert node.val == 0
        assert node.left is None
        assert node.right is None
    
    def test_treenode_creation_with_value(self):
        """Test TreeNode creation with specific value."""
        node = TreeNode(42)
        assert node.val == 42
        assert node.left is None
        assert node.right is None
    
    def test_treenode_creation_with_children(self):
        """Test TreeNode creation with left and right children."""
        left_child = TreeNode(1)
        right_child = TreeNode(2)
        parent = TreeNode(0, left_child, right_child)
        
        assert parent.val == 0
        assert parent.left == left_child
        assert parent.right == right_child
        assert parent.left.val == 1
        assert parent.right.val == 2
    
    def test_treenode_negative_value(self):
        """Test TreeNode creation with negative value."""
        node = TreeNode(-100)
        assert node.val == -100
    
    def test_treenode_boundary_values(self):
        """Test TreeNode with constraint boundary values."""
        min_node = TreeNode(-100)
        assert min_node.val == -100
        
        max_node = TreeNode(100)
        assert max_node.val == 100
    
    def test_treenode_chain_creation(self):
        """Test creating a chain of TreeNodes."""
        node3 = TreeNode(3)
        node2 = TreeNode(2, None, node3)
        node1 = TreeNode(1, None, node2)
        
        assert node1.val == 1
        assert node1.right.val == 2
        assert node1.right.right.val == 3
        assert node1.left is None


class TestHelperFunctions:
    """Test helper functions for creating and converting trees."""
    
    def test_create_tree_from_empty_list(self):
        """Test creating tree from empty list."""
        result = create_tree_from_list([])
        assert result is None
    
    def test_create_tree_from_none_list(self):
        """Test creating tree from list with None root."""
        result = create_tree_from_list([None])
        assert result is None
    
    def test_create_tree_single_node(self):
        """Test creating tree with single node."""
        result = create_tree_from_list([5])
        assert result.val == 5
        assert result.left is None
        assert result.right is None
    
    def test_create_tree_complete_binary_tree(self):
        """Test creating complete binary tree."""
        result = create_tree_from_list([1, 2, 3, 4, 5, 6, 7])
        
        assert result.val == 1
        assert result.left.val == 2
        assert result.right.val == 3
        assert result.left.left.val == 4
        assert result.left.right.val == 5
        assert result.right.left.val == 6
        assert result.right.right.val == 7
    
    def test_create_tree_with_missing_nodes(self):
        """Test creating tree with missing nodes."""
        result = create_tree_from_list([3, 9, 20, None, None, 15, 7])
        
        assert result.val == 3
        assert result.left.val == 9
        assert result.right.val == 20
        assert result.left.left is None
        assert result.left.right is None
        assert result.right.left.val == 15
        assert result.right.right.val == 7
    
    def test_tree_to_list_empty_tree(self):
        """Test converting empty tree to list."""
        result = tree_to_list(None)
        assert result == []
    
    def test_tree_to_list_single_node(self):
        """Test converting single node tree to list."""
        node = TreeNode(42)
        result = tree_to_list(node)
        assert result == [42]
    
    def test_tree_to_list_complete_tree(self):
        """Test converting complete tree to list."""
        tree = create_tree_from_list([1, 2, 3, 4, 5])
        result = tree_to_list(tree)
        assert result == [1, 2, 3, 4, 5]


class TestMaxDepthRecursive:
    """Test the recursive max depth implementation."""
    
    def test_max_depth_empty_tree(self):
        """Test max depth of empty tree."""
        result = max_depth(None)
        assert result == 0
    
    def test_max_depth_single_node(self):
        """Test max depth of single node tree."""
        tree = TreeNode(1)
        result = max_depth(tree)
        assert result == 1
    
    def test_max_depth_example_1_from_problem(self):
        """Test example 1 from problem statement."""
        tree = create_tree_from_list([3, 9, 20, None, None, 15, 7])
        result = max_depth(tree)
        assert result == 3
    
    def test_max_depth_example_2_from_problem(self):
        """Test example 2 from problem statement."""
        tree = create_tree_from_list([1, None, 2])
        result = max_depth(tree)
        assert result == 2
    
    def test_max_depth_left_skewed_tree(self):
        """Test max depth of left-skewed tree."""
        # Tree: 1 -> 2 -> 3 -> 4 (all left children)
        node4 = TreeNode(4)
        node3 = TreeNode(3, node4, None)
        node2 = TreeNode(2, node3, None)
        node1 = TreeNode(1, node2, None)
        
        result = max_depth(node1)
        assert result == 4
    
    def test_max_depth_right_skewed_tree(self):
        """Test max depth of right-skewed tree."""
        # Tree: 1 -> 2 -> 3 -> 4 (all right children)
        tree = create_tree_from_list([1, None, 2, None, 3, None, 4])
        result = max_depth(tree)
        assert result == 4
    
    def test_max_depth_balanced_tree(self):
        """Test max depth of perfectly balanced tree."""
        tree = create_tree_from_list([1, 2, 3, 4, 5, 6, 7])
        result = max_depth(tree)
        assert result == 3
    
    def test_max_depth_unbalanced_tree_left_heavy(self):
        """Test max depth of unbalanced tree (left-heavy)."""
        tree = create_tree_from_list([1, 2, 3, 4, 5, None, None, 6, 7])
        result = max_depth(tree)
        assert result == 4
    
    def test_max_depth_unbalanced_tree_right_heavy(self):
        """Test max depth of unbalanced tree (right-heavy)."""
        tree = create_tree_from_list([1, 2, 3, None, None, 4, 5, None, None, 6, 7])
        result = max_depth(tree)
        assert result == 4
    
    def test_max_depth_with_negative_values(self):
        """Test max depth with negative node values."""
        tree = create_tree_from_list([-100, -50, -75, -25, -10])
        result = max_depth(tree)
        assert result == 3
    
    def test_max_depth_single_left_child(self):
        """Test max depth with only left child."""
        tree = create_tree_from_list([1, 2, None])
        result = max_depth(tree)
        assert result == 2
    
    def test_max_depth_single_right_child(self):
        """Test max depth with only right child."""
        tree = create_tree_from_list([1, None, 2])
        result = max_depth(tree)
        assert result == 2


class TestMaxDepthIterative:
    """Test the iterative BFS max depth implementation."""
    
    def test_max_depth_iterative_empty_tree(self):
        """Test iterative max depth of empty tree."""
        result = max_depth_iterative(None)
        assert result == 0
    
    def test_max_depth_iterative_single_node(self):
        """Test iterative max depth of single node tree."""
        tree = TreeNode(1)
        result = max_depth_iterative(tree)
        assert result == 1
    
    def test_max_depth_iterative_example_1(self):
        """Test iterative version with example 1."""
        tree = create_tree_from_list([3, 9, 20, None, None, 15, 7])
        result = max_depth_iterative(tree)
        assert result == 3
    
    def test_max_depth_iterative_example_2(self):
        """Test iterative version with example 2."""
        tree = create_tree_from_list([1, None, 2])
        result = max_depth_iterative(tree)
        assert result == 2
    
    def test_max_depth_iterative_balanced_tree(self):
        """Test iterative max depth of balanced tree."""
        tree = create_tree_from_list([1, 2, 3, 4, 5, 6, 7])
        result = max_depth_iterative(tree)
        assert result == 3
    
    def test_max_depth_iterative_left_skewed(self):
        """Test iterative max depth of left-skewed tree."""
        node4 = TreeNode(4)
        node3 = TreeNode(3, node4, None)
        node2 = TreeNode(2, node3, None)
        node1 = TreeNode(1, node2, None)
        
        result = max_depth_iterative(node1)
        assert result == 4
    
    def test_max_depth_iterative_right_skewed(self):
        """Test iterative max depth of right-skewed tree."""
        node4 = TreeNode(4)
        node3 = TreeNode(3, None, node4)
        node2 = TreeNode(2, None, node3)
        node1 = TreeNode(1, None, node2)
        
        result = max_depth_iterative(node1)
        assert result == 4
    
    def test_max_depth_iterative_wide_tree(self):
        """Test iterative max depth with wide tree (tests queue performance)."""
        # Create a wide tree: root with many children at level 2
        tree = create_tree_from_list([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15])
        result = max_depth_iterative(tree)
        assert result == 4


class TestMaxDepthDfsStack:
    """Test the iterative DFS (stack-based) max depth implementation."""
    
    def test_max_depth_dfs_stack_empty_tree(self):
        """Test DFS stack max depth of empty tree."""
        result = max_depth_dfs_stack(None)
        assert result == 0
    
    def test_max_depth_dfs_stack_single_node(self):
        """Test DFS stack max depth of single node tree."""
        tree = TreeNode(1)
        result = max_depth_dfs_stack(tree)
        assert result == 1
    
    def test_max_depth_dfs_stack_example_1(self):
        """Test DFS stack version with example 1."""
        tree = create_tree_from_list([3, 9, 20, None, None, 15, 7])
        result = max_depth_dfs_stack(tree)
        assert result == 3
    
    def test_max_depth_dfs_stack_example_2(self):
        """Test DFS stack version with example 2."""
        tree = create_tree_from_list([1, None, 2])
        result = max_depth_dfs_stack(tree)
        assert result == 2
    
    def test_max_depth_dfs_stack_balanced_tree(self):
        """Test DFS stack max depth of balanced tree."""
        tree = create_tree_from_list([1, 2, 3, 4, 5, 6, 7])
        result = max_depth_dfs_stack(tree)
        assert result == 3
    
    def test_max_depth_dfs_stack_deep_tree(self):
        """Test DFS stack with deep tree."""
        # Create a deep tree manually
        current = TreeNode(1)
        root = current
        
        for i in range(2, 8):  # Create depth of 7
            current.left = TreeNode(i)
            current = current.left
        
        result = max_depth_dfs_stack(root)
        assert result == 7
    
    def test_max_depth_dfs_stack_unbalanced(self):
        """Test DFS stack with unbalanced tree."""
        tree = create_tree_from_list([1, 2, 3, 4, None, None, 5, 6, None, None, 7])
        result = max_depth_dfs_stack(tree)
        assert result == 4


class TestAlgorithmConsistency:
    """Test that all three algorithms produce consistent results."""
    
    @pytest.mark.parametrize("tree_data", [
        # Edge cases
        None,
        [1],
        [1, 2],
        [1, None, 2],
        
        # Examples from problem
        [3, 9, 20, None, None, 15, 7],
        [1, None, 2],
        
        # Balanced trees
        [1, 2, 3],
        [1, 2, 3, 4, 5, 6, 7],
        
        # Skewed trees
        [1, 2, None, 3, None, 4],
        [1, None, 2, None, 3, None, 4],
        
        # Complex trees
        [5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1],
        [-10, 9, 20, None, None, 15, 7, None, None, None, None, 3],
    ])
    def test_all_algorithms_consistency(self, tree_data):
        """Test that all algorithms produce the same result."""
        if tree_data is None:
            tree = None
        else:
            tree = create_tree_from_list(tree_data)
        
        # Test all algorithms
        result_recursive = max_depth(tree)
        result_iterative = max_depth_iterative(tree)
        result_dfs_stack = max_depth_dfs_stack(tree)
        
        # All should be equal
        assert result_recursive == result_iterative == result_dfs_stack
    
    def test_algorithms_with_constraint_boundary_values(self):
        """Test all algorithms with boundary values."""
        # Tree with boundary node values
        tree = create_tree_from_list([-100, 0, 100, -50, 50])
        
        result_recursive = max_depth(tree)
        result_iterative = max_depth_iterative(tree)
        result_dfs_stack = max_depth_dfs_stack(tree)
        
        assert result_recursive == result_iterative == result_dfs_stack == 3
    
    def test_algorithms_with_large_balanced_tree(self):
        """Test all algorithms with larger balanced tree."""
        # Create 4-level complete binary tree (15 nodes)
        tree_data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
        tree = create_tree_from_list(tree_data)
        
        result_recursive = max_depth(tree)
        result_iterative = max_depth_iterative(tree)
        result_dfs_stack = max_depth_dfs_stack(tree)
        
        assert result_recursive == result_iterative == result_dfs_stack == 4


class TestEdgeCasesAndBoundaries:
    """Test edge cases and boundary conditions."""
    
    def test_constraint_maximum_nodes_small(self):
        """Test with moderate number of nodes."""
        # Create a tree with about 31 nodes (5 levels complete)
        tree_data = list(range(1, 32))
        tree = create_tree_from_list(tree_data)
        
        result = max_depth(tree)
        assert result == 5
    
    def test_constraint_minimum_node_values(self):
        """Test with minimum constraint node values."""
        tree = create_tree_from_list([-100, -100, -100, -100])
        result = max_depth(tree)
        assert result == 3
    
    def test_constraint_maximum_node_values(self):
        """Test with maximum constraint node values."""
        tree = create_tree_from_list([100, 100, 100, 100, 100])
        result = max_depth(tree)
        assert result == 3
    
    def test_very_deep_left_chain(self):
        """Test with very deep left chain."""
        # Create deep left chain
        root = TreeNode(1)
        current = root
        
        for i in range(2, 21):  # Depth of 20
            current.left = TreeNode(i)
            current = current.left
        
        result = max_depth(root)
        assert result == 20
    
    def test_very_deep_right_chain(self):
        """Test with very deep right chain."""
        # Create deep right chain
        root = TreeNode(1)
        current = root
        
        for i in range(2, 21):  # Depth of 20
            current.right = TreeNode(i)
            current = current.right
        
        result = max_depth(root)
        assert result == 20
    
    def test_alternating_left_right_pattern(self):
        """Test with alternating left-right pattern."""
        root = TreeNode(1)
        current = root
        
        for i in range(2, 11):
            if i % 2 == 0:
                current.left = TreeNode(i)
                current = current.left
            else:
                current.right = TreeNode(i)
                current = current.right
        
        result = max_depth(root)
        assert result == 10


class TestPerformanceConsiderations:
    """Test performance characteristics of different algorithms."""
    
    def test_recursive_performance_balanced_tree(self):
        """Test recursive algorithm performance on balanced tree."""
        # Create balanced tree with moderate size
        tree_data = list(range(1, 128))  # 127 nodes, depth 7
        tree = create_tree_from_list(tree_data)
        
        start_time = time.time()
        result = max_depth(tree)
        end_time = time.time()
        
        assert result == 7
        assert end_time - start_time < 0.1  # Should be very fast
    
    def test_iterative_performance_wide_tree(self):
        """Test iterative BFS performance on wide tree."""
        # Create wide tree that might stress queue operations
        tree_data = list(range(1, 256))  # 255 nodes
        tree = create_tree_from_list(tree_data)
        
        start_time = time.time()
        result = max_depth_iterative(tree)
        end_time = time.time()
        
        assert result == 8
        assert end_time - start_time < 0.1  # Should be fast
    
    def test_dfs_stack_performance_deep_tree(self):
        """Test DFS stack performance on deep tree."""
        # Create moderately deep tree
        root = TreeNode(1)
        current = root
        
        for i in range(2, 101):  # Depth 100
            if i % 2 == 0:
                current.left = TreeNode(i)
                current = current.left
            else:
                current.right = TreeNode(i)
                current = current.right
        
        start_time = time.time()
        result = max_depth_dfs_stack(root)
        end_time = time.time()
        
        assert result == 100
        assert end_time - start_time < 0.1
    
    def test_algorithm_performance_comparison(self):
        """Compare performance of all three algorithms."""
        # Create test tree
        tree_data = list(range(1, 64))  # 63 nodes, depth 6
        tree = create_tree_from_list(tree_data)
        
        algorithms = [
            ("recursive", max_depth),
            ("iterative", max_depth_iterative),
            ("dfs_stack", max_depth_dfs_stack)
        ]
        
        results = {}
        
        for name, algorithm in algorithms:
            start_time = time.time()
            result = algorithm(tree)
            end_time = time.time()
            
            results[name] = {
                'result': result,
                'time': end_time - start_time
            }
        
        # All should produce same result
        expected_result = 6
        for name, data in results.items():
            assert data['result'] == expected_result
            assert data['time'] < 0.1  # All should be fast


class TestComplexTreeStructures:
    """Test complex and specific tree structures."""
    
    def test_fibonacci_tree_structure(self):
        """Test with Fibonacci-like tree structure."""
        # Create a tree that resembles Fibonacci pattern
        def create_fib_tree(n):
            if n <= 0:
                return None
            if n == 1:
                return TreeNode(1)
            
            root = TreeNode(n)
            root.left = create_fib_tree(n - 1)
            root.right = create_fib_tree(n - 2)
            return root
        
        tree = create_fib_tree(5)
        result = max_depth(tree)
        assert result == 5
    
    def test_complete_vs_incomplete_trees(self):
        """Test difference between complete and incomplete trees."""
        # Complete binary tree
        complete_tree = create_tree_from_list([1, 2, 3, 4, 5, 6, 7])
        complete_depth = max_depth(complete_tree)
        
        # Incomplete tree with same number of nodes but different structure
        incomplete_tree = create_tree_from_list([1, 2, None, 3, None, 4, None, 5, None, 6, None, 7])
        incomplete_depth = max_depth(incomplete_tree)
        
        assert complete_depth == 3
        assert incomplete_depth == 7
        assert incomplete_depth > complete_depth
    
    def test_mirror_tree_structures(self):
        """Test mirror tree structures."""
        # Left-heavy tree
        left_heavy = create_tree_from_list([1, 2, 3, 4, 5, None, None])
        
        # Right-heavy tree (mirror)
        right_heavy = create_tree_from_list([1, 2, 3, None, None, 4, 5])
        
        left_depth = max_depth(left_heavy)
        right_depth = max_depth(right_heavy)
        
        assert left_depth == right_depth == 3
    
    def test_tree_with_all_leaf_nodes_at_same_level(self):
        """Test tree where all leaf nodes are at the same level."""
        tree = create_tree_from_list([1, 2, 3, 4, 5, 6, 7])
        result = max_depth(tree)
        assert result == 3
        
        # Verify it's actually a complete tree by checking structure
        assert tree.left.left.left is None  # Level 4 should be empty
        assert tree.right.right.right is None
    
    def test_tree_with_mixed_depths(self):
        """Test tree with leaves at different levels."""
        # Create tree where leaves are at levels 2, 3, and 4
        tree = create_tree_from_list([1, 2, 3, 4, None, None, 5, None, 6])
        result = max_depth(tree)
        assert result == 4


class TestSpecialCases:
    """Test special cases and potential edge conditions."""
    
    def test_tree_with_zero_values(self):
        """Test tree containing zero values."""
        tree = create_tree_from_list([0, 0, 0, 0, 0])
        result = max_depth(tree)
        assert result == 3
    
    def test_tree_with_duplicate_values(self):
        """Test tree with duplicate values."""
        tree = create_tree_from_list([5, 5, 5, 5, 5, 5, 5])
        result = max_depth(tree)
        assert result == 3
    
    def test_tree_with_alternating_positive_negative(self):
        """Test tree with alternating positive and negative values."""
        tree = create_tree_from_list([1, -2, 3, -4, 5, -6, 7])
        result = max_depth(tree)
        assert result == 3
    
    def test_single_path_trees(self):
        """Test trees that form single paths."""
        # Zigzag path
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.left.right = TreeNode(3)
        root.left.right.left = TreeNode(4)
        root.left.right.left.right = TreeNode(5)
        
        result = max_depth(root)
        assert result == 5
    
    def test_tree_node_value_boundary_mixing(self):
        """Test tree with mixed boundary values."""
        tree = create_tree_from_list([-100, 0, 100, -50, 50, -75, 75])
        
        for algorithm in [max_depth, max_depth_iterative, max_depth_dfs_stack]:
            result = algorithm(tree)
            assert result == 3


if __name__ == "__main__":
    # Allow running tests directly
    pytest.main([__file__, "-v"])
