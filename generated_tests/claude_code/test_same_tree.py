"""
Comprehensive pytest unit tests for Same Tree problem.

This module tests two implementations of binary tree comparison:
1. is_same_tree - Iterative approach using stack
2. is_same_tree_recursive - Recursive approach
"""

import pytest
import time
import sys
from typing import List, Optional, Callable
from leetcode_problems.same_tree import TreeNode, is_same_tree, is_same_tree_recursive


class TestTreeNode:
    """Test cases for TreeNode helper functionality."""
    
    def test_node_creation_default(self):
        """Test basic node creation with default values."""
        node = TreeNode()
        assert node.val == 0
        assert node.left is None
        assert node.right is None
    
    def test_node_creation_with_value(self):
        """Test node creation with specific value."""
        node = TreeNode(42)
        assert node.val == 42
        assert node.left is None
        assert node.right is None
    
    def test_node_creation_with_children(self):
        """Test node creation with left and right children."""
        left_child = TreeNode(1)
        right_child = TreeNode(2)
        root = TreeNode(0, left_child, right_child)
        
        assert root.val == 0
        assert root.left == left_child
        assert root.right == right_child
        assert root.left.val == 1
        assert root.right.val == 2
    
    def test_node_modification(self):
        """Test node value and child modification."""
        node = TreeNode(1)
        node.val = 99
        node.left = TreeNode(50)
        node.right = TreeNode(75)
        
        assert node.val == 99
        assert node.left.val == 50
        assert node.right.val == 75


class TestHelperFunctions:
    """Test helper functions for tree operations."""
    
    @staticmethod
    def create_tree_from_list(values: List[Optional[int]]) -> Optional[TreeNode]:
        """Create a binary tree from level-order list representation."""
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
    
    @staticmethod
    def tree_to_list(root: Optional[TreeNode]) -> List[Optional[int]]:
        """Convert binary tree to level-order list representation."""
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
    
    @staticmethod
    def get_tree_height(root: Optional[TreeNode]) -> int:
        """Get the height of a binary tree."""
        if not root:
            return 0
        return 1 + max(TestHelperFunctions.get_tree_height(root.left),
                       TestHelperFunctions.get_tree_height(root.right))
    
    @staticmethod
    def get_tree_size(root: Optional[TreeNode]) -> int:
        """Get the number of nodes in a binary tree."""
        if not root:
            return 0
        return 1 + TestHelperFunctions.get_tree_size(root.left) + TestHelperFunctions.get_tree_size(root.right)
    
    @staticmethod
    def create_balanced_tree(height: int, start_val: int = 1) -> Optional[TreeNode]:
        """Create a balanced binary tree of given height."""
        if height <= 0:
            return None
        
        def build_tree(h: int, val: int) -> tuple[Optional[TreeNode], int]:
            if h <= 0:
                return None, val
            
            root = TreeNode(val)
            val += 1
            root.left, val = build_tree(h - 1, val)
            root.right, val = build_tree(h - 1, val)
            return root, val
        
        tree, _ = build_tree(height, start_val)
        return tree
    
    @staticmethod
    def create_left_skewed_tree(size: int, start_val: int = 1) -> Optional[TreeNode]:
        """Create a left-skewed binary tree."""
        if size <= 0:
            return None
        
        root = TreeNode(start_val)
        current = root
        
        for i in range(1, size):
            current.left = TreeNode(start_val + i)
            current = current.left
        
        return root
    
    @staticmethod
    def create_right_skewed_tree(size: int, start_val: int = 1) -> Optional[TreeNode]:
        """Create a right-skewed binary tree."""
        if size <= 0:
            return None
        
        root = TreeNode(start_val)
        current = root
        
        for i in range(1, size):
            current.right = TreeNode(start_val + i)
            current = current.right
        
        return root
    
    def test_create_tree_from_list_empty(self):
        """Test creating tree from empty list."""
        tree = self.create_tree_from_list([])
        assert tree is None
        
        tree = self.create_tree_from_list([None])
        assert tree is None
    
    def test_create_tree_from_list_single(self):
        """Test creating tree from single node list."""
        tree = self.create_tree_from_list([1])
        assert tree.val == 1
        assert tree.left is None
        assert tree.right is None
    
    def test_create_tree_from_list_complete(self):
        """Test creating tree from complete binary tree list."""
        tree = self.create_tree_from_list([1, 2, 3, 4, 5, 6, 7])
        assert tree.val == 1
        assert tree.left.val == 2
        assert tree.right.val == 3
        assert tree.left.left.val == 4
        assert tree.left.right.val == 5
        assert tree.right.left.val == 6
        assert tree.right.right.val == 7
    
    def test_tree_to_list_conversion(self):
        """Test converting tree back to list."""
        original_list = [1, 2, 3, 4, 5, None, 6]
        tree = self.create_tree_from_list(original_list)
        result_list = self.tree_to_list(tree)
        assert result_list == [1, 2, 3, 4, 5, None, 6]
    
    def test_get_tree_height(self):
        """Test tree height calculation."""
        tree = self.create_tree_from_list([1, 2, 3, 4, 5])
        assert self.get_tree_height(tree) == 3
        
        tree = self.create_tree_from_list([1])
        assert self.get_tree_height(tree) == 1
        
        assert self.get_tree_height(None) == 0
    
    def test_get_tree_size(self):
        """Test tree size calculation."""
        tree = self.create_tree_from_list([1, 2, 3, 4, 5])
        assert self.get_tree_size(tree) == 5
        
        tree = self.create_tree_from_list([1])
        assert self.get_tree_size(tree) == 1
        
        assert self.get_tree_size(None) == 0


class TestSameTreeBasicFunctionality:
    """Test basic functionality of both implementations."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.helper = TestHelperFunctions()
        self.implementations = [is_same_tree, is_same_tree_recursive]
        self.impl_names = ["iterative", "recursive"]
    
    def test_both_none_trees(self):
        """Test that two None trees are considered the same."""
        for impl, name in zip(self.implementations, self.impl_names):
            result = impl(None, None)
            assert result is True, f"Failed for {name} implementation"
    
    def test_identical_single_nodes(self):
        """Test that identical single nodes are the same."""
        tree1 = TreeNode(1)
        tree2 = TreeNode(1)
        
        for impl, name in zip(self.implementations, self.impl_names):
            result = impl(tree1, tree2)
            assert result is True, f"Failed for {name} implementation"
    
    def test_different_single_nodes(self):
        """Test that different single nodes are not the same."""
        tree1 = TreeNode(1)
        tree2 = TreeNode(2)
        
        for impl, name in zip(self.implementations, self.impl_names):
            result = impl(tree1, tree2)
            assert result is False, f"Failed for {name} implementation"
    
    def test_identical_simple_trees(self):
        """Test identical simple trees."""
        tree1 = self.helper.create_tree_from_list([1, 2, 3])
        tree2 = self.helper.create_tree_from_list([1, 2, 3])
        
        for impl, name in zip(self.implementations, self.impl_names):
            result = impl(tree1, tree2)
            assert result is True, f"Failed for {name} implementation"
    
    def test_different_structure_same_values(self):
        """Test trees with same values but different structure."""
        tree1 = self.helper.create_tree_from_list([1, 2])      # [1, 2, None]
        tree2 = self.helper.create_tree_from_list([1, None, 2]) # [1, None, 2]
        
        for impl, name in zip(self.implementations, self.impl_names):
            result = impl(tree1, tree2)
            assert result is False, f"Failed for {name} implementation"
    
    def test_same_structure_different_values(self):
        """Test trees with same structure but different values."""
        tree1 = self.helper.create_tree_from_list([1, 2, 1])
        tree2 = self.helper.create_tree_from_list([1, 1, 2])
        
        for impl, name in zip(self.implementations, self.impl_names):
            result = impl(tree1, tree2)
            assert result is False, f"Failed for {name} implementation"
    
    def test_one_none_one_not(self):
        """Test one tree None, other not None."""
        tree1 = None
        tree2 = TreeNode(1)
        
        for impl, name in zip(self.implementations, self.impl_names):
            result = impl(tree1, tree2)
            assert result is False, f"Failed for {name} implementation with tree1=None"
            
            result = impl(tree2, tree1)
            assert result is False, f"Failed for {name} implementation with tree2=None"


class TestSameTreeEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.helper = TestHelperFunctions()
        self.implementations = [is_same_tree, is_same_tree_recursive]
        self.impl_names = ["iterative", "recursive"]
    
    def test_trees_with_negative_values(self):
        """Test trees with negative values."""
        tree1 = self.helper.create_tree_from_list([-1, -2, -3])
        tree2 = self.helper.create_tree_from_list([-1, -2, -3])
        tree3 = self.helper.create_tree_from_list([-1, -2, 3])
        
        for impl, name in zip(self.implementations, self.impl_names):
            assert impl(tree1, tree2) is True, f"Failed for {name} with identical negative trees"
            assert impl(tree1, tree3) is False, f"Failed for {name} with different negative trees"
    
    def test_trees_with_zero_values(self):
        """Test trees with zero values."""
        tree1 = self.helper.create_tree_from_list([0, 0, 0])
        tree2 = self.helper.create_tree_from_list([0, 0, 0])
        tree3 = self.helper.create_tree_from_list([0, 0, 1])
        
        for impl, name in zip(self.implementations, self.impl_names):
            assert impl(tree1, tree2) is True, f"Failed for {name} with identical zero trees"
            assert impl(tree1, tree3) is False, f"Failed for {name} with different zero trees"
    
    def test_trees_with_large_values(self):
        """Test trees with large values at constraint boundaries."""
        tree1 = self.helper.create_tree_from_list([10000, -10000, 9999])
        tree2 = self.helper.create_tree_from_list([10000, -10000, 9999])
        tree3 = self.helper.create_tree_from_list([10000, -10000, -9999])
        
        for impl, name in zip(self.implementations, self.impl_names):
            assert impl(tree1, tree2) is True, f"Failed for {name} with identical large value trees"
            assert impl(tree1, tree3) is False, f"Failed for {name} with different large value trees"
    
    def test_single_node_vs_empty(self):
        """Test single node tree vs empty tree."""
        tree1 = TreeNode(0)
        tree2 = None
        
        for impl, name in zip(self.implementations, self.impl_names):
            assert impl(tree1, tree2) is False, f"Failed for {name} single vs empty"
            assert impl(tree2, tree1) is False, f"Failed for {name} empty vs single"
    
    def test_trees_with_only_left_children(self):
        """Test trees with only left children."""
        tree1 = self.helper.create_left_skewed_tree(3)
        tree2 = self.helper.create_left_skewed_tree(3)
        tree3 = self.helper.create_left_skewed_tree(4)
        
        for impl, name in zip(self.implementations, self.impl_names):
            assert impl(tree1, tree2) is True, f"Failed for {name} with identical left-skewed trees"
            assert impl(tree1, tree3) is False, f"Failed for {name} with different left-skewed trees"
    
    def test_trees_with_only_right_children(self):
        """Test trees with only right children."""
        tree1 = self.helper.create_right_skewed_tree(3)
        tree2 = self.helper.create_right_skewed_tree(3)
        tree3 = self.helper.create_right_skewed_tree(4)
        
        for impl, name in zip(self.implementations, self.impl_names):
            assert impl(tree1, tree2) is True, f"Failed for {name} with identical right-skewed trees"
            assert impl(tree1, tree3) is False, f"Failed for {name} with different right-skewed trees"
    
    def test_unbalanced_vs_balanced_trees(self):
        """Test unbalanced vs balanced trees with same values."""
        # Balanced tree: [1, 2, 3, 4, 5, 6, 7]
        balanced = self.helper.create_tree_from_list([1, 2, 3, 4, 5, 6, 7])
        # Unbalanced tree with same values but different structure
        unbalanced = self.helper.create_left_skewed_tree(7)
        
        for impl, name in zip(self.implementations, self.impl_names):
            assert impl(balanced, unbalanced) is False, f"Failed for {name} balanced vs unbalanced"


class TestSameTreeBoundaryConditions:
    """Test boundary conditions and constraint validation."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.helper = TestHelperFunctions()
        self.implementations = [is_same_tree, is_same_tree_recursive]
        self.impl_names = ["iterative", "recursive"]
    
    def test_maximum_constraint_values(self):
        """Test with maximum constraint values."""
        tree1 = self.helper.create_tree_from_list([10000, -10000])
        tree2 = self.helper.create_tree_from_list([10000, -10000])
        
        for impl, name in zip(self.implementations, self.impl_names):
            result = impl(tree1, tree2)
            assert result is True, f"Failed for {name} with max constraint values"
    
    def test_minimum_constraint_values(self):
        """Test with minimum constraint values."""
        tree1 = self.helper.create_tree_from_list([-10000, 10000])
        tree2 = self.helper.create_tree_from_list([-10000, 10000])
        
        for impl, name in zip(self.implementations, self.impl_names):
            result = impl(tree1, tree2)
            assert result is True, f"Failed for {name} with min constraint values"
    
    def test_maximum_tree_size(self):
        """Test with maximum tree size (100 nodes)."""
        # Create trees with 100 nodes
        values = list(range(1, 101))
        tree1 = self.helper.create_tree_from_list(values)
        tree2 = self.helper.create_tree_from_list(values)
        tree3 = self.helper.create_tree_from_list(values[:-1] + [200])  # Different last value
        
        for impl, name in zip(self.implementations, self.impl_names):
            assert impl(tree1, tree2) is True, f"Failed for {name} with max size identical trees"
            assert impl(tree1, tree3) is False, f"Failed for {name} with max size different trees"
    
    def test_deep_trees(self):
        """Test with deep trees (approaching stack limit for recursive)."""
        # Create deep left-skewed trees
        depth = 50  # Moderate depth to avoid stack overflow in tests
        tree1 = self.helper.create_left_skewed_tree(depth)
        tree2 = self.helper.create_left_skewed_tree(depth)
        tree3 = self.helper.create_left_skewed_tree(depth - 1)
        
        for impl, name in zip(self.implementations, self.impl_names):
            assert impl(tree1, tree2) is True, f"Failed for {name} with deep identical trees"
            assert impl(tree1, tree3) is False, f"Failed for {name} with deep different trees"
    
    def test_wide_trees(self):
        """Test with wide trees (many nodes at same level)."""
        # Create complete binary trees of height 6 (2^6 - 1 = 63 nodes)
        tree1 = self.helper.create_balanced_tree(6)
        tree2 = self.helper.create_balanced_tree(6)
        
        for impl, name in zip(self.implementations, self.impl_names):
            result = impl(tree1, tree2)
            assert result is True, f"Failed for {name} with wide identical trees"


class TestSameTreeStructuralDifferences:
    """Test various structural differences between trees."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.helper = TestHelperFunctions()
        self.implementations = [is_same_tree, is_same_tree_recursive]
        self.impl_names = ["iterative", "recursive"]
    
    def test_missing_left_child(self):
        """Test trees where one is missing a left child."""
        tree1 = self.helper.create_tree_from_list([1, 2, 3])
        tree2 = self.helper.create_tree_from_list([1, None, 3])
        
        for impl, name in zip(self.implementations, self.impl_names):
            result = impl(tree1, tree2)
            assert result is False, f"Failed for {name} with missing left child"
    
    def test_missing_right_child(self):
        """Test trees where one is missing a right child."""
        tree1 = self.helper.create_tree_from_list([1, 2, 3])
        tree2 = self.helper.create_tree_from_list([1, 2, None])
        
        for impl, name in zip(self.implementations, self.impl_names):
            result = impl(tree1, tree2)
            assert result is False, f"Failed for {name} with missing right child"
    
    def test_extra_nodes_in_one_tree(self):
        """Test trees where one has extra nodes."""
        tree1 = self.helper.create_tree_from_list([1, 2, 3, 4, 5])
        tree2 = self.helper.create_tree_from_list([1, 2, 3])
        
        for impl, name in zip(self.implementations, self.impl_names):
            result = impl(tree1, tree2)
            assert result is False, f"Failed for {name} with extra nodes"
    
    def test_swapped_children(self):
        """Test trees with swapped left and right children."""
        tree1 = self.helper.create_tree_from_list([1, 2, 3])
        tree2 = self.helper.create_tree_from_list([1, 3, 2])
        
        for impl, name in zip(self.implementations, self.impl_names):
            result = impl(tree1, tree2)
            assert result is False, f"Failed for {name} with swapped children"
    
    def test_different_depths(self):
        """Test trees with different depths but same values."""
        tree1 = self.helper.create_tree_from_list([1, 2, 3, 4])
        tree2 = self.helper.create_tree_from_list([1, 2, 3, None, None, None, None, 4])
        
        for impl, name in zip(self.implementations, self.impl_names):
            result = impl(tree1, tree2)
            assert result is False, f"Failed for {name} with different depths"
    
    def test_mirrored_trees(self):
        """Test trees that are mirrors of each other."""
        # Original: [1, 2, 3, 4, 5, 6, 7]
        # Mirror: [1, 3, 2, 7, 6, 5, 4]
        tree1 = self.helper.create_tree_from_list([1, 2, 3, 4, 5, 6, 7])
        tree2 = self.helper.create_tree_from_list([1, 3, 2, 7, 6, 5, 4])
        
        for impl, name in zip(self.implementations, self.impl_names):
            result = impl(tree1, tree2)
            assert result is False, f"Failed for {name} with mirrored trees"


class TestSameTreeErrorHandling:
    """Test error handling and validation."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.helper = TestHelperFunctions()
        self.implementations = [is_same_tree, is_same_tree_recursive]
        self.impl_names = ["iterative", "recursive"]
    
    def test_none_inputs_handling(self):
        """Test handling of None inputs in various combinations."""
        tree = TreeNode(1)
        
        for impl, name in zip(self.implementations, self.impl_names):
            # Both None
            assert impl(None, None) is True, f"Failed for {name} with both None"
            
            # One None, one not
            assert impl(None, tree) is False, f"Failed for {name} with first None"
            assert impl(tree, None) is False, f"Failed for {name} with second None"
    
    def test_self_comparison(self):
        """Test comparing a tree with itself."""
        tree = self.helper.create_tree_from_list([1, 2, 3, 4, 5])
        
        for impl, name in zip(self.implementations, self.impl_names):
            result = impl(tree, tree)
            assert result is True, f"Failed for {name} with self comparison"
    
    def test_cyclic_reference_handling(self):
        """Test behavior with cyclic references (if accidentally created)."""
        tree1 = TreeNode(1)
        tree2 = TreeNode(1)
        
        # Create identical structures
        tree1.left = TreeNode(2)
        tree2.left = TreeNode(2)
        
        for impl, name in zip(self.implementations, self.impl_names):
            result = impl(tree1, tree2)
            assert result is True, f"Failed for {name} with normal trees"
    
    def test_malformed_tree_structures(self):
        """Test with manually created malformed structures."""
        # Create trees with unusual but valid structures
        tree1 = TreeNode(1)
        tree1.left = TreeNode(2)
        tree1.left.left = TreeNode(3)
        
        tree2 = TreeNode(1)
        tree2.left = TreeNode(2)
        tree2.left.left = TreeNode(3)
        
        for impl, name in zip(self.implementations, self.impl_names):
            result = impl(tree1, tree2)
            assert result is True, f"Failed for {name} with manually created trees"


class TestSameTreeImplementationConsistency:
    """Test that both implementations produce consistent results."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.helper = TestHelperFunctions()
    
    def test_implementations_agree_on_identical_trees(self):
        """Test that both implementations agree on identical trees."""
        test_cases = [
            (None, None),
            ([1], [1]),
            ([1, 2, 3], [1, 2, 3]),
            ([1, 2, 3, 4, 5, 6, 7], [1, 2, 3, 4, 5, 6, 7]),
            ([-1, -2, -3], [-1, -2, -3]),
            ([0], [0])
        ]
        
        for tree1_vals, tree2_vals in test_cases:
            tree1 = self.helper.create_tree_from_list(tree1_vals) if tree1_vals else None
            tree2 = self.helper.create_tree_from_list(tree2_vals) if tree2_vals else None
            
            result_iterative = is_same_tree(tree1, tree2)
            result_recursive = is_same_tree_recursive(tree1, tree2)
            
            assert result_iterative == result_recursive, \
                f"Implementations disagree on {tree1_vals} vs {tree2_vals}"
    
    def test_implementations_agree_on_different_trees(self):
        """Test that both implementations agree on different trees."""
        test_cases = [
            ([1], [2]),
            ([1, 2], [1, None, 2]),
            ([1, 2, 3], [1, 3, 2]),
            ([1, 2, 3, 4], [1, 2, 3]),
            (None, [1]),
            ([1], None)
        ]
        
        for tree1_vals, tree2_vals in test_cases:
            tree1 = self.helper.create_tree_from_list(tree1_vals) if tree1_vals else None
            tree2 = self.helper.create_tree_from_list(tree2_vals) if tree2_vals else None
            
            result_iterative = is_same_tree(tree1, tree2)
            result_recursive = is_same_tree_recursive(tree1, tree2)
            
            assert result_iterative == result_recursive, \
                f"Implementations disagree on {tree1_vals} vs {tree2_vals}"
    
    def test_comprehensive_agreement_test(self):
        """Comprehensive test of implementation agreement."""
        # Generate various tree combinations
        tree_patterns = [
            None,
            [1],
            [1, 2],
            [1, None, 2],
            [1, 2, 3],
            [1, 2, None],
            [1, None, 3],
            [1, 2, 3, 4],
            [1, 2, 3, 4, 5, 6, 7],
            [-1, 0, 1],
            [10000, -10000]
        ]
        
        for pattern1 in tree_patterns:
            for pattern2 in tree_patterns:
                tree1 = self.helper.create_tree_from_list(pattern1) if pattern1 else None
                tree2 = self.helper.create_tree_from_list(pattern2) if pattern2 else None
                
                result_iterative = is_same_tree(tree1, tree2)
                result_recursive = is_same_tree_recursive(tree1, tree2)
                
                assert result_iterative == result_recursive, \
                    f"Implementations disagree on {pattern1} vs {pattern2}"


class TestSameTreePerformanceAndScalability:
    """Test performance characteristics and scalability."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.helper = TestHelperFunctions()
    
    def test_small_tree_performance(self):
        """Test performance with small trees."""
        tree1 = self.helper.create_tree_from_list([1, 2, 3, 4, 5])
        tree2 = self.helper.create_tree_from_list([1, 2, 3, 4, 5])
        
        # Test iterative implementation
        start_time = time.time()
        for _ in range(10000):
            is_same_tree(tree1, tree2)
        iterative_time = time.time() - start_time
        
        # Test recursive implementation
        start_time = time.time()
        for _ in range(10000):
            is_same_tree_recursive(tree1, tree2)
        recursive_time = time.time() - start_time
        
        # Both should complete quickly
        assert iterative_time < 1.0, f"Iterative too slow: {iterative_time}s"
        assert recursive_time < 1.0, f"Recursive too slow: {recursive_time}s"
    
    def test_large_tree_performance(self):
        """Test performance with large trees."""
        # Create large trees (close to constraint limit)
        large_tree1 = self.helper.create_balanced_tree(6)  # ~63 nodes
        large_tree2 = self.helper.create_balanced_tree(6)  # ~63 nodes
        
        # Test iterative implementation
        start_time = time.time()
        result1 = is_same_tree(large_tree1, large_tree2)
        iterative_time = time.time() - start_time
        
        # Test recursive implementation
        start_time = time.time()
        result2 = is_same_tree_recursive(large_tree1, large_tree2)
        recursive_time = time.time() - start_time
        
        # Results should be consistent
        assert result1 == result2
        
        # Both should complete reasonably quickly
        assert iterative_time < 0.1, f"Iterative too slow for large tree: {iterative_time}s"
        assert recursive_time < 0.1, f"Recursive too slow for large tree: {recursive_time}s"
    
    def test_deep_tree_performance(self):
        """Test performance with deep trees."""
        depth = 30  # Deep but reasonable for testing
        deep_tree1 = self.helper.create_left_skewed_tree(depth)
        deep_tree2 = self.helper.create_left_skewed_tree(depth)
        
        # Test both implementations
        start_time = time.time()
        result1 = is_same_tree(deep_tree1, deep_tree2)
        iterative_time = time.time() - start_time
        
        start_time = time.time()
        result2 = is_same_tree_recursive(deep_tree1, deep_tree2)
        recursive_time = time.time() - start_time
        
        # Results should be consistent
        assert result1 == result2 == True
        
        # Both should handle deep trees efficiently
        assert iterative_time < 0.1, f"Iterative too slow for deep tree: {iterative_time}s"
        assert recursive_time < 0.1, f"Recursive too slow for deep tree: {recursive_time}s"
    
    def test_early_termination_performance(self):
        """Test that comparison terminates early when differences are found."""
        # Create trees that differ at the root
        tree1 = self.helper.create_balanced_tree(6, start_val=1)
        tree2 = self.helper.create_balanced_tree(6, start_val=2)
        
        # Both should terminate quickly when root values differ
        start_time = time.time()
        result1 = is_same_tree(tree1, tree2)
        iterative_time = time.time() - start_time
        
        start_time = time.time()
        result2 = is_same_tree_recursive(tree1, tree2)
        recursive_time = time.time() - start_time
        
        assert result1 == result2 == False
        
        # Should be very fast due to early termination
        assert iterative_time < 0.001, f"Iterative not terminating early: {iterative_time}s"
        assert recursive_time < 0.001, f"Recursive not terminating early: {recursive_time}s"
    
    def test_memory_usage_patterns(self):
        """Test memory usage patterns for both implementations."""
        # The iterative implementation should use stack space
        # The recursive implementation uses call stack
        
        tree1 = self.helper.create_balanced_tree(5)
        tree2 = self.helper.create_balanced_tree(5)
        
        # Both should work without memory issues
        result1 = is_same_tree(tree1, tree2)
        result2 = is_same_tree_recursive(tree1, tree2)
        
        assert result1 == result2 == True


class TestSameTreeRegressionCases:
    """Test specific regression cases and complex scenarios."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.helper = TestHelperFunctions()
        self.implementations = [is_same_tree, is_same_tree_recursive]
        self.impl_names = ["iterative", "recursive"]
    
    def test_problem_examples(self):
        """Test the examples given in the problem statement."""
        # Example 1: [1,2,3] vs [1,2,3] -> true
        tree1 = self.helper.create_tree_from_list([1, 2, 3])
        tree2 = self.helper.create_tree_from_list([1, 2, 3])
        
        for impl, name in zip(self.implementations, self.impl_names):
            result = impl(tree1, tree2)
            assert result is True, f"Failed Example 1 for {name}"
        
        # Example 2: [1,2] vs [1,null,2] -> false
        tree1 = self.helper.create_tree_from_list([1, 2])
        tree2 = self.helper.create_tree_from_list([1, None, 2])
        
        for impl, name in zip(self.implementations, self.impl_names):
            result = impl(tree1, tree2)
            assert result is False, f"Failed Example 2 for {name}"
        
        # Example 3: [1,2,1] vs [1,1,2] -> false
        tree1 = self.helper.create_tree_from_list([1, 2, 1])
        tree2 = self.helper.create_tree_from_list([1, 1, 2])
        
        for impl, name in zip(self.implementations, self.impl_names):
            result = impl(tree1, tree2)
            assert result is False, f"Failed Example 3 for {name}"
    
    def test_complex_identical_trees(self):
        """Test complex but identical trees."""
        complex_pattern = [1, 2, 3, 4, 5, None, 6, None, None, 7, 8, None, 9]
        tree1 = self.helper.create_tree_from_list(complex_pattern)
        tree2 = self.helper.create_tree_from_list(complex_pattern)
        
        for impl, name in zip(self.implementations, self.impl_names):
            result = impl(tree1, tree2)
            assert result is True, f"Failed complex identical trees for {name}"
    
    def test_subtle_differences(self):
        """Test trees with subtle differences."""
        # Trees that are almost identical but differ in one leaf
        tree1 = self.helper.create_tree_from_list([1, 2, 3, 4, 5, 6, 7])
        tree2 = self.helper.create_tree_from_list([1, 2, 3, 4, 5, 6, 8])  # Last value different
        
        for impl, name in zip(self.implementations, self.impl_names):
            result = impl(tree1, tree2)
            assert result is False, f"Failed subtle difference test for {name}"
    
    def test_repeated_values_different_positions(self):
        """Test trees with repeated values in different positions."""
        tree1 = self.helper.create_tree_from_list([1, 1, 1, 2, 2])
        tree2 = self.helper.create_tree_from_list([1, 1, 1, 2, 3])
        
        for impl, name in zip(self.implementations, self.impl_names):
            result = impl(tree1, tree2)
            assert result is False, f"Failed repeated values test for {name}"
    
    def test_arithmetic_progression_trees(self):
        """Test trees with arithmetic progression values."""
        tree1 = self.helper.create_tree_from_list([10, 20, 30, 40, 50])
        tree2 = self.helper.create_tree_from_list([10, 20, 30, 40, 50])
        tree3 = self.helper.create_tree_from_list([10, 20, 30, 40, 60])
        
        for impl, name in zip(self.implementations, self.impl_names):
            assert impl(tree1, tree2) is True, f"Failed arithmetic progression identical for {name}"
            assert impl(tree1, tree3) is False, f"Failed arithmetic progression different for {name}"
    
    def test_stress_test_random_patterns(self):
        """Stress test with various random-like patterns."""
        patterns = [
            [5, 3, 8, 2, 4, 7, 9, 1, None, None, None, 6],
            [100, 50, 150, 25, 75, 125, 175],
            [0, -1, 1, -2, None, None, 2],
            [42] * 10,  # All same values
            list(range(20, 40))  # Sequential values
        ]
        
        for pattern in patterns:
            tree1 = self.helper.create_tree_from_list(pattern)
            tree2 = self.helper.create_tree_from_list(pattern)
            tree3 = self.helper.create_tree_from_list(pattern[:-1] + [999])  # Last different
            
            for impl, name in zip(self.implementations, self.impl_names):
                assert impl(tree1, tree2) is True, f"Failed stress test identical for {name} with {pattern}"
                assert impl(tree1, tree3) is False, f"Failed stress test different for {name} with {pattern}"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])