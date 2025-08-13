"""
Comprehensive pytest unit tests for minimum depth binary tree implementations.
Tests cover BFS, recursive DFS, and iterative DFS approaches.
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
    """Test the TreeNode class itself."""
    
    def test_node_creation_default_values(self):
        """Test TreeNode creation with default values."""
        node = TreeNode()
        assert node.val == 0
        assert node.left is None
        assert node.right is None
    
    def test_node_creation_with_value(self):
        """Test TreeNode creation with specified value."""
        node = TreeNode(42)
        assert node.val == 42
        assert node.left is None
        assert node.right is None
    
    def test_node_creation_with_children(self):
        """Test TreeNode creation with children."""
        left = TreeNode(1)
        right = TreeNode(2)
        root = TreeNode(0, left, right)
        
        assert root.val == 0
        assert root.left == left
        assert root.right == right


class TestMinDepthBFS:
    """Test the BFS implementation of min_depth."""
    
    def test_empty_tree(self):
        """Test minimum depth of empty tree."""
        assert min_depth(None) == 0
    
    def test_single_node(self):
        """Test minimum depth of tree with single node."""
        root = TreeNode(1)
        assert min_depth(root) == 1
    
    def test_balanced_tree_depth_2(self):
        """Test balanced tree with depth 2."""
        #     3
        #    / \
        #   9  20
        root = TreeNode(3)
        root.left = TreeNode(9)
        root.right = TreeNode(20)
        assert min_depth(root) == 2
    
    def test_balanced_tree_depth_3(self):
        """Test balanced tree with depth 3."""
        #       3
        #     /   \
        #    9    20
        #        /  \
        #       15   7
        root = TreeNode(3)
        root.left = TreeNode(9)
        root.right = TreeNode(20)
        root.right.left = TreeNode(15)
        root.right.right = TreeNode(7)
        assert min_depth(root) == 2
    
    def test_left_skewed_tree(self):
        """Test left-skewed tree."""
        #     2
        #      \
        #       3
        #        \
        #         4
        #          \
        #           5
        #            \
        #             6
        root = TreeNode(2)
        root.right = TreeNode(3)
        root.right.right = TreeNode(4)
        root.right.right.right = TreeNode(5)
        root.right.right.right.right = TreeNode(6)
        assert min_depth(root) == 5
    
    def test_right_skewed_tree(self):
        """Test right-skewed tree."""
        #         6
        #       /
        #     5
        #   /
        # 4
        root = TreeNode(6)
        root.left = TreeNode(5)
        root.left.left = TreeNode(4)
        assert min_depth(root) == 3
    
    def test_unbalanced_tree_left_shorter(self):
        """Test unbalanced tree where left path is shorter."""
        #       1
        #     /   \
        #    2     3
        #         / \
        #        4   5
        #           /
        #          6
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        root.right.left = TreeNode(4)
        root.right.right = TreeNode(5)
        root.right.right.left = TreeNode(6)
        assert min_depth(root) == 2
    
    def test_unbalanced_tree_right_shorter(self):
        """Test unbalanced tree where right path is shorter."""
        #       1
        #     /   \
        #    2     3
        #   / \
        #  4   5
        #     /
        #    6
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        root.left.left = TreeNode(4)
        root.left.right = TreeNode(5)
        root.left.right.left = TreeNode(6)
        assert min_depth(root) == 2
    
    def test_negative_values(self):
        """Test tree with negative node values."""
        root = TreeNode(-1000)
        root.left = TreeNode(-500)
        root.right = TreeNode(1000)
        assert min_depth(root) == 2
    
    def test_complex_tree_structure(self):
        """Test complex tree with multiple paths."""
        #           1
        #         /   \
        #        2     3
        #       / \   / \
        #      4   5 6   7
        #     /         /
        #    8         9
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        root.left.left = TreeNode(4)
        root.left.right = TreeNode(5)
        root.right.left = TreeNode(6)
        root.right.right = TreeNode(7)
        root.left.left.left = TreeNode(8)
        root.right.right.left = TreeNode(9)
        assert min_depth(root) == 3


class TestMinDepthRecursive:
    """Test the recursive DFS implementation."""
    
    def test_empty_tree(self):
        """Test minimum depth of empty tree."""
        assert min_depth_recursive(None) == 0
    
    def test_single_node(self):
        """Test minimum depth of tree with single node."""
        root = TreeNode(1)
        assert min_depth_recursive(root) == 1
    
    def test_only_left_child(self):
        """Test tree with only left child."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        assert min_depth_recursive(root) == 2
    
    def test_only_right_child(self):
        """Test tree with only right child."""
        root = TreeNode(1)
        root.right = TreeNode(2)
        assert min_depth_recursive(root) == 2
    
    def test_balanced_tree(self):
        """Test balanced tree."""
        root = TreeNode(3)
        root.left = TreeNode(9)
        root.right = TreeNode(20)
        root.right.left = TreeNode(15)
        root.right.right = TreeNode(7)
        assert min_depth_recursive(root) == 2
    
    def test_deep_left_shallow_right(self):
        """Test tree with deep left subtree and shallow right."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.left.left = TreeNode(3)
        root.left.left.left = TreeNode(4)
        root.right = TreeNode(5)
        assert min_depth_recursive(root) == 2
    
    def test_chain_tree_left(self):
        """Test chain-like tree going left."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.left.left = TreeNode(3)
        assert min_depth_recursive(root) == 3
    
    def test_chain_tree_right(self):
        """Test chain-like tree going right."""
        root = TreeNode(1)
        root.right = TreeNode(2)
        root.right.right = TreeNode(3)
        assert min_depth_recursive(root) == 3
    
    def test_boundary_values(self):
        """Test with boundary node values."""
        root = TreeNode(-1000)
        root.left = TreeNode(1000)
        assert min_depth_recursive(root) == 2


class TestMinDepthIterativeDFS:
    """Test the iterative DFS implementation."""
    
    def test_empty_tree(self):
        """Test minimum depth of empty tree."""
        assert min_depth_iterative_dfs(None) == 0
    
    def test_single_node(self):
        """Test minimum depth of tree with single node."""
        root = TreeNode(1)
        assert min_depth_iterative_dfs(root) == 1
    
    def test_balanced_tree(self):
        """Test balanced tree."""
        root = TreeNode(3)
        root.left = TreeNode(9)
        root.right = TreeNode(20)
        assert min_depth_iterative_dfs(root) == 2
    
    def test_left_heavy_tree(self):
        """Test left-heavy tree."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.left.left = TreeNode(3)
        root.left.left.left = TreeNode(4)
        root.right = TreeNode(5)
        assert min_depth_iterative_dfs(root) == 2
    
    def test_right_heavy_tree(self):
        """Test right-heavy tree."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        root.right.right = TreeNode(4)
        root.right.right.right = TreeNode(5)
        assert min_depth_iterative_dfs(root) == 2
    
    def test_wide_tree(self):
        """Test wide tree with many leaf nodes."""
        #        1
        #      /   \
        #     2     3
        #    / \   / \
        #   4   5 6   7
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        root.left.left = TreeNode(4)
        root.left.right = TreeNode(5)
        root.right.left = TreeNode(6)
        root.right.right = TreeNode(7)
        assert min_depth_iterative_dfs(root) == 3


class TestImplementationConsistency:
    """Test that all implementations produce consistent results."""
    
    def create_test_tree_1(self) -> TreeNode:
        """Create test tree 1."""
        #     3
        #   /   \
        #  9    20
        #      /  \
        #     15   7
        root = TreeNode(3)
        root.left = TreeNode(9)
        root.right = TreeNode(20)
        root.right.left = TreeNode(15)
        root.right.right = TreeNode(7)
        return root
    
    def create_test_tree_2(self) -> TreeNode:
        """Create test tree 2 - skewed."""
        root = TreeNode(2)
        root.right = TreeNode(3)
        root.right.right = TreeNode(4)
        root.right.right.right = TreeNode(5)
        root.right.right.right.right = TreeNode(6)
        return root
    
    def create_test_tree_3(self) -> TreeNode:
        """Create test tree 3 - complex."""
        #         1
        #       /   \
        #      2     3
        #     / \     \
        #    4   5     6
        #   /         /
        #  7         8
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        root.left.left = TreeNode(4)
        root.left.right = TreeNode(5)
        root.right.right = TreeNode(6)
        root.left.left.left = TreeNode(7)
        root.right.right.left = TreeNode(8)
        return root
    
    def test_consistency_tree_1(self):
        """Test all implementations give same result for tree 1."""
        tree = self.create_test_tree_1()
        
        result_bfs = min_depth(tree)
        result_recursive = min_depth_recursive(tree)
        result_iterative = min_depth_iterative_dfs(tree)
        
        assert result_bfs == result_recursive == result_iterative == 2
    
    def test_consistency_tree_2(self):
        """Test all implementations give same result for tree 2."""
        tree = self.create_test_tree_2()
        
        result_bfs = min_depth(tree)
        result_recursive = min_depth_recursive(tree)
        result_iterative = min_depth_iterative_dfs(tree)
        
        assert result_bfs == result_recursive == result_iterative == 5
    
    def test_consistency_tree_3(self):
        """Test all implementations give same result for tree 3."""
        tree = self.create_test_tree_3()
        
        result_bfs = min_depth(tree)
        result_recursive = min_depth_recursive(tree)
        result_iterative = min_depth_iterative_dfs(tree)
        
        assert result_bfs == result_recursive == result_iterative == 3
    
    def test_consistency_empty_tree(self):
        """Test all implementations handle empty tree consistently."""
        result_bfs = min_depth(None)
        result_recursive = min_depth_recursive(None)
        result_iterative = min_depth_iterative_dfs(None)
        
        assert result_bfs == result_recursive == result_iterative == 0
    
    def test_consistency_single_node(self):
        """Test all implementations handle single node consistently."""
        tree = TreeNode(42)
        
        result_bfs = min_depth(tree)
        result_recursive = min_depth_recursive(tree)
        result_iterative = min_depth_iterative_dfs(tree)
        
        assert result_bfs == result_recursive == result_iterative == 1


class TestEdgeCasesAndBoundaryConditions:
    """Test edge cases and boundary conditions."""
    
    def test_maximum_node_value(self):
        """Test with maximum allowed node value."""
        root = TreeNode(1000)
        root.left = TreeNode(-1000)
        
        assert min_depth(root) == 2
        assert min_depth_recursive(root) == 2
        assert min_depth_iterative_dfs(root) == 2
    
    def test_minimum_node_value(self):
        """Test with minimum allowed node value."""
        root = TreeNode(-1000)
        root.right = TreeNode(1000)
        
        assert min_depth(root) == 2
        assert min_depth_recursive(root) == 2
        assert min_depth_iterative_dfs(root) == 2
    
    def test_zero_value_nodes(self):
        """Test tree with zero-value nodes."""
        root = TreeNode(0)
        root.left = TreeNode(0)
        root.right = TreeNode(0)
        root.left.left = TreeNode(0)
        
        assert min_depth(root) == 2
        assert min_depth_recursive(root) == 2
        assert min_depth_iterative_dfs(root) == 2
    
    def test_duplicate_values(self):
        """Test tree with duplicate node values."""
        root = TreeNode(5)
        root.left = TreeNode(5)
        root.right = TreeNode(5)
        root.left.left = TreeNode(5)
        root.left.right = TreeNode(5)
        
        assert min_depth(root) == 2
        assert min_depth_recursive(root) == 2
        assert min_depth_iterative_dfs(root) == 2
    
    def test_alternating_structure(self):
        """Test tree with alternating left-right structure."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.left.right = TreeNode(3)
        root.left.right.left = TreeNode(4)
        
        assert min_depth(root) == 4
        assert min_depth_recursive(root) == 4
        assert min_depth_iterative_dfs(root) == 4


class TestPerformanceAndScalability:
    """Test performance characteristics and scalability."""
    
    def create_balanced_tree(self, depth: int) -> Optional[TreeNode]:
        """Create a balanced binary tree of given depth."""
        if depth <= 0:
            return None
        
        root = TreeNode(1)
        if depth > 1:
            root.left = self.create_balanced_tree(depth - 1)
            root.right = self.create_balanced_tree(depth - 1)
        
        return root
    
    def create_linear_tree(self, size: int, direction: str = "right") -> Optional[TreeNode]:
        """Create a linear tree (chain) of given size."""
        if size <= 0:
            return None
        
        root = TreeNode(1)
        current = root
        
        for i in range(2, size + 1):
            new_node = TreeNode(i)
            if direction == "right":
                current.right = new_node
            else:
                current.left = new_node
            current = new_node
        
        return root
    
    def test_moderate_balanced_tree(self):
        """Test with moderately sized balanced tree."""
        tree = self.create_balanced_tree(5)  # 2^5-1 = 31 nodes
        
        result_bfs = min_depth(tree)
        result_recursive = min_depth_recursive(tree)
        result_iterative = min_depth_iterative_dfs(tree)
        
        assert result_bfs == result_recursive == result_iterative == 5
    
    def test_linear_tree_performance(self):
        """Test performance with linear tree structure."""
        tree = self.create_linear_tree(100)
        
        # BFS should be fastest for minimum depth on linear trees
        start = time.time()
        result_bfs = min_depth(tree)
        bfs_time = time.time() - start
        
        start = time.time()
        result_recursive = min_depth_recursive(tree)
        recursive_time = time.time() - start
        
        start = time.time()
        result_iterative = min_depth_iterative_dfs(tree)
        iterative_time = time.time() - start
        
        assert result_bfs == result_recursive == result_iterative == 100
        
        # BFS should be significantly faster for this case
        assert bfs_time < recursive_time
    
    def test_wide_shallow_tree(self):
        """Test performance with wide, shallow tree."""
        #           1
        #     /  /  |  \  \
        #    2  3   4   5  6
        #   /  /   |   \  \
        #  7  8    9   10  11
        root = TreeNode(1)
        for i in range(2, 7):
            if i == 2:
                root.left = TreeNode(i)
            elif i == 6:
                root.right = TreeNode(i)
            else:
                # Simulate wide tree by creating multiple levels
                current = root
                while current.left and current.right:
                    current = current.left
                if not current.left:
                    current.left = TreeNode(i)
                else:
                    current.right = TreeNode(i)
        
        # Add one more level to some branches
        if root.left:
            root.left.left = TreeNode(7)
        
        result_bfs = min_depth(root)
        result_recursive = min_depth_recursive(root)
        result_iterative = min_depth_iterative_dfs(root)
        
        # Results should be consistent
        assert result_bfs == result_recursive == result_iterative
    
    @pytest.mark.parametrize("tree_size", [10, 50, 100])
    def test_scalability_linear_trees(self, tree_size):
        """Test scalability with different sized linear trees."""
        tree = self.create_linear_tree(tree_size)
        
        result_bfs = min_depth(tree)
        result_recursive = min_depth_recursive(tree)
        result_iterative = min_depth_iterative_dfs(tree)
        
        assert result_bfs == result_recursive == result_iterative == tree_size


class TestErrorHandlingAndRobustness:
    """Test error handling and robustness."""
    
    def test_none_input_all_methods(self):
        """Test all methods handle None input gracefully."""
        assert min_depth(None) == 0
        assert min_depth_recursive(None) == 0
        assert min_depth_iterative_dfs(None) == 0
    
    def test_single_node_all_methods(self):
        """Test all methods handle single node correctly."""
        node = TreeNode(42)
        
        assert min_depth(node) == 1
        assert min_depth_recursive(node) == 1
        assert min_depth_iterative_dfs(node) == 1
    
    def test_node_with_none_children_explicit(self):
        """Test nodes with explicitly set None children."""
        root = TreeNode(1)
        root.left = None
        root.right = None
        
        assert min_depth(root) == 1
        assert min_depth_recursive(root) == 1
        assert min_depth_iterative_dfs(root) == 1
    
    def test_partial_tree_structures(self):
        """Test various partial tree structures."""
        # Left child only
        root1 = TreeNode(1)
        root1.left = TreeNode(2)
        
        assert min_depth(root1) == 2
        assert min_depth_recursive(root1) == 2
        assert min_depth_iterative_dfs(root1) == 2
        
        # Right child only
        root2 = TreeNode(1)
        root2.right = TreeNode(2)
        
        assert min_depth(root2) == 2
        assert min_depth_recursive(root2) == 2
        assert min_depth_iterative_dfs(root2) == 2


if __name__ == "__main__":
    pytest.main([__file__, "-v"])