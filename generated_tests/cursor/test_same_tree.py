import pytest
import time
import sys
from typing import List, Optional
from leetcode_problems.same_tree import TreeNode, is_same_tree, is_same_tree_recursive


class TestHelpers:
    """Helper functions for creating and validating binary trees"""
    
    @staticmethod
    def create_tree_from_list(values: List[Optional[int]]) -> Optional[TreeNode]:
        """Create a binary tree from a level-order list representation"""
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
        """Convert tree to level-order list for comparison"""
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
    def create_balanced_tree(depth: int, start_val: int = 1) -> Optional[TreeNode]:
        """Create a balanced binary tree of given depth"""
        if depth <= 0:
            return None
        
        def build_tree(current_depth: int, val: int) -> Optional[TreeNode]:
            if current_depth > depth:
                return None
            
            node = TreeNode(val)
            node.left = build_tree(current_depth + 1, val * 2)
            node.right = build_tree(current_depth + 1, val * 2 + 1)
            return node
        
        return build_tree(1, start_val)
    
    @staticmethod
    def create_linear_tree(values: List[int], direction: str = "left") -> Optional[TreeNode]:
        """Create a linear tree (all nodes in one direction)"""
        if not values:
            return None
        
        root = TreeNode(values[0])
        current = root
        
        for val in values[1:]:
            node = TreeNode(val)
            if direction == "left":
                current.left = node
            else:  # right
                current.right = node
            current = node
        
        return root
    
    @staticmethod
    def count_nodes(root: Optional[TreeNode]) -> int:
        """Count total nodes in tree"""
        if not root:
            return 0
        return 1 + TestHelpers.count_nodes(root.left) + TestHelpers.count_nodes(root.right)
    
    @staticmethod
    def get_tree_height(root: Optional[TreeNode]) -> int:
        """Get height of the tree"""
        if not root:
            return 0
        return 1 + max(TestHelpers.get_tree_height(root.left), 
                      TestHelpers.get_tree_height(root.right))


class TestTreeNode:
    """Test the TreeNode class"""
    
    def test_tree_node_creation(self):
        """Test TreeNode creation with different parameters"""
        # Default values
        node = TreeNode()
        assert node.val == 0
        assert node.left is None
        assert node.right is None
        
        # With value
        node = TreeNode(42)
        assert node.val == 42
        assert node.left is None
        assert node.right is None
        
        # With all parameters
        left_child = TreeNode(1)
        right_child = TreeNode(2)
        node = TreeNode(42, left_child, right_child)
        assert node.val == 42
        assert node.left is left_child
        assert node.right is right_child
    
    def test_tree_node_boundary_values(self):
        """Test TreeNode with boundary constraint values"""
        # Maximum value
        node = TreeNode(10000)
        assert node.val == 10000
        
        # Minimum value
        node = TreeNode(-10000)
        assert node.val == -10000
        
        # Zero
        node = TreeNode(0)
        assert node.val == 0


class TestIsSameTreeIterative:
    """Test the iterative is_same_tree function"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.helpers = TestHelpers()
    
    def test_both_trees_empty(self):
        """Test when both trees are empty"""
        assert is_same_tree(None, None) == True
    
    def test_single_node_same_value(self):
        """Test single nodes with same value"""
        tree1 = TreeNode(1)
        tree2 = TreeNode(1)
        assert is_same_tree(tree1, tree2) == True
    
    def test_single_node_different_value(self):
        """Test single nodes with different values"""
        tree1 = TreeNode(1)
        tree2 = TreeNode(2)
        assert is_same_tree(tree1, tree2) == False
    
    def test_one_tree_empty_other_not(self):
        """Test when one tree is empty and other is not"""
        tree1 = None
        tree2 = TreeNode(1)
        assert is_same_tree(tree1, tree2) == False
        assert is_same_tree(tree2, tree1) == False
    
    def test_example_case_1(self):
        """Test example case 1: [1,2,3] vs [1,2,3]"""
        tree1 = self.helpers.create_tree_from_list([1, 2, 3])
        tree2 = self.helpers.create_tree_from_list([1, 2, 3])
        assert is_same_tree(tree1, tree2) == True
    
    def test_example_case_2(self):
        """Test example case 2: [1,2] vs [1,null,2]"""
        tree1 = self.helpers.create_tree_from_list([1, 2])
        tree2 = self.helpers.create_tree_from_list([1, None, 2])
        assert is_same_tree(tree1, tree2) == False
    
    def test_example_case_3(self):
        """Test example case 3: [1,2,1] vs [1,1,2]"""
        tree1 = self.helpers.create_tree_from_list([1, 2, 1])
        tree2 = self.helpers.create_tree_from_list([1, 1, 2])
        assert is_same_tree(tree1, tree2) == False
    
    def test_different_structures_same_values(self):
        """Test trees with same values but different structures"""
        # Tree 1: 1 -> 2 (left)
        tree1 = TreeNode(1)
        tree1.left = TreeNode(2)
        
        # Tree 2: 1 -> 2 (right)
        tree2 = TreeNode(1)
        tree2.right = TreeNode(2)
        
        assert is_same_tree(tree1, tree2) == False
    
    def test_complex_identical_trees(self):
        """Test complex identical trees"""
        values = [1, 2, 3, 4, 5, 6, 7]
        tree1 = self.helpers.create_tree_from_list(values)
        tree2 = self.helpers.create_tree_from_list(values)
        assert is_same_tree(tree1, tree2) == True
    
    def test_complex_different_trees(self):
        """Test complex different trees"""
        tree1 = self.helpers.create_tree_from_list([1, 2, 3, 4, 5, 6, 7])
        tree2 = self.helpers.create_tree_from_list([1, 2, 3, 4, 5, 6, 8])  # Last value different
        assert is_same_tree(tree1, tree2) == False
    
    def test_trees_different_heights(self):
        """Test trees with different heights"""
        tree1 = self.helpers.create_tree_from_list([1, 2, 3])
        tree2 = self.helpers.create_tree_from_list([1, 2, 3, 4])
        assert is_same_tree(tree1, tree2) == False
    
    def test_subtree_missing_in_one_tree(self):
        """Test when one tree has subtree missing"""
        tree1 = self.helpers.create_tree_from_list([1, 2, 3, 4, 5])
        tree2 = self.helpers.create_tree_from_list([1, 2, 3, None, 5])
        assert is_same_tree(tree1, tree2) == False
    
    def test_negative_values(self):
        """Test trees with negative values"""
        tree1 = self.helpers.create_tree_from_list([-1, -2, -3])
        tree2 = self.helpers.create_tree_from_list([-1, -2, -3])
        assert is_same_tree(tree1, tree2) == True
        
        tree3 = self.helpers.create_tree_from_list([-1, -2, -3])
        tree4 = self.helpers.create_tree_from_list([-1, -2, 3])  # Different sign
        assert is_same_tree(tree3, tree4) == False
    
    def test_zero_values(self):
        """Test trees with zero values"""
        tree1 = self.helpers.create_tree_from_list([0, 0, 0])
        tree2 = self.helpers.create_tree_from_list([0, 0, 0])
        assert is_same_tree(tree1, tree2) == True
    
    def test_boundary_constraint_values(self):
        """Test with boundary constraint values"""
        tree1 = self.helpers.create_tree_from_list([10000, -10000])
        tree2 = self.helpers.create_tree_from_list([10000, -10000])
        assert is_same_tree(tree1, tree2) == True
        
        tree3 = self.helpers.create_tree_from_list([10000, -10000])
        tree4 = self.helpers.create_tree_from_list([10000, -9999])
        assert is_same_tree(tree3, tree4) == False


class TestIsSameTreeRecursive:
    """Test the recursive is_same_tree_recursive function"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.helpers = TestHelpers()
    
    def test_both_trees_empty(self):
        """Test when both trees are empty"""
        assert is_same_tree_recursive(None, None) == True
    
    def test_single_node_same_value(self):
        """Test single nodes with same value"""
        tree1 = TreeNode(1)
        tree2 = TreeNode(1)
        assert is_same_tree_recursive(tree1, tree2) == True
    
    def test_single_node_different_value(self):
        """Test single nodes with different values"""
        tree1 = TreeNode(1)
        tree2 = TreeNode(2)
        assert is_same_tree_recursive(tree1, tree2) == False
    
    def test_one_tree_empty_other_not(self):
        """Test when one tree is empty and other is not"""
        tree1 = None
        tree2 = TreeNode(1)
        assert is_same_tree_recursive(tree1, tree2) == False
        assert is_same_tree_recursive(tree2, tree1) == False
    
    def test_example_cases_recursive(self):
        """Test all example cases with recursive function"""
        # Example 1
        tree1 = self.helpers.create_tree_from_list([1, 2, 3])
        tree2 = self.helpers.create_tree_from_list([1, 2, 3])
        assert is_same_tree_recursive(tree1, tree2) == True
        
        # Example 2
        tree3 = self.helpers.create_tree_from_list([1, 2])
        tree4 = self.helpers.create_tree_from_list([1, None, 2])
        assert is_same_tree_recursive(tree3, tree4) == False
        
        # Example 3
        tree5 = self.helpers.create_tree_from_list([1, 2, 1])
        tree6 = self.helpers.create_tree_from_list([1, 1, 2])
        assert is_same_tree_recursive(tree5, tree6) == False
    
    def test_recursive_depth_handling(self):
        """Test recursive function with deeper trees"""
        tree1 = self.helpers.create_balanced_tree(5)
        tree2 = self.helpers.create_balanced_tree(5)
        assert is_same_tree_recursive(tree1, tree2) == True
        
        tree3 = self.helpers.create_balanced_tree(5, start_val=2)  # Different values
        assert is_same_tree_recursive(tree1, tree3) == False


class TestBothImplementationsConsistency:
    """Test that both implementations produce identical results"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.helpers = TestHelpers()
    
    def test_implementations_consistency_basic_cases(self):
        """Test that both implementations agree on basic cases"""
        test_cases = [
            (None, None),
            (TreeNode(1), TreeNode(1)),
            (TreeNode(1), TreeNode(2)),
            (None, TreeNode(1)),
            (TreeNode(1), None),
        ]
        
        for tree1, tree2 in test_cases:
            iterative_result = is_same_tree(tree1, tree2)
            recursive_result = is_same_tree_recursive(tree1, tree2)
            assert iterative_result == recursive_result, \
                f"Implementations disagree for trees with values {tree1.val if tree1 else None} and {tree2.val if tree2 else None}"
    
    def test_implementations_consistency_complex_cases(self):
        """Test that both implementations agree on complex cases"""
        test_tree_pairs = [
            ([1, 2, 3], [1, 2, 3]),
            ([1, 2, 3], [1, 2, 4]),
            ([1, 2], [1, None, 2]),
            ([1, 2, 3, 4, 5], [1, 2, 3, 4, 5]),
            ([1, 2, 3, 4, 5], [1, 2, 3, 4, 6]),
            ([], []),
            ([1], []),
            ([1, 2, 3, None, None, 4, 5], [1, 2, 3, None, None, 4, 5]),
            ([1, 2, 3, None, None, 4, 5], [1, 2, 3, None, None, 4, 6]),
        ]
        
        for values1, values2 in test_tree_pairs:
            tree1 = self.helpers.create_tree_from_list(values1) if values1 else None
            tree2 = self.helpers.create_tree_from_list(values2) if values2 else None
            
            iterative_result = is_same_tree(tree1, tree2)
            recursive_result = is_same_tree_recursive(tree1, tree2)
            
            assert iterative_result == recursive_result, \
                f"Implementations disagree for trees {values1} and {values2}"
    
    def test_implementations_consistency_edge_cases(self):
        """Test that both implementations agree on edge cases"""
        # Linear trees
        tree1 = self.helpers.create_linear_tree([1, 2, 3, 4], "left")
        tree2 = self.helpers.create_linear_tree([1, 2, 3, 4], "left")
        tree3 = self.helpers.create_linear_tree([1, 2, 3, 4], "right")
        
        assert is_same_tree(tree1, tree2) == is_same_tree_recursive(tree1, tree2)
        assert is_same_tree(tree1, tree3) == is_same_tree_recursive(tree1, tree3)
        
        # Balanced trees
        tree4 = self.helpers.create_balanced_tree(4)
        tree5 = self.helpers.create_balanced_tree(4)
        tree6 = self.helpers.create_balanced_tree(4, start_val=2)
        
        assert is_same_tree(tree4, tree5) == is_same_tree_recursive(tree4, tree5)
        assert is_same_tree(tree4, tree6) == is_same_tree_recursive(tree4, tree6)


class TestPerformanceConsiderations:
    """Test performance aspects of both implementations"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.helpers = TestHelpers()
    
    def test_small_trees_performance(self):
        """Test performance on small trees"""
        tree1 = self.helpers.create_balanced_tree(5)
        tree2 = self.helpers.create_balanced_tree(5)
        
        # Test iterative approach
        start_time = time.time()
        result1 = is_same_tree(tree1, tree2)
        iterative_time = time.time() - start_time
        
        # Test recursive approach
        start_time = time.time()
        result2 = is_same_tree_recursive(tree1, tree2)
        recursive_time = time.time() - start_time
        
        assert result1 == result2 == True
        assert iterative_time < 0.1, f"Iterative approach too slow: {iterative_time}s"
        assert recursive_time < 0.1, f"Recursive approach too slow: {recursive_time}s"
    
    def test_medium_trees_performance(self):
        """Test performance on medium-sized trees"""
        # Create trees with more nodes
        values = list(range(1, 64))  # 63 nodes (almost complete binary tree of height 6)
        tree1 = self.helpers.create_tree_from_list(values)
        tree2 = self.helpers.create_tree_from_list(values)
        
        start_time = time.time()
        result1 = is_same_tree(tree1, tree2)
        iterative_time = time.time() - start_time
        
        start_time = time.time()
        result2 = is_same_tree_recursive(tree1, tree2)
        recursive_time = time.time() - start_time
        
        assert result1 == result2 == True
        assert iterative_time < 1.0, f"Iterative approach too slow: {iterative_time}s"
        assert recursive_time < 1.0, f"Recursive approach too slow: {recursive_time}s"
    
    def test_constraint_boundary_performance(self):
        """Test performance at constraint boundaries (100 nodes)"""
        values = list(range(1, 101))  # 100 nodes
        tree1 = self.helpers.create_tree_from_list(values)
        tree2 = self.helpers.create_tree_from_list(values)
        
        start_time = time.time()
        result1 = is_same_tree(tree1, tree2)
        iterative_time = time.time() - start_time
        
        start_time = time.time()
        result2 = is_same_tree_recursive(tree1, tree2)
        recursive_time = time.time() - start_time
        
        assert result1 == result2 == True
        assert iterative_time < 2.0, f"Iterative approach too slow: {iterative_time}s"
        assert recursive_time < 2.0, f"Recursive approach too slow: {recursive_time}s"
    
    def test_linear_trees_performance(self):
        """Test performance on linear trees (worst case for recursion)"""
        # Create linear trees (can cause deep recursion)
        values = list(range(1, 51))  # 50 nodes in a line
        tree1 = self.helpers.create_linear_tree(values, "left")
        tree2 = self.helpers.create_linear_tree(values, "left")
        
        start_time = time.time()
        result1 = is_same_tree(tree1, tree2)
        iterative_time = time.time() - start_time
        
        start_time = time.time()
        result2 = is_same_tree_recursive(tree1, tree2)
        recursive_time = time.time() - start_time
        
        assert result1 == result2 == True
        assert iterative_time < 1.0, f"Iterative approach too slow: {iterative_time}s"
        assert recursive_time < 1.0, f"Recursive approach too slow: {recursive_time}s"
    
    def test_early_termination_performance(self):
        """Test performance when trees differ early (should terminate quickly)"""
        # Create large trees that differ at the root
        tree1 = self.helpers.create_balanced_tree(7, start_val=1)
        tree2 = self.helpers.create_balanced_tree(7, start_val=2)
        
        start_time = time.time()
        result1 = is_same_tree(tree1, tree2)
        iterative_time = time.time() - start_time
        
        start_time = time.time()
        result2 = is_same_tree_recursive(tree1, tree2)
        recursive_time = time.time() - start_time
        
        assert result1 == result2 == False
        # Should be very fast since they differ at root
        assert iterative_time < 0.01, f"Iterative approach should terminate early: {iterative_time}s"
        assert recursive_time < 0.01, f"Recursive approach should terminate early: {recursive_time}s"


class TestErrorHandlingAndEdgeCases:
    """Test error handling and edge cases"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.helpers = TestHelpers()
    
    def test_memory_efficiency(self):
        """Test that functions don't create unnecessary objects"""
        import gc
        
        tree1 = self.helpers.create_balanced_tree(5)
        tree2 = self.helpers.create_balanced_tree(5)
        
        # Test iterative approach
        gc.collect()
        objects_before = len(gc.get_objects())
        is_same_tree(tree1, tree2)
        gc.collect()
        objects_after = len(gc.get_objects())
        
        # Should not create many new objects
        object_increase = objects_after - objects_before
        assert object_increase < 50, f"Too many objects created by iterative: {object_increase}"
        
        # Test recursive approach
        gc.collect()
        objects_before = len(gc.get_objects())
        is_same_tree_recursive(tree1, tree2)
        gc.collect()
        objects_after = len(gc.get_objects())
        
        object_increase = objects_after - objects_before
        assert object_increase < 50, f"Too many objects created by recursive: {object_increase}"
    
    def test_stack_depth_limits(self):
        """Test that iterative approach handles deep trees better than recursive"""
        # Create a very deep linear tree
        values = list(range(1, 100))
        tree1 = self.helpers.create_linear_tree(values, "left")
        tree2 = self.helpers.create_linear_tree(values, "left")
        
        # Both should work, but iterative should be more stack-efficient
        assert is_same_tree(tree1, tree2) == True
        assert is_same_tree_recursive(tree1, tree2) == True
    
    def test_mixed_node_types(self):
        """Test with trees containing different value types within constraints"""
        # All values should be integers within [-10^4, 10^4]
        tree1 = self.helpers.create_tree_from_list([0, -1, 1])
        tree2 = self.helpers.create_tree_from_list([0, -1, 1])
        assert is_same_tree(tree1, tree2) == True
        assert is_same_tree_recursive(tree1, tree2) == True
    
    def test_node_reference_equality(self):
        """Test that function compares values, not object references"""
        # Create trees with same structure and values but different objects
        tree1 = TreeNode(1)
        tree1.left = TreeNode(2)
        tree1.right = TreeNode(3)
        
        tree2 = TreeNode(1)
        tree2.left = TreeNode(2)
        tree2.right = TreeNode(3)
        
        # Should be equal despite different object references
        assert is_same_tree(tree1, tree2) == True
        assert is_same_tree_recursive(tree1, tree2) == True
        
        # Test same reference (should also be equal)
        assert is_same_tree(tree1, tree1) == True
        assert is_same_tree_recursive(tree1, tree1) == True


class TestSpecificAlgorithmBehavior:
    """Test specific algorithm behaviors and edge cases"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.helpers = TestHelpers()
    
    def test_iterative_stack_behavior(self):
        """Test that iterative approach correctly uses stack"""
        # This tests the specific stack operations in the iterative function
        tree1 = self.helpers.create_tree_from_list([1, 2, 3, 4, 5])
        tree2 = self.helpers.create_tree_from_list([1, 2, 3, 4, 5])
        
        # Should traverse and compare all nodes
        assert is_same_tree(tree1, tree2) == True
        
        # Test early termination
        tree3 = self.helpers.create_tree_from_list([1, 2, 3, 4, 6])  # Different leaf
        assert is_same_tree(tree1, tree3) == False
    
    def test_recursive_call_pattern(self):
        """Test recursive call patterns"""
        # Test that recursive function properly handles base cases
        assert is_same_tree_recursive(None, None) == True
        assert is_same_tree_recursive(None, TreeNode(1)) == False
        assert is_same_tree_recursive(TreeNode(1), None) == False
        
        # Test that it properly compares values before recursing
        tree1 = TreeNode(1)
        tree2 = TreeNode(2)
        assert is_same_tree_recursive(tree1, tree2) == False
    
    def test_algorithm_correctness_with_complex_structures(self):
        """Test algorithm correctness with complex tree structures"""
        # Test with unbalanced trees
        tree1 = TreeNode(1)
        tree1.left = TreeNode(2)
        tree1.left.left = TreeNode(3)
        tree1.left.left.left = TreeNode(4)
        
        tree2 = TreeNode(1)
        tree2.left = TreeNode(2)
        tree2.left.left = TreeNode(3)
        tree2.left.left.left = TreeNode(4)
        
        assert is_same_tree(tree1, tree2) == True
        assert is_same_tree_recursive(tree1, tree2) == True
        
        # Modify one tree slightly
        tree2.left.left.left.val = 5
        assert is_same_tree(tree1, tree2) == False
        assert is_same_tree_recursive(tree1, tree2) == False


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v", "--tb=short"]) 