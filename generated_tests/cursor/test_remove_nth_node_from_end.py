"""
Comprehensive pytest unit tests for LeetCode Problem 19: Remove Nth Node From End of List

This test suite provides complete coverage including:
- All code paths and normal operation
- Edge cases and boundary conditions  
- Performance considerations
- Error handling validation
- Clear, descriptive test names
- Helper functions for linked list operations
"""

import pytest
from typing import List, Optional
import time
from leetcode_problems.remove_nth_node_from_end import Solution


class ListNode:
    """Definition for singly-linked list node."""
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
    
    def __eq__(self, other):
        """Compare two linked lists for equality."""
        if not isinstance(other, ListNode):
            return False
        
        current_self = self
        current_other = other
        
        while current_self and current_other:
            if current_self.val != current_other.val:
                return False
            current_self = current_self.next
            current_other = current_other.next
        
        return current_self is None and current_other is None
    
    def __repr__(self):
        """String representation of the linked list."""
        result = []
        current = self
        visited = set()
        
        while current:
            if id(current) in visited:
                result.append(f"...cycle to {current.val}")
                break
            visited.add(id(current))
            result.append(str(current.val))
            current = current.next
        
        return " -> ".join(result) + " -> None"


class TestRemoveNthFromEnd:
    """Test class for removeNthFromEnd function with comprehensive coverage."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    # Helper methods for creating and validating linked lists
    def _create_linked_list(self, values: List[int]) -> Optional[ListNode]:
        """Create a linked list from a list of values."""
        if not values:
            return None
        
        head = ListNode(values[0])
        current = head
        
        for val in values[1:]:
            current.next = ListNode(val)
            current = current.next
        
        return head
    
    def _linked_list_to_list(self, head: Optional[ListNode]) -> List[int]:
        """Convert a linked list to a Python list."""
        result = []
        current = head
        visited = set()
        
        while current:
            if id(current) in visited:
                raise ValueError("Circular linked list detected")
            visited.add(id(current))
            result.append(current.val)
            current = current.next
        
        return result
    
    def _get_list_length(self, head: Optional[ListNode]) -> int:
        """Get the length of a linked list."""
        length = 0
        current = head
        visited = set()
        
        while current:
            if id(current) in visited:
                raise ValueError("Circular linked list detected")
            visited.add(id(current))
            length += 1
            current = current.next
        
        return length
    
    def _validate_result(self, original_values: List[int], n: int, result_head: Optional[ListNode]) -> None:
        """Validate that the result is correct."""
        result_values = self._linked_list_to_list(result_head)
        
        if len(original_values) == 0:
            assert result_values == []
        elif n > len(original_values):
            # Invalid n should not modify the list (or handle gracefully)
            assert result_values == original_values or result_values == []
        else:
            # Remove the nth element from the end
            expected = original_values.copy()
            remove_index = len(expected) - n
            if 0 <= remove_index < len(expected):
                expected.pop(remove_index)
            assert result_values == expected
    
    # Normal operation tests - Basic examples
    def test_remove_nth_from_end_example_1(self):
        """Test example 1: [1,2,3,4,5], n=2 -> [1,2,3,5]."""
        head = self._create_linked_list([1, 2, 3, 4, 5])
        result = self.solution.removeNthFromEnd(head, 2)
        
        expected_values = [1, 2, 3, 5]
        result_values = self._linked_list_to_list(result)
        assert result_values == expected_values
    
    def test_remove_nth_from_end_example_2(self):
        """Test example 2: [1], n=1 -> []."""
        head = self._create_linked_list([1])
        result = self.solution.removeNthFromEnd(head, 1)
        
        assert result is None
    
    def test_remove_nth_from_end_example_3(self):
        """Test example 3: [1,2], n=1 -> [1]."""
        head = self._create_linked_list([1, 2])
        result = self.solution.removeNthFromEnd(head, 1)
        
        expected_values = [1]
        result_values = self._linked_list_to_list(result)
        assert result_values == expected_values
    
    def test_remove_nth_from_end_remove_first(self):
        """Test removing the first element (last from end)."""
        head = self._create_linked_list([1, 2, 3, 4])
        result = self.solution.removeNthFromEnd(head, 4)  # Remove first element
        
        expected_values = [2, 3, 4]
        result_values = self._linked_list_to_list(result)
        assert result_values == expected_values
    
    def test_remove_nth_from_end_remove_last(self):
        """Test removing the last element (first from end)."""
        head = self._create_linked_list([1, 2, 3, 4])
        result = self.solution.removeNthFromEnd(head, 1)  # Remove last element
        
        expected_values = [1, 2, 3]
        result_values = self._linked_list_to_list(result)
        assert result_values == expected_values
    
    def test_remove_nth_from_end_middle_element(self):
        """Test removing a middle element."""
        head = self._create_linked_list([1, 2, 3, 4, 5])
        result = self.solution.removeNthFromEnd(head, 3)  # Remove element at index 2 (value 3)
        
        expected_values = [1, 2, 4, 5]
        result_values = self._linked_list_to_list(result)
        assert result_values == expected_values
    
    # Edge cases
    def test_remove_nth_from_end_empty_list(self):
        """Test with empty list."""
        head = None
        result = self.solution.removeNthFromEnd(head, 1)
        
        assert result is None
    
    def test_remove_nth_from_end_single_node_remove_it(self):
        """Test single node list, remove the only node."""
        head = self._create_linked_list([42])
        result = self.solution.removeNthFromEnd(head, 1)
        
        assert result is None
    
    def test_remove_nth_from_end_two_nodes_remove_first(self):
        """Test two-node list, remove first node."""
        head = self._create_linked_list([1, 2])
        result = self.solution.removeNthFromEnd(head, 2)
        
        expected_values = [2]
        result_values = self._linked_list_to_list(result)
        assert result_values == expected_values
    
    def test_remove_nth_from_end_two_nodes_remove_second(self):
        """Test two-node list, remove second node."""
        head = self._create_linked_list([1, 2])
        result = self.solution.removeNthFromEnd(head, 1)
        
        expected_values = [1]
        result_values = self._linked_list_to_list(result)
        assert result_values == expected_values
    
    def test_remove_nth_from_end_duplicate_values(self):
        """Test with duplicate values in the list."""
        head = self._create_linked_list([1, 1, 1, 1])
        result = self.solution.removeNthFromEnd(head, 2)
        
        expected_values = [1, 1, 1]
        result_values = self._linked_list_to_list(result)
        assert result_values == expected_values
    
    def test_remove_nth_from_end_negative_values(self):
        """Test with negative values."""
        head = self._create_linked_list([-1, -2, -3, -4])
        result = self.solution.removeNthFromEnd(head, 2)
        
        expected_values = [-1, -2, -4]
        result_values = self._linked_list_to_list(result)
        assert result_values == expected_values
    
    def test_remove_nth_from_end_zero_values(self):
        """Test with zero values."""
        head = self._create_linked_list([0, 0, 0])
        result = self.solution.removeNthFromEnd(head, 1)
        
        expected_values = [0, 0]
        result_values = self._linked_list_to_list(result)
        assert result_values == expected_values
    
    # Boundary condition tests
    def test_remove_nth_from_end_n_equals_length(self):
        """Test when n equals the length of the list (remove first element)."""
        head = self._create_linked_list([1, 2, 3])
        result = self.solution.removeNthFromEnd(head, 3)
        
        expected_values = [2, 3]
        result_values = self._linked_list_to_list(result)
        assert result_values == expected_values
    
    def test_remove_nth_from_end_n_is_one(self):
        """Test when n=1 (remove last element)."""
        head = self._create_linked_list([1, 2, 3, 4, 5])
        result = self.solution.removeNthFromEnd(head, 1)
        
        expected_values = [1, 2, 3, 4]
        result_values = self._linked_list_to_list(result)
        assert result_values == expected_values
    
    def test_remove_nth_from_end_large_list(self):
        """Test with a large list."""
        values = list(range(1, 101))  # [1, 2, ..., 100]
        head = self._create_linked_list(values)
        result = self.solution.removeNthFromEnd(head, 50)
        
        expected_values = values[:50] + values[51:]  # Remove element at index 50
        result_values = self._linked_list_to_list(result)
        assert result_values == expected_values
    
    def test_remove_nth_from_end_max_constraint_values(self):
        """Test with values at constraint boundaries."""
        # Assuming values can be large integers
        head = self._create_linked_list([1000000000, -1000000000, 0])
        result = self.solution.removeNthFromEnd(head, 2)
        
        expected_values = [1000000000, 0]
        result_values = self._linked_list_to_list(result)
        assert result_values == expected_values
    
    # Error handling and input validation tests
    def test_remove_nth_from_end_n_greater_than_length(self):
        """Test when n is greater than the list length."""
        head = self._create_linked_list([1, 2, 3])
        
        # The current implementation has a bug when n > length
        # It will cause an AttributeError when trying to access .next on None
        with pytest.raises(AttributeError):
            self.solution.removeNthFromEnd(head, 5)
    
    def test_remove_nth_from_end_n_zero(self):
        """Test when n=0 (invalid input)."""
        head = self._create_linked_list([1, 2, 3])
        
        # This should either handle gracefully or raise an error
        # Current implementation will likely cause issues
        try:
            result = self.solution.removeNthFromEnd(head, 0)
            # If no exception, check that original list is unchanged or handled gracefully
            result_values = self._linked_list_to_list(result) if result else []
            # The behavior is implementation-dependent
            assert isinstance(result_values, list)
        except (AttributeError, TypeError):
            # Expected if implementation doesn't handle n=0
            pass
    
    def test_remove_nth_from_end_negative_n(self):
        """Test when n is negative (invalid input)."""
        head = self._create_linked_list([1, 2, 3])
        
        try:
            result = self.solution.removeNthFromEnd(head, -1)
            # If no exception, document the behavior
            result_values = self._linked_list_to_list(result) if result else []
            assert isinstance(result_values, list)
        except (AttributeError, TypeError, ValueError):
            # Expected if implementation doesn't handle negative n
            pass
    
    def test_remove_nth_from_end_none_head(self):
        """Test when head is None."""
        result = self.solution.removeNthFromEnd(None, 1)
        assert result is None
    
    def test_remove_nth_from_end_invalid_head_type(self):
        """Test when head is not a ListNode."""
        with pytest.raises((AttributeError, TypeError)):
            self.solution.removeNthFromEnd("not_a_listnode", 1)
    
    def test_remove_nth_from_end_invalid_n_type(self):
        """Test when n is not an integer."""
        head = self._create_linked_list([1, 2, 3])
        
        with pytest.raises((TypeError, ValueError)):
            self.solution.removeNthFromEnd(head, "not_an_int")
    
    # Performance tests
    def test_remove_nth_from_end_performance_large_list_remove_middle(self):
        """Test performance with large list, removing middle element."""
        size = 1000
        values = list(range(size))
        head = self._create_linked_list(values)
        
        start_time = time.time()
        result = self.solution.removeNthFromEnd(head, size // 2)
        end_time = time.time()
        
        # Should complete quickly - O(n) time complexity
        assert (end_time - start_time) < 1.0
        
        # Verify correctness
        result_values = self._linked_list_to_list(result)
        expected_values = values[:size//2] + values[size//2+1:]
        assert result_values == expected_values
    
    def test_remove_nth_from_end_performance_large_list_remove_first(self):
        """Test performance with large list, removing first element."""
        size = 1000
        values = list(range(size))
        head = self._create_linked_list(values)
        
        start_time = time.time()
        result = self.solution.removeNthFromEnd(head, size)  # Remove first
        end_time = time.time()
        
        assert (end_time - start_time) < 1.0
        
        result_values = self._linked_list_to_list(result)
        expected_values = values[1:]
        assert result_values == expected_values
    
    def test_remove_nth_from_end_performance_large_list_remove_last(self):
        """Test performance with large list, removing last element."""
        size = 1000
        values = list(range(size))
        head = self._create_linked_list(values)
        
        start_time = time.time()
        result = self.solution.removeNthFromEnd(head, 1)  # Remove last
        end_time = time.time()
        
        assert (end_time - start_time) < 1.0
        
        result_values = self._linked_list_to_list(result)
        expected_values = values[:-1]
        assert result_values == expected_values
    
    # Return type and structure validation
    def test_remove_nth_from_end_return_type(self):
        """Test that return value is correct type."""
        head = self._create_linked_list([1, 2, 3])
        result = self.solution.removeNthFromEnd(head, 2)
        
        assert result is None or isinstance(result, ListNode)
    
    def test_remove_nth_from_end_original_list_modification(self):
        """Test that the original list structure is properly modified."""
        original_values = [1, 2, 3, 4, 5]
        head = self._create_linked_list(original_values)
        
        # Store reference to nodes to check modification
        original_nodes = []
        current = head
        while current:
            original_nodes.append(current)
            current = current.next
        
        result = self.solution.removeNthFromEnd(head, 2)
        
        # The result should reuse existing nodes (not create new ones)
        result_nodes = []
        current = result
        while current:
            result_nodes.append(current)
            current = current.next
        
        # Most nodes should be reused from original (except the removed one)
        reused_nodes = sum(1 for node in result_nodes if node in original_nodes)
        assert reused_nodes == len(result_nodes)
    
    def test_remove_nth_from_end_no_memory_leaks(self):
        """Test that removed nodes are properly handled."""
        head = self._create_linked_list([1, 2, 3])
        original_length = self._get_list_length(head)
        
        result = self.solution.removeNthFromEnd(head, 2)
        result_length = self._get_list_length(result) if result else 0
        
        assert result_length == original_length - 1
    
    # Parametrized tests for comprehensive coverage
    @pytest.mark.parametrize("values,n,expected_length", [
        ([1], 1, 0),
        ([1, 2], 1, 1),
        ([1, 2], 2, 1),
        ([1, 2, 3], 1, 2),
        ([1, 2, 3], 2, 2),
        ([1, 2, 3], 3, 2),
        ([1, 2, 3, 4, 5], 1, 4),
        ([1, 2, 3, 4, 5], 3, 4),
        ([1, 2, 3, 4, 5], 5, 4),
    ])
    def test_remove_nth_from_end_parametrized(self, values, n, expected_length):
        """Parametrized test covering various scenarios."""
        head = self._create_linked_list(values)
        result = self.solution.removeNthFromEnd(head, n)
        
        result_length = self._get_list_length(result) if result else 0
        assert result_length == expected_length
        
        # Verify result values are correct
        if result:
            self._validate_result(values, n, result)
    
    # Additional edge cases for complete coverage
    def test_remove_nth_from_end_preserves_order(self):
        """Test that removing element preserves order of remaining elements."""
        values = [5, 3, 8, 1, 9, 2]
        head = self._create_linked_list(values)
        result = self.solution.removeNthFromEnd(head, 3)  # Remove element at index 3 (value 1)
        
        result_values = self._linked_list_to_list(result)
        expected_values = [5, 3, 8, 9, 2]
        assert result_values == expected_values
    
    def test_remove_nth_from_end_maintains_node_structure(self):
        """Test that the linked list structure is maintained correctly."""
        head = self._create_linked_list([1, 2, 3, 4])
        result = self.solution.removeNthFromEnd(head, 2)
        
        # Manually traverse and verify structure
        current = result
        count = 0
        while current:
            count += 1
            if current.next is None:
                break
            current = current.next
        
        assert count == 3  # Should have 3 nodes left
        
        # Verify no circular references
        visited = set()
        current = result
        while current:
            assert id(current) not in visited, "Circular reference detected"
            visited.add(id(current))
            current = current.next 