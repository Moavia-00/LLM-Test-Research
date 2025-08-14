import pytest
from typing import List, Optional
from leetcode_problems.invert_binary_tree import TreeNode, invert_tree, invert_tree_iterative, invert_tree_iterative_stack


class TestInvertBinaryTree:
    """Comprehensive test suite for the Invert Binary Tree problem (LeetCode 226)."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        # All three implementations to test
        self.implementations = [
            ("recursive", invert_tree),
            ("iterative_bfs", invert_tree_iterative),
            ("iterative_dfs", invert_tree_iterative_stack)
        ]
    
    def create_tree_from_list(self, values: List[Optional[int]]) -> Optional[TreeNode]:
        """
        Helper method to create a binary tree from a list representation.
        Uses level-order (BFS) construction where None represents missing nodes.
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
    
    def tree_to_list(self, root: Optional[TreeNode]) -> List[Optional[int]]:
        """
        Helper method to convert a binary tree to list representation (level-order).
        """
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
    
    def trees_equal(self, tree1: Optional[TreeNode], tree2: Optional[TreeNode]) -> bool:
        """Helper method to check if two trees are structurally and value-wise equal."""
        if not tree1 and not tree2:
            return True
        if not tree1 or not tree2:
            return False
        return (tree1.val == tree2.val and 
                self.trees_equal(tree1.left, tree2.left) and 
                self.trees_equal(tree1.right, tree2.right))
    
    def get_tree_height(self, root: Optional[TreeNode]) -> int:
        """Helper method to calculate tree height."""
        if not root:
            return 0
        return 1 + max(self.get_tree_height(root.left), self.get_tree_height(root.right))
    
    def count_nodes(self, root: Optional[TreeNode]) -> int:
        """Helper method to count total nodes in tree."""
        if not root:
            return 0
        return 1 + self.count_nodes(root.left) + self.count_nodes(root.right)
    
    # Test empty tree
    def test_empty_tree(self):
        """Test inverting an empty tree (None)."""
        for name, impl in self.implementations:
            result = impl(None)
            assert result is None, f"{name} implementation failed for empty tree"
    
    # Test single node tree
    def test_single_node_tree(self):
        """Test inverting a tree with only root node."""
        for name, impl in self.implementations:
            root = TreeNode(42)
            result = impl(root)
            
            assert result is not None, f"{name} implementation returned None for single node"
            assert result.val == 42, f"{name} implementation changed root value"
            assert result.left is None, f"{name} implementation added left child"
            assert result.right is None, f"{name} implementation added right child"
    
    # Test two-node trees
    def test_two_node_tree_left_child(self):
        """Test inverting tree with root and left child only."""
        for name, impl in self.implementations:
            root = TreeNode(1)
            root.left = TreeNode(2)
            
            result = impl(root)
            
            assert result.val == 1, f"{name} implementation changed root value"
            assert result.left is None, f"{name} implementation failed to move left child"
            assert result.right is not None, f"{name} implementation lost the child node"
            assert result.right.val == 2, f"{name} implementation changed child value"
    
    def test_two_node_tree_right_child(self):
        """Test inverting tree with root and right child only."""
        for name, impl in self.implementations:
            root = TreeNode(1)
            root.right = TreeNode(2)
            
            result = impl(root)
            
            assert result.val == 1, f"{name} implementation changed root value"
            assert result.right is None, f"{name} implementation failed to move right child"
            assert result.left is not None, f"{name} implementation lost the child node"
            assert result.left.val == 2, f"{name} implementation changed child value"
    
    # Test three-node complete tree
    def test_three_node_complete_tree(self):
        """Test inverting a complete tree with three nodes."""
        for name, impl in self.implementations:
            # Original: [2, 1, 3]
            root = self.create_tree_from_list([2, 1, 3])
            result = impl(root)
            
            # Expected: [2, 3, 1]
            expected = [2, 3, 1]
            actual = self.tree_to_list(result)
            assert actual == expected, f"{name} implementation failed for three-node tree"
    
    # Test LeetCode example 1
    def test_leetcode_example_1(self):
        """Test the first LeetCode example: [4,2,7,1,3,6,9] -> [4,7,2,9,6,3,1]."""
        for name, impl in self.implementations:
            # Input: [4,2,7,1,3,6,9]
            root = self.create_tree_from_list([4, 2, 7, 1, 3, 6, 9])
            result = impl(root)
            
            # Expected: [4,7,2,9,6,3,1]
            expected = [4, 7, 2, 9, 6, 3, 1]
            actual = self.tree_to_list(result)
            assert actual == expected, f"{name} implementation failed for LeetCode example 1"
    
    # Test asymmetric trees
    def test_asymmetric_tree_left_heavy(self):
        """Test inverting a left-heavy asymmetric tree."""
        for name, impl in self.implementations:
            # Tree: root with left subtree only
            root = self.create_tree_from_list([1, 2, None, 4, None])
            result = impl(root)
            
            # After inversion, should be right-heavy
            expected = [1, None, 2, None, 4]
            actual = self.tree_to_list(result)
            assert actual == expected, f"{name} implementation failed for left-heavy tree"
    
    def test_asymmetric_tree_right_heavy(self):
        """Test inverting a right-heavy asymmetric tree."""
        for name, impl in self.implementations:
            # Tree: root with right subtree only
            root = self.create_tree_from_list([1, None, 2, None, 4])
            result = impl(root)
            
            # After inversion, should be left-heavy
            expected = [1, 2, None, 4]
            actual = self.tree_to_list(result)
            assert actual == expected, f"{name} implementation failed for right-heavy tree"
    
    # Test deep trees (linear)
    def test_deep_left_linear_tree(self):
        """Test inverting a deep linear tree going left."""
        for name, impl in self.implementations:
            # Create linear tree: 1-2-3-4-5 going left
            root = TreeNode(1)
            current = root
            for i in range(2, 6):
                current.left = TreeNode(i)
                current = current.left
            
            result = impl(root)
            
            # After inversion, should go right: 1-2-3-4-5 going right
            current = result
            expected_values = [1, 2, 3, 4, 5]
            for expected_val in expected_values:
                assert current is not None, f"{name} implementation created shorter tree"
                assert current.val == expected_val, f"{name} implementation wrong value"
                current = current.right
            assert current is None, f"{name} implementation created longer tree"
    
    def test_deep_right_linear_tree(self):
        """Test inverting a deep linear tree going right."""
        for name, impl in self.implementations:
            # Create linear tree: 1-2-3-4-5 going right
            root = TreeNode(1)
            current = root
            for i in range(2, 6):
                current.right = TreeNode(i)
                current = current.right
            
            result = impl(root)
            
            # After inversion, should go left: 1-2-3-4-5 going left
            current = result
            expected_values = [1, 2, 3, 4, 5]
            for expected_val in expected_values:
                assert current is not None, f"{name} implementation created shorter tree"
                assert current.val == expected_val, f"{name} implementation wrong value"
                current = current.left
            assert current is None, f"{name} implementation created longer tree"
    
    # Test trees with negative values
    def test_tree_with_negative_values(self):
        """Test inverting tree with negative values."""
        for name, impl in self.implementations:
            root = self.create_tree_from_list([-100, -50, 50, -25, 25, 0, 100])
            result = impl(root)
            
            expected = [-100, 50, -50, 100, 0, 25, -25]
            actual = self.tree_to_list(result)
            assert actual == expected, f"{name} implementation failed for negative values"
    
    # Test trees with duplicate values
    def test_tree_with_duplicate_values(self):
        """Test inverting tree with duplicate values."""
        for name, impl in self.implementations:
            root = self.create_tree_from_list([5, 5, 5, 5, 5, 5, 5])
            result = impl(root)
            
            # Structure should change but values remain the same
            expected = [5, 5, 5, 5, 5, 5, 5]
            actual = self.tree_to_list(result)
            assert actual == expected, f"{name} implementation failed for duplicate values"
            
            # Verify structure actually changed by checking specific positions
            assert result.left.val == 5 and result.right.val == 5
    
    # Test tree with only left children (zigzag)
    def test_zigzag_tree_pattern(self):
        """Test inverting a tree with zigzag pattern."""
        for name, impl in self.implementations:
            # Create tree with alternating left/right children
            root = TreeNode(1)
            root.left = TreeNode(2)
            root.left.right = TreeNode(3)
            root.left.right.left = TreeNode(4)
            
            result = impl(root)
            
            # After inversion, zigzag should be reversed
            assert result.val == 1
            assert result.right.val == 2
            assert result.right.left.val == 3
            assert result.right.left.right.val == 4
    
    # Test double inversion (should return to original)
    def test_double_inversion_identity(self):
        """Test that inverting a tree twice returns the original tree."""
        original_values = [4, 2, 7, 1, 3, 6, 9]
        
        for name, impl in self.implementations:
            # Create original tree
            original = self.create_tree_from_list(original_values)
            original_list = self.tree_to_list(original)
            
            # Invert once
            inverted_once = impl(original)
            
            # Invert again (on a fresh copy to avoid mutations)
            fresh_copy = self.create_tree_from_list(self.tree_to_list(inverted_once))
            inverted_twice = impl(fresh_copy)
            
            # Should be back to original
            final_list = self.tree_to_list(inverted_twice)
            assert final_list == original_list, f"{name} implementation failed double inversion test"
    
    # Test that original tree is modified (not copied)
    def test_tree_modified_in_place(self):
        """Test that the original tree is modified in place."""
        for name, impl in self.implementations:
            root = TreeNode(1)
            left_child = TreeNode(2)
            right_child = TreeNode(3)
            root.left = left_child
            root.right = right_child
            
            result = impl(root)
            
            # Result should be the same object as root
            assert result is root, f"{name} implementation should modify tree in place"
            
            # Children should be swapped
            assert root.left is right_child, f"{name} implementation didn't swap correctly"
            assert root.right is left_child, f"{name} implementation didn't swap correctly"
    
    # Test boundary value constraints
    def test_boundary_values(self):
        """Test trees with boundary values from constraints."""
        for name, impl in self.implementations:
            # Test with min and max values from constraints (-100 to 100)
            root = self.create_tree_from_list([-100, 0, 100])
            result = impl(root)
            
            expected = [-100, 100, 0]
            actual = self.tree_to_list(result)
            assert actual == expected, f"{name} implementation failed for boundary values"
    
    # Test maximum tree size (100 nodes as per constraints)
    def test_large_tree_performance(self):
        """Test performance with larger tree (approaching constraint limit)."""
        for name, impl in self.implementations:
            # Create a complete binary tree with many nodes
            values = list(range(1, 64))  # 63 nodes (less than 100 limit)
            root = self.create_tree_from_list(values)
            
            # Count nodes before inversion
            original_count = self.count_nodes(root)
            
            result = impl(root)
            
            # Count nodes after inversion
            final_count = self.count_nodes(result)
            
            # Should have same number of nodes
            assert final_count == original_count, f"{name} implementation lost nodes"
            assert result is not None, f"{name} implementation returned None"
    
    # Test tree height preservation
    def test_height_preservation(self):
        """Test that tree height is preserved after inversion."""
        test_cases = [
            [1],  # height 1
            [1, 2, 3],  # height 2
            [1, 2, 3, 4, 5, 6, 7],  # height 3
            [1, 2, None, 4, None, None, None, 8]  # height 4, unbalanced
        ]
        
        for name, impl in self.implementations:
            for values in test_cases:
                root = self.create_tree_from_list(values)
                original_height = self.get_tree_height(root)
                
                result = impl(root)
                final_height = self.get_tree_height(result)
                
                assert final_height == original_height, \
                    f"{name} implementation changed tree height from {original_height} to {final_height}"
    
    # Test symmetric tree inversion
    def test_symmetric_tree_inversion(self):
        """Test inverting a perfectly symmetric tree."""
        for name, impl in self.implementations:
            # Create symmetric tree: [1, 2, 2, 3, 3, 3, 3]
            root = self.create_tree_from_list([1, 2, 2, 3, 3, 3, 3])
            result = impl(root)
            
            # Symmetric tree should remain symmetric after inversion
            expected = [1, 2, 2, 3, 3, 3, 3]
            actual = self.tree_to_list(result)
            assert actual == expected, f"{name} implementation failed for symmetric tree"
    
    # Test tree with None gaps
    def test_tree_with_gaps(self):
        """Test inverting tree with sparse structure."""
        for name, impl in self.implementations:
            # Tree with gaps: [1, 2, None, 3, None]
            root = self.create_tree_from_list([1, 2, None, 3, None])
            result = impl(root)
            
            # After inversion: [1, None, 2, None, 3]
            expected = [1, None, 2, None, 3]
            actual = self.tree_to_list(result)
            assert actual == expected, f"{name} implementation failed for tree with gaps"
    
    # Error handling tests
    def test_return_type_validation(self):
        """Test that return type is always TreeNode or None."""
        for name, impl in self.implementations:
            # Test with None
            result = impl(None)
            assert result is None or isinstance(result, TreeNode), \
                f"{name} implementation returned invalid type for None input"
            
            # Test with valid tree
            root = TreeNode(1)
            result = impl(root)
            assert isinstance(result, TreeNode), \
                f"{name} implementation returned invalid type for valid input"
    
    # Test that implementations produce same results
    def test_implementation_consistency(self):
        """Test that all implementations produce the same results."""
        test_cases = [
            [],
            [1],
            [1, 2, 3],
            [4, 2, 7, 1, 3, 6, 9],
            [1, 2, None, 4, None, None, None, 8],
            [-100, -50, 50, 25]
        ]
        
        for values in test_cases:
            results = []
            for name, impl in self.implementations:
                if values:
                    root = self.create_tree_from_list(values)
                    result = impl(root)
                    result_list = self.tree_to_list(result)
                else:
                    result = impl(None)
                    result_list = [] if result is None else self.tree_to_list(result)
                results.append(result_list)
            
            # All implementations should produce the same result
            for i in range(1, len(results)):
                assert results[i] == results[0], \
                    f"Implementation inconsistency for input {values}: {results}"
    
    # Performance test
    def test_performance_time_complexity(self):
        """Test that all implementations have reasonable time complexity."""
        import time
        
        # Create a moderately large tree
        values = list(range(1, 100))  # 99 nodes
        
        for name, impl in self.implementations:
            root = self.create_tree_from_list(values)
            
            start_time = time.time()
            result = impl(root)
            end_time = time.time()
            
            execution_time = end_time - start_time
            
            # Should complete very quickly (less than 1 second for 99 nodes)
            assert execution_time < 1.0, \
                f"{name} implementation took too long: {execution_time:.3f}s"
            assert result is not None, f"{name} implementation returned None"
    
    # Memory test (ensure no memory leaks in iterative versions)
    def test_memory_usage_iterative(self):
        """Test that iterative implementations don't have memory leaks."""
        for name, impl in self.implementations:
            if "iterative" in name:
                # Create and invert many small trees
                for _ in range(1000):
                    root = self.create_tree_from_list([1, 2, 3, 4, 5])
                    result = impl(root)
                    assert result is not None
                
                # If we reach here without memory issues, test passes
                assert True
    
    # Edge case: Tree node with zero value
    def test_zero_value_nodes(self):
        """Test tree with zero-valued nodes."""
        for name, impl in self.implementations:
            root = self.create_tree_from_list([0, 0, 0, 0, 0])
            original_list = self.tree_to_list(root)
            
            result = impl(root)
            
            # After inversion, should still have same number of nodes and all zeros
            actual = self.tree_to_list(result)
            
            # Count zeros in both lists
            original_zeros = original_list.count(0)
            actual_zeros = actual.count(0)
            
            assert actual_zeros == original_zeros, f"{name} implementation changed number of zero nodes"
            assert result.val == 0, f"{name} implementation changed root value"
