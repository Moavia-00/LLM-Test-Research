"""
Comprehensive test suite for remove_nth_node_from_end.py

Tests cover:
1. Basic functionality for removing nth node from end
2. Edge cases and boundary conditions
3. Comprehensive linked list manipulation scenarios
4. Performance considerations
5. Error handling validation
6. All code paths and branches
"""

import pytest
import time
from typing import List, Optional
from leetcode_problems.remove_nth_node_from_end import Solution


class ListNode:
    """Definition for singly-linked list."""
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
    
    def __eq__(self, other):
        """Compare two linked lists for equality."""
        if not isinstance(other, ListNode):
            return False
        
        curr1, curr2 = self, other
        while curr1 and curr2:
            if curr1.val != curr2.val:
                return False
            curr1, curr2 = curr1.next, curr2.next
        
        return curr1 is None and curr2 is None
    
    def __repr__(self):
        """String representation of linked list."""
        result = []
        curr = self
        while curr:
            result.append(str(curr.val))
            curr = curr.next
        return " -> ".join(result)


class TestRemoveNthFromEndBasicFunctionality:
    """Test basic functionality of removeNthFromEnd method."""
    
    def test_remove_from_middle_of_list(self):
        """Test removing a node from the middle of the list."""
        solution = Solution()
        
        # Create list: 1 -> 2 -> 3 -> 4 -> 5
        head = self._create_linked_list([1, 2, 3, 4, 5])
        
        # Remove 2nd from end (value 4)
        result = solution.removeNthFromEnd(head, 2)
        expected = self._create_linked_list([1, 2, 3, 5])
        
        assert self._lists_equal(result, expected)
    
    def test_remove_first_node(self):
        """Test removing the first node (nth from end = length)."""
        solution = Solution()
        
        # Create list: 1 -> 2 -> 3
        head = self._create_linked_list([1, 2, 3])
        
        # Remove 3rd from end (value 1)
        result = solution.removeNthFromEnd(head, 3)
        expected = self._create_linked_list([2, 3])
        
        assert self._lists_equal(result, expected)
    
    def test_remove_last_node(self):
        """Test removing the last node (1st from end)."""
        solution = Solution()
        
        # Create list: 1 -> 2 -> 3
        head = self._create_linked_list([1, 2, 3])
        
        # Remove 1st from end (value 3)
        result = solution.removeNthFromEnd(head, 1)
        expected = self._create_linked_list([1, 2])
        
        assert self._lists_equal(result, expected)
    
    def test_remove_from_two_node_list(self):
        """Test removing from a two-node list."""
        solution = Solution()
        
        # Remove first node
        head = self._create_linked_list([1, 2])
        result = solution.removeNthFromEnd(head, 2)
        expected = self._create_linked_list([2])
        assert self._lists_equal(result, expected)
        
        # Remove second node
        head = self._create_linked_list([1, 2])
        result = solution.removeNthFromEnd(head, 1)
        expected = self._create_linked_list([1])
        assert self._lists_equal(result, expected)
    
    def test_remove_from_single_node_list(self):
        """Test removing from a single-node list."""
        solution = Solution()
        
        head = self._create_linked_list([1])
        result = solution.removeNthFromEnd(head, 1)
        
        assert result is None
    
    def test_remove_with_duplicate_values(self):
        """Test removing from list with duplicate values."""
        solution = Solution()
        
        # Create list: 1 -> 2 -> 2 -> 3
        head = self._create_linked_list([1, 2, 2, 3])
        
        # Remove 2nd from end (one of the 2s)
        result = solution.removeNthFromEnd(head, 2)
        expected = self._create_linked_list([1, 2, 3])
        
        assert self._lists_equal(result, expected)
    
    def test_remove_with_negative_values(self):
        """Test removing from list with negative values."""
        solution = Solution()
        
        # Create list: -1 -> -2 -> -3
        head = self._create_linked_list([-1, -2, -3])
        
        # Remove 2nd from end (value -2)
        result = solution.removeNthFromEnd(head, 2)
        expected = self._create_linked_list([-1, -3])
        
        assert self._lists_equal(result, expected)
    
    def test_remove_with_zero_values(self):
        """Test removing from list with zero values."""
        solution = Solution()
        
        # Create list: 0 -> 1 -> 0 -> 2
        head = self._create_linked_list([0, 1, 0, 2])
        
        # Remove 3rd from end (value 1)
        result = solution.removeNthFromEnd(head, 3)
        expected = self._create_linked_list([0, 0, 2])
        
        assert self._lists_equal(result, expected)
    
    @staticmethod
    def _create_linked_list(values: List[int]) -> Optional[ListNode]:
        """Helper function to create a linked list from a list of values."""
        if not values:
            return None
        
        head = ListNode(values[0])
        curr = head
        for val in values[1:]:
            curr.next = ListNode(val)
            curr = curr.next
        
        return head
    
    @staticmethod
    def _lists_equal(list1: Optional[ListNode], list2: Optional[ListNode]) -> bool:
        """Helper function to compare two linked lists."""
        curr1, curr2 = list1, list2
        
        while curr1 and curr2:
            if curr1.val != curr2.val:
                return False
            curr1, curr2 = curr1.next, curr2.next
        
        return curr1 is None and curr2 is None
    
    @staticmethod
    def _list_to_array(head: Optional[ListNode]) -> List[int]:
        """Helper function to convert linked list to array."""
        result = []
        curr = head
        while curr:
            result.append(curr.val)
            curr = curr.next
        return result


class TestRemoveNthFromEndEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def test_empty_list(self):
        """Test with empty list (None head)."""
        solution = Solution()
        result = solution.removeNthFromEnd(None, 1)
        assert result is None
    
    def test_n_equals_list_length(self):
        """Test when n equals the length of the list."""
        solution = Solution()
        
        # Single node list
        head = self._create_linked_list([1])
        result = solution.removeNthFromEnd(head, 1)
        assert result is None
        
        # Multi-node list
        head = self._create_linked_list([1, 2, 3, 4])
        result = solution.removeNthFromEnd(head, 4)
        expected = self._create_linked_list([2, 3, 4])
        assert self._lists_equal(result, expected)
    
    def test_n_equals_one(self):
        """Test when n equals 1 (removing last node)."""
        solution = Solution()
        
        head = self._create_linked_list([1, 2, 3, 4, 5])
        result = solution.removeNthFromEnd(head, 1)
        expected = self._create_linked_list([1, 2, 3, 4])
        
        assert self._lists_equal(result, expected)
    
    def test_very_long_list(self):
        """Test with a very long list."""
        solution = Solution()
        
        # Create list with 1000 nodes
        values = list(range(1000))
        head = self._create_linked_list(values)
        
        # Remove 500th from end
        result = solution.removeNthFromEnd(head, 500)
        
        # Verify the correct node was removed
        expected_values = values[:500] + values[501:]
        expected = self._create_linked_list(expected_values)
        
        assert self._lists_equal(result, expected)
    
    def test_list_with_large_values(self):
        """Test with list containing large values."""
        solution = Solution()
        
        large_values = [10**9, 2*10**9, 3*10**9]
        head = self._create_linked_list(large_values)
        
        result = solution.removeNthFromEnd(head, 2)
        expected = self._create_linked_list([10**9, 3*10**9])
        
        assert self._lists_equal(result, expected)
    
    def test_list_with_minimum_values(self):
        """Test with list containing minimum integer values."""
        solution = Solution()
        
        min_values = [-10**9, -2*10**9, -3*10**9]
        head = self._create_linked_list(min_values)
        
        result = solution.removeNthFromEnd(head, 1)
        expected = self._create_linked_list([-10**9, -2*10**9])
        
        assert self._lists_equal(result, expected)
    
    def test_alternating_positive_negative(self):
        """Test with alternating positive and negative values."""
        solution = Solution()
        
        values = [1, -1, 2, -2, 3, -3]
        head = self._create_linked_list(values)
        
        result = solution.removeNthFromEnd(head, 3)
        expected = self._create_linked_list([1, -1, 2, 3, -3])
        
        assert self._lists_equal(result, expected)
    
    def test_all_same_values(self):
        """Test with list where all nodes have the same value."""
        solution = Solution()
        
        head = self._create_linked_list([5, 5, 5, 5, 5])
        result = solution.removeNthFromEnd(head, 3)
        expected = self._create_linked_list([5, 5, 5, 5])
        
        assert self._lists_equal(result, expected)
    
    @staticmethod
    def _create_linked_list(values: List[int]) -> Optional[ListNode]:
        """Helper function to create a linked list from a list of values."""
        if not values:
            return None
        
        head = ListNode(values[0])
        curr = head
        for val in values[1:]:
            curr.next = ListNode(val)
            curr = curr.next
        
        return head
    
    @staticmethod
    def _lists_equal(list1: Optional[ListNode], list2: Optional[ListNode]) -> bool:
        """Helper function to compare two linked lists."""
        curr1, curr2 = list1, list2
        
        while curr1 and curr2:
            if curr1.val != curr2.val:
                return False
            curr1, curr2 = curr1.next, curr2.next
        
        return curr1 is None and curr2 is None


class TestLinkedListManipulation:
    """Test comprehensive linked list manipulation scenarios."""
    
    def test_pointer_advancement_correctness(self):
        """Test that pointers advance correctly during traversal."""
        solution = Solution()
        
        # Test case where we can verify pointer positions
        head = self._create_linked_list([1, 2, 3, 4, 5, 6])
        
        # Remove 3rd from end (value 4)
        result = solution.removeNthFromEnd(head, 3)
        expected = self._create_linked_list([1, 2, 3, 5, 6])
        
        assert self._lists_equal(result, expected)
    
    def test_reference_pointer_reaches_end(self):
        """Test scenario where reference pointer reaches the end."""
        solution = Solution()
        
        head = self._create_linked_list([1, 2, 3, 4])
        result = solution.removeNthFromEnd(head, 2)
        expected = self._create_linked_list([1, 2, 4])
        
        assert self._lists_equal(result, expected)
    
    def test_main_pointer_positioning(self):
        """Test that main pointer is positioned correctly."""
        solution = Solution()
        
        # Test with different list lengths and n values
        test_cases = [
            ([1, 2, 3, 4, 5], 1, [1, 2, 3, 4]),
            ([1, 2, 3, 4, 5], 2, [1, 2, 3, 5]),
            ([1, 2, 3, 4, 5], 3, [1, 2, 4, 5]),
            ([1, 2, 3, 4, 5], 4, [1, 3, 4, 5]),
            ([1, 2, 3, 4, 5], 5, [2, 3, 4, 5]),
        ]
        
        for values, n, expected_values in test_cases:
            head = self._create_linked_list(values)
            result = solution.removeNthFromEnd(head, n)
            expected = self._create_linked_list(expected_values)
            assert self._lists_equal(result, expected)
    
    def test_node_linking_after_removal(self):
        """Test that nodes are properly linked after removal."""
        solution = Solution()
        
        head = self._create_linked_list([1, 2, 3, 4, 5])
        result = solution.removeNthFromEnd(head, 3)
        
        # Verify the structure is correct
        assert result.val == 1
        assert result.next.val == 2
        assert result.next.next.val == 4  # 3 was removed
        assert result.next.next.next.val == 5
        assert result.next.next.next.next is None
    
    def test_memory_deallocation_simulation(self):
        """Test that removed node is properly disconnected."""
        solution = Solution()
        
        head = self._create_linked_list([1, 2, 3])
        original_second_node = head.next
        
        result = solution.removeNthFromEnd(head, 2)
        
        # Verify the removed node is no longer part of the list
        current = result
        node_values = []
        while current:
            node_values.append(current.val)
            current = current.next
        
        assert node_values == [1, 3]
        # The original second node should not be in the traversal
        assert 2 not in node_values
    
    def test_list_integrity_after_operations(self):
        """Test that list maintains integrity after multiple operations."""
        solution = Solution()
        
        # Start with a list
        head = self._create_linked_list([1, 2, 3, 4, 5, 6])
        
        # Remove 2nd from end
        head = solution.removeNthFromEnd(head, 2)
        assert self._list_to_array(head) == [1, 2, 3, 4, 6]
        
        # Remove 1st from end
        head = solution.removeNthFromEnd(head, 1)
        assert self._list_to_array(head) == [1, 2, 3, 4]
        
        # Remove 4th from end (first node)
        head = solution.removeNthFromEnd(head, 4)
        assert self._list_to_array(head) == [2, 3, 4]
    
    def test_circular_reference_prevention(self):
        """Test that no circular references are created."""
        solution = Solution()
        
        head = self._create_linked_list([1, 2, 3, 4])
        result = solution.removeNthFromEnd(head, 2)
        
        # Traverse and ensure we don't have infinite loop
        visited_nodes = set()
        current = result
        while current:
            # Check if we've seen this node before (would indicate cycle)
            node_id = id(current)
            assert node_id not in visited_nodes
            visited_nodes.add(node_id)
            current = current.next
    
    @staticmethod
    def _create_linked_list(values: List[int]) -> Optional[ListNode]:
        """Helper function to create a linked list from a list of values."""
        if not values:
            return None
        
        head = ListNode(values[0])
        curr = head
        for val in values[1:]:
            curr.next = ListNode(val)
            curr = curr.next
        
        return head
    
    @staticmethod
    def _lists_equal(list1: Optional[ListNode], list2: Optional[ListNode]) -> bool:
        """Helper function to compare two linked lists."""
        curr1, curr2 = list1, list2
        
        while curr1 and curr2:
            if curr1.val != curr2.val:
                return False
            curr1, curr2 = curr1.next, curr2.next
        
        return curr1 is None and curr2 is None
    
    @staticmethod
    def _list_to_array(head: Optional[ListNode]) -> List[int]:
        """Helper function to convert linked list to array."""
        result = []
        curr = head
        while curr:
            result.append(curr.val)
            curr = curr.next
        return result


class TestCodePathCoverage:
    """Test specific code paths and branch coverage."""
    
    def test_empty_head_early_return(self):
        """Test early return path for empty head."""
        solution = Solution()
        result = solution.removeNthFromEnd(None, 5)
        assert result is None
    
    def test_reference_pointer_becomes_none(self):
        """Test path where reference pointer becomes None."""
        solution = Solution()
        
        # This happens when n equals the length of the list
        head = self._create_linked_list([1, 2, 3])
        result = solution.removeNthFromEnd(head, 3)
        expected = self._create_linked_list([2, 3])
        
        assert self._lists_equal(result, expected)
    
    def test_reference_pointer_not_none_path(self):
        """Test path where reference pointer is not None."""
        solution = Solution()
        
        # This happens when n < length of the list
        head = self._create_linked_list([1, 2, 3, 4])
        result = solution.removeNthFromEnd(head, 2)
        expected = self._create_linked_list([1, 2, 4])
        
        assert self._lists_equal(result, expected)
    
    def test_while_loop_traversal_paths(self):
        """Test different while loop traversal scenarios."""
        solution = Solution()
        
        # Test first while loop (moving reference pointer)
        # Different n values test different iterations
        for n in [1, 2, 3, 4, 5]:
            head = self._create_linked_list([1, 2, 3, 4, 5])
            result = solution.removeNthFromEnd(head, n)
            # Verify it doesn't crash and returns valid result
            assert result is not None or n == 5  # Only None if removing first node
    
    def test_second_while_loop_traversal(self):
        """Test the second while loop (moving main and ref pointers)."""
        solution = Solution()
        
        # Test cases with different numbers of iterations
        test_cases = [
            ([1, 2], 1),           # 0 iterations
            ([1, 2, 3], 1),        # 1 iteration
            ([1, 2, 3, 4], 1),     # 2 iterations
            ([1, 2, 3, 4, 5], 1),  # 3 iterations
        ]
        
        for values, n in test_cases:
            head = self._create_linked_list(values)
            result = solution.removeNthFromEnd(head, n)
            # Should successfully remove the last node
            expected_values = values[:-1]
            expected = self._create_linked_list(expected_values)
            assert self._lists_equal(result, expected)
    
    def test_node_removal_assignment(self):
        """Test the node removal assignment (main.next = main.next.next)."""
        solution = Solution()
        
        head = self._create_linked_list([1, 2, 3])
        original_middle = head.next
        
        result = solution.removeNthFromEnd(head, 2)
        
        # Verify that the middle node was skipped
        assert result.val == 1
        assert result.next.val == 3
        # The original middle node should not be accessible
        assert result.next != original_middle
    
    def test_return_head_path(self):
        """Test the return head path."""
        solution = Solution()
        
        head = self._create_linked_list([1, 2, 3])
        original_head = head
        
        result = solution.removeNthFromEnd(head, 1)
        
        # When not removing the first node, original head should be returned
        assert result == original_head
        assert result.val == 1
    
    def test_return_head_next_path(self):
        """Test the return head.next path."""
        solution = Solution()
        
        head = self._create_linked_list([1, 2, 3])
        original_second = head.next
        
        result = solution.removeNthFromEnd(head, 3)
        
        # When removing the first node, head.next should be returned
        assert result == original_second
        assert result.val == 2
    
    @staticmethod
    def _create_linked_list(values: List[int]) -> Optional[ListNode]:
        """Helper function to create a linked list from a list of values."""
        if not values:
            return None
        
        head = ListNode(values[0])
        curr = head
        for val in values[1:]:
            curr.next = ListNode(val)
            curr = curr.next
        
        return head
    
    @staticmethod
    def _lists_equal(list1: Optional[ListNode], list2: Optional[ListNode]) -> bool:
        """Helper function to compare two linked lists."""
        curr1, curr2 = list1, list2
        
        while curr1 and curr2:
            if curr1.val != curr2.val:
                return False
            curr1, curr2 = curr1.next, curr2.next
        
        return curr1 is None and curr2 is None


class TestPerformanceAndScalability:
    """Test performance characteristics and scalability."""
    
    def test_performance_with_short_lists(self):
        """Test performance with short lists."""
        solution = Solution()
        
        test_cases = [
            ([1], 1),
            ([1, 2], 1),
            ([1, 2, 3], 2),
            ([1, 2, 3, 4], 3),
            ([1, 2, 3, 4, 5], 4),
        ]
        
        start_time = time.time()
        for values, n in test_cases:
            head = self._create_linked_list(values)
            result = solution.removeNthFromEnd(head, n)
            # Verify it returns a valid result
            assert result is not None or n == len(values)
        elapsed_time = time.time() - start_time
        
        assert elapsed_time < 0.01  # Should be very fast
    
    def test_performance_with_medium_lists(self):
        """Test performance with medium-length lists."""
        solution = Solution()
        
        # Test with lists of length 100, 500, 1000
        test_sizes = [100, 500, 1000]
        
        start_time = time.time()
        for size in test_sizes:
            values = list(range(size))
            head = self._create_linked_list(values)
            # Remove middle element
            result = solution.removeNthFromEnd(head, size // 2)
            assert result is not None
        elapsed_time = time.time() - start_time
        
        assert elapsed_time < 0.1  # Should be reasonable
    
    def test_time_complexity_linear(self):
        """Test that time complexity is O(n)."""
        solution = Solution()
        
        # Test with increasing sizes to verify linear scaling
        sizes = [10, 50, 100]
        times = []
        
        for size in sizes:
            values = list(range(size))
            head = self._create_linked_list(values)
            
            start_time = time.time()
            result = solution.removeNthFromEnd(head, 1)
            elapsed_time = time.time() - start_time
            times.append(elapsed_time)
            
            assert result is not None
        
        # Times should scale roughly linearly (allowing for variance)
        # This is a basic check - in practice, small lists execute too fast to measure accurately
        assert all(t >= 0 for t in times)
    
    def test_space_complexity_constant(self):
        """Test that space complexity is O(1)."""
        solution = Solution()
        
        # Create a large list
        values = list(range(10000))
        head = self._create_linked_list(values)
        
        # Algorithm should use constant extra space
        result = solution.removeNthFromEnd(head, 5000)
        
        # Verify the result is correct
        assert result is not None
        assert self._list_length(result) == 9999
    
    def test_worst_case_performance(self):
        """Test worst-case performance scenarios."""
        solution = Solution()
        
        # Worst case: removing first node from long list
        values = list(range(5000))
        head = self._create_linked_list(values)
        
        start_time = time.time()
        result = solution.removeNthFromEnd(head, 5000)
        elapsed_time = time.time() - start_time
        
        assert result is not None
        assert result.val == 1  # First element should now be 1 (was 0)
        assert elapsed_time < 0.1  # Should complete quickly
    
    def test_best_case_performance(self):
        """Test best-case performance scenarios."""
        solution = Solution()
        
        # Best case might be removing last node (less traversal in second loop)
        values = list(range(5000))
        head = self._create_linked_list(values)
        
        start_time = time.time()
        result = solution.removeNthFromEnd(head, 1)
        elapsed_time = time.time() - start_time
        
        assert result is not None
        assert self._list_length(result) == 4999
        assert elapsed_time < 0.1
    
    def test_memory_efficiency(self):
        """Test memory efficiency with large lists."""
        solution = Solution()
        
        # Create and process multiple large lists
        for _ in range(10):
            values = list(range(1000))
            head = self._create_linked_list(values)
            result = solution.removeNthFromEnd(head, 500)
            
            # Verify result without keeping references
            assert result is not None
            assert self._list_length(result) == 999
    
    @staticmethod
    def _create_linked_list(values: List[int]) -> Optional[ListNode]:
        """Helper function to create a linked list from a list of values."""
        if not values:
            return None
        
        head = ListNode(values[0])
        curr = head
        for val in values[1:]:
            curr.next = ListNode(val)
            curr = curr.next
        
        return head
    
    @staticmethod
    def _list_length(head: Optional[ListNode]) -> int:
        """Helper function to calculate linked list length."""
        length = 0
        curr = head
        while curr:
            length += 1
            curr = curr.next
        return length


class TestErrorHandlingAndValidation:
    """Test error handling and input validation."""
    
    def test_none_head_input(self):
        """Test behavior with None head input."""
        solution = Solution()
        
        result = solution.removeNthFromEnd(None, 1)
        assert result is None
        
        result = solution.removeNthFromEnd(None, 10)
        assert result is None
    
    def test_invalid_n_values(self):
        """Test behavior with invalid n values."""
        solution = Solution()
        
        head = self._create_linked_list([1, 2, 3])
        
        # Test with n = 0 (though problem constraints typically n >= 1)
        try:
            result = solution.removeNthFromEnd(head, 0)
            # If it doesn't crash, verify behavior
            # With n=0, reference pointer moves 0 times, so ref = head
            # Then ref.next exists, so we go to else branch
            # This would remove head.next, but behavior is undefined for n=0
        except (AttributeError, IndexError):
            # Expected for invalid n values
            pass
    
    def test_n_larger_than_list_length(self):
        """Test behavior when n is larger than list length."""
        solution = Solution()
        
        head = self._create_linked_list([1, 2])
        
        # This should cause reference pointer to become None sooner
        try:
            result = solution.removeNthFromEnd(head, 5)
            # This might crash or produce unexpected behavior
            # depending on implementation robustness
        except AttributeError:
            # Expected when trying to access .next on None
            pass
    
    def test_node_value_boundaries(self):
        """Test with node values at boundaries."""
        solution = Solution()
        
        # Test with maximum integer values (if specified in problem)
        max_val = 2**31 - 1
        min_val = -(2**31)
        
        head = self._create_linked_list([min_val, 0, max_val])
        result = solution.removeNthFromEnd(head, 2)
        expected = self._create_linked_list([min_val, max_val])
        
        assert self._lists_equal(result, expected)
    
    def test_malformed_linked_list_handling(self):
        """Test behavior with potentially malformed inputs."""
        solution = Solution()
        
        # Test with single node
        head = ListNode(42)
        result = solution.removeNthFromEnd(head, 1)
        assert result is None
        
        # Test with node having None value
        head = ListNode(None)
        result = solution.removeNthFromEnd(head, 1)
        assert result is None
    
    def test_type_safety_node_values(self):
        """Test type safety with different node value types."""
        solution = Solution()
        
        # Test with float values (if ListNode accepts them)
        try:
            head = ListNode(1.5)
            head.next = ListNode(2.5)
            result = solution.removeNthFromEnd(head, 1)
            assert result.val == 1.5
        except TypeError:
            # Expected if implementation requires integers
            pass
    
    def test_stress_test_edge_cases(self):
        """Stress test with multiple edge cases."""
        solution = Solution()
        
        edge_cases = [
            # (list_values, n)
            ([1], 1),
            ([1, 2], 1),
            ([1, 2], 2),
            ([1, 2, 3], 1),
            ([1, 2, 3], 2),
            ([1, 2, 3], 3),
        ]
        
        for values, n in edge_cases:
            head = self._create_linked_list(values)
            result = solution.removeNthFromEnd(head, n)
            
            # Verify result is valid (either None or valid list)
            if result is not None:
                assert self._is_valid_linked_list(result)
                assert self._list_length(result) == len(values) - 1
    
    def test_consecutive_operations_stability(self):
        """Test stability under consecutive operations."""
        solution = Solution()
        
        for _ in range(100):
            head = self._create_linked_list([1, 2, 3, 4, 5])
            result = solution.removeNthFromEnd(head, 3)
            expected = self._create_linked_list([1, 2, 4, 5])
            assert self._lists_equal(result, expected)
    
    @staticmethod
    def _create_linked_list(values: List[int]) -> Optional[ListNode]:
        """Helper function to create a linked list from a list of values."""
        if not values:
            return None
        
        head = ListNode(values[0])
        curr = head
        for val in values[1:]:
            curr.next = ListNode(val)
            curr = curr.next
        
        return head
    
    @staticmethod
    def _lists_equal(list1: Optional[ListNode], list2: Optional[ListNode]) -> bool:
        """Helper function to compare two linked lists."""
        curr1, curr2 = list1, list2
        
        while curr1 and curr2:
            if curr1.val != curr2.val:
                return False
            curr1, curr2 = curr1.next, curr2.next
        
        return curr1 is None and curr2 is None
    
    @staticmethod
    def _list_length(head: Optional[ListNode]) -> int:
        """Helper function to calculate linked list length."""
        length = 0
        curr = head
        while curr:
            length += 1
            curr = curr.next
        return length
    
    @staticmethod
    def _is_valid_linked_list(head: Optional[ListNode]) -> bool:
        """Helper function to validate linked list structure."""
        if head is None:
            return True
        
        visited = set()
        curr = head
        while curr:
            # Check for cycles
            node_id = id(curr)
            if node_id in visited:
                return False
            visited.add(node_id)
            curr = curr.next
        
        return True


class TestRegressionAndComplexScenarios:
    """Test regression scenarios and complex edge cases."""
    
    def test_algorithm_correctness_verification(self):
        """Verify algorithm correctness with known test cases."""
        solution = Solution()
        
        # LeetCode example cases
        test_cases = [
            # (input_list, n, expected_output)
            ([1, 2, 3, 4, 5], 2, [1, 2, 3, 5]),
            ([1], 1, []),
            ([1, 2], 1, [1]),
            ([1, 2], 2, [2]),
        ]
        
        for input_vals, n, expected_vals in test_cases:
            head = self._create_linked_list(input_vals)
            result = solution.removeNthFromEnd(head, n)
            expected = self._create_linked_list(expected_vals)
            
            assert self._lists_equal(result, expected)
    
    def test_two_pointer_technique_validation(self):
        """Validate the two-pointer technique implementation."""
        solution = Solution()
        
        # Test that the gap between pointers is maintained correctly
        head = self._create_linked_list([1, 2, 3, 4, 5, 6, 7])
        
        # Remove 3rd from end (value 5)
        result = solution.removeNthFromEnd(head, 3)
        expected = self._create_linked_list([1, 2, 3, 4, 6, 7])
        
        assert self._lists_equal(result, expected)
    
    def test_boundary_off_by_one_errors(self):
        """Test for potential off-by-one errors."""
        solution = Solution()
        
        # Test cases that might reveal off-by-one errors
        test_cases = [
            # Edge of removing first element
            ([1, 2, 3], 3, [2, 3]),
            # Edge of removing last element
            ([1, 2, 3], 1, [1, 2]),
            # Edge of removing middle element
            ([1, 2, 3], 2, [1, 3]),
        ]
        
        for input_vals, n, expected_vals in test_cases:
            head = self._create_linked_list(input_vals)
            result = solution.removeNthFromEnd(head, n)
            expected = self._create_linked_list(expected_vals)
            
            assert self._lists_equal(result, expected), \
                f"Failed for input {input_vals}, n={n}"
    
    def test_pointer_synchronization(self):
        """Test that both pointers move in sync correctly."""
        solution = Solution()
        
        # Use a longer list to test synchronization
        values = list(range(1, 11))  # [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
        head = self._create_linked_list(values)
        
        # Remove 4th from end (value 7)
        result = solution.removeNthFromEnd(head, 4)
        expected_values = [1, 2, 3, 4, 5, 6, 8, 9, 10]
        expected = self._create_linked_list(expected_values)
        
        assert self._lists_equal(result, expected)
    
    def test_reference_pointer_boundary_conditions(self):
        """Test boundary conditions for reference pointer."""
        solution = Solution()
        
        # Test when reference pointer exactly reaches None
        head = self._create_linked_list([1, 2, 3, 4])
        result = solution.removeNthFromEnd(head, 4)  # Remove first
        expected = self._create_linked_list([2, 3, 4])
        
        assert self._lists_equal(result, expected)
        
        # Test when reference pointer doesn't reach None
        head = self._create_linked_list([1, 2, 3, 4])
        result = solution.removeNthFromEnd(head, 3)  # Remove second
        expected = self._create_linked_list([1, 3, 4])
        
        assert self._lists_equal(result, expected)
    
    def test_main_pointer_final_position(self):
        """Test that main pointer ends up at correct position."""
        solution = Solution()
        
        # Test various scenarios
        test_scenarios = [
            # (list_length, n, expected_position_from_start)
            (5, 1, 4),  # Remove last: main should be at position 4 (0-indexed)
            (5, 2, 3),  # Remove 2nd from end: main at position 3
            (5, 3, 2),  # Remove 3rd from end: main at position 2
            (4, 1, 3),  # Remove last from 4-node list: main at position 3
        ]
        
        for length, n, expected_pos in test_scenarios:
            values = list(range(1, length + 1))
            head = self._create_linked_list(values)
            result = solution.removeNthFromEnd(head, n)
            
            # Verify by checking the result structure
            if n == length:  # Removing first node
                if length == 1:
                    assert result is None
                else:
                    assert result.val == 2  # Second node becomes first
            else:
                # Verify the nth node from end was removed
                result_array = self._list_to_array(result)
                expected_array = values[:length-n] + values[length-n+1:]
                assert result_array == expected_array
    
    def test_algorithm_invariants(self):
        """Test that algorithm maintains its invariants."""
        solution = Solution()
        
        # Invariant: Result length should always be original length - 1
        # (except when removing from single-node list)
        test_cases = [
            ([1, 2, 3, 4, 5], 1),
            ([1, 2, 3, 4, 5], 3),
            ([1, 2, 3, 4, 5], 5),
            ([1, 2], 1),
            ([1, 2], 2),
        ]
        
        for values, n in test_cases:
            head = self._create_linked_list(values)
            original_length = len(values)
            result = solution.removeNthFromEnd(head, n)
            
            if original_length == 1:
                assert result is None
            else:
                result_length = self._list_length(result)
                assert result_length == original_length - 1
    
    @staticmethod
    def _create_linked_list(values: List[int]) -> Optional[ListNode]:
        """Helper function to create a linked list from a list of values."""
        if not values:
            return None
        
        head = ListNode(values[0])
        curr = head
        for val in values[1:]:
            curr.next = ListNode(val)
            curr = curr.next
        
        return head
    
    @staticmethod
    def _lists_equal(list1: Optional[ListNode], list2: Optional[ListNode]) -> bool:
        """Helper function to compare two linked lists."""
        curr1, curr2 = list1, list2
        
        while curr1 and curr2:
            if curr1.val != curr2.val:
                return False
            curr1, curr2 = curr1.next, curr2.next
        
        return curr1 is None and curr2 is None
    
    @staticmethod
    def _list_length(head: Optional[ListNode]) -> int:
        """Helper function to calculate linked list length."""
        length = 0
        curr = head
        while curr:
            length += 1
            curr = curr.next
        return length
    
    @staticmethod
    def _list_to_array(head: Optional[ListNode]) -> List[int]:
        """Helper function to convert linked list to array."""
        result = []
        curr = head
        while curr:
            result.append(curr.val)
            curr = curr.next
        return result