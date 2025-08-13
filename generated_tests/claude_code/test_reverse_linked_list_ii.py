"""
Comprehensive pytest unit tests for Reverse Linked List II problem.

This module tests the reverseBetween method that reverses nodes of a linked list
from position m to position n (1-indexed).
"""

import pytest
import time
from leetcode_problems.reverse_linked_list_ii import ListNode, Solution


class TestListNode:
    """Test cases for ListNode helper functionality."""
    
    def test_node_creation(self):
        """Test basic node creation and properties."""
        node = ListNode(5)
        assert node.val == 5
        assert node.next is None
    
    def test_node_linking(self):
        """Test linking nodes together."""
        node1 = ListNode(1)
        node2 = ListNode(2)
        node1.next = node2
        
        assert node1.next == node2
        assert node1.next.val == 2


class TestHelperFunctions:
    """Test helper functions for list operations."""
    
    @staticmethod
    def create_linked_list(values):
        """Create a linked list from a list of values."""
        if not values:
            return None
        
        head = ListNode(values[0])
        current = head
        for val in values[1:]:
            current.next = ListNode(val)
            current = current.next
        return head
    
    @staticmethod
    def linked_list_to_list(head):
        """Convert linked list to Python list for easy comparison."""
        result = []
        current = head
        while current:
            result.append(current.val)
            current = current.next
        return result
    
    @staticmethod
    def get_list_length(head):
        """Get the length of a linked list."""
        length = 0
        current = head
        while current:
            length += 1
            current = current.next
        return length
    
    def test_create_linked_list_empty(self):
        """Test creating empty linked list."""
        head = self.create_linked_list([])
        assert head is None
    
    def test_create_linked_list_single(self):
        """Test creating single node linked list."""
        head = self.create_linked_list([1])
        assert head.val == 1
        assert head.next is None
    
    def test_create_linked_list_multiple(self):
        """Test creating multi-node linked list."""
        head = self.create_linked_list([1, 2, 3, 4, 5])
        values = self.linked_list_to_list(head)
        assert values == [1, 2, 3, 4, 5]
    
    def test_linked_list_to_list_conversion(self):
        """Test converting linked list back to Python list."""
        head = self.create_linked_list([1, 2, 3])
        result = self.linked_list_to_list(head)
        assert result == [1, 2, 3]
    
    def test_get_list_length(self):
        """Test getting length of linked list."""
        head = self.create_linked_list([1, 2, 3, 4, 5])
        assert self.get_list_length(head) == 5
        
        head = self.create_linked_list([])
        assert self.get_list_length(head) == 0


class TestReverseBetweenBasicFunctionality:
    """Test basic functionality of reverseBetween method."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
        self.helper = TestHelperFunctions()
    
    def test_reverse_middle_section(self):
        """Test reversing a middle section of the list."""
        head = self.helper.create_linked_list([1, 2, 3, 4, 5])
        result = self.solution.reverseBetween(head, 2, 4)
        expected = [1, 4, 3, 2, 5]
        actual = self.helper.linked_list_to_list(result)
        assert actual == expected
    
    def test_reverse_beginning_section(self):
        """Test reversing from the beginning."""
        head = self.helper.create_linked_list([1, 2, 3, 4, 5])
        result = self.solution.reverseBetween(head, 1, 3)
        expected = [3, 2, 1, 4, 5]
        actual = self.helper.linked_list_to_list(result)
        assert actual == expected
    
    def test_reverse_end_section(self):
        """Test reversing to the end."""
        head = self.helper.create_linked_list([1, 2, 3, 4, 5])
        result = self.solution.reverseBetween(head, 3, 5)
        expected = [1, 2, 5, 4, 3]
        actual = self.helper.linked_list_to_list(result)
        assert actual == expected
    
    def test_reverse_entire_list(self):
        """Test reversing the entire list."""
        head = self.helper.create_linked_list([1, 2, 3, 4, 5])
        result = self.solution.reverseBetween(head, 1, 5)
        expected = [5, 4, 3, 2, 1]
        actual = self.helper.linked_list_to_list(result)
        assert actual == expected
    
    def test_reverse_two_adjacent_nodes(self):
        """Test reversing two adjacent nodes."""
        head = self.helper.create_linked_list([1, 2, 3, 4, 5])
        result = self.solution.reverseBetween(head, 2, 3)
        expected = [1, 3, 2, 4, 5]
        actual = self.helper.linked_list_to_list(result)
        assert actual == expected


class TestReverseBetweenEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
        self.helper = TestHelperFunctions()
    
    def test_single_node_list(self):
        """Test with single node list."""
        head = self.helper.create_linked_list([1])
        result = self.solution.reverseBetween(head, 1, 1)
        expected = [1]
        actual = self.helper.linked_list_to_list(result)
        assert actual == expected
    
    def test_m_equals_n_middle(self):
        """Test when m equals n (no reversal needed)."""
        head = self.helper.create_linked_list([1, 2, 3, 4, 5])
        result = self.solution.reverseBetween(head, 3, 3)
        expected = [1, 2, 3, 4, 5]
        actual = self.helper.linked_list_to_list(result)
        assert actual == expected
    
    def test_m_equals_n_first_position(self):
        """Test when m equals n at first position."""
        head = self.helper.create_linked_list([1, 2, 3])
        result = self.solution.reverseBetween(head, 1, 1)
        expected = [1, 2, 3]
        actual = self.helper.linked_list_to_list(result)
        assert actual == expected
    
    def test_m_equals_n_last_position(self):
        """Test when m equals n at last position."""
        head = self.helper.create_linked_list([1, 2, 3])
        result = self.solution.reverseBetween(head, 3, 3)
        expected = [1, 2, 3]
        actual = self.helper.linked_list_to_list(result)
        assert actual == expected
    
    def test_two_node_list_reverse_both(self):
        """Test reversing both nodes in a two-node list."""
        head = self.helper.create_linked_list([1, 2])
        result = self.solution.reverseBetween(head, 1, 2)
        expected = [2, 1]
        actual = self.helper.linked_list_to_list(result)
        assert actual == expected
    
    def test_two_node_list_reverse_first(self):
        """Test reversing only first node in a two-node list."""
        head = self.helper.create_linked_list([1, 2])
        result = self.solution.reverseBetween(head, 1, 1)
        expected = [1, 2]
        actual = self.helper.linked_list_to_list(result)
        assert actual == expected
    
    def test_two_node_list_reverse_second(self):
        """Test reversing only second node in a two-node list."""
        head = self.helper.create_linked_list([1, 2])
        result = self.solution.reverseBetween(head, 2, 2)
        expected = [1, 2]
        actual = self.helper.linked_list_to_list(result)
        assert actual == expected


class TestReverseBetweenBoundaryConditions:
    """Test boundary conditions and constraint validation."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
        self.helper = TestHelperFunctions()
    
    def test_minimum_list_size_constraint(self):
        """Test with minimum list size (1 node)."""
        head = self.helper.create_linked_list([42])
        result = self.solution.reverseBetween(head, 1, 1)
        expected = [42]
        actual = self.helper.linked_list_to_list(result)
        assert actual == expected
    
    def test_maximum_difference_m_n(self):
        """Test with maximum difference between m and n."""
        values = list(range(1, 501))  # 500 nodes
        head = self.helper.create_linked_list(values)
        result = self.solution.reverseBetween(head, 1, 500)
        expected = list(range(500, 0, -1))
        actual = self.helper.linked_list_to_list(result)
        assert actual == expected
    
    def test_boundary_positions_start_and_end(self):
        """Test boundary positions at start and end."""
        head = self.helper.create_linked_list([1, 2, 3, 4, 5])
        
        # Reverse from start
        result = self.solution.reverseBetween(head, 1, 2)
        expected = [2, 1, 3, 4, 5]
        actual = self.helper.linked_list_to_list(result)
        assert actual == expected
        
        # Reverse to end  
        head = self.helper.create_linked_list([1, 2, 3, 4, 5])
        result = self.solution.reverseBetween(head, 4, 5)
        expected = [1, 2, 3, 5, 4]
        actual = self.helper.linked_list_to_list(result)
        assert actual == expected
    
    def test_constraint_boundary_values(self):
        """Test with constraint boundary values."""
        # Test with list of length exactly matching n
        head = self.helper.create_linked_list([1, 2, 3])
        result = self.solution.reverseBetween(head, 2, 3)
        expected = [1, 3, 2]
        actual = self.helper.linked_list_to_list(result)
        assert actual == expected


class TestReverseBetweenErrorHandling:
    """Test error handling and validation."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
        self.helper = TestHelperFunctions()
    
    def test_none_head_input(self):
        """Test behavior with None head input."""
        # The implementation doesn't explicitly handle None, 
        # but we should test the behavior
        try:
            result = self.solution.reverseBetween(None, 1, 1)
            # If it doesn't crash, check what it returns
            assert result is None or isinstance(result, ListNode)
        except AttributeError:
            # Expected behavior if None.next is accessed
            pass
    
    def test_invalid_position_relationships(self):
        """Test with invalid m > n relationships."""
        head = self.helper.create_linked_list([1, 2, 3, 4, 5])
        
        # This tests implementation behavior - might not be explicitly handled
        try:
            result = self.solution.reverseBetween(head, 4, 2)
            # If it doesn't crash, verify the behavior
            actual = self.helper.linked_list_to_list(result)
            assert isinstance(actual, list)
        except:
            # Expected if implementation doesn't handle this case
            pass
    
    def test_position_out_of_bounds(self):
        """Test with positions beyond list length."""
        head = self.helper.create_linked_list([1, 2, 3])
        
        # Test behavior with n > list length
        try:
            result = self.solution.reverseBetween(head, 1, 5)
            # Implementation might crash or have undefined behavior
            if result:
                actual = self.helper.linked_list_to_list(result)
                assert isinstance(actual, list)
        except:
            # Expected if implementation doesn't handle this case
            pass
    
    def test_zero_or_negative_positions(self):
        """Test with zero or negative position values."""
        head = self.helper.create_linked_list([1, 2, 3])
        
        # Test m = 0
        try:
            result = self.solution.reverseBetween(head, 0, 2)
            if result:
                actual = self.helper.linked_list_to_list(result)
                assert isinstance(actual, list)
        except:
            pass
        
        # Test negative positions
        try:
            result = self.solution.reverseBetween(head, -1, 2)
            if result:
                actual = self.helper.linked_list_to_list(result)
                assert isinstance(actual, list)
        except:
            pass


class TestReverseBetweenDataIntegrity:
    """Test data integrity and node connections."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
        self.helper = TestHelperFunctions()
    
    def test_node_values_preserved(self):
        """Test that all node values are preserved after reversal."""
        original_values = [1, 2, 3, 4, 5, 6, 7]
        head = self.helper.create_linked_list(original_values)
        result = self.solution.reverseBetween(head, 2, 5)
        
        result_values = self.helper.linked_list_to_list(result)
        
        # Check that all original values are present
        assert sorted(result_values) == sorted(original_values)
        
        # Check specific expected order
        expected = [1, 5, 4, 3, 2, 6, 7]
        assert result_values == expected
    
    def test_list_length_preserved(self):
        """Test that list length is preserved after reversal."""
        original_values = [1, 2, 3, 4, 5]
        head = self.helper.create_linked_list(original_values)
        original_length = self.helper.get_list_length(head)
        
        result = self.solution.reverseBetween(head, 2, 4)
        result_length = self.helper.get_list_length(result)
        
        assert result_length == original_length
    
    def test_node_connections_integrity(self):
        """Test that node connections are properly maintained."""
        head = self.helper.create_linked_list([1, 2, 3, 4, 5])
        result = self.solution.reverseBetween(head, 2, 4)
        
        # Traverse the list to ensure no broken links
        current = result
        count = 0
        while current and count < 10:  # Safety check to prevent infinite loops
            current = current.next
            count += 1
        
        # Should have traversed exactly 5 nodes
        assert count == 5
    
    def test_no_circular_references(self):
        """Test that reversal doesn't create circular references."""
        head = self.helper.create_linked_list([1, 2, 3, 4, 5])
        result = self.solution.reverseBetween(head, 1, 5)
        
        # Check for cycles by using Floyd's cycle detection
        slow = fast = result
        has_cycle = False
        
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow == fast:
                has_cycle = True
                break
        
        assert not has_cycle


class TestReverseBetweenPerformanceAndScalability:
    """Test performance characteristics and scalability."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
        self.helper = TestHelperFunctions()
    
    def test_large_list_performance(self):
        """Test performance with large lists."""
        # Create a large list
        large_size = 10000
        values = list(range(1, large_size + 1))
        head = self.helper.create_linked_list(values)
        
        start_time = time.time()
        result = self.solution.reverseBetween(head, 1000, 9000)
        end_time = time.time()
        
        # Should complete in reasonable time (less than 1 second for 10k nodes)
        execution_time = end_time - start_time
        assert execution_time < 1.0
        
        # Verify correctness
        result_values = self.helper.linked_list_to_list(result)
        assert len(result_values) == large_size
    
    def test_maximum_reversal_range(self):
        """Test maximum possible reversal range."""
        size = 1000
        values = list(range(1, size + 1))
        head = self.helper.create_linked_list(values)
        
        result = self.solution.reverseBetween(head, 1, size)
        result_values = self.helper.linked_list_to_list(result)
        
        expected = list(range(size, 0, -1))
        assert result_values == expected
    
    def test_minimal_reversal_operations(self):
        """Test that minimal reversals are handled efficiently."""
        head = self.helper.create_linked_list([1, 2, 3, 4, 5])
        
        # Single node reversal should be very fast
        start_time = time.time()
        result = self.solution.reverseBetween(head, 3, 3)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert execution_time < 0.001  # Should be nearly instantaneous
        
        expected = [1, 2, 3, 4, 5]
        actual = self.helper.linked_list_to_list(result)
        assert actual == expected
    
    def test_stress_test_multiple_operations(self):
        """Stress test with multiple reversal operations."""
        base_values = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
        
        for i in range(100):
            head = self.helper.create_linked_list(base_values)
            m = (i % 5) + 1
            n = m + (i % 5) + 1
            if n > 10:
                n = 10
            
            result = self.solution.reverseBetween(head, m, n)
            result_values = self.helper.linked_list_to_list(result)
            
            # Verify list integrity
            assert len(result_values) == len(base_values)
            assert sorted(result_values) == sorted(base_values)


class TestReverseBetweenRegressionCases:
    """Test specific regression cases and patterns."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
        self.helper = TestHelperFunctions()
    
    def test_alternating_pattern_reversal(self):
        """Test reversing alternating patterns."""
        head = self.helper.create_linked_list([1, 3, 5, 7, 9, 2, 4, 6, 8])
        result = self.solution.reverseBetween(head, 2, 5)
        expected = [1, 9, 7, 5, 3, 2, 4, 6, 8]
        actual = self.helper.linked_list_to_list(result)
        assert actual == expected
    
    def test_duplicate_values_handling(self):
        """Test handling of duplicate values in reversal."""
        head = self.helper.create_linked_list([1, 2, 2, 3, 3, 3, 4])
        result = self.solution.reverseBetween(head, 2, 6)
        expected = [1, 3, 3, 3, 2, 2, 4]
        actual = self.helper.linked_list_to_list(result)
        assert actual == expected
    
    def test_negative_values_handling(self):
        """Test handling of negative values."""
        head = self.helper.create_linked_list([-1, -2, 0, 1, 2])
        result = self.solution.reverseBetween(head, 1, 4)
        expected = [1, 0, -2, -1, 2]
        actual = self.helper.linked_list_to_list(result)
        assert actual == expected
    
    def test_large_value_handling(self):
        """Test handling of large values."""
        large_values = [1000000, 999999, 1000001, 500000]
        head = self.helper.create_linked_list(large_values)
        result = self.solution.reverseBetween(head, 2, 4)
        expected = [1000000, 500000, 1000001, 999999]
        actual = self.helper.linked_list_to_list(result)
        assert actual == expected
    
    def test_sequential_reversals(self):
        """Test multiple sequential reversals on same list."""
        head = self.helper.create_linked_list([1, 2, 3, 4, 5, 6])
        
        # First reversal
        result1 = self.solution.reverseBetween(head, 2, 4)
        expected1 = [1, 4, 3, 2, 5, 6]
        actual1 = self.helper.linked_list_to_list(result1)
        assert actual1 == expected1
        
        # Second reversal on the result (need to recreate list structure)
        head2 = self.helper.create_linked_list(actual1)
        result2 = self.solution.reverseBetween(head2, 1, 3)
        # Corrected expectation: reversing [1,4,3] from actual1 gives [3,4,1]
        expected2 = [3, 4, 1, 2, 5, 6]
        actual2 = self.helper.linked_list_to_list(result2)
        assert actual2 == expected2


if __name__ == "__main__":
    pytest.main([__file__, "-v"])