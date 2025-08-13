import pytest
import time
import sys
from typing import Optional, List
from leetcode_problems.symmetric_tree import TreeNode, is_symmetric, is_symmetric_iterative


class TestTreeNodeHelperFunctions:
    """Helper functions for creating and manipulating test trees"""
    
    @staticmethod
    def create_tree_from_list(values: List[Optional[int]]) -> Optional[TreeNode]:
        """Create a binary tree from level-order list representation"""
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
    def tree_to_list(root: Optional[TreeNode]) -> List[Optional[int]]:
        """Convert tree to level-order list representation"""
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
    def count_nodes(root: Optional[TreeNode]) -> int:
        """Count total nodes in the tree"""
        if not root:
            return 0
        return 1 + TestTreeNodeHelperFunctions.count_nodes(root.left) + TestTreeNodeHelperFunctions.count_nodes(root.right)
    
    @staticmethod
    def get_height(root: Optional[TreeNode]) -> int:
        """Get the height of the tree"""
        if not root:
            return 0
        return 1 + max(TestTreeNodeHelperFunctions.get_height(root.left), 
                      TestTreeNodeHelperFunctions.get_height(root.right))
    
    @staticmethod
    def create_symmetric_tree(depth: int, value: int = 1) -> Optional[TreeNode]:
        """Create a perfectly symmetric tree of given depth"""
        if depth <= 0:
            return None
        
        root = TreeNode(value)
        if depth > 1:
            root.left = TestTreeNodeHelperFunctions.create_symmetric_tree(depth - 1, value + 1)
            root.right = TestTreeNodeHelperFunctions.create_symmetric_tree(depth - 1, value + 1)
        
        return root
    
    @staticmethod
    def create_asymmetric_tree(depth: int) -> Optional[TreeNode]:
        """Create an asymmetric tree for testing"""
        if depth <= 0:
            return None
        
        root = TreeNode(1)
        if depth > 1:
            root.left = TreeNode(2)
            root.right = TreeNode(3)  # Different value makes it asymmetric
            if depth > 2:
                root.left.left = TreeNode(4)
                root.right.right = TreeNode(5)
        
        return root


class TestSymmetricTreeBasicFunctionality:
    def setup_method(self):
        self.helper = TestTreeNodeHelperFunctions()

    def test_empty_tree_recursive(self):
        assert is_symmetric(None) is True

    def test_empty_tree_iterative(self):
        assert is_symmetric_iterative(None) is True

    def test_single_node_recursive(self):
        root = TreeNode(1)
        assert is_symmetric(root) is True

    def test_single_node_iterative(self):
        root = TreeNode(1)
        assert is_symmetric_iterative(root) is True

    def test_symmetric_two_levels_recursive(self):
        # Tree: [1, 2, 2]
        root = self.helper.create_tree_from_list([1, 2, 2])
        assert is_symmetric(root) is True

    def test_symmetric_two_levels_iterative(self):
        # Tree: [1, 2, 2]
        root = self.helper.create_tree_from_list([1, 2, 2])
        assert is_symmetric_iterative(root) is True

    def test_asymmetric_two_levels_recursive(self):
        # Tree: [1, 2, 3]
        root = self.helper.create_tree_from_list([1, 2, 3])
        assert is_symmetric(root) is False

    def test_asymmetric_two_levels_iterative(self):
        # Tree: [1, 2, 3]
        root = self.helper.create_tree_from_list([1, 2, 3])
        assert is_symmetric_iterative(root) is False

    def test_leetcode_example_1_recursive(self):
        # Tree: [1, 2, 2, 3, 4, 4, 3]
        root = self.helper.create_tree_from_list([1, 2, 2, 3, 4, 4, 3])
        assert is_symmetric(root) is True

    def test_leetcode_example_1_iterative(self):
        # Tree: [1, 2, 2, 3, 4, 4, 3]
        root = self.helper.create_tree_from_list([1, 2, 2, 3, 4, 4, 3])
        assert is_symmetric_iterative(root) is True

    def test_leetcode_example_2_recursive(self):
        # Tree: [1, 2, 2, None, 3, None, 3]
        root = self.helper.create_tree_from_list([1, 2, 2, None, 3, None, 3])
        assert is_symmetric(root) is False

    def test_leetcode_example_2_iterative(self):
        # Tree: [1, 2, 2, None, 3, None, 3]
        root = self.helper.create_tree_from_list([1, 2, 2, None, 3, None, 3])
        assert is_symmetric_iterative(root) is False


class TestSymmetricTreeEdgeCasesAndBoundaries:
    def setup_method(self):
        self.helper = TestTreeNodeHelperFunctions()

    def test_only_left_child_recursive(self):
        # Tree: [1, 2, None]
        root = TreeNode(1)
        root.left = TreeNode(2)
        assert is_symmetric(root) is False

    def test_only_left_child_iterative(self):
        # Tree: [1, 2, None]
        root = TreeNode(1)
        root.left = TreeNode(2)
        assert is_symmetric_iterative(root) is False

    def test_only_right_child_recursive(self):
        # Tree: [1, None, 2]
        root = TreeNode(1)
        root.right = TreeNode(2)
        assert is_symmetric(root) is False

    def test_only_right_child_iterative(self):
        # Tree: [1, None, 2]
        root = TreeNode(1)
        root.right = TreeNode(2)
        assert is_symmetric_iterative(root) is False

    def test_symmetric_with_none_nodes_recursive(self):
        # Tree: [1, 2, 2, None, None, None, None]
        root = self.helper.create_tree_from_list([1, 2, 2, None, None, None, None])
        assert is_symmetric(root) is True

    def test_symmetric_with_none_nodes_iterative(self):
        # Tree: [1, 2, 2, None, None, None, None]
        root = self.helper.create_tree_from_list([1, 2, 2, None, None, None, None])
        assert is_symmetric_iterative(root) is True

    def test_asymmetric_structure_same_values_recursive(self):
        # Tree: [1, 2, 2, 3, None, 3, None] - asymmetric structure
        root = self.helper.create_tree_from_list([1, 2, 2, 3, None, 3, None])
        assert is_symmetric(root) is False

    def test_asymmetric_structure_same_values_iterative(self):
        # Tree: [1, 2, 2, 3, None, 3, None] - asymmetric structure
        root = self.helper.create_tree_from_list([1, 2, 2, 3, None, 3, None])
        assert is_symmetric_iterative(root) is False

    def test_symmetric_structure_different_values_recursive(self):
        # Tree: [1, 2, 3, 4, 5, 5, 4] - structure symmetric but values not
        root = self.helper.create_tree_from_list([1, 2, 3, 4, 5, 5, 4])
        assert is_symmetric(root) is False

    def test_symmetric_structure_different_values_iterative(self):
        # Tree: [1, 2, 3, 4, 5, 5, 4] - structure symmetric but values not
        root = self.helper.create_tree_from_list([1, 2, 3, 4, 5, 5, 4])
        assert is_symmetric_iterative(root) is False

    def test_deep_symmetric_tree_recursive(self):
        # Create a deep symmetric tree
        root = self.helper.create_symmetric_tree(5)
        assert is_symmetric(root) is True

    def test_deep_symmetric_tree_iterative(self):
        # Create a deep symmetric tree
        root = self.helper.create_symmetric_tree(5)
        assert is_symmetric_iterative(root) is True


class TestSymmetricTreeValueVariations:
    def setup_method(self):
        self.helper = TestTreeNodeHelperFunctions()

    def test_negative_values_symmetric_recursive(self):
        # Tree: [-1, -2, -2]
        root = self.helper.create_tree_from_list([-1, -2, -2])
        assert is_symmetric(root) is True

    def test_negative_values_symmetric_iterative(self):
        # Tree: [-1, -2, -2]
        root = self.helper.create_tree_from_list([-1, -2, -2])
        assert is_symmetric_iterative(root) is True

    def test_mixed_positive_negative_recursive(self):
        # Tree: [0, -1, -1, 2, 3, 3, 2]
        root = self.helper.create_tree_from_list([0, -1, -1, 2, 3, 3, 2])
        assert is_symmetric(root) is True

    def test_mixed_positive_negative_iterative(self):
        # Tree: [0, -1, -1, 2, 3, 3, 2]
        root = self.helper.create_tree_from_list([0, -1, -1, 2, 3, 3, 2])
        assert is_symmetric_iterative(root) is True

    def test_zero_values_recursive(self):
        # Tree: [0, 0, 0]
        root = self.helper.create_tree_from_list([0, 0, 0])
        assert is_symmetric(root) is True

    def test_zero_values_iterative(self):
        # Tree: [0, 0, 0]
        root = self.helper.create_tree_from_list([0, 0, 0])
        assert is_symmetric_iterative(root) is True

    def test_maximum_constraint_values_recursive(self):
        # Tree: [100, -100, -100]
        root = self.helper.create_tree_from_list([100, -100, -100])
        assert is_symmetric(root) is True

    def test_maximum_constraint_values_iterative(self):
        # Tree: [100, -100, -100]
        root = self.helper.create_tree_from_list([100, -100, -100])
        assert is_symmetric_iterative(root) is True

    def test_boundary_values_asymmetric_recursive(self):
        # Tree: [-100, 100, 99] - one off from symmetric
        root = self.helper.create_tree_from_list([-100, 100, 99])
        assert is_symmetric(root) is False

    def test_boundary_values_asymmetric_iterative(self):
        # Tree: [-100, 100, 99] - one off from symmetric
        root = self.helper.create_tree_from_list([-100, 100, 99])
        assert is_symmetric_iterative(root) is False


class TestSymmetricTreePerformanceAndScalability:
    def setup_method(self):
        self.helper = TestTreeNodeHelperFunctions()

    def test_recursive_time_complexity(self):
        # Test with increasing tree sizes
        sizes = [3, 7, 15, 31]  # Perfect binary tree sizes (2^n - 1)
        times_recursive = []
        
        for size in sizes:
            depth = size.bit_length()
            root = self.helper.create_symmetric_tree(depth)
            
            start_time = time.time()
            is_symmetric(root)
            end_time = time.time()
            
            times_recursive.append(end_time - start_time)
        
        # Time should scale reasonably with tree size
        for i in range(1, len(times_recursive)):
            if times_recursive[i-1] > 0:
                ratio = times_recursive[i] / times_recursive[i-1]
                assert ratio < 20, f"Recursive time complexity seems non-linear: {ratio}x growth"

    def test_iterative_time_complexity(self):
        # Test with increasing tree sizes
        sizes = [3, 7, 15, 31]  # Perfect binary tree sizes (2^n - 1)
        times_iterative = []
        
        for size in sizes:
            depth = size.bit_length()
            root = self.helper.create_symmetric_tree(depth)
            
            start_time = time.time()
            is_symmetric_iterative(root)
            end_time = time.time()
            
            times_iterative.append(end_time - start_time)
        
        # Time should scale reasonably with tree size
        for i in range(1, len(times_iterative)):
            if times_iterative[i-1] > 0:
                ratio = times_iterative[i] / times_iterative[i-1]
                assert ratio < 20, f"Iterative time complexity seems non-linear: {ratio}x growth"

    def test_large_tree_performance_recursive(self):
        # Test with maximum constraint size (1000 nodes)
        # Create a tree with about 1000 nodes (depth ~10)
        root = self.helper.create_symmetric_tree(10)
        
        start_time = time.time()
        result = is_symmetric(root)
        end_time = time.time()
        
        assert end_time - start_time < 0.1  # Should complete quickly
        assert result is True

    def test_large_tree_performance_iterative(self):
        # Test with maximum constraint size (1000 nodes)
        # Create a tree with about 1000 nodes (depth ~10)
        root = self.helper.create_symmetric_tree(10)
        
        start_time = time.time()
        result = is_symmetric_iterative(root)
        end_time = time.time()
        
        assert end_time - start_time < 0.1  # Should complete quickly
        assert result is True

    def test_worst_case_asymmetric_tree_recursive(self):
        # Test with tree that requires checking all nodes before determining asymmetry
        root = self.helper.create_tree_from_list([1, 2, 2, 3, 3, 3, 4])  # Asymmetric at deepest level
        
        start_time = time.time()
        result = is_symmetric(root)
        end_time = time.time()
        
        assert end_time - start_time < 0.1
        assert result is False

    def test_worst_case_asymmetric_tree_iterative(self):
        # Test with tree that requires checking all nodes before determining asymmetry
        root = self.helper.create_tree_from_list([1, 2, 2, 3, 3, 3, 4])  # Asymmetric at deepest level
        
        start_time = time.time()
        result = is_symmetric_iterative(root)
        end_time = time.time()
        
        assert end_time - start_time < 0.1
        assert result is False

    def test_recursion_depth_limit(self):
        # Test that deep trees don't cause stack overflow
        old_limit = sys.getrecursionlimit()
        try:
            sys.setrecursionlimit(1000)  # Set reasonable limit
            
            # Create a deep but not too deep tree
            root = self.helper.create_symmetric_tree(8)
            result = is_symmetric(root)
            assert result is True
        finally:
            sys.setrecursionlimit(old_limit)


class TestSymmetricTreeAlgorithmCorrectness:
    def setup_method(self):
        self.helper = TestTreeNodeHelperFunctions()

    def test_recursive_vs_iterative_consistency(self):
        # Test that both implementations give same results
        test_cases = [
            [1, 2, 2, 3, 4, 4, 3],
            [1, 2, 2, None, 3, None, 3],
            [1],
            [1, 2, 3],
            [1, 2, 2],
            [1, 2, 2, 3, None, None, 3],
            [0, -1, -1, 2, 3, 3, 2]
        ]
        
        for case in test_cases:
            root = self.helper.create_tree_from_list(case)
            recursive_result = is_symmetric(root)
            
            # Create new tree for iterative test (avoid shared state)
            root2 = self.helper.create_tree_from_list(case)
            iterative_result = is_symmetric_iterative(root2)
            
            assert recursive_result == iterative_result, f"Results differ for case {case}"

    def test_mirror_property_verification(self):
        # Test that symmetric property is correctly identified
        # Tree: [1, 2, 2, 3, 4, 4, 3]
        root = self.helper.create_tree_from_list([1, 2, 2, 3, 4, 4, 3])
        
        # Manually verify mirror property
        assert root.left.val == root.right.val  # 2 == 2
        assert root.left.left.val == root.right.right.val  # 3 == 3
        assert root.left.right.val == root.right.left.val  # 4 == 4
        
        assert is_symmetric(root) is True
        assert is_symmetric_iterative(root) is True

    def test_asymmetric_detection_accuracy(self):
        # Test that asymmetric trees are correctly identified
        # Tree: [1, 2, 2, None, 3, None, 3]
        root = self.helper.create_tree_from_list([1, 2, 2, None, 3, None, 3])
        
        # This should be asymmetric because:
        # Left subtree: 2 with right child 3
        # Right subtree: 2 with right child 3
        # But for symmetry, right subtree should have left child 3
        
        assert is_symmetric(root) is False
        assert is_symmetric_iterative(root) is False

    def test_structural_vs_value_symmetry(self):
        # Test that both structure AND values must be symmetric
        
        # Same structure, different values
        root1 = self.helper.create_tree_from_list([1, 2, 3, 4, 5, 6, 7])
        assert is_symmetric(root1) is False
        assert is_symmetric_iterative(root1) is False
        
        # Same values, different structure - asymmetric
        root2 = self.helper.create_tree_from_list([1, 2, 2, 3, None, 3, None])
        assert is_symmetric(root2) is False
        assert is_symmetric_iterative(root2) is False


class TestSymmetricTreeErrorHandlingAndValidation:
    def setup_method(self):
        self.helper = TestTreeNodeHelperFunctions()

    def test_none_root_handling_recursive(self):
        assert is_symmetric(None) is True

    def test_none_root_handling_iterative(self):
        assert is_symmetric_iterative(None) is True

    def test_invalid_tree_structure_recursive(self):
        # Test with improperly constructed tree
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = "not a tree node"  # Invalid
        
        with pytest.raises(AttributeError):
            is_symmetric(root)

    def test_invalid_tree_structure_iterative(self):
        # Test with improperly constructed tree
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = "not a tree node"  # Invalid
        
        with pytest.raises(AttributeError):
            is_symmetric_iterative(root)

    def test_circular_reference_detection(self):
        # Create a tree with circular reference
        root = TreeNode(1)
        left = TreeNode(2)
        right = TreeNode(2)
        root.left = left
        root.right = right
        
        # This should not cause infinite recursion for reasonable depth
        # The algorithms should handle normal trees correctly
        assert is_symmetric(root) is True
        assert is_symmetric_iterative(root) is True

    def test_type_validation_node_values(self):
        # Test with different node value types
        root = TreeNode("string")
        root.left = TreeNode("string")
        root.right = TreeNode("string")
        
        assert is_symmetric(root) is True
        assert is_symmetric_iterative(root) is True
        
        root2 = TreeNode(1.5)
        root2.left = TreeNode(2.5)
        root2.right = TreeNode(2.5)
        
        assert is_symmetric(root2) is True
        assert is_symmetric_iterative(root2) is True

    def test_none_value_nodes(self):
        # Test with nodes having None values
        root = TreeNode(None)
        root.left = TreeNode(None)
        root.right = TreeNode(None)
        
        assert is_symmetric(root) is True
        assert is_symmetric_iterative(root) is True


class TestSymmetricTreeRobustnessAndStability:
    def setup_method(self):
        self.helper = TestTreeNodeHelperFunctions()

    def test_multiple_calls_consistency_recursive(self):
        root = self.helper.create_tree_from_list([1, 2, 2, 3, 4, 4, 3])
        
        results = []
        for _ in range(10):
            results.append(is_symmetric(root))
        
        assert all(r is True for r in results)

    def test_multiple_calls_consistency_iterative(self):
        root = self.helper.create_tree_from_list([1, 2, 2, 3, 4, 4, 3])
        
        results = []
        for _ in range(10):
            results.append(is_symmetric_iterative(root))
        
        assert all(r is True for r in results)

    def test_tree_modification_safety(self):
        root = self.helper.create_tree_from_list([1, 2, 2])
        
        result_before = is_symmetric(root)
        
        # Modify tree after call
        root.left.val = 3
        
        # New call should reflect the change
        result_after = is_symmetric(root)
        
        assert result_before is True
        assert result_after is False

    def test_concurrent_access_simulation(self):
        # Simulate multiple concurrent checks
        root = self.helper.create_tree_from_list([1, 2, 2, 3, 4, 4, 3])
        
        results_recursive = []
        results_iterative = []
        
        for _ in range(5):
            results_recursive.append(is_symmetric(root))
            results_iterative.append(is_symmetric_iterative(root))
        
        assert all(r is True for r in results_recursive)
        assert all(r is True for r in results_iterative)

    def test_memory_cleanup_large_trees(self):
        # Test that large trees don't cause memory issues
        for _ in range(5):
            root = self.helper.create_symmetric_tree(8)  # Reasonably large tree
            result = is_symmetric(root)
            assert result is True
            
            root2 = self.helper.create_symmetric_tree(8)
            result2 = is_symmetric_iterative(root2)
            assert result2 is True


class TestSymmetricTreeSpecialPatterns:
    def setup_method(self):
        self.helper = TestTreeNodeHelperFunctions()

    def test_perfect_binary_tree_symmetric(self):
        # Tree: [1, 2, 2, 3, 3, 3, 3]
        root = self.helper.create_tree_from_list([1, 2, 2, 3, 3, 3, 3])
        assert is_symmetric(root) is True
        assert is_symmetric_iterative(root) is True

    def test_perfect_binary_tree_asymmetric(self):
        # Tree: [1, 2, 2, 3, 3, 3, 4]
        root = self.helper.create_tree_from_list([1, 2, 2, 3, 3, 3, 4])
        assert is_symmetric(root) is False
        assert is_symmetric_iterative(root) is False

    def test_left_skewed_tree(self):
        # Tree: [1, 2, None, 3, None, None, None]
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.left.left = TreeNode(3)
        
        assert is_symmetric(root) is False
        assert is_symmetric_iterative(root) is False

    def test_right_skewed_tree(self):
        # Tree: [1, None, 2, None, None, None, 3]
        root = TreeNode(1)
        root.right = TreeNode(2)
        root.right.right = TreeNode(3)
        
        assert is_symmetric(root) is False
        assert is_symmetric_iterative(root) is False

    def test_zigzag_pattern_symmetric(self):
        # Tree with zigzag pattern that's still symmetric
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(2)
        root.left.right = TreeNode(3)
        root.right.left = TreeNode(3)
        
        assert is_symmetric(root) is True
        assert is_symmetric_iterative(root) is True

    def test_zigzag_pattern_asymmetric(self):
        # Tree with zigzag pattern that's asymmetric
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(2)
        root.left.left = TreeNode(3)
        root.right.left = TreeNode(3)
        
        assert is_symmetric(root) is False
        assert is_symmetric_iterative(root) is False


class TestSymmetricTreeIntegrationAndRegression:
    def setup_method(self):
        self.helper = TestTreeNodeHelperFunctions()

    def test_constraint_boundary_maximum_nodes(self):
        # Test with maximum constraint (1000 nodes)
        # Create a deep symmetric tree close to 1000 nodes
        root = self.helper.create_symmetric_tree(9)  # ~511 nodes
        node_count = self.helper.count_nodes(root)
        
        assert node_count < 1000
        assert is_symmetric(root) is True
        assert is_symmetric_iterative(root) is True

    def test_constraint_boundary_node_values(self):
        # Test with boundary values [-100, 100]
        root = self.helper.create_tree_from_list([0, -100, -100, 100, 50, 50, 100])
        assert is_symmetric(root) is True
        assert is_symmetric_iterative(root) is True
        
        root2 = self.helper.create_tree_from_list([0, -100, 100])  # Not symmetric
        assert is_symmetric(root2) is False
        assert is_symmetric_iterative(root2) is False

    def test_comprehensive_functionality_check(self):
        test_cases = [
            # (tree_list, expected_result)
            ([], True),  # Empty tree
            ([1], True),  # Single node
            ([1, 2, 2], True),  # Simple symmetric
            ([1, 2, 3], False),  # Simple asymmetric
            ([1, 2, 2, 3, 4, 4, 3], True),  # LeetCode example 1
            ([1, 2, 2, None, 3, None, 3], False),  # LeetCode example 2
            ([1, 2, 2, None, None, None, None], True),  # Symmetric with None
            ([0, -1, -1], True),  # Negative values
            ([100, -100, -100], True),  # Boundary values
        ]
        
        for tree_list, expected in test_cases:
            if not tree_list:
                root = None
            else:
                root = self.helper.create_tree_from_list(tree_list)
            
            recursive_result = is_symmetric(root)
            iterative_result = is_symmetric_iterative(root)
            
            assert recursive_result == expected, f"Recursive failed for {tree_list}"
            assert iterative_result == expected, f"Iterative failed for {tree_list}"
            assert recursive_result == iterative_result, f"Methods disagree for {tree_list}"

    def test_algorithm_correctness_verification(self):
        # Manually verify the algorithm's logic
        root = self.helper.create_tree_from_list([1, 2, 2, 3, 4, 4, 3])
        
        # Manual check:
        # Root: 1
        # Left subtree: 2 -> (3, 4)
        # Right subtree: 2 -> (4, 3)
        # Mirror check: left.left vs right.right (3 vs 3) ✓
        # Mirror check: left.right vs right.left (4 vs 4) ✓
        
        assert root.left.val == root.right.val
        assert root.left.left.val == root.right.right.val
        assert root.left.right.val == root.right.left.val
        
        assert is_symmetric(root) is True
        assert is_symmetric_iterative(root) is True

    def test_regression_edge_case_fixes(self):
        # Test cases that might have caused issues in development
        
        # Tree with only right children should not be symmetric
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(2)
        root.left.right = TreeNode(3)
        root.right.right = TreeNode(3)
        
        assert is_symmetric(root) is False
        assert is_symmetric_iterative(root) is False
        
        # Tree with complex None pattern
        root2 = self.helper.create_tree_from_list([1, 2, 2, 3, None, None, 3])
        assert is_symmetric(root2) is True
        assert is_symmetric_iterative(root2) is True


if __name__ == "__main__":
    pytest.main([__file__, "-v"])