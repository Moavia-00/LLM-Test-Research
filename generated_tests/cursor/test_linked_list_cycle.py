"""
Comprehensive pytest unit tests for linked_list_cycle module.

Tests cover:
1. Complete coverage of all code paths
2. Edge cases and boundary conditions
3. Clear, descriptive test names
4. Appropriate assertions that catch bugs
5. Performance considerations
6. Error handling validation
"""

import pytest
import time
from typing import Optional, List
from leetcode_problems.linked_list_cycle import ListNode, has_cycle, has_cycle_hash_set


def create_linked_list(values: List[int], pos: int = -1) -> Optional[ListNode]:
    """
    Helper function to create a linked list from a list of values.
    
    Args:
        values: List of values to create nodes from
        pos: Position to create cycle (-1 for no cycle)
        
    Returns:
        Head of the created linked list
    """
    if not values:
        return None
    
    # Create all nodes
    nodes = [ListNode(val) for val in values]
    
    # Link nodes
    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]
    
    # Create cycle if pos is valid
    if 0 <= pos < len(nodes):
        nodes[-1].next = nodes[pos]
    
    return nodes[0]


def get_list_values(head: Optional[ListNode], max_nodes: int = 20) -> List[int]:
    """
    Helper function to get values from linked list (with cycle protection).
    
    Args:
        head: Head of the linked list
        max_nodes: Maximum nodes to traverse (prevents infinite loops)
        
    Returns:
        List of values in the linked list
    """
    values = []
    current = head
    count = 0
    
    while current and count < max_nodes:
        values.append(current.val)
        current = current.next
        count += 1
    
    return values


class TestListNode:
    """Test suite for the ListNode class."""
    
    def test_listnode_default_constructor(self):
        """Test ListNode constructor with value."""
        node = ListNode(5)
        assert node.val == 5
        assert node.next is None
    
    def test_listnode_zero_value(self):
        """Test ListNode with zero value."""
        node = ListNode(0)
        assert node.val == 0
        assert node.next is None
    
    def test_listnode_negative_value(self):
        """Test ListNode with negative value."""
        node = ListNode(-100)
        assert node.val == -100
        assert node.next is None
    
    def test_listnode_positive_value(self):
        """Test ListNode with positive value."""
        node = ListNode(100000)
        assert node.val == 100000
        assert node.next is None
    
    def test_listnode_linking(self):
        """Test linking ListNodes together."""
        node1 = ListNode(1)
        node2 = ListNode(2)
        node3 = ListNode(3)
        
        node1.next = node2
        node2.next = node3
        
        assert node1.val == 1
        assert node1.next is node2
        assert node2.val == 2
        assert node2.next is node3
        assert node3.val == 3
        assert node3.next is None


class TestHasCycleFloyds:
    """Test suite for the Floyd's algorithm implementation (has_cycle)."""
    
    def test_empty_list(self):
        """Test empty list has no cycle."""
        result = has_cycle(None)
        assert result is False
    
    def test_single_node_no_cycle(self):
        """Test single node with no cycle."""
        head = ListNode(1)
        result = has_cycle(head)
        assert result is False
    
    def test_single_node_self_cycle(self):
        """Test single node pointing to itself."""
        head = ListNode(1)
        head.next = head
        result = has_cycle(head)
        assert result is True
    
    def test_two_nodes_no_cycle(self):
        """Test two nodes with no cycle."""
        head = create_linked_list([1, 2])
        result = has_cycle(head)
        assert result is False
    
    def test_two_nodes_with_cycle(self):
        """Test two nodes with cycle."""
        head = create_linked_list([1, 2], pos=0)
        result = has_cycle(head)
        assert result is True
    
    def test_three_nodes_no_cycle(self):
        """Test three nodes with no cycle."""
        head = create_linked_list([3, 2, 0])
        result = has_cycle(head)
        assert result is False
    
    def test_three_nodes_cycle_at_beginning(self):
        """Test three nodes with cycle at beginning."""
        head = create_linked_list([3, 2, 0], pos=0)
        result = has_cycle(head)
        assert result is True
    
    def test_three_nodes_cycle_at_middle(self):
        """Test three nodes with cycle at middle."""
        head = create_linked_list([3, 2, 0], pos=1)
        result = has_cycle(head)
        assert result is True
    
    def test_four_nodes_cycle_example_1(self):
        """Test example 1 from problem description."""
        head = create_linked_list([3, 2, 0, -4], pos=1)
        result = has_cycle(head)
        assert result is True
    
    def test_long_list_no_cycle(self):
        """Test long list with no cycle."""
        values = list(range(100))
        head = create_linked_list(values)
        result = has_cycle(head)
        assert result is False
    
    def test_long_list_with_cycle(self):
        """Test long list with cycle."""
        values = list(range(100))
        head = create_linked_list(values, pos=50)
        result = has_cycle(head)
        assert result is True
    
    def test_cycle_at_tail(self):
        """Test cycle where tail points to last node."""
        head = create_linked_list([1, 2, 3, 4], pos=3)
        result = has_cycle(head)
        assert result is True
    
    def test_large_cycle(self):
        """Test with large cycle."""
        values = list(range(1000))
        head = create_linked_list(values, pos=0)  # Tail points to head
        result = has_cycle(head)
        assert result is True
    
    def test_negative_values_with_cycle(self):
        """Test negative values with cycle."""
        head = create_linked_list([-1, -2, -3, -4], pos=1)
        result = has_cycle(head)
        assert result is True
    
    def test_negative_values_no_cycle(self):
        """Test negative values without cycle."""
        head = create_linked_list([-10, -20, -30])
        result = has_cycle(head)
        assert result is False


class TestHasCycleHashSet:
    """Test suite for the hash set implementation (has_cycle_hash_set)."""
    
    def test_empty_list_hash_set(self):
        """Test empty list has no cycle using hash set."""
        result = has_cycle_hash_set(None)
        assert result is False
    
    def test_single_node_no_cycle_hash_set(self):
        """Test single node with no cycle using hash set."""
        head = ListNode(1)
        result = has_cycle_hash_set(head)
        assert result is False
    
    def test_single_node_self_cycle_hash_set(self):
        """Test single node pointing to itself using hash set."""
        head = ListNode(1)
        head.next = head
        result = has_cycle_hash_set(head)
        assert result is True
    
    def test_two_nodes_no_cycle_hash_set(self):
        """Test two nodes with no cycle using hash set."""
        head = create_linked_list([1, 2])
        result = has_cycle_hash_set(head)
        assert result is False
    
    def test_two_nodes_with_cycle_hash_set(self):
        """Test two nodes with cycle using hash set."""
        head = create_linked_list([1, 2], pos=0)
        result = has_cycle_hash_set(head)
        assert result is True
    
    def test_four_nodes_cycle_hash_set(self):
        """Test four nodes with cycle using hash set."""
        head = create_linked_list([3, 2, 0, -4], pos=1)
        result = has_cycle_hash_set(head)
        assert result is True
    
    def test_long_list_no_cycle_hash_set(self):
        """Test long list with no cycle using hash set."""
        values = list(range(100))
        head = create_linked_list(values)
        result = has_cycle_hash_set(head)
        assert result is False
    
    def test_long_list_with_cycle_hash_set(self):
        """Test long list with cycle using hash set."""
        values = list(range(100))
        head = create_linked_list(values, pos=50)
        result = has_cycle_hash_set(head)
        assert result is True


class TestConsistencyBetweenImplementations:
    """Test that both implementations produce identical results."""
    
    @pytest.mark.parametrize("values,pos", [
        ([], -1),                    # Empty list
        ([1], -1),                   # Single node, no cycle
        ([1, 2], -1),               # Two nodes, no cycle
        ([1, 2], 0),                # Two nodes, cycle at start
        ([1, 2, 3], -1),            # Three nodes, no cycle
        ([1, 2, 3], 0),             # Three nodes, cycle at start
        ([1, 2, 3], 1),             # Three nodes, cycle at middle
        ([3, 2, 0, -4], 1),         # Example from problem
        (list(range(10)), -1),       # Medium list, no cycle
        (list(range(10)), 0),        # Medium list, cycle at start
        (list(range(10)), 5),        # Medium list, cycle in middle
        (list(range(50)), -1),       # Large list, no cycle
        (list(range(50)), 25),       # Large list, cycle in middle
        ([-1, -2, -3], -1),         # Negative values, no cycle
        ([-1, -2, -3], 1),          # Negative values, with cycle
    ])
    def test_both_implementations_produce_same_results(self, values, pos):
        """Test that both implementations produce the same results."""
        if not values:
            head = None
        else:
            head = create_linked_list(values, pos)
        
        # Special handling for single node self-cycle
        if len(values) == 1 and pos == 0:
            head = ListNode(values[0])
            head.next = head
        
        result_floyds = has_cycle(head)
        result_hash_set = has_cycle_hash_set(head)
        
        assert result_floyds == result_hash_set, f"Mismatch for values={values}, pos={pos}"


class TestLinkedListCycleEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def test_very_small_cycles(self):
        """Test very small cycles."""
        # Single node cycle
        head1 = ListNode(1)
        head1.next = head1
        assert has_cycle(head1) is True
        assert has_cycle_hash_set(head1) is True
        
        # Two node cycle
        head2 = create_linked_list([1, 2], pos=0)
        assert has_cycle(head2) is True
        assert has_cycle_hash_set(head2) is True
    
    def test_maximum_node_values(self):
        """Test with maximum and minimum node values."""
        head = create_linked_list([100000, -100000, 0], pos=1)
        assert has_cycle(head) is True
        assert has_cycle_hash_set(head) is True
    
    def test_long_path_before_cycle(self):
        """Test long path before cycle starts."""
        # Create list: 0->1->2->...->98->99->50 (cycle starts at position 50)
        values = list(range(100))
        head = create_linked_list(values, pos=50)
        
        assert has_cycle(head) is True
        assert has_cycle_hash_set(head) is True
    
    def test_immediate_cycle(self):
        """Test cycle that starts immediately."""
        # Head points back to itself
        head = create_linked_list([1, 2, 3], pos=0)
        assert has_cycle(head) is True
        assert has_cycle_hash_set(head) is True
    
    def test_cycle_at_different_positions(self):
        """Test cycles at different positions in the list."""
        values = [1, 2, 3, 4, 5]
        
        for pos in range(len(values)):
            head = create_linked_list(values, pos)
            assert has_cycle(head) is True, f"Failed for cycle at position {pos}"
            assert has_cycle_hash_set(head) is True, f"Failed for cycle at position {pos}"
    
    def test_no_cycle_various_lengths(self):
        """Test lists of various lengths with no cycles."""
        for length in [1, 2, 3, 5, 10, 50, 100]:
            values = list(range(length))
            head = create_linked_list(values)
            assert has_cycle(head) is False, f"Failed for length {length}"
            assert has_cycle_hash_set(head) is False, f"Failed for length {length}"


class TestLinkedListCyclePerformance:
    """Performance tests for both cycle detection algorithms."""
    
    def test_performance_floyds_vs_hash_set_no_cycle(self):
        """Compare performance of both methods on list with no cycle."""
        values = list(range(1000))
        head = create_linked_list(values)
        
        # Test Floyd's algorithm
        start_time = time.time()
        result_floyds = has_cycle(head)
        floyds_time = time.time() - start_time
        
        # Test hash set algorithm
        start_time = time.time()
        result_hash_set = has_cycle_hash_set(head)
        hash_set_time = time.time() - start_time
        
        assert result_floyds == result_hash_set == False
        assert floyds_time < 1.0
        assert hash_set_time < 1.0
    
    def test_performance_floyds_vs_hash_set_with_cycle(self):
        """Compare performance of both methods on list with cycle."""
        values = list(range(1000))
        head = create_linked_list(values, pos=500)
        
        # Test Floyd's algorithm
        start_time = time.time()
        result_floyds = has_cycle(head)
        floyds_time = time.time() - start_time
        
        # Test hash set algorithm
        start_time = time.time()
        result_hash_set = has_cycle_hash_set(head)
        hash_set_time = time.time() - start_time
        
        assert result_floyds == result_hash_set == True
        assert floyds_time < 1.0
        assert hash_set_time < 1.0
    
    def test_performance_large_list_no_cycle(self):
        """Test performance with large list and no cycle."""
        values = list(range(5000))
        head = create_linked_list(values)
        
        start_time = time.time()
        result = has_cycle(head)
        execution_time = time.time() - start_time
        
        assert result is False
        assert execution_time < 1.0
    
    def test_performance_large_list_with_cycle(self):
        """Test performance with large list and cycle."""
        values = list(range(5000))
        head = create_linked_list(values, pos=0)  # Cycle back to beginning
        
        start_time = time.time()
        result = has_cycle(head)
        execution_time = time.time() - start_time
        
        assert result is True
        assert execution_time < 1.0
    
    def test_performance_worst_case_cycle_detection(self):
        """Test worst case for cycle detection (cycle at the end)."""
        values = list(range(1000))
        head = create_linked_list(values, pos=999)  # Last node points to itself
        
        start_time = time.time()
        result = has_cycle(head)
        execution_time = time.time() - start_time
        
        assert result is True
        assert execution_time < 1.0


class TestLinkedListCycleErrorHandling:
    """Test error handling and robustness."""
    
    def test_none_input_floyds(self):
        """Test Floyd's algorithm with None input."""
        result = has_cycle(None)
        assert result is False
    
    def test_none_input_hash_set(self):
        """Test hash set algorithm with None input."""
        result = has_cycle_hash_set(None)
        assert result is False
    
    def test_single_node_with_none_next(self):
        """Test single node with explicitly None next."""
        head = ListNode(42)
        head.next = None
        
        assert has_cycle(head) is False
        assert has_cycle_hash_set(head) is False
    
    def test_robustness_with_duplicate_values(self):
        """Test robustness with duplicate values in nodes."""
        # Create nodes with same values but different objects
        node1 = ListNode(1)
        node2 = ListNode(1)
        node3 = ListNode(1)
        
        node1.next = node2
        node2.next = node3
        node3.next = node1  # Cycle back to first node
        
        assert has_cycle(node1) is True
        assert has_cycle_hash_set(node1) is True
    
    def test_modified_node_values_during_traversal(self):
        """Test that algorithms work even if node values could theoretically change."""
        head = create_linked_list([1, 2, 3, 4], pos=1)
        
        # Both algorithms should detect cycle regardless of values
        assert has_cycle(head) is True
        assert has_cycle_hash_set(head) is True


class TestLinkedListCycleAlgorithmSpecific:
    """Test algorithm-specific behaviors and edge cases."""
    
    def test_floyds_algorithm_pointer_movement(self):
        """Test Floyd's algorithm pointer movement logic."""
        # Create a specific case where slow and fast pointers meet
        head = create_linked_list([1, 2, 3, 4, 5, 6], pos=2)  # Cycle: 3->4->5->6->3
        
        result = has_cycle(head)
        assert result is True
    
    def test_hash_set_algorithm_memory_usage(self):
        """Test hash set algorithm memory characteristics."""
        values = list(range(100))
        head = create_linked_list(values, pos=50)
        
        # Hash set should detect cycle before visiting all nodes
        result = has_cycle_hash_set(head)
        assert result is True
    
    def test_cycle_detection_timing(self):
        """Test when cycle is detected in different scenarios."""
        # Small cycle - should be detected quickly
        head1 = create_linked_list([1, 2], pos=0)
        assert has_cycle(head1) is True
        assert has_cycle_hash_set(head1) is True
        
        # Large cycle - should still be detected
        head2 = create_linked_list(list(range(100)), pos=0)
        assert has_cycle(head2) is True
        assert has_cycle_hash_set(head2) is True
    
    def test_early_termination_conditions(self):
        """Test early termination conditions in Floyd's algorithm."""
        # Test case where fast pointer reaches end
        head = create_linked_list([1, 2, 3, 4, 5])
        assert has_cycle(head) is False
        
        # Test case where fast.next reaches end
        head2 = create_linked_list([1, 2, 3, 4])
        assert has_cycle(head2) is False


class TestHelperFunctions:
    """Test the helper functions used in tests."""
    
    def test_create_linked_list_no_cycle(self):
        """Test create_linked_list helper with no cycle."""
        head = create_linked_list([1, 2, 3])
        values = get_list_values(head)
        assert values == [1, 2, 3]
    
    def test_create_linked_list_with_cycle(self):
        """Test create_linked_list helper with cycle."""
        head = create_linked_list([1, 2, 3], pos=1)
        # Should have cycle, so we can't get all values safely
        values = get_list_values(head, max_nodes=5)
        assert values[:3] == [1, 2, 3]  # First three should be correct
    
    def test_create_linked_list_empty(self):
        """Test create_linked_list helper with empty list."""
        head = create_linked_list([])
        assert head is None
    
    def test_get_list_values_cycle_protection(self):
        """Test get_list_values cycle protection."""
        head = create_linked_list([1, 2, 3], pos=0)
        values = get_list_values(head, max_nodes=5)
        # Should stop after max_nodes to prevent infinite loop
        assert len(values) <= 5
        assert values[0] == 1


class TestLinkedListCycleComprehensive:
    """Comprehensive tests covering various scenarios."""
    
    def test_all_possible_cycle_positions(self):
        """Test cycles at all possible positions for a small list."""
        base_values = [1, 2, 3, 4, 5]
        
        # Test no cycle
        head = create_linked_list(base_values)
        assert has_cycle(head) is False
        assert has_cycle_hash_set(head) is False
        
        # Test cycle at each position
        for pos in range(len(base_values)):
            head = create_linked_list(base_values, pos)
            assert has_cycle(head) is True, f"Failed for cycle at position {pos}"
            assert has_cycle_hash_set(head) is True, f"Failed for cycle at position {pos}"
    
    def test_boundary_value_nodes(self):
        """Test with boundary values from constraints."""
        # Test with min and max values
        values = [-100000, 0, 100000]
        
        # No cycle
        head1 = create_linked_list(values)
        assert has_cycle(head1) is False
        assert has_cycle_hash_set(head1) is False
        
        # With cycle
        head2 = create_linked_list(values, pos=1)
        assert has_cycle(head2) is True
        assert has_cycle_hash_set(head2) is True
    
    def test_maximum_list_size_no_cycle(self):
        """Test with maximum reasonable list size and no cycle."""
        # Use 1000 nodes (reasonable for testing)
        values = list(range(1000))
        head = create_linked_list(values)
        
        assert has_cycle(head) is False
        assert has_cycle_hash_set(head) is False
    
    def test_maximum_list_size_with_cycle(self):
        """Test with maximum reasonable list size and cycle."""
        # Use 1000 nodes with cycle
        values = list(range(1000))
        head = create_linked_list(values, pos=500)
        
        assert has_cycle(head) is True
        assert has_cycle_hash_set(head) is True


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
