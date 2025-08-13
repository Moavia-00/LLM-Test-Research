"""
Comprehensive pytest unit tests for serialize_deserialize_binary_tree.py

Tests cover:
- All code paths and branches
- Edge cases and boundary conditions
- Performance considerations
- Error handling validation
"""

import pytest
from leetcode_problems.serialize_deserialize_binary_tree import Codec


class TreeNode:
    """Binary tree node definition for testing."""
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None

    def __eq__(self, other):
        """Compare two trees for equality."""
        if not other:
            return False
        return (self.val == other.val and 
                self.left == other.left and 
                self.right == other.right)


def build_tree_from_list(values):
    """Helper function to build tree from level-order list."""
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


def trees_equal(tree1, tree2):
    """Compare two trees for structural and value equality."""
    if not tree1 and not tree2:
        return True
    if not tree1 or not tree2:
        return False
    return (tree1.val == tree2.val and 
            trees_equal(tree1.left, tree2.left) and 
            trees_equal(tree1.right, tree2.right))


def tree_to_list(root):
    """Convert tree to level-order list for easier comparison."""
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


class TestCodec:
    """Test class for Codec serialization/deserialization."""

    def setup_method(self):
        """Set up test fixtures."""
        self.codec = Codec()

    def test_empty_tree(self):
        """Test serialization and deserialization of empty tree."""
        root = None
        serialized = self.codec.serialize(root)
        deserialized = self.codec.deserialize(serialized)
        
        assert serialized == "#,"
        assert deserialized is None

    def test_single_node_tree(self):
        """Test single node tree."""
        root = TreeNode(1)
        serialized = self.codec.serialize(root)
        deserialized = self.codec.deserialize(serialized)
        
        assert serialized == "1,#,#,"
        assert deserialized.val == 1
        assert deserialized.left is None
        assert deserialized.right is None

    def test_two_node_left_child(self):
        """Test tree with only left child."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        
        serialized = self.codec.serialize(root)
        deserialized = self.codec.deserialize(serialized)
        
        assert serialized == "1,2,#,#,#,"
        assert trees_equal(root, deserialized)

    def test_two_node_right_child(self):
        """Test tree with only right child."""
        root = TreeNode(1)
        root.right = TreeNode(2)
        
        serialized = self.codec.serialize(root)
        deserialized = self.codec.deserialize(serialized)
        
        assert serialized == "1,#,2,#,#,"
        assert trees_equal(root, deserialized)

    def test_complete_binary_tree(self):
        """Test complete binary tree."""
        # Tree: [1,2,3,4,5,6,7]
        root = build_tree_from_list([1, 2, 3, 4, 5, 6, 7])
        
        serialized = self.codec.serialize(root)
        deserialized = self.codec.deserialize(serialized)
        
        assert trees_equal(root, deserialized)
        assert tree_to_list(deserialized) == [1, 2, 3, 4, 5, 6, 7]

    def test_unbalanced_tree_left_skewed(self):
        """Test left-skewed tree."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.left.left = TreeNode(3)
        root.left.left.left = TreeNode(4)
        
        serialized = self.codec.serialize(root)
        deserialized = self.codec.deserialize(serialized)
        
        assert trees_equal(root, deserialized)

    def test_unbalanced_tree_right_skewed(self):
        """Test right-skewed tree."""
        root = TreeNode(1)
        root.right = TreeNode(2)
        root.right.right = TreeNode(3)
        root.right.right.right = TreeNode(4)
        
        serialized = self.codec.serialize(root)
        deserialized = self.codec.deserialize(serialized)
        
        assert trees_equal(root, deserialized)

    def test_negative_values(self):
        """Test tree with negative values."""
        root = TreeNode(-1)
        root.left = TreeNode(-2)
        root.right = TreeNode(-3)
        
        serialized = self.codec.serialize(root)
        deserialized = self.codec.deserialize(serialized)
        
        assert trees_equal(root, deserialized)
        assert deserialized.val == -1
        assert deserialized.left.val == -2
        assert deserialized.right.val == -3

    def test_zero_values(self):
        """Test tree with zero values."""
        root = TreeNode(0)
        root.left = TreeNode(0)
        root.right = TreeNode(0)
        
        serialized = self.codec.serialize(root)
        deserialized = self.codec.deserialize(serialized)
        
        assert trees_equal(root, deserialized)
        assert all(node.val == 0 for node in [deserialized, deserialized.left, deserialized.right])

    def test_large_values(self):
        """Test tree with large integer values."""
        root = TreeNode(1000000)
        root.left = TreeNode(-1000000)
        root.right = TreeNode(999999)
        
        serialized = self.codec.serialize(root)
        deserialized = self.codec.deserialize(serialized)
        
        assert trees_equal(root, deserialized)

    def test_mixed_positive_negative_zero(self):
        """Test tree with mixed positive, negative, and zero values."""
        root = TreeNode(0)
        root.left = TreeNode(-5)
        root.right = TreeNode(10)
        root.left.left = TreeNode(-100)
        root.right.right = TreeNode(100)
        
        serialized = self.codec.serialize(root)
        deserialized = self.codec.deserialize(serialized)
        
        assert trees_equal(root, deserialized)

    def test_sparse_tree(self):
        """Test sparse tree with many null nodes."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        root.left.right = TreeNode(4)
        root.right.left = TreeNode(5)
        
        serialized = self.codec.serialize(root)
        deserialized = self.codec.deserialize(serialized)
        
        assert trees_equal(root, deserialized)

    def test_serialization_format(self):
        """Test that serialization produces expected format."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        
        serialized = self.codec.serialize(root)
        
        # Should be preorder traversal with nulls marked as #
        assert serialized == "1,2,#,#,3,#,#,"
        assert serialized.endswith(',')
        assert '#' in serialized

    def test_deserialization_handles_trailing_comma(self):
        """Test that deserialization correctly handles trailing comma."""
        data = "1,2,#,#,3,#,#,"
        deserialized = self.codec.deserialize(data)
        
        assert deserialized.val == 1
        assert deserialized.left.val == 2
        assert deserialized.right.val == 3

    def test_round_trip_consistency(self):
        """Test that serialize -> deserialize -> serialize produces same result."""
        root = build_tree_from_list([1, 2, 3, 4, 5, None, 6])
        
        serialized1 = self.codec.serialize(root)
        deserialized = self.codec.deserialize(serialized1)
        serialized2 = self.codec.serialize(deserialized)
        
        assert serialized1 == serialized2

    def test_multiple_serializations_same_tree(self):
        """Test that multiple serializations of same tree are identical."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        
        serialized1 = self.codec.serialize(root)
        serialized2 = self.codec.serialize(root)
        
        assert serialized1 == serialized2

    def test_deep_tree_performance(self):
        """Test performance with deep tree."""
        # Create a deep left-skewed tree
        root = TreeNode(1)
        current = root
        depth = 100
        
        for i in range(2, depth + 1):
            current.left = TreeNode(i)
            current = current.left
        
        serialized = self.codec.serialize(root)
        deserialized = self.codec.deserialize(serialized)
        
        assert trees_equal(root, deserialized)

    def test_wide_tree_performance(self):
        """Test performance with wide tree."""
        # Create a complete binary tree with multiple levels
        values = list(range(1, 32))  # 31 nodes, 5 levels
        root = build_tree_from_list(values)
        
        serialized = self.codec.serialize(root)
        deserialized = self.codec.deserialize(serialized)
        
        assert trees_equal(root, deserialized)

    def test_preorder_traversal_correctness(self):
        """Test that serialization follows preorder traversal."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        root.left.left = TreeNode(4)
        root.left.right = TreeNode(5)
        
        serialized = self.codec.serialize(root)
        
        # Preorder: root, left subtree, right subtree
        # Expected: 1, 2, 4, #, #, 5, #, #, 3, #, #
        values = serialized.split(',')[:-1]  # Remove last empty string
        assert values[0] == '1'  # Root
        assert values[1] == '2'  # Left child of root
        assert values[2] == '4'  # Left child of 2
        assert values[3] == '#'  # Left child of 4 (null)
        assert values[4] == '#'  # Right child of 4 (null)
        assert values[5] == '5'  # Right child of 2

    def test_edge_case_single_digit_values(self):
        """Test with single digit values to ensure parsing works."""
        root = build_tree_from_list([1, 2, 3, 4, 5, 6, 7, 8, 9])
        
        serialized = self.codec.serialize(root)
        deserialized = self.codec.deserialize(serialized)
        
        assert trees_equal(root, deserialized)

    def test_edge_case_multi_digit_values(self):
        """Test with multi-digit values."""
        root = TreeNode(123)
        root.left = TreeNode(456)
        root.right = TreeNode(789)
        
        serialized = self.codec.serialize(root)
        deserialized = self.codec.deserialize(serialized)
        
        assert trees_equal(root, deserialized)
        assert deserialized.val == 123
        assert deserialized.left.val == 456
        assert deserialized.right.val == 789

    def test_identical_values_different_positions(self):
        """Test tree with identical values in different positions."""
        root = TreeNode(1)
        root.left = TreeNode(1)
        root.right = TreeNode(1)
        root.left.left = TreeNode(1)
        
        serialized = self.codec.serialize(root)
        deserialized = self.codec.deserialize(serialized)
        
        assert trees_equal(root, deserialized)

    def test_codec_instance_reuse(self):
        """Test that same codec instance can be used multiple times."""
        codec = Codec()
        
        # Test multiple different trees with same codec instance
        trees = [
            None,
            TreeNode(1),
            build_tree_from_list([1, 2, 3]),
            build_tree_from_list([1, None, 2, None, 3])
        ]
        
        for original_tree in trees:
            serialized = codec.serialize(original_tree)
            deserialized = codec.deserialize(serialized)
            assert trees_equal(original_tree, deserialized)

    def test_memory_efficiency(self):
        """Test that serialization doesn't create excessive memory overhead."""
        root = build_tree_from_list(list(range(1, 16)))  # 15 nodes
        
        serialized = self.codec.serialize(root)
        
        # Serialized string should be reasonable length
        assert len(serialized) < 1000  # Should be much smaller for 15 nodes
        assert serialized.count(',') > 0  # Should have delimiters

    def test_deserialization_with_empty_string_edge_case(self):
        """Test deserialization behavior with minimal valid input."""
        # Test with just null marker
        deserialized = self.codec.deserialize("#,")
        assert deserialized is None


if __name__ == "__main__":
    pytest.main([__file__, "-v"])