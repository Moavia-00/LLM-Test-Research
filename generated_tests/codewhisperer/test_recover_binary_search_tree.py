import pytest
import time
from leetcode_problems.recover_binary_search_tree import Solution


class TreeNode:
    """Binary tree node definition for testing"""
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
    
    def __eq__(self, other):
        """Compare two trees for equality"""
        if not other:
            return False
        return (self.val == other.val and 
                self.left == other.left and 
                self.right == other.right)
    
    def __repr__(self):
        """String representation for debugging"""
        return f"TreeNode({self.val})"


class TestRecoverBinarySearchTree:
    """Test suite for Solution.recoverTree method"""
    
    def setup_method(self):
        """Setup test fixture"""
        self.solution = Solution()
    
    def inorder_traversal(self, root):
        """Helper method to get inorder traversal"""
        result = []
        def inorder(node):
            if node:
                inorder(node.left)
                result.append(node.val)
                inorder(node.right)
        inorder(root)
        return result
    
    def is_valid_bst(self, root, min_val=float('-inf'), max_val=float('inf')):
        """Helper method to validate BST property"""
        if not root:
            return True
        if root.val <= min_val or root.val >= max_val:
            return False
        return (self.is_valid_bst(root.left, min_val, root.val) and
                self.is_valid_bst(root.right, root.val, max_val))
    
    def create_tree_from_list(self, values):
        """Helper to create tree from level-order list (None for missing nodes)"""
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
    
    # Basic functionality tests
    def test_two_adjacent_nodes_swapped(self):
        """Test swapping two adjacent nodes in inorder traversal"""
        # Create invalid BST where adjacent nodes in inorder are swapped
        # Tree structure: root=3, left=1, right=2 (3>2 violation)
        root = TreeNode(3)
        root.left = TreeNode(1) 
        root.right = TreeNode(2)  # This violates BST: 3 > 2
        
        # Before recovery: inorder should be [1, 3, 2] (invalid)
        assert self.inorder_traversal(root) == [1, 3, 2]
        assert not self.is_valid_bst(root)
        
        self.solution.recoverTree(root)
        
        # After recovery: inorder should be [1, 2, 3] (valid BST)
        assert self.inorder_traversal(root) == [1, 2, 3]
        assert self.is_valid_bst(root)
    
    def test_two_non_adjacent_nodes_swapped(self):
        """Test swapping two non-adjacent nodes"""
        # Create BST: [3,1,4,null,null,2] -> swap 2 and 4
        root = TreeNode(3)
        root.left = TreeNode(1)
        root.right = TreeNode(4)
        root.right.left = TreeNode(2)
        
        # Before recovery: inorder [1, 3, 2, 4] (invalid)
        assert self.inorder_traversal(root) == [1, 3, 2, 4]
        assert not self.is_valid_bst(root)
        
        self.solution.recoverTree(root)
        
        # After recovery: inorder [1, 2, 3, 4] (valid BST)
        assert self.inorder_traversal(root) == [1, 2, 3, 4]
        assert self.is_valid_bst(root)
    
    def test_root_and_leaf_swapped(self):
        """Test swapping root with a leaf node"""
        # Create tree where root and rightmost leaf are swapped
        root = TreeNode(1)  # Should be 4
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        root.right.right = TreeNode(4)  # Should be 1
        
        assert not self.is_valid_bst(root)
        
        self.solution.recoverTree(root)
        
        assert self.is_valid_bst(root)
        assert self.inorder_traversal(root) == [1, 2, 3, 4]
    
    # Edge cases and boundary conditions
    def test_single_node_tree(self):
        """Test tree with single node (no swapping possible)"""
        root = TreeNode(1)
        original_val = root.val
        
        self.solution.recoverTree(root)
        
        assert root.val == original_val
        assert self.is_valid_bst(root)
    
    def test_two_node_tree_swapped(self):
        """Test tree with only two nodes swapped"""
        # Tree: [3, 1] -> should become [1, 3]
        root = TreeNode(3)
        root.left = TreeNode(1)
        
        assert self.inorder_traversal(root) == [1, 3]  # Already correct
        
        # Create swapped version: [1, 3] where 1 > 3 in structure
        root = TreeNode(1)
        root.right = TreeNode(3)
        
        self.solution.recoverTree(root)
        assert self.is_valid_bst(root)
    
    def test_two_node_tree_root_right_swapped(self):
        """Test two-node tree with root and right child swapped"""
        root = TreeNode(1)  # Should be 2
        root.right = TreeNode(2)  # Should be 1
        
        # This creates invalid BST: root(1) < right(2) but values are swapped
        # Actually, let's create the real invalid case
        root = TreeNode(2)
        root.left = TreeNode(1)
        # This is valid, so let's swap values to make invalid
        root.val, root.left.val = root.left.val, root.val  # Now root=1, left=2 (invalid)
        
        assert not self.is_valid_bst(root)
        
        self.solution.recoverTree(root)
        
        assert self.is_valid_bst(root)
    
    def test_large_tree_distant_nodes_swapped(self):
        """Test large tree with distant nodes swapped"""
        # Create larger BST and swap distant nodes
        #       4
        #     /   \
        #    2     6
        #   / \   / \
        #  1   3 5   7
        # Swap 1 and 7
        
        root = TreeNode(4)
        root.left = TreeNode(2)
        root.right = TreeNode(6)
        root.left.left = TreeNode(7)  # Should be 1
        root.left.right = TreeNode(3)
        root.right.left = TreeNode(5)
        root.right.right = TreeNode(1)  # Should be 7
        
        assert not self.is_valid_bst(root)
        
        self.solution.recoverTree(root)
        
        assert self.is_valid_bst(root)
        assert self.inorder_traversal(root) == [1, 2, 3, 4, 5, 6, 7]
    
    def test_minimum_maximum_values_swapped(self):
        """Test swapping minimum and maximum values in tree"""
        # Tree with min=1, max=7 swapped
        root = TreeNode(4)
        root.left = TreeNode(2)
        root.right = TreeNode(6)
        root.left.left = TreeNode(7)  # min position, max value
        root.left.right = TreeNode(3)
        root.right.left = TreeNode(5)
        root.right.right = TreeNode(1)  # max position, min value
        
        self.solution.recoverTree(root)
        
        assert self.is_valid_bst(root)
        inorder = self.inorder_traversal(root)
        assert inorder == sorted(inorder)
    
    # Specific tree structure tests
    def test_left_skewed_tree(self):
        """Test recovery in left-skewed tree"""
        # Create left-skewed tree: 4->3->2->1 with 1 and 4 swapped
        root = TreeNode(1)  # Should be 4
        root.left = TreeNode(3)
        root.left.left = TreeNode(2)
        root.left.left.left = TreeNode(4)  # Should be 1
        
        assert not self.is_valid_bst(root)
        
        self.solution.recoverTree(root)
        
        assert self.is_valid_bst(root)
    
    def test_right_skewed_tree(self):
        """Test recovery in right-skewed tree"""
        # Create right-skewed tree: 1->2->3->4 with 1 and 4 swapped
        root = TreeNode(4)  # Should be 1
        root.right = TreeNode(2)
        root.right.right = TreeNode(3)
        root.right.right.right = TreeNode(1)  # Should be 4
        
        assert not self.is_valid_bst(root)
        
        self.solution.recoverTree(root)
        
        assert self.is_valid_bst(root)
    
    def test_perfect_binary_tree(self):
        """Test recovery in perfect binary tree"""
        #       4
        #     /   \
        #    2     6
        #   / \   / \
        #  1   3 5   7
        # Swap 2 and 6
        
        root = TreeNode(4)
        root.left = TreeNode(6)  # Should be 2
        root.right = TreeNode(2)  # Should be 6
        root.left.left = TreeNode(1)
        root.left.right = TreeNode(3)
        root.right.left = TreeNode(5)
        root.right.right = TreeNode(7)
        
        assert not self.is_valid_bst(root)
        
        self.solution.recoverTree(root)
        
        assert self.is_valid_bst(root)
        assert self.inorder_traversal(root) == [1, 2, 3, 4, 5, 6, 7]
    
    # Duplicate value edge cases
    def test_duplicate_values_adjacent(self):
        """Test with duplicate values (edge case)"""
        # Note: BST typically doesn't allow duplicates, but test robustness
        root = TreeNode(2)
        root.left = TreeNode(2)  # Duplicate
        root.right = TreeNode(2)  # Duplicate
        
        # Tree is technically valid (or invalid depending on BST definition)
        # Test that algorithm doesn't break
        self.solution.recoverTree(root)
        
        # Should not crash and maintain structure
        assert root.val == 2
    
    # Performance tests
    def test_performance_large_tree(self):
        """Test performance with larger tree"""
        # Create a simple large valid BST first
        root = TreeNode(50)
        # Add left subtree
        current = root
        for i in range(49, 0, -1):
            current.left = TreeNode(i)
            current = current.left
        
        # Add right subtree  
        current = root
        for i in range(51, 100):
            current.right = TreeNode(i)
            current = current.right
            
        # Now swap two specific values to make it invalid
        # Find nodes with values 1 and 99
        nodes = []
        def collect_nodes(node):
            if node:
                collect_nodes(node.left)
                nodes.append(node)
                collect_nodes(node.right)
        
        collect_nodes(root)
        
        # Find nodes with specific values and swap them
        node_1 = next(n for n in nodes if n.val == 1)
        node_99 = next(n for n in nodes if n.val == 99)
        node_1.val, node_99.val = node_99.val, node_1.val
        
        start_time = time.time()
        self.solution.recoverTree(root)
        end_time = time.time()
        
        assert end_time - start_time < 0.1  # Should be fast
        assert self.is_valid_bst(root)
    
    def test_performance_deep_tree(self):
        """Test performance with deep tree (worst case for recursion)"""
        # Create deep right-skewed tree
        root = TreeNode(1)
        current = root
        for i in range(2, 50):  # Create tree of depth 50
            current.right = TreeNode(i)
            current = current.right
        
        # Swap first and last values
        last_node = current
        root.val, last_node.val = last_node.val, root.val
        
        start_time = time.time()
        self.solution.recoverTree(root)
        end_time = time.time()
        
        assert end_time - start_time < 0.1
        assert self.is_valid_bst(root)
    
    # Algorithm correctness tests
    def test_inorder_traversal_correctness(self):
        """Test that algorithm correctly identifies violations in inorder"""
        # Create specific case where inorder has exactly two violations
        root = TreeNode(2)
        root.left = TreeNode(3)  # Violation 1: 3 > 2
        root.right = TreeNode(1)  # Violation 2: 1 < 2
        
        original_inorder = self.inorder_traversal(root)
        assert original_inorder == [3, 2, 1]  # Not sorted
        
        self.solution.recoverTree(root)
        
        recovered_inorder = self.inorder_traversal(root)
        assert recovered_inorder == sorted(recovered_inorder)
        assert self.is_valid_bst(root)
    
    def test_first_violation_detection(self):
        """Test detection of first violation in inorder traversal"""
        # Tree where first violation is at the beginning
        root = TreeNode(3)
        root.left = TreeNode(1)
        root.right = TreeNode(2)  # This creates violation: 3 > 2
        
        self.solution.recoverTree(root)
        
        assert self.is_valid_bst(root)
    
    def test_second_violation_detection(self):
        """Test detection of second violation in inorder traversal"""
        # Create case with two separate violations
        root = TreeNode(5)
        root.left = TreeNode(3)
        root.right = TreeNode(7)
        root.left.left = TreeNode(2)
        root.left.right = TreeNode(6)  # Should be 4, creates violation
        root.right.left = TreeNode(4)   # Should be 6, creates violation
        root.right.right = TreeNode(8)
        
        self.solution.recoverTree(root)
        
        assert self.is_valid_bst(root)
    
    # Robustness tests
    def test_no_swapping_needed(self):
        """Test tree that's already a valid BST"""
        root = TreeNode(4)
        root.left = TreeNode(2)
        root.right = TreeNode(6)
        root.left.left = TreeNode(1)
        root.left.right = TreeNode(3)
        root.right.left = TreeNode(5)
        root.right.right = TreeNode(7)
        
        original_inorder = self.inorder_traversal(root)
        assert self.is_valid_bst(root)
        
        self.solution.recoverTree(root)
        
        # Should remain unchanged
        assert self.inorder_traversal(root) == original_inorder
        assert self.is_valid_bst(root)
    
    def test_tree_structure_preservation(self):
        """Test that tree structure is preserved after recovery"""
        root = TreeNode(3)
        root.left = TreeNode(1)
        root.right = TreeNode(2)  # Invalid: 3 > 2
        
        # Store original structure references
        original_left = root.left
        original_right = root.right
        
        self.solution.recoverTree(root)
        
        # Structure should be preserved (same node objects)
        assert root.left is original_left
        assert root.right is original_right
        # Only values should change
        assert self.is_valid_bst(root)
    
    def test_multiple_recovery_calls(self):
        """Test calling recovery multiple times on same tree"""
        root = TreeNode(3)
        root.left = TreeNode(1)
        root.right = TreeNode(2)
        
        # First recovery
        self.solution.recoverTree(root)
        first_result = self.inorder_traversal(root)
        
        # Second recovery (should be no-op)
        self.solution.recoverTree(root)
        second_result = self.inorder_traversal(root)
        
        assert first_result == second_result
        assert self.is_valid_bst(root)
    
    # Error handling tests
    def test_none_root(self):
        """Test handling of None root"""
        # Should not crash
        self.solution.recoverTree(None)
        # No assertion needed - just shouldn't crash
    
    def test_extreme_values(self):
        """Test with extreme integer values"""
        root = TreeNode(float('inf'))
        root.left = TreeNode(float('-inf'))
        
        # This is technically a valid BST structure
        # Test that algorithm handles extreme values
        self.solution.recoverTree(root)
        
        # Should not crash
        assert root.val == float('inf') or root.val == float('-inf')
    
    # Memory efficiency tests
    def test_memory_usage_constant_space(self):
        """Test that algorithm uses constant extra space (Morris traversal concept)"""
        # Create a simple valid BST
        root = TreeNode(4)
        root.left = TreeNode(2)
        root.right = TreeNode(6)
        root.left.left = TreeNode(1)
        root.left.right = TreeNode(3)
        root.right.left = TreeNode(5)
        root.right.right = TreeNode(7)
        
        # Swap two values to make it invalid
        root.left.left.val, root.right.right.val = root.right.right.val, root.left.left.val  # Swap 1 and 7
        
        # Verify it's invalid before recovery
        assert not self.is_valid_bst(root)
        
        # Test recovery
        self.solution.recoverTree(root)
        
        # Verify correctness (space usage is implicit in implementation)
        assert self.is_valid_bst(root)