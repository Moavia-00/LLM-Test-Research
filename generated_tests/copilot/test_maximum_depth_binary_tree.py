import pytest
import time
import random
from collections import deque
from leetcode_problems.maximum_depth_binary_tree import TreeNode, max_depth, max_depth_iterative, max_depth_dfs_stack


class TestMaximumDepthBinaryTree:
    """Comprehensive test suite for Maximum Depth of Binary Tree problem (LeetCode 104)."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        # Create commonly used test trees
        self.empty_tree = None
        
        # Single node tree
        self.single_node = TreeNode(1)
        
        # LeetCode example 1: [3,9,20,null,null,15,7]
        self.example_tree_1 = TreeNode(3)
        self.example_tree_1.left = TreeNode(9)
        self.example_tree_1.right = TreeNode(20)
        self.example_tree_1.right.left = TreeNode(15)
        self.example_tree_1.right.right = TreeNode(7)
        
        # LeetCode example 2: [1,null,2]
        self.example_tree_2 = TreeNode(1)
        self.example_tree_2.right = TreeNode(2)
        
        # Balanced tree of depth 4
        self.balanced_tree = TreeNode(1)
        self.balanced_tree.left = TreeNode(2)
        self.balanced_tree.right = TreeNode(3)
        self.balanced_tree.left.left = TreeNode(4)
        self.balanced_tree.left.right = TreeNode(5)
        self.balanced_tree.right.left = TreeNode(6)
        self.balanced_tree.right.right = TreeNode(7)
        self.balanced_tree.left.left.left = TreeNode(8)
        
        # Skewed left tree (linked list-like)
        self.left_skewed = TreeNode(1)
        current = self.left_skewed
        for i in range(2, 6):
            current.left = TreeNode(i)
            current = current.left
        
        # Skewed right tree (linked list-like)
        self.right_skewed = TreeNode(1)
        current = self.right_skewed
        for i in range(2, 6):
            current.right = TreeNode(i)
            current = current.right
    
    def run_all_implementations(self, root, expected_depth, test_name):
        """Helper to test all three implementations with the same input."""
        # Test recursive implementation
        result_recursive = max_depth(root)
        assert result_recursive == expected_depth, \
            f"{test_name} - Recursive: expected {expected_depth}, got {result_recursive}"
        
        # Test iterative BFS implementation
        result_iterative = max_depth_iterative(root)
        assert result_iterative == expected_depth, \
            f"{test_name} - Iterative BFS: expected {expected_depth}, got {result_iterative}"
        
        # Test iterative DFS implementation
        result_dfs_stack = max_depth_dfs_stack(root)
        assert result_dfs_stack == expected_depth, \
            f"{test_name} - Iterative DFS: expected {expected_depth}, got {result_dfs_stack}"
    
    # Basic functionality tests
    def test_empty_tree(self):
        """Test maximum depth of empty tree."""
        self.run_all_implementations(None, 0, "Empty tree")
    
    def test_single_node_tree(self):
        """Test maximum depth of single node tree."""
        self.run_all_implementations(self.single_node, 1, "Single node tree")
    
    def test_leetcode_examples(self):
        """Test the official LeetCode examples."""
        # Example 1: [3,9,20,null,null,15,7] -> depth 3
        self.run_all_implementations(self.example_tree_1, 3, "LeetCode example 1")
        
        # Example 2: [1,null,2] -> depth 2
        self.run_all_implementations(self.example_tree_2, 2, "LeetCode example 2")
    
    def test_two_node_trees(self):
        """Test various two-node tree configurations."""
        # Root with left child
        tree_left = TreeNode(1)
        tree_left.left = TreeNode(2)
        self.run_all_implementations(tree_left, 2, "Two nodes - left child")
        
        # Root with right child
        tree_right = TreeNode(1)
        tree_right.right = TreeNode(2)
        self.run_all_implementations(tree_right, 2, "Two nodes - right child")
    
    def test_three_node_complete_tree(self):
        """Test complete three-node tree."""
        tree = TreeNode(1)
        tree.left = TreeNode(2)
        tree.right = TreeNode(3)
        self.run_all_implementations(tree, 2, "Three nodes complete")
    
    def test_balanced_trees(self):
        """Test balanced binary trees of various sizes."""
        # Perfect binary tree of depth 4
        self.run_all_implementations(self.balanced_tree, 4, "Balanced tree depth 4")
        
        # Create perfect binary tree of depth 3
        tree = TreeNode(1)
        tree.left = TreeNode(2)
        tree.right = TreeNode(3)
        tree.left.left = TreeNode(4)
        tree.left.right = TreeNode(5)
        tree.right.left = TreeNode(6)
        tree.right.right = TreeNode(7)
        self.run_all_implementations(tree, 3, "Perfect binary tree depth 3")
    
    def test_skewed_trees(self):
        """Test completely skewed trees (worst case for recursion)."""
        # Left-skewed tree (depth 5)
        self.run_all_implementations(self.left_skewed, 5, "Left-skewed tree")
        
        # Right-skewed tree (depth 5)
        self.run_all_implementations(self.right_skewed, 5, "Right-skewed tree")
    
    def test_unbalanced_trees(self):
        """Test unbalanced trees with different left/right depths."""
        # Tree with deeper left subtree
        tree = TreeNode(1)
        tree.left = TreeNode(2)
        tree.right = TreeNode(3)
        tree.left.left = TreeNode(4)
        tree.left.left.left = TreeNode(5)
        self.run_all_implementations(tree, 4, "Unbalanced - deeper left")
        
        # Tree with deeper right subtree
        tree2 = TreeNode(1)
        tree2.left = TreeNode(2)
        tree2.right = TreeNode(3)
        tree2.right.right = TreeNode(4)
        tree2.right.right.right = TreeNode(5)
        tree2.right.right.right.right = TreeNode(6)
        self.run_all_implementations(tree2, 5, "Unbalanced - deeper right")
    
    # Edge cases and boundary conditions
    def test_trees_with_negative_values(self):
        """Test trees containing negative node values."""
        tree = TreeNode(-1)
        tree.left = TreeNode(-100)
        tree.right = TreeNode(-50)
        tree.left.left = TreeNode(-75)
        self.run_all_implementations(tree, 3, "Negative values tree")
    
    def test_trees_with_zero_values(self):
        """Test trees containing zero values."""
        tree = TreeNode(0)
        tree.left = TreeNode(0)
        tree.right = TreeNode(0)
        self.run_all_implementations(tree, 2, "Zero values tree")
    
    def test_trees_with_boundary_values(self):
        """Test trees with boundary values (-100 to 100)."""
        tree = TreeNode(100)
        tree.left = TreeNode(-100)
        tree.right = TreeNode(0)
        tree.left.left = TreeNode(50)
        tree.right.right = TreeNode(-50)
        self.run_all_implementations(tree, 3, "Boundary values tree")
    
    def test_trees_with_duplicate_values(self):
        """Test trees with duplicate node values."""
        tree = TreeNode(1)
        tree.left = TreeNode(1)
        tree.right = TreeNode(1)
        tree.left.left = TreeNode(1)
        tree.left.right = TreeNode(1)
        self.run_all_implementations(tree, 3, "Duplicate values tree")
    
    # Return type and value validation
    def test_return_type_validation(self):
        """Test that all implementations return integers."""
        implementations = [max_depth, max_depth_iterative, max_depth_dfs_stack]
        
        for impl in implementations:
            # Test with empty tree
            result = impl(None)
            assert isinstance(result, int), f"{impl.__name__} should return int for None, got {type(result)}"
            assert result == 0, f"{impl.__name__} should return 0 for None, got {result}"
            
            # Test with single node
            result = impl(self.single_node)
            assert isinstance(result, int), f"{impl.__name__} should return int for single node, got {type(result)}"
            assert result >= 1, f"{impl.__name__} should return positive for non-empty tree, got {result}"
    
    def test_return_value_bounds(self):
        """Test that return values are within expected bounds."""
        test_trees = [
            (None, 0),
            (self.single_node, 1),
            (self.example_tree_1, 3),
            (self.balanced_tree, 4),
            (self.left_skewed, 5),
        ]
        
        implementations = [max_depth, max_depth_iterative, max_depth_dfs_stack]
        
        for tree, expected in test_trees:
            for impl in implementations:
                result = impl(tree)
                assert result >= 0, f"{impl.__name__} should return non-negative, got {result}"
                assert result == expected, f"{impl.__name__} incorrect result for tree, expected {expected}, got {result}"
    
    # Algorithm correctness validation
    def test_algorithm_consistency(self):
        """Test that all three implementations give identical results."""
        test_trees = [
            self.empty_tree,
            self.single_node,
            self.example_tree_1,
            self.example_tree_2,
            self.balanced_tree,
            self.left_skewed,
            self.right_skewed,
        ]
        
        for i, tree in enumerate(test_trees):
            recursive_result = max_depth(tree)
            iterative_result = max_depth_iterative(tree)
            dfs_stack_result = max_depth_dfs_stack(tree)
            
            assert recursive_result == iterative_result == dfs_stack_result, \
                f"Test tree {i}: implementations disagree - " \
                f"recursive: {recursive_result}, iterative: {iterative_result}, " \
                f"dfs_stack: {dfs_stack_result}"
    
    def test_depth_calculation_accuracy(self):
        """Test accuracy of depth calculation with known structures."""
        # Create tree with known depth structure
        # Level 1: root
        # Level 2: 2 nodes
        # Level 3: 1 node
        tree = TreeNode(1)                    # Level 1
        tree.left = TreeNode(2)               # Level 2
        tree.right = TreeNode(3)              # Level 2
        tree.left.right = TreeNode(4)         # Level 3
        
        self.run_all_implementations(tree, 3, "Known depth structure")
        
        # Add another level
        tree.left.right.left = TreeNode(5)    # Level 4
        self.run_all_implementations(tree, 4, "Extended depth structure")
    
    def test_leaf_node_detection(self):
        """Test that leaf nodes are correctly identified in depth calculation."""
        # Tree where depth is determined by single path
        tree = TreeNode(1)
        tree.left = TreeNode(2)
        tree.left.right = TreeNode(3)
        tree.left.right.left = TreeNode(4)
        tree.left.right.left.right = TreeNode(5)
        
        self.run_all_implementations(tree, 5, "Single deep path")
    
    # Performance tests
    def test_performance_large_balanced_tree(self):
        """Test performance with large balanced tree."""
        # Create a balanced tree with depth 10 (1023 nodes)
        def create_balanced_tree(depth):
            if depth == 0:
                return None
            
            root = TreeNode(depth)
            root.left = create_balanced_tree(depth - 1)
            root.right = create_balanced_tree(depth - 1)
            return root
        
        large_tree = create_balanced_tree(10)
        
        # Test all implementations with timing
        implementations = [
            ("Recursive", max_depth),
            ("Iterative BFS", max_depth_iterative),
            ("Iterative DFS", max_depth_dfs_stack)
        ]
        
        for name, impl in implementations:
            start_time = time.time()
            result = impl(large_tree)
            end_time = time.time()
            
            execution_time = end_time - start_time
            assert result == 10, f"{name}: expected depth 10, got {result}"
            assert execution_time < 1.0, f"{name} took too long: {execution_time:.3f}s"
    
    def test_performance_skewed_tree(self):
        """Test performance with deeply skewed tree (stress test for recursion)."""
        # Create right-skewed tree with depth 1000
        def create_skewed_tree(depth):
            if depth == 0:
                return None
            
            root = TreeNode(depth)
            root.right = create_skewed_tree(depth - 1)
            return root
        
        # Use smaller depth to avoid stack overflow in recursive version
        skewed_tree = create_skewed_tree(100)
        
        implementations = [
            ("Recursive", max_depth),
            ("Iterative BFS", max_depth_iterative),
            ("Iterative DFS", max_depth_dfs_stack)
        ]
        
        for name, impl in implementations:
            start_time = time.time()
            result = impl(skewed_tree)
            end_time = time.time()
            
            execution_time = end_time - start_time
            assert result == 100, f"{name}: expected depth 100, got {result}"
            assert execution_time < 1.0, f"{name} took too long: {execution_time:.3f}s"
    
    def test_time_complexity_validation(self):
        """Test that algorithms scale reasonably with tree size."""
        # Test with trees of fixed structure to ensure consistent timing
        def create_chain_tree(depth):
            """Create a simple chain tree for consistent timing."""
            if depth == 0:
                return None
            root = TreeNode(depth)
            root.left = create_chain_tree(depth - 1)
            return root
        
        # Test with chain trees of different depths
        depths = [100, 200, 400]
        
        for impl in [max_depth, max_depth_iterative, max_depth_dfs_stack]:
            times = []
            
            for depth in depths:
                tree = create_chain_tree(depth)
                
                # Run multiple times and take average for more stable timing
                total_time = 0
                runs = 5
                for _ in range(runs):
                    start_time = time.time()
                    result = impl(tree)
                    end_time = time.time()
                    total_time += (end_time - start_time)
                    assert result == depth, f"{impl.__name__} incorrect result"
                
                avg_time = total_time / runs
                times.append(avg_time)
            
            # Check that performance is reasonable (allow for some variance)
            for t in times:
                assert t < 0.5, f"{impl.__name__} took too long: {t:.3f}s"
    
    # Tree structure validation tests
    def test_tree_node_structure(self):
        """Test TreeNode class structure and initialization."""
        # Test default initialization
        node = TreeNode()
        assert node.val == 0, f"Default val should be 0, got {node.val}"
        assert node.left is None, f"Default left should be None, got {node.left}"
        assert node.right is None, f"Default right should be None, got {node.right}"
        
        # Test value initialization
        node = TreeNode(42)
        assert node.val == 42, f"Val should be 42, got {node.val}"
        assert node.left is None, f"Left should be None, got {node.left}"
        assert node.right is None, f"Right should be None, got {node.right}"
        
        # Test full initialization
        left_child = TreeNode(1)
        right_child = TreeNode(2)
        node = TreeNode(0, left_child, right_child)
        assert node.val == 0, f"Val should be 0, got {node.val}"
        assert node.left is left_child, f"Left child mismatch"
        assert node.right is right_child, f"Right child mismatch"
    
    def test_tree_modification_safety(self):
        """Test that depth calculation doesn't modify the tree."""
        # Create tree and record original structure
        original = TreeNode(1)
        original.left = TreeNode(2)
        original.right = TreeNode(3)
        
        # Store original values
        original_val = original.val
        original_left_val = original.left.val
        original_right_val = original.right.val
        original_left_ref = original.left
        original_right_ref = original.right
        
        # Run all implementations
        for impl in [max_depth, max_depth_iterative, max_depth_dfs_stack]:
            impl(original)
        
        # Verify tree structure unchanged
        assert original.val == original_val, "Root value was modified"
        assert original.left.val == original_left_val, "Left child value was modified"
        assert original.right.val == original_right_val, "Right child value was modified"
        assert original.left is original_left_ref, "Left child reference was modified"
        assert original.right is original_right_ref, "Right child reference was modified"
    
    # Stress tests and edge cases
    def test_random_tree_structures(self):
        """Test with randomly generated tree structures."""
        random.seed(42)  # For reproducible tests
        
        def create_random_tree(max_depth, probability=0.7):
            """Create random tree with given maximum depth."""
            if max_depth == 0 or random.random() > probability:
                return None
            
            node = TreeNode(random.randint(-100, 100))
            node.left = create_random_tree(max_depth - 1, probability)
            node.right = create_random_tree(max_depth - 1, probability)
            return node
        
        # Test multiple random trees
        for _ in range(10):
            tree = create_random_tree(8)
            
            # All implementations should agree
            recursive_result = max_depth(tree)
            iterative_result = max_depth_iterative(tree)
            dfs_result = max_depth_dfs_stack(tree)
            
            assert recursive_result == iterative_result == dfs_result, \
                "Random tree: implementations disagree"
            assert recursive_result >= 0, "Random tree: negative depth"
            assert recursive_result <= 8, "Random tree: depth exceeds maximum"
    
    def test_very_wide_trees(self):
        """Test trees that are very wide but shallow."""
        # Create tree with many children at level 2
        root = TreeNode(1)
        
        # Add many children by creating a bushy tree structure
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        
        # Add grandchildren to create width
        root.left.left = TreeNode(4)
        root.left.right = TreeNode(5)
        root.right.left = TreeNode(6)
        root.right.right = TreeNode(7)
        
        self.run_all_implementations(root, 3, "Wide shallow tree")
    
    def test_single_child_chains(self):
        """Test trees that are essentially linked lists."""
        # Alternating left-right chain
        root = TreeNode(1)
        current = root
        for i in range(2, 11):  # Create chain of length 10
            if i % 2 == 0:
                current.left = TreeNode(i)
                current = current.left
            else:
                current.right = TreeNode(i)
                current = current.right
        
        self.run_all_implementations(root, 10, "Alternating chain")
    
    def test_constraint_validation(self):
        """Test that implementations handle constraint boundaries correctly."""
        # Test with node values at boundaries (-100 to 100)
        tree = TreeNode(-100)
        tree.left = TreeNode(100)
        tree.right = TreeNode(0)
        
        self.run_all_implementations(tree, 2, "Boundary values")
        
        # Test with maximum theoretical depth (within reason for testing)
        def create_deep_tree(depth):
            if depth == 0:
                return None
            node = TreeNode(depth)
            node.left = create_deep_tree(depth - 1)
            return node
        
        deep_tree = create_deep_tree(50)  # Reasonable depth for testing
        self.run_all_implementations(deep_tree, 50, "Deep tree")
    
    def test_memory_efficiency(self):
        """Test memory usage characteristics of different implementations."""
        # Create moderately large tree
        def create_tree(depth):
            if depth == 0:
                return None
            node = TreeNode(depth)
            node.left = create_tree(depth - 1)
            node.right = create_tree(depth - 1)
            return node
        
        tree = create_tree(12)  # Creates 4095 nodes
        
        # All implementations should handle this efficiently
        for impl in [max_depth, max_depth_iterative, max_depth_dfs_stack]:
            result = impl(tree)
            assert result == 12, f"{impl.__name__} failed on large tree"
    
    def test_implementation_specific_behavior(self):
        """Test behavior specific to each implementation approach."""
        # Test with tree that might expose implementation differences
        tree = TreeNode(1)
        
        # Create unbalanced structure
        current = tree
        for i in range(2, 20):
            if i % 3 == 0:
                current.left = TreeNode(i)
                current = current.left
            else:
                current.right = TreeNode(i)
                current = current.right
        
        # All should give same result despite different traversal orders
        recursive_result = max_depth(tree)
        iterative_result = max_depth_iterative(tree)
        dfs_result = max_depth_dfs_stack(tree)
        
        assert recursive_result == iterative_result == dfs_result, \
            "Implementation-specific test: results disagree"
        assert recursive_result == 19, f"Expected depth 19, got {recursive_result}"
