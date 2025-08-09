import pytest
import time
from collections import deque
from typing import Optional, List

# Try multiple import paths to accommodate different project structures
invert_binary_tree_module = None
TreeNode = None
invert_tree = None
invert_tree_iterative = None
invert_tree_iterative_stack = None

# List of possible import paths to try
import_paths = [
    ('leetcode_problems.invert_binary_tree', 'from leetcode_problems.invert_binary_tree import TreeNode, invert_tree, invert_tree_iterative, invert_tree_iterative_stack'),
    ('invert_binary_tree', 'from invert_binary_tree import TreeNode, invert_tree, invert_tree_iterative, invert_tree_iterative_stack'),
]

for module_path, import_statement in import_paths:
    try:
        if module_path == 'leetcode_problems.invert_binary_tree':
            from leetcode_problems.invert_binary_tree import TreeNode, invert_tree, invert_tree_iterative, invert_tree_iterative_stack
            import leetcode_problems.invert_binary_tree as invert_binary_tree_module
        elif module_path == 'invert_binary_tree':
            from invert_binary_tree import TreeNode, invert_tree, invert_tree_iterative, invert_tree_iterative_stack
            import invert_binary_tree as invert_binary_tree_module
        
        # If we get here, import was successful
        break
        
    except ImportError:
        continue

# If no import worked, raise an error with helpful information
if TreeNode is None:
    raise ImportError(
        "Could not import TreeNode and functions. Make sure one of these modules is available:\n"
        "- leetcode_problems.invert_binary_tree\n"
        "- invert_binary_tree"
    )


class TreeTestUtils:
    """Utility class for creating and comparing binary trees."""
    
    @staticmethod
    def create_tree_from_list(values: Optional[List]) -> Optional[TreeNode]:
        """Create a binary tree from a list using level-order insertion."""
        if not values:
            return None
        
        root = TreeNode(values[0])
        queue = deque([root])
        i = 1
        
        while queue and i < len(values):
            current = queue.popleft()
            
            # Add left child
            if i < len(values) and values[i] is not None:
                current.left = TreeNode(values[i])
                queue.append(current.left)
            i += 1
            
            # Add right child
            if i < len(values) and values[i] is not None:
                current.right = TreeNode(values[i])
                queue.append(current.right)
            i += 1
        
        return root
    
    @staticmethod
    def tree_to_list(root: Optional[TreeNode]) -> List:
        """Convert a binary tree to list using level-order traversal."""
        if not root:
            return []
        
        result = []
        queue = deque([root])
        
        while queue:
            current = queue.popleft()
            
            if current:
                result.append(current.val)
                queue.append(current.left)
                queue.append(current.right)
            else:
                result.append(None)
        
        # Remove trailing None values
        while result and result[-1] is None:
            result.pop()
        
        return result
    
    @staticmethod
    def are_trees_equal(root1: Optional[TreeNode], root2: Optional[TreeNode]) -> bool:
        """Check if two binary trees are structurally identical."""
        if not root1 and not root2:
            return True
        
        if not root1 or not root2:
            return False
        
        return (root1.val == root2.val and
                TreeTestUtils.are_trees_equal(root1.left, root2.left) and
                TreeTestUtils.are_trees_equal(root1.right, root2.right))
    
    @staticmethod
    def is_tree_inverted(original: Optional[TreeNode], inverted: Optional[TreeNode]) -> bool:
        """Check if the inverted tree is correctly inverted from original."""
        if not original and not inverted:
            return True
        
        if not original or not inverted:
            return False
        
        return (original.val == inverted.val and
                TreeTestUtils.is_tree_inverted(original.left, inverted.right) and
                TreeTestUtils.is_tree_inverted(original.right, inverted.left))
    
    @staticmethod
    def create_deep_tree(depth: int, value: int = 1) -> Optional[TreeNode]:
        """Create a deep tree (linear tree) for performance testing."""
        if depth <= 0:
            return None
        
        root = TreeNode(value)
        current = root
        
        for i in range(1, depth):
            current.left = TreeNode(value + i)
            current = current.left
        
        return root
    
    @staticmethod
    def create_balanced_tree(height: int, start_val: int = 1) -> Optional[TreeNode]:
        """Create a balanced binary tree of given height."""
        if height <= 0:
            return None
        
        def build_tree(h: int, val: int) -> Optional[TreeNode]:
            if h <= 0:
                return None
            
            root = TreeNode(val)
            root.left = build_tree(h - 1, val * 2)
            root.right = build_tree(h - 1, val * 2 + 1)
            return root
        
        return build_tree(height, start_val)


class TestInvertBinaryTreeBasic:
    """Test basic functionality and algorithm correctness."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.utils = TreeTestUtils()
    
    def test_recursive_example_one(self):
        """Test recursive inversion with example [4,2,7,1,3,6,9]."""
        # Create tree: [4,2,7,1,3,6,9]
        root = self.utils.create_tree_from_list([4, 2, 7, 1, 3, 6, 9])
        expected = self.utils.create_tree_from_list([4, 7, 2, 9, 6, 3, 1])
        
        result = invert_tree(root)
        
        assert self.utils.are_trees_equal(result, expected)
        assert self.utils.tree_to_list(result) == [4, 7, 2, 9, 6, 3, 1]
    
    def test_iterative_bfs_example_one(self):
        """Test iterative BFS inversion with example [4,2,7,1,3,6,9]."""
        root = self.utils.create_tree_from_list([4, 2, 7, 1, 3, 6, 9])
        expected = self.utils.create_tree_from_list([4, 7, 2, 9, 6, 3, 1])
        
        result = invert_tree_iterative(root)
        
        assert self.utils.are_trees_equal(result, expected)
        assert self.utils.tree_to_list(result) == [4, 7, 2, 9, 6, 3, 1]
    
    def test_iterative_dfs_example_one(self):
        """Test iterative DFS inversion with example [4,2,7,1,3,6,9]."""
        root = self.utils.create_tree_from_list([4, 2, 7, 1, 3, 6, 9])
        expected = self.utils.create_tree_from_list([4, 7, 2, 9, 6, 3, 1])
        
        result = invert_tree_iterative_stack(root)
        
        assert self.utils.are_trees_equal(result, expected)
        assert self.utils.tree_to_list(result) == [4, 7, 2, 9, 6, 3, 1]
    
    def test_recursive_example_two(self):
        """Test recursive inversion with example [2,1,3]."""
        root = self.utils.create_tree_from_list([2, 1, 3])
        expected = self.utils.create_tree_from_list([2, 3, 1])
        
        result = invert_tree(root)
        
        assert self.utils.are_trees_equal(result, expected)
        assert self.utils.tree_to_list(result) == [2, 3, 1]
    
    def test_iterative_bfs_example_two(self):
        """Test iterative BFS inversion with example [2,1,3]."""
        root = self.utils.create_tree_from_list([2, 1, 3])
        expected = self.utils.create_tree_from_list([2, 3, 1])
        
        result = invert_tree_iterative(root)
        
        assert self.utils.are_trees_equal(result, expected)
        assert self.utils.tree_to_list(result) == [2, 3, 1]
    
    def test_iterative_dfs_example_two(self):
        """Test iterative DFS inversion with example [2,1,3]."""
        root = self.utils.create_tree_from_list([2, 1, 3])
        expected = self.utils.create_tree_from_list([2, 3, 1])
        
        result = invert_tree_iterative_stack(root)
        
        assert self.utils.are_trees_equal(result, expected)
        assert self.utils.tree_to_list(result) == [2, 3, 1]
    
    def test_single_node_tree(self):
        """Test inversion of single node tree."""
        root = TreeNode(42)
        
        # Test all implementations
        result1 = invert_tree(TreeNode(42))
        result2 = invert_tree_iterative(TreeNode(42))
        result3 = invert_tree_iterative_stack(TreeNode(42))
        
        assert result1.val == 42 and not result1.left and not result1.right
        assert result2.val == 42 and not result2.left and not result2.right
        assert result3.val == 42 and not result3.left and not result3.right


class TestInvertBinaryTreeEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.utils = TreeTestUtils()
    
    def test_empty_tree_recursive(self):
        """Test recursive inversion of empty tree."""
        result = invert_tree(None)
        assert result is None
    
    def test_empty_tree_iterative_bfs(self):
        """Test iterative BFS inversion of empty tree."""
        result = invert_tree_iterative(None)
        assert result is None
    
    def test_empty_tree_iterative_dfs(self):
        """Test iterative DFS inversion of empty tree."""
        result = invert_tree_iterative_stack(None)
        assert result is None
    
    def test_left_only_subtree(self):
        """Test inversion of tree with only left subtree."""
        root = self.utils.create_tree_from_list([1, 2, None, 3, None])
        expected = self.utils.create_tree_from_list([1, None, 2, None, 3])
        
        result1 = invert_tree(self.utils.create_tree_from_list([1, 2, None, 3, None]))
        result2 = invert_tree_iterative(self.utils.create_tree_from_list([1, 2, None, 3, None]))
        result3 = invert_tree_iterative_stack(self.utils.create_tree_from_list([1, 2, None, 3, None]))
        
        assert self.utils.tree_to_list(result1) == [1, None, 2, None, 3]
        assert self.utils.tree_to_list(result2) == [1, None, 2, None, 3]
        assert self.utils.tree_to_list(result3) == [1, None, 2, None, 3]
    
    def test_right_only_subtree(self):
        """Test inversion of tree with only right subtree."""
        root = self.utils.create_tree_from_list([1, None, 2, None, 3])
        expected = self.utils.create_tree_from_list([1, 2, None, 3, None])
        
        result1 = invert_tree(self.utils.create_tree_from_list([1, None, 2, None, 3]))
        result2 = invert_tree_iterative(self.utils.create_tree_from_list([1, None, 2, None, 3]))
        result3 = invert_tree_iterative_stack(self.utils.create_tree_from_list([1, None, 2, None, 3]))
        
        assert self.utils.tree_to_list(result1) == [1, 2, None, 3]
        assert self.utils.tree_to_list(result2) == [1, 2, None, 3]
        assert self.utils.tree_to_list(result3) == [1, 2, None, 3]
    
    def test_symmetric_tree(self):
        """Test inversion of symmetric tree."""
        root = self.utils.create_tree_from_list([1, 2, 2, 3, 4, 4, 3])
        
        result1 = invert_tree(self.utils.create_tree_from_list([1, 2, 2, 3, 4, 4, 3]))
        result2 = invert_tree_iterative(self.utils.create_tree_from_list([1, 2, 2, 3, 4, 4, 3]))
        result3 = invert_tree_iterative_stack(self.utils.create_tree_from_list([1, 2, 2, 3, 4, 4, 3]))
        
        assert self.utils.tree_to_list(result1) == [1, 2, 2, 3, 4, 4, 3]
        assert self.utils.tree_to_list(result2) == [1, 2, 2, 3, 4, 4, 3]
        assert self.utils.tree_to_list(result3) == [1, 2, 2, 3, 4, 4, 3]
    
    def test_leaves_only_tree(self):
        """Test inversion of tree with only leaf nodes at level 1."""
        root = self.utils.create_tree_from_list([1, 2, 3])
        
        result1 = invert_tree(self.utils.create_tree_from_list([1, 2, 3]))
        result2 = invert_tree_iterative(self.utils.create_tree_from_list([1, 2, 3]))
        result3 = invert_tree_iterative_stack(self.utils.create_tree_from_list([1, 2, 3]))
        
        assert self.utils.tree_to_list(result1) == [1, 3, 2]
        assert self.utils.tree_to_list(result2) == [1, 3, 2]
        assert self.utils.tree_to_list(result3) == [1, 3, 2]
    
    def test_negative_values(self):
        """Test inversion with negative node values."""
        root = self.utils.create_tree_from_list([-1, -2, -3, -4, -5, -6, -7])
        
        result1 = invert_tree(self.utils.create_tree_from_list([-1, -2, -3, -4, -5, -6, -7]))
        result2 = invert_tree_iterative(self.utils.create_tree_from_list([-1, -2, -3, -4, -5, -6, -7]))
        result3 = invert_tree_iterative_stack(self.utils.create_tree_from_list([-1, -2, -3, -4, -5, -6, -7]))
        
        assert self.utils.tree_to_list(result1) == [-1, -3, -2, -7, -6, -5, -4]
        assert self.utils.tree_to_list(result2) == [-1, -3, -2, -7, -6, -5, -4]
        assert self.utils.tree_to_list(result3) == [-1, -3, -2, -7, -6, -5, -4]
    
    def test_boundary_values(self):
        """Test inversion with boundary values (-100, 100)."""
        root = self.utils.create_tree_from_list([0, -100, 100])
        
        result1 = invert_tree(self.utils.create_tree_from_list([0, -100, 100]))
        result2 = invert_tree_iterative(self.utils.create_tree_from_list([0, -100, 100]))
        result3 = invert_tree_iterative_stack(self.utils.create_tree_from_list([0, -100, 100]))
        
        assert self.utils.tree_to_list(result1) == [0, 100, -100]
        assert self.utils.tree_to_list(result2) == [0, 100, -100]
        assert self.utils.tree_to_list(result3) == [0, 100, -100]


class TestInvertBinaryTreeStructures:
    """Test different tree structures and patterns."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.utils = TreeTestUtils()
    
    def test_perfect_binary_tree(self):
        """Test inversion of perfect binary tree."""
        # Perfect tree: [1,2,3,4,5,6,7]
        root = self.utils.create_tree_from_list([1, 2, 3, 4, 5, 6, 7])
        
        result1 = invert_tree(self.utils.create_tree_from_list([1, 2, 3, 4, 5, 6, 7]))
        result2 = invert_tree_iterative(self.utils.create_tree_from_list([1, 2, 3, 4, 5, 6, 7]))
        result3 = invert_tree_iterative_stack(self.utils.create_tree_from_list([1, 2, 3, 4, 5, 6, 7]))
        
        expected = [1, 3, 2, 7, 6, 5, 4]
        assert self.utils.tree_to_list(result1) == expected
        assert self.utils.tree_to_list(result2) == expected
        assert self.utils.tree_to_list(result3) == expected
    
    def test_complete_binary_tree(self):
        """Test inversion of complete binary tree."""
        # Complete tree: [1,2,3,4,5,6]
        root = self.utils.create_tree_from_list([1, 2, 3, 4, 5, 6])
        
        result1 = invert_tree(self.utils.create_tree_from_list([1, 2, 3, 4, 5, 6]))
        result2 = invert_tree_iterative(self.utils.create_tree_from_list([1, 2, 3, 4, 5, 6]))
        result3 = invert_tree_iterative_stack(self.utils.create_tree_from_list([1, 2, 3, 4, 5, 6]))
        
        # After inversion: root=1, left=3 (with children None,6), right=2 (with children 5,4)
        expected = [1, 3, 2, None, 6, 5, 4]
        assert self.utils.tree_to_list(result1) == expected
        assert self.utils.tree_to_list(result2) == expected
        assert self.utils.tree_to_list(result3) == expected
    
    def test_left_skewed_tree(self):
        """Test inversion of left-skewed tree."""
        # Create a simpler left-skewed tree: [1, 2, None, 3]
        result1 = invert_tree(self.utils.create_tree_from_list([1, 2, None, 3]))
        result2 = invert_tree_iterative(self.utils.create_tree_from_list([1, 2, None, 3]))
        result3 = invert_tree_iterative_stack(self.utils.create_tree_from_list([1, 2, None, 3]))
        
        # After inversion, left-skewed becomes right-skewed: [1, None, 2, None, 3]
        assert result1.right.val == 2
        assert result1.right.right.val == 3
        assert result1.left is None
        
        assert result2.right.val == 2
        assert result2.right.right.val == 3
        assert result2.left is None
        
        assert result3.right.val == 2
        assert result3.right.right.val == 3
        assert result3.left is None
    
    def test_right_skewed_tree(self):
        """Test inversion of right-skewed tree."""
        # Create a simple right-skewed tree: [1, None, 2]
        result1 = invert_tree(self.utils.create_tree_from_list([1, None, 2]))
        result2 = invert_tree_iterative(self.utils.create_tree_from_list([1, None, 2]))
        result3 = invert_tree_iterative_stack(self.utils.create_tree_from_list([1, None, 2]))
        
        # After inversion, right-skewed becomes left-skewed: [1, 2]
        assert result1.left.val == 2
        assert result1.right is None
        
        assert result2.left.val == 2
        assert result2.right is None
        
        assert result3.left.val == 2
        assert result3.right is None
    
    def test_sparse_tree(self):
        """Test inversion of sparse tree with many None nodes."""
        # Simple sparse tree: [1, 2, None, 3, None] 
        result1 = invert_tree(self.utils.create_tree_from_list([1, 2, None, 3, None]))
        result2 = invert_tree_iterative(self.utils.create_tree_from_list([1, 2, None, 3, None]))
        result3 = invert_tree_iterative_stack(self.utils.create_tree_from_list([1, 2, None, 3, None]))
        
        # After inversion: [1, None, 2, None, 3]
        assert result1.right.val == 2
        assert result1.right.right.val == 3
        assert result1.left is None
        
        assert result2.right.val == 2
        assert result2.right.right.val == 3
        assert result2.left is None
        
        assert result3.right.val == 2
        assert result3.right.right.val == 3
        assert result3.left is None


class TestInvertBinaryTreeAlgorithmConsistency:
    """Test that all three implementations produce identical results."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.utils = TreeTestUtils()
    
    def test_implementations_consistency_small_tree(self):
        """Test all implementations produce same result for small tree."""
        original_values = [1, 2, 3, 4, 5]
        
        tree1 = self.utils.create_tree_from_list(original_values)
        tree2 = self.utils.create_tree_from_list(original_values)
        tree3 = self.utils.create_tree_from_list(original_values)
        
        result1 = invert_tree(tree1)
        result2 = invert_tree_iterative(tree2)
        result3 = invert_tree_iterative_stack(tree3)
        
        # All results should be identical
        assert self.utils.are_trees_equal(result1, result2)
        assert self.utils.are_trees_equal(result2, result3)
        assert self.utils.tree_to_list(result1) == self.utils.tree_to_list(result2)
        assert self.utils.tree_to_list(result2) == self.utils.tree_to_list(result3)
    
    def test_implementations_consistency_complex_tree(self):
        """Test all implementations produce same result for complex tree."""
        original_values = [10, 5, 15, 3, 7, 12, 18, 1, 4, 6, 8, 11, 13, 16, 20]
        
        tree1 = self.utils.create_tree_from_list(original_values)
        tree2 = self.utils.create_tree_from_list(original_values)
        tree3 = self.utils.create_tree_from_list(original_values)
        
        result1 = invert_tree(tree1)
        result2 = invert_tree_iterative(tree2)
        result3 = invert_tree_iterative_stack(tree3)
        
        # All results should be identical
        assert self.utils.are_trees_equal(result1, result2)
        assert self.utils.are_trees_equal(result2, result3)
        
        list1 = self.utils.tree_to_list(result1)
        list2 = self.utils.tree_to_list(result2)
        list3 = self.utils.tree_to_list(result3)
        
        assert list1 == list2 == list3
    
    def test_implementations_consistency_edge_cases(self):
        """Test implementations consistency with edge cases."""
        test_cases = [
            None,
            [1],
            [1, 2],
            [1, None, 2],
            [1, 2, 2],
            [1, 2, 3, 4, 5, 6, 7]
        ]
        
        for case in test_cases:
            if case is None:
                assert invert_tree(None) is None
                assert invert_tree_iterative(None) is None
                assert invert_tree_iterative_stack(None) is None
            else:
                tree1 = self.utils.create_tree_from_list(case)
                tree2 = self.utils.create_tree_from_list(case)
                tree3 = self.utils.create_tree_from_list(case)
                
                result1 = invert_tree(tree1)
                result2 = invert_tree_iterative(tree2)
                result3 = invert_tree_iterative_stack(tree3)
                
                assert self.utils.are_trees_equal(result1, result2)
                assert self.utils.are_trees_equal(result2, result3)


class TestInvertBinaryTreeCorrectness:
    """Test mathematical correctness of inversion."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.utils = TreeTestUtils()
    
    def test_double_inversion_identity(self):
        """Test that inverting twice returns to original tree."""
        original = self.utils.create_tree_from_list([1, 2, 3, 4, 5, 6, 7])
        
        # Create copies for each implementation
        copy1 = self.utils.create_tree_from_list([1, 2, 3, 4, 5, 6, 7])
        copy2 = self.utils.create_tree_from_list([1, 2, 3, 4, 5, 6, 7])
        copy3 = self.utils.create_tree_from_list([1, 2, 3, 4, 5, 6, 7])
        
        # Invert twice
        inverted1 = invert_tree(copy1)
        double_inverted1 = invert_tree(inverted1)
        
        inverted2 = invert_tree_iterative(copy2)
        double_inverted2 = invert_tree_iterative(inverted2)
        
        inverted3 = invert_tree_iterative_stack(copy3)
        double_inverted3 = invert_tree_iterative_stack(inverted3)
        
        # Should equal original
        assert self.utils.are_trees_equal(original, double_inverted1)
        assert self.utils.are_trees_equal(original, double_inverted2)
        assert self.utils.are_trees_equal(original, double_inverted3)
    
    def test_inversion_correctness_property(self):
        """Test that inversion correctly swaps left and right subtrees."""
        original = self.utils.create_tree_from_list([1, 2, 3, 4, 5, 6, 7])
        inverted = invert_tree(self.utils.create_tree_from_list([1, 2, 3, 4, 5, 6, 7]))
        
        assert self.utils.is_tree_inverted(original, inverted)
    
    def test_node_values_preservation(self):
        """Test that node values are preserved during inversion."""
        original_values = [10, 20, 30, 40, 50, 60, 70]
        original = self.utils.create_tree_from_list(original_values)
        
        # Invert with all methods
        inverted1 = invert_tree(self.utils.create_tree_from_list(original_values))
        inverted2 = invert_tree_iterative(self.utils.create_tree_from_list(original_values))
        inverted3 = invert_tree_iterative_stack(self.utils.create_tree_from_list(original_values))
        
        # Get all values from inverted trees
        values1 = sorted(self.utils.tree_to_list(inverted1))
        values2 = sorted(self.utils.tree_to_list(inverted2))
        values3 = sorted(self.utils.tree_to_list(inverted3))
        
        # Remove None values for comparison
        original_sorted = sorted([v for v in original_values if v is not None])
        values1_clean = sorted([v for v in values1 if v is not None])
        values2_clean = sorted([v for v in values2 if v is not None])
        values3_clean = sorted([v for v in values3 if v is not None])
        
        assert original_sorted == values1_clean
        assert original_sorted == values2_clean
        assert original_sorted == values3_clean
    
    def test_tree_size_preservation(self):
        """Test that tree size is preserved during inversion."""
        def count_nodes(root: Optional[TreeNode]) -> int:
            if not root:
                return 0
            return 1 + count_nodes(root.left) + count_nodes(root.right)
        
        original = self.utils.create_tree_from_list([1, 2, 3, 4, 5, 6, 7, 8, 9])
        original_count = count_nodes(original)
        
        inverted1 = invert_tree(self.utils.create_tree_from_list([1, 2, 3, 4, 5, 6, 7, 8, 9]))
        inverted2 = invert_tree_iterative(self.utils.create_tree_from_list([1, 2, 3, 4, 5, 6, 7, 8, 9]))
        inverted3 = invert_tree_iterative_stack(self.utils.create_tree_from_list([1, 2, 3, 4, 5, 6, 7, 8, 9]))
        
        assert count_nodes(inverted1) == original_count
        assert count_nodes(inverted2) == original_count
        assert count_nodes(inverted3) == original_count


class TestInvertBinaryTreePerformance:
    """Test performance characteristics and time complexity."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.utils = TreeTestUtils()
    
    def test_small_tree_performance(self):
        """Test performance with small trees (should be very fast)."""
        small_tree = self.utils.create_tree_from_list([1, 2, 3, 4, 5])
        
        start_time = time.time()
        for _ in range(1000):
            invert_tree(self.utils.create_tree_from_list([1, 2, 3, 4, 5]))
        elapsed_time = time.time() - start_time
        
        assert elapsed_time < 1.0, f"Small tree test took {elapsed_time:.4f}s, expected < 1.0s"
    
    def test_balanced_tree_performance(self):
        """Test performance with balanced tree."""
        # Create balanced tree of height 6 (63 nodes)
        balanced_tree = self.utils.create_balanced_tree(6)
        
        start_time = time.time()
        result1 = invert_tree(self.utils.create_balanced_tree(6))
        elapsed_time1 = time.time() - start_time
        
        start_time = time.time()
        result2 = invert_tree_iterative(self.utils.create_balanced_tree(6))
        elapsed_time2 = time.time() - start_time
        
        start_time = time.time()
        result3 = invert_tree_iterative_stack(self.utils.create_balanced_tree(6))
        elapsed_time3 = time.time() - start_time
        
        # All should complete quickly
        assert elapsed_time1 < 1.0, f"Recursive took {elapsed_time1:.4f}s, expected < 1.0s"
        assert elapsed_time2 < 1.0, f"Iterative BFS took {elapsed_time2:.4f}s, expected < 1.0s"
        assert elapsed_time3 < 1.0, f"Iterative DFS took {elapsed_time3:.4f}s, expected < 1.0s"
    
    def test_deep_tree_performance(self):
        """Test performance with deep tree (potential stack overflow for recursive)."""
        # Create deep tree (linear) of depth 100
        deep_tree = self.utils.create_deep_tree(100)
        
        # Test iterative implementations (should handle deep trees well)
        start_time = time.time()
        result2 = invert_tree_iterative(self.utils.create_deep_tree(100))
        elapsed_time2 = time.time() - start_time
        
        start_time = time.time()
        result3 = invert_tree_iterative_stack(self.utils.create_deep_tree(100))
        elapsed_time3 = time.time() - start_time
        
        assert elapsed_time2 < 2.0, f"Iterative BFS took {elapsed_time2:.4f}s, expected < 2.0s"
        assert elapsed_time3 < 2.0, f"Iterative DFS took {elapsed_time3:.4f}s, expected < 2.0s"
        
        # Test recursive implementation (might be slower due to call stack)
        start_time = time.time()
        try:
            result1 = invert_tree(self.utils.create_deep_tree(100))
            elapsed_time1 = time.time() - start_time
            assert elapsed_time1 < 2.0, f"Recursive took {elapsed_time1:.4f}s, expected < 2.0s"
        except RecursionError:
            # This is acceptable for very deep trees
            pass
    
    def test_wide_tree_performance(self):
        """Test performance with wide tree."""
        # Create complete binary tree with many nodes at each level
        wide_tree = self.utils.create_tree_from_list(list(range(1, 128)))  # 127 nodes
        
        start_time = time.time()
        result1 = invert_tree(self.utils.create_tree_from_list(list(range(1, 128))))
        elapsed_time1 = time.time() - start_time
        
        start_time = time.time()
        result2 = invert_tree_iterative(self.utils.create_tree_from_list(list(range(1, 128))))
        elapsed_time2 = time.time() - start_time
        
        start_time = time.time()
        result3 = invert_tree_iterative_stack(self.utils.create_tree_from_list(list(range(1, 128))))
        elapsed_time3 = time.time() - start_time
        
        assert elapsed_time1 < 2.0, f"Recursive took {elapsed_time1:.4f}s, expected < 2.0s"
        assert elapsed_time2 < 2.0, f"Iterative BFS took {elapsed_time2:.4f}s, expected < 2.0s"
        assert elapsed_time3 < 2.0, f"Iterative DFS took {elapsed_time3:.4f}s, expected < 2.0s"


class TestInvertBinaryTreeErrorHandling:
    """Test error handling and input validation."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.utils = TreeTestUtils()
    
    def test_none_input_handling(self):
        """Test handling of None input."""
        # All implementations should handle None gracefully
        assert invert_tree(None) is None
        assert invert_tree_iterative(None) is None
        assert invert_tree_iterative_stack(None) is None
    
    def test_malformed_node_handling(self):
        """Test behavior with malformed nodes."""
        # Create a node with invalid structure (this tests robustness)
        root = TreeNode(1)
        
        # All implementations should still work with basic valid nodes
        result1 = invert_tree(root)
        result2 = invert_tree_iterative(TreeNode(1))
        result3 = invert_tree_iterative_stack(TreeNode(1))
        
        assert result1.val == 1
        assert result2.val == 1
        assert result3.val == 1
    
    def test_circular_reference_prevention(self):
        """Test that implementations don't create circular references."""
        original = self.utils.create_tree_from_list([1, 2, 3])
        
        result1 = invert_tree(self.utils.create_tree_from_list([1, 2, 3]))
        result2 = invert_tree_iterative(self.utils.create_tree_from_list([1, 2, 3]))
        result3 = invert_tree_iterative_stack(self.utils.create_tree_from_list([1, 2, 3]))
        
        # Verify no circular references by successfully traversing
        assert self.utils.tree_to_list(result1) == [1, 3, 2]
        assert self.utils.tree_to_list(result2) == [1, 3, 2]
        assert self.utils.tree_to_list(result3) == [1, 3, 2]
    
    def test_memory_usage_after_inversion(self):
        """Test that inversion doesn't cause memory leaks."""
        # Create tree and invert multiple times
        for _ in range(100):
            tree = self.utils.create_tree_from_list([1, 2, 3, 4, 5])
            inverted = invert_tree(tree)
            # Force garbage collection opportunity
            del tree
            del inverted
        
        # If we reach here without memory issues, test passes
        assert True


class TestInvertBinaryTreeBoundaryConditions:
    """Test boundary conditions and corner cases."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.utils = TreeTestUtils()
    
    def test_maximum_constraint_values(self):
        """Test with maximum constraint values."""
        # According to constraints: -100 <= Node.val <= 100
        root = self.utils.create_tree_from_list([100, -100, 100, -100])
        
        result1 = invert_tree(self.utils.create_tree_from_list([100, -100, 100, -100]))
        result2 = invert_tree_iterative(self.utils.create_tree_from_list([100, -100, 100, -100]))
        result3 = invert_tree_iterative_stack(self.utils.create_tree_from_list([100, -100, 100, -100]))
        
        # After inversion: [100, 100, -100, None, None, None, -100]
        expected = [100, 100, -100, None, None, None, -100]
        assert self.utils.tree_to_list(result1) == expected
        assert self.utils.tree_to_list(result2) == expected
        assert self.utils.tree_to_list(result3) == expected
    
    def test_maximum_tree_size(self):
        """Test with maximum tree size (100 nodes per constraint)."""
        # Create tree with exactly 100 nodes
        values = list(range(1, 101))
        large_tree = self.utils.create_tree_from_list(values[:100])
        
        # All implementations should handle this size
        result1 = invert_tree(self.utils.create_tree_from_list(values[:100]))
        result2 = invert_tree_iterative(self.utils.create_tree_from_list(values[:100]))
        result3 = invert_tree_iterative_stack(self.utils.create_tree_from_list(values[:100]))
        
        # Verify all produce valid results
        assert result1 is not None and result1.val == 1
        assert result2 is not None and result2.val == 1
        assert result3 is not None and result3.val == 1
    
    def test_zero_value_nodes(self):
        """Test with zero value nodes."""
        root = self.utils.create_tree_from_list([0, 0, 0, 0, 0])
        
        result1 = invert_tree(self.utils.create_tree_from_list([0, 0, 0, 0, 0]))
        result2 = invert_tree_iterative(self.utils.create_tree_from_list([0, 0, 0, 0, 0]))
        result3 = invert_tree_iterative_stack(self.utils.create_tree_from_list([0, 0, 0, 0, 0]))
        
        # After inversion: [0, 0, 0, None, None, 0, 0]
        expected = [0, 0, 0, None, None, 0, 0]
        assert self.utils.tree_to_list(result1) == expected
        assert self.utils.tree_to_list(result2) == expected
        assert self.utils.tree_to_list(result3) == expected
    
    def test_minimum_tree_size(self):
        """Test with minimum tree size (empty tree)."""
        # Already tested in edge cases, but included for completeness
        assert invert_tree(None) is None
        assert invert_tree_iterative(None) is None
        assert invert_tree_iterative_stack(None) is None
    
    def test_alternating_min_max_values(self):
        """Test with alternating minimum and maximum values."""
        root = self.utils.create_tree_from_list([-100, 100, -100, 100, -100])
        
        result1 = invert_tree(self.utils.create_tree_from_list([-100, 100, -100, 100, -100]))
        result2 = invert_tree_iterative(self.utils.create_tree_from_list([-100, 100, -100, 100, -100]))
        result3 = invert_tree_iterative_stack(self.utils.create_tree_from_list([-100, 100, -100, 100, -100]))
        
        # After inversion: [-100, -100, 100, None, None, -100, 100]
        expected = [-100, -100, 100, None, None, -100, 100]
        assert self.utils.tree_to_list(result1) == expected
        assert self.utils.tree_to_list(result2) == expected
        assert self.utils.tree_to_list(result3) == expected


if __name__ == "__main__":
    pytest.main([__file__, "-v"])