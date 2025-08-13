"""
Comprehensive pytest unit tests for Reverse Linked List problem.

This module tests three different implementations of linked list reversal:
1. reverse_list - Iterative approach
2. reverse_list_recursive - Recursive approach 
3. reverse_list_stack - Stack-based approach
"""

import pytest
import time
import sys
from typing import List, Optional
from leetcode_problems.reverse_linked_list import ListNode, reverse_list, reverse_list_recursive, reverse_list_stack


class TestListNode:
    """Test cases for ListNode helper functionality."""
    
    def test_node_creation_default(self):
        """Test basic node creation with default values."""
        node = ListNode()
        assert node.val == 0
        assert node.next is None
    
    def test_node_creation_with_value(self):
        """Test node creation with specific value."""
        node = ListNode(42)
        assert node.val == 42
        assert node.next is None
    
    def test_node_creation_with_value_and_next(self):
        """Test node creation with value and next pointer."""
        next_node = ListNode(2)
        node = ListNode(1, next_node)
        assert node.val == 1
        assert node.next == next_node
        assert node.next.val == 2
    
    def test_node_linking(self):
        """Test linking nodes together."""
        node1 = ListNode(1)
        node2 = ListNode(2)
        node1.next = node2
        
        assert node1.next == node2
        assert node1.next.val == 2
        assert node2.next is None


class TestHelperFunctions:
    """Test helper functions for list operations."""
    
    @staticmethod
    def create_linked_list(values: List[int]) -> Optional[ListNode]:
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
    def linked_list_to_list(head: Optional[ListNode]) -> List[int]:
        """Convert linked list to Python list for easy comparison."""
        result = []
        current = head
        while current:
            result.append(current.val)
            current = current.next
        return result
    
    @staticmethod
    def get_list_length(head: Optional[ListNode]) -> int:
        """Get the length of a linked list."""
        length = 0
        current = head
        while current:
            length += 1
            current = current.next
        return length
    
    @staticmethod
    def are_lists_equal(head1: Optional[ListNode], head2: Optional[ListNode]) -> bool:
        """Check if two linked lists are equal."""
        while head1 and head2:
            if head1.val != head2.val:
                return False
            head1 = head1.next
            head2 = head2.next
        return head1 is None and head2 is None
    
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
    
    def test_are_lists_equal(self):
        """Test list equality comparison."""
        head1 = self.create_linked_list([1, 2, 3])
        head2 = self.create_linked_list([1, 2, 3])
        head3 = self.create_linked_list([1, 2, 4])
        
        assert self.are_lists_equal(head1, head2)
        assert not self.are_lists_equal(head1, head3)
        assert self.are_lists_equal(None, None)


class TestReverseListIterative:
    """Test cases for iterative reverse_list function."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.helper = TestHelperFunctions()
    
    def test_reverse_empty_list(self):
        """Test reversing empty list."""
        result = reverse_list(None)
        assert result is None
    
    def test_reverse_single_node(self):
        """Test reversing single node list."""
        head = self.helper.create_linked_list([1])
        result = reverse_list(head)
        expected = [1]
        actual = self.helper.linked_list_to_list(result)
        assert actual == expected
    
    def test_reverse_two_nodes(self):
        """Test reversing two node list."""
        head = self.helper.create_linked_list([1, 2])
        result = reverse_list(head)
        expected = [2, 1]
        actual = self.helper.linked_list_to_list(result)
        assert actual == expected
    
    def test_reverse_multiple_nodes(self):
        """Test reversing multiple node list."""
        head = self.helper.create_linked_list([1, 2, 3, 4, 5])
        result = reverse_list(head)
        expected = [5, 4, 3, 2, 1]
        actual = self.helper.linked_list_to_list(result)
        assert actual == expected
    
    def test_reverse_with_duplicates(self):
        """Test reversing list with duplicate values."""
        head = self.helper.create_linked_list([1, 2, 2, 3, 3, 3])
        result = reverse_list(head)
        expected = [3, 3, 3, 2, 2, 1]
        actual = self.helper.linked_list_to_list(result)
        assert actual == expected
    
    def test_reverse_with_negative_values(self):
        """Test reversing list with negative values."""
        head = self.helper.create_linked_list([-1, -2, 0, 1, 2])
        result = reverse_list(head)
        expected = [2, 1, 0, -2, -1]
        actual = self.helper.linked_list_to_list(result)
        assert actual == expected
    
    def test_reverse_preserves_original_values(self):
        """Test that all original values are preserved."""
        original_values = [1, 2, 3, 4, 5]
        head = self.helper.create_linked_list(original_values)
        result = reverse_list(head)
        result_values = self.helper.linked_list_to_list(result)
        
        # Check that all original values are present
        assert sorted(result_values) == sorted(original_values)
    
    def test_reverse_list_length_preserved(self):
        """Test that list length is preserved after reversal."""
        original_values = [1, 2, 3, 4, 5]
        head = self.helper.create_linked_list(original_values)
        original_length = self.helper.get_list_length(head)
        
        result = reverse_list(head)
        result_length = self.helper.get_list_length(result)
        
        assert result_length == original_length


class TestReverseListRecursive:
    """Test cases for recursive reverse_list_recursive function."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.helper = TestHelperFunctions()
    
    def test_reverse_empty_list_recursive(self):
        """Test recursively reversing empty list."""
        result = reverse_list_recursive(None)
        assert result is None
    
    def test_reverse_single_node_recursive(self):
        """Test recursively reversing single node list."""
        head = self.helper.create_linked_list([1])
        result = reverse_list_recursive(head)
        expected = [1]
        actual = self.helper.linked_list_to_list(result)
        assert actual == expected
    
    def test_reverse_two_nodes_recursive(self):
        """Test recursively reversing two node list."""
        head = self.helper.create_linked_list([1, 2])
        result = reverse_list_recursive(head)
        expected = [2, 1]
        actual = self.helper.linked_list_to_list(result)
        assert actual == expected
    
    def test_reverse_multiple_nodes_recursive(self):
        """Test recursively reversing multiple node list."""
        head = self.helper.create_linked_list([1, 2, 3, 4, 5])
        result = reverse_list_recursive(head)
        expected = [5, 4, 3, 2, 1]
        actual = self.helper.linked_list_to_list(result)
        assert actual == expected
    
    def test_reverse_with_duplicates_recursive(self):
        """Test recursively reversing list with duplicate values."""
        head = self.helper.create_linked_list([1, 2, 2, 3, 3, 3])
        result = reverse_list_recursive(head)
        expected = [3, 3, 3, 2, 2, 1]
        actual = self.helper.linked_list_to_list(result)
        assert actual == expected
    
    def test_reverse_with_negative_values_recursive(self):
        """Test recursively reversing list with negative values."""
        head = self.helper.create_linked_list([-1, -2, 0, 1, 2])
        result = reverse_list_recursive(head)
        expected = [2, 1, 0, -2, -1]
        actual = self.helper.linked_list_to_list(result)
        assert actual == expected
    
    def test_reverse_preserves_original_values_recursive(self):
        """Test that all original values are preserved in recursive approach."""
        original_values = [1, 2, 3, 4, 5]
        head = self.helper.create_linked_list(original_values)
        result = reverse_list_recursive(head)
        result_values = self.helper.linked_list_to_list(result)
        
        # Check that all original values are present
        assert sorted(result_values) == sorted(original_values)
    
    def test_recursive_stack_depth_reasonable(self):
        """Test that recursive approach doesn't cause stack overflow for reasonable inputs."""
        # Test with moderately large list (but not too large to avoid actual stack overflow)
        head = self.helper.create_linked_list(list(range(1, 101)))  # 100 nodes
        result = reverse_list_recursive(head)
        expected = list(range(100, 0, -1))
        actual = self.helper.linked_list_to_list(result)
        assert actual == expected


class TestReverseListStack:
    """Test cases for stack-based reverse_list_stack function."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.helper = TestHelperFunctions()
    
    def test_reverse_empty_list_stack(self):
        """Test stack-based reversing of empty list."""
        result = reverse_list_stack(None)
        assert result is None
    
    def test_reverse_single_node_stack(self):
        """Test stack-based reversing of single node list."""
        head = self.helper.create_linked_list([1])
        result = reverse_list_stack(head)
        expected = [1]
        actual = self.helper.linked_list_to_list(result)
        assert actual == expected
    
    def test_reverse_two_nodes_stack(self):
        """Test stack-based reversing of two node list."""
        head = self.helper.create_linked_list([1, 2])
        result = reverse_list_stack(head)
        expected = [2, 1]
        actual = self.helper.linked_list_to_list(result)
        assert actual == expected
    
    def test_reverse_multiple_nodes_stack(self):
        """Test stack-based reversing of multiple node list."""
        head = self.helper.create_linked_list([1, 2, 3, 4, 5])
        result = reverse_list_stack(head)
        expected = [5, 4, 3, 2, 1]
        actual = self.helper.linked_list_to_list(result)
        assert actual == expected
    
    def test_reverse_with_duplicates_stack(self):
        """Test stack-based reversing of list with duplicate values."""
        head = self.helper.create_linked_list([1, 2, 2, 3, 3, 3])
        result = reverse_list_stack(head)
        expected = [3, 3, 3, 2, 2, 1]
        actual = self.helper.linked_list_to_list(result)
        assert actual == expected
    
    def test_reverse_with_negative_values_stack(self):
        """Test stack-based reversing of list with negative values."""
        head = self.helper.create_linked_list([-1, -2, 0, 1, 2])
        result = reverse_list_stack(head)
        expected = [2, 1, 0, -2, -1]
        actual = self.helper.linked_list_to_list(result)
        assert actual == expected
    
    def test_reverse_preserves_original_values_stack(self):
        """Test that all original values are preserved in stack approach."""
        original_values = [1, 2, 3, 4, 5]
        head = self.helper.create_linked_list(original_values)
        result = reverse_list_stack(head)
        result_values = self.helper.linked_list_to_list(result)
        
        # Check that all original values are present
        assert sorted(result_values) == sorted(original_values)


class TestBoundaryConditions:
    """Test boundary conditions and constraint validation."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.helper = TestHelperFunctions()
    
    def test_constraint_minimum_value(self):
        """Test with minimum constraint value (-5000)."""
        head = self.helper.create_linked_list([-5000])
        
        result_iter = reverse_list(head)
        result_rec = reverse_list_recursive(self.helper.create_linked_list([-5000]))
        result_stack = reverse_list_stack(self.helper.create_linked_list([-5000]))
        
        expected = [-5000]
        assert self.helper.linked_list_to_list(result_iter) == expected
        assert self.helper.linked_list_to_list(result_rec) == expected
        assert self.helper.linked_list_to_list(result_stack) == expected
    
    def test_constraint_maximum_value(self):
        """Test with maximum constraint value (5000)."""
        head = self.helper.create_linked_list([5000])
        
        result_iter = reverse_list(head)
        result_rec = reverse_list_recursive(self.helper.create_linked_list([5000]))
        result_stack = reverse_list_stack(self.helper.create_linked_list([5000]))
        
        expected = [5000]
        assert self.helper.linked_list_to_list(result_iter) == expected
        assert self.helper.linked_list_to_list(result_rec) == expected
        assert self.helper.linked_list_to_list(result_stack) == expected
    
    def test_constraint_maximum_list_size(self):
        """Test with maximum constraint list size (5000 nodes)."""
        values = list(range(1, 5001))  # 5000 nodes
        head = self.helper.create_linked_list(values)
        
        # Test iterative approach (most efficient)
        result = reverse_list(head)
        expected = list(range(5000, 0, -1))
        actual = self.helper.linked_list_to_list(result)
        assert actual == expected
        assert len(actual) == 5000
    
    def test_constraint_range_values(self):
        """Test with values across the entire constraint range."""
        values = [-5000, -1, 0, 1, 5000]
        head = self.helper.create_linked_list(values)
        
        result_iter = reverse_list(head)
        result_rec = reverse_list_recursive(self.helper.create_linked_list(values))
        result_stack = reverse_list_stack(self.helper.create_linked_list(values))
        
        expected = [5000, 1, 0, -1, -5000]
        assert self.helper.linked_list_to_list(result_iter) == expected
        assert self.helper.linked_list_to_list(result_rec) == expected
        assert self.helper.linked_list_to_list(result_stack) == expected


class TestErrorHandlingAndValidation:
    """Test error handling and edge case validation."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.helper = TestHelperFunctions()
    
    def test_none_input_handling(self):
        """Test handling of None input across all implementations."""
        assert reverse_list(None) is None
        assert reverse_list_recursive(None) is None
        assert reverse_list_stack(None) is None
    
    def test_memory_safety_no_cycles(self):
        """Test that reversal doesn't create cycles."""
        head = self.helper.create_linked_list([1, 2, 3, 4, 5])
        result = reverse_list(head)
        
        # Use Floyd's cycle detection algorithm
        slow = fast = result
        has_cycle = False
        
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow == fast:
                has_cycle = True
                break
        
        assert not has_cycle
    
    def test_proper_termination(self):
        """Test that reversed lists are properly terminated."""
        head = self.helper.create_linked_list([1, 2, 3])
        
        result_iter = reverse_list(head)
        result_rec = reverse_list_recursive(self.helper.create_linked_list([1, 2, 3]))
        result_stack = reverse_list_stack(self.helper.create_linked_list([1, 2, 3]))
        
        # Find the last node in each result
        def find_last_node(head):
            if not head:
                return None
            while head.next:
                head = head.next
            return head
        
        last_iter = find_last_node(result_iter)
        last_rec = find_last_node(result_rec)
        last_stack = find_last_node(result_stack)
        
        assert last_iter.next is None
        assert last_rec.next is None
        assert last_stack.next is None
    
    def test_original_list_modification(self):
        """Test behavior regarding original list modification."""
        # Note: All implementations modify the original list structure
        # This test documents the expected behavior
        original_values = [1, 2, 3]
        head = self.helper.create_linked_list(original_values)
        original_head_value = head.val
        
        result = reverse_list(head)
        
        # The original head node should now be the tail
        # and its value should be preserved
        def find_last_node(head):
            if not head:
                return None
            while head.next:
                head = head.next
            return head
        
        last_node = find_last_node(result)
        assert last_node.val == original_head_value


class TestDataIntegrityAndConnections:
    """Test data integrity and node connections."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.helper = TestHelperFunctions()
    
    def test_node_connections_integrity(self):
        """Test that node connections are properly maintained."""
        head = self.helper.create_linked_list([1, 2, 3, 4, 5])
        result = reverse_list(head)
        
        # Traverse the list to ensure no broken links
        current = result
        count = 0
        while current and count < 10:  # Safety check to prevent infinite loops
            current = current.next
            count += 1
        
        # Should have traversed exactly 5 nodes
        assert count == 5
    
    def test_value_integrity_across_implementations(self):
        """Test that all implementations produce identical results."""
        test_cases = [
            [],
            [1],
            [1, 2],
            [1, 2, 3, 4, 5],
            [-1, 0, 1],
            [1, 1, 1],
            [-5000, 5000]
        ]
        
        for values in test_cases:
            head_iter = self.helper.create_linked_list(values)
            head_rec = self.helper.create_linked_list(values)
            head_stack = self.helper.create_linked_list(values)
            
            result_iter = reverse_list(head_iter)
            result_rec = reverse_list_recursive(head_rec)
            result_stack = reverse_list_stack(head_stack)
            
            list_iter = self.helper.linked_list_to_list(result_iter)
            list_rec = self.helper.linked_list_to_list(result_rec)
            list_stack = self.helper.linked_list_to_list(result_stack)
            
            assert list_iter == list_rec == list_stack


class TestPerformanceAndScalability:
    """Test performance characteristics and scalability."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.helper = TestHelperFunctions()
    
    def test_iterative_performance_large_list(self):
        """Test iterative approach performance with large list."""
        large_size = 10000
        values = list(range(1, large_size + 1))
        head = self.helper.create_linked_list(values)
        
        start_time = time.time()
        result = reverse_list(head)
        end_time = time.time()
        
        # Should complete in reasonable time (less than 1 second for 10k nodes)
        execution_time = end_time - start_time
        assert execution_time < 1.0
        
        # Verify correctness
        result_values = self.helper.linked_list_to_list(result)
        expected = list(range(large_size, 0, -1))
        assert result_values == expected
    
    def test_stack_approach_memory_usage(self):
        """Test stack approach with moderately sized list."""
        size = 1000
        values = list(range(1, size + 1))
        head = self.helper.create_linked_list(values)
        
        result = reverse_list_stack(head)
        result_values = self.helper.linked_list_to_list(result)
        
        expected = list(range(size, 0, -1))
        assert result_values == expected
        assert len(result_values) == size
    
    def test_recursive_approach_reasonable_depth(self):
        """Test recursive approach with reasonable stack depth."""
        # Use smaller size to avoid stack overflow in testing
        size = 100
        values = list(range(1, size + 1))
        head = self.helper.create_linked_list(values)
        
        result = reverse_list_recursive(head)
        result_values = self.helper.linked_list_to_list(result)
        
        expected = list(range(size, 0, -1))
        assert result_values == expected
    
    def test_performance_comparison_small_lists(self):
        """Compare performance of all three approaches on small lists."""
        values = list(range(1, 101))  # 100 nodes
        
        # Test iterative
        head_iter = self.helper.create_linked_list(values)
        start_time = time.time()
        result_iter = reverse_list(head_iter)
        iter_time = time.time() - start_time
        
        # Test recursive
        head_rec = self.helper.create_linked_list(values)
        start_time = time.time()
        result_rec = reverse_list_recursive(head_rec)
        rec_time = time.time() - start_time
        
        # Test stack-based
        head_stack = self.helper.create_linked_list(values)
        start_time = time.time()
        result_stack = reverse_list_stack(head_stack)
        stack_time = time.time() - start_time
        
        # All should complete quickly
        assert iter_time < 0.1
        assert rec_time < 0.1
        assert stack_time < 0.1
        
        # Verify all produce same result
        expected = list(range(100, 0, -1))
        assert self.helper.linked_list_to_list(result_iter) == expected
        assert self.helper.linked_list_to_list(result_rec) == expected
        assert self.helper.linked_list_to_list(result_stack) == expected


class TestRegressionAndSpecialPatterns:
    """Test specific regression cases and special patterns."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.helper = TestHelperFunctions()
    
    def test_alternating_pattern(self):
        """Test reversing alternating pattern."""
        head = self.helper.create_linked_list([1, -1, 2, -2, 3, -3])
        result = reverse_list(head)
        expected = [-3, 3, -2, 2, -1, 1]
        actual = self.helper.linked_list_to_list(result)
        assert actual == expected
    
    def test_ascending_sequence(self):
        """Test reversing ascending sequence."""
        head = self.helper.create_linked_list([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
        result = reverse_list(head)
        expected = [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
        actual = self.helper.linked_list_to_list(result)
        assert actual == expected
    
    def test_descending_sequence(self):
        """Test reversing descending sequence."""
        head = self.helper.create_linked_list([10, 9, 8, 7, 6, 5, 4, 3, 2, 1])
        result = reverse_list(head)
        expected = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
        actual = self.helper.linked_list_to_list(result)
        assert actual == expected
    
    def test_all_same_values(self):
        """Test reversing list with all same values."""
        head = self.helper.create_linked_list([7, 7, 7, 7, 7])
        result = reverse_list(head)
        expected = [7, 7, 7, 7, 7]
        actual = self.helper.linked_list_to_list(result)
        assert actual == expected
    
    def test_mixed_positive_negative_zero(self):
        """Test reversing list with mixed positive, negative, and zero values."""
        head = self.helper.create_linked_list([-3, -1, 0, 1, 3])
        result = reverse_list(head)
        expected = [3, 1, 0, -1, -3]
        actual = self.helper.linked_list_to_list(result)
        assert actual == expected
    
    def test_double_reversal_returns_original(self):
        """Test that reversing twice returns original order."""
        original_values = [1, 2, 3, 4, 5]
        head = self.helper.create_linked_list(original_values)
        
        # First reversal
        reversed_once = reverse_list(head)
        # Second reversal - need to create new list since original is modified
        reversed_values = self.helper.linked_list_to_list(reversed_once)
        head_reversed = self.helper.create_linked_list(reversed_values)
        reversed_twice = reverse_list(head_reversed)
        
        final_values = self.helper.linked_list_to_list(reversed_twice)
        assert final_values == original_values


if __name__ == "__main__":
    pytest.main([__file__, "-v"])