import pytest
import time
from leetcode_problems.serialize_deserialize_binary_tree import TreeNode, Codec


class TestTreeNode:
    """Test the TreeNode class."""
    
    def test_tree_node_initialization(self):
        """Test TreeNode object is created correctly."""
        node = TreeNode(5)
        assert node.val == 5
        assert node.left is None
        assert node.right is None
    
    def test_tree_node_with_negative_value(self):
        """Test TreeNode with negative values."""
        node = TreeNode(-10)
        assert node.val == -10
        assert node.left is None
        assert node.right is None
    
    def test_tree_node_with_zero_value(self):
        """Test TreeNode with zero value."""
        node = TreeNode(0)
        assert node.val == 0
        assert node.left is None
        assert node.right is None


class TestCodec:
    """Test the Codec class for serialization and deserialization."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.codec = Codec()
    
    def create_binary_tree_example1(self):
        """Create a sample binary tree for testing.
        
        Tree structure:
            1
           / \
          2   3
             / \
            4   5
        """
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        root.right.left = TreeNode(4)
        root.right.right = TreeNode(5)
        return root
    
    def create_binary_tree_example2(self):
        """Create another sample binary tree for testing.
        
        Tree structure:
              1
             / \
            2   3
           /
          4
         /
        5
        """
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        root.left.left = TreeNode(4)
        root.left.left.left = TreeNode(5)
        return root
    
    def create_single_node_tree(self):
        """Create a single node tree."""
        return TreeNode(42)
    
    def create_balanced_tree(self):
        """Create a balanced binary tree.
        
        Tree structure:
            4
           / \
          2   6
         / \ / \
        1  3 5  7
        """
        root = TreeNode(4)
        root.left = TreeNode(2)
        root.right = TreeNode(6)
        root.left.left = TreeNode(1)
        root.left.right = TreeNode(3)
        root.right.left = TreeNode(5)
        root.right.right = TreeNode(7)
        return root
    
    def create_left_skewed_tree(self):
        """Create a left-skewed tree.
        
        Tree structure:
        1
       /
      2
     /
    3
        """
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.left.left = TreeNode(3)
        return root
    
    def create_right_skewed_tree(self):
        """Create a right-skewed tree.
        
        Tree structure:
        1
         \
          2
           \
            3
        """
        root = TreeNode(1)
        root.right = TreeNode(2)
        root.right.right = TreeNode(3)
        return root
    
    def are_trees_equal(self, tree1, tree2):
        """Helper method to check if two trees are structurally equal."""
        if tree1 is None and tree2 is None:
            return True
        if tree1 is None or tree2 is None:
            return False
        if tree1.val != tree2.val:
            return False
        return (self.are_trees_equal(tree1.left, tree2.left) and 
                self.are_trees_equal(tree1.right, tree2.right))


class TestSerialization(TestCodec):
    """Test serialization functionality."""
    
    def test_serialize_empty_tree(self):
        """Test serialization of empty tree."""
        result = self.codec.serialize(None)
        assert result == "#,"
    
    def test_serialize_single_node(self):
        """Test serialization of single node tree."""
        root = self.create_single_node_tree()
        result = self.codec.serialize(root)
        assert result == "42,#,#,"
    
    def test_serialize_example_tree1(self):
        """Test serialization of example tree 1."""
        root = self.create_binary_tree_example1()
        result = self.codec.serialize(root)
        expected = "1,2,#,#,3,4,#,#,5,#,#,"
        assert result == expected
    
    def test_serialize_example_tree2(self):
        """Test serialization of example tree 2."""
        root = self.create_binary_tree_example2()
        result = self.codec.serialize(root)
        expected = "1,2,4,5,#,#,#,#,3,#,#,"
        assert result == expected
    
    def test_serialize_balanced_tree(self):
        """Test serialization of balanced tree."""
        root = self.create_balanced_tree()
        result = self.codec.serialize(root)
        expected = "4,2,1,#,#,3,#,#,6,5,#,#,7,#,#,"
        assert result == expected
    
    def test_serialize_left_skewed_tree(self):
        """Test serialization of left-skewed tree."""
        root = self.create_left_skewed_tree()
        result = self.codec.serialize(root)
        expected = "1,2,3,#,#,#,#,"
        assert result == expected
    
    def test_serialize_right_skewed_tree(self):
        """Test serialization of right-skewed tree."""
        root = self.create_right_skewed_tree()
        result = self.codec.serialize(root)
        expected = "1,#,2,#,3,#,#,"
        assert result == expected
    
    def test_serialize_tree_with_negative_values(self):
        """Test serialization with negative values."""
        root = TreeNode(-1)
        root.left = TreeNode(-2)
        root.right = TreeNode(-3)
        result = self.codec.serialize(root)
        expected = "-1,-2,#,#,-3,#,#,"
        assert result == expected
    
    def test_serialize_tree_with_zero_values(self):
        """Test serialization with zero values."""
        root = TreeNode(0)
        root.left = TreeNode(0)
        root.right = TreeNode(0)
        result = self.codec.serialize(root)
        expected = "0,0,#,#,0,#,#,"
        assert result == expected
    
    def test_serialize_tree_with_large_values(self):
        """Test serialization with large values."""
        root = TreeNode(1000000)
        root.left = TreeNode(-1000000)
        result = self.codec.serialize(root)
        expected = "1000000,-1000000,#,#,#,"
        assert result == expected


class TestDeserialization(TestCodec):
    """Test deserialization functionality."""
    
    def test_deserialize_empty_tree(self):
        """Test deserialization of empty tree."""
        data = "#,"
        result = self.codec.deserialize(data)
        assert result is None
    
    def test_deserialize_single_node(self):
        """Test deserialization of single node."""
        data = "42,#,#,"
        result = self.codec.deserialize(data)
        assert result.val == 42
        assert result.left is None
        assert result.right is None
    
    def test_deserialize_example_tree1(self):
        """Test deserialization of example tree 1."""
        data = "1,2,#,#,3,4,#,#,5,#,#,"
        result = self.codec.deserialize(data)
        original = self.create_binary_tree_example1()
        assert self.are_trees_equal(result, original)
    
    def test_deserialize_example_tree2(self):
        """Test deserialization of example tree 2."""
        data = "1,2,4,5,#,#,#,#,3,#,#,"
        result = self.codec.deserialize(data)
        original = self.create_binary_tree_example2()
        assert self.are_trees_equal(result, original)
    
    def test_deserialize_balanced_tree(self):
        """Test deserialization of balanced tree."""
        data = "4,2,1,#,#,3,#,#,6,5,#,#,7,#,#,"
        result = self.codec.deserialize(data)
        original = self.create_balanced_tree()
        assert self.are_trees_equal(result, original)
    
    def test_deserialize_left_skewed_tree(self):
        """Test deserialization of left-skewed tree."""
        data = "1,2,3,#,#,#,#,"
        result = self.codec.deserialize(data)
        original = self.create_left_skewed_tree()
        assert self.are_trees_equal(result, original)
    
    def test_deserialize_right_skewed_tree(self):
        """Test deserialization of right-skewed tree."""
        data = "1,#,2,#,3,#,#,"
        result = self.codec.deserialize(data)
        original = self.create_right_skewed_tree()
        assert self.are_trees_equal(result, original)
    
    def test_deserialize_tree_with_negative_values(self):
        """Test deserialization with negative values."""
        data = "-1,-2,#,#,-3,#,#,"
        result = self.codec.deserialize(data)
        assert result.val == -1
        assert result.left.val == -2
        assert result.right.val == -3
    
    def test_deserialize_tree_with_zero_values(self):
        """Test deserialization with zero values."""
        data = "0,0,#,#,0,#,#,"
        result = self.codec.deserialize(data)
        assert result.val == 0
        assert result.left.val == 0
        assert result.right.val == 0
    
    def test_deserialize_tree_with_large_values(self):
        """Test deserialization with large values."""
        data = "1000000,-1000000,#,#,#,"
        result = self.codec.deserialize(data)
        assert result.val == 1000000
        assert result.left.val == -1000000
        assert result.right is None


class TestSerializeDeserializeRoundTrip(TestCodec):
    """Test round-trip serialization and deserialization."""
    
    def test_round_trip_empty_tree(self):
        """Test round-trip for empty tree."""
        original = None
        serialized = self.codec.serialize(original)
        deserialized = self.codec.deserialize(serialized)
        assert self.are_trees_equal(original, deserialized)
    
    def test_round_trip_single_node(self):
        """Test round-trip for single node."""
        original = self.create_single_node_tree()
        serialized = self.codec.serialize(original)
        deserialized = self.codec.deserialize(serialized)
        assert self.are_trees_equal(original, deserialized)
    
    def test_round_trip_example_tree1(self):
        """Test round-trip for example tree 1."""
        original = self.create_binary_tree_example1()
        serialized = self.codec.serialize(original)
        deserialized = self.codec.deserialize(serialized)
        assert self.are_trees_equal(original, deserialized)
    
    def test_round_trip_example_tree2(self):
        """Test round-trip for example tree 2."""
        original = self.create_binary_tree_example2()
        serialized = self.codec.serialize(original)
        deserialized = self.codec.deserialize(serialized)
        assert self.are_trees_equal(original, deserialized)
    
    def test_round_trip_balanced_tree(self):
        """Test round-trip for balanced tree."""
        original = self.create_balanced_tree()
        serialized = self.codec.serialize(original)
        deserialized = self.codec.deserialize(serialized)
        assert self.are_trees_equal(original, deserialized)
    
    def test_round_trip_left_skewed_tree(self):
        """Test round-trip for left-skewed tree."""
        original = self.create_left_skewed_tree()
        serialized = self.codec.serialize(original)
        deserialized = self.codec.deserialize(serialized)
        assert self.are_trees_equal(original, deserialized)
    
    def test_round_trip_right_skewed_tree(self):
        """Test round-trip for right-skewed tree."""
        original = self.create_right_skewed_tree()
        serialized = self.codec.serialize(original)
        deserialized = self.codec.deserialize(serialized)
        assert self.are_trees_equal(original, deserialized)


class TestErrorHandling(TestCodec):
    """Test error handling and edge cases."""
    
    def test_deserialize_empty_string(self):
        """Test deserialization with empty string."""
        with pytest.raises(IndexError):
            self.codec.deserialize("")
    
    def test_deserialize_malformed_data_no_comma(self):
        """Test deserialization with malformed data (no comma)."""
        with pytest.raises(IndexError):
            self.codec.deserialize("1234")
    
    def test_deserialize_malformed_data_invalid_number(self):
        """Test deserialization with invalid number format."""
        with pytest.raises(ValueError):
            self.codec.deserialize("abc,#,#,")
    
    def test_deserialize_incomplete_data(self):
        """Test deserialization with incomplete data."""
        with pytest.raises(IndexError):
            self.codec.deserialize("1,2,")
    
    def test_deserialize_only_null_markers(self):
        """Test deserialization with only null markers."""
        result = self.codec.deserialize("#,#,#,")
        assert result is None
    
    def test_serialize_very_deep_tree(self):
        """Test serialization of a very deep tree to check recursion limits."""
        # Create a deep right-skewed tree
        root = TreeNode(1)
        current = root
        depth = 100  # Reasonable depth to avoid stack overflow in tests
        
        for i in range(2, depth + 1):
            current.right = TreeNode(i)
            current = current.right
        
        serialized = self.codec.serialize(root)
        deserialized = self.codec.deserialize(serialized)
        assert self.are_trees_equal(root, deserialized)


class TestPerformance(TestCodec):
    """Test performance characteristics."""
    
    def test_serialize_performance_large_tree(self):
        """Test serialization performance with larger tree."""
        # Create a reasonably large balanced tree
        def create_large_tree(depth, value=1):
            if depth <= 0:
                return None
            root = TreeNode(value)
            root.left = create_large_tree(depth - 1, value * 2)
            root.right = create_large_tree(depth - 1, value * 2 + 1)
            return root
        
        large_tree = create_large_tree(10)  # 2^10 - 1 = 1023 nodes
        
        start_time = time.time()
        serialized = self.codec.serialize(large_tree)
        serialize_time = time.time() - start_time
        
        # Serialization should complete quickly (within 1 second for this size)
        assert serialize_time < 1.0
        assert len(serialized) > 0
    
    def test_deserialize_performance_large_tree(self):
        """Test deserialization performance with larger tree."""
        def create_large_tree(depth, value=1):
            if depth <= 0:
                return None
            root = TreeNode(value)
            root.left = create_large_tree(depth - 1, value * 2)
            root.right = create_large_tree(depth - 1, value * 2 + 1)
            return root
        
        large_tree = create_large_tree(10)  # 2^10 - 1 = 1023 nodes
        serialized = self.codec.serialize(large_tree)
        
        start_time = time.time()
        deserialized = self.codec.deserialize(serialized)
        deserialize_time = time.time() - start_time
        
        # Deserialization should complete quickly (within 1 second for this size)
        assert deserialize_time < 1.0
        assert self.are_trees_equal(large_tree, deserialized)
    
    def test_round_trip_performance(self):
        """Test round-trip performance."""
        original = self.create_balanced_tree()
        
        start_time = time.time()
        serialized = self.codec.serialize(original)
        deserialized = self.codec.deserialize(serialized)
        total_time = time.time() - start_time
        
        # Round trip should be very fast for small trees
        assert total_time < 0.1
        assert self.are_trees_equal(original, deserialized)


class TestBoundaryConditions(TestCodec):
    """Test boundary conditions and edge cases."""
    
    def test_serialize_tree_with_duplicate_values(self):
        """Test serialization of tree with duplicate values."""
        root = TreeNode(1)
        root.left = TreeNode(1)
        root.right = TreeNode(1)
        root.left.left = TreeNode(1)
        
        serialized = self.codec.serialize(root)
        deserialized = self.codec.deserialize(serialized)
        assert self.are_trees_equal(root, deserialized)
    
    def test_serialize_tree_with_extreme_values(self):
        """Test serialization with extreme integer values."""
        import sys
        
        root = TreeNode(sys.maxsize)
        root.left = TreeNode(-sys.maxsize - 1)
        
        serialized = self.codec.serialize(root)
        deserialized = self.codec.deserialize(serialized)
        assert self.are_trees_equal(root, deserialized)
    
    def test_multiple_codec_instances(self):
        """Test that multiple codec instances work independently."""
        codec1 = Codec()
        codec2 = Codec()
        
        tree1 = self.create_binary_tree_example1()
        tree2 = self.create_binary_tree_example2()
        
        serialized1 = codec1.serialize(tree1)
        serialized2 = codec2.serialize(tree2)
        
        deserialized1 = codec1.deserialize(serialized1)
        deserialized2 = codec2.deserialize(serialized2)
        
        assert self.are_trees_equal(tree1, deserialized1)
        assert self.are_trees_equal(tree2, deserialized2)
        assert not self.are_trees_equal(deserialized1, deserialized2)
    
    def test_serialization_format_consistency(self):
        """Test that serialization format is consistent across multiple calls."""
        tree = self.create_balanced_tree()
        
        serialized1 = self.codec.serialize(tree)
        serialized2 = self.codec.serialize(tree)
        
        assert serialized1 == serialized2
    
    def test_deserialization_with_trailing_commas(self):
        """Test deserialization handles trailing commas correctly."""
        # The current implementation expects the last comma to be removed
        data = "1,2,#,#,3,#,#,"
        result = self.codec.deserialize(data)
        
        expected = TreeNode(1)
        expected.left = TreeNode(2)
        expected.right = TreeNode(3)
        
        assert self.are_trees_equal(result, expected)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
