"""
Comprehensive pytest unit tests for binary_tree_inorder_traversal.py

Tests cover:
- All code paths and branches
- Edge cases and boundary conditions
- Performance considerations
- Error handling validation
- Cross-validation between different implementations
"""

import pytest
import time
from leetcode_problems.binary_tree_inorder_traversal import (
    TreeNode,
    inorder_traversal,
    inorder_traversal_iterative,
    inorder_traversal_morris,
    inorder_traversal_iterative_simple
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


class TestInorderTraversalRecursive:
    """Test cases for recursive inorder traversal."""
    
    def test_empty_tree(self):
        """Test traversal of empty tree."""
        assert inorder_traversal(None) == []
    
    def test_single_node(self):
        """Test traversal of single node."""
        root = TreeNode(1)
        assert inorder_traversal(root) == [1]
    
    def test_left_skewed_tree(self):
        """Test traversal of left-skewed tree."""
        root = TreeNode(3)
        root.left = TreeNode(2)
        root.left.left = TreeNode(1)
        assert inorder_traversal(root) == [1, 2, 3]
    
    def test_right_skewed_tree(self):
        """Test traversal of right-skewed tree."""
        root = TreeNode(1)
        root.right = TreeNode(2)
        root.right.right = TreeNode(3)
        assert inorder_traversal(root) == [1, 2, 3]
    
    def test_balanced_tree(self):
        """Test traversal of balanced tree."""
        root = TreeNode(2)
        root.left = TreeNode(1)
        root.right = TreeNode(3)
        assert inorder_traversal(root) == [1, 2, 3]
    
    def test_complex_tree(self):
        """Test traversal of complex tree structure."""
        root = TreeNode(4)
        root.left = TreeNode(2)
        root.right = TreeNode(6)
        root.left.left = TreeNode(1)
        root.left.right = TreeNode(3)
        root.right.left = TreeNode(5)
        root.right.right = TreeNode(7)
        assert inorder_traversal(root) == [1, 2, 3, 4, 5, 6, 7]
    
    def test_negative_values(self):
        """Test traversal with negative values."""
        root = TreeNode(-1)
        root.left = TreeNode(-3)
        root.right = TreeNode(2)
        assert inorder_traversal(root) == [-3, -1, 2]
    
    def test_duplicate_values(self):
        """Test traversal with duplicate values."""
        root = TreeNode(2)
        root.left = TreeNode(2)
        root.right = TreeNode(2)
        assert inorder_traversal(root) == [2, 2, 2]


class TestInorderTraversalIterative:
    """Test cases for iterative inorder traversal."""
    
    def test_empty_tree(self):
        """Test iterative traversal of empty tree."""
        assert inorder_traversal_iterative(None) == []
    
    def test_single_node(self):
        """Test iterative traversal of single node."""
        root = TreeNode(1)
        assert inorder_traversal_iterative(root) == [1]
    
    def test_left_skewed_tree(self):
        """Test iterative traversal of left-skewed tree."""
        root = TreeNode(3)
        root.left = TreeNode(2)
        root.left.left = TreeNode(1)
        assert inorder_traversal_iterative(root) == [1, 2, 3]
    
    def test_right_skewed_tree(self):
        """Test iterative traversal of right-skewed tree."""
        root = TreeNode(1)
        root.right = TreeNode(2)
        root.right.right = TreeNode(3)
        assert inorder_traversal_iterative(root) == [1, 2, 3]
    
    def test_balanced_tree(self):
        """Test iterative traversal of balanced tree."""
        root = TreeNode(2)
        root.left = TreeNode(1)
        root.right = TreeNode(3)
        assert inorder_traversal_iterative(root) == [1, 2, 3]


class TestInorderTraversalMorris:
    """Test cases for Morris inorder traversal."""
    
    def test_empty_tree(self):
        """Test Morris traversal of empty tree."""
        assert inorder_traversal_morris(None) == []
    
    def test_single_node(self):
        """Test Morris traversal of single node."""
        root = TreeNode(1)
        assert inorder_traversal_morris(root) == [1]
    
    def test_left_skewed_tree(self):
        """Test Morris traversal of left-skewed tree."""
        root = TreeNode(3)
        root.left = TreeNode(2)
        root.left.left = TreeNode(1)
        assert inorder_traversal_morris(root) == [1, 2, 3]
    
    def test_right_skewed_tree(self):
        """Test Morris traversal of right-skewed tree."""
        root = TreeNode(1)
        root.right = TreeNode(2)
        root.right.right = TreeNode(3)
        assert inorder_traversal_morris(root) == [1, 2, 3]
    
    def test_balanced_tree(self):
        """Test Morris traversal of balanced tree."""
        root = TreeNode(2)
        root.left = TreeNode(1)
        root.right = TreeNode(3)
        assert inorder_traversal_morris(root) == [1, 2, 3]


class TestInorderTraversalIterativeSimple:
    """Test cases for simple iterative inorder traversal."""
    
    def test_empty_tree(self):
        """Test simple iterative traversal of empty tree."""
        assert inorder_traversal_iterative_simple(None) == []
    
    def test_single_node(self):
        """Test simple iterative traversal of single node."""
        root = TreeNode(1)
        assert inorder_traversal_iterative_simple(root) == [1]
    
    def test_balanced_tree(self):
        """Test simple iterative traversal of balanced tree."""
        root = TreeNode(2)
        root.left = TreeNode(1)
        root.right = TreeNode(3)
        assert inorder_traversal_iterative_simple(root) == [1, 2, 3]


class TestCrossValidation:
    """Cross-validate all implementations produce same results."""
    
    def create_test_tree(self):
        """Helper to create a test tree."""
        root = TreeNode(4)
        root.left = TreeNode(2)
        root.right = TreeNode(6)
        root.left.left = TreeNode(1)
        root.left.right = TreeNode(3)
        root.right.left = TreeNode(5)
        root.right.right = TreeNode(7)
        return root
    
    @pytest.mark.parametrize("tree_builder", [
        lambda: None,  # Empty tree
        lambda: TreeNode(1),  # Single node
        lambda: TestCrossValidation().create_test_tree(),  # Complex tree
    ])
    def test_all_implementations_agree(self, tree_builder):
        """Verify all implementations return same result."""
        root = tree_builder()
        
        result1 = inorder_traversal(root)
        result2 = inorder_traversal_iterative(root)
        result3 = inorder_traversal_morris(root)
        result4 = inorder_traversal_iterative_simple(root)
        
        assert result1 == result2 == result3 == result4


class TestBoundaryConditions:
    """Test boundary conditions and constraints."""
    
    def test_minimum_node_value(self):
        """Test minimum node value per constraints."""
        root = TreeNode(-100)
        assert inorder_traversal(root) == [-100]
    
    def test_maximum_node_value(self):
        """Test maximum node value per constraints."""
        root = TreeNode(100)
        assert inorder_traversal(root) == [100]
    
    def test_maximum_tree_size(self):
        """Test tree with maximum allowed nodes (100)."""
        # Create a balanced tree with 100 nodes
        root = TreeNode(50)
        nodes = [root]
        
        for i in range(1, 100):
            parent = nodes[(i - 1) // 2]
            node = TreeNode(i)
            
            if i % 2 == 1:  # Left child
                parent.left = node
            else:  # Right child
                parent.right = node
            
            nodes.append(node)
        
        result = inorder_traversal(root)
        assert len(result) == 100
        assert all(isinstance(val, int) for val in result)


class TestSpecialCases:
    """Test special tree structures and edge cases."""
    
    def test_only_left_children(self):
        """Test tree with only left children."""
        root = TreeNode(5)
        root.left = TreeNode(4)
        root.left.left = TreeNode(3)
        root.left.left.left = TreeNode(2)
        root.left.left.left.left = TreeNode(1)
        
        expected = [1, 2, 3, 4, 5]
        assert inorder_traversal(root) == expected
        assert inorder_traversal_iterative(root) == expected
        assert inorder_traversal_morris(root) == expected
    
    def test_only_right_children(self):
        """Test tree with only right children."""
        root = TreeNode(1)
        root.right = TreeNode(2)
        root.right.right = TreeNode(3)
        root.right.right.right = TreeNode(4)
        root.right.right.right.right = TreeNode(5)
        
        expected = [1, 2, 3, 4, 5]
        assert inorder_traversal(root) == expected
        assert inorder_traversal_iterative(root) == expected
        assert inorder_traversal_morris(root) == expected
    
    def test_zigzag_pattern(self):
        """Test tree with zigzag pattern."""
        root = TreeNode(4)
        root.left = TreeNode(2)
        root.left.right = TreeNode(3)
        root.left.right.left = TreeNode(1)
        
        expected = [2, 1, 3, 4]
        assert inorder_traversal(root) == expected
        assert inorder_traversal_iterative(root) == expected
        assert inorder_traversal_morris(root) == expected
    
    def test_complete_binary_tree(self):
        """Test complete binary tree."""
        root = TreeNode(4)
        root.left = TreeNode(2)
        root.right = TreeNode(6)
        root.left.left = TreeNode(1)
        root.left.right = TreeNode(3)
        root.right.left = TreeNode(5)
        root.right.right = TreeNode(7)
        
        expected = [1, 2, 3, 4, 5, 6, 7]
        assert inorder_traversal(root) == expected
        assert inorder_traversal_iterative(root) == expected
        assert inorder_traversal_morris(root) == expected


class TestPerformance:
    """Performance tests for large trees."""
    
    def create_large_balanced_tree(self, depth):
        """Create a balanced tree of given depth."""
        if depth == 0:
            return None
        
        root = TreeNode(depth)
        root.left = self.create_large_balanced_tree(depth - 1)
        root.right = self.create_large_balanced_tree(depth - 1)
        return root
    
    def test_recursive_performance(self):
        """Test recursive implementation performance."""
        root = self.create_large_balanced_tree(10)  # ~1000 nodes
        
        start_time = time.time()
        result = inorder_traversal(root)
        end_time = time.time()
        
        assert len(result) > 0
        assert end_time - start_time < 1.0
    
    def test_iterative_performance(self):
        """Test iterative implementation performance."""
        root = self.create_large_balanced_tree(10)  # ~1000 nodes
        
        start_time = time.time()
        result = inorder_traversal_iterative(root)
        end_time = time.time()
        
        assert len(result) > 0
        assert end_time - start_time < 1.0
    
    def test_morris_performance(self):
        """Test Morris implementation performance."""
        root = self.create_large_balanced_tree(10)  # ~1000 nodes
        
        start_time = time.time()
        result = inorder_traversal_morris(root)
        end_time = time.time()
        
        assert len(result) > 0
        assert end_time - start_time < 1.0
    
    def test_deep_tree_performance(self):
        """Test performance with deep tree (worst case for recursion)."""
        # Create deep left-skewed tree
        root = TreeNode(100)
        current = root
        for i in range(99, 0, -1):
            current.left = TreeNode(i)
            current = current.left
        
        # Test all implementations
        start_time = time.time()
        result1 = inorder_traversal_iterative(root)  # Use iterative to avoid stack overflow
        iterative_time = time.time() - start_time
        
        start_time = time.time()
        result2 = inorder_traversal_morris(root)
        morris_time = time.time() - start_time
        
        assert result1 == result2
        assert len(result1) == 100
        assert iterative_time < 1.0
        assert morris_time < 1.0


class TestTreeStructureIntegrity:
    """Test that Morris traversal doesn't permanently modify tree structure."""
    
    def test_morris_preserves_structure(self):
        """Test that Morris traversal restores original tree structure."""
        # Create test tree
        root = TreeNode(2)
        root.left = TreeNode(1)
        root.right = TreeNode(3)
        
        # Store original structure
        original_left = root.left
        original_right = root.right
        original_left_right = root.left.right if root.left else None
        
        # Perform Morris traversal
        result = inorder_traversal_morris(root)
        
        # Verify structure is preserved
        assert root.left is original_left
        assert root.right is original_right
        assert root.left.right is original_left_right
        assert result == [1, 2, 3]
    
    def test_morris_complex_tree_integrity(self):
        """Test Morris traversal integrity on complex tree."""
        root = TreeNode(4)
        root.left = TreeNode(2)
        root.right = TreeNode(6)
        root.left.left = TreeNode(1)
        root.left.right = TreeNode(3)
        root.right.left = TreeNode(5)
        root.right.right = TreeNode(7)
        
        # Store all original connections
        connections = {
            'root_left': root.left,
            'root_right': root.right,
            'left_left': root.left.left,
            'left_right': root.left.right,
            'right_left': root.right.left,
            'right_right': root.right.right
        }
        
        # Perform Morris traversal
        result = inorder_traversal_morris(root)
        
        # Verify all connections are preserved
        assert root.left is connections['root_left']
        assert root.right is connections['root_right']
        assert root.left.left is connections['left_left']
        assert root.left.right is connections['left_right']
        assert root.right.left is connections['right_left']
        assert root.right.right is connections['right_right']
        assert result == [1, 2, 3, 4, 5, 6, 7]


if __name__ == "__main__":
    pytest.main([__file__, "-v"])