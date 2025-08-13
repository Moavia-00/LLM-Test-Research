import pytest
import time
from typing import Optional, List
from leetcode_problems.symmetric_tree import TreeNode, is_symmetric, is_symmetric_iterative


class TestSymmetricTree:
    """Comprehensive test suite for LeetCode Problem 101: Symmetric Tree"""
    
    def create_tree_from_list(self, values: List[Optional[int]]) -> Optional[TreeNode]:
        """Helper method to create a binary tree from list representation"""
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
    
    def tree_to_list(self, root: Optional[TreeNode]) -> List[Optional[int]]:
        """Helper method to convert tree to list for debugging"""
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
    
    def run_both_algorithms(self, tree: Optional[TreeNode]) -> tuple:
        """Helper to run both recursive and iterative algorithms"""
        recursive_result = is_symmetric(tree)
        iterative_result = is_symmetric_iterative(tree)
        return recursive_result, iterative_result
    
    def assert_both_algorithms_agree(self, tree: Optional[TreeNode], expected: bool):
        """Helper to assert both algorithms return the same expected result"""
        recursive_result, iterative_result = self.run_both_algorithms(tree)
        assert recursive_result == expected, f"Recursive algorithm failed: expected {expected}, got {recursive_result}"
        assert iterative_result == expected, f"Iterative algorithm failed: expected {expected}, got {iterative_result}"
        assert recursive_result == iterative_result, "Recursive and iterative algorithms should agree"
    
    # Basic functionality tests
    def test_symmetric_tree_basic(self):
        """Test basic symmetric tree example from problem description"""
        # Tree: [1,2,2,3,4,4,3]
        tree = self.create_tree_from_list([1, 2, 2, 3, 4, 4, 3])
        self.assert_both_algorithms_agree(tree, True)
    
    def test_asymmetric_tree_basic(self):
        """Test basic asymmetric tree example from problem description"""
        # Tree: [1,2,2,null,3,null,3]
        tree = self.create_tree_from_list([1, 2, 2, None, 3, None, 3])
        self.assert_both_algorithms_agree(tree, False)
    
    def test_single_node_tree(self):
        """Test tree with only root node"""
        tree = self.create_tree_from_list([1])
        self.assert_both_algorithms_agree(tree, True)
    
    def test_two_node_symmetric(self):
        """Test symmetric tree with two nodes"""
        tree = self.create_tree_from_list([1, 2, 2])
        self.assert_both_algorithms_agree(tree, True)
    
    def test_two_node_asymmetric(self):
        """Test asymmetric tree with two nodes"""
        tree = self.create_tree_from_list([1, 2, 3])
        self.assert_both_algorithms_agree(tree, False)
    
    # Edge cases
    def test_empty_tree(self):
        """Test empty tree (None root)"""
        self.assert_both_algorithms_agree(None, True)
    
    def test_left_only_subtree(self):
        """Test tree with only left subtree"""
        tree = self.create_tree_from_list([1, 2, None])
        self.assert_both_algorithms_agree(tree, False)
    
    def test_right_only_subtree(self):
        """Test tree with only right subtree"""
        tree = self.create_tree_from_list([1, None, 2])
        self.assert_both_algorithms_agree(tree, False)
    
    def test_empty_children_symmetric(self):
        """Test tree where both children are None (symmetric)"""
        tree = self.create_tree_from_list([1, None, None])
        self.assert_both_algorithms_agree(tree, True)
    
    # Complex symmetric trees
    def test_deep_symmetric_tree(self):
        """Test deeper symmetric tree"""
        # Tree: [1,2,2,3,3,3,3,4,4,4,4,4,4,4,4]
        tree = self.create_tree_from_list([1, 2, 2, 3, 3, 3, 3, 4, 4, 4, 4, 4, 4, 4, 4])
        self.assert_both_algorithms_agree(tree, True)
    
    def test_complex_symmetric_with_nulls(self):
        """Test complex symmetric tree with null nodes"""
        # Tree: [1,2,2,3,None,None,3,4,None,None,4]
        tree = self.create_tree_from_list([1, 2, 2, 3, None, None, 3, 4, None, None, 4])
        self.assert_both_algorithms_agree(tree, True)
    
    def test_symmetric_with_mixed_nulls(self):
        """Test symmetric tree with mixed null patterns"""
        # Tree: [1,2,2,None,4,4,None]
        tree = self.create_tree_from_list([1, 2, 2, None, 4, 4, None])
        self.assert_both_algorithms_agree(tree, True)
    
    # Complex asymmetric trees
    def test_deep_asymmetric_tree(self):
        """Test deeper asymmetric tree"""
        # Tree: [1,2,2,3,3,3,3,4,4,4,4,4,4,5,4] - last node different
        tree = self.create_tree_from_list([1, 2, 2, 3, 3, 3, 3, 4, 4, 4, 4, 4, 4, 5, 4])
        self.assert_both_algorithms_agree(tree, False)
    
    def test_asymmetric_structure(self):
        """Test asymmetric tree structure"""
        # Tree: [1,2,2,3,4,4,None] - missing one leaf
        tree = self.create_tree_from_list([1, 2, 2, 3, 4, 4, None])
        self.assert_both_algorithms_agree(tree, False)
    
    def test_asymmetric_null_pattern(self):
        """Test asymmetric null patterns"""
        # Tree: [1,2,2,None,3,4,None]
        tree = self.create_tree_from_list([1, 2, 2, None, 3, 4, None])
        self.assert_both_algorithms_agree(tree, False)
    
    # Value-specific tests
    def test_negative_values_symmetric(self):
        """Test symmetric tree with negative values"""
        tree = self.create_tree_from_list([-1, -2, -2, -3, -4, -4, -3])
        self.assert_both_algorithms_agree(tree, True)
    
    def test_negative_values_asymmetric(self):
        """Test asymmetric tree with negative values"""
        tree = self.create_tree_from_list([-1, -2, -2, None, -3, None, -4])
        self.assert_both_algorithms_agree(tree, False)
    
    def test_zero_values_symmetric(self):
        """Test symmetric tree with zero values"""
        tree = self.create_tree_from_list([0, 0, 0, 0, 0, 0, 0])
        self.assert_both_algorithms_agree(tree, True)
    
    def test_mixed_positive_negative_symmetric(self):
        """Test symmetric tree with mixed positive/negative values"""
        tree = self.create_tree_from_list([0, -1, -1, 2, -2, -2, 2])
        self.assert_both_algorithms_agree(tree, True)
    
    def test_boundary_values(self):
        """Test with boundary values from constraints (-100 to 100)"""
        tree = self.create_tree_from_list([100, -100, -100, 50, -50, -50, 50])
        self.assert_both_algorithms_agree(tree, True)
        
        tree2 = self.create_tree_from_list([100, -100, -100, 50, -50, -50, 49])
        self.assert_both_algorithms_agree(tree2, False)
    
    # Duplicate values tests
    def test_all_same_values_symmetric(self):
        """Test symmetric tree where all nodes have the same value"""
        tree = self.create_tree_from_list([5, 5, 5, 5, 5, 5, 5])
        self.assert_both_algorithms_agree(tree, True)
    
    def test_all_same_values_asymmetric_structure(self):
        """Test asymmetric structure with all same values"""
        tree = self.create_tree_from_list([5, 5, 5, 5, 5, None, None])
        self.assert_both_algorithms_agree(tree, False)
    
    # Specific algorithm edge cases
    def test_recursive_depth_handling(self):
        """Test recursive algorithm with deeper trees"""
        # Create a symmetric tree of depth 6
        values = [1]
        for level in range(1, 6):
            level_size = 2 ** level
            values.extend([level] * level_size)
        
        tree = self.create_tree_from_list(values)
        self.assert_both_algorithms_agree(tree, True)
    
    def test_iterative_queue_handling(self):
        """Test iterative algorithm queue operations"""
        # Tree that tests queue ordering: [1,2,2,3,4,4,3,5,6,7,8,8,7,6,5]
        tree = self.create_tree_from_list([1, 2, 2, 3, 4, 4, 3, 5, 6, 7, 8, 8, 7, 6, 5])
        self.assert_both_algorithms_agree(tree, True)
    
    # Performance tests
    def test_large_symmetric_tree_performance(self):
        """Test performance with large symmetric tree"""
        # Create a complete binary tree of depth 10 (1023 nodes)
        depth = 10
        values = []
        for level in range(depth):
            level_size = 2 ** level
            if level % 2 == 0:
                values.extend([1] * level_size)
            else:
                values.extend([2] * level_size)
        
        tree = self.create_tree_from_list(values)
        
        # Test recursive performance
        start_time = time.time()
        recursive_result = is_symmetric(tree)
        recursive_time = time.time() - start_time
        
        # Test iterative performance
        start_time = time.time()
        iterative_result = is_symmetric_iterative(tree)
        iterative_time = time.time() - start_time
        
        assert recursive_result == iterative_result
        assert recursive_time < 1.0, "Recursive algorithm should handle large trees efficiently"
        assert iterative_time < 1.0, "Iterative algorithm should handle large trees efficiently"
    
    def test_maximum_size_tree_performance(self):
        """Test performance with maximum constraint size (1000 nodes)"""
        # Create a tree close to the maximum size constraint
        values = [1] + [2, 2] * 250  # Approximately 500 nodes
        tree = self.create_tree_from_list(values)
        
        start_time = time.time()
        result1 = is_symmetric(tree)
        time1 = time.time() - start_time
        
        start_time = time.time()
        result2 = is_symmetric_iterative(tree)
        time2 = time.time() - start_time
        
        assert result1 == result2
        assert time1 < 0.5, "Should handle maximum size efficiently"
        assert time2 < 0.5, "Should handle maximum size efficiently"
    
    # Memory efficiency tests
    def test_recursive_stack_depth(self):
        """Test recursive algorithm doesn't cause stack overflow"""
        # Create a deep but narrow tree (worst case for recursion)
        # This creates a skewed tree that's still symmetric
        tree = TreeNode(1)
        current_left = tree
        current_right = tree
        
        # Create a chain of depth 50 on both sides (symmetric)
        for i in range(50):
            current_left.left = TreeNode(i + 2)
            current_right.right = TreeNode(i + 2)
            current_left = current_left.left
            current_right = current_right.right
        
        # Should not cause stack overflow
        result = is_symmetric(tree)
        assert result == True
    
    def test_iterative_memory_usage(self):
        """Test iterative algorithm memory efficiency"""
        # Create a wide tree (many nodes at each level)
        tree = self.create_tree_from_list([1, 2, 2, 3, 3, 3, 3, 4, 4, 4, 4, 4, 4, 4, 4])
        
        # Should handle without excessive memory usage
        result = is_symmetric_iterative(tree)
        assert result == True
    
    # Algorithm consistency tests
    def test_algorithms_consistency_extensive(self):
        """Test that both algorithms always agree on various inputs"""
        test_cases = [
            # Symmetric cases
            [1],
            [1, 2, 2],
            [1, 2, 2, 3, 4, 4, 3],
            [1, 2, 2, None, 3, 3, None],
            [0, 1, 1, 2, 2, 2, 2],
            [-1, -2, -2, -3, -3, -3, -3],
            
            # Asymmetric cases
            [1, 2, 3],
            [1, 2, 2, None, 3, None, 3],
            [1, 2, 2, 3, 4, 4, None],
            [1, 2, 2, 3, None, 4, 3],
            [1, None, 2],
            [1, 2, None],
        ]
        
        for values in test_cases:
            tree = self.create_tree_from_list(values)
            recursive_result, iterative_result = self.run_both_algorithms(tree)
            assert recursive_result == iterative_result, \
                f"Algorithms disagree on {values}: recursive={recursive_result}, iterative={iterative_result}"
    
    # Return type validation
    def test_return_type_validation(self):
        """Test that functions return boolean values"""
        tree = self.create_tree_from_list([1, 2, 2])
        
        result1 = is_symmetric(tree)
        result2 = is_symmetric_iterative(tree)
        
        assert isinstance(result1, bool), "Recursive function should return boolean"
        assert isinstance(result2, bool), "Iterative function should return boolean"
    
    def test_none_input_handling(self):
        """Test explicit None input handling"""
        result1 = is_symmetric(None)
        result2 = is_symmetric_iterative(None)
        
        assert result1 == True, "Empty tree should be considered symmetric"
        assert result2 == True, "Empty tree should be considered symmetric"
        assert isinstance(result1, bool)
        assert isinstance(result2, bool)
    
    # Edge cases for tree structure
    def test_malformed_tree_handling(self):
        """Test with manually created edge case trees"""
        # Tree with only left child
        root = TreeNode(1)
        root.left = TreeNode(2)
        self.assert_both_algorithms_agree(root, False)
        
        # Tree with only right child
        root = TreeNode(1)
        root.right = TreeNode(2)
        self.assert_both_algorithms_agree(root, False)
        
        # Symmetric tree with different values
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        self.assert_both_algorithms_agree(root, False)
    
    # Regression tests
    def test_specific_failing_cases(self):
        """Test specific cases that might cause issues"""
        # Case where values are same but structure is different
        tree1 = self.create_tree_from_list([1, 2, 2, 3, None, None, 3])
        self.assert_both_algorithms_agree(tree1, True)
        
        tree2 = self.create_tree_from_list([1, 2, 2, 3, None, 4, 3])
        self.assert_both_algorithms_agree(tree2, False)
        
        # Case with alternating pattern
        tree3 = self.create_tree_from_list([1, 0, 0, 1, 1, 1, 1])
        self.assert_both_algorithms_agree(tree3, True)


class TestTreeNodeClass:
    """Test suite for the TreeNode class itself"""
    
    def test_treenode_creation(self):
        """Test TreeNode creation with default values"""
        node = TreeNode()
        assert node.val == 0
        assert node.left is None
        assert node.right is None
    
    def test_treenode_with_value(self):
        """Test TreeNode creation with specific value"""
        node = TreeNode(42)
        assert node.val == 42
        assert node.left is None
        assert node.right is None
    
    def test_treenode_with_children(self):
        """Test TreeNode creation with children"""
        left_child = TreeNode(1)
        right_child = TreeNode(2)
        root = TreeNode(0, left_child, right_child)
        
        assert root.val == 0
        assert root.left == left_child
        assert root.right == right_child
        assert root.left.val == 1
        assert root.right.val == 2
    
    def test_treenode_with_negative_values(self):
        """Test TreeNode with negative values"""
        node = TreeNode(-100)
        assert node.val == -100
        assert node.left is None
        assert node.right is None
    
    def test_treenode_modification(self):
        """Test TreeNode value and children modification"""
        node = TreeNode(1)
        node.val = 100
        node.left = TreeNode(50)
        node.right = TreeNode(150)
        
        assert node.val == 100
        assert node.left.val == 50
        assert node.right.val == 150


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
