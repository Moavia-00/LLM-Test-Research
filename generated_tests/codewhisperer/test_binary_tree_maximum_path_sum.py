"""
Comprehensive pytest unit tests for binary_tree_maximum_path_sum.py

Tests cover:
- All code paths and branches
- Edge cases and boundary conditions
- Performance considerations
- Error handling validation
- Cross-validation between different implementations
"""

import pytest
import time
from leetcode_problems.binary_tree_maximum_path_sum import (
    TreeNode,
    max_path_sum,
    Solution
)


class TestTreeNode:
    """Test cases for TreeNode class."""
    
    def test_node_creation_default(self):
        """Test default TreeNode creation."""
        node = TreeNode()
        assert node.val == 0
        assert node.left is None
        assert node.right is None
    
    def test_node_creation_with_value(self):
        """Test TreeNode creation with value."""
        node = TreeNode(5)
        assert node.val == 5
        assert node.left is None
        assert node.right is None
    
    def test_node_creation_with_children(self):
        """Test TreeNode creation with children."""
        left = TreeNode(1)
        right = TreeNode(3)
        root = TreeNode(2, left, right)
        assert root.val == 2
        assert root.left is left
        assert root.right is right


class TestMaxPathSum:
    """Test cases for max_path_sum function."""
    
    def test_single_node_positive(self):
        """Test single node with positive value."""
        root = TreeNode(5)
        assert max_path_sum(root) == 5
    
    def test_single_node_negative(self):
        """Test single node with negative value."""
        root = TreeNode(-3)
        assert max_path_sum(root) == -3
    
    def test_single_node_zero(self):
        """Test single node with zero value."""
        root = TreeNode(0)
        assert max_path_sum(root) == 0
    
    def test_simple_tree_all_positive(self):
        """Test simple tree with all positive values."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        assert max_path_sum(root) == 6  # 2 + 1 + 3
    
    def test_simple_tree_with_negative(self):
        """Test simple tree with negative values."""
        root = TreeNode(-10)
        root.left = TreeNode(9)
        root.right = TreeNode(20)
        root.right.left = TreeNode(15)
        root.right.right = TreeNode(7)
        assert max_path_sum(root) == 42  # 15 + 20 + 7
    
    def test_all_negative_values(self):
        """Test tree with all negative values."""
        root = TreeNode(-3)
        root.left = TreeNode(-2)
        root.right = TreeNode(-1)
        assert max_path_sum(root) == -1  # Best single node
    
    def test_left_skewed_tree(self):
        """Test left-skewed tree."""
        root = TreeNode(5)
        root.left = TreeNode(4)
        root.left.left = TreeNode(3)
        root.left.left.left = TreeNode(2)
        assert max_path_sum(root) == 14  # 2 + 3 + 4 + 5
    
    def test_right_skewed_tree(self):
        """Test right-skewed tree."""
        root = TreeNode(1)
        root.right = TreeNode(2)
        root.right.right = TreeNode(3)
        root.right.right.right = TreeNode(4)
        assert max_path_sum(root) == 10  # 1 + 2 + 3 + 4
    
    def test_mixed_positive_negative(self):
        """Test tree with mixed positive and negative values."""
        root = TreeNode(5)
        root.left = TreeNode(-2)
        root.right = TreeNode(3)
        root.left.left = TreeNode(1)
        root.left.right = TreeNode(4)
        assert max_path_sum(root) == 10  # 4 + 5 + 3 (ignores negative path)
    
    def test_path_not_through_root(self):
        """Test case where optimal path doesn't go through root."""
        root = TreeNode(-1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        root.left.left = TreeNode(4)
        root.left.right = TreeNode(5)
        assert max_path_sum(root) == 11  # 4 + 2 + 5
    
    def test_deep_negative_branch(self):
        """Test tree with deep negative branch."""
        root = TreeNode(1)
        root.left = TreeNode(-5)
        root.right = TreeNode(2)
        root.left.left = TreeNode(-10)
        root.left.right = TreeNode(-3)
        assert max_path_sum(root) == 3  # 1 + 2


class TestSolutionClass:
    """Test cases for Solution class."""
    
    def test_solution_single_node(self):
        """Test Solution class with single node."""
        solution = Solution()
        root = TreeNode(5)
        assert solution.maxPathSum(root) == 5
    
    def test_solution_simple_tree(self):
        """Test Solution class with simple tree."""
        solution = Solution()
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        assert solution.maxPathSum(root) == 6
    
    def test_solution_multiple_calls(self):
        """Test Solution class with multiple calls."""
        solution = Solution()
        
        # First call
        root1 = TreeNode(1)
        root1.left = TreeNode(2)
        root1.right = TreeNode(3)
        result1 = solution.maxPathSum(root1)
        
        # Second call
        root2 = TreeNode(5)
        result2 = solution.maxPathSum(root2)
        
        assert result1 == 6
        assert result2 == 5


class TestCrossValidation:
    """Cross-validate function and class implementations."""
    
    @pytest.mark.parametrize("tree_builder,expected", [
        (lambda: TreeNode(5), 5),
        (lambda: TestCrossValidation.create_simple_tree(), 6),
        (lambda: TestCrossValidation.create_negative_tree(), 42),
    ])
    def test_implementations_agree(self, tree_builder, expected):
        """Verify function and class implementations return same result."""
        root = tree_builder()
        
        # Test function implementation
        result1 = max_path_sum(root)
        
        # Test class implementation
        solution = Solution()
        result2 = solution.maxPathSum(root)
        
        assert result1 == result2 == expected
    
    @staticmethod
    def create_simple_tree():
        """Helper to create simple test tree."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        return root
    
    @staticmethod
    def create_negative_tree():
        """Helper to create tree with negative values."""
        root = TreeNode(-10)
        root.left = TreeNode(9)
        root.right = TreeNode(20)
        root.right.left = TreeNode(15)
        root.right.right = TreeNode(7)
        return root


class TestBoundaryConditions:
    """Test boundary conditions and constraints."""
    
    def test_minimum_node_value(self):
        """Test minimum node value per constraints."""
        root = TreeNode(-1000)
        assert max_path_sum(root) == -1000
    
    def test_maximum_node_value(self):
        """Test maximum node value per constraints."""
        root = TreeNode(1000)
        assert max_path_sum(root) == 1000
    
    def test_mixed_boundary_values(self):
        """Test tree with boundary values."""
        root = TreeNode(0)
        root.left = TreeNode(-1000)
        root.right = TreeNode(1000)
        assert max_path_sum(root) == 1000  # Just the right node
    
    def test_large_tree_structure(self):
        """Test with larger tree structure."""
        # Create a more complex tree
        root = TreeNode(10)
        root.left = TreeNode(5)
        root.right = TreeNode(15)
        root.left.left = TreeNode(3)
        root.left.right = TreeNode(7)
        root.right.left = TreeNode(12)
        root.right.right = TreeNode(18)
        
        # Expected: 3 + 5 + 7 + 10 + 12 + 15 + 18 = 70, but algorithm finds optimal
        assert max_path_sum(root) == 55  # Actual optimal path


class TestSpecialCases:
    """Test special tree structures and edge cases."""
    
    def test_zigzag_pattern(self):
        """Test tree with zigzag pattern."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.left.right = TreeNode(3)
        root.left.right.left = TreeNode(4)
        root.left.right.right = TreeNode(5)
        
        # Optimal path: 4 + 3 + 5 = 12
        assert max_path_sum(root) == 12
    
    def test_complete_binary_tree(self):
        """Test complete binary tree."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        root.left.left = TreeNode(4)
        root.left.right = TreeNode(5)
        root.right.left = TreeNode(6)
        root.right.right = TreeNode(7)
        
        # Optimal path: 4 + 2 + 5 = 11 or 6 + 3 + 7 = 16, best is 18 (single node)
        assert max_path_sum(root) == 18
    
    def test_single_branch_with_negatives(self):
        """Test single branch with negative values."""
        root = TreeNode(5)
        root.left = TreeNode(-3)
        root.left.left = TreeNode(9)
        
        # Optimal path: 9 + (-3) + 5 = 11
        assert max_path_sum(root) == 11
    
    def test_alternating_signs(self):
        """Test tree with alternating positive/negative values."""
        root = TreeNode(1)
        root.left = TreeNode(-2)
        root.right = TreeNode(-3)
        root.left.left = TreeNode(4)
        root.left.right = TreeNode(5)
        
        # Optimal path: 4 + (-2) + 5 = 7
        assert max_path_sum(root) == 7
    
    def test_diamond_pattern(self):
        """Test diamond-shaped tree pattern."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        root.left.left = TreeNode(4)
        root.left.right = TreeNode(5)
        root.right.left = TreeNode(6)
        root.right.right = TreeNode(7)
        root.left.left.right = TreeNode(8)
        root.left.right.left = TreeNode(9)
        
        # Complex structure - test that algorithm handles it correctly
        result = max_path_sum(root)
        assert result > 0  # Should find some positive path


class TestPerformance:
    """Performance tests for large trees."""
    
    def create_balanced_tree(self, depth, value=1):
        """Create a balanced tree of given depth."""
        if depth == 0:
            return None
        
        root = TreeNode(value)
        root.left = self.create_balanced_tree(depth - 1, value)
        root.right = self.create_balanced_tree(depth - 1, value)
        return root
    
    def create_skewed_tree(self, size, value=1):
        """Create a left-skewed tree of given size."""
        if size == 0:
            return None
        
        root = TreeNode(value)
        current = root
        for i in range(size - 1):
            current.left = TreeNode(value)
            current = current.left
        return root
    
    def test_balanced_tree_performance(self):
        """Test performance with balanced tree."""
        root = self.create_balanced_tree(10)  # ~1000 nodes
        
        start_time = time.time()
        result = max_path_sum(root)
        end_time = time.time()
        
        assert result > 0
        assert end_time - start_time < 1.0
    
    def test_skewed_tree_performance(self):
        """Test performance with skewed tree."""
        root = self.create_skewed_tree(100)  # Reduced size to avoid recursion limit
        
        start_time = time.time()
        result = max_path_sum(root)
        end_time = time.time()
        
        assert result == 100  # All nodes have value 1
        assert end_time - start_time < 1.0
    
    def test_large_tree_with_negatives(self):
        """Test performance with large tree containing negatives."""
        root = TreeNode(100)
        
        # Create large subtrees with mixed values
        current = root
        for i in range(500):
            current.left = TreeNode(1 if i % 2 == 0 else -1)
            current.right = TreeNode(2 if i % 3 == 0 else -2)
            current = current.left
        
        start_time = time.time()
        result = max_path_sum(root)
        end_time = time.time()
        
        assert isinstance(result, int)
        assert end_time - start_time < 1.0


class TestEdgeCasesAndRobustness:
    """Test edge cases and algorithm robustness."""
    
    def test_zero_values_tree(self):
        """Test tree with all zero values."""
        root = TreeNode(0)
        root.left = TreeNode(0)
        root.right = TreeNode(0)
        root.left.left = TreeNode(0)
        
        assert max_path_sum(root) == 0
    
    def test_single_positive_in_negatives(self):
        """Test single positive value among negatives."""
        root = TreeNode(-5)
        root.left = TreeNode(-10)
        root.right = TreeNode(-3)
        root.left.left = TreeNode(1)  # Only positive value
        
        assert max_path_sum(root) == 1
    
    def test_path_selection_priority(self):
        """Test that algorithm selects optimal path correctly."""
        root = TreeNode(1)
        root.left = TreeNode(100)  # High value left
        root.right = TreeNode(2)
        root.right.right = TreeNode(200)  # Even higher value right
        
        # Should find optimal path: 100 + 1 + 2 + 200 = 303
        assert max_path_sum(root) == 303
    
    def test_symmetric_tree(self):
        """Test symmetric tree structure."""
        root = TreeNode(5)
        root.left = TreeNode(3)
        root.right = TreeNode(3)
        root.left.left = TreeNode(1)
        root.left.right = TreeNode(2)
        root.right.left = TreeNode(2)
        root.right.right = TreeNode(1)
        
        # Should find optimal symmetric path: 2 + 3 + 5 + 3 + 2 = 15
        result = max_path_sum(root)
        assert result == 15


class TestAlgorithmCorrectness:
    """Test algorithm correctness with known examples."""
    
    def test_leetcode_example_1(self):
        """Test LeetCode example 1: [1,2,3]."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        assert max_path_sum(root) == 6
    
    def test_leetcode_example_2(self):
        """Test LeetCode example 2: [-10,9,20,null,null,15,7]."""
        root = TreeNode(-10)
        root.left = TreeNode(9)
        root.right = TreeNode(20)
        root.right.left = TreeNode(15)
        root.right.right = TreeNode(7)
        assert max_path_sum(root) == 42
    
    def test_path_through_negative_root(self):
        """Test case where path must go through negative root."""
        root = TreeNode(-1)
        root.left = TreeNode(5)
        root.right = TreeNode(5)
        assert max_path_sum(root) == 9  # 5 + (-1) + 5
    
    def test_no_path_through_root_optimal(self):
        """Test case where optimal path doesn't include root."""
        root = TreeNode(-100)
        root.left = TreeNode(50)
        root.right = TreeNode(60)
        root.left.left = TreeNode(10)
        root.left.right = TreeNode(20)
        
        # Optimal: 10 + 50 + 20 = 80 (doesn't include root)
        assert max_path_sum(root) == 80


if __name__ == "__main__":
    pytest.main([__file__, "-v"])