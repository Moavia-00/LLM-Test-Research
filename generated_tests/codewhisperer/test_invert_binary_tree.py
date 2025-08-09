"""
Comprehensive pytest unit tests for invert_binary_tree.py

Tests cover:
- All three implementation approaches (recursive, iterative BFS, iterative DFS)
- Edge cases and boundary conditions
- Performance considerations
- Error handling validation
- Complete code path coverage
"""

import pytest
from typing import List, Optional
from leetcode_problems.invert_binary_tree import (
    TreeNode, 
    invert_tree, 
    invert_tree_iterative, 
    invert_tree_iterative_stack
)


class TestTreeNode:
    """Test TreeNode class initialization and properties."""
    
    def test_tree_node_default_initialization(self):
        """Test TreeNode with default parameters."""
        node = TreeNode()
        assert node.val == 0
        assert node.left is None
        assert node.right is None
    
    def test_tree_node_custom_initialization(self):
        """Test TreeNode with custom parameters."""
        left_child = TreeNode(1)
        right_child = TreeNode(2)
        node = TreeNode(5, left_child, right_child)
        
        assert node.val == 5
        assert node.left is left_child
        assert node.right is right_child
    
    def test_tree_node_boundary_values(self):
        """Test TreeNode with boundary constraint values."""
        # Test minimum constraint value
        min_node = TreeNode(-100)
        assert min_node.val == -100
        
        # Test maximum constraint value
        max_node = TreeNode(100)
        assert max_node.val == 100


def tree_to_list_bfs(root: Optional[TreeNode]) -> List[Optional[int]]:
    """Helper function to convert tree to list representation for comparison."""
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


def create_tree_from_list(values: List[Optional[int]]) -> Optional[TreeNode]:
    """Helper function to create tree from list representation."""
    if not values:
        return None
    
    root = TreeNode(values[0])
    queue = [root]
    i = 1
    
    while queue and i < len(values):
        node = queue.pop(0)
        
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1
        
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1
    
    return root


class TestInvertTreeFunctions:
    """Test all three invert tree implementations."""
    
    @pytest.fixture(params=[
        invert_tree,
        invert_tree_iterative,
        invert_tree_iterative_stack
    ])
    def invert_function(self, request):
        """Parametrized fixture to test all three implementations."""
        return request.param
    
    def test_empty_tree(self, invert_function):
        """Test inversion of empty tree (None root)."""
        result = invert_function(None)
        assert result is None
    
    def test_single_node_tree(self, invert_function):
        """Test inversion of tree with single node."""
        root = TreeNode(1)
        result = invert_function(root)
        
        assert result.val == 1
        assert result.left is None
        assert result.right is None
    
    def test_two_node_tree_left_child(self, invert_function):
        """Test inversion of tree with root and left child only."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        
        result = invert_function(root)
        
        assert result.val == 1
        assert result.left is None
        assert result.right.val == 2
    
    def test_two_node_tree_right_child(self, invert_function):
        """Test inversion of tree with root and right child only."""
        root = TreeNode(1)
        root.right = TreeNode(2)
        
        result = invert_function(root)
        
        assert result.val == 1
        assert result.left.val == 2
        assert result.right is None
    
    def test_complete_binary_tree(self, invert_function):
        """Test inversion of complete binary tree."""
        # Create tree: [4,2,7,1,3,6,9]
        original = create_tree_from_list([4, 2, 7, 1, 3, 6, 9])
        result = invert_function(original)
        
        # Expected: [4,7,2,9,6,3,1]
        expected = [4, 7, 2, 9, 6, 3, 1]
        actual = tree_to_list_bfs(result)
        
        assert actual == expected
    
    def test_leetcode_example_1(self, invert_function):
        """Test LeetCode example 1: [4,2,7,1,3,6,9] -> [4,7,2,9,6,3,1]."""
        original = create_tree_from_list([4, 2, 7, 1, 3, 6, 9])
        result = invert_function(original)
        expected = [4, 7, 2, 9, 6, 3, 1]
        
        assert tree_to_list_bfs(result) == expected
    
    def test_leetcode_example_2(self, invert_function):
        """Test LeetCode example 2: [2,1,3] -> [2,3,1]."""
        original = create_tree_from_list([2, 1, 3])
        result = invert_function(original)
        expected = [2, 3, 1]
        
        assert tree_to_list_bfs(result) == expected
    
    def test_leetcode_example_3(self, invert_function):
        """Test LeetCode example 3: [] -> []."""
        result = invert_function(None)
        assert result is None
    
    def test_unbalanced_left_skewed_tree(self, invert_function):
        """Test inversion of left-skewed tree."""
        # Create tree: 1 -> 2 -> 3 (all left children)
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.left.left = TreeNode(3)
        
        result = invert_function(root)
        
        # Should become right-skewed: 1 -> 2 -> 3 (all right children)
        assert result.val == 1
        assert result.left is None
        assert result.right.val == 2
        assert result.right.left is None
        assert result.right.right.val == 3
    
    def test_unbalanced_right_skewed_tree(self, invert_function):
        """Test inversion of right-skewed tree."""
        # Create tree: 1 -> 2 -> 3 (all right children)
        root = TreeNode(1)
        root.right = TreeNode(2)
        root.right.right = TreeNode(3)
        
        result = invert_function(root)
        
        # Should become left-skewed: 1 -> 2 -> 3 (all left children)
        assert result.val == 1
        assert result.right is None
        assert result.left.val == 2
        assert result.left.right is None
        assert result.left.left.val == 3
    
    def test_boundary_node_values(self, invert_function):
        """Test inversion with boundary constraint values (-100 to 100)."""
        root = TreeNode(0)
        root.left = TreeNode(-100)  # Minimum value
        root.right = TreeNode(100)  # Maximum value
        
        result = invert_function(root)
        
        assert result.val == 0
        assert result.left.val == 100
        assert result.right.val == -100
    
    def test_maximum_tree_size(self, invert_function):
        """Test inversion with maximum constraint size (100 nodes)."""
        # Create a complete binary tree with 100 nodes
        values = list(range(1, 101))  # 1 to 100
        root = create_tree_from_list(values)
        
        result = invert_function(root)
        
        # Verify root is unchanged and structure is inverted
        assert result.val == 1
        assert result is not None
        
        # Verify the tree is properly inverted by checking a few key nodes
        original_list = tree_to_list_bfs(create_tree_from_list(values))
        inverted_list = tree_to_list_bfs(result)
        
        # Root should remain the same
        assert inverted_list[0] == original_list[0]
        # Children should be swapped
        if len(original_list) > 2:
            assert inverted_list[1] == original_list[2]  # left becomes right
            assert inverted_list[2] == original_list[1]  # right becomes left
    
    def test_symmetric_tree(self, invert_function):
        """Test inversion of symmetric tree."""
        # Create symmetric tree: [1,2,2,3,4,4,3]
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(2)
        root.left.left = TreeNode(3)
        root.left.right = TreeNode(4)
        root.right.left = TreeNode(4)
        root.right.right = TreeNode(3)
        
        result = invert_function(root)
        
        # Symmetric tree should remain symmetric after inversion
        expected = [1, 2, 2, 3, 4, 4, 3]
        actual = tree_to_list_bfs(result)
        
        assert actual == expected
    
    def test_double_inversion_returns_original(self, invert_function):
        """Test that inverting twice returns original tree."""
        original = create_tree_from_list([4, 2, 7, 1, 3, 6, 9])
        original_list = tree_to_list_bfs(original)
        
        # Invert twice
        inverted_once = invert_function(original)
        inverted_twice = invert_function(inverted_once)
        
        final_list = tree_to_list_bfs(inverted_twice)
        
        assert final_list == original_list


class TestPerformanceConsiderations:
    """Test performance-related aspects of the implementations."""
    
    def test_recursive_stack_depth_handling(self):
        """Test recursive implementation with deep tree (potential stack overflow)."""
        # Create a deep left-skewed tree (50 levels)
        root = TreeNode(1)
        current = root
        for i in range(2, 51):
            current.left = TreeNode(i)
            current = current.left
        
        # Should handle without stack overflow for reasonable depth
        result = invert_tree(root)
        assert result.val == 1
        
        # Verify it became right-skewed
        current = result
        expected_val = 1
        while current:
            assert current.val == expected_val
            current = current.right
            expected_val += 1
    
    def test_iterative_memory_efficiency(self):
        """Test that iterative implementations handle large trees efficiently."""
        # Create a wide tree (many nodes at same level)
        root = TreeNode(1)
        queue = [root]
        node_count = 1
        
        # Create 3 levels of complete binary tree (15 nodes total)
        for level in range(3):
            level_size = len(queue)
            for _ in range(level_size):
                node = queue.pop(0)
                if node_count < 15:
                    node.left = TreeNode(node_count + 1)
                    queue.append(node.left)
                    node_count += 1
                if node_count < 15:
                    node.right = TreeNode(node_count + 1)
                    queue.append(node.right)
                    node_count += 1
        
        # Test both iterative implementations
        result_bfs = invert_tree_iterative(root)
        assert result_bfs.val == 1
        
        # Reset tree for second test
        root = TreeNode(1)
        queue = [root]
        node_count = 1
        for level in range(3):
            level_size = len(queue)
            for _ in range(level_size):
                node = queue.pop(0)
                if node_count < 15:
                    node.left = TreeNode(node_count + 1)
                    queue.append(node.left)
                    node_count += 1
                if node_count < 15:
                    node.right = TreeNode(node_count + 1)
                    queue.append(node.right)
                    node_count += 1
        
        result_dfs = invert_tree_iterative_stack(root)
        assert result_dfs.val == 1


class TestErrorHandling:
    """Test error handling and edge cases."""
    
    def test_none_input_handling(self):
        """Test all functions handle None input gracefully."""
        assert invert_tree(None) is None
        assert invert_tree_iterative(None) is None
        assert invert_tree_iterative_stack(None) is None
    
    def test_malformed_tree_handling(self):
        """Test handling of trees with unusual structure."""
        # Tree with only left children at multiple levels
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.left.left = TreeNode(3)
        root.left.left.left = TreeNode(4)
        
        # All implementations should handle this gracefully
        result1 = invert_tree(root)
        assert result1.val == 1
        
        # Reset for other tests
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.left.left = TreeNode(3)
        root.left.left.left = TreeNode(4)
        
        result2 = invert_tree_iterative(root)
        assert result2.val == 1
        
        # Reset for third test
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.left.left = TreeNode(3)
        root.left.left.left = TreeNode(4)
        
        result3 = invert_tree_iterative_stack(root)
        assert result3.val == 1


if __name__ == "__main__":
    pytest.main([__file__, "-v"])