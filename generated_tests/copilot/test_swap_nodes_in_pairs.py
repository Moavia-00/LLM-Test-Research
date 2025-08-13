import pytest
import time
from leetcode_problems.swap_nodes_in_pairs import ListNode, Solution


class TestSwapNodesInPairs:
    """Comprehensive test suite for LeetCode Problem 24: Swap Nodes in Pairs"""
    
    def setup_method(self):
        """Initialize Solution instance for each test"""
        self.solution = Solution()
    
    def create_linked_list(self, values):
        """Helper method to create a linked list from a list of values"""
        if not values:
            return None
        
        head = ListNode(values[0])
        current = head
        for val in values[1:]:
            current.next = ListNode(val)
            current = current.next
        return head
    
    def linked_list_to_list(self, head):
        """Helper method to convert linked list to Python list for easy comparison"""
        result = []
        current = head
        while current:
            result.append(current.val)
            current = current.next
        return result
    
    def assert_lists_equal(self, head, expected_values):
        """Helper method to assert linked list equals expected values"""
        actual_values = self.linked_list_to_list(head)
        assert actual_values == expected_values, f"Expected {expected_values}, got {actual_values}"
    
    # Basic functionality tests
    def test_basic_even_length_list(self):
        """Test basic case with even number of nodes"""
        head = self.create_linked_list([1, 2, 3, 4])
        result = self.solution.swapPairs(head)
        self.assert_lists_equal(result, [2, 1, 4, 3])
    
    def test_basic_odd_length_list(self):
        """Test basic case with odd number of nodes"""
        head = self.create_linked_list([1, 2, 3, 4, 5])
        result = self.solution.swapPairs(head)
        self.assert_lists_equal(result, [2, 1, 4, 3, 5])
    
    def test_two_nodes_only(self):
        """Test with exactly two nodes"""
        head = self.create_linked_list([1, 2])
        result = self.solution.swapPairs(head)
        self.assert_lists_equal(result, [2, 1])
    
    def test_four_nodes(self):
        """Test with exactly four nodes"""
        head = self.create_linked_list([1, 2, 3, 4])
        result = self.solution.swapPairs(head)
        self.assert_lists_equal(result, [2, 1, 4, 3])
    
    def test_six_nodes(self):
        """Test with six nodes"""
        head = self.create_linked_list([1, 2, 3, 4, 5, 6])
        result = self.solution.swapPairs(head)
        self.assert_lists_equal(result, [2, 1, 4, 3, 6, 5])
    
    # Edge cases
    def test_empty_list(self):
        """Test with empty linked list"""
        result = self.solution.swapPairs(None)
        assert result is None
    
    def test_single_node(self):
        """Test with single node"""
        head = self.create_linked_list([1])
        result = self.solution.swapPairs(head)
        self.assert_lists_equal(result, [1])
    
    def test_three_nodes(self):
        """Test with three nodes (odd length)"""
        head = self.create_linked_list([1, 2, 3])
        result = self.solution.swapPairs(head)
        self.assert_lists_equal(result, [2, 1, 3])
    
    def test_five_nodes(self):
        """Test with five nodes (odd length)"""
        head = self.create_linked_list([1, 2, 3, 4, 5])
        result = self.solution.swapPairs(head)
        self.assert_lists_equal(result, [2, 1, 4, 3, 5])
    
    def test_seven_nodes(self):
        """Test with seven nodes (odd length)"""
        head = self.create_linked_list([1, 2, 3, 4, 5, 6, 7])
        result = self.solution.swapPairs(head)
        self.assert_lists_equal(result, [2, 1, 4, 3, 6, 5, 7])
    
    # Value-specific tests
    def test_duplicate_values(self):
        """Test with duplicate values"""
        head = self.create_linked_list([1, 1, 2, 2])
        result = self.solution.swapPairs(head)
        self.assert_lists_equal(result, [1, 1, 2, 2])
    
    def test_all_same_values(self):
        """Test with all identical values"""
        head = self.create_linked_list([5, 5, 5, 5, 5, 5])
        result = self.solution.swapPairs(head)
        self.assert_lists_equal(result, [5, 5, 5, 5, 5, 5])
    
    def test_negative_values(self):
        """Test with negative values"""
        head = self.create_linked_list([-1, -2, -3, -4])
        result = self.solution.swapPairs(head)
        self.assert_lists_equal(result, [-2, -1, -4, -3])
    
    def test_mixed_positive_negative(self):
        """Test with mixed positive and negative values"""
        head = self.create_linked_list([-1, 2, -3, 4, 5])
        result = self.solution.swapPairs(head)
        self.assert_lists_equal(result, [2, -1, 4, -3, 5])
    
    def test_zero_values(self):
        """Test with zero values"""
        head = self.create_linked_list([0, 1, 0, 2])
        result = self.solution.swapPairs(head)
        self.assert_lists_equal(result, [1, 0, 2, 0])
    
    def test_large_values(self):
        """Test with large values"""
        head = self.create_linked_list([1000000, 999999, 1000001, 999998])
        result = self.solution.swapPairs(head)
        self.assert_lists_equal(result, [999999, 1000000, 999998, 1000001])
    
    # Boundary value tests
    def test_maximum_integer_values(self):
        """Test with maximum integer values"""
        max_val = 2**31 - 1
        min_val = -2**31
        head = self.create_linked_list([max_val, min_val, max_val - 1, min_val + 1])
        result = self.solution.swapPairs(head)
        self.assert_lists_equal(result, [min_val, max_val, min_val + 1, max_val - 1])
    
    # Pattern tests
    def test_ascending_sequence(self):
        """Test with ascending sequence"""
        head = self.create_linked_list([1, 2, 3, 4, 5, 6, 7, 8])
        result = self.solution.swapPairs(head)
        self.assert_lists_equal(result, [2, 1, 4, 3, 6, 5, 8, 7])
    
    def test_descending_sequence(self):
        """Test with descending sequence"""
        head = self.create_linked_list([8, 7, 6, 5, 4, 3, 2, 1])
        result = self.solution.swapPairs(head)
        self.assert_lists_equal(result, [7, 8, 5, 6, 3, 4, 1, 2])
    
    def test_alternating_pattern(self):
        """Test with alternating high-low pattern"""
        head = self.create_linked_list([10, 1, 20, 2, 30, 3])
        result = self.solution.swapPairs(head)
        self.assert_lists_equal(result, [1, 10, 2, 20, 3, 30])
    
    # Return value and structure validation
    def test_return_type_none_input(self):
        """Verify return type for None input"""
        result = self.solution.swapPairs(None)
        assert result is None
    
    def test_return_type_valid_input(self):
        """Verify return type for valid input"""
        head = self.create_linked_list([1, 2])
        result = self.solution.swapPairs(head)
        assert isinstance(result, ListNode)
    
    def test_original_head_preserved(self):
        """Verify that the original head node is returned (values swapped, not nodes)"""
        head = self.create_linked_list([1, 2, 3, 4])
        original_head_id = id(head)
        result = self.solution.swapPairs(head)
        # The returned head should be the same object as the original head
        assert id(result) == original_head_id
    
    def test_list_structure_preserved(self):
        """Verify that the linked list structure is preserved"""
        head = self.create_linked_list([1, 2, 3, 4])
        original_nodes = []
        current = head
        while current:
            original_nodes.append(id(current))
            current = current.next
        
        result = self.solution.swapPairs(head)
        
        # Verify same nodes exist in same order
        result_nodes = []
        current = result
        while current:
            result_nodes.append(id(current))
            current = current.next
        
        assert original_nodes == result_nodes, "Node structure should be preserved"
    
    def test_node_connections_preserved(self):
        """Verify that node connections remain intact"""
        head = self.create_linked_list([1, 2, 3, 4])
        
        # Store original next relationships
        original_next = {}
        current = head
        while current:
            original_next[id(current)] = id(current.next) if current.next else None
            current = current.next
        
        result = self.solution.swapPairs(head)
        
        # Verify next relationships are preserved
        current = result
        while current:
            expected_next = original_next[id(current)]
            actual_next = id(current.next) if current.next else None
            assert actual_next == expected_next, "Node connections should be preserved"
            current = current.next
    
    # Performance tests
    def test_large_list_performance(self):
        """Test performance with large linked list"""
        # Create a large list (10,000 nodes)
        large_values = list(range(10000))
        head = self.create_linked_list(large_values)
        
        start_time = time.time()
        result = self.solution.swapPairs(head)
        end_time = time.time()
        
        # Should complete in reasonable time (less than 1 second)
        assert end_time - start_time < 1.0, "Algorithm should handle large lists efficiently"
        
        # Verify correctness for first few and last few elements
        result_values = self.linked_list_to_list(result)
        assert result_values[:10] == [1, 0, 3, 2, 5, 4, 7, 6, 9, 8]
        assert result_values[-10:] == [9991, 9990, 9993, 9992, 9995, 9994, 9997, 9996, 9999, 9998]
    
    def test_very_large_list_performance(self):
        """Test performance with very large linked list"""
        # Create a very large list (100,000 nodes)
        large_values = list(range(100000))
        head = self.create_linked_list(large_values)
        
        start_time = time.time()
        result = self.solution.swapPairs(head)
        end_time = time.time()
        
        # Should complete in reasonable time (less than 5 seconds)
        assert end_time - start_time < 5.0, "Algorithm should handle very large lists reasonably"
        assert isinstance(result, ListNode), "Should return a valid ListNode"
    
    # Memory efficiency tests
    def test_memory_efficiency(self):
        """Test that algorithm doesn't create new nodes"""
        head = self.create_linked_list([1, 2, 3, 4])
        
        # Count original nodes
        original_node_count = 0
        current = head
        original_nodes = set()
        while current:
            original_nodes.add(id(current))
            original_node_count += 1
            current = current.next
        
        result = self.solution.swapPairs(head)
        
        # Count result nodes
        result_node_count = 0
        current = result
        result_nodes = set()
        while current:
            result_nodes.add(id(current))
            result_node_count += 1
            current = current.next
        
        # Should have same number of nodes and same node objects
        assert original_node_count == result_node_count
        assert original_nodes == result_nodes, "Should reuse original nodes, not create new ones"
    
    # Algorithm correctness verification
    def test_swap_pattern_verification(self):
        """Verify the specific swap pattern is correct"""
        # Test cases with known patterns
        test_cases = [
            ([1, 2], [2, 1]),
            ([1, 2, 3], [2, 1, 3]),
            ([1, 2, 3, 4], [2, 1, 4, 3]),
            ([1, 2, 3, 4, 5], [2, 1, 4, 3, 5]),
            ([1, 2, 3, 4, 5, 6], [2, 1, 4, 3, 6, 5]),
            ([1, 2, 3, 4, 5, 6, 7], [2, 1, 4, 3, 6, 5, 7]),
            ([1, 2, 3, 4, 5, 6, 7, 8], [2, 1, 4, 3, 6, 5, 8, 7]),
        ]
        
        for input_values, expected_values in test_cases:
            head = self.create_linked_list(input_values)
            result = self.solution.swapPairs(head)
            self.assert_lists_equal(result, expected_values)
    
    # Edge case stress tests
    def test_repeated_swapping_idempotent(self):
        """Test that swapping twice returns to original"""
        original_values = [1, 2, 3, 4, 5, 6]
        head = self.create_linked_list(original_values)
        
        # First swap
        result1 = self.solution.swapPairs(head)
        first_swap_values = self.linked_list_to_list(result1)
        
        # Second swap - should return to original
        result2 = self.solution.swapPairs(result1)
        final_values = self.linked_list_to_list(result2)
        
        assert final_values == original_values, "Double swap should return to original"
        assert first_swap_values == [2, 1, 4, 3, 6, 5], "First swap should be correct"
    
    def test_single_pair_multiple_times(self):
        """Test swapping a single pair multiple times"""
        head = self.create_linked_list([10, 20])
        
        # Swap multiple times
        for i in range(5):
            result = self.solution.swapPairs(head)
            if i % 2 == 0:  # Even iterations
                self.assert_lists_equal(result, [20, 10])
            else:  # Odd iterations
                self.assert_lists_equal(result, [10, 20])
    
    # Regression tests
    def test_no_infinite_loop_single_node(self):
        """Ensure no infinite loop with single node"""
        head = self.create_linked_list([42])
        result = self.solution.swapPairs(head)
        self.assert_lists_equal(result, [42])
    
    def test_no_infinite_loop_empty_list(self):
        """Ensure no infinite loop with empty list"""
        result = self.solution.swapPairs(None)
        assert result is None
    
    def test_algorithm_termination(self):
        """Test that algorithm always terminates"""
        test_lengths = [0, 1, 2, 3, 4, 5, 10, 15, 20, 100]
        
        for length in test_lengths:
            if length == 0:
                head = None
            else:
                head = self.create_linked_list(list(range(length)))
            
            # Should complete without hanging
            start_time = time.time()
            result = self.solution.swapPairs(head)
            end_time = time.time()
            
            assert end_time - start_time < 0.1, f"Algorithm should terminate quickly for length {length}"


# Helper test class for ListNode validation
class TestListNode:
    """Test suite for the ListNode class itself"""
    
    def test_listnode_creation(self):
        """Test ListNode creation"""
        node = ListNode(5)
        assert node.val == 5
        assert node.next is None
    
    def test_listnode_chaining(self):
        """Test ListNode chaining"""
        node1 = ListNode(1)
        node2 = ListNode(2)
        node1.next = node2
        
        assert node1.val == 1
        assert node1.next == node2
        assert node2.val == 2
        assert node2.next is None
    
    def test_listnode_with_various_types(self):
        """Test ListNode with various value types"""
        # Test with different numeric types
        node_int = ListNode(42)
        node_negative = ListNode(-10)
        node_zero = ListNode(0)
        node_large = ListNode(2**31 - 1)
        
        assert node_int.val == 42
        assert node_negative.val == -10
        assert node_zero.val == 0
        assert node_large.val == 2**31 - 1


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
