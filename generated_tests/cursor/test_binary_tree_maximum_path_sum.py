"""
Comprehensive pytest unit tests for Binary Tree Maximum Path Sum (LeetCode 124)

Tests cover:
- Complete code path coverage
- Edge cases and boundary conditions  
- Both function-based and class-based implementations
- Performance considerations
- Error handling validation
- Various tree structures and path types
"""

import pytest
import sys
from typing import Optional, List
import time
from leetcode_problems.binary_tree_maximum_path_sum import TreeNode, max_path_sum, Solution


class TestTreeConstruction:
    """Test helper methods for tree construction and validation."""
    
    @staticmethod
    def build_tree_from_list(values: List[Optional[int]]) -> Optional[TreeNode]:
        """Build binary tree from level-order list representation."""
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
        """Convert tree to level-order list for verification."""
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


class TestBasicFunctionality:
    """Test basic functionality with example cases from the problem."""
    
    def test_example_1_simple_tree(self):
        """Test Example 1: [1,2,3] -> 6"""
        # Tree:    1
        #         / \
        #        2   3
        # Optimal path: 2 -> 1 -> 3 = 6
        root = TestTreeConstruction.build_tree_from_list([1, 2, 3])
        
        assert max_path_sum(root) == 6
        assert Solution().maxPathSum(root) == 6
    
    def test_example_2_complex_tree(self):
        """Test Example 2: [-10,9,20,null,null,15,7] -> 42"""
        # Tree:      -10
        #           /   \
        #          9     20
        #               /  \
        #              15   7
        # Optimal path: 15 -> 20 -> 7 = 42
        root = TestTreeConstruction.build_tree_from_list([-10, 9, 20, None, None, 15, 7])
        
        assert max_path_sum(root) == 42
        assert Solution().maxPathSum(root) == 42
    
    def test_positive_values_tree(self):
        """Test tree with all positive values."""
        # Tree:    5
        #         / \
        #        4   8
        #       /   / \
        #      11  13  4
        #     / \      \
        #    7   2      1
        # Should sum entire left subtree + root + right max
        root = TestTreeConstruction.build_tree_from_list([5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1])
        expected = 7 + 11 + 4 + 5 + 8 + 13  # Left path + root + right path = 48
        
        result_func = max_path_sum(root)
        result_class = Solution().maxPathSum(root)
        
        assert result_func == expected
        assert result_class == expected
        assert result_func == result_class


class TestEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def test_single_node_positive(self):
        """Test tree with single positive node."""
        root = TreeNode(42)
        
        assert max_path_sum(root) == 42
        assert Solution().maxPathSum(root) == 42
    
    def test_single_node_negative(self):
        """Test tree with single negative node."""
        root = TreeNode(-5)
        
        assert max_path_sum(root) == -5
        assert Solution().maxPathSum(root) == -5
    
    def test_single_node_zero(self):
        """Test tree with single zero node."""
        root = TreeNode(0)
        
        assert max_path_sum(root) == 0
        assert Solution().maxPathSum(root) == 0
    
    def test_all_negative_values(self):
        """Test tree where all nodes have negative values."""
        # Tree:   -3
        #        /  \
        #      -4   -5
        #      /
        #    -6
        # Should return the least negative value: -3
        root = TestTreeConstruction.build_tree_from_list([-3, -4, -5, -6])
        
        assert max_path_sum(root) == -3
        assert Solution().maxPathSum(root) == -3
    
    def test_mixed_negative_positive(self):
        """Test tree with mix of negative and positive values."""
        # Tree:   -1
        #        /  \
        #       2   -3
        #      / \
        #     1   3
        # Optimal path: 1 -> 2 -> 3 = 6
        root = TestTreeConstruction.build_tree_from_list([-1, 2, -3, 1, 3])
        
        assert max_path_sum(root) == 6
        assert Solution().maxPathSum(root) == 6


class TestBoundaryConditions:
    """Test boundary conditions with extreme values."""
    
    def test_minimum_node_values(self):
        """Test with minimum constraint values (-1000)."""
        root = TestTreeConstruction.build_tree_from_list([-1000, -1000, -1000])
        
        # Should return -1000 (single node path)
        assert max_path_sum(root) == -1000
        assert Solution().maxPathSum(root) == -1000
    
    def test_maximum_node_values(self):
        """Test with maximum constraint values (1000)."""
        root = TestTreeConstruction.build_tree_from_list([1000, 1000, 1000])
        
        # Should return 3000 (all three nodes)
        assert max_path_sum(root) == 3000
        assert Solution().maxPathSum(root) == 3000
    
    def test_constraint_boundaries(self):
        """Test exact constraint boundaries."""
        # Mix of boundary values
        root = TestTreeConstruction.build_tree_from_list([0, -1000, 1000])
        
        # Optimal path should be just the 1000 node
        assert max_path_sum(root) == 1000
        assert Solution().maxPathSum(root) == 1000


class TestPathVariations:
    """Test different types of paths through the tree."""
    
    def test_root_only_optimal_path(self):
        """Test case where root-only path is optimal."""
        # Tree:    10
        #         /  \
        #       -5   -3
        #       /     \
        #     -2      -1
        root = TestTreeConstruction.build_tree_from_list([10, -5, -3, -2, None, None, -1])
        
        # Root only should be optimal (10)
        assert max_path_sum(root) == 10
        assert Solution().maxPathSum(root) == 10
    
    def test_leaf_to_leaf_optimal_path(self):
        """Test case where leaf-to-leaf path is optimal."""
        # Tree:    1
        #         / \
        #        2   3
        #       /     \
        #      4       5
        # Optimal: 4 -> 2 -> 1 -> 3 -> 5 = 15
        root = TestTreeConstruction.build_tree_from_list([1, 2, 3, 4, None, None, 5])
        
        assert max_path_sum(root) == 15
        assert Solution().maxPathSum(root) == 15
    
    def test_single_branch_optimal_path(self):
        """Test case where single branch path is optimal."""
        # Tree:     1
        #          /
        #         8
        #        /
        #       9
        #      /
        #     10
        # Optimal: 10 -> 9 -> 8 -> 1 = 28
        root = TreeNode(1)
        root.left = TreeNode(8)
        root.left.left = TreeNode(9)
        root.left.left.left = TreeNode(10)
        
        assert max_path_sum(root) == 28
        assert Solution().maxPathSum(root) == 28
    
    def test_skewed_tree_paths(self):
        """Test paths in completely skewed trees."""
        # Right-skewed tree: 1 -> 2 -> 3 -> 4
        root = TreeNode(1)
        root.right = TreeNode(2)
        root.right.right = TreeNode(3)
        root.right.right.right = TreeNode(4)
        
        assert max_path_sum(root) == 10  # 1+2+3+4
        assert Solution().maxPathSum(root) == 10


class TestTreeStructures:
    """Test various tree structures and configurations."""
    
    def test_complete_binary_tree(self):
        """Test complete binary tree."""
        # Complete tree with 7 nodes
        root = TestTreeConstruction.build_tree_from_list([4, 2, 6, 1, 3, 5, 7])
        
        result_func = max_path_sum(root)
        result_class = Solution().maxPathSum(root)
        
        # Optimal path is 1->2->4->6->7 = 22
        expected = 22
        assert result_func == expected
        assert result_class == expected
        assert result_func == result_class
    
    def test_perfect_binary_tree(self):
        """Test perfect binary tree."""
        # Perfect tree with all positive values
        root = TestTreeConstruction.build_tree_from_list([1, 2, 3, 4, 5, 6, 7])
        
        result_func = max_path_sum(root)
        result_class = Solution().maxPathSum(root)
        
        # Optimal path should go through multiple nodes
        assert result_func > 7  # More than any single node
        assert result_class == result_func
    
    def test_unbalanced_tree(self):
        """Test highly unbalanced tree."""
        # Very unbalanced tree
        root = TreeNode(1)
        current = root
        for i in range(2, 6):
            current.left = TreeNode(i)
            current = current.left
        
        # Path: 5 -> 4 -> 3 -> 2 -> 1 = 15
        assert max_path_sum(root) == 15
        assert Solution().maxPathSum(root) == 15


class TestPerformance:
    """Test performance with larger trees."""
    
    def test_large_balanced_tree_performance(self):
        """Test performance with large balanced tree."""
        # Create a larger balanced tree
        values = list(range(1, 100))  # 99 nodes
        root = TestTreeConstruction.build_tree_from_list(values)
        
        start_time = time.time()
        result_func = max_path_sum(root)
        func_time = time.time() - start_time
        
        start_time = time.time()
        result_class = Solution().maxPathSum(root)
        class_time = time.time() - start_time
        
        # Both should complete quickly (< 1 second for 99 nodes)
        assert func_time < 1.0
        assert class_time < 1.0
        assert result_func == result_class
        assert result_func > 99  # Should be greater than max single value
    
    def test_deep_tree_performance(self):
        """Test performance with deep tree."""
        # Create deep tree (100 levels)
        root = TreeNode(1)
        current = root
        for i in range(2, 101):
            current.left = TreeNode(1)
            current = current.left
        
        start_time = time.time()
        result = max_path_sum(root)
        elapsed = time.time() - start_time
        
        # Should complete quickly even for deep tree
        assert elapsed < 1.0
        assert result == 100  # Sum of all 100 nodes
    
    @pytest.mark.skipif(sys.version_info < (3, 8), reason="Requires Python 3.8+")
    def test_maximum_constraint_tree(self):
        """Test with tree approaching maximum constraints."""
        # Create tree with ~1000 nodes (near constraint limit)
        values = [1] * 1000
        root = TestTreeConstruction.build_tree_from_list(values)
        
        start_time = time.time()
        result_func = max_path_sum(root)
        elapsed = time.time() - start_time
        
        # Should handle large tree efficiently
        assert elapsed < 5.0  # Should complete within 5 seconds
        # For a tree of all 1s, the optimal path will be much smaller than 1000
        # because the tree is balanced and paths are limited by tree structure
        assert result_func > 0  # Should be positive
        assert isinstance(result_func, (int, float))


class TestErrorHandling:
    """Test error handling and input validation."""
    
    def test_none_root_input(self):
        """Test handling of None root input."""
        # Both implementations handle None by returning -inf
        # This is technically valid since no path exists
        result_func = max_path_sum(None)
        result_class = Solution().maxPathSum(None)
        
        assert result_func == float('-inf')
        assert result_class == float('-inf')
        assert result_func == result_class
    
    def test_malformed_tree_structure(self):
        """Test handling of malformed tree structures."""
        # Create a node with circular reference (should cause issues)
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.left.left = root  # Circular reference
        
        # This should either handle gracefully or fail predictably
        try:
            result = max_path_sum(root)
            # If it completes, verify it's reasonable
            assert isinstance(result, (int, float))
        except (RecursionError, ValueError):
            # Acceptable to fail on malformed input
            pass


class TestSolutionClassSpecific:
    """Test specific behaviors of the Solution class."""
    
    def test_solution_reusability(self):
        """Test that Solution instance can be reused multiple times."""
        solution = Solution()
        
        # Test multiple calls on same instance
        root1 = TestTreeConstruction.build_tree_from_list([1, 2, 3])
        root2 = TestTreeConstruction.build_tree_from_list([5, 4, 8])
        
        result1 = solution.maxPathSum(root1)
        result2 = solution.maxPathSum(root2)
        
        assert result1 == 6
        assert result2 == 17  # 4 + 5 + 8
    
    def test_solution_state_isolation(self):
        """Test that multiple Solution instances don't interfere."""
        solution1 = Solution()
        solution2 = Solution()
        
        root = TestTreeConstruction.build_tree_from_list([1, 2, 3])
        
        result1 = solution1.maxPathSum(root)
        result2 = solution2.maxPathSum(root)
        
        assert result1 == result2 == 6


class TestEdgePathCases:
    """Test additional edge cases for path calculations."""
    
    def test_path_with_zeros(self):
        """Test paths involving zero values."""
        # Tree with zeros
        root = TestTreeConstruction.build_tree_from_list([0, 1, 0, 2, 0, 0, 3])
        
        result_func = max_path_sum(root)
        result_class = Solution().maxPathSum(root)
        
        assert result_func == result_class
        assert result_func >= 3  # At least the maximum single value
    
    def test_alternating_positive_negative(self):
        """Test tree with alternating positive/negative values."""
        # Alternating pattern
        root = TestTreeConstruction.build_tree_from_list([1, -2, 3, -4, 5, -6, 7])
        
        result_func = max_path_sum(root)
        result_class = Solution().maxPathSum(root)
        
        assert result_func == result_class
        # Should find optimal path avoiding negative contributions
        assert result_func > 0


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v", "--tb=short"]) 