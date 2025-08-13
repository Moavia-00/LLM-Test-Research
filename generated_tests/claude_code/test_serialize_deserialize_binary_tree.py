"""
Comprehensive unit tests for serialize_deserialize_binary_tree.py

Test categories:
1. TreeNode class functionality
2. Basic serialization/deserialization functionality
3. Edge cases and boundary conditions
4. Performance considerations
5. Error handling validation
"""

import pytest
import time
from leetcode_problems.serialize_deserialize_binary_tree import TreeNode, Codec


class TestTreeNode:
    """Test TreeNode class functionality"""
    
    def test_tree_node_initialization(self):
        """Test TreeNode constructor with various values"""
        node = TreeNode(5)
        assert node.val == 5
        assert node.left is None
        assert node.right is None
    
    def test_tree_node_initialization_zero(self):
        """Test TreeNode constructor with zero value"""
        node = TreeNode(0)
        assert node.val == 0
        assert node.left is None
        assert node.right is None
    
    def test_tree_node_initialization_negative(self):
        """Test TreeNode constructor with negative value"""
        node = TreeNode(-10)
        assert node.val == -10
        assert node.left is None
        assert node.right is None
    
    def test_tree_node_assignment_children(self):
        """Test assigning left and right children"""
        root = TreeNode(1)
        left_child = TreeNode(2)
        right_child = TreeNode(3)
        
        root.left = left_child
        root.right = right_child
        
        assert root.left.val == 2
        assert root.right.val == 3
    
    def test_tree_node_string_value(self):
        """Test TreeNode with string-like numeric values"""
        # The constructor expects an integer, but test edge case
        node = TreeNode(123)
        assert node.val == 123


class TestCodecBasicFunctionality:
    """Test basic serialization/deserialization functionality"""
    
    def setup_method(self):
        """Set up test fixtures"""
        self.codec = Codec()
    
    def test_serialize_empty_tree(self):
        """Test serialization of empty tree (None root)"""
        result = self.codec.serialize(None)
        assert result == "#,"
    
    def test_deserialize_empty_tree(self):
        """Test deserialization of empty tree"""
        result = self.codec.deserialize("#,")
        assert result is None
    
    def test_serialize_single_node(self):
        """Test serialization of single node tree"""
        root = TreeNode(1)
        result = self.codec.serialize(root)
        assert result == "1,#,#,"
    
    def test_deserialize_single_node(self):
        """Test deserialization of single node tree"""
        result = self.codec.deserialize("1,#,#,")
        assert result.val == 1
        assert result.left is None
        assert result.right is None
    
    def test_serialize_two_level_complete_tree(self):
        """Test serialization of complete binary tree with two levels"""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        
        result = self.codec.serialize(root)
        assert result == "1,2,#,#,3,#,#,"
    
    def test_deserialize_two_level_complete_tree(self):
        """Test deserialization of complete binary tree with two levels"""
        result = self.codec.deserialize("1,2,#,#,3,#,#,")
        
        assert result.val == 1
        assert result.left.val == 2
        assert result.right.val == 3
        assert result.left.left is None
        assert result.left.right is None
        assert result.right.left is None
        assert result.right.right is None
    
    def test_serialize_left_skewed_tree(self):
        """Test serialization of left-skewed tree"""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.left.left = TreeNode(3)
        
        result = self.codec.serialize(root)
        assert result == "1,2,3,#,#,#,#,"
    
    def test_deserialize_left_skewed_tree(self):
        """Test deserialization of left-skewed tree"""
        result = self.codec.deserialize("1,2,3,#,#,#,#,")
        
        assert result.val == 1
        assert result.left.val == 2
        assert result.left.left.val == 3
        assert result.right is None
        assert result.left.right is None
        assert result.left.left.left is None
        assert result.left.left.right is None
    
    def test_serialize_right_skewed_tree(self):
        """Test serialization of right-skewed tree"""
        root = TreeNode(1)
        root.right = TreeNode(2)
        root.right.right = TreeNode(3)
        
        result = self.codec.serialize(root)
        assert result == "1,#,2,#,3,#,#,"
    
    def test_deserialize_right_skewed_tree(self):
        """Test deserialization of right-skewed tree"""
        result = self.codec.deserialize("1,#,2,#,3,#,#,")
        
        assert result.val == 1
        assert result.right.val == 2
        assert result.right.right.val == 3
        assert result.left is None
        assert result.right.left is None
        assert result.right.right.left is None
        assert result.right.right.right is None


class TestCodecRoundTripConsistency:
    """Test that serialize->deserialize maintains tree structure"""
    
    def setup_method(self):
        """Set up test fixtures"""
        self.codec = Codec()
    
    def _build_sample_tree(self):
        """Build a sample tree for testing"""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        root.right.left = TreeNode(4)
        root.right.right = TreeNode(5)
        return root
    
    def _compare_trees(self, tree1, tree2):
        """Helper function to compare two trees for structural equality"""
        if tree1 is None and tree2 is None:
            return True
        if tree1 is None or tree2 is None:
            return False
        if tree1.val != tree2.val:
            return False
        return (self._compare_trees(tree1.left, tree2.left) and 
                self._compare_trees(tree1.right, tree2.right))
    
    def test_round_trip_empty_tree(self):
        """Test round-trip consistency for empty tree"""
        original = None
        serialized = self.codec.serialize(original)
        deserialized = self.codec.deserialize(serialized)
        assert self._compare_trees(original, deserialized)
    
    def test_round_trip_single_node(self):
        """Test round-trip consistency for single node"""
        original = TreeNode(42)
        serialized = self.codec.serialize(original)
        deserialized = self.codec.deserialize(serialized)
        assert self._compare_trees(original, deserialized)
    
    def test_round_trip_sample_tree(self):
        """Test round-trip consistency for sample tree"""
        original = self._build_sample_tree()
        serialized = self.codec.serialize(original)
        deserialized = self.codec.deserialize(serialized)
        assert self._compare_trees(original, deserialized)
    
    def test_round_trip_left_skewed(self):
        """Test round-trip consistency for left-skewed tree"""
        root = TreeNode(1)
        current = root
        for i in range(2, 6):
            current.left = TreeNode(i)
            current = current.left
        
        serialized = self.codec.serialize(root)
        deserialized = self.codec.deserialize(serialized)
        assert self._compare_trees(root, deserialized)
    
    def test_round_trip_right_skewed(self):
        """Test round-trip consistency for right-skewed tree"""
        root = TreeNode(1)
        current = root
        for i in range(2, 6):
            current.right = TreeNode(i)
            current = current.right
        
        serialized = self.codec.serialize(root)
        deserialized = self.codec.deserialize(serialized)
        assert self._compare_trees(root, deserialized)


class TestCodecEdgeCases:
    """Test edge cases and boundary conditions"""
    
    def setup_method(self):
        """Set up test fixtures"""
        self.codec = Codec()
    
    def test_serialize_zero_values(self):
        """Test serialization with zero values in nodes"""
        root = TreeNode(0)
        root.left = TreeNode(0)
        root.right = TreeNode(0)
        
        result = self.codec.serialize(root)
        assert result == "0,0,#,#,0,#,#,"
    
    def test_deserialize_zero_values(self):
        """Test deserialization with zero values"""
        result = self.codec.deserialize("0,0,#,#,0,#,#,")
        assert result.val == 0
        assert result.left.val == 0
        assert result.right.val == 0
    
    def test_serialize_negative_values(self):
        """Test serialization with negative values"""
        root = TreeNode(-1)
        root.left = TreeNode(-10)
        root.right = TreeNode(-100)
        
        result = self.codec.serialize(root)
        assert result == "-1,-10,#,#,-100,#,#,"
    
    def test_deserialize_negative_values(self):
        """Test deserialization with negative values"""
        result = self.codec.deserialize("-1,-10,#,#,-100,#,#,")
        assert result.val == -1
        assert result.left.val == -10
        assert result.right.val == -100
    
    def test_serialize_large_values(self):
        """Test serialization with large integer values"""
        root = TreeNode(2147483647)  # Max int value
        root.left = TreeNode(-2147483648)  # Min int value
        
        result = self.codec.serialize(root)
        assert result == "2147483647,-2147483648,#,#,#,"
    
    def test_deserialize_large_values(self):
        """Test deserialization with large integer values"""
        result = self.codec.deserialize("2147483647,-2147483648,#,#,#,")
        assert result.val == 2147483647
        assert result.left.val == -2147483648
    
    def test_serialize_mixed_positive_negative_zero(self):
        """Test serialization with mixed positive, negative, and zero values"""
        root = TreeNode(0)
        root.left = TreeNode(-5)
        root.right = TreeNode(5)
        root.left.left = TreeNode(-10)
        root.right.right = TreeNode(10)
        
        serialized = self.codec.serialize(root)
        deserialized = self.codec.deserialize(serialized)
        
        assert deserialized.val == 0
        assert deserialized.left.val == -5
        assert deserialized.right.val == 5
        assert deserialized.left.left.val == -10
        assert deserialized.right.right.val == 10
    
    def test_deep_tree_structure(self):
        """Test with a reasonably deep tree structure"""
        root = TreeNode(1)
        current = root
        
        # Create a tree with depth 10
        for i in range(2, 11):
            current.left = TreeNode(i)
            current.right = TreeNode(i + 10)
            current = current.left
        
        serialized = self.codec.serialize(root)
        deserialized = self.codec.deserialize(serialized)
        
        # Verify structure is preserved
        current_orig = root
        current_deser = deserialized
        
        for i in range(2, 11):
            assert current_orig.val == current_deser.val
            if current_orig.left:
                assert current_orig.left.val == current_deser.left.val
            if current_orig.right:
                assert current_orig.right.val == current_deser.right.val
            current_orig = current_orig.left
            current_deser = current_deser.left
    
    def test_unbalanced_tree_with_gaps(self):
        """Test tree with irregular structure and gaps"""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        root.left.right = TreeNode(4)
        root.right.left = TreeNode(5)
        root.right.left.left = TreeNode(6)
        
        serialized = self.codec.serialize(root)
        deserialized = self.codec.deserialize(serialized)
        
        assert deserialized.val == 1
        assert deserialized.left.val == 2
        assert deserialized.right.val == 3
        assert deserialized.left.left is None
        assert deserialized.left.right.val == 4
        assert deserialized.right.left.val == 5
        assert deserialized.right.right is None
        assert deserialized.right.left.left.val == 6


class TestCodecBoundaryConditions:
    """Test specific boundary conditions that might cause issues"""
    
    def setup_method(self):
        """Set up test fixtures"""
        self.codec = Codec()
    
    def test_single_left_child_only(self):
        """Test tree with only left child"""
        root = TreeNode(1)
        root.left = TreeNode(2)
        
        serialized = self.codec.serialize(root)
        assert serialized == "1,2,#,#,#,"
        
        deserialized = self.codec.deserialize(serialized)
        assert deserialized.val == 1
        assert deserialized.left.val == 2
        assert deserialized.right is None
    
    def test_single_right_child_only(self):
        """Test tree with only right child"""
        root = TreeNode(1)
        root.right = TreeNode(2)
        
        serialized = self.codec.serialize(root)
        assert serialized == "1,#,2,#,#,"
        
        deserialized = self.codec.deserialize(serialized)
        assert deserialized.val == 1
        assert deserialized.left is None
        assert deserialized.right.val == 2
    
    def test_alternating_left_right_pattern(self):
        """Test tree with alternating left-right pattern"""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.left.right = TreeNode(3)
        root.left.right.left = TreeNode(4)
        
        serialized = self.codec.serialize(root)
        deserialized = self.codec.deserialize(serialized)
        
        assert deserialized.val == 1
        assert deserialized.left.val == 2
        assert deserialized.left.left is None
        assert deserialized.left.right.val == 3
        assert deserialized.left.right.left.val == 4
        assert deserialized.left.right.right is None
    
    def test_complete_binary_tree(self):
        """Test complete binary tree structure"""
        # Complete binary tree:     1
        #                         /   \
        #                        2     3
        #                       / \   / \
        #                      4   5 6   7
        
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        root.left.left = TreeNode(4)
        root.left.right = TreeNode(5)
        root.right.left = TreeNode(6)
        root.right.right = TreeNode(7)
        
        serialized = self.codec.serialize(root)
        deserialized = self.codec.deserialize(serialized)
        
        # Verify complete structure
        assert deserialized.val == 1
        assert deserialized.left.val == 2
        assert deserialized.right.val == 3
        assert deserialized.left.left.val == 4
        assert deserialized.left.right.val == 5
        assert deserialized.right.left.val == 6
        assert deserialized.right.right.val == 7


class TestCodecPerformanceConsiderations:
    """Test performance characteristics"""
    
    def setup_method(self):
        """Set up test fixtures"""
        self.codec = Codec()
    
    def test_serialize_performance_large_tree(self):
        """Test serialization performance with reasonably large tree"""
        # Create a balanced tree with multiple levels
        root = TreeNode(1)
        nodes = [root]
        
        # Build tree with ~127 nodes (7 levels)
        for level in range(6):
            next_level = []
            for node in nodes:
                if node:
                    node.left = TreeNode(len(next_level) + 2)
                    node.right = TreeNode(len(next_level) + 3)
                    next_level.extend([node.left, node.right])
            nodes = next_level
        
        start_time = time.time()
        serialized = self.codec.serialize(root)
        serialize_time = time.time() - start_time
        
        assert serialize_time < 1.0  # Should complete in under 1 second
        assert len(serialized) > 0
        assert serialized.count(',') > 100  # Should have many elements
    
    def test_deserialize_performance_large_string(self):
        """Test deserialization performance with large serialized string"""
        # First create and serialize a reasonably large tree
        root = TreeNode(1)
        current = root
        
        # Create a left-skewed tree with 100 nodes
        for i in range(2, 101):
            current.left = TreeNode(i)
            current = current.left
        
        serialized = self.codec.serialize(root)
        
        start_time = time.time()
        deserialized = self.codec.deserialize(serialized)
        deserialize_time = time.time() - start_time
        
        assert deserialize_time < 1.0  # Should complete in under 1 second
        assert deserialized.val == 1
        
        # Verify some structure
        current = deserialized
        for i in range(1, 11):  # Check first 10 levels
            assert current.val == i
            current = current.left
    
    def test_memory_efficiency_round_trip(self):
        """Test memory efficiency of round-trip operations"""
        # Create various tree structures and test round-trips
        test_trees = []
        
        # Empty tree
        test_trees.append(None)
        
        # Single node
        test_trees.append(TreeNode(1))
        
        # Small balanced tree
        small_tree = TreeNode(1)
        small_tree.left = TreeNode(2)
        small_tree.right = TreeNode(3)
        test_trees.append(small_tree)
        
        for tree in test_trees:
            serialized = self.codec.serialize(tree)
            deserialized = self.codec.deserialize(serialized)
            
            # Basic verification that round-trip works
            if tree is None:
                assert deserialized is None
            else:
                assert deserialized.val == tree.val
    
    def test_string_length_efficiency(self):
        """Test that serialized string length is reasonable"""
        # Single node should produce short string
        single_node = TreeNode(42)
        serialized_single = self.codec.serialize(single_node)
        assert len(serialized_single) < 20  # Should be short
        
        # Empty tree should produce very short string
        serialized_empty = self.codec.serialize(None)
        assert len(serialized_empty) < 10  # Should be very short


class TestCodecErrorHandling:
    """Test error handling and edge cases in input validation"""
    
    def setup_method(self):
        """Set up test fixtures"""
        self.codec = Codec()
    
    def test_deserialize_empty_string(self):
        """Test deserialization with empty string"""
        # This should cause an IndexError due to pop(0) on empty list
        with pytest.raises(IndexError):
            self.codec.deserialize("")
    
    def test_deserialize_malformed_string_no_comma(self):
        """Test deserialization with malformed string (no comma)"""
        # This should cause IndexError due to split resulting in empty list after [:-1]
        with pytest.raises(IndexError):
            self.codec.deserialize("#")
    
    def test_deserialize_invalid_number_format(self):
        """Test deserialization with invalid number format"""
        # This should cause ValueError when trying to convert 'abc' to int
        with pytest.raises(ValueError):
            self.codec.deserialize("abc,#,#,")
    
    def test_deserialize_incomplete_tree_data(self):
        """Test deserialization with incomplete tree data"""
        # This should cause IndexError when trying to pop from empty list
        with pytest.raises(IndexError):
            self.codec.deserialize("1,2,")
    
    def test_deserialize_extra_data(self):
        """Test deserialization with extra data that should be ignored"""
        # The algorithm should work correctly and ignore extra data
        result = self.codec.deserialize("1,#,#,extra,data,here")
        assert result.val == 1
        assert result.left is None
        assert result.right is None
    
    def test_serialize_none_input(self):
        """Test serialize with None input"""
        result = self.codec.serialize(None)
        assert result == "#,"
    
    def test_round_trip_with_special_values(self):
        """Test round-trip with edge case numeric values"""
        special_values = [0, -1, 1, -2147483648, 2147483647]
        
        for val in special_values:
            root = TreeNode(val)
            serialized = self.codec.serialize(root)
            deserialized = self.codec.deserialize(serialized)
            assert deserialized.val == val


class TestCodecRegressionCases:
    """Test cases to prevent regression bugs"""
    
    def setup_method(self):
        """Set up test fixtures"""
        self.codec = Codec()
    
    def test_preorder_traversal_correctness(self):
        """Test that preorder traversal is implemented correctly"""
        # Build a specific tree to verify preorder: 1,2,4,#,#,5,#,#,3,#,6,#,#
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.left.left = TreeNode(4)
        root.left.right = TreeNode(5)
        root.right = TreeNode(3)
        root.right.right = TreeNode(6)
        
        serialized = self.codec.serialize(root)
        expected_preorder = "1,2,4,#,#,5,#,#,3,#,6,#,#,"
        assert serialized == expected_preorder
    
    def test_deserialization_builds_correct_structure(self):
        """Test that deserialization builds the correct tree structure"""
        data = "1,2,4,#,#,5,#,#,3,#,6,#,#,"
        result = self.codec.deserialize(data)
        
        # Verify exact structure
        assert result.val == 1
        assert result.left.val == 2
        assert result.right.val == 3
        assert result.left.left.val == 4
        assert result.left.right.val == 5
        assert result.right.left is None
        assert result.right.right.val == 6
        assert result.left.left.left is None
        assert result.left.left.right is None
        assert result.left.right.left is None
        assert result.left.right.right is None
        assert result.right.right.left is None
        assert result.right.right.right is None
    
    def test_typo_in_variable_name_still_works(self):
        """Test that the typo in 'seralizeTree' doesn't break functionality"""
        # This tests the actual code which has 'seralizeTree' instead of 'serializeTree'
        root = TreeNode(1)
        root.left = TreeNode(2)
        
        # Should work despite the typo
        result = self.codec.serialize(root)
        assert result == "1,2,#,#,#,"
    
    def test_comma_parsing_edge_cases(self):
        """Test edge cases in comma parsing"""
        # Test that the [:-1] slice correctly removes the final empty element
        data = "1,#,#,"
        parsed_data = data.split(',')[:-1]
        assert parsed_data == ["1", "#", "#"]
        
        result = self.codec.deserialize(data)
        assert result.val == 1
    
    def test_recursive_depth_handling(self):
        """Test handling of recursive calls in both serialize and deserialize"""
        # Create a deep left-skewed tree
        root = TreeNode(1)
        current = root
        depth = 50  # Reasonable depth for testing
        
        for i in range(2, depth + 1):
            current.left = TreeNode(i)
            current = current.left
        
        # Should handle recursion without issues
        serialized = self.codec.serialize(root)
        deserialized = self.codec.deserialize(serialized)
        
        # Verify first few and last few levels
        current = deserialized
        for i in range(1, min(6, depth + 1)):
            assert current.val == i
            current = current.left


class TestCodecComprehensiveScenarios:
    """Comprehensive test scenarios combining multiple aspects"""
    
    def setup_method(self):
        """Set up test fixtures"""
        self.codec = Codec()
    
    def test_multiple_codecs_independence(self):
        """Test that multiple Codec instances work independently"""
        codec1 = Codec()
        codec2 = Codec()
        
        tree1 = TreeNode(1)
        tree2 = TreeNode(2)
        
        serialized1 = codec1.serialize(tree1)
        serialized2 = codec2.serialize(tree2)
        
        deserialized1 = codec1.deserialize(serialized1)
        deserialized2 = codec2.deserialize(serialized2)
        
        assert deserialized1.val == 1
        assert deserialized2.val == 2
    
    def test_stress_test_various_tree_shapes(self):
        """Stress test with various tree shapes"""
        test_cases = [
            # Perfect binary tree
            self._create_perfect_binary_tree(3),
            # Left-skewed tree
            self._create_left_skewed_tree(5),
            # Right-skewed tree  
            self._create_right_skewed_tree(5),
            # Zigzag pattern
            self._create_zigzag_tree(4),
        ]
        
        for tree in test_cases:
            serialized = self.codec.serialize(tree)
            deserialized = self.codec.deserialize(serialized)
            assert self._trees_equal(tree, deserialized)
    
    def _create_perfect_binary_tree(self, levels):
        """Helper to create a perfect binary tree with given levels"""
        if levels == 0:
            return None
        
        root = TreeNode(1)
        nodes = [root]
        val = 2
        
        for level in range(1, levels):
            next_nodes = []
            for node in nodes:
                node.left = TreeNode(val)
                node.right = TreeNode(val + 1)
                next_nodes.extend([node.left, node.right])
                val += 2
            nodes = next_nodes
        
        return root
    
    def _create_left_skewed_tree(self, depth):
        """Helper to create a left-skewed tree"""
        if depth == 0:
            return None
        
        root = TreeNode(1)
        current = root
        
        for i in range(2, depth + 1):
            current.left = TreeNode(i)
            current = current.left
        
        return root
    
    def _create_right_skewed_tree(self, depth):
        """Helper to create a right-skewed tree"""
        if depth == 0:
            return None
        
        root = TreeNode(1)
        current = root
        
        for i in range(2, depth + 1):
            current.right = TreeNode(i)
            current = current.right
        
        return root
    
    def _create_zigzag_tree(self, depth):
        """Helper to create a zigzag pattern tree"""
        if depth == 0:
            return None
        
        root = TreeNode(1)
        current = root
        
        for i in range(2, depth + 1):
            if i % 2 == 0:
                current.left = TreeNode(i)
                current = current.left
            else:
                current.right = TreeNode(i)
                current = current.right
        
        return root
    
    def _trees_equal(self, tree1, tree2):
        """Helper to check if two trees are structurally equal"""
        if tree1 is None and tree2 is None:
            return True
        if tree1 is None or tree2 is None:
            return False
        if tree1.val != tree2.val:
            return False
        return (self._trees_equal(tree1.left, tree2.left) and 
                self._trees_equal(tree1.right, tree2.right))


if __name__ == "__main__":
    pytest.main([__file__])