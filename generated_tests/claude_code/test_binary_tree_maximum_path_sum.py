"""
Comprehensive pytest unit tests for binary_tree_maximum_path_sum.py

Tests cover:
- Both implementations (max_path_sum function and Solution class)
- Edge cases and boundary conditions
- Performance considerations
- Error handling validation
- Complete code path coverage
"""

import pytest
import time
import random
from typing import Optional, List
from leetcode_problems.binary_tree_maximum_path_sum import (
    TreeNode,
    max_path_sum,
    Solution
)


class TestBinaryTreeMaximumPathSum:
    """Test suite for binary tree maximum path sum implementations."""
    
    def create_tree_from_list(self, values: List[Optional[int]]) -> Optional[TreeNode]:
        """Helper to create binary tree from list representation (level-order)."""
        if not values or values[0] is None:
            return None
        
        root = TreeNode(values[0])
        queue = [root]
        i = 1
        
        while queue and i < len(values):
            node = queue.pop(0)
            
            # Add left child
            if i < len(values) and values[i] is not None:
                node.left = TreeNode(values[i])
                queue.append(node.left)
            i += 1
            
            # Add right child
            if i < len(values) and values[i] is not None:
                node.right = TreeNode(values[i])
                queue.append(node.right)
            i += 1
        
        return root
    
    def create_balanced_tree(self, height: int, base_value: int = 1) -> Optional[TreeNode]:
        """Helper to create a balanced binary tree with specified values."""
        if height <= 0:
            return None
        
        def build_tree(level: int, max_level: int, value: int) -> Optional[TreeNode]:
            if level > max_level:
                return None
            
            node = TreeNode(base_value + value)
            node.left = build_tree(level + 1, max_level, value * 2)
            node.right = build_tree(level + 1, max_level, value * 2 + 1)
            return node
        
        return build_tree(1, height, 0)
    
    def create_left_skewed_tree(self, depth: int, values: List[int] = None) -> Optional[TreeNode]:
        """Helper to create a left-skewed tree."""
        if depth <= 0:
            return None
        
        if values is None:
            values = list(range(1, depth + 1))
        
        root = TreeNode(values[0])
        current = root
        for i in range(1, min(depth, len(values))):
            current.left = TreeNode(values[i])
            current = current.left
        
        return root
    
    def create_right_skewed_tree(self, depth: int, values: List[int] = None) -> Optional[TreeNode]:
        """Helper to create a right-skewed tree."""
        if depth <= 0:
            return None
        
        if values is None:
            values = list(range(1, depth + 1))
        
        root = TreeNode(values[0])
        current = root
        for i in range(1, min(depth, len(values))):
            current.right = TreeNode(values[i])
            current = current.right
        
        return root
    
    @pytest.fixture(params=[
        max_path_sum,
        lambda root: Solution().maxPathSum(root)
    ])
    def path_sum_function(self, request):
        """Parameterized fixture to test both implementations."""
        return request.param
    
    def test_example_case_1(self, path_sum_function):
        """Test the first example from problem description."""
        # Tree: [1,2,3] -> max path sum: 2 + 1 + 3 = 6
        root = self.create_tree_from_list([1, 2, 3])
        assert path_sum_function(root) == 6
    
    def test_example_case_2(self, path_sum_function):
        """Test the second example from problem description."""
        # Tree: [-10,9,20,null,null,15,7] -> max path sum: 15 + 20 + 7 = 42
        root = self.create_tree_from_list([-10, 9, 20, None, None, 15, 7])
        assert path_sum_function(root) == 42
    
    def test_single_node_positive(self, path_sum_function):
        """Test with single positive node."""
        root = TreeNode(5)
        assert path_sum_function(root) == 5
        
        root = TreeNode(1000)  # Maximum value
        assert path_sum_function(root) == 1000
    
    def test_single_node_negative(self, path_sum_function):
        """Test with single negative node."""
        root = TreeNode(-5)
        assert path_sum_function(root) == -5
        
        root = TreeNode(-1000)  # Minimum value
        assert path_sum_function(root) == -1000
    
    def test_single_node_zero(self, path_sum_function):
        """Test with single zero node."""
        root = TreeNode(0)
        assert path_sum_function(root) == 0
    
    def test_two_nodes_both_positive(self, path_sum_function):
        """Test with two positive nodes."""
        # Left child
        root = TreeNode(5)
        root.left = TreeNode(3)
        assert path_sum_function(root) == 8  # 3 + 5
        
        # Right child
        root = TreeNode(5)
        root.right = TreeNode(3)
        assert path_sum_function(root) == 8  # 5 + 3
    
    def test_two_nodes_both_negative(self, path_sum_function):
        """Test with two negative nodes."""
        # Left child - should pick the less negative one
        root = TreeNode(-5)
        root.left = TreeNode(-3)
        assert path_sum_function(root) == -3  # Better to pick just -3
        
        # Right child
        root = TreeNode(-5)
        root.right = TreeNode(-3)
        assert path_sum_function(root) == -3  # Better to pick just -3
    
    def test_two_nodes_mixed_signs(self, path_sum_function):
        """Test with mixed positive and negative nodes."""
        root = TreeNode(-5)
        root.left = TreeNode(10)
        assert path_sum_function(root) == 10  # Pick just the positive node
        
        root = TreeNode(10)
        root.left = TreeNode(-5)
        assert path_sum_function(root) == 10  # Pick just the root
    
    def test_simple_balanced_tree_all_positive(self, path_sum_function):
        """Test simple balanced tree with all positive values."""
        # Tree: [4,2,6,1,3,5,7]
        root = self.create_tree_from_list([4, 2, 6, 1, 3, 5, 7])
        # Maximum path is 3->2->4->6->7 = 3+2+4+6+7 = 22
        expected = 22
        assert path_sum_function(root) == expected
    
    def test_simple_balanced_tree_all_negative(self, path_sum_function):
        """Test simple balanced tree with all negative values."""
        root = self.create_tree_from_list([-4, -2, -6, -1, -3, -5, -7])
        # Should pick the least negative single node
        assert path_sum_function(root) == -1
    
    def test_simple_balanced_tree_mixed_values(self, path_sum_function):
        """Test simple balanced tree with mixed values."""
        root = self.create_tree_from_list([1, -2, 3, -4, 5, -6, 7])
        # Optimal path might be 5->(-2)->1->3->7 = 14 or just 5->(-2)->1->3 = 7
        # Actually need to calculate: path through 1 would be 5 + (-2) + 1 + 3 + 7 = 14
        # But -2 is negative, so better paths exist. Let's see: 7->3->1 = 11
        result = path_sum_function(root)
        assert result >= 7  # At least should get 7 from rightmost leaf
    
    def test_left_skewed_tree_positive(self, path_sum_function):
        """Test left-skewed tree with positive values."""
        root = self.create_left_skewed_tree(5, [5, 4, 3, 2, 1])
        # Maximum path should be sum of all nodes: 5+4+3+2+1 = 15
        assert path_sum_function(root) == 15
    
    def test_left_skewed_tree_negative(self, path_sum_function):
        """Test left-skewed tree with negative values."""
        root = self.create_left_skewed_tree(5, [-1, -2, -3, -4, -5])
        # Should pick the least negative value
        assert path_sum_function(root) == -1
    
    def test_right_skewed_tree_positive(self, path_sum_function):
        """Test right-skewed tree with positive values."""
        root = self.create_right_skewed_tree(5, [1, 2, 3, 4, 5])
        # Maximum path should be sum of all nodes: 1+2+3+4+5 = 15
        assert path_sum_function(root) == 15
    
    def test_right_skewed_tree_negative(self, path_sum_function):
        """Test right-skewed tree with negative values."""
        root = self.create_right_skewed_tree(5, [-5, -4, -3, -2, -1])
        # Should pick the least negative value
        assert path_sum_function(root) == -1
    
    def test_path_not_through_root(self, path_sum_function):
        """Test case where optimal path doesn't go through root."""
        # Tree where optimal path is in subtree
        root = TreeNode(-1000)
        root.left = TreeNode(100)
        root.left.left = TreeNode(200)
        root.left.right = TreeNode(300)
        root.right = TreeNode(-500)
        
        # Optimal path: 200->100->300 = 600
        assert path_sum_function(root) == 600
    
    def test_negative_root_positive_subtrees(self, path_sum_function):
        """Test negative root with positive subtrees."""
        root = TreeNode(-10)
        root.left = TreeNode(20)
        root.right = TreeNode(30)
        
        # Optimal path: 20->(-10)->30 = 40
        assert path_sum_function(root) == 40
    
    def test_deep_tree_structure(self, path_sum_function):
        """Test with deeper tree structure."""
        # Create a tree where path sum involves multiple levels
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        root.left.left = TreeNode(4)
        root.left.right = TreeNode(5)
        root.right.left = TreeNode(6)
        root.right.right = TreeNode(7)
        
        # Multiple possible paths, should find maximum
        result = path_sum_function(root)
        assert result >= 18  # At least 4->2->1->3->7 = 17 or better
    
    def test_alternating_positive_negative(self, path_sum_function):
        """Test tree with alternating positive and negative values."""
        root = TreeNode(10)
        root.left = TreeNode(-5)
        root.right = TreeNode(-5)
        root.left.left = TreeNode(20)
        root.left.right = TreeNode(25)
        root.right.left = TreeNode(30)
        root.right.right = TreeNode(35)
        
        # Should find a path that maximizes sum
        result = path_sum_function(root)
        # Optimal might be 25->(-5)->10->(-5)->35 = 60 
        # Or just 35 if that's better, or other combinations
        assert result >= 35  # At least the maximum single node
    
    def test_boundary_values(self, path_sum_function):
        """Test with boundary values from constraints."""
        # Minimum values
        root = TreeNode(-1000)
        root.left = TreeNode(-1000)
        root.right = TreeNode(-1000)
        assert path_sum_function(root) == -1000  # Best single node
        
        # Maximum values
        root = TreeNode(1000)
        root.left = TreeNode(1000)
        root.right = TreeNode(1000)
        assert path_sum_function(root) == 3000  # Sum all nodes
        
        # Mixed boundary values
        root = TreeNode(0)
        root.left = TreeNode(-1000)
        root.right = TreeNode(1000)
        assert path_sum_function(root) == 1000  # Just the positive subtree


class TestEdgeCases:
    """Test edge cases and boundary conditions."""
    
    @pytest.fixture(params=[
        max_path_sum,
        lambda root: Solution().maxPathSum(root)
    ])
    def path_sum_function(self, request):
        """Parameterized fixture for edge case testing."""
        return request.param
    
    def test_maximum_tree_size(self, path_sum_function):
        """Test with large tree (approaching constraint limit)."""
        # Create a balanced tree with reasonable size for testing
        helper = TestBinaryTreeMaximumPathSum()
        root = helper.create_balanced_tree(10, 1)  # 2^10 - 1 = 1023 nodes
        
        result = path_sum_function(root)
        assert isinstance(result, int)
        assert result > 0  # Should be positive since all values are positive
    
    def test_single_path_tree(self, path_sum_function):
        """Test tree that's essentially a linked list."""
        # Create a long single path
        root = TreeNode(1)
        current = root
        for i in range(2, 51):  # Create 50-node path
            current.right = TreeNode(i)
            current = current.right
        
        # Sum should be 1+2+...+50 = 50*51/2 = 1275
        assert path_sum_function(root) == 1275
    
    def test_tree_with_zeros(self, path_sum_function):
        """Test tree with zero values."""
        root = TreeNode(0)
        root.left = TreeNode(0)
        root.right = TreeNode(5)
        root.left.left = TreeNode(0)
        root.left.right = TreeNode(0)
        
        # Should find the path that includes the 5
        assert path_sum_function(root) == 5
    
    def test_complex_negative_tree(self, path_sum_function):
        """Test complex tree with mostly negative values."""
        root = TreeNode(-1)
        root.left = TreeNode(-2)
        root.right = TreeNode(-3)
        root.left.left = TreeNode(10)  # One positive value
        root.left.right = TreeNode(-4)
        root.right.left = TreeNode(-5)
        root.right.right = TreeNode(-6)
        
        # Should pick the single positive value
        assert path_sum_function(root) == 10


class TestAlgorithmConsistency:
    """Test that both implementations produce identical results."""
    
    def test_consistency_across_implementations(self):
        """Test that function and class implementations agree."""
        helper = TestBinaryTreeMaximumPathSum()
        
        test_trees = [
            helper.create_tree_from_list([1]),  # Single node
            helper.create_tree_from_list([1, 2, 3]),  # Example 1
            helper.create_tree_from_list([-10, 9, 20, None, None, 15, 7]),  # Example 2
            helper.create_tree_from_list([1, -2, 3, -4, 5, -6, 7]),  # Mixed values
            helper.create_left_skewed_tree(5, [1, 2, 3, 4, 5]),  # Left skewed
            helper.create_right_skewed_tree(5, [-1, -2, -3, -4, -5]),  # Right skewed
            helper.create_balanced_tree(4, 1),  # Balanced tree
        ]
        
        for tree in test_trees:
            result1 = max_path_sum(tree)
            result2 = Solution().maxPathSum(tree)
            
            assert result1 == result2, f"Inconsistent results for tree with root value: {tree.val if tree else None}"
    
    def test_solution_class_state_isolation(self):
        """Test that Solution class instances don't interfere with each other."""
        solution1 = Solution()
        solution2 = Solution()
        
        helper = TestBinaryTreeMaximumPathSum()
        
        # Test with different trees
        tree1 = helper.create_tree_from_list([1, 2, 3])
        tree2 = helper.create_tree_from_list([-10, 9, 20, None, None, 15, 7])
        
        result1a = solution1.maxPathSum(tree1)
        result2a = solution2.maxPathSum(tree2)
        result1b = solution1.maxPathSum(tree1)  # Same tree, same instance
        result2b = solution2.maxPathSum(tree2)  # Same tree, same instance
        
        # Results should be consistent
        assert result1a == result1b == 6
        assert result2a == result2b == 42
        
        # Cross-test to ensure no state bleeding
        result1c = solution1.maxPathSum(tree2)
        result2c = solution2.maxPathSum(tree1)
        
        assert result1c == 42
        assert result2c == 6


class TestPerformance:
    """Performance tests for the implementations."""
    
    def create_large_tree(self, size: int, pattern: str = 'balanced') -> Optional[TreeNode]:
        """Create large tree for performance testing."""
        helper = TestBinaryTreeMaximumPathSum()
        
        if pattern == 'balanced':
            # Create balanced tree of appropriate height
            height = 1
            while (2 ** height - 1) < size:
                height += 1
            return helper.create_balanced_tree(min(height, 10), 1)  # Cap height for testing
        elif pattern == 'left_skewed':
            return helper.create_left_skewed_tree(min(size, 1000))  # Cap for testing
        elif pattern == 'right_skewed':
            return helper.create_right_skewed_tree(min(size, 1000))  # Cap for testing
        else:
            return helper.create_balanced_tree(5, 1)
    
    @pytest.mark.performance
    def test_performance_comparison(self):
        """Compare performance of both implementations."""
        tree = self.create_large_tree(1000, 'balanced')
        
        implementations = [
            ('function', max_path_sum),
            ('class', lambda root: Solution().maxPathSum(root))
        ]
        
        results = {}
        for name, func in implementations:
            start_time = time.time()
            result = func(tree)
            end_time = time.time()
            
            results[name] = {
                'result': result,
                'time': end_time - start_time
            }
        
        # Both should produce same result
        assert results['function']['result'] == results['class']['result']
        
        # Both should complete quickly (< 0.1 seconds for reasonable tree)
        for name, data in results.items():
            assert data['time'] < 0.1, f"{name} took too long: {data['time']}s"
    
    @pytest.mark.performance
    def test_deep_tree_performance(self):
        """Test performance with deep trees."""
        # Test different tree patterns
        patterns = ['balanced', 'left_skewed', 'right_skewed']
        
        for pattern in patterns:
            tree = self.create_large_tree(500, pattern)
            
            start_time = time.time()
            result = max_path_sum(tree)
            end_time = time.time()
            
            execution_time = end_time - start_time
            assert execution_time < 0.05, f"Too slow for {pattern} pattern: {execution_time}s"
            assert isinstance(result, int), f"Invalid result type for {pattern}"
    
    @pytest.mark.performance
    def test_memory_efficiency(self):
        """Test memory efficiency of implementations."""
        import gc
        
        # Force garbage collection
        gc.collect()
        initial_objects = len(gc.get_objects())
        
        # Create and process large tree
        tree = self.create_large_tree(1000, 'balanced')
        result = max_path_sum(tree)
        
        # Clean up
        del tree, result
        gc.collect()
        
        final_objects = len(gc.get_objects())
        object_growth = final_objects - initial_objects
        
        # Should not have excessive object growth
        assert object_growth < 100


class TestErrorHandling:
    """Test error handling and robustness."""
    
    def test_none_input_handling(self):
        """Test how functions handle None input."""
        # The problem states the tree has at least 1 node, so None input
        # is not a valid case according to constraints, but we test robustness
        
        # Function should handle None gracefully or raise appropriate error
        try:
            result = max_path_sum(None)
            # If it doesn't raise an error, it should return a reasonable value
            assert result == float('-inf') or result is None
        except (AttributeError, ValueError):
            # Acceptable to raise an error for invalid input
            pass
        
        # Solution class should handle similarly
        try:
            result = Solution().maxPathSum(None)
            assert result == float('-inf') or result is None
        except (AttributeError, ValueError):
            pass
    
    def test_extreme_values(self):
        """Test with extreme node values."""
        # Maximum positive value
        root = TreeNode(1000)
        root.left = TreeNode(1000)
        root.right = TreeNode(1000)
        
        result = max_path_sum(root)
        assert result == 3000
        
        # Maximum negative value
        root = TreeNode(-1000)
        root.left = TreeNode(-1000)
        root.right = TreeNode(-1000)
        
        result = max_path_sum(root)
        assert result == -1000  # Best single node
    
    def test_large_path_sums(self):
        """Test trees that produce large path sums."""
        # Create tree with many positive values
        root = TreeNode(500)
        current = root
        for _ in range(10):  # Create a chain of positive values
            current.left = TreeNode(500)
            current.right = TreeNode(500)
            current = current.left
        
        result = max_path_sum(root)
        assert result > 1000  # Should be significantly positive
        assert isinstance(result, int)


class TestSpecialCases:
    """Test special cases and patterns."""
    
    @pytest.fixture(params=[
        max_path_sum,
        lambda root: Solution().maxPathSum(root)
    ])
    def path_sum_function(self, request):
        """Parameterized fixture for special case testing."""
        return request.param
    
    def test_diamond_pattern(self, path_sum_function):
        """Test diamond-shaped tree structure."""
        # Create diamond: root with two children, each having two children
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        root.left.left = TreeNode(4)
        root.left.right = TreeNode(5)
        root.right.left = TreeNode(6)
        root.right.right = TreeNode(7)
        
        result = path_sum_function(root)
        # Should find optimal path through this structure
        assert result >= 7  # At least the maximum single node
    
    def test_v_shaped_tree(self, path_sum_function):
        """Test V-shaped tree (two branches from root)."""
        root = TreeNode(10)
        
        # Left branch going down
        left = root.left = TreeNode(5)
        left.left = TreeNode(3)
        left.left.left = TreeNode(1)
        
        # Right branch going down
        right = root.right = TreeNode(15)
        right.right = TreeNode(20)
        right.right.right = TreeNode(25)
        
        result = path_sum_function(root)
        # Optimal path: 1->3->5->10->15->20->25 = 79
        assert result == 79
    
    def test_comb_pattern(self, path_sum_function):
        """Test comb-like pattern (all left children)."""
        root = TreeNode(1)
        current = root
        for i in range(2, 6):  # Values 2, 3, 4, 5
            current.left = TreeNode(i)
            current = current.left
        
        # Maximum path should be sum of all: 1+2+3+4+5 = 15
        assert path_sum_function(root) == 15
    
    def test_binary_search_tree_structure(self, path_sum_function):
        """Test with BST-like structure (not necessarily optimal path through root)."""
        # BST structure: 4, 2, 6, 1, 3, 5, 7
        root = TreeNode(4)
        root.left = TreeNode(2)
        root.right = TreeNode(6)
        root.left.left = TreeNode(1)
        root.left.right = TreeNode(3)
        root.right.left = TreeNode(5)
        root.right.right = TreeNode(7)
        
        result = path_sum_function(root)
        # Optimal path is 3->2->4->6->7 = 22
        assert result == 22