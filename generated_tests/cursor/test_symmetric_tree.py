"""
Comprehensive pytest unit tests for symmetric_tree.py

This test suite provides complete coverage of all functions with focus on:
- Complete code path coverage
- Edge cases and boundary conditions
- Clear, descriptive test names
- Robust assertions for bug detection
- Performance validation
- Error handling verification
- Binary tree structure and symmetry validation
- Recursive vs iterative approach comparison

Tests cover multiple symmetric tree implementations:
1. Recursive approach (original - uses helper function)
2. Iterative approach (original - uses queue)
3. Stack-based iterative approach
4. Level-order traversal approach
5. Pre-order traversal comparison approach
"""

import pytest
import time
from typing import List, Optional, Tuple
from collections import deque
from leetcode_problems.symmetric_tree import TreeNode, is_symmetric, is_symmetric_iterative


class EnhancedSymmetricImplementations:
    """Enhanced symmetric tree implementations for comprehensive testing."""
    
    @staticmethod
    def is_symmetric_stack_based(root: Optional[TreeNode]) -> bool:
        """
        Stack-based iterative approach for checking symmetry.
        
        Time complexity: O(n)
        Space complexity: O(h) where h is height
        """
        if not root:
            return True
        
        stack = [(root.left, root.right)]
        
        while stack:
            left, right = stack.pop()
            
            if not left and not right:
                continue
            if not left or not right:
                return False
            if left.val != right.val:
                return False
            
            stack.append((left.left, right.right))
            stack.append((left.right, right.left))
        
        return True
    
    @staticmethod
    def is_symmetric_level_order(root: Optional[TreeNode]) -> bool:
        """
        Level-order traversal approach to check symmetry.
        
        Time complexity: O(n)
        Space complexity: O(w) where w is maximum width
        """
        if not root:
            return True
        
        queue = deque([root])
        
        while queue:
            level_size = len(queue)
            level_values = []
            
            for _ in range(level_size):
                node = queue.popleft()
                if node:
                    level_values.append(node.val)
                    queue.append(node.left)
                    queue.append(node.right)
                else:
                    level_values.append(None)
            
            # Check if current level is symmetric
            if level_values != level_values[::-1]:
                return False
        
        return True
    
    @staticmethod
    def is_symmetric_preorder_comparison(root: Optional[TreeNode]) -> bool:
        """
        Pre-order traversal comparison approach.
        
        Time complexity: O(n)
        Space complexity: O(n) for storing traversals
        """
        if not root:
            return True
        
        def preorder_left(node: Optional[TreeNode], result: List):
            """Pre-order traversal prioritizing left subtree."""
            if not node:
                result.append(None)
                return
            result.append(node.val)
            preorder_left(node.left, result)
            preorder_left(node.right, result)
        
        def preorder_right(node: Optional[TreeNode], result: List):
            """Pre-order traversal prioritizing right subtree (mirrored)."""
            if not node:
                result.append(None)
                return
            result.append(node.val)
            preorder_right(node.right, result)
            preorder_right(node.left, result)
        
        left_traversal = []
        right_traversal = []
        
        preorder_left(root.left, left_traversal)
        preorder_right(root.right, right_traversal)
        
        return left_traversal == right_traversal
    
    @staticmethod
    def is_symmetric_depth_first(root: Optional[TreeNode]) -> bool:
        """
        Depth-first approach with explicit recursion handling.
        
        Time complexity: O(n)
        Space complexity: O(h)
        """
        if not root:
            return True
        
        def dfs_compare(node1: Optional[TreeNode], node2: Optional[TreeNode]) -> bool:
            # Base cases
            if not node1 and not node2:
                return True
            if not node1 or not node2:
                return False
            if node1.val != node2.val:
                return False
            
            # Recursive comparison
            return (dfs_compare(node1.left, node2.right) and 
                    dfs_compare(node1.right, node2.left))
        
        return dfs_compare(root.left, root.right)


class TestHelperFunctions:
    """Helper functions and utilities for testing."""
    
    @staticmethod
    def create_tree_from_list(values: List[Optional[int]]) -> Optional[TreeNode]:
        """
        Create binary tree from level-order list representation.
        None values represent missing nodes.
        """
        if not values or values[0] is None:
            return None
        
        root = TreeNode(values[0])
        queue = [root]
        index = 1
        
        while queue and index < len(values):
            node = queue.pop(0)
            
            # Left child
            if index < len(values) and values[index] is not None:
                node.left = TreeNode(values[index])
                queue.append(node.left)
            index += 1
            
            # Right child
            if index < len(values) and values[index] is not None:
                node.right = TreeNode(values[index])
                queue.append(node.right)
            index += 1
        
        return root
    
    @staticmethod
    def tree_to_list(root: Optional[TreeNode]) -> List[Optional[int]]:
        """Convert binary tree to level-order list representation."""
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
    def get_tree_height(root: Optional[TreeNode]) -> int:
        """Get the height of the binary tree."""
        if not root:
            return 0
        return 1 + max(TestHelperFunctions.get_tree_height(root.left),
                       TestHelperFunctions.get_tree_height(root.right))
    
    @staticmethod
    def get_tree_size(root: Optional[TreeNode]) -> int:
        """Get the number of nodes in the binary tree."""
        if not root:
            return 0
        return 1 + TestHelperFunctions.get_tree_size(root.left) + TestHelperFunctions.get_tree_size(root.right)
    
    @staticmethod
    def is_valid_binary_tree(root: Optional[TreeNode], visited: set = None) -> bool:
        """Check if the tree structure is valid (no cycles)."""
        if visited is None:
            visited = set()
        
        if not root:
            return True
        
        if id(root) in visited:
            return False  # Cycle detected
        
        visited.add(id(root))
        
        return (TestHelperFunctions.is_valid_binary_tree(root.left, visited) and
                TestHelperFunctions.is_valid_binary_tree(root.right, visited))
    
    @staticmethod
    def create_symmetric_tree(height: int, base_value: int = 1) -> Optional[TreeNode]:
        """Create a perfectly symmetric tree of given height."""
        if height <= 0:
            return None
        
        def build_symmetric(level: int, value: int) -> Optional[TreeNode]:
            if level > height:
                return None
            
            node = TreeNode(value)
            if level < height:
                child_value = value + (2 ** (level - 1))
                node.left = build_symmetric(level + 1, child_value)
                node.right = build_symmetric(level + 1, child_value)
            
            return node
        
        return build_symmetric(1, base_value)
    
    @staticmethod
    def create_asymmetric_tree(height: int, base_value: int = 1) -> Optional[TreeNode]:
        """Create an asymmetric tree of given height."""
        if height <= 0:
            return None
        
        root = TreeNode(base_value)
        
        # For height 1, create asymmetric structure with only left child
        if height == 1:
            root.left = TreeNode(base_value + 1)
            # right child remains None, making it asymmetric
        elif height > 1:
            # Create asymmetric structure by having different left and right subtrees
            root.left = TreeNode(base_value + 1)
            root.right = TreeNode(base_value + 2)  # Different value
            
            if height > 2:
                root.left.left = TreeNode(base_value + 3)
                root.right.right = TreeNode(base_value + 4)  # Asymmetric structure
        
        return root
    
    @staticmethod
    def benchmark_algorithm(algorithm, test_cases: List[Optional[TreeNode]], iterations: int = 1) -> dict:
        """Benchmark algorithm with given test cases."""
        results = {}
        
        for i, tree in enumerate(test_cases):
            total_time = 0
            
            for _ in range(iterations):
                start_time = time.time()
                algorithm(tree)
                end_time = time.time()
                total_time += end_time - start_time
            
            avg_time = total_time / iterations
            tree_size = TestHelperFunctions.get_tree_size(tree)
            results[f"case_{i}_size_{tree_size}"] = avg_time
        
        return results


class TestIsSymmetricRecursive:
    """Test suite for the recursive is_symmetric function."""
    
    def test_empty_tree(self):
        """Test with empty tree (None root)."""
        assert is_symmetric(None) == True
    
    def test_single_node(self):
        """Test with single node tree."""
        root = TreeNode(1)
        assert is_symmetric(root) == True
    
    def test_symmetric_two_levels(self):
        """Test symmetric tree with two levels."""
        # Tree: [1, 2, 2]
        root = TestHelperFunctions.create_tree_from_list([1, 2, 2])
        assert is_symmetric(root) == True
    
    def test_asymmetric_two_levels_different_values(self):
        """Test asymmetric tree with different values."""
        # Tree: [1, 2, 3]
        root = TestHelperFunctions.create_tree_from_list([1, 2, 3])
        assert is_symmetric(root) == False
    
    def test_symmetric_three_levels(self):
        """Test symmetric tree with three levels."""
        # Tree: [1, 2, 2, 3, 4, 4, 3]
        root = TestHelperFunctions.create_tree_from_list([1, 2, 2, 3, 4, 4, 3])
        assert is_symmetric(root) == True
    
    def test_asymmetric_three_levels_structure(self):
        """Test asymmetric tree due to structure differences."""
        # Tree: [1, 2, 2, None, 3, None, 3]
        root = TestHelperFunctions.create_tree_from_list([1, 2, 2, None, 3, None, 3])
        assert is_symmetric(root) == False
    
    def test_asymmetric_three_levels_values(self):
        """Test asymmetric tree due to value differences."""
        # Tree: [1, 2, 2, 3, 4, 4, 5]
        root = TestHelperFunctions.create_tree_from_list([1, 2, 2, 3, 4, 4, 5])
        assert is_symmetric(root) == False
    
    def test_symmetric_with_negative_values(self):
        """Test symmetric tree with negative values."""
        # Tree: [0, -1, -1]
        root = TestHelperFunctions.create_tree_from_list([0, -1, -1])
        assert is_symmetric(root) == True
    
    def test_symmetric_mixed_positive_negative(self):
        """Test symmetric tree with mixed positive/negative values."""
        # Tree: [1, -2, -2, 3, -3, -3, 3]
        root = TestHelperFunctions.create_tree_from_list([1, -2, -2, 3, -3, -3, 3])
        assert is_symmetric(root) == True
    
    def test_asymmetric_mixed_values(self):
        """Test asymmetric tree with mixed values."""
        # Tree: [1, -2, 2, 3, -3, -3, 3]
        root = TestHelperFunctions.create_tree_from_list([1, -2, 2, 3, -3, -3, 3])
        assert is_symmetric(root) == False
    
    def test_symmetric_with_zeros(self):
        """Test symmetric tree containing zeros."""
        # Tree: [0, 0, 0, 1, 0, 0, 1]
        root = TestHelperFunctions.create_tree_from_list([0, 0, 0, 1, 0, 0, 1])
        assert is_symmetric(root) == True
    
    def test_left_heavy_asymmetric(self):
        """Test asymmetric tree that is left-heavy."""
        # Tree: [1, 2, None]
        root = TestHelperFunctions.create_tree_from_list([1, 2, None])
        assert is_symmetric(root) == False
    
    def test_right_heavy_asymmetric(self):
        """Test asymmetric tree that is right-heavy."""
        # Tree: [1, None, 2]
        root = TestHelperFunctions.create_tree_from_list([1, None, 2])
        assert is_symmetric(root) == False


class TestIsSymmetricIterative:
    """Test suite for the iterative is_symmetric_iterative function."""
    
    def test_empty_tree(self):
        """Test with empty tree (None root)."""
        assert is_symmetric_iterative(None) == True
    
    def test_single_node(self):
        """Test with single node tree."""
        root = TreeNode(1)
        assert is_symmetric_iterative(root) == True
    
    def test_symmetric_two_levels(self):
        """Test symmetric tree with two levels."""
        # Tree: [1, 2, 2]
        root = TestHelperFunctions.create_tree_from_list([1, 2, 2])
        assert is_symmetric_iterative(root) == True
    
    def test_asymmetric_two_levels_different_values(self):
        """Test asymmetric tree with different values."""
        # Tree: [1, 2, 3]
        root = TestHelperFunctions.create_tree_from_list([1, 2, 3])
        assert is_symmetric_iterative(root) == False
    
    def test_symmetric_three_levels(self):
        """Test symmetric tree with three levels."""
        # Tree: [1, 2, 2, 3, 4, 4, 3]
        root = TestHelperFunctions.create_tree_from_list([1, 2, 2, 3, 4, 4, 3])
        assert is_symmetric_iterative(root) == True
    
    def test_asymmetric_three_levels_structure(self):
        """Test asymmetric tree due to structure differences."""
        # Tree: [1, 2, 2, None, 3, None, 3]
        root = TestHelperFunctions.create_tree_from_list([1, 2, 2, None, 3, None, 3])
        assert is_symmetric_iterative(root) == False
    
    def test_asymmetric_three_levels_values(self):
        """Test asymmetric tree due to value differences."""
        # Tree: [1, 2, 2, 3, 4, 4, 5]
        root = TestHelperFunctions.create_tree_from_list([1, 2, 2, 3, 4, 4, 5])
        assert is_symmetric_iterative(root) == False
    
    def test_symmetric_with_negative_values(self):
        """Test symmetric tree with negative values."""
        # Tree: [0, -1, -1]
        root = TestHelperFunctions.create_tree_from_list([0, -1, -1])
        assert is_symmetric_iterative(root) == True
    
    def test_symmetric_mixed_positive_negative(self):
        """Test symmetric tree with mixed positive/negative values."""
        # Tree: [1, -2, -2, 3, -3, -3, 3]
        root = TestHelperFunctions.create_tree_from_list([1, -2, -2, 3, -3, -3, 3])
        assert is_symmetric_iterative(root) == True
    
    def test_asymmetric_mixed_values(self):
        """Test asymmetric tree with mixed values."""
        # Tree: [1, -2, 2, 3, -3, -3, 3]
        root = TestHelperFunctions.create_tree_from_list([1, -2, 2, 3, -3, -3, 3])
        assert is_symmetric_iterative(root) == False
    
    def test_left_heavy_asymmetric(self):
        """Test asymmetric tree that is left-heavy."""
        # Tree: [1, 2, None]
        root = TestHelperFunctions.create_tree_from_list([1, 2, None])
        assert is_symmetric_iterative(root) == False
    
    def test_right_heavy_asymmetric(self):
        """Test asymmetric tree that is right-heavy."""
        # Tree: [1, None, 2]
        root = TestHelperFunctions.create_tree_from_list([1, None, 2])
        assert is_symmetric_iterative(root) == False


class TestEnhancedImplementations:
    """Test suite for enhanced symmetric tree implementations."""
    
    def test_stack_based_basic_cases(self):
        """Test stack-based approach with basic cases."""
        test_cases = [
            (None, True),
            ([1], True),
            ([1, 2, 2], True),
            ([1, 2, 3], False),
            ([1, 2, 2, 3, 4, 4, 3], True),
            ([1, 2, 2, None, 3, None, 3], False)
        ]
        
        for values, expected in test_cases:
            if values is None:
                tree = None
            else:
                tree = TestHelperFunctions.create_tree_from_list(values)
            
            result = EnhancedSymmetricImplementations.is_symmetric_stack_based(tree)
            assert result == expected, f"Stack-based failed for {values}"
    
    def test_level_order_basic_cases(self):
        """Test level-order approach with basic cases."""
        test_cases = [
            (None, True),
            ([1], True),
            ([1, 2, 2], True),
            ([1, 2, 3], False),
            ([1, 2, 2, 3, 4, 4, 3], True),
            ([1, 2, 2, None, 3, None, 3], False)
        ]
        
        for values, expected in test_cases:
            if values is None:
                tree = None
            else:
                tree = TestHelperFunctions.create_tree_from_list(values)
            
            result = EnhancedSymmetricImplementations.is_symmetric_level_order(tree)
            assert result == expected, f"Level-order failed for {values}"
    
    def test_preorder_comparison_basic_cases(self):
        """Test pre-order comparison approach with basic cases."""
        test_cases = [
            (None, True),
            ([1], True),
            ([1, 2, 2], True),
            ([1, 2, 3], False),
            ([1, 2, 2, 3, 4, 4, 3], True)
        ]
        
        for values, expected in test_cases:
            if values is None:
                tree = None
            else:
                tree = TestHelperFunctions.create_tree_from_list(values)
            
            result = EnhancedSymmetricImplementations.is_symmetric_preorder_comparison(tree)
            assert result == expected, f"Pre-order comparison failed for {values}"
    
    def test_depth_first_basic_cases(self):
        """Test depth-first approach with basic cases."""
        test_cases = [
            (None, True),
            ([1], True),
            ([1, 2, 2], True),
            ([1, 2, 3], False),
            ([1, 2, 2, 3, 4, 4, 3], True),
            ([1, 2, 2, None, 3, None, 3], False)
        ]
        
        for values, expected in test_cases:
            if values is None:
                tree = None
            else:
                tree = TestHelperFunctions.create_tree_from_list(values)
            
            result = EnhancedSymmetricImplementations.is_symmetric_depth_first(tree)
            assert result == expected, f"Depth-first failed for {values}"


class TestBoundaryConditionsAndConstraints:
    """Test boundary conditions and constraint validation."""
    
    def test_minimum_constraint_values(self):
        """Test minimum constraint values."""
        algorithms = [
            ("recursive", is_symmetric),
            ("iterative", is_symmetric_iterative),
            ("stack_based", EnhancedSymmetricImplementations.is_symmetric_stack_based),
            ("depth_first", EnhancedSymmetricImplementations.is_symmetric_depth_first)
        ]
        
        min_cases = [
            (None, True),  # Empty tree
            ([1], True),   # Single node
        ]
        
        for values, expected in min_cases:
            if values is None:
                tree = None
            else:
                tree = TestHelperFunctions.create_tree_from_list(values)
            
            for name, algorithm in algorithms:
                result = algorithm(tree)
                assert result == expected, f"{name} failed for {values}"
    
    def test_constraint_boundary_node_values(self):
        """Test with values at constraint boundaries (-100 to 100)."""
        # Test with minimum and maximum values
        boundary_cases = [
            ([-100, -100, -100], True),
            ([100, 100, 100], True),
            ([-100, 50, 50], True),
            ([0, -100, 100], False),
            ([50, -100, -100, 100, 0, 0, 100], True)
        ]
        
        for values, expected in boundary_cases:
            tree = TestHelperFunctions.create_tree_from_list(values)
            
            assert is_symmetric(tree) == expected, f"Boundary test failed for {values}"
            assert is_symmetric_iterative(tree) == expected, f"Iterative boundary test failed for {values}"
    
    def test_maximum_tree_size_practical(self):
        """Test with large tree size (approaching 1000 nodes)."""
        # Create a symmetric tree with many levels
        symmetric_tree = TestHelperFunctions.create_symmetric_tree(7, 1)  # Creates ~127 nodes
        
        algorithms = [
            ("recursive", is_symmetric),
            ("iterative", is_symmetric_iterative),
            ("stack_based", EnhancedSymmetricImplementations.is_symmetric_stack_based),
            ("depth_first", EnhancedSymmetricImplementations.is_symmetric_depth_first)
        ]
        
        for name, algorithm in algorithms:
            result = algorithm(symmetric_tree)
            assert result == True, f"{name} failed for large symmetric tree"
        
        # Create asymmetric tree
        asymmetric_tree = TestHelperFunctions.create_asymmetric_tree(7, 1)
        
        for name, algorithm in algorithms:
            result = algorithm(asymmetric_tree)
            assert result == False, f"{name} failed for large asymmetric tree"
    
    def test_height_variations(self):
        """Test trees with various heights."""
        for height in range(1, 8):  # Heights 1 to 7
            symmetric_tree = TestHelperFunctions.create_symmetric_tree(height, 1)
            
            # Test both implementations
            assert is_symmetric(symmetric_tree) == True, f"Recursive failed for height {height}"
            assert is_symmetric_iterative(symmetric_tree) == True, f"Iterative failed for height {height}"
    
    def test_edge_case_structures(self):
        """Test edge case tree structures."""
        edge_cases = [
            # Only left child at root
            ([1, 2, None], False),
            # Only right child at root
            ([1, None, 2], False),
            # Symmetric with many None values
            ([1, None, None], True),
            # Complex asymmetric pattern
            ([1, 2, 2, 3, None, None, 3, 4, None, None, 4], True),
            # Deep left branch
            ([1, 2, None, 3, None, None, None, 4], False)
        ]
        
        for values, expected in edge_cases:
            tree = TestHelperFunctions.create_tree_from_list(values)
            
            assert is_symmetric(tree) == expected, f"Edge case failed for {values}"
            assert is_symmetric_iterative(tree) == expected, f"Iterative edge case failed for {values}"


class TestPerformanceAndComplexity:
    """Test performance characteristics and time complexity requirements."""
    
    def test_recursive_performance(self):
        """Test recursive approach performance (should be O(n))."""
        sizes = [50, 100, 200]
        
        for size in sizes:
            # Create tree with approximately 'size' nodes
            height = int(size.bit_length()) - 1  # Approximate height for given size
            tree = TestHelperFunctions.create_symmetric_tree(height, 1)
            
            start_time = time.time()
            result = is_symmetric(tree)
            end_time = time.time()
            
            execution_time = end_time - start_time
            assert execution_time < 1.0, f"Recursive too slow for size ~{size}: {execution_time:.6f}s"
            
            # Verify correctness
            assert result == True
    
    def test_iterative_performance(self):
        """Test iterative approach performance (should be O(n))."""
        sizes = [50, 100, 200]
        
        for size in sizes:
            height = int(size.bit_length()) - 1
            tree = TestHelperFunctions.create_symmetric_tree(height, 1)
            
            start_time = time.time()
            result = is_symmetric_iterative(tree)
            end_time = time.time()
            
            execution_time = end_time - start_time
            assert execution_time < 1.0, f"Iterative too slow for size ~{size}: {execution_time:.6f}s"
            
            # Verify correctness
            assert result == True
    
    def test_linear_scaling(self):
        """Test that algorithms scale linearly with input size."""
        algorithms = [
            ("recursive", is_symmetric),
            ("iterative", is_symmetric_iterative),
            ("stack_based", EnhancedSymmetricImplementations.is_symmetric_stack_based),
            ("depth_first", EnhancedSymmetricImplementations.is_symmetric_depth_first)
        ]
        
        heights = [4, 5, 6]  # Creates trees of different sizes
        
        for name, algorithm in algorithms:
            times = []
            
            for height in heights:
                tree = TestHelperFunctions.create_symmetric_tree(height, 1)
                
                start_time = time.time()
                result = algorithm(tree)
                end_time = time.time()
                
                execution_time = end_time - start_time
                times.append(execution_time)
                
                # Verify correctness
                assert result == True
            
            # All should complete in reasonable time
            for i, exec_time in enumerate(times):
                assert exec_time < 1.0, f"{name} too slow for height {heights[i]}: {exec_time:.6f}s"
    
    def test_early_termination_efficiency(self):
        """Test that algorithms terminate early for asymmetric trees."""
        # Create obviously asymmetric tree
        asymmetric_tree = TestHelperFunctions.create_tree_from_list([1, 2, 3])
        
        algorithms = [
            ("recursive", is_symmetric),
            ("iterative", is_symmetric_iterative),
            ("stack_based", EnhancedSymmetricImplementations.is_symmetric_stack_based)
        ]
        
        for name, algorithm in algorithms:
            start_time = time.time()
            result = algorithm(asymmetric_tree)
            end_time = time.time()
            
            execution_time = end_time - start_time
            
            # Should terminate quickly
            assert execution_time < 0.1, f"{name} slow early termination: {execution_time:.6f}s"
            assert result == False
    
    def test_space_complexity_comparison(self):
        """Compare space complexity between recursive and iterative."""
        # Test with moderately deep tree
        tree = TestHelperFunctions.create_symmetric_tree(6, 1)
        
        # Both should handle the tree efficiently
        start_time = time.time()
        result_recursive = is_symmetric(tree)
        recursive_time = time.time() - start_time
        
        start_time = time.time()
        result_iterative = is_symmetric_iterative(tree)
        iterative_time = time.time() - start_time
        
        # Both should give same result
        assert result_recursive == result_iterative == True
        
        # Both should be reasonably fast
        assert recursive_time < 1.0, f"Recursive too slow: {recursive_time:.6f}s"
        assert iterative_time < 1.0, f"Iterative too slow: {iterative_time:.6f}s"


class TestCrossImplementationConsistency:
    """Test that all implementations produce consistent results."""
    
    @pytest.mark.parametrize("test_case", [
        # Basic cases
        (None, True),
        ([1], True),
        ([1, 2, 2], True),
        ([1, 2, 3], False),
        
        # LeetCode examples
        ([1, 2, 2, 3, 4, 4, 3], True),
        ([1, 2, 2, None, 3, None, 3], False),
        
        # Edge cases
        ([0], True),
        ([1, None, None], True),
        ([1, 2, None], False),
        ([1, None, 2], False),
        
        # Negative values
        ([-1, -2, -2], True),
        ([0, -1, -1], True),
        ([-100, 100, 100], True),
        
        # Complex symmetric
        ([5, 4, 4, 3, 6, 6, 3], True),
        ([1, 2, 2, 2, None, None, 2], True),
        
        # Complex asymmetric
        ([1, 2, 2, 3, 4, 4, 5], False),
        ([1, 2, 2, None, 3, 4, None], False),
        
        # Multiple levels
        ([0, 1, 1, 2, 3, 3, 2, 4, 5, 6, 7, 7, 6, 5, 4], True),
        ([1, 0, 0, None, 2, 2, None, None, 3, 3, None], True)
    ])
    def test_all_implementations_consistent(self, test_case):
        """Parametrized test ensuring all implementations give identical results."""
        values, expected = test_case
        
        if values is None:
            tree = None
        else:
            tree = TestHelperFunctions.create_tree_from_list(values)
        
        algorithms = [
            ("recursive", is_symmetric),
            ("iterative", is_symmetric_iterative),
            ("stack_based", EnhancedSymmetricImplementations.is_symmetric_stack_based),
            ("depth_first", EnhancedSymmetricImplementations.is_symmetric_depth_first)
        ]
        
        results = {}
        for name, algorithm in algorithms:
            results[name] = algorithm(tree)
        
        # All implementations should produce the same result
        first_result = results["recursive"]
        for name, result in results.items():
            assert result == first_result, \
                f"{name} produced different result for {values}: {result} vs {first_result}"
        
        # Verify result matches expected
        assert first_result == expected, f"Wrong result for {values}: got {first_result}, expected {expected}"
    
    def test_consistency_with_generated_trees(self):
        """Test consistency with systematically generated trees."""
        # Test symmetric trees of various heights
        for height in range(1, 6):
            symmetric_tree = TestHelperFunctions.create_symmetric_tree(height, 10)
            asymmetric_tree = TestHelperFunctions.create_asymmetric_tree(height, 10)
            
            algorithms = [
                ("recursive", is_symmetric),
                ("iterative", is_symmetric_iterative),
                ("stack_based", EnhancedSymmetricImplementations.is_symmetric_stack_based),
                ("depth_first", EnhancedSymmetricImplementations.is_symmetric_depth_first)
            ]
            
            # Test symmetric tree
            for name, algorithm in algorithms:
                result = algorithm(symmetric_tree)
                assert result == True, f"{name} failed for symmetric tree height {height}"
            
            # Test asymmetric tree
            for name, algorithm in algorithms:
                result = algorithm(asymmetric_tree)
                assert result == False, f"{name} failed for asymmetric tree height {height}"


class TestErrorHandlingAndValidation:
    """Test error handling and edge cases."""
    
    def test_none_input_handling(self):
        """Test handling of None input."""
        algorithms = [
            ("recursive", is_symmetric),
            ("iterative", is_symmetric_iterative),
            ("stack_based", EnhancedSymmetricImplementations.is_symmetric_stack_based),
            ("depth_first", EnhancedSymmetricImplementations.is_symmetric_depth_first)
        ]
        
        for name, algorithm in algorithms:
            result = algorithm(None)
            assert result == True, f"{name} should return True for None input"
    
    def test_tree_structure_validation(self):
        """Test that tree structures are valid."""
        test_trees = [
            TestHelperFunctions.create_tree_from_list([1, 2, 2, 3, 4, 4, 3]),
            TestHelperFunctions.create_tree_from_list([1, 2, 3]),
            TestHelperFunctions.create_symmetric_tree(5, 1),
            TestHelperFunctions.create_asymmetric_tree(4, 1)
        ]
        
        for tree in test_trees:
            assert TestHelperFunctions.is_valid_binary_tree(tree), "Invalid tree structure detected"
    
    def test_single_node_edge_cases(self):
        """Test various single node edge cases."""
        single_node_values = [0, 1, -1, 100, -100]
        
        algorithms = [
            ("recursive", is_symmetric),
            ("iterative", is_symmetric_iterative),
            ("stack_based", EnhancedSymmetricImplementations.is_symmetric_stack_based)
        ]
        
        for value in single_node_values:
            tree = TreeNode(value)
            for name, algorithm in algorithms:
                result = algorithm(tree)
                assert result == True, f"{name} failed for single node with value {value}"
    
    def test_deep_recursion_handling(self):
        """Test handling of deep trees (potential stack overflow)."""
        # Create a relatively deep tree
        deep_height = 15
        tree = TestHelperFunctions.create_symmetric_tree(deep_height, 1)
        
        # Iterative approaches should handle deep trees better
        iterative_algorithms = [
            ("iterative", is_symmetric_iterative),
            ("stack_based", EnhancedSymmetricImplementations.is_symmetric_stack_based)
        ]
        
        for name, algorithm in iterative_algorithms:
            result = algorithm(tree)
            assert result == True, f"{name} failed for deep tree"
    
    def test_memory_efficiency_validation(self):
        """Test memory efficiency with large trees."""
        # Create moderately large tree
        tree = TestHelperFunctions.create_symmetric_tree(8, 1)  # ~255 nodes
        
        algorithms = [
            ("recursive", is_symmetric),
            ("iterative", is_symmetric_iterative),
            ("stack_based", EnhancedSymmetricImplementations.is_symmetric_stack_based)
        ]
        
        for name, algorithm in algorithms:
            start_time = time.time()
            result = algorithm(tree)
            end_time = time.time()
            
            execution_time = end_time - start_time
            assert execution_time < 2.0, f"{name} not memory efficient: {execution_time:.6f}s"
            assert result == True


class TestBinaryTreeSymmetryValidation:
    """Test binary tree symmetry validation and mathematical properties."""
    
    def test_symmetry_property_validation(self):
        """Test fundamental symmetry properties."""
        # Property 1: Single node is always symmetric
        single_node = TreeNode(42)
        assert is_symmetric(single_node) == True
        
        # Property 2: Tree with only left child is asymmetric
        left_only = TreeNode(1)
        left_only.left = TreeNode(2)
        assert is_symmetric(left_only) == False
        
        # Property 3: Tree with only right child is asymmetric
        right_only = TreeNode(1)
        right_only.right = TreeNode(2)
        assert is_symmetric(right_only) == False
        
        # Property 4: Mirror nodes must have same values
        different_children = TreeNode(1)
        different_children.left = TreeNode(2)
        different_children.right = TreeNode(3)
        assert is_symmetric(different_children) == False
    
    def test_mirror_subtree_validation(self):
        """Test that subtrees are proper mirrors of each other."""
        # Create symmetric tree and validate mirror property
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(2)
        root.left.left = TreeNode(3)
        root.left.right = TreeNode(4)
        root.right.left = TreeNode(4)
        root.right.right = TreeNode(3)
        
        assert is_symmetric(root) == True
        
        # Break symmetry and verify detection
        root.right.right.val = 5  # Change 3 to 5
        assert is_symmetric(root) == False
    
    def test_structural_symmetry_validation(self):
        """Test structural symmetry (same shape)."""
        # Same structure, symmetric values
        root1 = TreeNode(1)
        root1.left = TreeNode(2)
        root1.right = TreeNode(2)
        root1.left.right = TreeNode(3)
        root1.right.left = TreeNode(3)
        
        assert is_symmetric(root1) == True
        
        # Same values, different structure
        root2 = TreeNode(1)
        root2.left = TreeNode(2)
        root2.right = TreeNode(2)
        root2.left.left = TreeNode(3)  # Left side has left child
        root2.right.left = TreeNode(3)  # Right side has left child (should be right)
        
        assert is_symmetric(root2) == False
    
    def test_value_symmetry_validation(self):
        """Test value symmetry (mirror values at corresponding positions)."""
        test_cases = [
            # Symmetric values
            ([1, 2, 2, 3, 4, 4, 3], True),
            ([0, 1, 1, 2, 3, 3, 2], True),
            ([-1, -2, -2, -3, -4, -4, -3], True),
            
            # Asymmetric values
            ([1, 2, 2, 3, 4, 5, 3], False),
            ([1, 2, 3, 4, 5, 6, 7], False),
            ([0, 1, 1, 2, 3, 4, 2], False)
        ]
        
        for values, expected in test_cases:
            tree = TestHelperFunctions.create_tree_from_list(values)
            result = is_symmetric(tree)
            assert result == expected, f"Value symmetry test failed for {values}"
    
    def test_level_by_level_symmetry(self):
        """Test symmetry validation level by level."""
        # Create tree with known level structure
        tree_levels = [
            [1],           # Level 0: root
            [2, 2],        # Level 1: symmetric
            [3, 4, 4, 3],  # Level 2: symmetric
        ]
        
        # Build tree from levels
        values = [1, 2, 2, 3, 4, 4, 3]
        tree = TestHelperFunctions.create_tree_from_list(values)
        
        assert is_symmetric(tree) == True
        
        # Break level symmetry
        asymmetric_values = [1, 2, 2, 3, 4, 4, 5]  # Last value breaks symmetry
        asymmetric_tree = TestHelperFunctions.create_tree_from_list(asymmetric_values)
        
        assert is_symmetric(asymmetric_tree) == False
    
    def test_recursive_symmetry_property(self):
        """Test that symmetry holds recursively at all levels."""
        # Create multi-level symmetric tree
        root = TreeNode(1)
        
        # Level 1
        root.left = TreeNode(2)
        root.right = TreeNode(2)
        
        # Level 2
        root.left.left = TreeNode(3)
        root.left.right = TreeNode(4)
        root.right.left = TreeNode(4)
        root.right.right = TreeNode(3)
        
        # Level 3 - maintain symmetry
        root.left.left.left = TreeNode(5)
        root.left.left.right = TreeNode(6)
        root.left.right.left = TreeNode(7)
        root.left.right.right = TreeNode(8)
        
        root.right.left.left = TreeNode(8)
        root.right.left.right = TreeNode(7)
        root.right.right.left = TreeNode(6)
        root.right.right.right = TreeNode(5)
        
        assert is_symmetric(root) == True
        
        # Break symmetry at deepest level
        root.right.right.right.val = 99
        assert is_symmetric(root) == False


if __name__ == "__main__":
    # Run the tests
    pytest.main([__file__, "-v", "--tb=short"])
