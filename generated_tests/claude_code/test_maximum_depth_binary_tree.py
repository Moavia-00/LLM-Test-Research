"""
Comprehensive pytest unit tests for Maximum Depth of Binary Tree implementations.

This test suite covers:
1. Complete code path coverage for all three implementations
2. Edge cases and boundary conditions
3. Performance considerations
4. Error handling validation
5. Clear, descriptive test names with appropriate assertions
"""

import pytest
import time
from typing import Optional
from leetcode_problems.maximum_depth_binary_tree import TreeNode, max_depth, max_depth_iterative, max_depth_dfs_stack


class TestTreeNode:
    """Test cases for TreeNode class."""
    
    def test_tree_node_creation_default(self):
        """Test TreeNode creation with default values."""
        node = TreeNode()
        assert node.val == 0
        assert node.left is None
        assert node.right is None
    
    def test_tree_node_creation_with_value(self):
        """Test TreeNode creation with specific value."""
        node = TreeNode(5)
        assert node.val == 5
        assert node.left is None
        assert node.right is None
    
    def test_tree_node_creation_with_children(self):
        """Test TreeNode creation with children."""
        left_child = TreeNode(3)
        right_child = TreeNode(7)
        parent = TreeNode(5, left_child, right_child)
        
        assert parent.val == 5
        assert parent.left == left_child
        assert parent.right == right_child
        assert parent.left.val == 3
        assert parent.right.val == 7


class TestMaxDepthRecursive:
    """Test cases for recursive max_depth implementation."""
    
    def test_empty_tree(self):
        """Test maximum depth of empty tree."""
        assert max_depth(None) == 0
    
    def test_single_node_tree(self):
        """Test maximum depth of tree with single node."""
        root = TreeNode(1)
        assert max_depth(root) == 1
    
    def test_two_level_balanced_tree(self):
        """Test maximum depth of balanced tree with 2 levels."""
        root = TreeNode(3)
        root.left = TreeNode(9)
        root.right = TreeNode(20)
        assert max_depth(root) == 2
    
    def test_three_level_example_tree(self):
        """Test example tree from problem description: [3,9,20,null,null,15,7]."""
        root = TreeNode(3)
        root.left = TreeNode(9)
        root.right = TreeNode(20)
        root.right.left = TreeNode(15)
        root.right.right = TreeNode(7)
        assert max_depth(root) == 3
    
    def test_left_skewed_tree(self):
        """Test maximum depth of left-skewed tree."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.left.left = TreeNode(3)
        root.left.left.left = TreeNode(4)
        assert max_depth(root) == 4
    
    def test_right_skewed_tree(self):
        """Test maximum depth of right-skewed tree."""
        root = TreeNode(1)
        root.right = TreeNode(2)
        root.right.right = TreeNode(3)
        root.right.right.right = TreeNode(4)
        root.right.right.right.right = TreeNode(5)
        assert max_depth(root) == 5
    
    def test_complex_unbalanced_tree(self):
        """Test complex unbalanced tree with different depths on each side."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        root.left.left = TreeNode(4)
        root.left.right = TreeNode(5)
        root.right.right = TreeNode(6)
        root.left.left.left = TreeNode(7)
        root.left.left.left.left = TreeNode(8)
        assert max_depth(root) == 5
    
    def test_negative_values(self):
        """Test tree with negative node values (within constraints)."""
        root = TreeNode(-50)
        root.left = TreeNode(-100)
        root.right = TreeNode(100)
        root.left.left = TreeNode(-25)
        assert max_depth(root) == 3
    
    def test_boundary_node_values(self):
        """Test tree with boundary values (-100 to 100)."""
        root = TreeNode(100)
        root.left = TreeNode(-100)
        root.right = TreeNode(0)
        assert max_depth(root) == 2
    
    def test_complete_binary_tree(self):
        """Test complete binary tree with all levels filled."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        root.left.left = TreeNode(4)
        root.left.right = TreeNode(5)
        root.right.left = TreeNode(6)
        root.right.right = TreeNode(7)
        assert max_depth(root) == 3


class TestMaxDepthIterative:
    """Test cases for iterative BFS max_depth_iterative implementation."""
    
    def test_empty_tree(self):
        """Test maximum depth of empty tree using iterative approach."""
        assert max_depth_iterative(None) == 0
    
    def test_single_node_tree(self):
        """Test maximum depth of tree with single node using iterative approach."""
        root = TreeNode(1)
        assert max_depth_iterative(root) == 1
    
    def test_three_level_example_tree(self):
        """Test example tree using iterative approach: [3,9,20,null,null,15,7]."""
        root = TreeNode(3)
        root.left = TreeNode(9)
        root.right = TreeNode(20)
        root.right.left = TreeNode(15)
        root.right.right = TreeNode(7)
        assert max_depth_iterative(root) == 3
    
    def test_left_skewed_tree(self):
        """Test left-skewed tree using iterative approach."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.left.left = TreeNode(3)
        root.left.left.left = TreeNode(4)
        assert max_depth_iterative(root) == 4
    
    def test_right_skewed_tree(self):
        """Test right-skewed tree using iterative approach."""
        root = TreeNode(1)
        root.right = TreeNode(2)
        root.right.right = TreeNode(3)
        root.right.right.right = TreeNode(4)
        assert max_depth_iterative(root) == 4
    
    def test_wide_tree(self):
        """Test tree with maximum width (good for BFS approach)."""
        root = TreeNode(1)
        for i in range(2, 9):
            if i == 2:
                root.left = TreeNode(i)
                current_left = root.left
            elif i == 3:
                root.right = TreeNode(i)
                current_right = root.right
            elif i <= 5:
                if i == 4:
                    current_left.left = TreeNode(i)
                else:
                    current_left.right = TreeNode(i)
            else:
                if i == 6:
                    current_right.left = TreeNode(i)
                elif i == 7:
                    current_right.right = TreeNode(i)
        assert max_depth_iterative(root) == 3


class TestMaxDepthDFSStack:
    """Test cases for iterative DFS max_depth_dfs_stack implementation."""
    
    def test_empty_tree(self):
        """Test maximum depth of empty tree using DFS stack approach."""
        assert max_depth_dfs_stack(None) == 0
    
    def test_single_node_tree(self):
        """Test maximum depth of tree with single node using DFS stack approach."""
        root = TreeNode(1)
        assert max_depth_dfs_stack(root) == 1
    
    def test_three_level_example_tree(self):
        """Test example tree using DFS stack approach: [3,9,20,null,null,15,7]."""
        root = TreeNode(3)
        root.left = TreeNode(9)
        root.right = TreeNode(20)
        root.right.left = TreeNode(15)
        root.right.right = TreeNode(7)
        assert max_depth_dfs_stack(root) == 3
    
    def test_deeply_nested_tree(self):
        """Test deeply nested tree using DFS stack approach."""
        root = TreeNode(1)
        current = root
        for i in range(2, 11):
            current.left = TreeNode(i)
            current = current.left
        assert max_depth_dfs_stack(root) == 10


class TestAllImplementationsConsistency:
    """Test that all three implementations return consistent results."""
    
    def test_empty_tree_consistency(self):
        """Verify all implementations handle empty tree consistently."""
        assert max_depth(None) == max_depth_iterative(None) == max_depth_dfs_stack(None) == 0
    
    def test_single_node_consistency(self):
        """Verify all implementations handle single node consistently."""
        root = TreeNode(42)
        expected = 1
        assert max_depth(root) == expected
        assert max_depth_iterative(root) == expected
        assert max_depth_dfs_stack(root) == expected
    
    def test_example_tree_consistency(self):
        """Verify all implementations return same result for example tree."""
        root = TreeNode(3)
        root.left = TreeNode(9)
        root.right = TreeNode(20)
        root.right.left = TreeNode(15)
        root.right.right = TreeNode(7)
        
        expected = 3
        assert max_depth(root) == expected
        assert max_depth_iterative(root) == expected
        assert max_depth_dfs_stack(root) == expected
    
    def test_complex_tree_consistency(self):
        """Verify all implementations return same result for complex tree."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        root.left.left = TreeNode(4)
        root.left.right = TreeNode(5)
        root.right.right = TreeNode(6)
        root.left.left.left = TreeNode(7)
        root.right.right.right = TreeNode(8)
        root.right.right.right.right = TreeNode(9)
        
        expected = 5
        assert max_depth(root) == expected
        assert max_depth_iterative(root) == expected
        assert max_depth_dfs_stack(root) == expected
    
    def test_skewed_tree_consistency(self):
        """Verify all implementations handle skewed trees consistently."""
        # Left skewed
        left_root = TreeNode(1)
        current = left_root
        for i in range(2, 8):
            current.left = TreeNode(i)
            current = current.left
        
        # Right skewed
        right_root = TreeNode(1)
        current = right_root
        for i in range(2, 8):
            current.right = TreeNode(i)
            current = current.right
        
        expected = 7
        assert max_depth(left_root) == expected
        assert max_depth_iterative(left_root) == expected
        assert max_depth_dfs_stack(left_root) == expected
        
        assert max_depth(right_root) == expected
        assert max_depth_iterative(right_root) == expected
        assert max_depth_dfs_stack(right_root) == expected


class TestEdgeCasesAndBoundaryConditions:
    """Test edge cases and boundary conditions."""
    
    def test_maximum_node_count_small_tree(self):
        """Test tree approaching maximum node count constraint (10^4 nodes)."""
        # Create a balanced tree to avoid deep recursion issues
        def create_balanced_tree(depth, current_depth=1):
            if current_depth > depth:
                return None
            
            node = TreeNode(current_depth)
            if current_depth < depth:
                node.left = create_balanced_tree(depth, current_depth + 1)
                node.right = create_balanced_tree(depth, current_depth + 1)
            return node
        
        # Create a tree with depth 10 (will have 2^10 - 1 = 1023 nodes, within limits)
        root = create_balanced_tree(10)
        expected = 10
        
        # Test all implementations
        assert max_depth(root) == expected
        assert max_depth_iterative(root) == expected
        assert max_depth_dfs_stack(root) == expected
    
    def test_tree_with_only_left_children(self):
        """Test pathological case: tree with only left children."""
        root = TreeNode(1)
        current = root
        depth = 50  # Moderate depth to avoid stack overflow in tests
        
        for i in range(2, depth + 1):
            current.left = TreeNode(i)
            current = current.left
        
        assert max_depth(root) == depth
        assert max_depth_iterative(root) == depth
        assert max_depth_dfs_stack(root) == depth
    
    def test_tree_with_only_right_children(self):
        """Test pathological case: tree with only right children."""
        root = TreeNode(1)
        current = root
        depth = 50  # Moderate depth to avoid stack overflow in tests
        
        for i in range(2, depth + 1):
            current.right = TreeNode(i)
            current = current.right
        
        assert max_depth(root) == depth
        assert max_depth_iterative(root) == depth
        assert max_depth_dfs_stack(root) == depth
    
    def test_alternating_children_tree(self):
        """Test tree with alternating left/right children pattern."""
        root = TreeNode(1)
        current = root
        
        for i in range(2, 21):
            if i % 2 == 0:
                current.left = TreeNode(i)
                current = current.left
            else:
                current.right = TreeNode(i)
                current = current.right
        
        expected = 20
        assert max_depth(root) == expected
        assert max_depth_iterative(root) == expected
        assert max_depth_dfs_stack(root) == expected


class TestPerformanceConsiderations:
    """Test performance characteristics of different implementations."""
    
    def test_recursive_vs_iterative_performance_small_tree(self):
        """Compare performance between implementations on small tree."""
        # Create a moderately sized balanced tree
        def create_balanced_tree(depth):
            if depth == 0:
                return None
            root = TreeNode(depth)
            if depth > 1:
                root.left = create_balanced_tree(depth - 1)
                root.right = create_balanced_tree(depth - 1)
            return root
        
        root = create_balanced_tree(12)  # 2^12 - 1 = 4095 nodes
        expected = 12
        
        # Test recursive approach
        start_time = time.time()
        result_recursive = max_depth(root)
        recursive_time = time.time() - start_time
        
        # Test iterative BFS approach
        start_time = time.time()
        result_iterative = max_depth_iterative(root)
        iterative_time = time.time() - start_time
        
        # Test iterative DFS approach
        start_time = time.time()
        result_dfs_stack = max_depth_dfs_stack(root)
        dfs_stack_time = time.time() - start_time
        
        # Verify correctness
        assert result_recursive == expected
        assert result_iterative == expected
        assert result_dfs_stack == expected
        
        # Performance should be reasonable (under 1 second for small tree)
        assert recursive_time < 1.0
        assert iterative_time < 1.0
        assert dfs_stack_time < 1.0
    
    def test_memory_efficiency_wide_vs_deep_tree(self):
        """Test memory efficiency for wide vs deep trees."""
        # Wide tree (good for BFS, challenges DFS)
        wide_root = TreeNode(1)
        current_level = [wide_root]
        
        for level in range(1, 8):  # Create 7 levels
            next_level = []
            for node in current_level:
                node.left = TreeNode(level * 2)
                node.right = TreeNode(level * 2 + 1)
                next_level.extend([node.left, node.right])
            current_level = next_level
        
        # Deep tree (challenges recursive approach)
        deep_root = TreeNode(1)
        current = deep_root
        depth = 100
        
        for i in range(2, depth + 1):
            current.left = TreeNode(i)
            current = current.left
        
        # Test wide tree
        wide_expected = 8
        assert max_depth(wide_root) == wide_expected
        assert max_depth_iterative(wide_root) == wide_expected
        assert max_depth_dfs_stack(wide_root) == wide_expected
        
        # Test deep tree
        deep_expected = 100
        assert max_depth(deep_root) == deep_expected
        assert max_depth_iterative(deep_root) == deep_expected
        assert max_depth_dfs_stack(deep_root) == deep_expected


class TestInputValidation:
    """Test input validation and error handling."""
    
    def test_none_input_handling(self):
        """Test that None input is handled correctly by all implementations."""
        assert max_depth(None) == 0
        assert max_depth_iterative(None) == 0
        assert max_depth_dfs_stack(None) == 0
    
    def test_node_with_none_children_explicitly_set(self):
        """Test nodes with explicitly set None children."""
        root = TreeNode(1)
        root.left = None
        root.right = None
        
        assert max_depth(root) == 1
        assert max_depth_iterative(root) == 1
        assert max_depth_dfs_stack(root) == 1
    
    def test_mixed_none_and_valid_children(self):
        """Test nodes with mix of None and valid children."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = None
        root.left.left = None
        root.left.right = TreeNode(3)
        
        expected = 3
        assert max_depth(root) == expected
        assert max_depth_iterative(root) == expected
        assert max_depth_dfs_stack(root) == expected


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])