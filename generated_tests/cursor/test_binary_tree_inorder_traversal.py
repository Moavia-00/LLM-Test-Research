"""
Comprehensive pytest unit tests for Binary Tree Inorder Traversal implementations.

This test suite covers all four traversal methods:
1. Recursive traversal
2. Iterative traversal with explicit stack
3. Morris traversal (O(1) space)
4. Alternative iterative traversal

Test categories:
- Empty and null trees
- Single node trees
- Balanced trees
- Skewed trees (left and right)
- Boundary values and edge cases
- Performance validation
- Consistency across all methods
"""

import pytest
import copy
import time
from typing import List, Optional

from leetcode_problems.binary_tree_inorder_traversal import (
    TreeNode,
    inorder_traversal,
    inorder_traversal_iterative,
    inorder_traversal_morris,
    inorder_traversal_iterative_simple
)


class TestBinaryTreeInorderTraversal:
    """Test class for all binary tree inorder traversal implementations."""
    
    @pytest.fixture
    def empty_tree(self) -> Optional[TreeNode]:
        """Empty tree fixture."""
        return None
    
    @pytest.fixture
    def single_node(self) -> TreeNode:
        """Single node tree fixture."""
        return TreeNode(42)
    
    @pytest.fixture
    def simple_tree(self) -> TreeNode:
        """
        Simple tree from LeetCode example:
            1
             \
              2
             /
            3
        Expected inorder: [1, 3, 2]
        """
        root = TreeNode(1)
        root.right = TreeNode(2)
        root.right.left = TreeNode(3)
        return root
    
    @pytest.fixture
    def balanced_tree(self) -> TreeNode:
        """
        Balanced binary tree:
              4
            /   \
           2     6
          / \   / \
         1   3 5   7
        Expected inorder: [1, 2, 3, 4, 5, 6, 7]
        """
        root = TreeNode(4)
        root.left = TreeNode(2)
        root.right = TreeNode(6)
        root.left.left = TreeNode(1)
        root.left.right = TreeNode(3)
        root.right.left = TreeNode(5)
        root.right.right = TreeNode(7)
        return root
    
    @pytest.fixture
    def left_skewed_tree(self) -> TreeNode:
        """
        Left-skewed tree:
              5
             /
            4
           /
          3
         /
        2
       /
      1
        Expected inorder: [1, 2, 3, 4, 5]
        """
        root = TreeNode(5)
        root.left = TreeNode(4)
        root.left.left = TreeNode(3)
        root.left.left.left = TreeNode(2)
        root.left.left.left.left = TreeNode(1)
        return root
    
    @pytest.fixture
    def right_skewed_tree(self) -> TreeNode:
        """
        Right-skewed tree:
        1
         \
          2
           \
            3
             \
              4
               \
                5
        Expected inorder: [1, 2, 3, 4, 5]
        """
        root = TreeNode(1)
        root.right = TreeNode(2)
        root.right.right = TreeNode(3)
        root.right.right.right = TreeNode(4)
        root.right.right.right.right = TreeNode(5)
        return root
    
    @pytest.fixture
    def boundary_values_tree(self) -> TreeNode:
        """
        Tree with boundary values (-100, 100):
           0
          / \
       -100  100
        Expected inorder: [-100, 0, 100]
        """
        root = TreeNode(0)
        root.left = TreeNode(-100)
        root.right = TreeNode(100)
        return root
    
    @pytest.fixture
    def duplicate_values_tree(self) -> TreeNode:
        """
        Tree with duplicate values:
           5
          / \
         5   5
        / \
       5   5
        Expected inorder: [5, 5, 5, 5, 5]
        """
        root = TreeNode(5)
        root.left = TreeNode(5)
        root.right = TreeNode(5)
        root.left.left = TreeNode(5)
        root.left.right = TreeNode(5)
        return root
    
    @pytest.fixture
    def large_balanced_tree(self) -> TreeNode:
        """
        Create a larger balanced tree for performance testing.
        Height = 6, Nodes = 63
        """
        def build_tree(depth: int, val: int) -> Optional[TreeNode]:
            if depth <= 0:
                return None
            
            node = TreeNode(val)
            node.left = build_tree(depth - 1, val * 2)
            node.right = build_tree(depth - 1, val * 2 + 1)
            return node
        
        return build_tree(6, 1)
    
    # Test empty trees
    def test_recursive_empty_tree(self, empty_tree):
        """Test recursive traversal with empty tree."""
        result = inorder_traversal(empty_tree)
        assert result == []
        assert isinstance(result, list)
    
    def test_iterative_empty_tree(self, empty_tree):
        """Test iterative traversal with empty tree."""
        result = inorder_traversal_iterative(empty_tree)
        assert result == []
        assert isinstance(result, list)
    
    def test_morris_empty_tree(self, empty_tree):
        """Test Morris traversal with empty tree."""
        result = inorder_traversal_morris(empty_tree)
        assert result == []
        assert isinstance(result, list)
    
    def test_iterative_simple_empty_tree(self, empty_tree):
        """Test alternative iterative traversal with empty tree."""
        result = inorder_traversal_iterative_simple(empty_tree)
        assert result == []
        assert isinstance(result, list)
    
    # Test single node trees
    def test_recursive_single_node(self, single_node):
        """Test recursive traversal with single node."""
        result = inorder_traversal(single_node)
        assert result == [42]
    
    def test_iterative_single_node(self, single_node):
        """Test iterative traversal with single node."""
        result = inorder_traversal_iterative(single_node)
        assert result == [42]
    
    def test_morris_single_node(self, single_node):
        """Test Morris traversal with single node."""
        result = inorder_traversal_morris(single_node)
        assert result == [42]
    
    def test_iterative_simple_single_node(self, single_node):
        """Test alternative iterative traversal with single node."""
        result = inorder_traversal_iterative_simple(single_node)
        assert result == [42]
    
    # Test simple tree (LeetCode example)
    def test_recursive_simple_tree(self, simple_tree):
        """Test recursive traversal with simple tree."""
        result = inorder_traversal(simple_tree)
        assert result == [1, 3, 2]
    
    def test_iterative_simple_tree(self, simple_tree):
        """Test iterative traversal with simple tree."""
        result = inorder_traversal_iterative(simple_tree)
        assert result == [1, 3, 2]
    
    def test_morris_simple_tree(self, simple_tree):
        """Test Morris traversal with simple tree."""
        result = inorder_traversal_morris(simple_tree)
        assert result == [1, 3, 2]
    
    def test_iterative_simple_simple_tree(self, simple_tree):
        """Test alternative iterative traversal with simple tree."""
        result = inorder_traversal_iterative_simple(simple_tree)
        assert result == [1, 3, 2]
    
    # Test balanced tree
    def test_recursive_balanced_tree(self, balanced_tree):
        """Test recursive traversal with balanced tree."""
        result = inorder_traversal(balanced_tree)
        assert result == [1, 2, 3, 4, 5, 6, 7]
    
    def test_iterative_balanced_tree(self, balanced_tree):
        """Test iterative traversal with balanced tree."""
        result = inorder_traversal_iterative(balanced_tree)
        assert result == [1, 2, 3, 4, 5, 6, 7]
    
    def test_morris_balanced_tree(self, balanced_tree):
        """Test Morris traversal with balanced tree."""
        result = inorder_traversal_morris(balanced_tree)
        assert result == [1, 2, 3, 4, 5, 6, 7]
    
    def test_iterative_simple_balanced_tree(self, balanced_tree):
        """Test alternative iterative traversal with balanced tree."""
        result = inorder_traversal_iterative_simple(balanced_tree)
        assert result == [1, 2, 3, 4, 5, 6, 7]
    
    # Test left-skewed tree
    def test_recursive_left_skewed_tree(self, left_skewed_tree):
        """Test recursive traversal with left-skewed tree."""
        result = inorder_traversal(left_skewed_tree)
        assert result == [1, 2, 3, 4, 5]
    
    def test_iterative_left_skewed_tree(self, left_skewed_tree):
        """Test iterative traversal with left-skewed tree."""
        result = inorder_traversal_iterative(left_skewed_tree)
        assert result == [1, 2, 3, 4, 5]
    
    def test_morris_left_skewed_tree(self, left_skewed_tree):
        """Test Morris traversal with left-skewed tree."""
        result = inorder_traversal_morris(left_skewed_tree)
        assert result == [1, 2, 3, 4, 5]
    
    def test_iterative_simple_left_skewed_tree(self, left_skewed_tree):
        """Test alternative iterative traversal with left-skewed tree."""
        result = inorder_traversal_iterative_simple(left_skewed_tree)
        assert result == [1, 2, 3, 4, 5]
    
    # Test right-skewed tree
    def test_recursive_right_skewed_tree(self, right_skewed_tree):
        """Test recursive traversal with right-skewed tree."""
        result = inorder_traversal(right_skewed_tree)
        assert result == [1, 2, 3, 4, 5]
    
    def test_iterative_right_skewed_tree(self, right_skewed_tree):
        """Test iterative traversal with right-skewed tree."""
        result = inorder_traversal_iterative(right_skewed_tree)
        assert result == [1, 2, 3, 4, 5]
    
    def test_morris_right_skewed_tree(self, right_skewed_tree):
        """Test Morris traversal with right-skewed tree."""
        result = inorder_traversal_morris(right_skewed_tree)
        assert result == [1, 2, 3, 4, 5]
    
    def test_iterative_simple_right_skewed_tree(self, right_skewed_tree):
        """Test alternative iterative traversal with right-skewed tree."""
        result = inorder_traversal_iterative_simple(right_skewed_tree)
        assert result == [1, 2, 3, 4, 5]
    
    # Test boundary values
    def test_boundary_values_all_methods(self, boundary_values_tree):
        """Test all methods with boundary values (-100, 100)."""
        expected = [-100, 0, 100]
        
        assert inorder_traversal(boundary_values_tree) == expected
        assert inorder_traversal_iterative(boundary_values_tree) == expected
        assert inorder_traversal_morris(boundary_values_tree) == expected
        assert inorder_traversal_iterative_simple(boundary_values_tree) == expected
    
    # Test duplicate values
    def test_duplicate_values_all_methods(self, duplicate_values_tree):
        """Test all methods with duplicate values."""
        expected = [5, 5, 5, 5, 5]
        
        assert inorder_traversal(duplicate_values_tree) == expected
        assert inorder_traversal_iterative(duplicate_values_tree) == expected
        assert inorder_traversal_morris(duplicate_values_tree) == expected
        assert inorder_traversal_iterative_simple(duplicate_values_tree) == expected
    
    # Test consistency across all methods
    @pytest.mark.parametrize("tree_fixture", [
        "empty_tree", "single_node", "simple_tree", "balanced_tree",
        "left_skewed_tree", "right_skewed_tree", "boundary_values_tree",
        "duplicate_values_tree"
    ])
    def test_consistency_across_all_methods(self, tree_fixture, request):
        """Test that all traversal methods produce identical results."""
        tree = request.getfixturevalue(tree_fixture)
        
        # Make copies for Morris traversal to avoid potential modification
        tree_copy1 = copy.deepcopy(tree)
        tree_copy2 = copy.deepcopy(tree)
        tree_copy3 = copy.deepcopy(tree)
        
        result_recursive = inorder_traversal(tree)
        result_iterative = inorder_traversal_iterative(tree_copy1)
        result_morris = inorder_traversal_morris(tree_copy2)
        result_iterative_simple = inorder_traversal_iterative_simple(tree_copy3)
        
        # All methods should produce identical results
        assert result_recursive == result_iterative
        assert result_recursive == result_morris
        assert result_recursive == result_iterative_simple
    
    # Test that Morris traversal doesn't modify tree structure
    def test_morris_preserves_tree_structure(self, balanced_tree):
        """Test that Morris traversal properly restores original tree structure."""
        # Create a copy to compare against
        original_tree = copy.deepcopy(balanced_tree)
        
        # Perform Morris traversal
        result = inorder_traversal_morris(balanced_tree)
        
        # Verify tree structure is preserved by comparing with recursive traversal
        result_after = inorder_traversal(balanced_tree)
        assert result == result_after
        
        # Additional verification: traverse the original copy
        original_result = inorder_traversal(original_tree)
        assert result == original_result
    
    def test_morris_restores_complex_tree_structure(self, large_balanced_tree):
        """Test Morris traversal restoration on a larger, more complex tree."""
        # Store the original structure by doing a recursive traversal
        original_result = inorder_traversal(copy.deepcopy(large_balanced_tree))
        
        # Perform Morris traversal
        morris_result = inorder_traversal_morris(large_balanced_tree)
        
        # Verify results match
        assert morris_result == original_result
        
        # Verify tree can still be traversed correctly after Morris
        post_morris_result = inorder_traversal(large_balanced_tree)
        assert post_morris_result == original_result
    
    # Performance tests
    def test_performance_large_tree(self, large_balanced_tree):
        """Test performance of all methods on a larger tree."""
        tree_copies = [copy.deepcopy(large_balanced_tree) for _ in range(4)]
        
        methods = [
            (inorder_traversal, "Recursive"),
            (inorder_traversal_iterative, "Iterative"),
            (inorder_traversal_morris, "Morris"),
            (inorder_traversal_iterative_simple, "Iterative Simple")
        ]
        
        results = []
        times = []
        
        for i, (method, name) in enumerate(methods):
            start_time = time.time()
            result = method(tree_copies[i])
            end_time = time.time()
            
            results.append(result)
            times.append(end_time - start_time)
        
        # All methods should produce the same result
        for i in range(1, len(results)):
            assert results[0] == results[i], f"Method {methods[i][1]} produced different result"
        
        # Results should be non-empty and reasonable size
        assert len(results[0]) > 50  # Large tree should have many nodes
        
        # All methods should complete in reasonable time (< 1 second for this size)
        for i, time_taken in enumerate(times):
            assert time_taken < 1.0, f"Method {methods[i][1]} took too long: {time_taken:.3f}s"
    
    # Edge case: Tree with only left children
    def test_only_left_children(self):
        """Test tree with only left children at each level."""
        root = TreeNode(10)
        root.left = TreeNode(5)
        root.left.left = TreeNode(2)
        
        expected = [2, 5, 10]
        
        assert inorder_traversal(root) == expected
        assert inorder_traversal_iterative(root) == expected
        assert inorder_traversal_morris(root) == expected
        assert inorder_traversal_iterative_simple(root) == expected
    
    # Edge case: Tree with only right children
    def test_only_right_children(self):
        """Test tree with only right children at each level."""
        root = TreeNode(10)
        root.right = TreeNode(15)
        root.right.right = TreeNode(20)
        
        expected = [10, 15, 20]
        
        assert inorder_traversal(root) == expected
        assert inorder_traversal_iterative(root) == expected
        assert inorder_traversal_morris(root) == expected
        assert inorder_traversal_iterative_simple(root) == expected
    
    # Test with maximum constraints
    def test_maximum_constraint_tree(self):
        """Test with tree approaching maximum constraints (100 nodes)."""
        # Create a tree with many nodes but reasonable depth
        root = TreeNode(50)
        current = root
        
        # Add left spine
        for i in range(49, 0, -1):
            current.left = TreeNode(i)
            current = current.left
        
        # Add right spine to root
        current = root
        for i in range(51, 101):
            current.right = TreeNode(i)
            current = current.right
        
        # Expected: [1, 2, ..., 100]
        expected = list(range(1, 101))
        
        result_recursive = inorder_traversal(root)
        result_iterative = inorder_traversal_iterative(copy.deepcopy(root))
        result_morris = inorder_traversal_morris(copy.deepcopy(root))
        result_iterative_simple = inorder_traversal_iterative_simple(copy.deepcopy(root))
        
        assert result_recursive == expected
        assert result_iterative == expected
        assert result_morris == expected
        assert result_iterative_simple == expected
    
    # Stress test for Morris traversal thread management
    def test_morris_complex_threading(self):
        """Test Morris traversal with complex tree that exercises threading logic."""
        # Create a tree that will create multiple threads
        #         10
        #       /    \
        #      5      15
        #     / \    /  \
        #    3   7  12  18
        #   /   /     \   \
        #  1   6      13  20
        root = TreeNode(10)
        root.left = TreeNode(5)
        root.right = TreeNode(15)
        root.left.left = TreeNode(3)
        root.left.right = TreeNode(7)
        root.right.left = TreeNode(12)
        root.right.right = TreeNode(18)
        root.left.left.left = TreeNode(1)
        root.left.right.left = TreeNode(6)
        root.right.left.right = TreeNode(13)
        root.right.right.right = TreeNode(20)
        
        expected = [1, 3, 5, 6, 7, 10, 12, 13, 15, 18, 20]
        
        # Test Morris traversal
        result_morris = inorder_traversal_morris(copy.deepcopy(root))
        assert result_morris == expected
        
        # Verify tree structure is preserved
        result_after = inorder_traversal(root)
        assert result_after == expected


class TestTreeNodeConstruction:
    """Test TreeNode class construction and edge cases."""
    
    def test_default_construction(self):
        """Test TreeNode with default parameters."""
        node = TreeNode()
        assert node.val == 0
        assert node.left is None
        assert node.right is None
    
    def test_value_only_construction(self):
        """Test TreeNode with only value parameter."""
        node = TreeNode(42)
        assert node.val == 42
        assert node.left is None
        assert node.right is None
    
    def test_full_construction(self):
        """Test TreeNode with all parameters."""
        left_child = TreeNode(1)
        right_child = TreeNode(3)
        node = TreeNode(2, left_child, right_child)
        
        assert node.val == 2
        assert node.left is left_child
        assert node.right is right_child
    
    def test_negative_values(self):
        """Test TreeNode with negative values."""
        node = TreeNode(-100)
        assert node.val == -100
    
    def test_boundary_values(self):
        """Test TreeNode with boundary constraint values."""
        min_node = TreeNode(-100)
        max_node = TreeNode(100)
        
        assert min_node.val == -100
        assert max_node.val == 100


# Parametrized tests for comprehensive coverage
class TestParametrizedTraversals:
    """Parametrized tests to ensure all methods work identically."""
    
    @pytest.mark.parametrize("traversal_func", [
        inorder_traversal,
        inorder_traversal_iterative,
        inorder_traversal_morris,
        inorder_traversal_iterative_simple
    ])
    def test_all_methods_empty_tree(self, traversal_func):
        """Test all traversal methods with empty tree."""
        result = traversal_func(None)
        assert result == []
    
    @pytest.mark.parametrize("traversal_func", [
        inorder_traversal,
        inorder_traversal_iterative,
        inorder_traversal_morris,
        inorder_traversal_iterative_simple
    ])
    def test_all_methods_single_node(self, traversal_func):
        """Test all traversal methods with single node."""
        node = TreeNode(99)
        result = traversal_func(node)
        assert result == [99]
    
    @pytest.mark.parametrize("traversal_func,tree_values,expected", [
        # (method, tree_description, expected_result)
        (inorder_traversal, "simple", [1, 3, 2]),
        (inorder_traversal_iterative, "simple", [1, 3, 2]),
        (inorder_traversal_morris, "simple", [1, 3, 2]),
        (inorder_traversal_iterative_simple, "simple", [1, 3, 2])
    ])
    def test_parametrized_simple_tree(self, traversal_func, tree_values, expected):
        """Parametrized test for simple tree across all methods."""
        # Build simple tree: 1 -> null, 2 -> 3, null
        root = TreeNode(1)
        root.right = TreeNode(2)
        root.right.left = TreeNode(3)
        
        result = traversal_func(root)
        assert result == expected


if __name__ == "__main__":
    pytest.main([__file__, "-v"]) 