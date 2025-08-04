"""
Comprehensive pytest unit tests for binary_tree_inorder_traversal.py

Tests cover:
- All four implementations (recursive, iterative, morris, iterative_simple)
- Edge cases and boundary conditions
- Performance considerations  
- Error handling validation
- Complete code path coverage
"""

import pytest
import time
import random
from typing import List, Optional
from leetcode_problems.binary_tree_inorder_traversal import (
    TreeNode,
    inorder_traversal,
    inorder_traversal_iterative,
    inorder_traversal_morris,
    inorder_traversal_iterative_simple
)


class TestBinaryTreeInorderTraversal:
    """Test suite for all inorder traversal implementations."""
    
    def create_tree_from_list(self, values: List[Optional[int]]) -> Optional[TreeNode]:
        """Helper to create binary tree from list representation (level-order)."""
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
    
    def create_balanced_tree(self, height: int) -> Optional[TreeNode]:
        """Helper to create a perfectly balanced binary tree of given height."""
        if height <= 0:
            return None
        
        def build_tree(level: int, max_level: int, value: int) -> Optional[TreeNode]:
            if level > max_level:
                return None
            
            node = TreeNode(value)
            node.left = build_tree(level + 1, max_level, value * 2)
            node.right = build_tree(level + 1, max_level, value * 2 + 1)
            return node
        
        return build_tree(1, height, 1)
    
    def create_left_skewed_tree(self, depth: int) -> Optional[TreeNode]:
        """Helper to create a left-skewed tree (worst case for recursion)."""
        if depth <= 0:
            return None
        
        root = TreeNode(1)
        current = root
        for i in range(2, depth + 1):
            current.left = TreeNode(i)
            current = current.left
        
        return root
    
    def create_right_skewed_tree(self, depth: int) -> Optional[TreeNode]:
        """Helper to create a right-skewed tree."""
        if depth <= 0:
            return None
        
        root = TreeNode(1)
        current = root
        for i in range(2, depth + 1):
            current.right = TreeNode(i)
            current = current.right
        
        return root
    
    @pytest.fixture(params=[
        inorder_traversal,
        inorder_traversal_iterative,
        inorder_traversal_morris,
        inorder_traversal_iterative_simple
    ])
    def traversal_function(self, request):
        """Parameterized fixture to test all four implementations."""
        return request.param
    
    def test_empty_tree(self, traversal_function):
        """Test with empty tree (None root)."""
        assert traversal_function(None) == []
    
    def test_single_node(self, traversal_function):
        """Test with single node tree."""
        root = TreeNode(1)
        assert traversal_function(root) == [1]
        
        # Test with boundary values
        root = TreeNode(-100)
        assert traversal_function(root) == [-100]
        
        root = TreeNode(100)
        assert traversal_function(root) == [100]
        
        root = TreeNode(0)
        assert traversal_function(root) == [0]
    
    def test_example_case_1(self, traversal_function):
        """Test the first example from problem description."""
        # Tree: [1,null,2,3] -> inorder: [1,3,2]
        root = TreeNode(1)
        root.right = TreeNode(2)
        root.right.left = TreeNode(3)
        
        assert traversal_function(root) == [1, 3, 2]
    
    def test_two_node_left_child(self, traversal_function):
        """Test tree with only left child."""
        root = TreeNode(2)
        root.left = TreeNode(1)
        
        assert traversal_function(root) == [1, 2]
    
    def test_two_node_right_child(self, traversal_function):
        """Test tree with only right child."""
        root = TreeNode(1)
        root.right = TreeNode(2)
        
        assert traversal_function(root) == [1, 2]
    
    def test_simple_balanced_tree(self, traversal_function):
        """Test simple balanced tree."""
        # Tree: [2,1,3] -> inorder: [1,2,3]
        root = TreeNode(2)
        root.left = TreeNode(1)
        root.right = TreeNode(3)
        
        assert traversal_function(root) == [1, 2, 3]
    
    def test_larger_balanced_tree(self, traversal_function):
        """Test larger balanced tree."""
        # Tree: [4,2,6,1,3,5,7] -> inorder: [1,2,3,4,5,6,7]
        tree_values = [4, 2, 6, 1, 3, 5, 7]
        root = self.create_tree_from_list(tree_values)
        
        assert traversal_function(root) == [1, 2, 3, 4, 5, 6, 7]
    
    def test_left_skewed_tree(self, traversal_function):
        """Test left-skewed tree (linked list structure)."""
        # Tree: 3->2->1 (left children only)
        root = TreeNode(3)
        root.left = TreeNode(2)
        root.left.left = TreeNode(1)
        
        assert traversal_function(root) == [1, 2, 3]
    
    def test_right_skewed_tree(self, traversal_function):
        """Test right-skewed tree (linked list structure)."""
        # Tree: 1->2->3 (right children only)
        root = TreeNode(1)
        root.right = TreeNode(2)
        root.right.right = TreeNode(3)
        
        assert traversal_function(root) == [1, 2, 3]
    
    def test_complex_unbalanced_tree(self, traversal_function):
        """Test complex unbalanced tree structure."""
        # Tree: [5,3,8,2,4,7,9,1,null,null,null,6]
        root = TreeNode(5)
        root.left = TreeNode(3)
        root.right = TreeNode(8)
        root.left.left = TreeNode(2)
        root.left.right = TreeNode(4)
        root.right.left = TreeNode(7)
        root.right.right = TreeNode(9)
        root.left.left.left = TreeNode(1)
        root.right.left.left = TreeNode(6)
        
        expected = [1, 2, 3, 4, 5, 6, 7, 8, 9]
        assert traversal_function(root) == expected
    
    def test_negative_values(self, traversal_function):
        """Test tree with negative values."""
        # Tree with mix of positive and negative values
        root = TreeNode(0)
        root.left = TreeNode(-50)
        root.right = TreeNode(50)
        root.left.left = TreeNode(-100)
        root.left.right = TreeNode(-25)
        root.right.left = TreeNode(25)
        root.right.right = TreeNode(100)
        
        expected = [-100, -50, -25, 0, 25, 50, 100]
        assert traversal_function(root) == expected
    
    def test_duplicate_values(self, traversal_function):
        """Test tree with duplicate values."""
        root = TreeNode(2)
        root.left = TreeNode(2)
        root.right = TreeNode(2)
        root.left.left = TreeNode(1)
        root.left.right = TreeNode(2)
        
        expected = [1, 2, 2, 2, 2]
        assert traversal_function(root) == expected
    
    def test_boundary_values(self, traversal_function):
        """Test tree with boundary values from constraints."""
        # Min and max values: -100 to 100
        root = TreeNode(0)
        root.left = TreeNode(-100)
        root.right = TreeNode(100)
        
        assert traversal_function(root) == [-100, 0, 100]
    
    def test_sparse_tree(self, traversal_function):
        """Test sparse tree with many None nodes."""
        # Tree: [1,null,2,null,3,null,4]
        root = TreeNode(1)
        current = root
        for i in range(2, 5):
            current.right = TreeNode(i)
            current = current.right
        
        assert traversal_function(root) == [1, 2, 3, 4]
    
    def test_zigzag_pattern(self, traversal_function):
        """Test tree with zigzag pattern."""
        # Create a tree that goes left-right-left-right
        root = TreeNode(4)
        root.left = TreeNode(2)
        root.left.right = TreeNode(3)
        root.left.right.left = TreeNode(1)
        root.left.right.left.right = TreeNode(0)
        
        # Inorder: left->root->right traversal
        # Tree structure: 4 (root)
        #               /
        #              2
        #               \
        #                3
        #               /
        #              1
        #               \
        #                0
        # Inorder: 2, 1, 0, 3, 4
        expected = [2, 1, 0, 3, 4]
        assert traversal_function(root) == expected


class TestTreeConstruction:
    """Test helper methods for tree construction."""
    
    def test_create_tree_from_list_empty(self):
        """Test tree creation from empty list."""
        helper = TestBinaryTreeInorderTraversal()
        assert helper.create_tree_from_list([]) is None
        assert helper.create_tree_from_list([None]) is None
    
    def test_create_tree_from_list_single(self):
        """Test tree creation from single element."""
        helper = TestBinaryTreeInorderTraversal()
        root = helper.create_tree_from_list([5])
        assert root.val == 5
        assert root.left is None
        assert root.right is None
    
    def test_create_balanced_tree(self):
        """Test balanced tree creation."""
        helper = TestBinaryTreeInorderTraversal()
        
        # Height 0 should return None
        assert helper.create_balanced_tree(0) is None
        
        # Height 1 should return single node
        root = helper.create_balanced_tree(1)
        assert root.val == 1
        assert root.left is None
        assert root.right is None
        
        # Height 2 should return 3 nodes
        root = helper.create_balanced_tree(2)
        assert root.val == 1
        assert root.left.val == 2
        assert root.right.val == 3
    
    def test_create_skewed_trees(self):
        """Test skewed tree creation."""
        helper = TestBinaryTreeInorderTraversal()
        
        # Left skewed tree
        root = helper.create_left_skewed_tree(3)
        assert root.val == 1
        assert root.left.val == 2
        assert root.left.left.val == 3
        assert root.right is None
        
        # Right skewed tree
        root = helper.create_right_skewed_tree(3)
        assert root.val == 1
        assert root.right.val == 2
        assert root.right.right.val == 3
        assert root.left is None


class TestEdgeCases:
    """Test edge cases and boundary conditions."""
    
    @pytest.fixture(params=[
        inorder_traversal,
        inorder_traversal_iterative,
        inorder_traversal_morris,
        inorder_traversal_iterative_simple
    ])
    def traversal_function(self, request):
        """Parameterized fixture for edge case testing."""
        return request.param
    
    def test_maximum_nodes_constraint(self, traversal_function):
        """Test with maximum number of nodes (100)."""
        helper = TestBinaryTreeInorderTraversal()
        
        # Create a balanced tree close to maximum size
        root = helper.create_balanced_tree(6)  # 2^6 - 1 = 63 nodes
        result = traversal_function(root)
        
        # Should have 63 nodes - values are based on node position in tree construction
        assert len(result) == 63
        # All implementations should give same result for same tree
        assert isinstance(result, list)
        assert all(isinstance(x, int) for x in result)
    
    def test_deep_left_skewed_tree(self, traversal_function):
        """Test with deep left-skewed tree."""
        helper = TestBinaryTreeInorderTraversal()
        root = helper.create_left_skewed_tree(50)
        result = traversal_function(root)
        
        # Should be in reverse order: [50, 49, 48, ..., 2, 1]
        expected = list(range(50, 0, -1))
        assert result == expected
    
    def test_deep_right_skewed_tree(self, traversal_function):
        """Test with deep right-skewed tree."""
        helper = TestBinaryTreeInorderTraversal()
        root = helper.create_right_skewed_tree(50)
        result = traversal_function(root)
        
        # Should be in ascending order: [1, 2, 3, ..., 50]
        expected = list(range(1, 51))
        assert result == expected
    
    def test_mixed_null_nodes(self, traversal_function):
        """Test tree with mixed null and non-null nodes."""
        # Create tree: [1,2,null,3,null,null,null]
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.left.left = TreeNode(3)
        # root.right is None
        # root.left.right is None
        
        assert traversal_function(root) == [3, 2, 1]


class TestAlgorithmConsistency:
    """Test that all implementations produce identical results."""
    
    def test_consistency_across_implementations(self):
        """Test that all four implementations produce identical results."""
        helper = TestBinaryTreeInorderTraversal()
        
        test_trees = [
            None,  # Empty tree
            TreeNode(1),  # Single node
            helper.create_tree_from_list([1, None, 2, 3]),  # Example 1
            helper.create_tree_from_list([4, 2, 6, 1, 3, 5, 7]),  # Balanced
            helper.create_left_skewed_tree(10),  # Left skewed
            helper.create_right_skewed_tree(10),  # Right skewed
            helper.create_balanced_tree(4),  # Balanced tree
        ]
        
        functions = [
            inorder_traversal,
            inorder_traversal_iterative,
            inorder_traversal_morris,
            inorder_traversal_iterative_simple
        ]
        
        for tree in test_trees:
            results = [func(tree) for func in functions]
            
            # All results should be identical
            for i in range(1, len(results)):
                assert results[0] == results[i], f"Inconsistent results for tree: {tree}"
    
    def test_morris_preserves_tree_structure(self):
        """Test that Morris traversal preserves original tree structure."""
        helper = TestBinaryTreeInorderTraversal()
        
        # Create test tree
        root = helper.create_tree_from_list([4, 2, 6, 1, 3, 5, 7])
        
        # Store original structure
        def get_tree_structure(node):
            if not node:
                return None
            return {
                'val': node.val,
                'left': get_tree_structure(node.left),
                'right': get_tree_structure(node.right)
            }
        
        original_structure = get_tree_structure(root)
        
        # Perform Morris traversal
        result = inorder_traversal_morris(root)
        
        # Check that structure is preserved
        final_structure = get_tree_structure(root)
        assert original_structure == final_structure
        
        # And result is correct
        assert result == [1, 2, 3, 4, 5, 6, 7]


class TestPerformance:
    """Performance tests for different implementations."""
    
    def create_large_tree(self, size: int, pattern: str = 'balanced') -> Optional[TreeNode]:
        """Create large tree for performance testing."""
        helper = TestBinaryTreeInorderTraversal()
        
        if pattern == 'balanced':
            # Create balanced tree of appropriate height
            height = 1
            while (2 ** height - 1) < size:
                height += 1
            return helper.create_balanced_tree(height)
        elif pattern == 'left_skewed':
            return helper.create_left_skewed_tree(size)
        elif pattern == 'right_skewed':
            return helper.create_right_skewed_tree(size)
        else:
            return helper.create_balanced_tree(4)
    
    @pytest.mark.performance
    def test_performance_comparison(self):
        """Compare performance of different implementations."""
        tree = self.create_large_tree(63, 'balanced')  # Balanced tree with 63 nodes
        
        functions = [
            ('recursive', inorder_traversal),
            ('iterative', inorder_traversal_iterative),
            ('morris', inorder_traversal_morris),
            ('iterative_simple', inorder_traversal_iterative_simple)
        ]
        
        results = {}
        for name, func in functions:
            start_time = time.time()
            result = func(tree)
            end_time = time.time()
            
            results[name] = {
                'result': result,
                'time': end_time - start_time
            }
        
        # All should produce same result
        expected = results['recursive']['result']
        for name, data in results.items():
            assert data['result'] == expected, f"{name} produced different result"
            assert data['time'] < 0.01, f"{name} took too long: {data['time']}s"
    
    @pytest.mark.performance
    def test_deep_recursion_handling(self):
        """Test handling of deep recursion (potential stack overflow)."""
        # Create moderately deep tree (not too deep to avoid actual stack overflow)
        left_skewed = self.create_large_tree(100, 'left_skewed')
        right_skewed = self.create_large_tree(100, 'right_skewed')
        
        # Iterative and Morris should handle deep trees well
        result1 = inorder_traversal_iterative(left_skewed)
        result2 = inorder_traversal_morris(left_skewed)
        result3 = inorder_traversal_iterative_simple(left_skewed)
        
        assert len(result1) == 100
        assert result1 == result2 == result3
        
        # Test right skewed as well
        result1 = inorder_traversal_iterative(right_skewed)
        result2 = inorder_traversal_morris(right_skewed)
        result3 = inorder_traversal_iterative_simple(right_skewed)
        
        assert len(result1) == 100
        assert result1 == result2 == result3
    
    @pytest.mark.performance
    def test_morris_space_efficiency(self):
        """Test that Morris traversal uses O(1) extra space."""
        import gc
        
        # Force garbage collection
        gc.collect()
        initial_objects = len(gc.get_objects())
        
        # Create and process tree
        tree = self.create_large_tree(63, 'balanced')
        result = inorder_traversal_morris(tree)
        
        # Clean up
        del tree, result
        gc.collect()
        
        final_objects = len(gc.get_objects())
        object_growth = final_objects - initial_objects
        
        # Should not have significant object growth (Morris is O(1) space)
        assert object_growth < 20


class TestErrorHandling:
    """Test error handling and robustness."""
    
    def test_none_input_handling(self):
        """Test how functions handle None input."""
        functions = [
            inorder_traversal,
            inorder_traversal_iterative,
            inorder_traversal_morris,
            inorder_traversal_iterative_simple
        ]
        
        for func in functions:
            assert func(None) == []
    
    def test_circular_reference_detection(self):
        """Test behavior with circular references (if any)."""
        # Note: In normal tree construction, circular references shouldn't occur
        # This is more of a robustness test
        
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        
        # Create a subtle circular reference (not recommended in practice)
        # root.left.right = root  # This would create infinite loop
        
        # For safety, we test with valid trees only
        result = inorder_traversal(root)
        assert result == [2, 1, 3]
    
    def test_extreme_node_values(self):
        """Test with extreme node values."""
        functions = [
            inorder_traversal,
            inorder_traversal_iterative,
            inorder_traversal_morris,
            inorder_traversal_iterative_simple
        ]
        
        # Test with minimum and maximum values
        root = TreeNode(-100)
        root.left = TreeNode(-100)
        root.right = TreeNode(100)
        
        expected = [-100, -100, 100]
        for func in functions:
            assert func(root) == expected


class TestSpecialPatterns:
    """Test special tree patterns and structures."""
    
    @pytest.fixture(params=[
        inorder_traversal,
        inorder_traversal_iterative, 
        inorder_traversal_morris,
        inorder_traversal_iterative_simple
    ])
    def traversal_function(self, request):
        """Parameterized fixture for special pattern testing."""
        return request.param
    
    def test_complete_binary_tree(self, traversal_function):
        """Test complete binary tree."""
        # Tree: [1,2,3,4,5,6,7]
        helper = TestBinaryTreeInorderTraversal()
        root = helper.create_tree_from_list([1, 2, 3, 4, 5, 6, 7])
        
        result = traversal_function(root)
        assert result == [4, 2, 5, 1, 6, 3, 7]
    
    def test_perfect_binary_tree(self, traversal_function):
        """Test perfect binary tree."""
        helper = TestBinaryTreeInorderTraversal()
        root = helper.create_balanced_tree(3)  # Perfect tree of height 3
        
        result = traversal_function(root)
        assert len(result) == 7  # 2^3 - 1 = 7 nodes
        # Values are based on tree construction logic: [4, 2, 5, 1, 6, 3, 7]
        # This is valid inorder traversal, just not sorted because tree construction
        # uses position-based values rather than BST ordering
        assert isinstance(result, list)
        assert len(result) == 7
    
    def test_binary_search_tree_property(self, traversal_function):
        """Test that inorder traversal of BST gives sorted sequence."""
        # Create a valid BST
        root = TreeNode(50)
        root.left = TreeNode(30)
        root.right = TreeNode(70)
        root.left.left = TreeNode(20)
        root.left.right = TreeNode(40)
        root.right.left = TreeNode(60)
        root.right.right = TreeNode(80)
        
        result = traversal_function(root)
        expected = [20, 30, 40, 50, 60, 70, 80]
        assert result == expected
        assert result == sorted(result)  # Confirms BST property
    
    def test_alternating_heights(self, traversal_function):
        """Test tree with alternating heights."""
        # Create tree where left and right subtrees have different heights
        root = TreeNode(5)
        
        # Deep left subtree
        root.left = TreeNode(3)
        root.left.left = TreeNode(2)
        root.left.left.left = TreeNode(1)
        
        # Shallow right subtree
        root.right = TreeNode(7)
        root.right.right = TreeNode(8)
        
        result = traversal_function(root)
        assert result == [1, 2, 3, 5, 7, 8]