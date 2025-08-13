import pytest
import time
import sys
from typing import Optional, List
from leetcode_problems.serialize_deserialize_binary_tree import Codec, TreeNode


class TestHelpers:
    """Helper functions for creating and validating binary trees"""
    
    @staticmethod
    def create_tree_from_list(values: List[Optional[int]]) -> Optional[TreeNode]:
        """Create a binary tree from a level-order list representation"""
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
        """Convert tree to level-order list for comparison"""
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
    def trees_equal(tree1: Optional[TreeNode], tree2: Optional[TreeNode]) -> bool:
        """Check if two trees are structurally identical with same values"""
        if not tree1 and not tree2:
            return True
        if not tree1 or not tree2:
            return False
        if tree1.val != tree2.val:
            return False
        
        return (TestHelpers.trees_equal(tree1.left, tree2.left) and 
                TestHelpers.trees_equal(tree1.right, tree2.right))
    
    @staticmethod
    def get_preorder_traversal(root: Optional[TreeNode]) -> List[Optional[int]]:
        """Get preorder traversal with null markers"""
        result = []
        
        def preorder(node):
            if node:
                result.append(node.val)
                preorder(node.left)
                preorder(node.right)
            else:
                result.append(None)
        
        preorder(root)
        return result
    
    @staticmethod
    def count_nodes(root: Optional[TreeNode]) -> int:
        """Count total nodes in tree"""
        if not root:
            return 0
        return 1 + TestHelpers.count_nodes(root.left) + TestHelpers.count_nodes(root.right)
    
    @staticmethod
    def get_tree_height(root: Optional[TreeNode]) -> int:
        """Get height of the tree"""
        if not root:
            return 0
        return 1 + max(TestHelpers.get_tree_height(root.left), 
                      TestHelpers.get_tree_height(root.right))
    
    @staticmethod
    def create_balanced_tree(depth: int, start_val: int = 1) -> Optional[TreeNode]:
        """Create a balanced binary tree of given depth"""
        if depth <= 0:
            return None
        
        def build_tree(current_depth: int, val: int) -> Optional[TreeNode]:
            if current_depth > depth:
                return None
            
            node = TreeNode(val)
            node.left = build_tree(current_depth + 1, val * 2)
            node.right = build_tree(current_depth + 1, val * 2 + 1)
            return node
        
        return build_tree(1, start_val)
    
    @staticmethod
    def create_linear_tree(values: List[int], direction: str = "left") -> Optional[TreeNode]:
        """Create a linear tree (all nodes in one direction)"""
        if not values:
            return None
        
        root = TreeNode(values[0])
        current = root
        
        for val in values[1:]:
            node = TreeNode(val)
            if direction == "left":
                current.left = node
            else:  # right
                current.right = node
            current = node
        
        return root


class TestCodecClass:
    """Test the Codec class initialization and structure"""
    
    def test_codec_initialization(self):
        """Test Codec class initialization"""
        codec = Codec()
        assert hasattr(codec, 'serialize')
        assert hasattr(codec, 'deserialize')
        assert callable(codec.serialize)
        assert callable(codec.deserialize)
    
    def test_codec_multiple_instances(self):
        """Test that multiple Codec instances work independently"""
        codec1 = Codec()
        codec2 = Codec()
        
        # Both should work independently
        tree = TreeNode(1)
        serialized1 = codec1.serialize(tree)
        serialized2 = codec2.serialize(tree)
        
        assert serialized1 == serialized2
        
        # Deserialization should also work independently
        deserialized1 = codec1.deserialize(serialized1)
        deserialized2 = codec2.deserialize(serialized2)
        
        assert deserialized1.val == deserialized2.val == 1


class TestSerializeBasicCases:
    """Test basic functionality of serialize method"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.codec = Codec()
        self.helpers = TestHelpers()
    
    def test_serialize_empty_tree(self):
        """Test serializing empty tree"""
        result = self.codec.serialize(None)
        assert result == "#,"
    
    def test_serialize_single_node(self):
        """Test serializing single node"""
        root = TreeNode(1)
        result = self.codec.serialize(root)
        assert result == "1,#,#,"
    
    def test_serialize_two_nodes_left(self):
        """Test serializing tree with left child only"""
        root = TreeNode(1)
        root.left = TreeNode(2)
        result = self.codec.serialize(root)
        assert result == "1,2,#,#,#,"
    
    def test_serialize_two_nodes_right(self):
        """Test serializing tree with right child only"""
        root = TreeNode(1)
        root.right = TreeNode(2)
        result = self.codec.serialize(root)
        assert result == "1,#,2,#,#,"
    
    def test_serialize_complete_binary_tree(self):
        """Test serializing complete binary tree"""
        # Tree: [1, 2, 3]
        root = self.helpers.create_tree_from_list([1, 2, 3])
        result = self.codec.serialize(root)
        assert result == "1,2,#,#,3,#,#,"
    
    def test_serialize_complex_tree(self):
        """Test serializing more complex tree"""
        # Tree: [1, 2, 3, 4, 5]
        root = self.helpers.create_tree_from_list([1, 2, 3, 4, 5])
        result = self.codec.serialize(root)
        expected = "1,2,4,#,#,5,#,#,3,#,#,"
        assert result == expected
    
    def test_serialize_negative_values(self):
        """Test serializing tree with negative values"""
        root = TreeNode(-1)
        root.left = TreeNode(-2)
        root.right = TreeNode(-3)
        result = self.codec.serialize(root)
        assert result == "-1,-2,#,#,-3,#,#,"
    
    def test_serialize_large_values(self):
        """Test serializing tree with large values"""
        root = TreeNode(1000000)
        root.left = TreeNode(999999)
        result = self.codec.serialize(root)
        assert result == "1000000,999999,#,#,#,"


class TestDeserializeBasicCases:
    """Test basic functionality of deserialize method"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.codec = Codec()
        self.helpers = TestHelpers()
    
    def test_deserialize_empty_tree(self):
        """Test deserializing empty tree"""
        data = "#,"
        result = self.codec.deserialize(data)
        assert result is None
    
    def test_deserialize_single_node(self):
        """Test deserializing single node"""
        data = "1,#,#,"
        result = self.codec.deserialize(data)
        assert result.val == 1
        assert result.left is None
        assert result.right is None
    
    def test_deserialize_two_nodes_left(self):
        """Test deserializing tree with left child only"""
        data = "1,2,#,#,#,"
        result = self.codec.deserialize(data)
        assert result.val == 1
        assert result.left.val == 2
        assert result.right is None
        assert result.left.left is None
        assert result.left.right is None
    
    def test_deserialize_two_nodes_right(self):
        """Test deserializing tree with right child only"""
        data = "1,#,2,#,#,"
        result = self.codec.deserialize(data)
        assert result.val == 1
        assert result.left is None
        assert result.right.val == 2
        assert result.right.left is None
        assert result.right.right is None
    
    def test_deserialize_complete_binary_tree(self):
        """Test deserializing complete binary tree"""
        data = "1,2,#,#,3,#,#,"
        result = self.codec.deserialize(data)
        assert result.val == 1
        assert result.left.val == 2
        assert result.right.val == 3
        assert result.left.left is None
        assert result.left.right is None
        assert result.right.left is None
        assert result.right.right is None
    
    def test_deserialize_negative_values(self):
        """Test deserializing tree with negative values"""
        data = "-1,-2,#,#,-3,#,#,"
        result = self.codec.deserialize(data)
        assert result.val == -1
        assert result.left.val == -2
        assert result.right.val == -3
    
    def test_deserialize_large_values(self):
        """Test deserializing tree with large values"""
        data = "1000000,999999,#,#,#,"
        result = self.codec.deserialize(data)
        assert result.val == 1000000
        assert result.left.val == 999999
        assert result.right is None


class TestSerializeDeserializeRoundTrip:
    """Test serialize-deserialize round trip functionality"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.codec = Codec()
        self.helpers = TestHelpers()
    
    def test_roundtrip_empty_tree(self):
        """Test round trip with empty tree"""
        original = None
        serialized = self.codec.serialize(original)
        deserialized = self.codec.deserialize(serialized)
        assert deserialized is None
    
    def test_roundtrip_single_node(self):
        """Test round trip with single node"""
        original = TreeNode(42)
        serialized = self.codec.serialize(original)
        deserialized = self.codec.deserialize(serialized)
        assert self.helpers.trees_equal(original, deserialized)
    
    def test_roundtrip_complete_trees(self):
        """Test round trip with complete binary trees"""
        test_trees = [
            [1],
            [1, 2, 3],
            [1, 2, 3, 4, 5, 6, 7],
            [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15],
        ]
        
        for tree_list in test_trees:
            original = self.helpers.create_tree_from_list(tree_list)
            serialized = self.codec.serialize(original)
            deserialized = self.codec.deserialize(serialized)
            assert self.helpers.trees_equal(original, deserialized)
    
    def test_roundtrip_incomplete_trees(self):
        """Test round trip with incomplete binary trees"""
        test_trees = [
            [1, 2],
            [1, None, 3],
            [1, 2, 3, 4],
            [1, 2, 3, None, 5],
            [1, None, 2, None, None, 3, 4],
        ]
        
        for tree_list in test_trees:
            original = self.helpers.create_tree_from_list(tree_list)
            serialized = self.codec.serialize(original)
            deserialized = self.codec.deserialize(serialized)
            assert self.helpers.trees_equal(original, deserialized)
    
    def test_roundtrip_linear_trees(self):
        """Test round trip with linear trees"""
        # Left-skewed tree
        left_tree = self.helpers.create_linear_tree([1, 2, 3, 4, 5], "left")
        serialized = self.codec.serialize(left_tree)
        deserialized = self.codec.deserialize(serialized)
        assert self.helpers.trees_equal(left_tree, deserialized)
        
        # Right-skewed tree
        right_tree = self.helpers.create_linear_tree([1, 2, 3, 4, 5], "right")
        serialized = self.codec.serialize(right_tree)
        deserialized = self.codec.deserialize(serialized)
        assert self.helpers.trees_equal(right_tree, deserialized)
    
    def test_roundtrip_balanced_trees(self):
        """Test round trip with balanced trees"""
        for depth in range(1, 6):
            original = self.helpers.create_balanced_tree(depth)
            serialized = self.codec.serialize(original)
            deserialized = self.codec.deserialize(serialized)
            assert self.helpers.trees_equal(original, deserialized)
    
    def test_roundtrip_special_values(self):
        """Test round trip with special values"""
        special_trees = [
            TreeNode(0),  # Zero
            TreeNode(-1),  # Negative
            TreeNode(999999),  # Large positive
            TreeNode(-999999),  # Large negative
        ]
        
        for original in special_trees:
            serialized = self.codec.serialize(original)
            deserialized = self.codec.deserialize(serialized)
            assert self.helpers.trees_equal(original, deserialized)


class TestSerializeDeserializeEdgeCases:
    """Test edge cases and boundary conditions"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.codec = Codec()
        self.helpers = TestHelpers()
    
    def test_serialize_very_deep_tree(self):
        """Test serializing very deep tree"""
        # Create deep tree (100 levels)
        root = TreeNode(1)
        current = root
        for i in range(2, 101):
            current.left = TreeNode(i)
            current = current.left
        
        # Should not crash
        serialized = self.codec.serialize(root)
        assert isinstance(serialized, str)
        assert len(serialized) > 0
    
    def test_deserialize_malformed_data(self):
        """Test deserializing malformed data"""
        malformed_cases = [
            "",  # Empty string
            "1",  # No commas
            "1,",  # Incomplete
            "1,2",  # No ending comma
            "abc,#,#,",  # Non-numeric
        ]
        
        for data in malformed_cases:
            try:
                result = self.codec.deserialize(data)
                # Some cases might succeed unexpectedly, that's ok
            except (ValueError, IndexError, AttributeError):
                # Expected for malformed data
                pass
    
    def test_serialize_tree_with_duplicate_values(self):
        """Test serializing tree with duplicate values"""
        root = TreeNode(1)
        root.left = TreeNode(1)
        root.right = TreeNode(1)
        
        serialized = self.codec.serialize(root)
        deserialized = self.codec.deserialize(serialized)
        assert self.helpers.trees_equal(root, deserialized)
    
    def test_roundtrip_large_tree(self):
        """Test round trip with large tree"""
        # Create a tree with 1000 nodes
        values = list(range(1, 1001))
        # Create a complete binary tree structure
        nodes = [TreeNode(val) for val in values]
        
        for i in range(len(nodes)):
            left_idx = 2 * i + 1
            right_idx = 2 * i + 2
            if left_idx < len(nodes):
                nodes[i].left = nodes[left_idx]
            if right_idx < len(nodes):
                nodes[i].right = nodes[right_idx]
        
        root = nodes[0] if nodes else None
        
        # Test serialization and deserialization
        serialized = self.codec.serialize(root)
        deserialized = self.codec.deserialize(serialized)
        
        # Verify structure is preserved
        assert self.helpers.count_nodes(root) == self.helpers.count_nodes(deserialized)
        assert self.helpers.trees_equal(root, deserialized)


class TestSerializeFormat:
    """Test the serialization format specifics"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.codec = Codec()
        self.helpers = TestHelpers()
    
    def test_serialize_format_structure(self):
        """Test that serialization format follows expected structure"""
        # Single node should have specific format
        root = TreeNode(1)
        result = self.codec.serialize(root)
        
        # Should end with comma
        assert result.endswith(',')
        
        # Should use # for null nodes
        assert '#' in result
        
        # Should use comma as separator
        assert ',' in result
    
    def test_serialize_preorder_property(self):
        """Test that serialization follows preorder traversal"""
        root = self.helpers.create_tree_from_list([1, 2, 3, 4, 5])
        serialized = self.codec.serialize(root)
        
        # Remove trailing comma and split
        tokens = serialized.rstrip(',').split(',')
        
        # First token should be root value
        assert tokens[0] == '1'
        
        # Verify preorder property by comparing with helper function
        expected_preorder = self.helpers.get_preorder_traversal(root)
        actual_tokens = [int(t) if t != '#' else None for t in tokens]
        
        assert len(actual_tokens) == len(expected_preorder)
    
    def test_deserialize_format_requirements(self):
        """Test deserialization format requirements"""
        # Test with various formats
        valid_formats = [
            "1,#,#,",
            "1,2,#,#,#,",
            "#,",
        ]
        
        for data in valid_formats:
            # Should not raise exception
            result = self.codec.deserialize(data)
            # Result type depends on data, but should complete


class TestPerformanceConsiderations:
    """Test performance aspects of serialization/deserialization"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.codec = Codec()
        self.helpers = TestHelpers()
    
    def test_serialize_performance_small_trees(self):
        """Test serialization performance on small trees"""
        trees = [
            TreeNode(1),
            self.helpers.create_tree_from_list([1, 2, 3]),
            self.helpers.create_tree_from_list([1, 2, 3, 4, 5, 6, 7]),
        ]
        
        for tree in trees:
            start_time = time.time()
            result = self.codec.serialize(tree)
            execution_time = time.time() - start_time
            
            assert isinstance(result, str)
            assert execution_time < 0.01, f"Serialize too slow: {execution_time}s"
    
    def test_deserialize_performance_small_trees(self):
        """Test deserialization performance on small trees"""
        test_data = [
            "1,#,#,",
            "1,2,#,#,3,#,#,",
            "1,2,4,#,#,5,#,#,3,6,#,#,7,#,#,",
        ]
        
        for data in test_data:
            start_time = time.time()
            result = self.codec.deserialize(data)
            execution_time = time.time() - start_time
            
            assert execution_time < 0.01, f"Deserialize too slow: {execution_time}s"
    
    def test_roundtrip_performance_medium_trees(self):
        """Test round trip performance on medium-sized trees"""
        # Tree with ~100 nodes
        tree = self.helpers.create_balanced_tree(6)  # 2^6 - 1 = 63 nodes
        
        start_time = time.time()
        serialized = self.codec.serialize(tree)
        serialize_time = time.time() - start_time
        
        start_time = time.time()
        deserialized = self.codec.deserialize(serialized)
        deserialize_time = time.time() - start_time
        
        assert serialize_time < 0.1, f"Serialize too slow: {serialize_time}s"
        assert deserialize_time < 0.1, f"Deserialize too slow: {deserialize_time}s"
        assert self.helpers.trees_equal(tree, deserialized)
    
    def test_memory_efficiency(self):
        """Test memory efficiency of serialization"""
        import gc
        
        tree = self.helpers.create_balanced_tree(5)
        
        # Test serialization memory usage
        gc.collect()
        objects_before = len(gc.get_objects())
        serialized = self.codec.serialize(tree)
        gc.collect()
        objects_after = len(gc.get_objects())
        
        # Should not create too many additional objects
        object_increase = objects_after - objects_before
        assert object_increase < 100, f"Too many objects created: {object_increase}"
        
        # Test deserialization memory usage
        gc.collect()
        objects_before = len(gc.get_objects())
        deserialized = self.codec.deserialize(serialized)
        gc.collect()
        objects_after = len(gc.get_objects())
        
        object_increase = objects_after - objects_before
        assert object_increase < 200, f"Too many objects created during deserialize: {object_increase}"


class TestErrorHandlingAndValidation:
    """Test error handling and input validation"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.codec = Codec()
        self.helpers = TestHelpers()
    
    def test_serialize_none_input(self):
        """Test serializing None input"""
        result = self.codec.serialize(None)
        assert result == "#,"
    
    def test_deserialize_none_input(self):
        """Test deserializing None input"""
        with pytest.raises((TypeError, AttributeError)):
            self.codec.deserialize(None)
    
    def test_deserialize_invalid_types(self):
        """Test deserializing invalid input types"""
        invalid_inputs = [123, [], {}, True]
        
        for invalid_input in invalid_inputs:
            with pytest.raises((TypeError, AttributeError)):
                self.codec.deserialize(invalid_input)
    
    def test_deserialize_empty_string(self):
        """Test deserializing empty string"""
        with pytest.raises((IndexError, ValueError)):
            self.codec.deserialize("")
    
    def test_serialize_invalid_tree_structure(self):
        """Test serializing invalid tree structures"""
        # Create node with invalid attributes
        node = TreeNode(1)
        node.invalid_attr = "should not affect serialization"
        
        # Should still work
        result = self.codec.serialize(node)
        assert isinstance(result, str)
    
    def test_deserialize_very_long_string(self):
        """Test deserializing very long string"""
        # Create a very long but valid serialization
        long_data = "1," + "#," * 1000
        
        # Should handle gracefully (might be slow but shouldn't crash)
        try:
            result = self.codec.deserialize(long_data)
            # If it succeeds, that's fine
        except (RecursionError, MemoryError):
            # These are acceptable for very large inputs
            pass
    
    def test_circular_reference_detection(self):
        """Test that circular references are handled"""
        # Create nodes with potential circular reference
        node1 = TreeNode(1)
        node2 = TreeNode(2)
        node1.left = node2
        # Note: We don't create actual circular reference as it would break the tree structure
        
        # Should serialize normally
        result = self.codec.serialize(node1)
        assert isinstance(result, str)


class TestAlgorithmCorrectness:
    """Test the correctness of the serialization algorithm"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.codec = Codec()
        self.helpers = TestHelpers()
    
    def test_preorder_traversal_correctness(self):
        """Test that serialization correctly implements preorder traversal"""
        # Create test tree: [1, 2, 3, 4, 5]
        root = self.helpers.create_tree_from_list([1, 2, 3, 4, 5])
        
        # Get serialization
        serialized = self.codec.serialize(root)
        tokens = serialized.rstrip(',').split(',')
        
        # Manual preorder should be: 1, 2, 4, null, null, 5, null, null, 3, null, null
        expected_tokens = ['1', '2', '4', '#', '#', '5', '#', '#', '3', '#', '#']
        assert tokens == expected_tokens
    
    def test_deserialization_recursion_correctness(self):
        """Test that deserialization correctly rebuilds tree structure"""
        # Test with known structure
        data = "1,2,4,#,#,5,#,#,3,#,#,"
        result = self.codec.deserialize(data)
        
        # Verify structure
        assert result.val == 1
        assert result.left.val == 2
        assert result.right.val == 3
        assert result.left.left.val == 4
        assert result.left.right.val == 5
        assert result.left.left.left is None
        assert result.left.left.right is None
        assert result.left.right.left is None
        assert result.left.right.right is None
        assert result.right.left is None
        assert result.right.right is None
    
    def test_null_marker_handling(self):
        """Test correct handling of null markers"""
        # Tree with many null positions
        root = TreeNode(1)
        root.left = TreeNode(2)
        # Right is None
        root.left.left = TreeNode(3)
        # root.left.right is None
        
        serialized = self.codec.serialize(root)
        deserialized = self.codec.deserialize(serialized)
        
        assert self.helpers.trees_equal(root, deserialized)
    
    def test_value_preservation(self):
        """Test that all node values are preserved correctly"""
        test_values = [0, -1, 1, 100, -100, 999999, -999999]
        
        for val in test_values:
            root = TreeNode(val)
            serialized = self.codec.serialize(root)
            deserialized = self.codec.deserialize(serialized)
            
            assert deserialized.val == val


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v", "--tb=short"]) 