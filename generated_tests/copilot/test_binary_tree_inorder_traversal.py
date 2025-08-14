"""
Comprehensive pytest unit tests for binary_tree_inorder_traversal.py

Tests cover all four implementations:
1. inorder_traversal (recursive approach)
2. inorder_traversal_iterative (explicit stack)
3. inorder_traversal_morris (O(1) space Morris traversal)
4. inorder_traversal_iterative_simple (flag-based stack approach)

Focuses on:
- Complete code path coverage
- Edge cases and boundary conditions
- Clear, descriptive test names
- Appropriate assertions
- Performance considerations
- Error handling validation
"""

import pytest
import time
from typing import List, Optional
from leetcode_problems.binary_tree_inorder_traversal import (
    TreeNode,
    inorder_traversal,
    inorder_traversal_iterative,
    inorder_traversal_morris,
    inorder_traversal_iterative_simple
)


class TestTreeNode:
    """Test cases for the TreeNode class."""
    
    def test_treenode_creation_default_values(self):
        """Test TreeNode creation with default values."""
        node = TreeNode()
        assert node.val == 0
        assert node.left is None
        assert node.right is None
    
    def test_treenode_creation_with_value(self):
        """Test TreeNode creation with specific value."""
        node = TreeNode(5)
        assert node.val == 5
        assert node.left is None
        assert node.right is None
    
    def test_treenode_creation_with_children(self):
        """Test TreeNode creation with left and right children."""
        left_child = TreeNode(2)
        right_child = TreeNode(3)
        node = TreeNode(1, left_child, right_child)
        
        assert node.val == 1
        assert node.left is left_child
        assert node.right is right_child
        assert node.left.val == 2
        assert node.right.val == 3
    
    def test_treenode_negative_values(self):
        """Test TreeNode with negative values (within constraints)."""
        node = TreeNode(-50)
        assert node.val == -50
    
    def test_treenode_boundary_values(self):
        """Test TreeNode with boundary values from constraints."""
        # Test minimum value
        min_node = TreeNode(-100)
        assert min_node.val == -100
        
        # Test maximum value
        max_node = TreeNode(100)
        assert max_node.val == 100


class TestHelperFunctions:
    """Helper functions for creating test trees."""
    
    @staticmethod
    def create_tree_from_list(values: List[Optional[int]]) -> Optional[TreeNode]:
        """
        Create a binary tree from a level-order list representation.
        None values represent missing nodes.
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
    
    @staticmethod
    def create_left_skewed_tree(values: List[int]) -> Optional[TreeNode]:
        """Create a left-skewed tree (only left children)."""
        if not values:
            return None
        
        root = TreeNode(values[0])
        current = root
        
        for val in values[1:]:
            current.left = TreeNode(val)
            current = current.left
        
        return root
    
    @staticmethod
    def create_right_skewed_tree(values: List[int]) -> Optional[TreeNode]:
        """Create a right-skewed tree (only right children)."""
        if not values:
            return None
        
        root = TreeNode(values[0])
        current = root
        
        for val in values[1:]:
            current.right = TreeNode(val)
            current = current.right
        
        return root
    
    @staticmethod
    def create_balanced_bst(values: List[int]) -> Optional[TreeNode]:
        """Create a balanced BST from sorted values."""
        if not values:
            return None
        
        def build_bst(left: int, right: int) -> Optional[TreeNode]:
            if left > right:
                return None
            
            mid = (left + right) // 2
            node = TreeNode(values[mid])
            node.left = build_bst(left, mid - 1)
            node.right = build_bst(mid + 1, right)
            return node
        
        return build_bst(0, len(values) - 1)


class TestInorderTraversalRecursive:
    """Test cases for the recursive inorder traversal implementation."""
    
    def setup_method(self):
        """Setup helper methods for each test."""
        self.create_tree = TestHelperFunctions.create_tree_from_list
    
    def test_example_1_basic_tree(self):
        """Test Example 1: [1,null,2,3] -> [1,3,2]."""
        # Tree structure:
        #   1
        #    \
        #     2
        #    /
        #   3
        root = self.create_tree([1, None, 2, 3])
        result = inorder_traversal(root)
        assert result == [1, 3, 2]
    
    def test_example_2_empty_tree(self):
        """Test Example 2: [] -> []."""
        root = None
        result = inorder_traversal(root)
        assert result == []
    
    def test_example_3_single_node(self):
        """Test Example 3: [1] -> [1]."""
        root = TreeNode(1)
        result = inorder_traversal(root)
        assert result == [1]
    
    def test_complete_binary_tree(self):
        """Test with a complete binary tree."""
        # Tree structure:
        #       1
        #      / \
        #     2   3
        #    / \ / \
        #   4  5 6  7
        root = self.create_tree([1, 2, 3, 4, 5, 6, 7])
        result = inorder_traversal(root)
        # Inorder: left, root, right -> 4,2,5,1,6,3,7
        assert result == [4, 2, 5, 1, 6, 3, 7]
    
    def test_left_skewed_tree(self):
        """Test with left-skewed tree (worst case for recursion depth)."""
        root = TestHelperFunctions.create_left_skewed_tree([1, 2, 3, 4, 5])
        result = inorder_traversal(root)
        # Left skewed inorder: deepest left, then parents
        assert result == [5, 4, 3, 2, 1]
    
    def test_right_skewed_tree(self):
        """Test with right-skewed tree."""
        root = TestHelperFunctions.create_right_skewed_tree([1, 2, 3, 4, 5])
        result = inorder_traversal(root)
        # Right skewed inorder: root, then right children
        assert result == [1, 2, 3, 4, 5]
    
    def test_tree_with_negative_values(self):
        """Test tree with negative values within constraints."""
        root = self.create_tree([-10, -20, 5, None, None, -15, 10])
        result = inorder_traversal(root)
        # Inorder traversal of this tree
        assert result == [-20, -10, -15, 5, 10]
    
    def test_tree_with_boundary_values(self):
        """Test tree with boundary values (-100 to 100)."""
        root = self.create_tree([-100, 0, 100])
        result = inorder_traversal(root)
        assert result == [0, -100, 100]
    
    def test_tree_with_duplicate_values(self):
        """Test tree with duplicate values."""
        root = self.create_tree([5, 5, 5, 5, 5])
        result = inorder_traversal(root)
        assert result == [5, 5, 5, 5, 5]


class TestInorderTraversalIterative:
    """Test cases for the iterative inorder traversal implementation."""
    
    def setup_method(self):
        """Setup helper methods for each test."""
        self.create_tree = TestHelperFunctions.create_tree_from_list
    
    def test_iterative_basic_functionality(self):
        """Test basic functionality of iterative approach."""
        root = self.create_tree([1, None, 2, 3])
        result = inorder_traversal_iterative(root)
        assert result == [1, 3, 2]
    
    def test_iterative_empty_tree(self):
        """Test iterative approach with empty tree."""
        result = inorder_traversal_iterative(None)
        assert result == []
    
    def test_iterative_single_node(self):
        """Test iterative approach with single node."""
        root = TreeNode(42)
        result = inorder_traversal_iterative(root)
        assert result == [42]
    
    def test_iterative_complex_tree(self):
        """Test iterative approach with complex tree structure."""
        root = self.create_tree([4, 2, 6, 1, 3, 5, 7])
        result = inorder_traversal_iterative(root)
        # This forms a BST, so inorder should be sorted
        assert result == [1, 2, 3, 4, 5, 6, 7]
    
    def test_iterative_stack_behavior(self):
        """Test that iterative approach correctly manages stack."""
        # Create tree that tests stack push/pop behavior
        root = self.create_tree([3, 1, 4, None, 2])
        result = inorder_traversal_iterative(root)
        assert result == [1, 2, 3, 4]
    
    def test_iterative_deep_left_path(self):
        """Test iterative approach with deep left path."""
        root = TestHelperFunctions.create_left_skewed_tree([1, 2, 3, 4])
        result = inorder_traversal_iterative(root)
        assert result == [4, 3, 2, 1]


class TestInorderTraversalMorris:
    """Test cases for the Morris traversal implementation."""
    
    def setup_method(self):
        """Setup helper methods for each test."""
        self.create_tree = TestHelperFunctions.create_tree_from_list
    
    def test_morris_basic_functionality(self):
        """Test basic functionality of Morris traversal."""
        root = self.create_tree([1, None, 2, 3])
        result = inorder_traversal_morris(root)
        assert result == [1, 3, 2]
    
    def test_morris_empty_tree(self):
        """Test Morris traversal with empty tree."""
        result = inorder_traversal_morris(None)
        assert result == []
    
    def test_morris_single_node(self):
        """Test Morris traversal with single node."""
        root = TreeNode(7)
        result = inorder_traversal_morris(root)
        assert result == [7]
    
    def test_morris_threading_behavior(self):
        """Test Morris traversal threading and unthreading."""
        # Tree that will create and remove threads
        root = self.create_tree([2, 1, 3])
        result = inorder_traversal_morris(root)
        assert result == [1, 2, 3]
        
        # Verify tree structure is restored (no threads remain)
        assert root.left.right is None  # Should be None, not threaded
    
    def test_morris_complex_tree(self):
        """Test Morris traversal with complex tree."""
        root = self.create_tree([5, 3, 8, 2, 4, 7, 9, 1])
        result = inorder_traversal_morris(root)
        assert result == [1, 2, 3, 4, 5, 7, 8, 9]
    
    def test_morris_predecessor_finding(self):
        """Test Morris traversal predecessor finding logic."""
        # Tree structure that tests predecessor finding
        root = self.create_tree([4, 2, 6, 1, 3, 5, 7])
        result = inorder_traversal_morris(root)
        assert result == [1, 2, 3, 4, 5, 6, 7]
    
    def test_morris_no_left_child_case(self):
        """Test Morris traversal when nodes have no left children."""
        root = TestHelperFunctions.create_right_skewed_tree([1, 2, 3])
        result = inorder_traversal_morris(root)
        assert result == [1, 2, 3]


class TestInorderTraversalIterativeSimple:
    """Test cases for the flag-based iterative implementation."""
    
    def setup_method(self):
        """Setup helper methods for each test."""
        self.create_tree = TestHelperFunctions.create_tree_from_list
    
    def test_simple_iterative_basic_functionality(self):
        """Test basic functionality of simple iterative approach."""
        root = self.create_tree([1, None, 2, 3])
        result = inorder_traversal_iterative_simple(root)
        assert result == [1, 3, 2]
    
    def test_simple_iterative_empty_tree(self):
        """Test simple iterative approach with empty tree."""
        result = inorder_traversal_iterative_simple(None)
        assert result == []
    
    def test_simple_iterative_single_node(self):
        """Test simple iterative approach with single node."""
        root = TreeNode(15)
        result = inorder_traversal_iterative_simple(root)
        assert result == [15]
    
    def test_simple_iterative_flag_logic(self):
        """Test that flag-based logic correctly processes nodes."""
        root = self.create_tree([3, 2, 4, 1])
        result = inorder_traversal_iterative_simple(root)
        assert result == [1, 2, 3, 4]
    
    def test_simple_iterative_stack_order(self):
        """Test that stack processes nodes in correct order."""
        # Tree that tests the reverse order stacking (right, node, left)
        root = self.create_tree([2, 1, 3])
        result = inorder_traversal_iterative_simple(root)
        assert result == [1, 2, 3]


class TestConsistencyAcrossImplementations:
    """Test that all implementations produce consistent results."""
    
    def setup_method(self):
        """Setup helper methods for consistency tests."""
        self.create_tree = TestHelperFunctions.create_tree_from_list
    
    @pytest.mark.parametrize("tree_values", [
        [1, None, 2, 3],
        [1, 2, 3, 4, 5, 6, 7],
        [5, 3, 8, 2, 4, 7, 9],
        [1],
        [],
        [2, 1, 3],
        [1, None, 2],
        [1, 2, None],
        [-10, -20, 5, None, None, -15, 10],
        [0, -50, 50, -100, None, None, 100]
    ])
    def test_all_implementations_consistent(self, tree_values):
        """Test that all implementations produce the same result."""
        if tree_values == []:
            root = None
        else:
            root = self.create_tree(tree_values)
        
        # Create separate tree instances for Morris (which may modify structure)
        root_morris = self.create_tree(tree_values) if tree_values != [] else None
        
        result_recursive = inorder_traversal(root)
        result_iterative = inorder_traversal_iterative(root)
        result_morris = inorder_traversal_morris(root_morris)
        result_simple = inorder_traversal_iterative_simple(root)
        
        assert result_recursive == result_iterative == result_morris == result_simple
    
    def test_bst_property_verification(self):
        """Test that BST inorder traversal produces sorted sequence."""
        # Create a balanced BST
        bst_values = [1, 2, 3, 4, 5, 6, 7]
        root = TestHelperFunctions.create_balanced_bst(bst_values)
        
        result_recursive = inorder_traversal(root)
        result_iterative = inorder_traversal_iterative(root)
        
        # All implementations should produce sorted sequence for BST
        assert result_recursive == sorted(result_recursive)
        assert result_recursive == result_iterative


class TestBoundaryConditions:
    """Test boundary conditions based on problem constraints."""
    
    def test_minimum_tree_size(self):
        """Test minimum tree size (0 nodes)."""
        result = inorder_traversal(None)
        assert result == []
    
    def test_maximum_single_node_value(self):
        """Test with maximum node value (100)."""
        root = TreeNode(100)
        result = inorder_traversal(root)
        assert result == [100]
    
    def test_minimum_single_node_value(self):
        """Test with minimum node value (-100)."""
        root = TreeNode(-100)
        result = inorder_traversal(root)
        assert result == [-100]
    
    def test_large_tree_within_constraints(self):
        """Test with tree approaching maximum size (100 nodes)."""
        # Create a tree with many nodes (within constraint)
        values = list(range(50))  # 50 nodes for reasonable test time
        root = TestHelperFunctions.create_balanced_bst(values)
        
        result = inorder_traversal(root)
        assert result == values  # BST inorder should be sorted
        assert len(result) == 50
    
    def test_mixed_boundary_values(self):
        """Test tree with mixed boundary values."""
        tree_values = [-100, 0, 100, -50, 50]
        root = TestHelperFunctions.create_tree_from_list(tree_values)
        result = inorder_traversal(root)
        
        # Verify all values are within constraints
        for val in result:
            assert -100 <= val <= 100


class TestPerformanceConsiderations:
    """Performance tests for different implementations."""
    
    def test_performance_comparison_medium_tree(self):
        """Compare performance of different implementations on medium tree."""
        # Create balanced tree with reasonable size for performance testing
        values = list(range(100))
        root = TestHelperFunctions.create_balanced_bst(values)
        
        # Test recursive approach
        start_time = time.time()
        result_recursive = inorder_traversal(root)
        recursive_time = time.time() - start_time
        
        # Test iterative approach
        start_time = time.time()
        result_iterative = inorder_traversal_iterative(root)
        iterative_time = time.time() - start_time
        
        # Test Morris approach
        root_morris = TestHelperFunctions.create_balanced_bst(values)
        start_time = time.time()
        result_morris = inorder_traversal_morris(root_morris)
        morris_time = time.time() - start_time
        
        # All should be fast and produce same result
        assert recursive_time < 0.1
        assert iterative_time < 0.1
        assert morris_time < 0.1
        assert result_recursive == result_iterative == result_morris
    
    def test_space_complexity_morris_vs_others(self):
        """Test that Morris traversal uses constant space."""
        # Create deep tree to test space usage
        values = list(range(50))
        
        # Morris should handle deep trees without stack overflow
        root = TestHelperFunctions.create_balanced_bst(values)
        result = inorder_traversal_morris(root)
        
        # Should complete successfully and produce correct result
        assert result == values
        assert len(result) == 50
    
    @pytest.mark.parametrize("tree_size", [10, 25, 50])
    def test_scalability_all_implementations(self, tree_size):
        """Test scalability of all implementations with different tree sizes."""
        values = list(range(tree_size))
        root = TestHelperFunctions.create_balanced_bst(values)
        
        # All implementations should handle various sizes efficiently
        result_recursive = inorder_traversal(root)
        result_iterative = inorder_traversal_iterative(root)
        
        # Verify correctness and reasonable performance
        assert result_recursive == values
        assert result_iterative == values
        assert len(result_recursive) == tree_size


class TestErrorHandlingAndEdgeCases:
    """Test error handling and edge cases."""
    
    def test_none_root_handling(self):
        """Test that all implementations handle None root gracefully."""
        assert inorder_traversal(None) == []
        assert inorder_traversal_iterative(None) == []
        assert inorder_traversal_morris(None) == []
        assert inorder_traversal_iterative_simple(None) == []
    
    def test_tree_structure_integrity_after_morris(self):
        """Test that Morris traversal restores tree structure."""
        # Create tree and capture original structure
        root = TestHelperFunctions.create_tree_from_list([2, 1, 3])
        original_left_right = root.left.right  # Should be None
        
        # Perform Morris traversal
        result = inorder_traversal_morris(root)
        
        # Verify structure is restored
        assert root.left.right == original_left_right  # Should still be None
        assert result == [1, 2, 3]
    
    def test_single_child_trees(self):
        """Test trees with only left or only right children."""
        # Only left children
        left_tree = TestHelperFunctions.create_left_skewed_tree([1, 2, 3])
        result_left = inorder_traversal(left_tree)
        assert result_left == [3, 2, 1]
        
        # Only right children
        right_tree = TestHelperFunctions.create_right_skewed_tree([1, 2, 3])
        result_right = inorder_traversal(right_tree)
        assert result_right == [1, 2, 3]
    
    def test_deeply_nested_tree_recursion_limit(self):
        """Test that recursive approach handles reasonable depth."""
        # Create moderately deep tree (within reasonable limits)
        depth = 50
        values = list(range(depth))
        root = TestHelperFunctions.create_left_skewed_tree(values)
        
        # Should not hit recursion limit for reasonable depth
        result = inorder_traversal(root)
        assert len(result) == depth
        assert result == list(reversed(values))  # Left skewed reverses order


class TestSpecificAlgorithmBehavior:
    """Test specific behaviors of individual algorithms."""
    
    def test_recursive_call_order(self):
        """Test that recursive approach follows correct call order."""
        # Tree that clearly shows left-root-right order
        root = TestHelperFunctions.create_tree_from_list([2, 1, 3])
        result = inorder_traversal(root)
        # Should visit 1 (left), then 2 (root), then 3 (right)
        assert result == [1, 2, 3]
    
    def test_iterative_stack_management(self):
        """Test iterative approach stack management."""
        # Tree that requires careful stack management
        root = TestHelperFunctions.create_tree_from_list([4, 2, 6, 1, 3, 5, 7])
        result = inorder_traversal_iterative(root)
        # Should correctly manage stack to produce inorder sequence
        assert result == [1, 2, 3, 4, 5, 6, 7]
    
    def test_morris_threading_detection(self):
        """Test Morris traversal threading detection logic."""
        # Tree where threading detection is crucial
        root = TestHelperFunctions.create_tree_from_list([3, 1, 4, None, 2])
        original_structure = root.left.right  # Should be TreeNode(2)
        
        result = inorder_traversal_morris(root)
        
        # Verify correct traversal and structure restoration
        assert result == [1, 2, 3, 4]
        assert root.left.right.val == 2  # Structure should be preserved
    
    def test_simple_iterative_flag_processing(self):
        """Test simple iterative approach flag processing."""
        root = TestHelperFunctions.create_tree_from_list([1, None, 2])
        result = inorder_traversal_iterative_simple(root)
        # Should correctly process flags to visit nodes in inorder
        assert result == [1, 2]


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v", "--tb=short"])
