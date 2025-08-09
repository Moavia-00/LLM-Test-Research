import pytest
from leetcode_problems.linked_list_cycle import ListNode, has_cycle, has_cycle_hash_set


class TestLinkedListCycle:
    """Test suite for linked list cycle detection algorithms"""
    
    def create_linked_list(self, values):
        """Helper method to create a linked list from values"""
        if not values:
            return None
        
        head = ListNode(values[0])
        current = head
        
        for val in values[1:]:
            current.next = ListNode(val)
            current = current.next
        
        return head
    
    def create_cycle_at_position(self, values, pos):
        """Helper method to create a linked list with cycle at given position"""
        if not values or pos >= len(values):
            return self.create_linked_list(values)
        
        head = self.create_linked_list(values)
        if pos == -1:
            return head
        
        # Find the node at position pos
        cycle_node = head
        for _ in range(pos):
            cycle_node = cycle_node.next
        
        # Find the tail and connect it to cycle_node
        current = head
        while current.next:
            current = current.next
        current.next = cycle_node
        
        return head
    
    # Test Floyd's Cycle Detection Algorithm (has_cycle)
    def test_has_cycle_empty_list(self):
        """Test empty list returns False"""
        assert has_cycle(None) == False
    
    def test_has_cycle_single_node_no_cycle(self):
        """Test single node without cycle returns False"""
        head = ListNode(1)
        assert has_cycle(head) == False
    
    def test_has_cycle_single_node_with_cycle(self):
        """Test single node with self-cycle returns True"""
        head = ListNode(1)
        head.next = head
        assert has_cycle(head) == True
    
    def test_has_cycle_two_nodes_no_cycle(self):
        """Test two nodes without cycle returns False"""
        head = self.create_linked_list([1, 2])
        assert has_cycle(head) == False
    
    def test_has_cycle_two_nodes_with_cycle(self):
        """Test two nodes with cycle returns True"""
        head = self.create_cycle_at_position([1, 2], 0)
        assert has_cycle(head) == True
    
    def test_has_cycle_multiple_nodes_no_cycle(self):
        """Test multiple nodes without cycle returns False"""
        head = self.create_linked_list([3, 2, 0, -4])
        assert has_cycle(head) == False
    
    def test_has_cycle_multiple_nodes_cycle_at_beginning(self):
        """Test cycle at the beginning of the list"""
        head = self.create_cycle_at_position([3, 2, 0, -4], 0)
        assert has_cycle(head) == True
    
    def test_has_cycle_multiple_nodes_cycle_at_middle(self):
        """Test cycle at the middle of the list"""
        head = self.create_cycle_at_position([3, 2, 0, -4], 1)
        assert has_cycle(head) == True
    
    def test_has_cycle_multiple_nodes_cycle_at_end(self):
        """Test cycle at the end of the list"""
        head = self.create_cycle_at_position([3, 2, 0, -4], 3)
        assert has_cycle(head) == True
    
    def test_has_cycle_large_list_no_cycle(self):
        """Test large list without cycle for performance"""
        values = list(range(1000))
        head = self.create_linked_list(values)
        assert has_cycle(head) == False
    
    def test_has_cycle_large_list_with_cycle(self):
        """Test large list with cycle for performance"""
        values = list(range(1000))
        head = self.create_cycle_at_position(values, 500)
        assert has_cycle(head) == True
    
    def test_has_cycle_negative_values(self):
        """Test with negative values in nodes"""
        head = self.create_cycle_at_position([-1, -2, -3, -4], 1)
        assert has_cycle(head) == True
    
    def test_has_cycle_duplicate_values_no_cycle(self):
        """Test with duplicate values but no cycle"""
        head = self.create_linked_list([1, 1, 1, 1])
        assert has_cycle(head) == False
    
    def test_has_cycle_duplicate_values_with_cycle(self):
        """Test with duplicate values and cycle"""
        head = self.create_cycle_at_position([1, 1, 1, 1], 2)
        assert has_cycle(head) == True
    
    # Test Hash Set Algorithm (has_cycle_hash_set)
    def test_has_cycle_hash_set_empty_list(self):
        """Test hash set method with empty list returns False"""
        assert has_cycle_hash_set(None) == False
    
    def test_has_cycle_hash_set_single_node_no_cycle(self):
        """Test hash set method with single node without cycle"""
        head = ListNode(1)
        assert has_cycle_hash_set(head) == False
    
    def test_has_cycle_hash_set_single_node_with_cycle(self):
        """Test hash set method with single node with self-cycle"""
        head = ListNode(1)
        head.next = head
        assert has_cycle_hash_set(head) == True
    
    def test_has_cycle_hash_set_two_nodes_no_cycle(self):
        """Test hash set method with two nodes without cycle"""
        head = self.create_linked_list([1, 2])
        assert has_cycle_hash_set(head) == False
    
    def test_has_cycle_hash_set_two_nodes_with_cycle(self):
        """Test hash set method with two nodes with cycle"""
        head = self.create_cycle_at_position([1, 2], 0)
        assert has_cycle_hash_set(head) == True
    
    def test_has_cycle_hash_set_multiple_nodes_no_cycle(self):
        """Test hash set method with multiple nodes without cycle"""
        head = self.create_linked_list([3, 2, 0, -4])
        assert has_cycle_hash_set(head) == False
    
    def test_has_cycle_hash_set_multiple_nodes_with_cycle(self):
        """Test hash set method with multiple nodes with cycle"""
        head = self.create_cycle_at_position([3, 2, 0, -4], 1)
        assert has_cycle_hash_set(head) == True
    
    def test_has_cycle_hash_set_large_list_no_cycle(self):
        """Test hash set method with large list without cycle"""
        values = list(range(1000))
        head = self.create_linked_list(values)
        assert has_cycle_hash_set(head) == False
    
    def test_has_cycle_hash_set_large_list_with_cycle(self):
        """Test hash set method with large list with cycle"""
        values = list(range(1000))
        head = self.create_cycle_at_position(values, 500)
        assert has_cycle_hash_set(head) == True
    
    # Comparative tests between both algorithms
    def test_both_algorithms_consistency_no_cycle(self):
        """Test both algorithms return same result for lists without cycles"""
        test_cases = [
            [],
            [1],
            [1, 2],
            [1, 2, 3, 4, 5],
            list(range(100))
        ]
        
        for values in test_cases:
            head = self.create_linked_list(values)
            floyd_result = has_cycle(head)
            hash_result = has_cycle_hash_set(head)
            assert floyd_result == hash_result == False, f"Failed for values: {values}"
    
    def test_both_algorithms_consistency_with_cycle(self):
        """Test both algorithms return same result for lists with cycles"""
        test_cases = [
            ([1], 0),
            ([1, 2], 0),
            ([1, 2], 1),
            ([1, 2, 3, 4, 5], 0),
            ([1, 2, 3, 4, 5], 2),
            ([1, 2, 3, 4, 5], 4),
            (list(range(100)), 50)
        ]
        
        for values, pos in test_cases:
            head = self.create_cycle_at_position(values, pos)
            floyd_result = has_cycle(head)
            hash_result = has_cycle_hash_set(head)
            assert floyd_result == hash_result == True, f"Failed for values: {values}, pos: {pos}"
    
    # Edge cases and boundary conditions
    def test_cycle_detection_boundary_conditions(self):
        """Test boundary conditions for cycle detection"""
        # Test with maximum constraint values
        head = ListNode(100000)  # Max positive value
        head.next = ListNode(-100000)  # Max negative value
        head.next.next = head  # Create cycle
        
        assert has_cycle(head) == True
        assert has_cycle_hash_set(head) == True
    
    def test_cycle_at_various_positions(self):
        """Test cycles at all possible positions in a list"""
        values = [1, 2, 3, 4, 5]
        
        for pos in range(len(values)):
            head = self.create_cycle_at_position(values, pos)
            assert has_cycle(head) == True, f"Failed to detect cycle at position {pos}"
            assert has_cycle_hash_set(head) == True, f"Hash set failed to detect cycle at position {pos}"
    
    def test_very_long_cycle(self):
        """Test with a very long cycle"""
        values = list(range(5000))
        head = self.create_cycle_at_position(values, 0)  # Cycle back to beginning
        
        assert has_cycle(head) == True
        assert has_cycle_hash_set(head) == True
    
    def test_short_cycle_in_long_list(self):
        """Test short cycle in a long list"""
        values = list(range(1000))
        head = self.create_cycle_at_position(values, 998)  # Cycle near the end
        
        assert has_cycle(head) == True
        assert has_cycle_hash_set(head) == True
    
    # Performance and stress tests
    def test_performance_no_cycle_maximum_size(self):
        """Test performance with maximum size list without cycle"""
        # Test with 10^4 nodes (constraint limit)
        values = list(range(10000))
        head = self.create_linked_list(values)
        
        assert has_cycle(head) == False
        assert has_cycle_hash_set(head) == False
    
    def test_performance_with_cycle_maximum_size(self):
        """Test performance with maximum size list with cycle"""
        # Test with 10^4 nodes (constraint limit)
        values = list(range(10000))
        head = self.create_cycle_at_position(values, 5000)
        
        assert has_cycle(head) == True
        assert has_cycle_hash_set(head) == True
    
    # Memory efficiency tests
    def test_floyd_algorithm_memory_efficiency(self):
        """Test that Floyd's algorithm uses constant space"""
        # This is more of a conceptual test - Floyd's algorithm should use O(1) space
        values = list(range(1000))
        head = self.create_cycle_at_position(values, 500)
        
        # The algorithm should work regardless of list size with constant memory
        assert has_cycle(head) == True
    
    # Error handling and robustness tests
    def test_node_with_zero_value(self):
        """Test nodes with zero values"""
        head = self.create_cycle_at_position([0, 0, 0], 1)
        assert has_cycle(head) == True
        assert has_cycle_hash_set(head) == True
    
    def test_mixed_positive_negative_values(self):
        """Test with mixed positive and negative values"""
        values = [-100, 50, -25, 75, 0, -1, 1]
        head = self.create_cycle_at_position(values, 3)
        
        assert has_cycle(head) == True
        assert has_cycle_hash_set(head) == True
    
    def test_immediate_cycle_detection(self):
        """Test that cycle is detected as soon as possible"""
        # Create a list where cycle is detected early
        head = ListNode(1)
        node2 = ListNode(2)
        head.next = node2
        node2.next = head  # Immediate cycle
        
        assert has_cycle(head) == True
        assert has_cycle_hash_set(head) == True
    
    # Specific algorithm behavior tests
    def test_floyd_algorithm_pointer_movement(self):
        """Test Floyd's algorithm pointer movement behavior"""
        # Create a specific case to test pointer movement
        values = [1, 2, 3, 4, 5, 6]
        head = self.create_cycle_at_position(values, 2)  # Cycle at position 2
        
        # The algorithm should detect the cycle
        assert has_cycle(head) == True
    
    def test_hash_set_algorithm_memory_usage(self):
        """Test hash set algorithm with various list sizes"""
        sizes = [1, 10, 100, 1000]
        
        for size in sizes:
            values = list(range(size))
            head = self.create_cycle_at_position(values, size // 2)
            assert has_cycle_hash_set(head) == True
    
    # Additional edge cases
    def test_cycle_with_single_element_loop(self):
        """Test cycle where a node points to itself"""
        head = ListNode(42)
        head.next = head
        
        assert has_cycle(head) == True
        assert has_cycle_hash_set(head) == True
    
    def test_no_cycle_with_null_termination(self):
        """Test proper null termination detection"""
        head = self.create_linked_list([1, 2, 3, 4, 5])
        # Ensure the last node points to None
        current = head
        while current.next:
            current = current.next
        assert current.next is None
        
        assert has_cycle(head) == False
        assert has_cycle_hash_set(head) == False