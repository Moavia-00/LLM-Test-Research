import pytest
import sys
import time
from typing import List, Optional

# Import the functions and ListNode class
from leetcode_problems.reverse_linked_list import (
    ListNode, 
    reverse_list, 
    reverse_list_recursive, 
    reverse_list_stack
)


def create_linked_list(values: List[int]) -> Optional[ListNode]:
    """Helper function to create a linked list from a list of values."""
    if not values:
        return None
    
    head = ListNode(values[0])
    current = head
    
    for val in values[1:]:
        current.next = ListNode(val)
        current = current.next
    
    return head


def linked_list_to_list(head: Optional[ListNode]) -> List[int]:
    """Helper function to convert linked list to Python list for easier testing."""
    result = []
    current = head
    while current:
        result.append(current.val)
        current = current.next
    return result


def count_nodes(head: Optional[ListNode]) -> int:
    """Helper function to count nodes in a linked list."""
    count = 0
    current = head
    while current:
        count += 1
        current = current.next
    return count


def verify_list_integrity(head: Optional[ListNode]) -> bool:
    """Helper function to verify linked list has no cycles."""
    if not head:
        return True
    
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            return False  # Cycle detected
    return True


class TestReverseListIterative:
    """Test suite for the iterative reverse_list function."""
    
    def test_empty_list(self):
        """Test reversing an empty list."""
        result = reverse_list(None)
        assert result is None
    
    def test_single_node(self):
        """Test reversing a single-node list."""
        head = ListNode(42)
        result = reverse_list(head)
        assert result.val == 42
        assert result.next is None
    
    def test_two_nodes(self):
        """Test reversing a two-node list."""
        head = create_linked_list([1, 2])
        result = reverse_list(head)
        expected = [2, 1]
        assert linked_list_to_list(result) == expected
    
    def test_three_nodes(self):
        """Test reversing a three-node list."""
        head = create_linked_list([1, 2, 3])
        result = reverse_list(head)
        expected = [3, 2, 1]
        assert linked_list_to_list(result) == expected
    
    def test_example_case_five_nodes(self):
        """Test the example case from problem description."""
        head = create_linked_list([1, 2, 3, 4, 5])
        result = reverse_list(head)
        expected = [5, 4, 3, 2, 1]
        assert linked_list_to_list(result) == expected
    
    def test_duplicate_values(self):
        """Test reversing list with duplicate values."""
        head = create_linked_list([1, 2, 2, 3, 3])
        result = reverse_list(head)
        expected = [3, 3, 2, 2, 1]
        assert linked_list_to_list(result) == expected
    
    def test_all_same_values(self):
        """Test reversing list where all values are the same."""
        head = create_linked_list([7, 7, 7, 7])
        result = reverse_list(head)
        expected = [7, 7, 7, 7]
        assert linked_list_to_list(result) == expected
    
    def test_negative_values(self):
        """Test reversing list with negative values."""
        head = create_linked_list([-5, -3, 0, 2, 4])
        result = reverse_list(head)
        expected = [4, 2, 0, -3, -5]
        assert linked_list_to_list(result) == expected
    
    def test_boundary_values(self):
        """Test with boundary values from constraints."""
        head = create_linked_list([-5000, 0, 5000])
        result = reverse_list(head)
        expected = [5000, 0, -5000]
        assert linked_list_to_list(result) == expected
    
    def test_alternating_pattern(self):
        """Test reversing list with alternating pattern."""
        head = create_linked_list([1, 0, 1, 0, 1])
        result = reverse_list(head)
        expected = [1, 0, 1, 0, 1]
        assert linked_list_to_list(result) == expected
    
    def test_node_reuse_iterative(self):
        """Test that original nodes are reused, not copied."""
        original_values = [1, 2, 3, 4, 5]
        head = create_linked_list(original_values)
        
        # Collect original node objects
        original_nodes = []
        current = head
        while current:
            original_nodes.append(current)
            current = current.next
        
        result = reverse_list(head)
        
        # Collect result node objects
        result_nodes = []
        current = result
        while current:
            result_nodes.append(current)
            current = current.next
        
        # Verify same nodes are used
        assert len(original_nodes) == len(result_nodes)
        original_ids = {id(node) for node in original_nodes}
        result_ids = {id(node) for node in result_nodes}
        assert original_ids == result_ids
    
    def test_list_integrity_after_reversal(self):
        """Test that reversed list has proper structure."""
        head = create_linked_list([1, 2, 3, 4, 5])
        result = reverse_list(head)
        
        # Verify no cycles
        assert verify_list_integrity(result)
        
        # Verify correct length
        assert count_nodes(result) == 5
        
        # Verify last node points to None
        current = result
        while current.next:
            current = current.next
        assert current.next is None


class TestReverseListRecursive:
    """Test suite for the recursive reverse_list_recursive function."""
    
    def test_empty_list_recursive(self):
        """Test reversing an empty list recursively."""
        result = reverse_list_recursive(None)
        assert result is None
    
    def test_single_node_recursive(self):
        """Test reversing a single-node list recursively."""
        head = ListNode(42)
        result = reverse_list_recursive(head)
        assert result.val == 42
        assert result.next is None
    
    def test_two_nodes_recursive(self):
        """Test reversing a two-node list recursively."""
        head = create_linked_list([1, 2])
        result = reverse_list_recursive(head)
        expected = [2, 1]
        assert linked_list_to_list(result) == expected
    
    def test_three_nodes_recursive(self):
        """Test reversing a three-node list recursively."""
        head = create_linked_list([1, 2, 3])
        result = reverse_list_recursive(head)
        expected = [3, 2, 1]
        assert linked_list_to_list(result) == expected
    
    def test_example_case_five_nodes_recursive(self):
        """Test the example case recursively."""
        head = create_linked_list([1, 2, 3, 4, 5])
        result = reverse_list_recursive(head)
        expected = [5, 4, 3, 2, 1]
        assert linked_list_to_list(result) == expected
    
    def test_duplicate_values_recursive(self):
        """Test reversing list with duplicate values recursively."""
        head = create_linked_list([1, 2, 2, 3, 3])
        result = reverse_list_recursive(head)
        expected = [3, 3, 2, 2, 1]
        assert linked_list_to_list(result) == expected
    
    def test_negative_values_recursive(self):
        """Test reversing list with negative values recursively."""
        head = create_linked_list([-10, -5, 0, 5, 10])
        result = reverse_list_recursive(head)
        expected = [10, 5, 0, -5, -10]
        assert linked_list_to_list(result) == expected
    
    def test_medium_size_list_recursive(self):
        """Test recursive approach with medium-sized list."""
        values = list(range(1, 21))  # 1 to 20
        head = create_linked_list(values)
        result = reverse_list_recursive(head)
        expected = values[::-1]
        assert linked_list_to_list(result) == expected
    
    def test_list_integrity_recursive(self):
        """Test that recursively reversed list has proper structure."""
        head = create_linked_list([1, 2, 3, 4, 5])
        result = reverse_list_recursive(head)
        
        # Verify no cycles
        assert verify_list_integrity(result)
        
        # Verify correct length
        assert count_nodes(result) == 5
    
    def test_recursion_depth_handling(self):
        """Test recursive function with moderately deep recursion."""
        # Create a list of 100 elements to test recursion depth
        values = list(range(1, 101))
        head = create_linked_list(values)
        result = reverse_list_recursive(head)
        expected = values[::-1]
        assert linked_list_to_list(result) == expected


class TestReverseListStack:
    """Test suite for the stack-based reverse_list_stack function."""
    
    def test_empty_list_stack(self):
        """Test reversing an empty list using stack approach."""
        result = reverse_list_stack(None)
        assert result is None
    
    def test_single_node_stack(self):
        """Test reversing a single-node list using stack approach."""
        head = ListNode(42)
        result = reverse_list_stack(head)
        assert result.val == 42
        assert result.next is None
    
    def test_two_nodes_stack(self):
        """Test reversing a two-node list using stack approach."""
        head = create_linked_list([1, 2])
        result = reverse_list_stack(head)
        expected = [2, 1]
        assert linked_list_to_list(result) == expected
    
    def test_three_nodes_stack(self):
        """Test reversing a three-node list using stack approach."""
        head = create_linked_list([1, 2, 3])
        result = reverse_list_stack(head)
        expected = [3, 2, 1]
        assert linked_list_to_list(result) == expected
    
    def test_example_case_five_nodes_stack(self):
        """Test the example case using stack approach."""
        head = create_linked_list([1, 2, 3, 4, 5])
        result = reverse_list_stack(head)
        expected = [5, 4, 3, 2, 1]
        assert linked_list_to_list(result) == expected
    
    def test_duplicate_values_stack(self):
        """Test reversing list with duplicate values using stack approach."""
        head = create_linked_list([1, 2, 2, 3, 3])
        result = reverse_list_stack(head)
        expected = [3, 3, 2, 2, 1]
        assert linked_list_to_list(result) == expected
    
    def test_negative_values_stack(self):
        """Test reversing list with negative values using stack approach."""
        head = create_linked_list([-10, -5, 0, 5, 10])
        result = reverse_list_stack(head)
        expected = [10, 5, 0, -5, -10]
        assert linked_list_to_list(result) == expected
    
    def test_large_list_stack(self):
        """Test stack approach with larger list."""
        values = list(range(1, 51))  # 1 to 50
        head = create_linked_list(values)
        result = reverse_list_stack(head)
        expected = values[::-1]
        assert linked_list_to_list(result) == expected
    
    def test_list_integrity_stack(self):
        """Test that stack-reversed list has proper structure."""
        head = create_linked_list([1, 2, 3, 4, 5])
        result = reverse_list_stack(head)
        
        # Verify no cycles
        assert verify_list_integrity(result)
        
        # Verify correct length
        assert count_nodes(result) == 5
    
    def test_node_reuse_stack(self):
        """Test that stack approach reuses original nodes."""
        original_values = [1, 2, 3, 4]
        head = create_linked_list(original_values)
        
        # Collect original node objects
        original_nodes = []
        current = head
        while current:
            original_nodes.append(current)
            current = current.next
        
        result = reverse_list_stack(head)
        
        # Collect result node objects
        result_nodes = []
        current = result
        while current:
            result_nodes.append(current)
            current = current.next
        
        # Verify same nodes are used
        assert len(original_nodes) == len(result_nodes)
        original_ids = {id(node) for node in original_nodes}
        result_ids = {id(node) for node in result_nodes}
        assert original_ids == result_ids


class TestFunctionEquivalence:
    """Test that all three implementations produce equivalent results."""
    
    @pytest.mark.parametrize("test_values", [
        [],
        [1],
        [1, 2],
        [1, 2, 3],
        [1, 2, 3, 4, 5],
        [-5, -3, 0, 2, 4],
        [1, 1, 1, 1],
        [10, 9, 8, 7, 6, 5, 4, 3, 2, 1],
        [-5000, 0, 5000],
        list(range(1, 11))
    ])
    def test_all_methods_equivalent(self, test_values):
        """Test that all three methods produce identical results."""
        # Create separate linked lists for each method
        head1 = create_linked_list(test_values)
        head2 = create_linked_list(test_values)
        head3 = create_linked_list(test_values)
        
        # Apply each method
        result1 = reverse_list(head1)
        result2 = reverse_list_recursive(head2)
        result3 = reverse_list_stack(head3)
        
        # Convert to lists for comparison
        list1 = linked_list_to_list(result1)
        list2 = linked_list_to_list(result2)
        list3 = linked_list_to_list(result3)
        
        # All should be equal
        assert list1 == list2 == list3
        
        # Should be reverse of original
        expected = test_values[::-1]
        assert list1 == expected


class TestPerformanceAndStressTests:
    """Performance and stress testing for all implementations."""
    
    def test_iterative_performance_large_list(self):
        """Test iterative method performance with large list."""
        # Test with maximum constraint size
        values = list(range(5000))
        head = create_linked_list(values)
        
        start_time = time.time()
        result = reverse_list(head)
        end_time = time.time()
        
        # Should complete quickly
        assert end_time - start_time < 1.0  # Should take less than 1 second
        
        # Verify correctness
        assert linked_list_to_list(result) == values[::-1]
    
    def test_recursive_performance_moderate_list(self):
        """Test recursive method performance with moderate list size."""
        # Use smaller size for recursive to avoid stack overflow
        values = list(range(500))
        head = create_linked_list(values)
        
        start_time = time.time()
        result = reverse_list_recursive(head)
        end_time = time.time()
        
        # Should complete reasonably quickly
        assert end_time - start_time < 2.0
        
        # Verify correctness
        assert linked_list_to_list(result) == values[::-1]
    
    def test_stack_performance_large_list(self):
        """Test stack method performance with large list."""
        values = list(range(5000))
        head = create_linked_list(values)
        
        start_time = time.time()
        result = reverse_list_stack(head)
        end_time = time.time()
        
        # Should complete quickly
        assert end_time - start_time < 1.0
        
        # Verify correctness
        assert linked_list_to_list(result) == values[::-1]
    
    def test_memory_efficiency_iterative(self):
        """Test that iterative method is memory efficient."""
        # This is more of a conceptual test - iterative should use O(1) space
        values = list(range(1000))
        head = create_linked_list(values)
        
        # The function should work without issues even with large lists
        result = reverse_list(head)
        assert linked_list_to_list(result) == values[::-1]
    
    def test_boundary_constraint_values(self):
        """Test with boundary values from problem constraints."""
        # Test with extreme values
        boundary_values = [-5000, -1, 0, 1, 5000]
        
        for func in [reverse_list, reverse_list_recursive, reverse_list_stack]:
            head = create_linked_list(boundary_values)
            result = func(head)
            assert linked_list_to_list(result) == boundary_values[::-1]
    
    def test_stress_repeated_operations(self):
        """Test repeated operations on the same structure."""
        original_values = [1, 2, 3, 4, 5]
        
        # Reverse twice should give original list
        head = create_linked_list(original_values)
        reversed_once = reverse_list(head)
        reversed_twice = reverse_list(reversed_once)
        
        assert linked_list_to_list(reversed_twice) == original_values


class TestEdgeCasesAndErrorHandling:
    """Test edge cases and error scenarios."""
    
    def test_none_input_all_methods(self):
        """Test that all methods handle None input correctly."""
        assert reverse_list(None) is None
        assert reverse_list_recursive(None) is None
        assert reverse_list_stack(None) is None
    
    def test_single_node_all_methods(self):
        """Test that all methods handle single node correctly."""
        for func in [reverse_list, reverse_list_recursive, reverse_list_stack]:
            node = ListNode(42)
            result = func(node)
            assert result.val == 42
            assert result.next is None
    
    def test_list_with_zero_values(self):
        """Test handling of lists containing zero values."""
        values = [0, 0, 0]
        for func in [reverse_list, reverse_list_recursive, reverse_list_stack]:
            head = create_linked_list(values)
            result = func(head)
            assert linked_list_to_list(result) == [0, 0, 0]
    
    def test_very_large_single_values(self):
        """Test with very large individual values."""
        large_values = [999999, -999999, 0]
        for func in [reverse_list, reverse_list_recursive, reverse_list_stack]:
            head = create_linked_list(large_values)
            result = func(head)
            assert linked_list_to_list(result) == large_values[::-1]
    
    def test_alternating_min_max_values(self):
        """Test with alternating minimum and maximum values."""
        values = [-5000, 5000, -5000, 5000]
        expected = [5000, -5000, 5000, -5000]
        
        for func in [reverse_list, reverse_list_recursive, reverse_list_stack]:
            head = create_linked_list(values)
            result = func(head)
            assert linked_list_to_list(result) == expected


class TestHelperFunctions:
    """Test our helper functions to ensure they work correctly."""
    
    def test_create_linked_list_empty(self):
        """Test creating empty linked list."""
        result = create_linked_list([])
        assert result is None
    
    def test_create_linked_list_single(self):
        """Test creating single-node linked list."""
        result = create_linked_list([42])
        assert result.val == 42
        assert result.next is None
    
    def test_create_linked_list_multiple(self):
        """Test creating multi-node linked list."""
        result = create_linked_list([1, 2, 3])
        assert result.val == 1
        assert result.next.val == 2
        assert result.next.next.val == 3
        assert result.next.next.next is None
    
    def test_linked_list_to_list_empty(self):
        """Test converting empty linked list to list."""
        result = linked_list_to_list(None)
        assert result == []
    
    def test_linked_list_to_list_multiple(self):
        """Test converting multi-node linked list to list."""
        head = create_linked_list([1, 2, 3])
        result = linked_list_to_list(head)
        assert result == [1, 2, 3]
    
    def test_count_nodes_empty(self):
        """Test counting nodes in empty list."""
        assert count_nodes(None) == 0
    
    def test_count_nodes_multiple(self):
        """Test counting nodes in multi-node list."""
        head = create_linked_list([1, 2, 3, 4, 5])
        assert count_nodes(head) == 5
    
    def test_verify_list_integrity_no_cycle(self):
        """Test integrity check on normal list."""
        head = create_linked_list([1, 2, 3])
        assert verify_list_integrity(head) is True
    
    def test_verify_list_integrity_empty(self):
        """Test integrity check on empty list."""
        assert verify_list_integrity(None) is True


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v", "--tb=short"])
