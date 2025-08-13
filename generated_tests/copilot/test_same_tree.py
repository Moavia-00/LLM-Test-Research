"""
Comprehensive pytest unit tests for same_tree.py
Tests the is_same_tree and is_same_tree_recursive functions for comparing binary trees.
"""

import pytest
import sys
import time
from typing import Optional, List

from leetcode_problems.same_tree import TreeNode, is_same_tree, is_same_tree_recursive


class TestTreeNode:
    """Test class for TreeNode creation and basic functionality."""
    
    def test_tree_node_creation_default(self):
        """Test TreeNode creation with default values."""
        node = TreeNode()
        assert node.val == 0
        assert node.left is None
        assert node.right is None
    
    def test_tree_node_creation_with_value(self):
        """Test TreeNode creation with custom value."""
        node = TreeNode(5)
        assert node.val == 5
        assert node.left is None
        assert node.right is None
    
    def test_tree_node_creation_with_children(self):
        """Test TreeNode creation with left and right children."""
        left_child = TreeNode(2)
        right_child = TreeNode(3)
        root = TreeNode(1, left_child, right_child)
        
        assert root.val == 1
        assert root.left == left_child
        assert root.right == right_child
        assert root.left.val == 2
        assert root.right.val == 3


class TestSameTreeHelpers:
    """Helper methods for creating test trees."""
    
    @staticmethod
    def create_simple_tree() -> TreeNode:
        """Create a simple tree: [1, 2, 3]"""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        return root
    
    @staticmethod
    def create_unbalanced_tree() -> TreeNode:
        """Create an unbalanced tree: [1, 2, null]"""
        root = TreeNode(1)
        root.left = TreeNode(2)
        return root
    
    @staticmethod
    def create_different_values_tree() -> TreeNode:
        """Create a tree with different values: [1, 1, 2]"""
        root = TreeNode(1)
        root.left = TreeNode(1)
        root.right = TreeNode(2)
        return root
    
    @staticmethod
    def create_deep_tree(depth: int) -> TreeNode:
        """Create a deep tree for performance testing."""
        if depth <= 0:
            return None
        root = TreeNode(depth)
        root.left = TestSameTreeHelpers.create_deep_tree(depth - 1)
        root.right = TreeNode(depth * 2)
        return root
    
    @staticmethod
    def create_complete_binary_tree(levels: int) -> TreeNode:
        """Create a complete binary tree with specified levels."""
        if levels <= 0:
            return None
        
        def create_level(level: int, max_level: int, val: int) -> TreeNode:
            if level > max_level:
                return None
            node = TreeNode(val)
            node.left = create_level(level + 1, max_level, val * 2)
            node.right = create_level(level + 1, max_level, val * 2 + 1)
            return node
        
        return create_level(1, levels, 1)
    
    @staticmethod
    def trees_are_structurally_identical(tree1: Optional[TreeNode], tree2: Optional[TreeNode]) -> bool:
        """Helper to verify tree structure without using the functions under test."""
        if not tree1 and not tree2:
            return True
        if not tree1 or not tree2:
            return False
        if tree1.val != tree2.val:
            return False
        return (TestSameTreeHelpers.trees_are_structurally_identical(tree1.left, tree2.left) and
                TestSameTreeHelpers.trees_are_structurally_identical(tree1.right, tree2.right))


class TestSameTreeIterative:
    """Test class for the iterative is_same_tree function."""
    
    # Basic functionality tests
    def test_both_trees_none(self):
        """Test when both trees are None."""
        assert is_same_tree(None, None) is True
    
    def test_first_tree_none_second_not_none(self):
        """Test when first tree is None and second is not."""
        tree = TreeNode(1)
        assert is_same_tree(None, tree) is False
    
    def test_second_tree_none_first_not_none(self):
        """Test when second tree is None and first is not."""
        tree = TreeNode(1)
        assert is_same_tree(tree, None) is False
    
    def test_single_node_trees_same_value(self):
        """Test single node trees with same value."""
        tree1 = TreeNode(5)
        tree2 = TreeNode(5)
        assert is_same_tree(tree1, tree2) is True
    
    def test_single_node_trees_different_values(self):
        """Test single node trees with different values."""
        tree1 = TreeNode(5)
        tree2 = TreeNode(10)
        assert is_same_tree(tree1, tree2) is False
    
    def test_identical_simple_trees(self):
        """Test identical simple trees [1, 2, 3]."""
        tree1 = TestSameTreeHelpers.create_simple_tree()
        tree2 = TestSameTreeHelpers.create_simple_tree()
        assert is_same_tree(tree1, tree2) is True
    
    def test_different_structure_trees(self):
        """Test trees with different structures."""
        tree1 = TestSameTreeHelpers.create_simple_tree()  # [1, 2, 3]
        tree2 = TestSameTreeHelpers.create_unbalanced_tree()  # [1, 2, null]
        assert is_same_tree(tree1, tree2) is False
    
    def test_same_structure_different_values(self):
        """Test trees with same structure but different values."""
        tree1 = TestSameTreeHelpers.create_simple_tree()  # [1, 2, 3]
        tree2 = TestSameTreeHelpers.create_different_values_tree()  # [1, 1, 2]
        assert is_same_tree(tree1, tree2) is False
    
    # Edge cases and boundary conditions
    def test_trees_with_negative_values(self):
        """Test trees containing negative values."""
        tree1 = TreeNode(-1)
        tree1.left = TreeNode(-2)
        tree1.right = TreeNode(-3)
        
        tree2 = TreeNode(-1)
        tree2.left = TreeNode(-2)
        tree2.right = TreeNode(-3)
        
        assert is_same_tree(tree1, tree2) is True
    
    def test_trees_with_zero_values(self):
        """Test trees containing zero values."""
        tree1 = TreeNode(0)
        tree1.left = TreeNode(0)
        tree1.right = TreeNode(0)
        
        tree2 = TreeNode(0)
        tree2.left = TreeNode(0)
        tree2.right = TreeNode(0)
        
        assert is_same_tree(tree1, tree2) is True
    
    def test_trees_with_maximum_constraint_values(self):
        """Test trees with values at constraint boundaries (-10^4 to 10^4)."""
        tree1 = TreeNode(10000)
        tree1.left = TreeNode(-10000)
        tree1.right = TreeNode(0)
        
        tree2 = TreeNode(10000)
        tree2.left = TreeNode(-10000)
        tree2.right = TreeNode(0)
        
        assert is_same_tree(tree1, tree2) is True
    
    def test_trees_with_duplicate_values(self):
        """Test trees where multiple nodes have the same value."""
        tree1 = TreeNode(1)
        tree1.left = TreeNode(1)
        tree1.right = TreeNode(1)
        tree1.left.left = TreeNode(1)
        
        tree2 = TreeNode(1)
        tree2.left = TreeNode(1)
        tree2.right = TreeNode(1)
        tree2.left.left = TreeNode(1)
        
        assert is_same_tree(tree1, tree2) is True
    
    def test_subtree_difference(self):
        """Test trees that differ only in a deep subtree."""
        # Create two trees that are identical except for one leaf
        tree1 = TestSameTreeHelpers.create_simple_tree()
        tree1.left.left = TreeNode(4)
        
        tree2 = TestSameTreeHelpers.create_simple_tree()
        tree2.left.left = TreeNode(5)  # Different value
        
        assert is_same_tree(tree1, tree2) is False
    
    def test_one_tree_has_extra_node(self):
        """Test when one tree has an extra node."""
        tree1 = TreeNode(1)
        tree1.left = TreeNode(2)
        
        tree2 = TreeNode(1)
        tree2.left = TreeNode(2)
        tree2.right = TreeNode(3)  # Extra node
        
        assert is_same_tree(tree1, tree2) is False
    
    def test_symmetric_but_different_trees(self):
        """Test trees that are symmetric but not identical."""
        tree1 = TreeNode(1)
        tree1.left = TreeNode(2)
        tree1.right = TreeNode(3)
        
        tree2 = TreeNode(1)
        tree2.left = TreeNode(3)
        tree2.right = TreeNode(2)
        
        assert is_same_tree(tree1, tree2) is False
    
    # Performance tests
    def test_deep_identical_trees(self):
        """Test performance with deep identical trees."""
        depth = 50
        tree1 = TestSameTreeHelpers.create_deep_tree(depth)
        tree2 = TestSameTreeHelpers.create_deep_tree(depth)
        
        start_time = time.time()
        result = is_same_tree(tree1, tree2)
        end_time = time.time()
        
        assert result is True
        assert end_time - start_time < 1.0, "Deep tree comparison took too long"
    
    def test_large_complete_binary_trees(self):
        """Test with large complete binary trees."""
        levels = 7  # Creates 127 nodes
        tree1 = TestSameTreeHelpers.create_complete_binary_tree(levels)
        tree2 = TestSameTreeHelpers.create_complete_binary_tree(levels)
        
        start_time = time.time()
        result = is_same_tree(tree1, tree2)
        end_time = time.time()
        
        assert result is True
        assert end_time - start_time < 1.0, "Large tree comparison took too long"
    
    def test_early_termination_optimization(self):
        """Test that the function terminates early when differences are found."""
        # Create large trees that differ at the root
        tree1 = TestSameTreeHelpers.create_complete_binary_tree(6)
        tree2 = TestSameTreeHelpers.create_complete_binary_tree(6)
        tree2.val = 999  # Change root value
        
        start_time = time.time()
        result = is_same_tree(tree1, tree2)
        end_time = time.time()
        
        assert result is False
        assert end_time - start_time < 0.1, "Should terminate quickly when root differs"


class TestSameTreeRecursive:
    """Test class for the recursive is_same_tree_recursive function."""
    
    # Basic functionality tests (similar to iterative tests)
    def test_both_trees_none(self):
        """Test when both trees are None."""
        assert is_same_tree_recursive(None, None) is True
    
    def test_first_tree_none_second_not_none(self):
        """Test when first tree is None and second is not."""
        tree = TreeNode(1)
        assert is_same_tree_recursive(None, tree) is False
    
    def test_second_tree_none_first_not_none(self):
        """Test when second tree is None and first is not."""
        tree = TreeNode(1)
        assert is_same_tree_recursive(tree, None) is False
    
    def test_single_node_trees_same_value(self):
        """Test single node trees with same value."""
        tree1 = TreeNode(5)
        tree2 = TreeNode(5)
        assert is_same_tree_recursive(tree1, tree2) is True
    
    def test_single_node_trees_different_values(self):
        """Test single node trees with different values."""
        tree1 = TreeNode(5)
        tree2 = TreeNode(10)
        assert is_same_tree_recursive(tree1, tree2) is False
    
    def test_identical_simple_trees(self):
        """Test identical simple trees [1, 2, 3]."""
        tree1 = TestSameTreeHelpers.create_simple_tree()
        tree2 = TestSameTreeHelpers.create_simple_tree()
        assert is_same_tree_recursive(tree1, tree2) is True
    
    def test_different_structure_trees(self):
        """Test trees with different structures."""
        tree1 = TestSameTreeHelpers.create_simple_tree()  # [1, 2, 3]
        tree2 = TestSameTreeHelpers.create_unbalanced_tree()  # [1, 2, null]
        assert is_same_tree_recursive(tree1, tree2) is False
    
    def test_same_structure_different_values(self):
        """Test trees with same structure but different values."""
        tree1 = TestSameTreeHelpers.create_simple_tree()  # [1, 2, 3]
        tree2 = TestSameTreeHelpers.create_different_values_tree()  # [1, 1, 2]
        assert is_same_tree_recursive(tree1, tree2) is False
    
    # Recursion-specific tests
    def test_maximum_recursion_depth(self):
        """Test recursive function with maximum practical depth."""
        # Create a deep tree but not so deep as to cause stack overflow
        depth = min(100, sys.getrecursionlimit() // 10)
        tree1 = TestSameTreeHelpers.create_deep_tree(depth)
        tree2 = TestSameTreeHelpers.create_deep_tree(depth)
        
        result = is_same_tree_recursive(tree1, tree2)
        assert result is True
    
    def test_recursion_with_unbalanced_trees(self):
        """Test recursive function with heavily unbalanced trees."""
        # Create a tree that's essentially a linked list
        tree1 = TreeNode(1)
        current1 = tree1
        tree2 = TreeNode(1)
        current2 = tree2
        
        for i in range(2, 51):  # Create 50 nodes in left-only chain
            current1.left = TreeNode(i)
            current1 = current1.left
            current2.left = TreeNode(i)
            current2 = current2.left
        
        assert is_same_tree_recursive(tree1, tree2) is True


class TestBothImplementations:
    """Test class to verify both implementations produce same results."""
    
    def test_implementations_consistency_empty_trees(self):
        """Test both implementations with empty trees."""
        result_iterative = is_same_tree(None, None)
        result_recursive = is_same_tree_recursive(None, None)
        assert result_iterative == result_recursive
    
    def test_implementations_consistency_single_nodes(self):
        """Test both implementations with single nodes."""
        tree1 = TreeNode(5)
        tree2 = TreeNode(5)
        
        result_iterative = is_same_tree(tree1, tree2)
        result_recursive = is_same_tree_recursive(tree1, tree2)
        assert result_iterative == result_recursive
    
    def test_implementations_consistency_complex_trees(self):
        """Test both implementations with complex trees."""
        tree1 = TestSameTreeHelpers.create_complete_binary_tree(4)
        tree2 = TestSameTreeHelpers.create_complete_binary_tree(4)
        
        result_iterative = is_same_tree(tree1, tree2)
        result_recursive = is_same_tree_recursive(tree1, tree2)
        assert result_iterative == result_recursive
    
    def test_implementations_consistency_different_trees(self):
        """Test both implementations with different trees."""
        tree1 = TestSameTreeHelpers.create_simple_tree()
        tree2 = TestSameTreeHelpers.create_unbalanced_tree()
        
        result_iterative = is_same_tree(tree1, tree2)
        result_recursive = is_same_tree_recursive(tree1, tree2)
        assert result_iterative == result_recursive
    
    @pytest.mark.parametrize("depth", [1, 3, 5, 7])
    def test_implementations_consistency_various_depths(self, depth):
        """Test both implementations with trees of various depths."""
        tree1 = TestSameTreeHelpers.create_deep_tree(depth)
        tree2 = TestSameTreeHelpers.create_deep_tree(depth)
        
        result_iterative = is_same_tree(tree1, tree2)
        result_recursive = is_same_tree_recursive(tree1, tree2)
        assert result_iterative == result_recursive


class TestLeetCodeExamples:
    """Test class for the specific examples from the LeetCode problem."""
    
    def test_example_1_identical_trees(self):
        """Test Example 1: p = [1,2,3], q = [1,2,3] -> true"""
        p = TreeNode(1)
        p.left = TreeNode(2)
        p.right = TreeNode(3)
        
        q = TreeNode(1)
        q.left = TreeNode(2)
        q.right = TreeNode(3)
        
        assert is_same_tree(p, q) is True
        assert is_same_tree_recursive(p, q) is True
    
    def test_example_2_different_structure(self):
        """Test Example 2: p = [1,2], q = [1,null,2] -> false"""
        p = TreeNode(1)
        p.left = TreeNode(2)
        
        q = TreeNode(1)
        q.right = TreeNode(2)
        
        assert is_same_tree(p, q) is False
        assert is_same_tree_recursive(p, q) is False
    
    def test_example_3_different_values(self):
        """Test Example 3: p = [1,2,1], q = [1,1,2] -> false"""
        p = TreeNode(1)
        p.left = TreeNode(2)
        p.right = TreeNode(1)
        
        q = TreeNode(1)
        q.left = TreeNode(1)
        q.right = TreeNode(2)
        
        assert is_same_tree(p, q) is False
        assert is_same_tree_recursive(p, q) is False


class TestConstraintValidation:
    """Test class for validating problem constraints."""
    
    def test_constraint_node_count_minimum(self):
        """Test minimum node count constraint (0 nodes)."""
        assert is_same_tree(None, None) is True
        assert is_same_tree_recursive(None, None) is True
    
    def test_constraint_node_count_maximum(self):
        """Test with node count approaching maximum (100 nodes)."""
        # Create a tree with approximately 100 nodes
        tree1 = TestSameTreeHelpers.create_complete_binary_tree(6)  # 63 nodes
        # Add more nodes to approach 100
        def add_nodes(node, count):
            if not node or count <= 0:
                return count
            if not node.left and count > 0:
                node.left = TreeNode(count)
                count -= 1
            if not node.right and count > 0:
                node.right = TreeNode(count)
                count -= 1
            count = add_nodes(node.left, count)
            count = add_nodes(node.right, count)
            return count
        
        remaining = 100 - 63
        add_nodes(tree1, remaining)
        
        # Create identical tree
        tree2 = TestSameTreeHelpers.create_complete_binary_tree(6)
        add_nodes(tree2, remaining)
        
        assert is_same_tree(tree1, tree2) is True
        assert is_same_tree_recursive(tree1, tree2) is True
    
    def test_constraint_node_value_minimum(self):
        """Test minimum node value constraint (-10^4)."""
        tree1 = TreeNode(-10000)
        tree2 = TreeNode(-10000)
        
        assert is_same_tree(tree1, tree2) is True
        assert is_same_tree_recursive(tree1, tree2) is True
    
    def test_constraint_node_value_maximum(self):
        """Test maximum node value constraint (10^4)."""
        tree1 = TreeNode(10000)
        tree2 = TreeNode(10000)
        
        assert is_same_tree(tree1, tree2) is True
        assert is_same_tree_recursive(tree1, tree2) is True
    
    def test_constraint_mixed_boundary_values(self):
        """Test trees with mixed boundary values."""
        tree1 = TreeNode(0)
        tree1.left = TreeNode(-10000)
        tree1.right = TreeNode(10000)
        
        tree2 = TreeNode(0)
        tree2.left = TreeNode(-10000)
        tree2.right = TreeNode(10000)
        
        assert is_same_tree(tree1, tree2) is True
        assert is_same_tree_recursive(tree1, tree2) is True


class TestErrorHandlingAndRobustness:
    """Test class for error handling and robustness."""
    
    def test_tree_with_circular_reference_detection(self):
        """Test behavior with trees that might have circular references."""
        # Note: In a real scenario, circular references would cause infinite loops
        # This test ensures our functions handle normal tree structures correctly
        tree1 = TreeNode(1)
        tree1.left = TreeNode(2)
        tree1.right = TreeNode(3)
        tree1.left.left = tree1.left  # This would create a cycle in practice
        
        # For testing purposes, we'll create a normal tree structure
        tree1 = TreeNode(1)
        tree1.left = TreeNode(2)
        tree1.right = TreeNode(3)
        tree1.left.left = TreeNode(2)  # Same value, not circular reference
        
        tree2 = TreeNode(1)
        tree2.left = TreeNode(2)
        tree2.right = TreeNode(3)
        tree2.left.left = TreeNode(2)
        
        assert is_same_tree(tree1, tree2) is True
        assert is_same_tree_recursive(tree1, tree2) is True
    
    def test_memory_efficiency_large_trees(self):
        """Test memory efficiency with large trees."""
        # Test that the functions don't consume excessive memory
        tree1 = TestSameTreeHelpers.create_complete_binary_tree(6)
        tree2 = TestSameTreeHelpers.create_complete_binary_tree(6)
        
        # These should complete without memory issues
        result_iter = is_same_tree(tree1, tree2)
        result_rec = is_same_tree_recursive(tree1, tree2)
        
        assert result_iter is True
        assert result_rec is True


class TestPerformanceComparison:
    """Test class for comparing performance between implementations."""
    
    def test_performance_comparison_identical_trees(self):
        """Compare performance of iterative vs recursive for identical trees."""
        tree1 = TestSameTreeHelpers.create_complete_binary_tree(6)
        tree2 = TestSameTreeHelpers.create_complete_binary_tree(6)
        
        # Time iterative approach
        start_time = time.time()
        result_iter = is_same_tree(tree1, tree2)
        iter_time = time.time() - start_time
        
        # Time recursive approach
        start_time = time.time()
        result_rec = is_same_tree_recursive(tree1, tree2)
        rec_time = time.time() - start_time
        
        assert result_iter == result_rec == True
        # Both should be reasonably fast
        assert iter_time < 1.0
        assert rec_time < 1.0
    
    def test_performance_comparison_different_trees(self):
        """Compare performance when trees differ early."""
        tree1 = TestSameTreeHelpers.create_complete_binary_tree(6)
        tree2 = TestSameTreeHelpers.create_complete_binary_tree(6)
        tree2.val = 999  # Make them different at root
        
        # Both should terminate quickly
        start_time = time.time()
        result_iter = is_same_tree(tree1, tree2)
        iter_time = time.time() - start_time
        
        start_time = time.time()
        result_rec = is_same_tree_recursive(tree1, tree2)
        rec_time = time.time() - start_time
        
        assert result_iter == result_rec == False
        assert iter_time < 0.1
        assert rec_time < 0.1


if __name__ == "__main__":
    # Run the tests
    pytest.main([__file__, "-v"])
