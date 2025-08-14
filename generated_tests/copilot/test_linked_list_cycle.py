import pytest
import time
from leetcode_problems.linked_list_cycle import ListNode, has_cycle, has_cycle_hash_set


class TestLinkedListCycle:
    """Comprehensive test suite for the Linked List Cycle problem (LeetCode 141)."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        pass
    
    # Helper methods for creating test linked lists
    def create_list_from_values(self, values):
        """Create a linked list from a list of values."""
        if not values:
            return None
        
        head = ListNode(values[0])
        current = head
        
        for val in values[1:]:
            current.next = ListNode(val)
            current = current.next
        
        return head
    
    def create_cycle_at_position(self, values, pos):
        """Create a linked list with a cycle at the given position."""
        if not values or pos < -1 or pos >= len(values):
            return self.create_list_from_values(values)
        
        head = self.create_list_from_values(values)
        
        if pos == -1:
            return head
        
        # Find the node at position 'pos'
        cycle_node = head
        for _ in range(pos):
            cycle_node = cycle_node.next
        
        # Find the tail and connect it to the cycle node
        current = head
        while current.next:
            current = current.next
        current.next = cycle_node
        
        return head
    
    def get_list_values(self, head, max_nodes=20):
        """Get values from a linked list (for debugging, stops at max_nodes to avoid infinite loops)."""
        values = []
        current = head
        count = 0
        
        while current and count < max_nodes:
            values.append(current.val)
            current = current.next
            count += 1
        
        return values
    
    # Test empty and null inputs for both functions
    def test_has_cycle_empty_list(self):
        """Test has_cycle with empty list (None)."""
        result = has_cycle(None)
        assert result is False, "Empty list should not have a cycle"
    
    def test_has_cycle_hash_set_empty_list(self):
        """Test has_cycle_hash_set with empty list (None)."""
        result = has_cycle_hash_set(None)
        assert result is False, "Empty list should not have a cycle"
    
    # Test single node cases
    def test_has_cycle_single_node_no_cycle(self):
        """Test has_cycle with single node, no cycle."""
        head = ListNode(1)
        result = has_cycle(head)
        assert result is False, "Single node without cycle should return False"
    
    def test_has_cycle_hash_set_single_node_no_cycle(self):
        """Test has_cycle_hash_set with single node, no cycle."""
        head = ListNode(1)
        result = has_cycle_hash_set(head)
        assert result is False, "Single node without cycle should return False"
    
    def test_has_cycle_single_node_self_cycle(self):
        """Test has_cycle with single node pointing to itself."""
        head = ListNode(1)
        head.next = head  # Self-cycle
        result = has_cycle(head)
        assert result is True, "Single node with self-cycle should return True"
    
    def test_has_cycle_hash_set_single_node_self_cycle(self):
        """Test has_cycle_hash_set with single node pointing to itself."""
        head = ListNode(1)
        head.next = head  # Self-cycle
        result = has_cycle_hash_set(head)
        assert result is True, "Single node with self-cycle should return True"
    
    # Test two node cases
    def test_has_cycle_two_nodes_no_cycle(self):
        """Test has_cycle with two nodes, no cycle."""
        head = self.create_list_from_values([1, 2])
        result = has_cycle(head)
        assert result is False, "Two nodes without cycle should return False"
    
    def test_has_cycle_hash_set_two_nodes_no_cycle(self):
        """Test has_cycle_hash_set with two nodes, no cycle."""
        head = self.create_list_from_values([1, 2])
        result = has_cycle_hash_set(head)
        assert result is False, "Two nodes without cycle should return False"
    
    def test_has_cycle_two_nodes_cycle_at_head(self):
        """Test has_cycle with two nodes, cycle pointing to head."""
        head = self.create_cycle_at_position([1, 2], 0)
        result = has_cycle(head)
        assert result is True, "Two nodes with cycle at head should return True"
    
    def test_has_cycle_hash_set_two_nodes_cycle_at_head(self):
        """Test has_cycle_hash_set with two nodes, cycle pointing to head."""
        head = self.create_cycle_at_position([1, 2], 0)
        result = has_cycle_hash_set(head)
        assert result is True, "Two nodes with cycle at head should return True"
    
    def test_has_cycle_two_nodes_cycle_at_second(self):
        """Test has_cycle with two nodes, cycle pointing to second node."""
        head = self.create_cycle_at_position([1, 2], 1)
        result = has_cycle(head)
        assert result is True, "Two nodes with cycle at second node should return True"
    
    def test_has_cycle_hash_set_two_nodes_cycle_at_second(self):
        """Test has_cycle_hash_set with two nodes, cycle pointing to second node."""
        head = self.create_cycle_at_position([1, 2], 1)
        result = has_cycle_hash_set(head)
        assert result is True, "Two nodes with cycle at second node should return True"
    
    # Test LeetCode examples
    def test_has_cycle_leetcode_example_1(self):
        """Test has_cycle with LeetCode Example 1: [3,2,0,-4], pos = 1."""
        head = self.create_cycle_at_position([3, 2, 0, -4], 1)
        result = has_cycle(head)
        assert result is True, "LeetCode Example 1 should have a cycle"
    
    def test_has_cycle_hash_set_leetcode_example_1(self):
        """Test has_cycle_hash_set with LeetCode Example 1: [3,2,0,-4], pos = 1."""
        head = self.create_cycle_at_position([3, 2, 0, -4], 1)
        result = has_cycle_hash_set(head)
        assert result is True, "LeetCode Example 1 should have a cycle"
    
    def test_has_cycle_leetcode_example_2(self):
        """Test has_cycle with LeetCode Example 2: [1,2], pos = 0."""
        head = self.create_cycle_at_position([1, 2], 0)
        result = has_cycle(head)
        assert result is True, "LeetCode Example 2 should have a cycle"
    
    def test_has_cycle_hash_set_leetcode_example_2(self):
        """Test has_cycle_hash_set with LeetCode Example 2: [1,2], pos = 0."""
        head = self.create_cycle_at_position([1, 2], 0)
        result = has_cycle_hash_set(head)
        assert result is True, "LeetCode Example 2 should have a cycle"
    
    def test_has_cycle_leetcode_example_3(self):
        """Test has_cycle with LeetCode Example 3: [1], pos = -1."""
        head = self.create_cycle_at_position([1], -1)
        result = has_cycle(head)
        assert result is False, "LeetCode Example 3 should not have a cycle"
    
    def test_has_cycle_hash_set_leetcode_example_3(self):
        """Test has_cycle_hash_set with LeetCode Example 3: [1], pos = -1."""
        head = self.create_cycle_at_position([1], -1)
        result = has_cycle_hash_set(head)
        assert result is False, "LeetCode Example 3 should not have a cycle"
    
    # Test various cycle positions
    def test_has_cycle_cycle_at_beginning(self):
        """Test has_cycle with cycle at the beginning of a longer list."""
        head = self.create_cycle_at_position([1, 2, 3, 4, 5], 0)
        result = has_cycle(head)
        assert result is True, "Cycle at beginning should be detected"
    
    def test_has_cycle_hash_set_cycle_at_beginning(self):
        """Test has_cycle_hash_set with cycle at the beginning of a longer list."""
        head = self.create_cycle_at_position([1, 2, 3, 4, 5], 0)
        result = has_cycle_hash_set(head)
        assert result is True, "Cycle at beginning should be detected"
    
    def test_has_cycle_cycle_at_middle(self):
        """Test has_cycle with cycle in the middle of the list."""
        head = self.create_cycle_at_position([1, 2, 3, 4, 5, 6], 2)
        result = has_cycle(head)
        assert result is True, "Cycle in middle should be detected"
    
    def test_has_cycle_hash_set_cycle_at_middle(self):
        """Test has_cycle_hash_set with cycle in the middle of the list."""
        head = self.create_cycle_at_position([1, 2, 3, 4, 5, 6], 2)
        result = has_cycle_hash_set(head)
        assert result is True, "Cycle in middle should be detected"
    
    def test_has_cycle_cycle_at_end(self):
        """Test has_cycle with cycle pointing to the last node."""
        head = self.create_cycle_at_position([1, 2, 3, 4, 5], 4)
        result = has_cycle(head)
        assert result is True, "Cycle at end should be detected"
    
    def test_has_cycle_hash_set_cycle_at_end(self):
        """Test has_cycle_hash_set with cycle pointing to the last node."""
        head = self.create_cycle_at_position([1, 2, 3, 4, 5], 4)
        result = has_cycle_hash_set(head)
        assert result is True, "Cycle at end should be detected"
    
    # Test lists without cycles of various lengths
    def test_has_cycle_no_cycle_length_3(self):
        """Test has_cycle with no cycle, length 3."""
        head = self.create_list_from_values([1, 2, 3])
        result = has_cycle(head)
        assert result is False, "No cycle should return False"
    
    def test_has_cycle_hash_set_no_cycle_length_3(self):
        """Test has_cycle_hash_set with no cycle, length 3."""
        head = self.create_list_from_values([1, 2, 3])
        result = has_cycle_hash_set(head)
        assert result is False, "No cycle should return False"
    
    def test_has_cycle_no_cycle_length_10(self):
        """Test has_cycle with no cycle, length 10."""
        head = self.create_list_from_values(list(range(1, 11)))
        result = has_cycle(head)
        assert result is False, "No cycle should return False"
    
    def test_has_cycle_hash_set_no_cycle_length_10(self):
        """Test has_cycle_hash_set with no cycle, length 10."""
        head = self.create_list_from_values(list(range(1, 11)))
        result = has_cycle_hash_set(head)
        assert result is False, "No cycle should return False"
    
    # Test edge cases with negative values (as per constraints)
    def test_has_cycle_negative_values_no_cycle(self):
        """Test has_cycle with negative values, no cycle."""
        head = self.create_list_from_values([-5, -3, -1, 0, 2, 4])
        result = has_cycle(head)
        assert result is False, "Negative values without cycle should return False"
    
    def test_has_cycle_hash_set_negative_values_no_cycle(self):
        """Test has_cycle_hash_set with negative values, no cycle."""
        head = self.create_list_from_values([-5, -3, -1, 0, 2, 4])
        result = has_cycle_hash_set(head)
        assert result is False, "Negative values without cycle should return False"
    
    def test_has_cycle_negative_values_with_cycle(self):
        """Test has_cycle with negative values and cycle."""
        head = self.create_cycle_at_position([-5, -3, -1, 0, 2, 4], 2)
        result = has_cycle(head)
        assert result is True, "Negative values with cycle should return True"
    
    def test_has_cycle_hash_set_negative_values_with_cycle(self):
        """Test has_cycle_hash_set with negative values and cycle."""
        head = self.create_cycle_at_position([-5, -3, -1, 0, 2, 4], 2)
        result = has_cycle_hash_set(head)
        assert result is True, "Negative values with cycle should return True"
    
    # Test boundary values (as per constraints: -10^5 <= Node.val <= 10^5)
    def test_has_cycle_boundary_values_no_cycle(self):
        """Test has_cycle with boundary values, no cycle."""
        head = self.create_list_from_values([-100000, -1, 0, 1, 100000])
        result = has_cycle(head)
        assert result is False, "Boundary values without cycle should return False"
    
    def test_has_cycle_hash_set_boundary_values_no_cycle(self):
        """Test has_cycle_hash_set with boundary values, no cycle."""
        head = self.create_list_from_values([-100000, -1, 0, 1, 100000])
        result = has_cycle_hash_set(head)
        assert result is False, "Boundary values without cycle should return False"
    
    def test_has_cycle_boundary_values_with_cycle(self):
        """Test has_cycle with boundary values and cycle."""
        head = self.create_cycle_at_position([-100000, -1, 0, 1, 100000], 1)
        result = has_cycle(head)
        assert result is True, "Boundary values with cycle should return True"
    
    def test_has_cycle_hash_set_boundary_values_with_cycle(self):
        """Test has_cycle_hash_set with boundary values and cycle."""
        head = self.create_cycle_at_position([-100000, -1, 0, 1, 100000], 1)
        result = has_cycle_hash_set(head)
        assert result is True, "Boundary values with cycle should return True"
    
    # Test duplicate values
    def test_has_cycle_duplicate_values_no_cycle(self):
        """Test has_cycle with duplicate values, no cycle."""
        head = self.create_list_from_values([1, 1, 2, 2, 3, 3])
        result = has_cycle(head)
        assert result is False, "Duplicate values without cycle should return False"
    
    def test_has_cycle_hash_set_duplicate_values_no_cycle(self):
        """Test has_cycle_hash_set with duplicate values, no cycle."""
        head = self.create_list_from_values([1, 1, 2, 2, 3, 3])
        result = has_cycle_hash_set(head)
        assert result is False, "Duplicate values without cycle should return False"
    
    def test_has_cycle_duplicate_values_with_cycle(self):
        """Test has_cycle with duplicate values and cycle."""
        head = self.create_cycle_at_position([1, 1, 2, 2, 3, 3], 2)
        result = has_cycle(head)
        assert result is True, "Duplicate values with cycle should return True"
    
    def test_has_cycle_hash_set_duplicate_values_with_cycle(self):
        """Test has_cycle_hash_set with duplicate values and cycle."""
        head = self.create_cycle_at_position([1, 1, 2, 2, 3, 3], 2)
        result = has_cycle_hash_set(head)
        assert result is True, "Duplicate values with cycle should return True"
    
    # Test algorithm-specific edge cases
    def test_has_cycle_floyd_algorithm_fast_pointer_edge(self):
        """Test has_cycle Floyd's algorithm when fast pointer reaches end exactly."""
        # Create a list where fast pointer reaches end without meeting slow
        head = self.create_list_from_values([1, 2, 3])
        result = has_cycle(head)
        assert result is False, "Fast pointer reaching end should return False"
    
    def test_has_cycle_early_termination_conditions(self):
        """Test has_cycle early termination conditions."""
        # Test when head.next is None
        head = ListNode(1)
        result = has_cycle(head)
        assert result is False, "Single node should terminate early"
        
        # Test when head is None (already covered but important for this test)
        result = has_cycle(None)
        assert result is False, "None head should terminate early"
    
    # Test performance with larger lists
    def test_has_cycle_performance_large_list_no_cycle(self):
        """Test has_cycle performance with large list, no cycle."""
        import time
        
        # Create a large list (1000 nodes) without cycle
        values = list(range(1000))
        head = self.create_list_from_values(values)
        
        start_time = time.time()
        result = has_cycle(head)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert result is False, "Large list without cycle should return False"
        assert execution_time < 0.1, f"Large list should be processed quickly: {execution_time:.3f}s"
    
    def test_has_cycle_hash_set_performance_large_list_no_cycle(self):
        """Test has_cycle_hash_set performance with large list, no cycle."""
        import time
        
        # Create a large list (1000 nodes) without cycle
        values = list(range(1000))
        head = self.create_list_from_values(values)
        
        start_time = time.time()
        result = has_cycle_hash_set(head)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert result is False, "Large list without cycle should return False"
        assert execution_time < 0.1, f"Large list should be processed quickly: {execution_time:.3f}s"
    
    def test_has_cycle_performance_large_list_with_cycle(self):
        """Test has_cycle performance with large list, with cycle."""
        import time
        
        # Create a large list (1000 nodes) with cycle at position 500
        values = list(range(1000))
        head = self.create_cycle_at_position(values, 500)
        
        start_time = time.time()
        result = has_cycle(head)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert result is True, "Large list with cycle should return True"
        assert execution_time < 0.1, f"Large list with cycle should be detected quickly: {execution_time:.3f}s"
    
    def test_has_cycle_hash_set_performance_large_list_with_cycle(self):
        """Test has_cycle_hash_set performance with large list, with cycle."""
        import time
        
        # Create a large list (1000 nodes) with cycle at position 500
        values = list(range(1000))
        head = self.create_cycle_at_position(values, 500)
        
        start_time = time.time()
        result = has_cycle_hash_set(head)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert result is True, "Large list with cycle should return True"
        assert execution_time < 0.1, f"Large list with cycle should be detected quickly: {execution_time:.3f}s"
    
    # Test algorithm consistency between both implementations
    def test_algorithm_consistency_no_cycle_cases(self):
        """Test that both algorithms produce consistent results for no-cycle cases."""
        test_cases = [
            [],
            [1],
            [1, 2],
            [1, 2, 3, 4, 5],
            [-5, -3, -1, 0, 2, 4],
            list(range(100))
        ]
        
        for values in test_cases:
            head = self.create_list_from_values(values)
            floyd_result = has_cycle(head)
            
            # Recreate the list for hash set test (since first test might have modified it)
            head = self.create_list_from_values(values)
            hash_result = has_cycle_hash_set(head)
            
            assert floyd_result == hash_result, \
                f"Algorithms should agree for values {values}: Floyd={floyd_result}, Hash={hash_result}"
            assert floyd_result is False, f"No cycle case should return False for {values}"
    
    def test_algorithm_consistency_cycle_cases(self):
        """Test that both algorithms produce consistent results for cycle cases."""
        test_cases = [
            ([1, 2], 0),
            ([1, 2], 1),
            ([1, 2, 3, 4, 5], 0),
            ([1, 2, 3, 4, 5], 2),
            ([1, 2, 3, 4, 5], 4),
            (list(range(1, 11)), 5)
        ]
        
        for values, pos in test_cases:
            head = self.create_cycle_at_position(values, pos)
            floyd_result = has_cycle(head)
            
            # Recreate the list for hash set test
            head = self.create_cycle_at_position(values, pos)
            hash_result = has_cycle_hash_set(head)
            
            assert floyd_result == hash_result, \
                f"Algorithms should agree for values {values}, pos {pos}: Floyd={floyd_result}, Hash={hash_result}"
            assert floyd_result is True, f"Cycle case should return True for {values}, pos {pos}"
    
    # Test return type validation
    def test_return_type_validation(self):
        """Test that both functions return boolean values."""
        test_cases = [
            None,
            self.create_list_from_values([1]),
            self.create_list_from_values([1, 2, 3]),
            self.create_cycle_at_position([1, 2, 3], 1)
        ]
        
        for head in test_cases:
            floyd_result = has_cycle(head)
            hash_result = has_cycle_hash_set(head)
            
            assert isinstance(floyd_result, bool), "has_cycle should return boolean"
            assert isinstance(hash_result, bool), "has_cycle_hash_set should return boolean"
    
    # Test memory efficiency comparison
    def test_memory_efficiency_comparison(self):
        """Test that Floyd's algorithm uses less memory than hash set approach."""
        # This is more of a conceptual test since we can't easily measure memory in pytest
        # But we can verify that hash set approach creates a set while Floyd's doesn't
        
        # Create a list for testing
        head = self.create_list_from_values([1, 2, 3, 4, 5])
        
        # Floyd's algorithm should work without creating additional data structures
        result_floyd = has_cycle(head)
        
        # Hash set approach creates a set (we can't measure directly, but it's documented)
        head = self.create_list_from_values([1, 2, 3, 4, 5])  # Recreate
        result_hash = has_cycle_hash_set(head)
        
        # Both should produce same result
        assert result_floyd == result_hash, "Both algorithms should produce same result"
        assert result_floyd is False, "Test list has no cycle"
    
    # Test robustness with unusual node arrangements
    def test_robustness_immediate_cycle(self):
        """Test robustness when cycle occurs immediately (head points to itself)."""
        head = ListNode(1)
        head.next = head
        
        floyd_result = has_cycle(head)
        hash_result = has_cycle_hash_set(head)
        
        assert floyd_result is True, "Immediate self-cycle should be detected by Floyd's"
        assert hash_result is True, "Immediate self-cycle should be detected by hash set"
        assert floyd_result == hash_result, "Both algorithms should agree"
    
    def test_robustness_alternating_cycle(self):
        """Test robustness with alternating cycle (two nodes pointing to each other)."""
        node1 = ListNode(1)
        node2 = ListNode(2)
        node1.next = node2
        node2.next = node1
        
        floyd_result = has_cycle(node1)
        hash_result = has_cycle_hash_set(node1)
        
        assert floyd_result is True, "Alternating cycle should be detected by Floyd's"
        assert hash_result is True, "Alternating cycle should be detected by hash set"
        assert floyd_result == hash_result, "Both algorithms should agree"
    
    # Test with zero values
    def test_zero_values_handling(self):
        """Test handling of zero values in the list."""
        # Test no cycle case
        head = self.create_list_from_values([0, 0, 0, 0])
        floyd_result = has_cycle(head)
        hash_result = has_cycle_hash_set(head)
        
        assert floyd_result is False, "Zero values without cycle should return False"
        assert hash_result is False, "Zero values without cycle should return False"
        
        # Test cycle case  
        head = self.create_cycle_at_position([0, 0, 0, 0], 1)
        floyd_result = has_cycle(head)
        hash_result = has_cycle_hash_set(head)
        
        assert floyd_result is True, "Zero values with cycle should return True"
        assert hash_result is True, "Zero values with cycle should return True"
    
    # Test comprehensive edge case combinations
    def test_comprehensive_edge_cases(self):
        """Test comprehensive combination of edge cases."""
        edge_cases = [
            # (description, values, cycle_pos, expected_result)
            ("Empty list", [], -1, False),
            ("Single node no cycle", [42], -1, False),
            ("Two nodes no cycle", [1, 2], -1, False),
            ("Two nodes cycle at 0", [1, 2], 0, True),
            ("Two nodes cycle at 1", [1, 2], 1, True),
            ("Multiple nodes no cycle", [1, 2, 3, 4, 5], -1, False),
            ("Multiple nodes cycle at start", [1, 2, 3, 4, 5], 0, True),
            ("Multiple nodes cycle at middle", [1, 2, 3, 4, 5], 2, True),
            ("Multiple nodes cycle at end", [1, 2, 3, 4, 5], 4, True),
        ]
        
        for description, values, cycle_pos, expected in edge_cases:
            if not values:
                head = None
            else:
                head = self.create_cycle_at_position(values, cycle_pos)
            
            floyd_result = has_cycle(head)
            
            if not values:
                head = None
            else:
                head = self.create_cycle_at_position(values, cycle_pos)
            
            hash_result = has_cycle_hash_set(head)
            
            assert floyd_result == expected, f"Floyd's failed for: {description}"
            assert hash_result == expected, f"Hash set failed for: {description}"
            assert floyd_result == hash_result, f"Algorithms disagree for: {description}"
