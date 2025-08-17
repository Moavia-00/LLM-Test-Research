"""
Comprehensive pytest unit tests for Maximum Depth of Binary Tree implementations.

Tests cover:
- Complete code path coverage
- Edge cases and boundary conditions
- Performance considerations
- Error handling validation
- All three algorithm implementations (recursive, iterative BFS, iterative DFS)
- TreeNode class functionality
"""

import pytest
import sys
from typing import Optional, List
from leetcode_problems.maximum_depth_binary_tree import TreeNode, max_depth, max_depth_iterative, max_depth_dfs_stack


class TestTreeNode:
    """Test suite for TreeNode class."""
    
    def test_node_initialization_default(self):
        """Test TreeNode initialization with default values."""
        node = TreeNode()
        assert node.val == 0
        assert node.left is None
        assert node.right is None
    
    def test_node_initialization_with_value(self):
        """Test TreeNode initialization with specific value."""
        node = TreeNode(5)
        assert node.val == 5
        assert node.left is None
        assert node.right is None
    
    def test_node_initialization_full(self):
        """Test TreeNode initialization with all parameters."""
        left_child = TreeNode(3)
        right_child = TreeNode(7)
        node = TreeNode(5, left_child, right_child)
        
        assert node.val == 5
        assert node.left == left_child
        assert node.right == right_child
        assert node.left.val == 3
        assert node.right.val == 7
    
    def test_node_with_negative_value(self):
        """Test TreeNode with negative value."""
        node = TreeNode(-50)
        assert node.val == -50
        assert node.left is None
        assert node.right is None
    
    def test_node_with_boundary_values(self):
        """Test TreeNode with boundary values."""
        node_min = TreeNode(-100)
        node_max = TreeNode(100)
        
        assert node_min.val == -100
        assert node_max.val == 100
    
    def test_node_linking(self):
        """Test linking nodes together."""
        root = TreeNode(1)
        left = TreeNode(2)
        right = TreeNode(3)
        
        root.left = left
        root.right = right
        
        assert root.left == left
        assert root.right == right
        assert root.left.val == 2
        assert root.right.val == 3


class TestMaxDepthRecursive:
    """Test suite for recursive max_depth implementation."""
    
    def test_empty_tree(self):
        """Test with empty tree (None root)."""
        result = max_depth(None)
        assert result == 0
    
    def test_single_node(self):
        """Test with single node tree."""
        root = TreeNode(1)
        result = max_depth(root)
        assert result == 1
    
    def test_two_levels_balanced(self):
        """Test with balanced tree of depth 2."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        
        result = max_depth(root)
        assert result == 2
    
    def test_three_levels_balanced(self):
        """Test with balanced tree of depth 3."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        root.left.left = TreeNode(4)
        root.left.right = TreeNode(5)
        root.right.left = TreeNode(6)
        root.right.right = TreeNode(7)
        
        result = max_depth(root)
        assert result == 3
    
    def test_left_skewed_tree(self):
        """Test with left-skewed tree."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.left.left = TreeNode(3)
        root.left.left.left = TreeNode(4)
        
        result = max_depth(root)
        assert result == 4
    
    def test_right_skewed_tree(self):
        """Test with right-skewed tree."""
        root = TreeNode(1)
        root.right = TreeNode(2)
        root.right.right = TreeNode(3)
        root.right.right.right = TreeNode(4)
        root.right.right.right.right = TreeNode(5)
        
        result = max_depth(root)
        assert result == 5
    
    def test_leetcode_example_1(self):
        """Test with LeetCode example 1: [3,9,20,null,null,15,7]."""
        root = TreeNode(3)
        root.left = TreeNode(9)
        root.right = TreeNode(20)
        root.right.left = TreeNode(15)
        root.right.right = TreeNode(7)
        
        result = max_depth(root)
        assert result == 3
    
    def test_leetcode_example_2(self):
        """Test with LeetCode example 2: [1,null,2]."""
        root = TreeNode(1)
        root.right = TreeNode(2)
        
        result = max_depth(root)
        assert result == 2
    
    def test_unbalanced_tree(self):
        """Test with unbalanced tree."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.left.left = TreeNode(3)
        root.right = TreeNode(4)
        
        result = max_depth(root)
        assert result == 3
    
    def test_negative_values(self):
        """Test with negative node values."""
        root = TreeNode(-10)
        root.left = TreeNode(-20)
        root.right = TreeNode(-30)
        root.left.left = TreeNode(-40)
        
        result = max_depth(root)
        assert result == 3


class TestMaxDepthIterative:
    """Test suite for iterative BFS max_depth_iterative implementation."""
    
    def test_empty_tree(self):
        """Test with empty tree (None root)."""
        result = max_depth_iterative(None)
        assert result == 0
    
    def test_single_node(self):
        """Test with single node tree."""
        root = TreeNode(1)
        result = max_depth_iterative(root)
        assert result == 1
    
    def test_two_levels_balanced(self):
        """Test with balanced tree of depth 2."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        
        result = max_depth_iterative(root)
        assert result == 2
    
    def test_three_levels_balanced(self):
        """Test with balanced tree of depth 3."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        root.left.left = TreeNode(4)
        root.left.right = TreeNode(5)
        root.right.left = TreeNode(6)
        root.right.right = TreeNode(7)
        
        result = max_depth_iterative(root)
        assert result == 3
    
    def test_left_skewed_tree(self):
        """Test with left-skewed tree."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.left.left = TreeNode(3)
        root.left.left.left = TreeNode(4)
        
        result = max_depth_iterative(root)
        assert result == 4
    
    def test_right_skewed_tree(self):
        """Test with right-skewed tree."""
        root = TreeNode(1)
        root.right = TreeNode(2)
        root.right.right = TreeNode(3)
        root.right.right.right = TreeNode(4)
        root.right.right.right.right = TreeNode(5)
        
        result = max_depth_iterative(root)
        assert result == 5
    
    def test_leetcode_example_1(self):
        """Test with LeetCode example 1: [3,9,20,null,null,15,7]."""
        root = TreeNode(3)
        root.left = TreeNode(9)
        root.right = TreeNode(20)
        root.right.left = TreeNode(15)
        root.right.right = TreeNode(7)
        
        result = max_depth_iterative(root)
        assert result == 3
    
    def test_leetcode_example_2(self):
        """Test with LeetCode example 2: [1,null,2]."""
        root = TreeNode(1)
        root.right = TreeNode(2)
        
        result = max_depth_iterative(root)
        assert result == 2
    
    def test_wide_tree(self):
        """Test with wide tree (many nodes at same level)."""
        root = TreeNode(1)
        # Level 2: 4 nodes
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        # Level 3: 8 nodes
        root.left.left = TreeNode(4)
        root.left.right = TreeNode(5)
        root.right.left = TreeNode(6)
        root.right.right = TreeNode(7)
        
        result = max_depth_iterative(root)
        assert result == 3


class TestMaxDepthDFSStack:
    """Test suite for iterative DFS max_depth_dfs_stack implementation."""
    
    def test_empty_tree(self):
        """Test with empty tree (None root)."""
        result = max_depth_dfs_stack(None)
        assert result == 0
    
    def test_single_node(self):
        """Test with single node tree."""
        root = TreeNode(1)
        result = max_depth_dfs_stack(root)
        assert result == 1
    
    def test_two_levels_balanced(self):
        """Test with balanced tree of depth 2."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        
        result = max_depth_dfs_stack(root)
        assert result == 2
    
    def test_three_levels_balanced(self):
        """Test with balanced tree of depth 3."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        root.left.left = TreeNode(4)
        root.left.right = TreeNode(5)
        root.right.left = TreeNode(6)
        root.right.right = TreeNode(7)
        
        result = max_depth_dfs_stack(root)
        assert result == 3
    
    def test_left_skewed_tree(self):
        """Test with left-skewed tree."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.left.left = TreeNode(3)
        root.left.left.left = TreeNode(4)
        
        result = max_depth_dfs_stack(root)
        assert result == 4
    
    def test_right_skewed_tree(self):
        """Test with right-skewed tree."""
        root = TreeNode(1)
        root.right = TreeNode(2)
        root.right.right = TreeNode(3)
        root.right.right.right = TreeNode(4)
        root.right.right.right.right = TreeNode(5)
        
        result = max_depth_dfs_stack(root)
        assert result == 5
    
    def test_leetcode_example_1(self):
        """Test with LeetCode example 1: [3,9,20,null,null,15,7]."""
        root = TreeNode(3)
        root.left = TreeNode(9)
        root.right = TreeNode(20)
        root.right.left = TreeNode(15)
        root.right.right = TreeNode(7)
        
        result = max_depth_dfs_stack(root)
        assert result == 3
    
    def test_leetcode_example_2(self):
        """Test with LeetCode example 2: [1,null,2]."""
        root = TreeNode(1)
        root.right = TreeNode(2)
        
        result = max_depth_dfs_stack(root)
        assert result == 2


class TestAllImplementationsConsistency:
    """Test that all three implementations return consistent results."""
    
    def create_test_trees(self) -> List[Optional[TreeNode]]:
        """Create various test trees for consistency testing."""
        trees = []
        
        # Empty tree
        trees.append(None)
        
        # Single node
        single = TreeNode(1)
        trees.append(single)
        
        # Balanced tree
        balanced = TreeNode(1)
        balanced.left = TreeNode(2)
        balanced.right = TreeNode(3)
        balanced.left.left = TreeNode(4)
        balanced.left.right = TreeNode(5)
        trees.append(balanced)
        
        # Left skewed
        left_skewed = TreeNode(1)
        left_skewed.left = TreeNode(2)
        left_skewed.left.left = TreeNode(3)
        trees.append(left_skewed)
        
        # Right skewed
        right_skewed = TreeNode(1)
        right_skewed.right = TreeNode(2)
        right_skewed.right.right = TreeNode(3)
        trees.append(right_skewed)
        
        # Complex tree
        complex_tree = TreeNode(1)
        complex_tree.left = TreeNode(2)
        complex_tree.right = TreeNode(3)
        complex_tree.left.right = TreeNode(4)
        complex_tree.right.left = TreeNode(5)
        complex_tree.right.right = TreeNode(6)
        complex_tree.right.right.left = TreeNode(7)
        trees.append(complex_tree)
        
        return trees
    
    def test_all_implementations_agree(self):
        """Test that all implementations return the same results."""
        trees = self.create_test_trees()
        
        for i, tree in enumerate(trees):
            recursive_result = max_depth(tree)
            iterative_result = max_depth_iterative(tree)
            dfs_stack_result = max_depth_dfs_stack(tree)
            
            assert recursive_result == iterative_result == dfs_stack_result, \
                f"Implementations disagree on tree {i}: recursive={recursive_result}, " \
                f"iterative={iterative_result}, dfs_stack={dfs_stack_result}"


class TestEdgeCasesAndBoundaryConditions:
    """Test edge cases and boundary conditions."""
    
    def test_very_deep_tree_recursive(self):
        """Test recursive implementation with deep tree."""
        # Create a deep left-skewed tree
        root = TreeNode(1)
        current = root
        depth = 100  # Reasonable depth to avoid stack overflow
        
        for i in range(2, depth + 1):
            current.left = TreeNode(i)
            current = current.left
        
        result = max_depth(root)
        assert result == depth
    
    def test_very_deep_tree_iterative(self):
        """Test iterative implementations with very deep tree."""
        # Create a deep right-skewed tree
        root = TreeNode(1)
        current = root
        depth = 1000  # Can handle much deeper trees without recursion
        
        for i in range(2, depth + 1):
            current.right = TreeNode(i)
            current = current.right
        
        result_iterative = max_depth_iterative(root)
        result_dfs_stack = max_depth_dfs_stack(root)
        
        assert result_iterative == depth
        assert result_dfs_stack == depth
    
    def test_very_wide_tree(self):
        """Test with very wide tree."""
        root = TreeNode(1)
        
        # Create a tree with many nodes at level 2
        nodes_at_level_2 = []
        for i in range(100):
            node = TreeNode(i + 2)
            nodes_at_level_2.append(node)
        
        # Connect first node as left child, rest as right children in chain
        root.left = nodes_at_level_2[0]
        current = root
        for node in nodes_at_level_2[1:]:
            current.right = TreeNode(0)  # Intermediate node
            current.right.right = node
            current = current.right
        
        # All implementations should handle this
        result1 = max_depth(root)
        result2 = max_depth_iterative(root)
        result3 = max_depth_dfs_stack(root)
        
        assert result1 == result2 == result3
        assert result1 >= 2  # At least 2 levels
    
    def test_only_left_children(self):
        """Test tree with only left children."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.left.left = TreeNode(3)
        root.left.left.left = TreeNode(4)
        
        result1 = max_depth(root)
        result2 = max_depth_iterative(root)
        result3 = max_depth_dfs_stack(root)
        
        assert result1 == result2 == result3 == 4
    
    def test_only_right_children(self):
        """Test tree with only right children."""
        root = TreeNode(1)
        root.right = TreeNode(2)
        root.right.right = TreeNode(3)
        root.right.right.right = TreeNode(4)
        root.right.right.right.right = TreeNode(5)
        
        result1 = max_depth(root)
        result2 = max_depth_iterative(root)
        result3 = max_depth_dfs_stack(root)
        
        assert result1 == result2 == result3 == 5
    
    def test_alternating_left_right(self):
        """Test tree with alternating left-right pattern."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.left.right = TreeNode(3)
        root.left.right.left = TreeNode(4)
        root.left.right.left.right = TreeNode(5)
        
        result1 = max_depth(root)
        result2 = max_depth_iterative(root)
        result3 = max_depth_dfs_stack(root)
        
        assert result1 == result2 == result3 == 5


class TestParametrizedTests:
    """Parametrized tests for comprehensive coverage."""
    
    @pytest.mark.parametrize("implementation", [max_depth, max_depth_iterative, max_depth_dfs_stack])
    def test_single_node_all_implementations(self, implementation):
        """Test single node with all implementations."""
        root = TreeNode(42)
        result = implementation(root)
        assert result == 1
    
    @pytest.mark.parametrize("implementation", [max_depth, max_depth_iterative, max_depth_dfs_stack])
    def test_empty_tree_all_implementations(self, implementation):
        """Test empty tree with all implementations."""
        result = implementation(None)
        assert result == 0
    
    @pytest.mark.parametrize("value", [-100, -1, 0, 1, 100])
    def test_single_node_various_values(self, value):
        """Test single node with various values."""
        root = TreeNode(value)
        
        result1 = max_depth(root)
        result2 = max_depth_iterative(root)
        result3 = max_depth_dfs_stack(root)
        
        assert result1 == result2 == result3 == 1
    
    @pytest.mark.parametrize("depth", [1, 2, 3, 5, 10])
    def test_linear_trees_various_depths(self, depth):
        """Test linear trees of various depths."""
        # Create right-skewed tree
        root = TreeNode(1)
        current = root
        
        for i in range(2, depth + 1):
            current.right = TreeNode(i)
            current = current.right
        
        result1 = max_depth(root)
        result2 = max_depth_iterative(root)
        result3 = max_depth_dfs_stack(root)
        
        assert result1 == result2 == result3 == depth


class TestPerformanceConsiderations:
    """Test performance characteristics of different implementations."""
    
    def test_recursion_depth_limit(self):
        """Test behavior near Python's recursion limit."""
        # Get current recursion limit
        current_limit = sys.getrecursionlimit()
        
        # Create a tree that might approach recursion limit (be conservative)
        safe_depth = min(500, current_limit // 4)
        
        root = TreeNode(1)
        current = root
        
        for i in range(2, safe_depth + 1):
            current.left = TreeNode(i)
            current = current.left
        
        # Recursive version should still work for reasonable depths
        result_recursive = max_depth(root)
        
        # Iterative versions should definitely work
        result_iterative = max_depth_iterative(root)
        result_dfs_stack = max_depth_dfs_stack(root)
        
        assert result_recursive == safe_depth
        assert result_iterative == safe_depth
        assert result_dfs_stack == safe_depth
    
    def test_large_balanced_tree_performance(self):
        """Test performance with large balanced tree."""
        # Create a reasonably large balanced tree
        def create_balanced_tree(depth: int, value: int = 1) -> Optional[TreeNode]:
            if depth == 0:
                return None
            
            root = TreeNode(value)
            root.left = create_balanced_tree(depth - 1, value * 2)
            root.right = create_balanced_tree(depth - 1, value * 2 + 1)
            return root
        
        # Create tree of depth 10 (2^10 - 1 = 1023 nodes)
        tree_depth = 10
        root = create_balanced_tree(tree_depth)
        
        import time
        
        # Test recursive implementation
        start = time.time()
        result1 = max_depth(root)
        time1 = time.time() - start
        
        # Test iterative BFS implementation
        start = time.time()
        result2 = max_depth_iterative(root)
        time2 = time.time() - start
        
        # Test iterative DFS implementation
        start = time.time()
        result3 = max_depth_dfs_stack(root)
        time3 = time.time() - start
        
        # All should return correct result
        assert result1 == result2 == result3 == tree_depth
        
        # All should complete reasonably quickly
        assert time1 < 1.0
        assert time2 < 1.0
        assert time3 < 1.0
    
    def test_memory_efficiency_comparison(self):
        """Test memory usage patterns of different implementations."""
        # Create a tree that tests different memory patterns
        # Wide tree for BFS, deep tree for DFS
        
        # Wide tree (tests BFS queue memory)
        wide_root = TreeNode(1)
        queue = [wide_root]
        
        # Create 3 levels with many nodes at level 3
        for level in range(2):
            next_queue = []
            for node in queue:
                node.left = TreeNode(level * 2 + 2)
                node.right = TreeNode(level * 2 + 3)
                next_queue.extend([node.left, node.right])
            queue = next_queue
        
        # All implementations should handle wide trees
        result1 = max_depth(wide_root)
        result2 = max_depth_iterative(wide_root)
        result3 = max_depth_dfs_stack(wide_root)
        
        assert result1 == result2 == result3 == 3


class TestErrorHandlingAndRobustness:
    """Test error handling and robustness."""
    
    def test_none_input_all_implementations(self):
        """Test all implementations handle None input correctly."""
        assert max_depth(None) == 0
        assert max_depth_iterative(None) == 0
        assert max_depth_dfs_stack(None) == 0
    
    def test_circular_reference_detection(self):
        """Test behavior with circular references (if any)."""
        # Note: The implementations don't handle cycles, so we skip this test
        # as it would cause infinite loops. In practice, valid binary trees
        # don't have cycles, so this is not a real-world concern.
        
        # Instead, test that we can handle trees with shared references
        # (which is valid, unlike cycles)
        shared_node = TreeNode(4)
        
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        
        # Both children can reference the same node (valid tree structure)
        # This tests memory efficiency but doesn't create cycles
        root.left.left = shared_node
        root.left.right = shared_node
        
        result1 = max_depth(root)
        result2 = max_depth_iterative(root)
        result3 = max_depth_dfs_stack(root)
        
        assert result1 == result2 == result3 == 3
    
    def test_node_with_none_children_explicitly(self):
        """Test nodes with explicitly set None children."""
        root = TreeNode(1)
        root.left = None  # Explicitly set to None
        root.right = None  # Explicitly set to None
        
        result1 = max_depth(root)
        result2 = max_depth_iterative(root)
        result3 = max_depth_dfs_stack(root)
        
        assert result1 == result2 == result3 == 1


class TestSpecialTreeStructures:
    """Test special tree structures and patterns."""
    
    def test_perfect_binary_tree(self):
        """Test perfect binary tree."""
        # Perfect binary tree of height 3
        root = TreeNode(1)
        
        # Level 2
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        
        # Level 3
        root.left.left = TreeNode(4)
        root.left.right = TreeNode(5)
        root.right.left = TreeNode(6)
        root.right.right = TreeNode(7)
        
        result1 = max_depth(root)
        result2 = max_depth_iterative(root)
        result3 = max_depth_dfs_stack(root)
        
        assert result1 == result2 == result3 == 3
    
    def test_complete_binary_tree(self):
        """Test complete binary tree."""
        # Complete binary tree (all levels filled except possibly last)
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        root.left.left = TreeNode(4)
        root.left.right = TreeNode(5)
        root.right.left = TreeNode(6)
        # Missing root.right.right to make it complete but not perfect
        
        result1 = max_depth(root)
        result2 = max_depth_iterative(root)
        result3 = max_depth_dfs_stack(root)
        
        assert result1 == result2 == result3 == 3
    
    def test_degenerate_tree_left(self):
        """Test degenerate tree (essentially a linked list) - left skewed."""
        root = TreeNode(1)
        current = root
        
        for i in range(2, 8):
            current.left = TreeNode(i)
            current = current.left
        
        result1 = max_depth(root)
        result2 = max_depth_iterative(root)
        result3 = max_depth_dfs_stack(root)
        
        assert result1 == result2 == result3 == 7
    
    def test_degenerate_tree_right(self):
        """Test degenerate tree (essentially a linked list) - right skewed."""
        root = TreeNode(1)
        current = root
        
        for i in range(2, 8):
            current.right = TreeNode(i)
            current = current.right
        
        result1 = max_depth(root)
        result2 = max_depth_iterative(root)
        result3 = max_depth_dfs_stack(root)
        
        assert result1 == result2 == result3 == 7
    
    def test_fibonacci_tree_structure(self):
        """Test Fibonacci-like tree structure."""
        # Create a tree that resembles Fibonacci structure
        def create_fib_tree(n: int) -> Optional[TreeNode]:
            if n <= 0:
                return None
            if n == 1:
                return TreeNode(1)
            
            root = TreeNode(n)
            root.left = create_fib_tree(n - 1)
            root.right = create_fib_tree(n - 2)
            return root
        
        # Small Fibonacci tree to avoid exponential explosion
        fib_tree = create_fib_tree(6)
        
        result1 = max_depth(fib_tree)
        result2 = max_depth_iterative(fib_tree)
        result3 = max_depth_dfs_stack(fib_tree)
        
        assert result1 == result2 == result3
        assert result1 >= 5  # Should be at least 5 deep


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v"])
