import pytest
import time
from leetcode_problems.same_tree import TreeNode, is_same_tree, is_same_tree_recursive


class TestSameTree:
    
    def setup_method(self):
        """Setup for each test method"""
        self.functions = [is_same_tree, is_same_tree_recursive]
    
    # Basic functionality tests
    def test_both_empty_trees(self):
        """Test two empty trees are the same"""
        for func in self.functions:
            assert func(None, None) is True
    
    def test_single_node_same(self):
        """Test single nodes with same value"""
        p = TreeNode(1)
        q = TreeNode(1)
        for func in self.functions:
            assert func(p, q) is True
    
    def test_single_node_different(self):
        """Test single nodes with different values"""
        p = TreeNode(1)
        q = TreeNode(2)
        for func in self.functions:
            assert func(p, q) is False
    
    def test_one_empty_one_not(self):
        """Test one empty tree and one non-empty"""
        p = None
        q = TreeNode(1)
        for func in self.functions:
            assert func(p, q) is False
            assert func(q, p) is False
    
    def test_identical_small_trees(self):
        """Test identical small trees"""
        # Tree: [1,2,3]
        p = TreeNode(1)
        p.left = TreeNode(2)
        p.right = TreeNode(3)
        
        q = TreeNode(1)
        q.left = TreeNode(2)
        q.right = TreeNode(3)
        
        for func in self.functions:
            assert func(p, q) is True
    
    def test_different_structure_same_values(self):
        """Test trees with same values but different structure"""
        # p: [1,2] vs q: [1,null,2]
        p = TreeNode(1)
        p.left = TreeNode(2)
        
        q = TreeNode(1)
        q.right = TreeNode(2)
        
        for func in self.functions:
            assert func(p, q) is False
    
    def test_same_structure_different_values(self):
        """Test trees with same structure but different values"""
        # p: [1,2,1] vs q: [1,1,2]
        p = TreeNode(1)
        p.left = TreeNode(2)
        p.right = TreeNode(1)
        
        q = TreeNode(1)
        q.left = TreeNode(1)
        q.right = TreeNode(2)
        
        for func in self.functions:
            assert func(p, q) is False
    
    # Edge cases and boundary conditions
    def test_zero_values(self):
        """Test trees with zero values"""
        p = TreeNode(0)
        q = TreeNode(0)
        for func in self.functions:
            assert func(p, q) is True
    
    def test_negative_values(self):
        """Test trees with negative values"""
        p = TreeNode(-1)
        p.left = TreeNode(-2)
        
        q = TreeNode(-1)
        q.left = TreeNode(-2)
        
        for func in self.functions:
            assert func(p, q) is True
    
    def test_boundary_values(self):
        """Test trees with boundary constraint values"""
        # Test with -10^4 and 10^4
        p = TreeNode(-10000)
        p.right = TreeNode(10000)
        
        q = TreeNode(-10000)
        q.right = TreeNode(10000)
        
        for func in self.functions:
            assert func(p, q) is True
    
    def test_mixed_positive_negative(self):
        """Test trees with mixed positive and negative values"""
        p = TreeNode(1)
        p.left = TreeNode(-1)
        p.right = TreeNode(2)
        
        q = TreeNode(1)
        q.left = TreeNode(-1)
        q.right = TreeNode(2)
        
        for func in self.functions:
            assert func(p, q) is True
    
    def test_unbalanced_trees_same(self):
        """Test identical unbalanced trees"""
        # Left-skewed tree
        p = TreeNode(1)
        p.left = TreeNode(2)
        p.left.left = TreeNode(3)
        
        q = TreeNode(1)
        q.left = TreeNode(2)
        q.left.left = TreeNode(3)
        
        for func in self.functions:
            assert func(p, q) is True
    
    def test_unbalanced_trees_different(self):
        """Test different unbalanced trees"""
        # p: left-skewed, q: right-skewed
        p = TreeNode(1)
        p.left = TreeNode(2)
        p.left.left = TreeNode(3)
        
        q = TreeNode(1)
        q.right = TreeNode(2)
        q.right.right = TreeNode(3)
        
        for func in self.functions:
            assert func(p, q) is False
    
    def test_different_heights(self):
        """Test trees with different heights"""
        p = TreeNode(1)
        p.left = TreeNode(2)
        
        q = TreeNode(1)
        q.left = TreeNode(2)
        q.left.left = TreeNode(3)
        
        for func in self.functions:
            assert func(p, q) is False
    
    def test_subtree_differences(self):
        """Test trees that differ only in subtrees"""
        p = TreeNode(1)
        p.left = TreeNode(2)
        p.right = TreeNode(3)
        p.left.left = TreeNode(4)
        
        q = TreeNode(1)
        q.left = TreeNode(2)
        q.right = TreeNode(3)
        q.left.right = TreeNode(4)  # Different position
        
        for func in self.functions:
            assert func(p, q) is False
    
    # Complex tree structures
    def test_complete_binary_trees(self):
        """Test complete binary trees"""
        # Level 0: 1, Level 1: 2,3, Level 2: 4,5,6,7
        def create_complete_tree():
            root = TreeNode(1)
            root.left = TreeNode(2)
            root.right = TreeNode(3)
            root.left.left = TreeNode(4)
            root.left.right = TreeNode(5)
            root.right.left = TreeNode(6)
            root.right.right = TreeNode(7)
            return root
        
        p = create_complete_tree()
        q = create_complete_tree()
        
        for func in self.functions:
            assert func(p, q) is True
    
    def test_perfect_binary_trees_different(self):
        """Test perfect binary trees with one different node"""
        def create_tree_variant(diff_val):
            root = TreeNode(1)
            root.left = TreeNode(2)
            root.right = TreeNode(3)
            root.left.left = TreeNode(4)
            root.left.right = TreeNode(5)
            root.right.left = TreeNode(6)
            root.right.right = TreeNode(diff_val)
            return root
        
        p = create_tree_variant(7)
        q = create_tree_variant(8)
        
        for func in self.functions:
            assert func(p, q) is False
    
    def test_deep_trees_same(self):
        """Test deep trees that are identical"""
        def create_deep_tree(depth):
            if depth == 0:
                return None
            root = TreeNode(depth)
            root.left = create_deep_tree(depth - 1)
            return root
        
        p = create_deep_tree(10)
        q = create_deep_tree(10)
        
        for func in self.functions:
            assert func(p, q) is True
    
    def test_deep_trees_different(self):
        """Test deep trees with one different node"""
        def create_deep_tree(depth, diff_at=None):
            if depth == 0:
                return None
            val = depth if diff_at != depth else depth + 100
            root = TreeNode(val)
            root.left = create_deep_tree(depth - 1, diff_at)
            return root
        
        p = create_deep_tree(10)
        q = create_deep_tree(10, diff_at=5)
        
        for func in self.functions:
            assert func(p, q) is False
    
    # Performance tests
    def test_performance_large_identical_trees(self):
        """Test performance with large identical trees"""
        def create_large_tree(depth):
            if depth == 0:
                return None
            root = TreeNode(depth)
            root.left = create_large_tree(depth - 1)
            root.right = create_large_tree(depth - 1)
            return root
        
        p = create_large_tree(10)  # 2^10 - 1 = 1023 nodes
        q = create_large_tree(10)
        
        for func in self.functions:
            start_time = time.time()
            result = func(p, q)
            end_time = time.time()
            
            assert result is True
            assert end_time - start_time < 1.0  # Should complete quickly
    
    def test_performance_large_different_trees(self):
        """Test performance with large trees that differ early"""
        def create_tree_with_diff(depth, make_different=False):
            if depth == 0:
                return None
            val = 1 if not make_different else 2
            root = TreeNode(val)
            root.left = create_tree_with_diff(depth - 1, False)
            root.right = create_tree_with_diff(depth - 1, False)
            return root
        
        p = create_tree_with_diff(10, False)
        q = create_tree_with_diff(10, True)  # Root is different
        
        for func in self.functions:
            start_time = time.time()
            result = func(p, q)
            end_time = time.time()
            
            assert result is False
            assert end_time - start_time < 0.1  # Should exit early
    
    def test_performance_unbalanced_trees(self):
        """Test performance with unbalanced trees"""
        def create_unbalanced_tree(depth):
            if depth == 0:
                return None
            root = TreeNode(depth)
            root.left = create_unbalanced_tree(depth - 1)
            return root
        
        p = create_unbalanced_tree(50)
        q = create_unbalanced_tree(50)
        
        for func in self.functions:
            start_time = time.time()
            result = func(p, q)
            end_time = time.time()
            
            assert result is True
            assert end_time - start_time < 1.0
    
    # Stress tests
    def test_many_identical_comparisons(self):
        """Test many comparisons of identical trees"""
        p = TreeNode(1)
        p.left = TreeNode(2)
        p.right = TreeNode(3)
        
        q = TreeNode(1)
        q.left = TreeNode(2)
        q.right = TreeNode(3)
        
        for func in self.functions:
            start_time = time.time()
            for _ in range(1000):
                assert func(p, q) is True
            end_time = time.time()
            
            assert end_time - start_time < 1.0
    
    def test_many_different_comparisons(self):
        """Test many comparisons of different trees"""
        p = TreeNode(1)
        q = TreeNode(2)
        
        for func in self.functions:
            start_time = time.time()
            for _ in range(1000):
                assert func(p, q) is False
            end_time = time.time()
            
            assert end_time - start_time < 1.0
    
    # Algorithm-specific tests
    def test_iterative_vs_recursive_consistency(self):
        """Test that iterative and recursive solutions are consistent"""
        test_cases = [
            (None, None),
            (TreeNode(1), None),
            (None, TreeNode(1)),
            (TreeNode(1), TreeNode(1)),
            (TreeNode(1), TreeNode(2))
        ]
        
        # Add complex tree case
        p_complex = TreeNode(1)
        p_complex.left = TreeNode(2)
        p_complex.right = TreeNode(3)
        p_complex.left.left = TreeNode(4)
        
        q_complex = TreeNode(1)
        q_complex.left = TreeNode(2)
        q_complex.right = TreeNode(3)
        q_complex.left.left = TreeNode(4)
        
        test_cases.append((p_complex, q_complex))
        
        for p, q in test_cases:
            iterative_result = is_same_tree(p, q)
            recursive_result = is_same_tree_recursive(p, q)
            assert iterative_result == recursive_result
    
    def test_early_termination(self):
        """Test that algorithm terminates early on first difference"""
        # Create large trees that differ at root
        def create_large_tree(root_val):
            root = TreeNode(root_val)
            for i in range(20):
                current = root
                for j in range(i):
                    if not current.left:
                        current.left = TreeNode(j)
                    current = current.left
            return root
        
        p = create_large_tree(1)
        q = create_large_tree(2)  # Different root
        
        for func in self.functions:
            start_time = time.time()
            result = func(p, q)
            end_time = time.time()
            
            assert result is False
            assert end_time - start_time < 0.01  # Should be very fast
    
    # Edge cases for tree structure
    def test_only_left_children(self):
        """Test trees with only left children"""
        p = TreeNode(1)
        p.left = TreeNode(2)
        p.left.left = TreeNode(3)
        
        q = TreeNode(1)
        q.left = TreeNode(2)
        q.left.left = TreeNode(3)
        
        for func in self.functions:
            assert func(p, q) is True
    
    def test_only_right_children(self):
        """Test trees with only right children"""
        p = TreeNode(1)
        p.right = TreeNode(2)
        p.right.right = TreeNode(3)
        
        q = TreeNode(1)
        q.right = TreeNode(2)
        q.right.right = TreeNode(3)
        
        for func in self.functions:
            assert func(p, q) is True
    
    def test_alternating_children(self):
        """Test trees with alternating left/right children"""
        p = TreeNode(1)
        p.left = TreeNode(2)
        p.left.right = TreeNode(3)
        p.left.right.left = TreeNode(4)
        
        q = TreeNode(1)
        q.left = TreeNode(2)
        q.left.right = TreeNode(3)
        q.left.right.left = TreeNode(4)
        
        for func in self.functions:
            assert func(p, q) is True
    
    # Regression tests
    def test_duplicate_values_same_structure(self):
        """Test trees with duplicate values but same structure"""
        p = TreeNode(1)
        p.left = TreeNode(1)
        p.right = TreeNode(1)
        
        q = TreeNode(1)
        q.left = TreeNode(1)
        q.right = TreeNode(1)
        
        for func in self.functions:
            assert func(p, q) is True
    
    def test_duplicate_values_different_structure(self):
        """Test trees with duplicate values but different structure"""
        p = TreeNode(1)
        p.left = TreeNode(1)
        p.left.left = TreeNode(1)
        
        q = TreeNode(1)
        q.right = TreeNode(1)
        q.right.right = TreeNode(1)
        
        for func in self.functions:
            assert func(p, q) is False
    
    def test_symmetric_trees_identical(self):
        """Test identical symmetric trees"""
        p = TreeNode(1)
        p.left = TreeNode(2)
        p.right = TreeNode(2)
        p.left.left = TreeNode(3)
        p.left.right = TreeNode(4)
        p.right.left = TreeNode(4)
        p.right.right = TreeNode(3)
        
        q = TreeNode(1)
        q.left = TreeNode(2)
        q.right = TreeNode(2)
        q.left.left = TreeNode(3)
        q.left.right = TreeNode(4)
        q.right.left = TreeNode(4)
        q.right.right = TreeNode(3)
        
        for func in self.functions:
            assert func(p, q) is True
    
    def test_memory_efficiency(self):
        """Test that functions don't create excessive objects"""
        import gc
        
        p = TreeNode(1)
        p.left = TreeNode(2)
        p.right = TreeNode(3)
        
        q = TreeNode(1)
        q.left = TreeNode(2)
        q.right = TreeNode(3)
        
        for func in self.functions:
            gc.collect()
            initial_objects = len(gc.get_objects())
            
            result = func(p, q)
            
            gc.collect()
            final_objects = len(gc.get_objects())
            
            assert result is True
            # Should not create many new objects
            assert final_objects - initial_objects < 50
    
    def test_node_modification_safety(self):
        """Test that comparison doesn't modify original nodes"""
        p = TreeNode(1)
        p.left = TreeNode(2)
        p.right = TreeNode(3)
        
        q = TreeNode(1)
        q.left = TreeNode(2)
        q.right = TreeNode(3)
        
        # Store original values
        original_p_vals = [p.val, p.left.val, p.right.val]
        original_q_vals = [q.val, q.left.val, q.right.val]
        
        for func in self.functions:
            func(p, q)
            
            # Verify values unchanged
            assert [p.val, p.left.val, p.right.val] == original_p_vals
            assert [q.val, q.left.val, q.right.val] == original_q_vals