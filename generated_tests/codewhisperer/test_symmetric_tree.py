import pytest
import time
from leetcode_problems.symmetric_tree import TreeNode, is_symmetric, is_symmetric_iterative


class TestSymmetricTree:
    """Comprehensive test suite for symmetric tree algorithms."""
    
    def create_tree_from_list(self, values):
        """Helper method to create binary tree from level-order list."""
        if not values or values[0] is None:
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
    
    def get_tree_height(self, root):
        """Helper method to get tree height."""
        if not root:
            return 0
        return 1 + max(self.get_tree_height(root.left), self.get_tree_height(root.right))
    
    def count_nodes(self, root):
        """Helper method to count nodes in tree."""
        if not root:
            return 0
        return 1 + self.count_nodes(root.left) + self.count_nodes(root.right)
    
    # Basic functionality tests
    def test_is_symmetric_empty_tree(self):
        """Test empty tree (should be symmetric)."""
        root = None
        assert is_symmetric(root) == True
        assert is_symmetric_iterative(root) == True
    
    def test_is_symmetric_single_node(self):
        """Test single node tree (should be symmetric)."""
        root = TreeNode(1)
        assert is_symmetric(root) == True
        assert is_symmetric_iterative(root) == True
    
    def test_is_symmetric_two_nodes_symmetric(self):
        """Test two nodes symmetric tree."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(2)
        assert is_symmetric(root) == True
        assert is_symmetric_iterative(root) == True
    
    def test_is_symmetric_two_nodes_asymmetric(self):
        """Test two nodes asymmetric tree."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        assert is_symmetric(root) == False
        assert is_symmetric_iterative(root) == False
    
    def test_is_symmetric_classic_example_true(self):
        """Test classic symmetric tree example."""
        # Tree: [1,2,2,3,4,4,3]
        root = self.create_tree_from_list([1, 2, 2, 3, 4, 4, 3])
        assert is_symmetric(root) == True
        assert is_symmetric_iterative(root) == True
    
    def test_is_symmetric_classic_example_false(self):
        """Test classic asymmetric tree example."""
        # Tree: [1,2,2,null,3,null,3]
        root = self.create_tree_from_list([1, 2, 2, None, 3, None, 3])
        assert is_symmetric(root) == False
        assert is_symmetric_iterative(root) == False
    
    # Edge cases and boundary conditions
    def test_is_symmetric_left_subtree_only(self):
        """Test tree with only left subtree."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        assert is_symmetric(root) == False
        assert is_symmetric_iterative(root) == False
    
    def test_is_symmetric_right_subtree_only(self):
        """Test tree with only right subtree."""
        root = TreeNode(1)
        root.right = TreeNode(2)
        assert is_symmetric(root) == False
        assert is_symmetric_iterative(root) == False
    
    def test_is_symmetric_unbalanced_symmetric(self):
        """Test unbalanced but symmetric tree."""
        # Tree: [1,2,2,3,null,null,3]
        root = self.create_tree_from_list([1, 2, 2, 3, None, None, 3])
        assert is_symmetric(root) == True
        assert is_symmetric_iterative(root) == True
    
    def test_is_symmetric_deep_symmetric_tree(self):
        """Test deeper symmetric tree."""
        # Tree: [1,2,2,3,4,4,3,5,6,7,8,8,7,6,5]
        root = self.create_tree_from_list([1, 2, 2, 3, 4, 4, 3, 5, 6, 7, 8, 8, 7, 6, 5])
        assert is_symmetric(root) == True
        assert is_symmetric_iterative(root) == True
    
    def test_is_symmetric_deep_asymmetric_tree(self):
        """Test deeper asymmetric tree."""
        # Tree: [1,2,2,3,4,4,3,5,6,7,8,8,7,6,9] (last node different)
        root = self.create_tree_from_list([1, 2, 2, 3, 4, 4, 3, 5, 6, 7, 8, 8, 7, 6, 9])
        assert is_symmetric(root) == False
        assert is_symmetric_iterative(root) == False
    
    # Value variation tests
    def test_is_symmetric_negative_values(self):
        """Test with negative values."""
        # Tree: [0,-1,-1,-2,-3,-3,-2]
        root = self.create_tree_from_list([0, -1, -1, -2, -3, -3, -2])
        assert is_symmetric(root) == True
        assert is_symmetric_iterative(root) == True
    
    def test_is_symmetric_mixed_values(self):
        """Test with mixed positive and negative values."""
        # Tree: [1,-2,-2,3,-4,-4,3]
        root = self.create_tree_from_list([1, -2, -2, 3, -4, -4, 3])
        assert is_symmetric(root) == True
        assert is_symmetric_iterative(root) == True
    
    def test_is_symmetric_zero_values(self):
        """Test with zero values."""
        # Tree: [0,0,0,1,2,2,1]
        root = self.create_tree_from_list([0, 0, 0, 1, 2, 2, 1])
        assert is_symmetric(root) == True
        assert is_symmetric_iterative(root) == True
    
    def test_is_symmetric_duplicate_values_symmetric(self):
        """Test symmetric tree with duplicate values."""
        # Tree: [1,1,1,1,1,1,1]
        root = self.create_tree_from_list([1, 1, 1, 1, 1, 1, 1])
        assert is_symmetric(root) == True
        assert is_symmetric_iterative(root) == True
    
    def test_is_symmetric_duplicate_values_asymmetric(self):
        """Test asymmetric tree with duplicate values."""
        # Tree: [1,1,1,1,1,1,2] (last node different)
        root = self.create_tree_from_list([1, 1, 1, 1, 1, 1, 2])
        assert is_symmetric(root) == False
        assert is_symmetric_iterative(root) == False
    
    def test_is_symmetric_boundary_values(self):
        """Test with boundary constraint values."""
        # Tree: [-100,100,100,-100,-100,-100,-100]
        root = self.create_tree_from_list([-100, 100, 100, -100, -100, -100, -100])
        assert is_symmetric(root) == True
        assert is_symmetric_iterative(root) == True
    
    # Structure-based tests
    def test_is_symmetric_missing_nodes_symmetric(self):
        """Test symmetric tree with missing nodes."""
        # Tree: [1,2,2,null,3,3,null]
        root = self.create_tree_from_list([1, 2, 2, None, 3, 3, None])
        assert is_symmetric(root) == True
        assert is_symmetric_iterative(root) == True
    
    def test_is_symmetric_missing_nodes_asymmetric(self):
        """Test asymmetric tree with missing nodes."""
        # Tree: [1,2,2,3,null,3,null]
        root = self.create_tree_from_list([1, 2, 2, 3, None, 3, None])
        assert is_symmetric(root) == False
        assert is_symmetric_iterative(root) == False
    
    def test_is_symmetric_complex_missing_pattern(self):
        """Test complex pattern with missing nodes."""
        # Tree: [1,2,2,3,null,null,3,4,null,null,4]
        root = self.create_tree_from_list([1, 2, 2, 3, None, None, 3, 4, None, None, 4])
        assert is_symmetric(root) == True
        assert is_symmetric_iterative(root) == True
    
    # Algorithm correctness validation
    def test_is_symmetric_mirror_property(self):
        """Test that mirror property is correctly validated."""
        # Create manually to ensure exact structure
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(2)
        root.left.left = TreeNode(3)
        root.left.right = TreeNode(4)
        root.right.left = TreeNode(4)  # Mirror of left.right
        root.right.right = TreeNode(3)  # Mirror of left.left
        
        assert is_symmetric(root) == True
        assert is_symmetric_iterative(root) == True
    
    def test_is_symmetric_broken_mirror_property(self):
        """Test detection of broken mirror property."""
        # Same structure as above but break symmetry
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(2)
        root.left.left = TreeNode(3)
        root.left.right = TreeNode(4)
        root.right.left = TreeNode(3)  # Should be 4 for symmetry
        root.right.right = TreeNode(4)  # Should be 3 for symmetry
        
        assert is_symmetric(root) == False
        assert is_symmetric_iterative(root) == False
    
    def test_is_symmetric_partial_symmetry(self):
        """Test tree that is partially symmetric."""
        # Symmetric at top levels but not at bottom
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(2)
        root.left.left = TreeNode(3)
        root.left.right = TreeNode(4)
        root.right.left = TreeNode(4)
        root.right.right = TreeNode(3)
        # Add asymmetric bottom level
        root.left.left.left = TreeNode(5)
        # Missing corresponding node on right side
        
        assert is_symmetric(root) == False
        assert is_symmetric_iterative(root) == False
    
    # Performance tests
    def test_is_symmetric_large_symmetric_tree(self):
        """Test performance with large symmetric tree."""
        # Create balanced tree with 511 nodes (depth 9)
        values = []
        for level in range(9):
            level_size = 2 ** level
            if level == 0:
                values.extend([1])
            elif level % 2 == 1:
                values.extend([2] * level_size)
            else:
                values.extend([3] * level_size)
        
        root = self.create_tree_from_list(values)
        
        start_time = time.time()
        result_recursive = is_symmetric(root)
        recursive_time = time.time() - start_time
        
        start_time = time.time()
        result_iterative = is_symmetric_iterative(root)
        iterative_time = time.time() - start_time
        
        assert result_recursive == True
        assert result_iterative == True
        assert recursive_time < 0.1
        assert iterative_time < 0.1
    
    def test_is_symmetric_large_asymmetric_tree(self):
        """Test performance with large asymmetric tree."""
        # Create tree that's asymmetric at the deepest level
        values = [1]
        for i in range(1, 100):
            values.append(i % 3 + 1)
        
        root = self.create_tree_from_list(values)
        
        start_time = time.time()
        result_recursive = is_symmetric(root)
        recursive_time = time.time() - start_time
        
        start_time = time.time()
        result_iterative = is_symmetric_iterative(root)
        iterative_time = time.time() - start_time
        
        # Both should complete quickly
        assert recursive_time < 0.1
        assert iterative_time < 0.1
        assert result_recursive == result_iterative
    
    def test_is_symmetric_linear_tree_performance(self):
        """Test performance with linear tree (worst case for recursion)."""
        # Create linear tree (only left children)
        root = TreeNode(1)
        current = root
        for i in range(2, 101):
            current.left = TreeNode(i)
            current = current.left
        
        start_time = time.time()
        result = is_symmetric(root)
        end_time = time.time()
        
        assert result == False
        assert end_time - start_time < 0.1
    
    # Return type and consistency tests
    def test_is_symmetric_return_type(self):
        """Test that functions return boolean values."""
        root = TreeNode(1)
        
        result_recursive = is_symmetric(root)
        result_iterative = is_symmetric_iterative(root)
        
        assert isinstance(result_recursive, bool)
        assert isinstance(result_iterative, bool)
    
    def test_is_symmetric_consistency_between_methods(self):
        """Test consistency between recursive and iterative methods."""
        test_cases = [
            None,
            [1],
            [1, 2, 2],
            [1, 2, 3],
            [1, 2, 2, 3, 4, 4, 3],
            [1, 2, 2, None, 3, None, 3],
            [1, 2, 2, 3, None, None, 3],
            [1, -1, -1, -2, -3, -3, -2]
        ]
        
        for case in test_cases:
            if case is None:
                root = None
            else:
                root = self.create_tree_from_list(case)
            
            result_recursive = is_symmetric(root)
            result_iterative = is_symmetric_iterative(root)
            
            assert result_recursive == result_iterative, f"Inconsistent results for case: {case}"
    
    # Input validation and edge cases
    def test_is_symmetric_none_root(self):
        """Test with None root explicitly."""
        assert is_symmetric(None) == True
        assert is_symmetric_iterative(None) == True
    
    def test_is_symmetric_node_with_none_children(self):
        """Test node with explicitly None children."""
        root = TreeNode(1)
        root.left = None
        root.right = None
        
        assert is_symmetric(root) == True
        assert is_symmetric_iterative(root) == True
    
    # Comprehensive validation tests
    def test_is_symmetric_comprehensive_cases(self):
        """Comprehensive test with various tree configurations."""
        test_cases = [
            # (tree_values, expected_result)
            (None, True),
            ([1], True),
            ([1, 2, 2], True),
            ([1, 2, 3], False),
            ([1, 2, 2, 3, 4, 4, 3], True),
            ([1, 2, 2, None, 3, None, 3], False),
            ([1, 2, 2, 3, None, None, 3], True),
            ([1, 0, 0, -1, 1, 1, -1], True),
            ([1, 2, 2, 2, None, 2, None], False),
            ([5, 4, 1, None, 1, None, 4, 2, None, 2, None], False)
        ]
        
        for tree_values, expected in test_cases:
            if tree_values is None:
                root = None
            else:
                root = self.create_tree_from_list(tree_values)
            
            result_recursive = is_symmetric(root)
            result_iterative = is_symmetric_iterative(root)
            
            assert result_recursive == expected, f"Recursive failed for {tree_values}"
            assert result_iterative == expected, f"Iterative failed for {tree_values}"
    
    def test_is_symmetric_stress_test(self):
        """Stress test with various symmetric and asymmetric patterns."""
        # Test perfect binary trees of different heights
        for height in range(1, 8):
            # Create symmetric tree
            nodes_count = (2 ** height) - 1
            symmetric_values = [1] * nodes_count
            root_sym = self.create_tree_from_list(symmetric_values)
            
            assert is_symmetric(root_sym) == True
            assert is_symmetric_iterative(root_sym) == True
            
            # Create asymmetric tree by changing last value
            if nodes_count > 1:
                asymmetric_values = symmetric_values.copy()
                asymmetric_values[-1] = 2
                root_asym = self.create_tree_from_list(asymmetric_values)
                
                result_recursive = is_symmetric(root_asym)
                result_iterative = is_symmetric_iterative(root_asym)
                
                # Should be consistent (both True or both False)
                assert result_recursive == result_iterative
    
    def test_is_symmetric_memory_efficiency(self):
        """Test that algorithms don't create unnecessary objects."""
        import gc
        
        # Create moderately sized tree
        root = self.create_tree_from_list([1, 2, 2, 3, 4, 4, 3, 5, 6, 7, 8, 8, 7, 6, 5])
        
        # Force garbage collection
        gc.collect()
        initial_objects = len(gc.get_objects())
        
        # Run both algorithms
        is_symmetric(root)
        is_symmetric_iterative(root)
        
        # Force garbage collection again
        gc.collect()
        final_objects = len(gc.get_objects())
        
        # Should not create many new objects
        object_increase = final_objects - initial_objects
        assert object_increase < 100  # Reasonable threshold