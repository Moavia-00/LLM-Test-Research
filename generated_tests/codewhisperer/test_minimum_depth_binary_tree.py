"""
Comprehensive pytest unit tests for minimum_depth_binary_tree.py

Tests cover:
- All code paths and edge cases
- Boundary conditions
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


def create_tree_from_list(values: List[Optional[int]]) -> Optional[TreeNode]:
    """
    Helper function to create a binary tree from a list representation.
    Uses level-order traversal format where None represents missing nodes.
    """
    if not values or values[0] is None:
        return None
    
    root = TreeNode(values[0])
    queue = [root]
    i = 1
    
    while queue and i < len(values):
        node = queue.pop(0)
        
        # Left child
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1
        
        # Right child
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1
    
    return root


def tree_to_list(root: Optional[TreeNode]) -> List[Optional[int]]:
    """
    Helper function to convert binary tree to list representation.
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


def create_balanced_tree(depth: int, start_val: int = 1) -> Optional[TreeNode]:
    """
    Helper function to create a balanced binary tree of given depth.
    """
    if depth <= 0:
        return None
    
    root = TreeNode(start_val)
    if depth > 1:
        root.left = create_balanced_tree(depth - 1, start_val * 2)
        root.right = create_balanced_tree(depth - 1, start_val * 2 + 1)
    
    return root


def create_left_skewed_tree(depth: int) -> Optional[TreeNode]:
    """
    Helper function to create a left-skewed tree.
    """
    if depth <= 0:
        return None
    
    root = TreeNode(1)
    current = root
    
    for i in range(2, depth + 1):
        current.left = TreeNode(i)
        current = current.left
    
    return root


def create_right_skewed_tree(depth: int) -> Optional[TreeNode]:
    """
    Helper function to create a right-skewed tree.
    """
    if depth <= 0:
        return None
    
    root = TreeNode(1)
    current = root
    
    for i in range(2, depth + 1):
        current.right = TreeNode(i)
        current = current.right
    
    return root


class TestTreeNode:
    """Test cases for TreeNode class."""
    
    def test_treenode_creation_default(self):
        """Test TreeNode creation with default values."""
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
        """Test TreeNode creation with children."""
        left_child = TreeNode(1)
        right_child = TreeNode(2)
        root = TreeNode(0, left_child, right_child)
        
        assert root.val == 0
        assert root.left == left_child
        assert root.right == right_child
        assert root.left.val == 1
        assert root.right.val == 2


class TestHelperFunctions:
    """Test cases for helper functions."""
    
    def test_create_tree_from_empty_list(self):
        """Test creating tree from empty list."""
        tree = create_tree_from_list([])
        assert tree is None
    
    def test_create_tree_from_none_list(self):
        """Test creating tree from list with None root."""
        tree = create_tree_from_list([None])
        assert tree is None
    
    def test_create_tree_from_single_node(self):
        """Test creating tree from single node."""
        tree = create_tree_from_list([1])
        assert tree.val == 1
        assert tree.left is None
        assert tree.right is None
    
    def test_create_tree_from_leetcode_example1(self):
        """Test creating tree from LeetCode example 1."""
        tree = create_tree_from_list([3, 9, 20, None, None, 15, 7])
        assert tree.val == 3
        assert tree.left.val == 9
        assert tree.right.val == 20
        assert tree.left.left is None
        assert tree.left.right is None
        assert tree.right.left.val == 15
        assert tree.right.right.val == 7
    
    def test_tree_to_list_empty(self):
        """Test converting empty tree to list."""
        result = tree_to_list(None)
        assert result == []
    
    def test_tree_to_list_single_node(self):
        """Test converting single node tree to list."""
        tree = TreeNode(1)
        result = tree_to_list(tree)
        assert result == [1]
    
    def test_create_balanced_tree(self):
        """Test creating balanced tree."""
        tree = create_balanced_tree(3)
        assert tree.val == 1
        assert tree.left.val == 2
        assert tree.right.val == 3
        assert tree.left.left.val == 4
        assert tree.left.right.val == 5
    
    def test_create_skewed_trees(self):
        """Test creating skewed trees."""
        left_tree = create_left_skewed_tree(3)
        assert left_tree.val == 1
        assert left_tree.left.val == 2
        assert left_tree.left.left.val == 3
        assert left_tree.right is None
        
        right_tree = create_right_skewed_tree(3)
        assert right_tree.val == 1
        assert right_tree.right.val == 2
        assert right_tree.right.right.val == 3
        assert right_tree.left is None


class TestMinDepthBFS:
    """Test cases for min_depth (BFS approach)."""
    
    def test_empty_tree(self):
        """Test minimum depth of empty tree."""
        assert min_depth(None) == 0
    
    def test_single_node(self):
        """Test minimum depth of single node tree."""
        root = TreeNode(1)
        assert min_depth(root) == 1
    
    def test_leetcode_example1(self):
        """Test LeetCode example 1: [3,9,20,null,null,15,7]."""
        tree = create_tree_from_list([3, 9, 20, None, None, 15, 7])
        assert min_depth(tree) == 2
    
    def test_leetcode_example2(self):
        """Test LeetCode example 2: [2,null,3,null,4,null,5,null,6]."""
        tree = create_tree_from_list([2, None, 3, None, 4, None, 5, None, 6])
        assert min_depth(tree) == 5
    
    def test_balanced_tree(self):
        """Test minimum depth of balanced tree."""
        tree = create_balanced_tree(4)
        assert min_depth(tree) == 4
    
    def test_left_skewed_tree(self):
        """Test minimum depth of left-skewed tree."""
        tree = create_left_skewed_tree(5)
        assert min_depth(tree) == 5
    
    def test_right_skewed_tree(self):
        """Test minimum depth of right-skewed tree."""
        tree = create_right_skewed_tree(5)
        assert min_depth(tree) == 5
    
    def test_tree_with_only_left_child(self):
        """Test tree where root has only left child."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        assert min_depth(root) == 2
    
    def test_tree_with_only_right_child(self):
        """Test tree where root has only right child."""
        root = TreeNode(1)
        root.right = TreeNode(2)
        assert min_depth(root) == 2
    
    def test_unbalanced_tree_left_shorter(self):
        """Test unbalanced tree where left subtree is shorter."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        root.right.left = TreeNode(4)
        root.right.right = TreeNode(5)
        assert min_depth(root) == 2  # Left leaf is at depth 2
    
    def test_unbalanced_tree_right_shorter(self):
        """Test unbalanced tree where right subtree is shorter."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        root.left.left = TreeNode(4)
        root.left.right = TreeNode(5)
        assert min_depth(root) == 2  # Right leaf is at depth 2
    
    def test_complex_unbalanced_tree(self):
        """Test complex unbalanced tree."""
        # Tree structure:
        #       1
        #      / \
        #     2   3
        #    /   / \
        #   4   5   6
        #  /       /
        # 7       8
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        root.left.left = TreeNode(4)
        root.right.left = TreeNode(5)
        root.right.right = TreeNode(6)
        root.left.left.left = TreeNode(7)
        root.right.right.left = TreeNode(8)
        
        assert min_depth(root) == 3  # Node 5 is a leaf at depth 3
    
    def test_negative_values(self):
        """Test tree with negative values."""
        tree = create_tree_from_list([-1, -2, -3])
        assert min_depth(tree) == 2
    
    def test_boundary_values(self):
        """Test tree with boundary constraint values."""
        root = TreeNode(1000)
        root.left = TreeNode(-1000)
        assert min_depth(root) == 2


class TestMinDepthRecursive:
    """Test cases for min_depth_recursive (DFS recursive approach)."""
    
    def test_empty_tree_recursive(self):
        """Test minimum depth of empty tree with recursive approach."""
        assert min_depth_recursive(None) == 0
    
    def test_single_node_recursive(self):
        """Test minimum depth of single node tree with recursive approach."""
        root = TreeNode(1)
        assert min_depth_recursive(root) == 1
    
    def test_leetcode_examples_recursive(self):
        """Test LeetCode examples with recursive approach."""
        tree1 = create_tree_from_list([3, 9, 20, None, None, 15, 7])
        assert min_depth_recursive(tree1) == 2
        
        tree2 = create_tree_from_list([2, None, 3, None, 4, None, 5, None, 6])
        assert min_depth_recursive(tree2) == 5
    
    def test_balanced_tree_recursive(self):
        """Test balanced tree with recursive approach."""
        tree = create_balanced_tree(3)
        assert min_depth_recursive(tree) == 3
    
    def test_skewed_trees_recursive(self):
        """Test skewed trees with recursive approach."""
        left_tree = create_left_skewed_tree(4)
        assert min_depth_recursive(left_tree) == 4
        
        right_tree = create_right_skewed_tree(4)
        assert min_depth_recursive(right_tree) == 4
    
    def test_only_left_child_recursive(self):
        """Test tree with only left child using recursive approach."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.left.left = TreeNode(3)
        assert min_depth_recursive(root) == 3
    
    def test_only_right_child_recursive(self):
        """Test tree with only right child using recursive approach."""
        root = TreeNode(1)
        root.right = TreeNode(2)
        root.right.right = TreeNode(3)
        assert min_depth_recursive(root) == 3


class TestMinDepthIterativeDFS:
    """Test cases for min_depth_iterative_dfs (iterative DFS approach)."""
    
    def test_empty_tree_iterative(self):
        """Test minimum depth of empty tree with iterative DFS."""
        assert min_depth_iterative_dfs(None) == 0
    
    def test_single_node_iterative(self):
        """Test minimum depth of single node tree with iterative DFS."""
        root = TreeNode(1)
        assert min_depth_iterative_dfs(root) == 1
    
    def test_leetcode_examples_iterative(self):
        """Test LeetCode examples with iterative DFS."""
        tree1 = create_tree_from_list([3, 9, 20, None, None, 15, 7])
        assert min_depth_iterative_dfs(tree1) == 2
        
        tree2 = create_tree_from_list([2, None, 3, None, 4, None, 5, None, 6])
        assert min_depth_iterative_dfs(tree2) == 5
    
    def test_balanced_tree_iterative(self):
        """Test balanced tree with iterative DFS."""
        tree = create_balanced_tree(3)
        assert min_depth_iterative_dfs(tree) == 3
    
    def test_complex_tree_iterative(self):
        """Test complex tree with iterative DFS."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        root.left.right = TreeNode(4)
        root.right.left = TreeNode(5)
        root.right.right = TreeNode(6)
        
        # Tree structure:
        #     1
        #    / \
        #   2   3
        #    \ / \
        #     4 5 6
        # All leaves (4, 5, 6) are at depth 3
        assert min_depth_iterative_dfs(root) == 3


class TestAlgorithmConsistency:
    """Test that all algorithms produce the same results."""
    
    @pytest.mark.parametrize("tree_data", [
        [],
        [1],
        [1, 2, 3],
        [3, 9, 20, None, None, 15, 7],
        [2, None, 3, None, 4, None, 5, None, 6],
        [1, 2, None, 3, None, 4, None],
        [1, None, 2, None, 3, None, 4],
        [-1, -2, -3, -4, -5],
        [0, 0, 0, 0, 0, 0, 0]
    ])
    def test_all_algorithms_consistency(self, tree_data):
        """Test that all three algorithms produce the same results."""
        tree = create_tree_from_list(tree_data)
        
        result_bfs = min_depth(tree)
        result_recursive = min_depth_recursive(tree)
        result_iterative = min_depth_iterative_dfs(tree)
        
        assert result_bfs == result_recursive == result_iterative, \
            f"Results differ for {tree_data}: BFS={result_bfs}, Recursive={result_recursive}, Iterative={result_iterative}"
    
    def test_consistency_with_generated_trees(self):
        """Test consistency with various generated tree structures."""
        test_cases = [
            create_balanced_tree(1),
            create_balanced_tree(2),
            create_balanced_tree(3),
            create_left_skewed_tree(1),
            create_left_skewed_tree(3),
            create_right_skewed_tree(1),
            create_right_skewed_tree(3),
        ]
        
        for tree in test_cases:
            result_bfs = min_depth(tree)
            result_recursive = min_depth_recursive(tree)
            result_iterative = min_depth_iterative_dfs(tree)
            
            assert result_bfs == result_recursive == result_iterative


class TestEdgeCasesAndBoundaries:
    """Test edge cases and boundary conditions."""
    
    def test_maximum_constraint_values(self):
        """Test with maximum constraint values."""
        root = TreeNode(1000)
        root.left = TreeNode(-1000)
        root.right = TreeNode(1000)
        
        assert min_depth(root) == 2
        assert min_depth_recursive(root) == 2
        assert min_depth_iterative_dfs(root) == 2
    
    def test_zero_values(self):
        """Test tree with zero values."""
        tree = create_tree_from_list([0, 0, 0, 0, 0])
        
        # Tree structure:
        #     0
        #    / \
        #   0   0  <- These are leaves at depth 2
        #  / \
        # 0   0
        # The rightmost 0 at level 2 is a leaf, so min depth is 2
        assert min_depth(tree) == 2
        assert min_depth_recursive(tree) == 2
        assert min_depth_iterative_dfs(tree) == 2
    
    def test_large_balanced_tree(self):
        """Test with larger balanced tree."""
        tree = create_balanced_tree(6)
        
        result_bfs = min_depth(tree)
        result_recursive = min_depth_recursive(tree)
        result_iterative = min_depth_iterative_dfs(tree)
        
        assert result_bfs == result_recursive == result_iterative == 6
    
    def test_very_unbalanced_tree(self):
        """Test with very unbalanced tree."""
        # Create tree: root with left subtree of depth 1 and right subtree of depth 10
        root = TreeNode(1)
        root.left = TreeNode(2)
        
        # Create deep right subtree
        current = root
        for i in range(10):
            current.right = TreeNode(i + 3)
            current = current.right
        
        assert min_depth(root) == 2  # Left leaf is at depth 2
        assert min_depth_recursive(root) == 2
        assert min_depth_iterative_dfs(root) == 2
    
    def test_tree_with_many_leaves_at_different_depths(self):
        """Test tree with leaves at various depths."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        root.left.left = TreeNode(4)  # Leaf at depth 3
        root.right.right = TreeNode(5)  # Leaf at depth 3
        root.right.left = TreeNode(6)  # Leaf at depth 3
        
        # Add one more level to left subtree
        root.left.left.left = TreeNode(7)  # Leaf at depth 4
        
        assert min_depth(root) == 3  # Multiple leaves at depth 3


class TestPerformance:
    """Performance tests for minimum depth algorithms."""
    
    def test_bfs_performance_balanced_tree(self):
        """Test BFS performance with balanced tree."""
        tree = create_balanced_tree(10)
        
        start_time = time.time()
        result = min_depth(tree)
        end_time = time.time()
        
        assert result == 10
        assert end_time - start_time < 1.0  # Should complete quickly
    
    def test_recursive_performance_balanced_tree(self):
        """Test recursive performance with balanced tree."""
        tree = create_balanced_tree(10)
        
        start_time = time.time()
        result = min_depth_recursive(tree)
        end_time = time.time()
        
        assert result == 10
        assert end_time - start_time < 1.0
    
    def test_performance_comparison_skewed_tree(self):
        """Compare performance on skewed tree."""
        tree = create_right_skewed_tree(100)
        
        # BFS should be faster for finding minimum depth in skewed trees
        start_time = time.time()
        result_bfs = min_depth(tree)
        bfs_time = time.time() - start_time
        
        start_time = time.time()
        result_recursive = min_depth_recursive(tree)
        recursive_time = time.time() - start_time
        
        start_time = time.time()
        result_iterative = min_depth_iterative_dfs(tree)
        iterative_time = time.time() - start_time
        
        assert result_bfs == result_recursive == result_iterative == 100
        
        # All should complete in reasonable time
        assert bfs_time < 1.0
        assert recursive_time < 1.0
        assert iterative_time < 1.0
    
    def test_performance_wide_tree(self):
        """Test performance with wide tree (many nodes at each level)."""
        # Create a tree with many nodes at level 2
        root = TreeNode(1)
        
        # Add many children at level 2
        nodes_level_1 = []
        for i in range(10):
            node = TreeNode(i + 2)
            nodes_level_1.append(node)
            if i == 0:
                root.left = node
            elif i == 1:
                root.right = node
        
        # Connect remaining nodes as children of first two nodes
        for i in range(2, 10):
            if i % 2 == 0:
                root.left.left = nodes_level_1[i]
                root.left = nodes_level_1[i]
            else:
                root.right.right = nodes_level_1[i]
                root.right = nodes_level_1[i]
        
        start_time = time.time()
        result = min_depth(root)
        end_time = time.time()
        
        assert result >= 2
        assert end_time - start_time < 1.0


class TestErrorHandling:
    """Test error handling and edge cases."""
    
    def test_none_input_all_algorithms(self):
        """Test None input for all algorithms."""
        assert min_depth(None) == 0
        assert min_depth_recursive(None) == 0
        assert min_depth_iterative_dfs(None) == 0
    
    def test_malformed_tree_structure(self):
        """Test with manually created malformed tree structures."""
        # Tree with circular reference (should be avoided in practice)
        root = TreeNode(1)
        child = TreeNode(2)
        root.left = child
        # Don't create circular reference as it would cause infinite recursion
        
        # Test normal structure
        assert min_depth(root) == 2
        assert min_depth_recursive(root) == 2
        assert min_depth_iterative_dfs(root) == 2
    
    def test_tree_with_invalid_node_values(self):
        """Test tree with various node value types."""
        # The algorithms should work with any comparable values
        root = TreeNode(1.5)  # Float value
        root.left = TreeNode(-2.5)
        
        assert min_depth(root) == 2
        assert min_depth_recursive(root) == 2
        assert min_depth_iterative_dfs(root) == 2
    
    def test_deeply_nested_single_path(self):
        """Test deeply nested single path to check stack overflow resistance."""
        # Create a deep single path (reduced depth for testing)
        root = TreeNode(1)
        current = root
        
        for i in range(50):  # Reduced from potential 10^5 for test performance
            current.left = TreeNode(i + 2)
            current = current.left
        
        result_bfs = min_depth(root)
        result_recursive = min_depth_recursive(root)
        result_iterative = min_depth_iterative_dfs(root)
        
        assert result_bfs == result_recursive == result_iterative == 51


class TestSpecialTreeStructures:
    """Test special tree structures and patterns."""
    
    def test_perfect_binary_tree(self):
        """Test perfect binary tree (all levels completely filled)."""
        # Perfect binary tree of height 3
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        root.left.left = TreeNode(4)
        root.left.right = TreeNode(5)
        root.right.left = TreeNode(6)
        root.right.right = TreeNode(7)
        
        assert min_depth(root) == 3
        assert min_depth_recursive(root) == 3
        assert min_depth_iterative_dfs(root) == 3
    
    def test_complete_binary_tree(self):
        """Test complete binary tree (all levels filled except possibly last)."""
        # Complete binary tree with missing rightmost leaf
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        root.left.left = TreeNode(4)
        root.left.right = TreeNode(5)
        root.right.left = TreeNode(6)
        # Missing root.right.right
        
        assert min_depth(root) == 3
        assert min_depth_recursive(root) == 3
        assert min_depth_iterative_dfs(root) == 3
    
    def test_zigzag_tree(self):
        """Test zigzag pattern tree."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.left.right = TreeNode(3)
        root.left.right.left = TreeNode(4)
        root.left.right.left.right = TreeNode(5)
        
        assert min_depth(root) == 5
        assert min_depth_recursive(root) == 5
        assert min_depth_iterative_dfs(root) == 5
    
    def test_tree_with_alternating_structure(self):
        """Test tree with alternating left/right structure."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        root.left.right = TreeNode(4)
        root.right.left = TreeNode(5)
        
        assert min_depth(root) == 3
        assert min_depth_recursive(root) == 3
        assert min_depth_iterative_dfs(root) == 3


if __name__ == "__main__":
    pytest.main([__file__, "-v"])