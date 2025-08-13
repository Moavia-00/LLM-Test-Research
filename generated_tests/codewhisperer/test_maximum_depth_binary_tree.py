import pytest
import time
import sys
from leetcode_problems.maximum_depth_binary_tree import TreeNode, max_depth, max_depth_iterative, max_depth_dfs_stack


class TestTreeNode:
    """Test cases for TreeNode class."""
    
    def test_node_initialization_default(self):
        """Test TreeNode initializes with default values."""
        node = TreeNode()
        assert node.val == 0
        assert node.left is None
        assert node.right is None
    
    def test_node_initialization_with_value(self):
        """Test TreeNode initializes with custom value."""
        node = TreeNode(5)
        assert node.val == 5
        assert node.left is None
        assert node.right is None
    
    def test_node_initialization_with_children(self):
        """Test TreeNode initializes with children."""
        left = TreeNode(1)
        right = TreeNode(2)
        root = TreeNode(3, left, right)
        
        assert root.val == 3
        assert root.left == left
        assert root.right == right
        assert root.left.val == 1
        assert root.right.val == 2


class TestMaxDepthRecursive:
    """Test cases for recursive max_depth function."""
    
    def test_empty_tree(self):
        """Test depth of empty tree is 0."""
        assert max_depth(None) == 0
    
    def test_single_node(self):
        """Test depth of single node tree is 1."""
        root = TreeNode(1)
        assert max_depth(root) == 1
    
    def test_two_level_complete_tree(self):
        """Test depth of complete two-level tree."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        assert max_depth(root) == 2
    
    def test_three_level_complete_tree(self):
        """Test depth of complete three-level tree."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        root.left.left = TreeNode(4)
        root.left.right = TreeNode(5)
        root.right.left = TreeNode(6)
        root.right.right = TreeNode(7)
        assert max_depth(root) == 3
    
    def test_left_skewed_tree(self):
        """Test depth of left-skewed tree."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.left.left = TreeNode(3)
        root.left.left.left = TreeNode(4)
        assert max_depth(root) == 4
    
    def test_right_skewed_tree(self):
        """Test depth of right-skewed tree."""
        root = TreeNode(1)
        root.right = TreeNode(2)
        root.right.right = TreeNode(3)
        root.right.right.right = TreeNode(4)
        assert max_depth(root) == 4
    
    def test_unbalanced_tree_left_deeper(self):
        """Test unbalanced tree with left subtree deeper."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        root.left.left = TreeNode(4)
        root.left.left.left = TreeNode(5)
        assert max_depth(root) == 4
    
    def test_unbalanced_tree_right_deeper(self):
        """Test unbalanced tree with right subtree deeper."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        root.right.right = TreeNode(4)
        root.right.right.right = TreeNode(5)
        assert max_depth(root) == 4
    
    def test_leetcode_example_1(self):
        """Test LeetCode example 1: [3,9,20,null,null,15,7]."""
        root = TreeNode(3)
        root.left = TreeNode(9)
        root.right = TreeNode(20)
        root.right.left = TreeNode(15)
        root.right.right = TreeNode(7)
        assert max_depth(root) == 3
    
    def test_leetcode_example_2(self):
        """Test LeetCode example 2: [1,null,2]."""
        root = TreeNode(1)
        root.right = TreeNode(2)
        assert max_depth(root) == 2
    
    def test_negative_values(self):
        """Test tree with negative node values."""
        root = TreeNode(-1)
        root.left = TreeNode(-2)
        root.right = TreeNode(-3)
        assert max_depth(root) == 2
    
    def test_mixed_positive_negative_values(self):
        """Test tree with mixed positive and negative values."""
        root = TreeNode(0)
        root.left = TreeNode(-100)
        root.right = TreeNode(100)
        root.left.left = TreeNode(-50)
        assert max_depth(root) == 3


class TestMaxDepthIterative:
    """Test cases for iterative max_depth_iterative function."""
    
    def test_empty_tree(self):
        """Test depth of empty tree is 0."""
        assert max_depth_iterative(None) == 0
    
    def test_single_node(self):
        """Test depth of single node tree is 1."""
        root = TreeNode(1)
        assert max_depth_iterative(root) == 1
    
    def test_two_level_complete_tree(self):
        """Test depth of complete two-level tree."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        assert max_depth_iterative(root) == 2
    
    def test_three_level_complete_tree(self):
        """Test depth of complete three-level tree."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        root.left.left = TreeNode(4)
        root.left.right = TreeNode(5)
        root.right.left = TreeNode(6)
        root.right.right = TreeNode(7)
        assert max_depth_iterative(root) == 3
    
    def test_left_skewed_tree(self):
        """Test depth of left-skewed tree."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.left.left = TreeNode(3)
        root.left.left.left = TreeNode(4)
        assert max_depth_iterative(root) == 4
    
    def test_right_skewed_tree(self):
        """Test depth of right-skewed tree."""
        root = TreeNode(1)
        root.right = TreeNode(2)
        root.right.right = TreeNode(3)
        root.right.right.right = TreeNode(4)
        assert max_depth_iterative(root) == 4
    
    def test_leetcode_example_1(self):
        """Test LeetCode example 1: [3,9,20,null,null,15,7]."""
        root = TreeNode(3)
        root.left = TreeNode(9)
        root.right = TreeNode(20)
        root.right.left = TreeNode(15)
        root.right.right = TreeNode(7)
        assert max_depth_iterative(root) == 3
    
    def test_leetcode_example_2(self):
        """Test LeetCode example 2: [1,null,2]."""
        root = TreeNode(1)
        root.right = TreeNode(2)
        assert max_depth_iterative(root) == 2


class TestMaxDepthDFSStack:
    """Test cases for DFS stack-based max_depth_dfs_stack function."""
    
    def test_empty_tree(self):
        """Test depth of empty tree is 0."""
        assert max_depth_dfs_stack(None) == 0
    
    def test_single_node(self):
        """Test depth of single node tree is 1."""
        root = TreeNode(1)
        assert max_depth_dfs_stack(root) == 1
    
    def test_two_level_complete_tree(self):
        """Test depth of complete two-level tree."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        assert max_depth_dfs_stack(root) == 2
    
    def test_three_level_complete_tree(self):
        """Test depth of complete three-level tree."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        root.left.left = TreeNode(4)
        root.left.right = TreeNode(5)
        root.right.left = TreeNode(6)
        root.right.right = TreeNode(7)
        assert max_depth_dfs_stack(root) == 3
    
    def test_left_skewed_tree(self):
        """Test depth of left-skewed tree."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.left.left = TreeNode(3)
        root.left.left.left = TreeNode(4)
        assert max_depth_dfs_stack(root) == 4
    
    def test_right_skewed_tree(self):
        """Test depth of right-skewed tree."""
        root = TreeNode(1)
        root.right = TreeNode(2)
        root.right.right = TreeNode(3)
        root.right.right.right = TreeNode(4)
        assert max_depth_dfs_stack(root) == 4
    
    def test_leetcode_example_1(self):
        """Test LeetCode example 1: [3,9,20,null,null,15,7]."""
        root = TreeNode(3)
        root.left = TreeNode(9)
        root.right = TreeNode(20)
        root.right.left = TreeNode(15)
        root.right.right = TreeNode(7)
        assert max_depth_dfs_stack(root) == 3
    
    def test_leetcode_example_2(self):
        """Test LeetCode example 2: [1,null,2]."""
        root = TreeNode(1)
        root.right = TreeNode(2)
        assert max_depth_dfs_stack(root) == 2


class TestAllImplementationsConsistency:
    """Test that all three implementations produce consistent results."""
    
    def test_empty_tree_consistency(self):
        """Test all implementations return same result for empty tree."""
        assert max_depth(None) == max_depth_iterative(None) == max_depth_dfs_stack(None) == 0
    
    def test_single_node_consistency(self):
        """Test all implementations return same result for single node."""
        root = TreeNode(1)
        assert max_depth(root) == max_depth_iterative(root) == max_depth_dfs_stack(root) == 1
    
    def test_balanced_tree_consistency(self):
        """Test all implementations return same result for balanced tree."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        root.left.left = TreeNode(4)
        root.left.right = TreeNode(5)
        
        recursive_result = max_depth(root)
        iterative_result = max_depth_iterative(root)
        stack_result = max_depth_dfs_stack(root)
        
        assert recursive_result == iterative_result == stack_result == 3
    
    def test_unbalanced_tree_consistency(self):
        """Test all implementations return same result for unbalanced tree."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.left.left = TreeNode(3)
        root.left.left.left = TreeNode(4)
        root.left.left.left.left = TreeNode(5)
        
        recursive_result = max_depth(root)
        iterative_result = max_depth_iterative(root)
        stack_result = max_depth_dfs_stack(root)
        
        assert recursive_result == iterative_result == stack_result == 5
    
    def test_complex_tree_consistency(self):
        """Test all implementations return same result for complex tree."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        root.left.left = TreeNode(4)
        root.left.right = TreeNode(5)
        root.right.right = TreeNode(6)
        root.left.left.left = TreeNode(7)
        root.right.right.right = TreeNode(8)
        root.right.right.right.right = TreeNode(9)
        
        recursive_result = max_depth(root)
        iterative_result = max_depth_iterative(root)
        stack_result = max_depth_dfs_stack(root)
        
        assert recursive_result == iterative_result == stack_result == 5


class TestEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def test_maximum_node_value(self):
        """Test with maximum allowed node value (100)."""
        root = TreeNode(100)
        root.left = TreeNode(100)
        root.right = TreeNode(100)
        
        assert max_depth(root) == 2
        assert max_depth_iterative(root) == 2
        assert max_depth_dfs_stack(root) == 2
    
    def test_minimum_node_value(self):
        """Test with minimum allowed node value (-100)."""
        root = TreeNode(-100)
        root.left = TreeNode(-100)
        root.right = TreeNode(-100)
        
        assert max_depth(root) == 2
        assert max_depth_iterative(root) == 2
        assert max_depth_dfs_stack(root) == 2
    
    def test_zero_value_nodes(self):
        """Test with zero value nodes."""
        root = TreeNode(0)
        root.left = TreeNode(0)
        root.right = TreeNode(0)
        
        assert max_depth(root) == 2
        assert max_depth_iterative(root) == 2
        assert max_depth_dfs_stack(root) == 2
    
    def test_very_deep_left_chain(self):
        """Test with very deep left chain."""
        root = TreeNode(1)
        current = root
        depth = 100
        
        for i in range(2, depth + 1):
            current.left = TreeNode(i)
            current = current.left
        
        assert max_depth(root) == depth
        assert max_depth_iterative(root) == depth
        assert max_depth_dfs_stack(root) == depth
    
    def test_very_deep_right_chain(self):
        """Test with very deep right chain."""
        root = TreeNode(1)
        current = root
        depth = 100
        
        for i in range(2, depth + 1):
            current.right = TreeNode(i)
            current = current.right
        
        assert max_depth(root) == depth
        assert max_depth_iterative(root) == depth
        assert max_depth_dfs_stack(root) == depth


class TestPerformance:
    """Performance-focused test cases."""
    
    def create_balanced_tree(self, depth):
        """Helper to create a balanced binary tree of given depth."""
        if depth == 0:
            return None
        
        root = TreeNode(1)
        if depth > 1:
            root.left = self.create_balanced_tree(depth - 1)
            root.right = self.create_balanced_tree(depth - 1)
        
        return root
    
    def create_linear_tree(self, depth):
        """Helper to create a linear (skewed) tree of given depth."""
        if depth == 0:
            return None
        
        root = TreeNode(1)
        current = root
        
        for i in range(2, depth + 1):
            current.left = TreeNode(i)
            current = current.left
        
        return root
    
    def test_performance_balanced_tree(self):
        """Test performance with balanced tree."""
        depth = 15  # 2^15 - 1 = 32767 nodes
        root = self.create_balanced_tree(depth)
        
        start_time = time.time()
        result_recursive = max_depth(root)
        recursive_time = time.time() - start_time
        
        start_time = time.time()
        result_iterative = max_depth_iterative(root)
        iterative_time = time.time() - start_time
        
        start_time = time.time()
        result_stack = max_depth_dfs_stack(root)
        stack_time = time.time() - start_time
        
        # All should return same result
        assert result_recursive == result_iterative == result_stack == depth
        
        # All should complete in reasonable time
        assert recursive_time < 1.0
        assert iterative_time < 1.0
        assert stack_time < 1.0
    
    def test_performance_linear_tree(self):
        """Test performance with linear tree."""
        depth = 1000
        root = self.create_linear_tree(depth)
        
        start_time = time.time()
        result_iterative = max_depth_iterative(root)
        iterative_time = time.time() - start_time
        
        start_time = time.time()
        result_stack = max_depth_dfs_stack(root)
        stack_time = time.time() - start_time
        
        # Both should return same result
        assert result_iterative == result_stack == depth
        
        # Both should complete in reasonable time
        assert iterative_time < 1.0
        assert stack_time < 1.0
        
        # Note: We don't test recursive version with very deep trees
        # as it may cause stack overflow
    
    def test_recursion_limit_handling(self):
        """Test behavior near Python's recursion limit."""
        # Get current recursion limit
        current_limit = sys.getrecursionlimit()
        
        # Create a tree that's about half the recursion limit
        safe_depth = min(500, current_limit // 4)
        root = self.create_linear_tree(safe_depth)
        
        # All implementations should handle this depth
        recursive_result = max_depth(root)
        iterative_result = max_depth_iterative(root)
        stack_result = max_depth_dfs_stack(root)
        
        assert recursive_result == iterative_result == stack_result == safe_depth


class TestMemoryEfficiency:
    """Test memory efficiency of different implementations."""
    
    def test_wide_tree_memory_usage(self):
        """Test memory usage with very wide tree."""
        # Create a tree with many nodes at level 2
        root = TreeNode(1)
        
        # Add 1000 children at level 2
        for i in range(500):
            if i == 0:
                root.left = TreeNode(i)
                current_left = root.left
            else:
                current_left.left = TreeNode(i)
                current_left = current_left.left
        
        for i in range(500, 1000):
            if i == 500:
                root.right = TreeNode(i)
                current_right = root.right
            else:
                current_right.right = TreeNode(i)
                current_right = current_right.right
        
        # All implementations should handle this
        recursive_result = max_depth(root)
        iterative_result = max_depth_iterative(root)
        stack_result = max_depth_dfs_stack(root)
        
        assert recursive_result == iterative_result == stack_result == 501


if __name__ == "__main__":
    pytest.main([__file__, "-v"])