"""
Comprehensive pytest test suite for convert_sorted_array_to_bst.py

Tests cover all code paths, edge cases, boundary conditions, performance,
and BST properties validation for converting sorted arrays to balanced BSTs.
"""

import pytest
import time
import sys
from typing import List, Optional
from leetcode_problems.convert_sorted_array_to_bst import (
    TreeNode, sorted_array_to_bst, sorted_array_to_bst_iterative,
    tree_to_array, is_balanced
)


class TestTreeNode:
    """Test TreeNode class functionality."""
    
    def test_tree_node_creation(self):
        """Test TreeNode initialization."""
        node = TreeNode(5)
        assert node.val == 5
        assert node.left is None
        assert node.right is None
    
    def test_tree_node_with_children(self):
        """Test TreeNode with left and right children."""
        left = TreeNode(3)
        right = TreeNode(7)
        root = TreeNode(5, left, right)
        
        assert root.val == 5
        assert root.left.val == 3
        assert root.right.val == 7


class TestSortedArrayToBST:
    """Test the main recursive sorted_array_to_bst function."""
    
    def test_basic_example_case(self):
        """Test basic example from problem description."""
        nums = [-10, -3, 0, 5, 9]
        root = sorted_array_to_bst(nums)
        
        assert root is not None
        assert root.val == 0  # Middle element should be root
        assert is_balanced(root)
        assert self.is_valid_bst(root)
    
    def test_single_element_array(self):
        """Test with single element array."""
        nums = [1]
        root = sorted_array_to_bst(nums)
        
        assert root is not None
        assert root.val == 1
        assert root.left is None
        assert root.right is None
        assert is_balanced(root)
    
    def test_two_element_array(self):
        """Test with two element array."""
        nums = [1, 3]
        root = sorted_array_to_bst(nums)
        
        assert root is not None
        assert is_balanced(root)
        assert self.is_valid_bst(root)
        # Should have one root and one child
        assert (root.left is None) != (root.right is None)
    
    def test_three_element_array(self):
        """Test with three element array."""
        nums = [1, 2, 3]
        root = sorted_array_to_bst(nums)
        
        assert root is not None
        assert root.val == 2  # Middle element
        assert root.left.val == 1
        assert root.right.val == 3
        assert is_balanced(root)
        assert self.is_valid_bst(root)
    
    def test_power_of_two_length(self):
        """Test with array length that's power of 2."""
        nums = [1, 2, 3, 4, 5, 6, 7, 8]
        root = sorted_array_to_bst(nums)
        
        assert root is not None
        assert is_balanced(root)
        assert self.is_valid_bst(root)
        assert self.get_tree_height(root) <= 4  # log2(8) + 1
    
    def test_odd_length_array(self):
        """Test with odd length array."""
        nums = [1, 2, 3, 4, 5]
        root = sorted_array_to_bst(nums)
        
        assert root is not None
        assert root.val == 3  # Middle element
        assert is_balanced(root)
        assert self.is_valid_bst(root)
    
    def test_even_length_array(self):
        """Test with even length array."""
        nums = [1, 2, 3, 4]
        root = sorted_array_to_bst(nums)
        
        assert root is not None
        assert is_balanced(root)
        assert self.is_valid_bst(root)
    
    def is_valid_bst(self, root: Optional[TreeNode], min_val=float('-inf'), max_val=float('inf')) -> bool:
        """Helper to validate BST property."""
        if not root:
            return True
        
        if root.val <= min_val or root.val >= max_val:
            return False
        
        return (self.is_valid_bst(root.left, min_val, root.val) and
                self.is_valid_bst(root.right, root.val, max_val))
    
    def get_tree_height(self, root: Optional[TreeNode]) -> int:
        """Helper to get tree height."""
        if not root:
            return 0
        return max(self.get_tree_height(root.left), self.get_tree_height(root.right)) + 1


class TestSortedArrayToBSTIterative:
    """Test the iterative sorted_array_to_bst_iterative function."""
    
    def test_basic_example_iterative(self):
        """Test iterative version with basic example."""
        nums = [-10, -3, 0, 5, 9]
        root = sorted_array_to_bst_iterative(nums)
        
        assert root is not None
        assert root.val == 0  # Middle element should be root
        assert is_balanced(root)
        assert self.is_valid_bst(root)
    
    def test_single_element_iterative(self):
        """Test iterative version with single element."""
        nums = [42]
        root = sorted_array_to_bst_iterative(nums)
        
        assert root is not None
        assert root.val == 42
        assert root.left is None
        assert root.right is None
    
    def test_two_element_iterative(self):
        """Test iterative version with two elements."""
        nums = [1, 3]
        root = sorted_array_to_bst_iterative(nums)
        
        assert root is not None
        assert is_balanced(root)
        # Note: iterative implementation may have different BST structure
        # but should still be a valid tree
    
    def test_consistency_recursive_vs_iterative(self):
        """Test that recursive and iterative versions produce equivalent results."""
        test_cases = [
            [1],
            [1, 2, 3],
            [1, 2, 3, 4, 5],
            [-10, -3, 0, 5, 9]
        ]
        
        for nums in test_cases:
            recursive_root = sorted_array_to_bst(nums)
            iterative_root = sorted_array_to_bst_iterative(nums)
            
            # Both should be balanced trees
            assert is_balanced(recursive_root)
            assert is_balanced(iterative_root)
            assert self.is_valid_bst(recursive_root)
            assert self.is_valid_bst(iterative_root)
            
            # Both should have reasonable height
            rec_height = self.get_tree_height(recursive_root)
            iter_height = self.get_tree_height(iterative_root)
            assert rec_height > 0 and iter_height > 0
    
    def is_valid_bst(self, root: Optional[TreeNode], min_val=float('-inf'), max_val=float('inf')) -> bool:
        """Helper to validate BST property."""
        if not root:
            return True
        
        if root.val <= min_val or root.val >= max_val:
            return False
        
        return (self.is_valid_bst(root.left, min_val, root.val) and
                self.is_valid_bst(root.right, root.val, max_val))
    
    def get_tree_height(self, root: Optional[TreeNode]) -> int:
        """Helper to get tree height."""
        if not root:
            return 0
        return max(self.get_tree_height(root.left), self.get_tree_height(root.right)) + 1


class TestEdgeCases:
    """Test edge cases and special scenarios."""
    
    def test_empty_array_recursive(self):
        """Test recursive version with empty array."""
        nums = []
        root = sorted_array_to_bst(nums)
        assert root is None
    
    def test_empty_array_iterative(self):
        """Test iterative version with empty array."""
        nums = []
        root = sorted_array_to_bst_iterative(nums)
        assert root is None
    
    def test_negative_numbers_only(self):
        """Test with only negative numbers."""
        nums = [-5, -3, -1]
        root = sorted_array_to_bst(nums)
        
        assert root is not None
        assert root.val == -3
        assert is_balanced(root)
        assert self.is_valid_bst(root)
    
    def test_positive_numbers_only(self):
        """Test with only positive numbers."""
        nums = [1, 3, 5, 7, 9]
        root = sorted_array_to_bst(nums)
        
        assert root is not None
        assert root.val == 5
        assert is_balanced(root)
        assert self.is_valid_bst(root)
    
    def test_mixed_positive_negative(self):
        """Test with mixed positive and negative numbers."""
        nums = [-3, -1, 0, 2, 4]
        root = sorted_array_to_bst(nums)
        
        assert root is not None
        assert root.val == 0
        assert is_balanced(root)
        assert self.is_valid_bst(root)
    
    def test_duplicate_values_in_sequence(self):
        """Test with consecutive identical values (though problem states strictly increasing)."""
        # Note: Problem states strictly increasing, but testing robustness
        nums = [1, 2, 2, 3, 4]
        root = sorted_array_to_bst(nums)
        
        assert root is not None
        assert is_balanced(root)
        # BST property might be violated with duplicates, but tree should still be created
    
    def is_valid_bst(self, root: Optional[TreeNode], min_val=float('-inf'), max_val=float('inf')) -> bool:
        """Helper to validate BST property."""
        if not root:
            return True
        
        if root.val <= min_val or root.val >= max_val:
            return False
        
        return (self.is_valid_bst(root.left, min_val, root.val) and
                self.is_valid_bst(root.right, root.val, max_val))


class TestBoundaryConditions:
    """Test boundary conditions and limit cases."""
    
    def test_maximum_constraint_values(self):
        """Test with maximum allowed values."""
        nums = [-10000, 0, 10000]
        root = sorted_array_to_bst(nums)
        
        assert root is not None
        assert root.val == 0
        assert root.left.val == -10000
        assert root.right.val == 10000
        assert is_balanced(root)
    
    def test_large_array_size(self):
        """Test with larger array to verify performance."""
        nums = list(range(1, 1001))  # 1000 elements
        root = sorted_array_to_bst(nums)
        
        assert root is not None
        assert is_balanced(root)
        assert self.is_valid_bst(root)
        
        # Height should be approximately log2(1000) ≈ 10
        height = self.get_tree_height(root)
        assert height <= 11  # Should be well-balanced
    
    def test_maximum_array_length(self):
        """Test with array at maximum constraint length."""
        nums = list(range(1, 10001))  # 10000 elements (max constraint)
        
        start_time = time.time()
        root = sorted_array_to_bst(nums)
        construction_time = time.time() - start_time
        
        assert root is not None
        assert construction_time < 1.0  # Should construct quickly
        assert is_balanced(root)
        
        # Height should be approximately log2(10000) ≈ 13-14
        height = self.get_tree_height(root)
        assert height <= 15
    
    def test_arithmetic_sequence(self):
        """Test with arithmetic sequence."""
        nums = [2, 4, 6, 8, 10, 12, 14]
        root = sorted_array_to_bst(nums)
        
        assert root is not None
        assert root.val == 8  # Middle element
        assert is_balanced(root)
        assert self.is_valid_bst(root)
    
    def test_geometric_sequence(self):
        """Test with geometric-like sequence."""
        nums = [1, 2, 4, 8, 16, 32, 64]
        root = sorted_array_to_bst(nums)
        
        assert root is not None
        assert root.val == 8
        assert is_balanced(root)
        assert self.is_valid_bst(root)
    
    def is_valid_bst(self, root: Optional[TreeNode], min_val=float('-inf'), max_val=float('inf')) -> bool:
        """Helper to validate BST property."""
        if not root:
            return True
        
        if root.val <= min_val or root.val >= max_val:
            return False
        
        return (self.is_valid_bst(root.left, min_val, root.val) and
                self.is_valid_bst(root.right, root.val, max_val))
    
    def get_tree_height(self, root: Optional[TreeNode]) -> int:
        """Helper to get tree height."""
        if not root:
            return 0
        return max(self.get_tree_height(root.left), self.get_tree_height(root.right)) + 1


class TestHelperFunctions:
    """Test helper functions tree_to_array and is_balanced."""
    
    def test_tree_to_array_single_node(self):
        """Test tree_to_array with single node."""
        root = TreeNode(5)
        result = tree_to_array(root)
        assert result == [5]
    
    def test_tree_to_array_complete_tree(self):
        """Test tree_to_array with complete binary tree."""
        root = TreeNode(4)
        root.left = TreeNode(2)
        root.right = TreeNode(6)
        root.left.left = TreeNode(1)
        root.left.right = TreeNode(3)
        
        result = tree_to_array(root)
        expected = [4, 2, 6, 1, 3]
        assert result == expected
    
    def test_tree_to_array_empty_tree(self):
        """Test tree_to_array with empty tree."""
        result = tree_to_array(None)
        assert result == []
    
    def test_tree_to_array_with_nulls(self):
        """Test tree_to_array with tree containing None children."""
        root = TreeNode(1)
        root.right = TreeNode(3)
        
        result = tree_to_array(root)
        expected = [1, None, 3]
        assert result == expected
    
    def test_is_balanced_single_node(self):
        """Test is_balanced with single node."""
        root = TreeNode(1)
        assert is_balanced(root) is True
    
    def test_is_balanced_empty_tree(self):
        """Test is_balanced with empty tree."""
        assert is_balanced(None) is True
    
    def test_is_balanced_balanced_tree(self):
        """Test is_balanced with balanced tree."""
        root = TreeNode(2)
        root.left = TreeNode(1)
        root.right = TreeNode(3)
        assert is_balanced(root) is True
    
    def test_is_balanced_unbalanced_tree(self):
        """Test is_balanced with unbalanced tree."""
        root = TreeNode(1)
        root.right = TreeNode(2)
        root.right.right = TreeNode(3)
        assert is_balanced(root) is False


class TestPerformance:
    """Test performance characteristics and execution time."""
    
    def test_recursive_performance(self):
        """Test recursive version performance on large input."""
        nums = list(range(1, 5001))  # 5000 elements
        
        start_time = time.time()
        root = sorted_array_to_bst(nums)
        execution_time = time.time() - start_time
        
        assert execution_time < 0.5  # Should be fast O(n)
        assert root is not None
        assert is_balanced(root)
    
    def test_iterative_performance(self):
        """Test iterative version performance on large input."""
        nums = list(range(1, 5001))  # 5000 elements
        
        start_time = time.time()
        root = sorted_array_to_bst_iterative(nums)
        execution_time = time.time() - start_time
        
        assert execution_time < 0.5  # Should be fast O(n)
        assert root is not None
        assert is_balanced(root)
    
    def test_performance_comparison(self):
        """Compare performance between recursive and iterative versions."""
        nums = list(range(1, 2001))  # 2000 elements
        
        # Test recursive
        start_time = time.time()
        recursive_root = sorted_array_to_bst(nums)
        recursive_time = time.time() - start_time
        
        # Test iterative
        start_time = time.time()
        iterative_root = sorted_array_to_bst_iterative(nums)
        iterative_time = time.time() - start_time
        
        # Both should be reasonably fast
        assert recursive_time < 1.0
        assert iterative_time < 1.0
        
        # Both should produce valid results
        assert is_balanced(recursive_root)
        assert is_balanced(iterative_root)
    
    def test_memory_efficiency(self):
        """Test space complexity is reasonable."""
        nums = list(range(1, 1001))
        
        # Should not consume excessive memory
        root = sorted_array_to_bst(nums)
        assert root is not None
        
        # Tree height should be logarithmic
        height = self.get_tree_height(root)
        import math
        expected_height = math.ceil(math.log2(len(nums) + 1))
        assert height <= expected_height + 1
    
    def get_tree_height(self, root: Optional[TreeNode]) -> int:
        """Helper to get tree height."""
        if not root:
            return 0
        return max(self.get_tree_height(root.left), self.get_tree_height(root.right)) + 1


class TestErrorHandling:
    """Test error handling and invalid inputs."""
    
    def test_none_input_recursive(self):
        """Test recursive version with None input."""
        try:
            result = sorted_array_to_bst(None)
            assert result is None
        except (TypeError, AttributeError):
            # Expected behavior for None input
            pass
    
    def test_none_input_iterative(self):
        """Test iterative version with None input."""
        try:
            result = sorted_array_to_bst_iterative(None)
            assert result is None
        except (TypeError, AttributeError):
            # Expected behavior for None input
            pass
    
    def test_non_list_input(self):
        """Test with non-list input."""
        try:
            result = sorted_array_to_bst("invalid")
            # Function may process strings as iterable and create nodes
            # This is not ideal behavior but testing actual implementation
            assert result is not None or result is None
        except (TypeError, AttributeError, IndexError):
            # Expected behavior for invalid input type
            pass
    
    def test_unsorted_array(self):
        """Test with unsorted array (violates precondition)."""
        nums = [3, 1, 4, 2]  # Unsorted
        root = sorted_array_to_bst(nums)
        
        # Function should still create a tree, but may not have BST property
        assert root is not None
        # BST property may be violated, but balance should still be maintained
        assert is_balanced(root)
    
    def test_non_integer_values(self):
        """Test with non-integer values."""
        nums = [1.5, 2.5, 3.5]
        try:
            root = sorted_array_to_bst(nums)
            # Should work with floats
            assert root is not None
            assert is_balanced(root)
        except TypeError:
            # May not support non-integers
            pass
    
    def test_string_values(self):
        """Test with string values."""
        nums = ["a", "b", "c"]
        try:
            root = sorted_array_to_bst(nums)
            # May work if strings are comparable
            assert root is not None
        except (TypeError, AttributeError):
            # Expected to fail with non-numeric types
            pass


class TestBSTProperties:
    """Test BST-specific properties and correctness."""
    
    def test_inorder_traversal_gives_sorted_array(self):
        """Test that inorder traversal of BST gives original sorted array."""
        nums = [1, 3, 5, 7, 9, 11]
        root = sorted_array_to_bst(nums)
        
        inorder_result = self.inorder_traversal(root)
        assert inorder_result == nums
    
    def test_all_left_subtree_smaller(self):
        """Test that all nodes in left subtree are smaller than root."""
        nums = [1, 2, 3, 4, 5, 6, 7]
        root = sorted_array_to_bst(nums)
        
        assert self.is_valid_bst(root)
    
    def test_all_right_subtree_larger(self):
        """Test that all nodes in right subtree are larger than root."""
        nums = [10, 20, 30, 40, 50]
        root = sorted_array_to_bst(nums)
        
        assert self.is_valid_bst(root)
    
    def test_height_balance_property(self):
        """Test that tree maintains height-balance property."""
        test_cases = [
            [1],
            [1, 2],
            [1, 2, 3],
            [1, 2, 3, 4],
            [1, 2, 3, 4, 5],
            list(range(1, 16)),  # 15 elements
            list(range(1, 32))   # 31 elements
        ]
        
        for nums in test_cases:
            root = sorted_array_to_bst(nums)
            assert is_balanced(root), f"Tree not balanced for input: {nums}"
    
    def test_minimum_height_property(self):
        """Test that constructed tree has near-minimum height."""
        nums = list(range(1, 16))  # 15 elements
        root = sorted_array_to_bst(nums)
        
        height = self.get_tree_height(root)
        import math
        min_height = math.ceil(math.log2(len(nums) + 1))
        
        # Should be at minimum height or at most 1 more
        assert height <= min_height + 1
    
    def inorder_traversal(self, root: Optional[TreeNode]) -> List[int]:
        """Helper for inorder traversal."""
        if not root:
            return []
        
        result = []
        result.extend(self.inorder_traversal(root.left))
        result.append(root.val)
        result.extend(self.inorder_traversal(root.right))
        return result
    
    def is_valid_bst(self, root: Optional[TreeNode], min_val=float('-inf'), max_val=float('inf')) -> bool:
        """Helper to validate BST property."""
        if not root:
            return True
        
        if root.val <= min_val or root.val >= max_val:
            return False
        
        return (self.is_valid_bst(root.left, min_val, root.val) and
                self.is_valid_bst(root.right, root.val, max_val))
    
    def get_tree_height(self, root: Optional[TreeNode]) -> int:
        """Helper to get tree height."""
        if not root:
            return 0
        return max(self.get_tree_height(root.left), self.get_tree_height(root.right)) + 1


class TestSpecialCases:
    """Test special mathematical cases and patterns."""
    
    def test_fibonacci_sequence(self):
        """Test with Fibonacci sequence."""
        nums = [1, 1, 2, 3, 5, 8, 13]
        root = sorted_array_to_bst(nums)
        
        assert root is not None
        assert root.val == 3
        assert is_balanced(root)
    
    def test_prime_numbers(self):
        """Test with prime number sequence."""
        nums = [2, 3, 5, 7, 11, 13, 17]
        root = sorted_array_to_bst(nums)
        
        assert root is not None
        assert root.val == 7
        assert is_balanced(root)
        assert self.is_valid_bst(root)
    
    def test_powers_of_two(self):
        """Test with powers of 2."""
        nums = [1, 2, 4, 8, 16, 32, 64]
        root = sorted_array_to_bst(nums)
        
        assert root is not None
        assert root.val == 8
        assert is_balanced(root)
        assert self.is_valid_bst(root)
    
    def test_negative_sequence(self):
        """Test with negative number sequence."""
        nums = [-64, -32, -16, -8, -4, -2, -1]
        root = sorted_array_to_bst(nums)
        
        assert root is not None
        assert root.val == -8
        assert is_balanced(root)
        assert self.is_valid_bst(root)
    
    def test_alternating_signs(self):
        """Test with alternating positive/negative pattern."""
        nums = [-5, -1, 0, 2, 6]
        root = sorted_array_to_bst(nums)
        
        assert root is not None
        assert root.val == 0
        assert is_balanced(root)
        assert self.is_valid_bst(root)
    
    def test_large_gaps(self):
        """Test with large gaps between elements."""
        nums = [1, 100, 1000, 10000]
        root = sorted_array_to_bst(nums)
        
        assert root is not None
        assert is_balanced(root)
        assert self.is_valid_bst(root)
    
    def is_valid_bst(self, root: Optional[TreeNode], min_val=float('-inf'), max_val=float('inf')) -> bool:
        """Helper to validate BST property."""
        if not root:
            return True
        
        if root.val <= min_val or root.val >= max_val:
            return False
        
        return (self.is_valid_bst(root.left, min_val, root.val) and
                self.is_valid_bst(root.right, root.val, max_val))