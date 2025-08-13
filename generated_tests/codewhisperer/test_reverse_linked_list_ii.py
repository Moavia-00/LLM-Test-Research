import pytest
import time
from leetcode_problems.reverse_linked_list_ii import Solution


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
    
    def __eq__(self, other):
        """Helper for comparing linked lists"""
        if not isinstance(other, ListNode):
            return False
        current_self, current_other = self, other
        while current_self and current_other:
            if current_self.val != current_other.val:
                return False
            current_self, current_other = current_self.next, current_other.next
        return current_self is None and current_other is None
    
    def __hash__(self):
        """Make ListNode hashable for set operations"""
        return id(self)


def create_linked_list(values):
    """Helper to create linked list from list of values"""
    if not values:
        return None
    head = ListNode(values[0])
    current = head
    for val in values[1:]:
        current.next = ListNode(val)
        current = current.next
    return head


def linked_list_to_list(head):
    """Helper to convert linked list to Python list for easy comparison"""
    result = []
    current = head
    while current:
        result.append(current.val)
        current = current.next
    return result


class TestReverseBetween:
    
    def setup_method(self):
        """Setup for each test method"""
        self.solution = Solution()
    
    # Basic functionality tests
    def test_reverse_middle_section(self):
        """Test reversing middle section of linked list"""
        head = create_linked_list([1, 2, 3, 4, 5])
        result = self.solution.reverseBetween(head, 2, 4)
        assert linked_list_to_list(result) == [1, 4, 3, 2, 5]
    
    def test_reverse_from_beginning(self):
        """Test reversing from the first node"""
        head = create_linked_list([1, 2, 3, 4, 5])
        result = self.solution.reverseBetween(head, 1, 3)
        assert linked_list_to_list(result) == [3, 2, 1, 4, 5]
    
    def test_reverse_to_end(self):
        """Test reversing to the last node"""
        head = create_linked_list([1, 2, 3, 4, 5])
        result = self.solution.reverseBetween(head, 3, 5)
        assert linked_list_to_list(result) == [1, 2, 5, 4, 3]
    
    def test_reverse_entire_list(self):
        """Test reversing entire linked list"""
        head = create_linked_list([1, 2, 3, 4])
        result = self.solution.reverseBetween(head, 1, 4)
        assert linked_list_to_list(result) == [4, 3, 2, 1]
    
    # Edge cases and boundary conditions
    def test_single_node_list(self):
        """Test with single node list"""
        head = create_linked_list([1])
        result = self.solution.reverseBetween(head, 1, 1)
        assert linked_list_to_list(result) == [1]
    
    def test_two_node_list_reverse_both(self):
        """Test reversing both nodes in two-node list"""
        head = create_linked_list([1, 2])
        result = self.solution.reverseBetween(head, 1, 2)
        assert linked_list_to_list(result) == [2, 1]
    
    def test_two_node_list_reverse_first(self):
        """Test reversing only first node in two-node list"""
        head = create_linked_list([1, 2])
        result = self.solution.reverseBetween(head, 1, 1)
        assert linked_list_to_list(result) == [1, 2]
    
    def test_two_node_list_reverse_second(self):
        """Test reversing only second node in two-node list"""
        head = create_linked_list([1, 2])
        result = self.solution.reverseBetween(head, 2, 2)
        assert linked_list_to_list(result) == [1, 2]
    
    def test_same_start_end_positions(self):
        """Test when m equals n (no reversal needed)"""
        head = create_linked_list([1, 2, 3, 4, 5])
        result = self.solution.reverseBetween(head, 3, 3)
        assert linked_list_to_list(result) == [1, 2, 3, 4, 5]
    
    def test_adjacent_positions(self):
        """Test reversing adjacent positions"""
        head = create_linked_list([1, 2, 3, 4, 5])
        result = self.solution.reverseBetween(head, 2, 3)
        assert linked_list_to_list(result) == [1, 3, 2, 4, 5]
    
    def test_reverse_last_two_nodes(self):
        """Test reversing last two nodes"""
        head = create_linked_list([1, 2, 3, 4, 5])
        result = self.solution.reverseBetween(head, 4, 5)
        assert linked_list_to_list(result) == [1, 2, 3, 5, 4]
    
    def test_reverse_first_two_nodes(self):
        """Test reversing first two nodes"""
        head = create_linked_list([1, 2, 3, 4, 5])
        result = self.solution.reverseBetween(head, 1, 2)
        assert linked_list_to_list(result) == [2, 1, 3, 4, 5]
    
    # Boundary value tests
    def test_minimum_valid_positions(self):
        """Test with minimum valid m=1, n=1"""
        head = create_linked_list([5])
        result = self.solution.reverseBetween(head, 1, 1)
        assert linked_list_to_list(result) == [5]
    
    def test_large_list_partial_reverse(self):
        """Test partial reversal on larger list"""
        values = list(range(1, 11))  # [1, 2, 3, ..., 10]
        head = create_linked_list(values)
        result = self.solution.reverseBetween(head, 3, 7)
        expected = [1, 2, 7, 6, 5, 4, 3, 8, 9, 10]
        assert linked_list_to_list(result) == expected
    
    # Error handling and validation tests
    def test_empty_list_handling(self):
        """Test behavior with empty list (None)"""
        result = self.solution.reverseBetween(None, 1, 1)
        assert result is None
    
    def test_maintains_node_references(self):
        """Test that original node objects are reused, not copied"""
        head = create_linked_list([1, 2, 3])
        original_nodes = []
        current = head
        while current:
            original_nodes.append(current)
            current = current.next
        
        result = self.solution.reverseBetween(head, 1, 3)
        result_nodes = []
        current = result
        while current:
            result_nodes.append(current)
            current = current.next
        
        # All original nodes should still be present
        assert set(original_nodes) == set(result_nodes)
    
    def test_node_connections_integrity(self):
        """Test that all node connections are properly maintained"""
        head = create_linked_list([1, 2, 3, 4, 5])
        result = self.solution.reverseBetween(head, 2, 4)
        
        # Verify no cycles exist
        visited = set()
        current = result
        while current:
            assert current not in visited, "Cycle detected in linked list"
            visited.add(current)
            current = current.next
        
        # Verify correct length
        assert len(visited) == 5
    
    # Performance tests
    def test_performance_large_list(self):
        """Test performance with large linked list"""
        size = 10000
        values = list(range(size))
        head = create_linked_list(values)
        
        start_time = time.time()
        result = self.solution.reverseBetween(head, 1000, 9000)
        end_time = time.time()
        
        # Should complete in reasonable time (less than 1 second)
        assert end_time - start_time < 1.0
        
        # Verify basic correctness - list should have same length
        result_list = linked_list_to_list(result)
        assert len(result_list) == size
        
        # Verify first few and last few elements are correct
        assert result_list[:5] == [0, 1, 2, 3, 4]
        assert result_list[-5:] == [9995, 9996, 9997, 9998, 9999]
    
    def test_performance_multiple_operations(self):
        """Test performance of multiple reverse operations"""
        operations = []
        for i in range(100):
            head = create_linked_list([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
            start_time = time.time()
            self.solution.reverseBetween(head, 2, 8)
            end_time = time.time()
            operations.append(end_time - start_time)
        
        # Average operation should be very fast
        avg_time = sum(operations) / len(operations)
        assert avg_time < 0.001  # Less than 1ms on average
    
    # Stress tests
    def test_reverse_patterns(self):
        """Test various reversal patterns"""
        test_cases = [
            ([1, 2, 3, 4, 5, 6], 1, 6, [6, 5, 4, 3, 2, 1]),
            ([1, 2, 3, 4, 5, 6], 2, 5, [1, 5, 4, 3, 2, 6]),
            ([1, 2, 3, 4, 5, 6], 3, 4, [1, 2, 4, 3, 5, 6]),
            ([1], 1, 1, [1]),
            ([1, 2], 1, 2, [2, 1]),
            ([1, 2, 3], 1, 1, [1, 2, 3]),
            ([1, 2, 3], 3, 3, [1, 2, 3]),
        ]
        
        for values, m, n, expected in test_cases:
            head = create_linked_list(values)
            result = self.solution.reverseBetween(head, m, n)
            assert linked_list_to_list(result) == expected, f"Failed for {values}, m={m}, n={n}"
    
    def test_memory_efficiency(self):
        """Test that no unnecessary nodes are created"""
        import gc
        
        # Force garbage collection
        gc.collect()
        initial_objects = len(gc.get_objects())
        
        head = create_linked_list([1, 2, 3, 4, 5])
        result = self.solution.reverseBetween(head, 2, 4)
        
        # Force garbage collection again
        gc.collect()
        final_objects = len(gc.get_objects())
        
        # Should not create significantly more objects
        # (allowing some tolerance for test framework overhead)
        assert final_objects - initial_objects < 50
    
    def test_duplicate_values_handling(self):
        """Test reversal with duplicate values"""
        head = create_linked_list([1, 2, 2, 3, 2, 4])
        result = self.solution.reverseBetween(head, 2, 5)
        assert linked_list_to_list(result) == [1, 2, 3, 2, 2, 4]
    
    def test_negative_values(self):
        """Test reversal with negative values"""
        head = create_linked_list([-1, -2, 3, -4, 5])
        result = self.solution.reverseBetween(head, 2, 4)
        assert linked_list_to_list(result) == [-1, -4, 3, -2, 5]
    
    def test_zero_values(self):
        """Test reversal with zero values"""
        head = create_linked_list([0, 1, 0, 2, 0])
        result = self.solution.reverseBetween(head, 1, 5)
        assert linked_list_to_list(result) == [0, 2, 0, 1, 0]