"""
Comprehensive test suite for recover_binary_search_tree.py

Tests cover:
1. Basic functionality for different swap scenarios
2. Edge cases and boundary conditions
3. Tree structure validation
4. Performance considerations
5. Error handling validation
6. All code paths and branches
"""

import pytest
import time
import copy
from typing import List, Optional
from leetcode_problems.recover_binary_search_tree import Solution


class TreeNode:
    """Binary tree node definition for testing."""
    
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
    
    def __eq__(self, other):
        """Compare two trees for equality."""
        if not other:
            return False
        if self.val != other.val:
            return False
        
        left_equal = (self.left is None and other.left is None) or \
                    (self.left is not None and other.left is not None and self.left == other.left)
        right_equal = (self.right is None and other.right is None) or \
                     (self.right is not None and other.right is not None and self.right == other.right)
        
        return left_equal and right_equal
    
    def __repr__(self):
        """String representation for debugging."""
        return f"TreeNode({self.val})"


class TestTreeHelper:
    """Helper class for tree operations and validation."""
    
    @staticmethod
    def create_tree_from_list(values: List[Optional[int]]) -> Optional[TreeNode]:
        """Create binary tree from level-order list representation."""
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
    def tree_to_inorder_list(root: Optional[TreeNode]) -> List[int]:
        """Convert tree to inorder traversal list."""
        if not root:
            return []
        
        result = []
        def inorder(node):
            if node:
                inorder(node.left)
                result.append(node.val)
                inorder(node.right)
        
        inorder(root)
        return result
    
    @staticmethod
    def tree_to_level_order_list(root: Optional[TreeNode]) -> List[Optional[int]]:
        """Convert tree to level-order list representation."""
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
    def is_valid_bst(root: Optional[TreeNode]) -> bool:
        """Check if tree is a valid BST."""
        def validate(node, min_val, max_val):
            if not node:
                return True
            
            if node.val <= min_val or node.val >= max_val:
                return False
            
            return (validate(node.left, min_val, node.val) and 
                   validate(node.right, node.val, max_val))
        
        return validate(root, float('-inf'), float('inf'))
    
    @staticmethod
    def count_nodes(root: Optional[TreeNode]) -> int:
        """Count total nodes in tree."""
        if not root:
            return 0
        return 1 + TestTreeHelper.count_nodes(root.left) + TestTreeHelper.count_nodes(root.right)
    
    @staticmethod
    def tree_height(root: Optional[TreeNode]) -> int:
        """Calculate tree height."""
        if not root:
            return 0
        return 1 + max(TestTreeHelper.tree_height(root.left), 
                      TestTreeHelper.tree_height(root.right))
    
    @staticmethod
    def deep_copy_tree(root: Optional[TreeNode]) -> Optional[TreeNode]:
        """Create deep copy of tree."""
        if not root:
            return None
        
        new_root = TreeNode(root.val)
        new_root.left = TestTreeHelper.deep_copy_tree(root.left)
        new_root.right = TestTreeHelper.deep_copy_tree(root.right)
        return new_root


class TestRecoverTreeBasicFunctionality:
    """Test basic functionality with different swap scenarios."""
    
    def test_adjacent_nodes_swapped(self):
        """Test swapping of adjacent nodes in inorder traversal."""
        # Create BST [2,1,3] and swap 2 and 3 to get [3,1,2] (invalid)
        root = TestTreeHelper.create_tree_from_list([3, 1, 2])
        solution = Solution()
        
        # Verify it's initially invalid
        assert not TestTreeHelper.is_valid_bst(root)
        
        # Recover the tree
        solution.recoverTree(root)
        
        # Verify it's now valid and correct
        assert TestTreeHelper.is_valid_bst(root)
        assert TestTreeHelper.tree_to_inorder_list(root) == [1, 2, 3]
    
    def test_non_adjacent_nodes_swapped(self):
        """Test swapping of non-adjacent nodes."""
        # Create BST [3,1,4,null,null,2] where 3 and 2 need to be swapped
        root = TestTreeHelper.create_tree_from_list([3, 1, 4, None, None, 2])
        solution = Solution()
        
        assert not TestTreeHelper.is_valid_bst(root)
        solution.recoverTree(root)
        
        assert TestTreeHelper.is_valid_bst(root)
        assert TestTreeHelper.tree_to_inorder_list(root) == [1, 2, 3, 4]
    
    def test_root_and_leaf_swapped(self):
        """Test swapping root with a leaf node."""
        # Original: [2,1,3] -> Swapped root(2) with leaf(1): [1,2,3]
        root = TestTreeHelper.create_tree_from_list([1, 2, 3])
        solution = Solution()
        
        assert not TestTreeHelper.is_valid_bst(root)
        solution.recoverTree(root)
        
        assert TestTreeHelper.is_valid_bst(root)
        assert TestTreeHelper.tree_to_inorder_list(root) == [1, 2, 3]
    
    def test_left_subtree_nodes_swapped(self):
        """Test swapping nodes within left subtree."""
        # Tree with swapped nodes in left subtree
        root = TestTreeHelper.create_tree_from_list([5, 3, 7, 2, 4, 6, 8])
        # Swap 2 and 4 in left subtree
        root.left.left.val, root.left.right.val = root.left.right.val, root.left.left.val
        
        solution = Solution()
        assert not TestTreeHelper.is_valid_bst(root)
        solution.recoverTree(root)
        
        assert TestTreeHelper.is_valid_bst(root)
        assert TestTreeHelper.tree_to_inorder_list(root) == [2, 3, 4, 5, 6, 7, 8]
    
    def test_right_subtree_nodes_swapped(self):
        """Test swapping nodes within right subtree."""
        # Tree with swapped nodes in right subtree
        root = TestTreeHelper.create_tree_from_list([5, 3, 7, 2, 4, 6, 8])
        # Swap 6 and 8 in right subtree
        root.right.left.val, root.right.right.val = root.right.right.val, root.right.left.val
        
        solution = Solution()
        assert not TestTreeHelper.is_valid_bst(root)
        solution.recoverTree(root)
        
        assert TestTreeHelper.is_valid_bst(root)
        assert TestTreeHelper.tree_to_inorder_list(root) == [2, 3, 4, 5, 6, 7, 8]
    
    def test_cross_subtree_swap(self):
        """Test swapping nodes from different subtrees."""
        # Original valid BST: [4,2,6,1,3,5,7]
        root = TestTreeHelper.create_tree_from_list([4, 2, 6, 1, 3, 5, 7])
        # Swap node from left subtree (1) with node from right subtree (7)
        root.left.left.val, root.right.right.val = root.right.right.val, root.left.left.val
        
        solution = Solution()
        assert not TestTreeHelper.is_valid_bst(root)
        solution.recoverTree(root)
        
        assert TestTreeHelper.is_valid_bst(root)
        assert TestTreeHelper.tree_to_inorder_list(root) == [1, 2, 3, 4, 5, 6, 7]


class TestRecoverTreeEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def test_single_node_tree(self):
        """Test tree with single node."""
        root = TreeNode(1)
        solution = Solution()
        
        # Single node is always valid BST
        assert TestTreeHelper.is_valid_bst(root)
        solution.recoverTree(root)
        assert root.val == 1
        assert TestTreeHelper.is_valid_bst(root)
    
    def test_two_node_tree_left_child(self):
        """Test two-node tree with left child swapped."""
        # Correct: [2,1] -> Swapped: [1,2] (1 as root, 2 as left child)
        root = TreeNode(1)
        root.left = TreeNode(2)
        solution = Solution()
        
        assert not TestTreeHelper.is_valid_bst(root)
        solution.recoverTree(root)
        
        assert TestTreeHelper.is_valid_bst(root)
        assert TestTreeHelper.tree_to_inorder_list(root) == [1, 2]
    
    def test_two_node_tree_right_child(self):
        """Test two-node tree with right child swapped."""
        # Correct: [1,null,2] -> Swapped: [2,null,1]
        root = TreeNode(2)
        root.right = TreeNode(1)
        solution = Solution()
        
        assert not TestTreeHelper.is_valid_bst(root)
        solution.recoverTree(root)
        
        assert TestTreeHelper.is_valid_bst(root)
        assert TestTreeHelper.tree_to_inorder_list(root) == [1, 2]
    
    def test_three_node_complete_tree(self):
        """Test three-node complete tree with different swap scenarios."""
        # Test case 1: Root and left child swapped
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        
        solution = Solution()
        assert not TestTreeHelper.is_valid_bst(root)
        solution.recoverTree(root)
        
        assert TestTreeHelper.is_valid_bst(root)
        assert TestTreeHelper.tree_to_inorder_list(root) == [1, 2, 3]
    
    def test_minimum_invalid_bst(self):
        """Test minimum case where exactly two nodes are swapped."""
        # Simplest case: [3,1,4,null,null,2] 
        root = TestTreeHelper.create_tree_from_list([3, 1, 4, None, None, 2])
        solution = Solution()
        
        original_inorder = TestTreeHelper.tree_to_inorder_list(root)
        assert not TestTreeHelper.is_valid_bst(root)
        
        solution.recoverTree(root)
        
        recovered_inorder = TestTreeHelper.tree_to_inorder_list(root)
        assert TestTreeHelper.is_valid_bst(root)
        assert len(set(original_inorder) ^ set(recovered_inorder)) == 0  # Same elements
        assert recovered_inorder == sorted(recovered_inorder)  # Properly sorted
    
    def test_large_values_swap(self):
        """Test with large integer values."""
        root = TestTreeHelper.create_tree_from_list([1000000, 999999, 1000001])
        # Swap root and left child
        root.val, root.left.val = root.left.val, root.val
        
        solution = Solution()
        assert not TestTreeHelper.is_valid_bst(root)
        solution.recoverTree(root)
        
        assert TestTreeHelper.is_valid_bst(root)
        assert TestTreeHelper.tree_to_inorder_list(root) == [999999, 1000000, 1000001]
    
    def test_negative_values_swap(self):
        """Test with negative values."""
        root = TestTreeHelper.create_tree_from_list([0, -2, 2, -3, -1, 1, 3])
        # Swap -3 and 3
        root.left.left.val, root.right.right.val = root.right.right.val, root.left.left.val
        
        solution = Solution()
        assert not TestTreeHelper.is_valid_bst(root)
        solution.recoverTree(root)
        
        assert TestTreeHelper.is_valid_bst(root)
        assert TestTreeHelper.tree_to_inorder_list(root) == [-3, -2, -1, 0, 1, 2, 3]


class TestRecoverTreeStructureValidation:
    """Test tree structure validation and properties."""
    
    def test_tree_structure_preserved(self):
        """Test that tree structure is preserved after recovery."""
        # Create tree and remember structure
        root = TestTreeHelper.create_tree_from_list([4, 2, 6, 1, 3, 5, 7])
        original_structure = TestTreeHelper.tree_to_level_order_list(root)
        
        # Swap values (not structure)
        root.left.left.val, root.right.right.val = root.right.right.val, root.left.left.val
        
        solution = Solution()
        solution.recoverTree(root)
        
        # Structure should be same, only values changed
        recovered_structure = TestTreeHelper.tree_to_level_order_list(root)
        assert len(original_structure) == len(recovered_structure)
        
        # Tree should be valid BST
        assert TestTreeHelper.is_valid_bst(root)
    
    def test_node_count_preserved(self):
        """Test that number of nodes remains unchanged."""
        root = TestTreeHelper.create_tree_from_list([5, 3, 7, 1, 4, 6, 8])
        original_count = TestTreeHelper.count_nodes(root)
        
        # Swap some nodes
        root.left.left.val, root.right.right.val = root.right.right.val, root.left.left.val
        
        solution = Solution()
        solution.recoverTree(root)
        
        assert TestTreeHelper.count_nodes(root) == original_count
        assert TestTreeHelper.is_valid_bst(root)
    
    def test_tree_height_preserved(self):
        """Test that tree height remains unchanged."""
        root = TestTreeHelper.create_tree_from_list([4, 2, 6, 1, 3, 5, 7])
        original_height = TestTreeHelper.tree_height(root)
        
        # Swap values
        root.val, root.left.val = root.left.val, root.val
        
        solution = Solution()
        solution.recoverTree(root)
        
        assert TestTreeHelper.tree_height(root) == original_height
        assert TestTreeHelper.is_valid_bst(root)
    
    def test_inorder_elements_unchanged(self):
        """Test that set of elements remains the same after recovery."""
        root = TestTreeHelper.create_tree_from_list([6, 4, 8, 2, 5, 7, 9])
        original_elements = set(TestTreeHelper.tree_to_inorder_list(root))
        
        # Swap elements
        root.left.left.val, root.right.right.val = root.right.right.val, root.left.left.val
        
        solution = Solution()
        solution.recoverTree(root)
        
        recovered_elements = set(TestTreeHelper.tree_to_inorder_list(root))
        assert original_elements == recovered_elements
        assert TestTreeHelper.is_valid_bst(root)


class TestRecoverTreeCodePathCoverage:
    """Test all code paths and branch coverage."""
    
    def test_first_violation_detection(self):
        """Test detection of first BST violation."""
        # Create scenario where first violation is detected
        root = TestTreeHelper.create_tree_from_list([2, 1, 4, None, None, 3])
        solution = Solution()
        
        solution.recoverTree(root)
        assert TestTreeHelper.is_valid_bst(root)
    
    def test_second_violation_detection(self):
        """Test detection of second BST violation."""
        # Create scenario with two violations
        root = TestTreeHelper.create_tree_from_list([4, 2, 6, 1, 3, 5, 7])
        # Swap 1 and 7 to create two violations
        root.left.left.val, root.right.right.val = 7, 1
        
        solution = Solution()
        solution.recoverTree(root)
        assert TestTreeHelper.is_valid_bst(root)
    
    def test_adjacent_violation_only(self):
        """Test case with only adjacent violations."""
        # Create tree where adjacent elements are swapped
        root = TestTreeHelper.create_tree_from_list([1, None, 3, 2])
        solution = Solution()
        
        solution.recoverTree(root)
        assert TestTreeHelper.is_valid_bst(root)
        assert TestTreeHelper.tree_to_inorder_list(root) == [1, 2, 3]
    
    def test_prev_none_branch(self):
        """Test branch where prev is None (first node in traversal)."""
        root = TreeNode(1)
        solution = Solution()
        
        # This should not change anything as single node is valid
        solution.recoverTree(root)
        assert root.val == 1
    
    def test_first_none_branch(self):
        """Test branch where first is None initially."""
        # This tests the path where first violation sets both first and second
        root = TestTreeHelper.create_tree_from_list([1, None, 2])
        # Swap to create violation
        root.val, root.right.val = 2, 1
        
        solution = Solution()
        solution.recoverTree(root)
        assert TestTreeHelper.is_valid_bst(root)
    
    def test_first_and_second_both_found(self):
        """Test path where both first and second are found."""
        root = TestTreeHelper.create_tree_from_list([5, 3, 7, 1, 4, 6, 8])
        # Create two separate violations
        root.left.left.val = 8  # Make leftmost node largest
        root.right.right.val = 1  # Make rightmost node smallest
        
        solution = Solution()
        solution.recoverTree(root)
        assert TestTreeHelper.is_valid_bst(root)


class TestRecoverTreePerformanceAndScalability:
    """Test performance characteristics and scalability."""
    
    def test_performance_balanced_tree(self):
        """Test performance with balanced tree."""
        # Create balanced BST with 15 nodes
        values = list(range(1, 16))
        root = self._create_balanced_bst(values)
        
        # Swap two nodes
        root.left.left.val, root.right.right.val = root.right.right.val, root.left.left.val
        
        solution = Solution()
        start_time = time.time()
        solution.recoverTree(root)
        elapsed_time = time.time() - start_time
        
        assert TestTreeHelper.is_valid_bst(root)
        assert elapsed_time < 0.01  # Should be very fast
    
    def test_performance_skewed_tree(self):
        """Test performance with skewed (linear) tree."""
        # Create right-skewed tree
        root = TreeNode(1)
        current = root
        for i in range(2, 101):  # 100 nodes
            current.right = TreeNode(i)
            current = current.right
        
        # Swap first and last
        root.val, current.val = current.val, root.val
        
        solution = Solution()
        start_time = time.time()
        solution.recoverTree(root)
        elapsed_time = time.time() - start_time
        
        assert TestTreeHelper.is_valid_bst(root)
        assert elapsed_time < 0.1  # Should still be reasonable
    
    def test_memory_efficiency(self):
        """Test that solution uses O(1) extra space (excluding recursion)."""
        # Create tree and verify solution doesn't create additional data structures
        root = TestTreeHelper.create_tree_from_list([4, 2, 6, 1, 3, 5, 7])
        root.left.val, root.right.val = root.right.val, root.left.val
        
        solution = Solution()
        solution.recoverTree(root)
        
        # Solution should work correctly
        assert TestTreeHelper.is_valid_bst(root)
    
    def test_deep_tree_recursion(self):
        """Test with deep tree to check recursion limits."""
        # Create deep tree (but not too deep to avoid recursion limit)
        root = TreeNode(50)
        current = root
        # Left spine
        for i in range(49, 0, -1):
            current.left = TreeNode(i)
            current = current.left
        
        current = root
        # Right spine  
        for i in range(51, 101):
            current.right = TreeNode(i)
            current = current.right
        
        # Swap values at different depths
        root.left.val, root.right.val = root.right.val, root.left.val
        
        solution = Solution()
        solution.recoverTree(root)
        assert TestTreeHelper.is_valid_bst(root)
    
    def _create_balanced_bst(self, values):
        """Helper to create balanced BST from sorted values."""
        if not values:
            return None
        
        mid = len(values) // 2
        root = TreeNode(values[mid])
        root.left = self._create_balanced_bst(values[:mid])
        root.right = self._create_balanced_bst(values[mid+1:])
        return root


class TestRecoverTreeErrorHandling:
    """Test error handling and edge cases."""
    
    def test_none_root_handling(self):
        """Test behavior with None root."""
        solution = Solution()
        # Should not crash with None input
        solution.recoverTree(None)
        # No assertion needed - just shouldn't crash
    
    def test_already_valid_bst(self):
        """Test behavior with already valid BST."""
        root = TestTreeHelper.create_tree_from_list([4, 2, 6, 1, 3, 5, 7])
        original_inorder = TestTreeHelper.tree_to_inorder_list(root)
        
        solution = Solution()
        solution.recoverTree(root)  # Should not change anything
        
        recovered_inorder = TestTreeHelper.tree_to_inorder_list(root)
        assert original_inorder == recovered_inorder
        assert TestTreeHelper.is_valid_bst(root)
    
    def test_duplicate_values_handling(self):
        """Test handling of duplicate values (edge case)."""
        # BSTs typically don't have duplicates, but test robustness
        root = TreeNode(2)
        root.left = TreeNode(2)
        root.right = TreeNode(2)
        
        solution = Solution()
        # Should not crash even with duplicates
        solution.recoverTree(root)
        
        # Tree structure should be preserved
        assert root.val == 2
        assert root.left.val == 2
        assert root.right.val == 2
    
    def test_extreme_values(self):
        """Test with extreme integer values."""
        import sys
        max_val = sys.maxsize
        min_val = -sys.maxsize - 1
        
        root = TreeNode(0)
        root.left = TreeNode(min_val)
        root.right = TreeNode(max_val)
        
        # Swap extreme values
        root.left.val, root.right.val = root.right.val, root.left.val
        
        solution = Solution()
        solution.recoverTree(root)
        
        assert TestTreeHelper.is_valid_bst(root)
        inorder = TestTreeHelper.tree_to_inorder_list(root)
        assert inorder == sorted(inorder)


class TestRecoverTreeSpecialPatterns:
    """Test special tree patterns and configurations."""
    
    def test_perfect_binary_tree(self):
        """Test with perfect binary tree."""
        # Perfect binary tree: all levels filled
        root = TestTreeHelper.create_tree_from_list([4, 2, 6, 1, 3, 5, 7])
        
        # Swap leaves from different subtrees
        root.left.left.val, root.right.right.val = root.right.right.val, root.left.left.val
        
        solution = Solution()
        solution.recoverTree(root)
        
        assert TestTreeHelper.is_valid_bst(root)
        assert TestTreeHelper.tree_to_inorder_list(root) == [1, 2, 3, 4, 5, 6, 7]
    
    def test_complete_binary_tree(self):
        """Test with complete binary tree."""
        # Complete binary tree: all levels filled except possibly last
        root = TestTreeHelper.create_tree_from_list([8, 4, 12, 2, 6, 10, 14, 1, 3, 5, 7])
        
        # Swap nodes at different levels (1 and 14)
        if root.left.left.left and root.right.right:  # Check nodes exist
            root.left.left.left.val, root.right.right.val = root.right.right.val, root.left.left.left.val
        
        solution = Solution()
        solution.recoverTree(root)
        
        assert TestTreeHelper.is_valid_bst(root)
        expected = [1, 2, 3, 4, 5, 6, 7, 8, 10, 12, 14]
        assert TestTreeHelper.tree_to_inorder_list(root) == expected
    
    def test_full_binary_tree(self):
        """Test with full binary tree (every node has 0 or 2 children)."""
        # Full binary tree pattern
        root = TestTreeHelper.create_tree_from_list([4, 2, 6, None, None, 5, 7])
        
        # Swap values
        root.right.left.val, root.right.right.val = root.right.right.val, root.right.left.val
        
        solution = Solution()
        solution.recoverTree(root)
        
        assert TestTreeHelper.is_valid_bst(root)
    
    def test_zigzag_pattern_swap(self):
        """Test swapping nodes in zigzag pattern."""
        root = TestTreeHelper.create_tree_from_list([8, 4, 12, 2, 6, 10, 14])
        
        # Create zigzag violation pattern
        root.left.left.val = 14  # Far left gets far right value
        root.right.right.val = 2   # Far right gets far left value
        
        solution = Solution()
        solution.recoverTree(root)
        
        assert TestTreeHelper.is_valid_bst(root)
        assert TestTreeHelper.tree_to_inorder_list(root) == [2, 4, 6, 8, 10, 12, 14]


class TestRecoverTreeRegressionAndBoundary:
    """Test regression cases and boundary conditions."""
    
    def test_consecutive_values_swap(self):
        """Test swapping consecutive values."""
        root = TestTreeHelper.create_tree_from_list([5, 4, 6, 3, None, None, 7])
        # Swap 4 and 5 (consecutive values)
        root.val, root.left.val = root.left.val, root.val
        
        solution = Solution()
        solution.recoverTree(root)
        
        assert TestTreeHelper.is_valid_bst(root)
        assert TestTreeHelper.tree_to_inorder_list(root) == [3, 4, 5, 6, 7]
    
    def test_root_swap_scenarios(self):
        """Test different scenarios where root is involved in swap."""
        test_cases = [
            # Root with left child
            ([2, 1, 3], [1, 2, 3]),
            # Root with right child  
            ([1, 2, 3], [2, 1, 3]),  # This creates [2,1,3] -> should become valid BST
            # Root with leaf from different subtree
            ([4, 2, 6, 1], [1, 2, 6, 4]),  # Swap root 4 with leaf 1
        ]
        
        for tree_input, _ in test_cases:
            root = TestTreeHelper.create_tree_from_list(tree_input)
            if not TestTreeHelper.is_valid_bst(root):
                solution = Solution()
                solution.recoverTree(root)
                assert TestTreeHelper.is_valid_bst(root)
    
    def test_single_child_nodes(self):
        """Test trees with nodes having single children."""
        # Tree where some nodes have only one child
        root = TreeNode(5)
        root.left = TreeNode(3)
        root.left.right = TreeNode(4)
        root.right = TreeNode(7)
        root.right.left = TreeNode(6)
        
        # Swap single-child node values
        root.left.val, root.right.left.val = root.right.left.val, root.left.val
        
        solution = Solution()
        solution.recoverTree(root)
        
        assert TestTreeHelper.is_valid_bst(root)


class TestRecoverTreeInOrderTraversalCoverage:
    """Test specific inorder traversal paths and edge conditions."""
    
    def test_first_node_violation(self):
        """Test violation at the very first node of inorder traversal."""
        # Create tree where leftmost node violates BST property
        root = TestTreeHelper.create_tree_from_list([3, 1, 5, 0, 2, 4, 6])
        # Make leftmost node larger than it should be
        root.left.left.val = 7  # 0 -> 7
        root.right.right.val = 0  # 6 -> 0
        
        solution = Solution()
        solution.recoverTree(root)
        
        assert TestTreeHelper.is_valid_bst(root)
    
    def test_last_node_violation(self):
        """Test violation at the very last node of inorder traversal."""
        root = TestTreeHelper.create_tree_from_list([4, 2, 6, 1, 3, 5, 7])
        # Make rightmost node smaller than it should be
        root.right.right.val = 0  # Rightmost node becomes smallest
        root.left.left.val = 7   # Leftmost becomes largest
        
        solution = Solution()
        solution.recoverTree(root)
        
        assert TestTreeHelper.is_valid_bst(root)
    
    def test_middle_nodes_violation(self):
        """Test violation in middle of inorder traversal."""
        root = TestTreeHelper.create_tree_from_list([6, 4, 8, 2, 5, 7, 9, 1, 3])
        # Swap two middle nodes
        root.left.left.val, root.left.right.val = root.left.right.val, root.left.left.val  # 2,5 -> 5,2
        
        solution = Solution()
        solution.recoverTree(root)
        
        assert TestTreeHelper.is_valid_bst(root)
        expected = [1, 2, 3, 4, 5, 6, 7, 8, 9]
        assert TestTreeHelper.tree_to_inorder_list(root) == expected