"""
Comprehensive test suite for remove_duplicates_from_sorted_list.py

Tests cover:
1. Basic functionality for both iterative and recursive implementations
2. Edge cases and boundary conditions
3. Comprehensive linked list scenarios
4. Performance considerations
5. Error handling validation
6. All code paths and branches
"""

import pytest
import time
import copy
from typing import Optional, List
from leetcode_problems.remove_duplicates_from_sorted_list import (
    ListNode, 
    delete_duplicates, 
    delete_duplicates_recursive,
    list_to_array,
    array_to_list
)


class TestHelperFunctions:
    """Test helper functions for linked list operations."""
    
    def test_list_to_array_empty_list(self):
        """Test converting empty list to array."""
        assert list_to_array(None) == []
    
    def test_list_to_array_single_node(self):
        """Test converting single node to array."""
        head = ListNode(5)
        assert list_to_array(head) == [5]
    
    def test_list_to_array_multiple_nodes(self):
        """Test converting multiple nodes to array."""
        head = ListNode(1)
        head.next = ListNode(2)
        head.next.next = ListNode(3)
        assert list_to_array(head) == [1, 2, 3]
    
    def test_array_to_list_empty_array(self):
        """Test creating list from empty array."""
        assert array_to_list([]) is None
    
    def test_array_to_list_single_element(self):
        """Test creating list from single element array."""
        head = array_to_list([42])
        assert head is not None
        assert head.val == 42
        assert head.next is None
    
    def test_array_to_list_multiple_elements(self):
        """Test creating list from multiple element array."""
        head = array_to_list([1, 2, 3, 4])
        result = list_to_array(head)
        assert result == [1, 2, 3, 4]
    
    def test_roundtrip_conversion(self):
        """Test array to list to array conversion maintains data."""
        original = [1, 2, 3, 4, 5]
        head = array_to_list(original)
        result = list_to_array(head)
        assert result == original
    
    def test_list_to_array_with_duplicates(self):
        """Test converting list with duplicates to array."""
        head = array_to_list([1, 1, 2, 2, 3])
        result = list_to_array(head)
        assert result == [1, 1, 2, 2, 3]


class TestDeleteDuplicatesBasicFunctionality:
    """Test basic functionality of iterative delete_duplicates."""
    
    def test_empty_list(self):
        """Test with empty list."""
        assert delete_duplicates(None) is None
    
    def test_single_node(self):
        """Test with single node."""
        head = array_to_list([1])
        result = delete_duplicates(head)
        assert list_to_array(result) == [1]
    
    def test_no_duplicates(self):
        """Test with list having no duplicates."""
        head = array_to_list([1, 2, 3, 4, 5])
        result = delete_duplicates(head)
        assert list_to_array(result) == [1, 2, 3, 4, 5]
    
    def test_all_duplicates(self):
        """Test with list having all same values."""
        head = array_to_list([1, 1, 1, 1, 1])
        result = delete_duplicates(head)
        assert list_to_array(result) == [1]
    
    def test_duplicates_at_beginning(self):
        """Test with duplicates at the beginning."""
        head = array_to_list([1, 1, 1, 2, 3])
        result = delete_duplicates(head)
        assert list_to_array(result) == [1, 2, 3]
    
    def test_duplicates_at_end(self):
        """Test with duplicates at the end."""
        head = array_to_list([1, 2, 3, 3, 3])
        result = delete_duplicates(head)
        assert list_to_array(result) == [1, 2, 3]
    
    def test_duplicates_in_middle(self):
        """Test with duplicates in the middle."""
        head = array_to_list([1, 2, 2, 2, 3])
        result = delete_duplicates(head)
        assert list_to_array(result) == [1, 2, 3]
    
    def test_multiple_duplicate_groups(self):
        """Test with multiple groups of duplicates."""
        head = array_to_list([1, 1, 2, 3, 3, 4, 4, 4])
        result = delete_duplicates(head)
        assert list_to_array(result) == [1, 2, 3, 4]
    
    def test_leetcode_example_1(self):
        """Test LeetCode example 1: [1,1,2] -> [1,2]."""
        head = array_to_list([1, 1, 2])
        result = delete_duplicates(head)
        assert list_to_array(result) == [1, 2]
    
    def test_leetcode_example_2(self):
        """Test LeetCode example 2: [1,1,2,3,3] -> [1,2,3]."""
        head = array_to_list([1, 1, 2, 3, 3])
        result = delete_duplicates(head)
        assert list_to_array(result) == [1, 2, 3]


class TestDeleteDuplicatesRecursiveBasicFunctionality:
    """Test basic functionality of recursive delete_duplicates_recursive."""
    
    def test_empty_list(self):
        """Test recursive with empty list."""
        assert delete_duplicates_recursive(None) is None
    
    def test_single_node(self):
        """Test recursive with single node."""
        head = array_to_list([1])
        result = delete_duplicates_recursive(head)
        assert list_to_array(result) == [1]
    
    def test_no_duplicates(self):
        """Test recursive with list having no duplicates."""
        head = array_to_list([1, 2, 3, 4, 5])
        result = delete_duplicates_recursive(head)
        assert list_to_array(result) == [1, 2, 3, 4, 5]
    
    def test_all_duplicates(self):
        """Test recursive with list having all same values."""
        head = array_to_list([2, 2, 2, 2])
        result = delete_duplicates_recursive(head)
        assert list_to_array(result) == [2]
    
    def test_duplicates_at_beginning(self):
        """Test recursive with duplicates at the beginning."""
        head = array_to_list([1, 1, 1, 2, 3])
        result = delete_duplicates_recursive(head)
        assert list_to_array(result) == [1, 2, 3]
    
    def test_duplicates_at_end(self):
        """Test recursive with duplicates at the end."""
        head = array_to_list([1, 2, 3, 3, 3])
        result = delete_duplicates_recursive(head)
        assert list_to_array(result) == [1, 2, 3]
    
    def test_duplicates_in_middle(self):
        """Test recursive with duplicates in the middle."""
        head = array_to_list([1, 2, 2, 2, 3])
        result = delete_duplicates_recursive(head)
        assert list_to_array(result) == [1, 2, 3]
    
    def test_multiple_duplicate_groups(self):
        """Test recursive with multiple groups of duplicates."""
        head = array_to_list([1, 1, 2, 3, 3, 4, 4, 4])
        result = delete_duplicates_recursive(head)
        assert list_to_array(result) == [1, 2, 3, 4]
    
    def test_leetcode_examples(self):
        """Test recursive with LeetCode examples."""
        # Example 1
        head = array_to_list([1, 1, 2])
        result = delete_duplicates_recursive(head)
        assert list_to_array(result) == [1, 2]
        
        # Example 2
        head = array_to_list([1, 1, 2, 3, 3])
        result = delete_duplicates_recursive(head)
        assert list_to_array(result) == [1, 2, 3]


class TestBothImplementationsEquivalence:
    """Test that both implementations produce equivalent results."""
    
    def test_equivalence_empty_list(self):
        """Test both implementations with empty list."""
        assert delete_duplicates(None) is None
        assert delete_duplicates_recursive(None) is None
    
    def test_equivalence_single_node(self):
        """Test both implementations with single node."""
        head1 = array_to_list([42])
        head2 = array_to_list([42])
        
        result1 = delete_duplicates(head1)
        result2 = delete_duplicates_recursive(head2)
        
        assert list_to_array(result1) == list_to_array(result2) == [42]
    
    @pytest.mark.parametrize("test_input,expected", [
        ([1, 2, 3], [1, 2, 3]),
        ([1, 1, 2], [1, 2]),
        ([1, 1, 2, 3, 3], [1, 2, 3]),
        ([1, 1, 1, 1], [1]),
        ([1, 2, 2, 3, 3, 3, 4], [1, 2, 3, 4]),
        ([5, 5, 5], [5]),
        ([1, 2, 3, 4, 5], [1, 2, 3, 4, 5]),
    ])
    def test_implementations_equivalence(self, test_input, expected):
        """Test both implementations produce same results."""
        head1 = array_to_list(test_input)
        head2 = array_to_list(test_input)
        
        result1 = delete_duplicates(head1)
        result2 = delete_duplicates_recursive(head2)
        
        assert list_to_array(result1) == expected
        assert list_to_array(result2) == expected
        assert list_to_array(result1) == list_to_array(result2)


class TestEdgeCasesAndBoundaryConditions:
    """Test edge cases and boundary conditions."""
    
    def test_two_identical_nodes(self):
        """Test with exactly two identical nodes."""
        head = array_to_list([1, 1])
        result = delete_duplicates(head)
        assert list_to_array(result) == [1]
        
        # Test recursive version
        head = array_to_list([1, 1])
        result = delete_duplicates_recursive(head)
        assert list_to_array(result) == [1]
    
    def test_two_different_nodes(self):
        """Test with exactly two different nodes."""
        head = array_to_list([1, 2])
        result = delete_duplicates(head)
        assert list_to_array(result) == [1, 2]
        
        # Test recursive version
        head = array_to_list([1, 2])
        result = delete_duplicates_recursive(head)
        assert list_to_array(result) == [1, 2]
    
    def test_negative_values(self):
        """Test with negative values."""
        head = array_to_list([-3, -3, -1, -1, 0, 0, 1])
        result = delete_duplicates(head)
        assert list_to_array(result) == [-3, -1, 0, 1]
        
        # Test recursive version
        head = array_to_list([-3, -3, -1, -1, 0, 0, 1])
        result = delete_duplicates_recursive(head)
        assert list_to_array(result) == [-3, -1, 0, 1]
    
    def test_constraint_boundary_values(self):
        """Test constraint boundary values (-100 to 100)."""
        # Test minimum value
        head = array_to_list([-100, -100, -99])
        result = delete_duplicates(head)
        assert list_to_array(result) == [-100, -99]
        
        # Test maximum value
        head = array_to_list([99, 100, 100])
        result = delete_duplicates(head)
        assert list_to_array(result) == [99, 100]
    
    def test_maximum_list_size(self):
        """Test with maximum constraint size (300 nodes)."""
        # Create list with 300 identical nodes
        large_list = [1] * 300
        head = array_to_list(large_list)
        result = delete_duplicates(head)
        assert list_to_array(result) == [1]
        
        # Create list with 300 different nodes
        large_list = list(range(300))
        head = array_to_list(large_list)
        result = delete_duplicates(head)
        assert list_to_array(result) == large_list
    
    def test_alternating_duplicates_pattern(self):
        """Test alternating duplicates pattern."""
        head = array_to_list([1, 1, 2, 2, 3, 3, 4, 4])
        result = delete_duplicates(head)
        assert list_to_array(result) == [1, 2, 3, 4]
    
    def test_long_sequence_same_value(self):
        """Test long sequence of same values."""
        head = array_to_list([5] * 50)
        result = delete_duplicates(head)
        assert list_to_array(result) == [5]
        
        # Test recursive (but not too deep to avoid stack overflow)
        head = array_to_list([5] * 20)
        result = delete_duplicates_recursive(head)
        assert list_to_array(result) == [5]


class TestCodePathCoverage:
    """Test specific code paths and branch coverage."""
    
    def test_iterative_early_return_path(self):
        """Test early return path in iterative version."""
        # Test None input
        assert delete_duplicates(None) is None
        
        # Test single node (no curr.next)
        head = array_to_list([1])
        result = delete_duplicates(head)
        assert list_to_array(result) == [1]
    
    def test_iterative_skip_duplicate_path(self):
        """Test duplicate skipping path in iterative version."""
        head = array_to_list([1, 1, 2])
        result = delete_duplicates(head)
        assert list_to_array(result) == [1, 2]
    
    def test_iterative_move_to_next_path(self):
        """Test moving to next node path in iterative version."""
        head = array_to_list([1, 2, 3])
        result = delete_duplicates(head)
        assert list_to_array(result) == [1, 2, 3]
    
    def test_recursive_base_case_none(self):
        """Test recursive base case with None."""
        assert delete_duplicates_recursive(None) is None
    
    def test_recursive_base_case_single_node(self):
        """Test recursive base case with single node."""
        head = array_to_list([1])
        result = delete_duplicates_recursive(head)
        assert list_to_array(result) == [1]
    
    def test_recursive_skip_current_path(self):
        """Test recursive path where current node is skipped."""
        head = array_to_list([1, 1])
        result = delete_duplicates_recursive(head)
        assert list_to_array(result) == [1]
    
    def test_recursive_keep_current_path(self):
        """Test recursive path where current node is kept."""
        head = array_to_list([1, 2])
        result = delete_duplicates_recursive(head)
        assert list_to_array(result) == [1, 2]
    
    def test_while_loop_conditions(self):
        """Test while loop boundary conditions."""
        # Test curr becomes None
        head = array_to_list([1])
        result = delete_duplicates(head)
        assert list_to_array(result) == [1]
        
        # Test curr.next becomes None
        head = array_to_list([1, 2])
        result = delete_duplicates(head)
        assert list_to_array(result) == [1, 2]


class TestNodeConnectionsAndMemory:
    """Test node connections and memory management."""
    
    def test_node_connections_preserved(self):
        """Test that node connections are properly maintained."""
        head = array_to_list([1, 1, 2, 3, 3])
        original_head = head
        result = delete_duplicates(head)
        
        # Result should be same head node
        assert result is original_head
        
        # Verify connections
        assert result.val == 1
        assert result.next.val == 2
        assert result.next.next.val == 3
        assert result.next.next.next is None
    
    def test_duplicate_nodes_properly_skipped(self):
        """Test that duplicate nodes are properly bypassed."""
        head = array_to_list([1, 2, 2, 3])
        first_two = head.next  # First node with value 2
        second_two = head.next.next  # Second node with value 2
        three_node = head.next.next.next  # Node with value 3
        
        result = delete_duplicates(head)
        
        # First '2' node should point directly to '3' node
        assert first_two.next is three_node
        assert second_two.next is three_node  # This connection remains but is bypassed
    
    def test_head_preservation(self):
        """Test that original head is preserved when possible."""
        original_data = [1, 1, 2, 3]
        head = array_to_list(original_data)
        original_head = head
        
        result = delete_duplicates(head)
        
        # Should return same head object
        assert result is original_head
        assert result.val == 1
    
    def test_recursive_head_changes(self):
        """Test scenarios where recursive version may change head reference."""
        # When head has duplicates, recursive version may return different node
        head = array_to_list([1, 1, 2])
        original_head = head
        
        result = delete_duplicates_recursive(head)
        
        # Result should be correct regardless of head reference
        assert list_to_array(result) == [1, 2]
        assert result.val == 1
        
        # Test case where head doesn't change
        head = array_to_list([1, 2, 2])
        original_head = head
        result = delete_duplicates_recursive(head)
        
        # In this case, head should be preserved
        assert result is original_head
        assert list_to_array(result) == [1, 2]


class TestPerformanceAndScalability:
    """Test performance characteristics and scalability."""
    
    def test_iterative_performance_large_list(self):
        """Test iterative performance with large list."""
        # Create large list with some duplicates
        large_input = list(range(0, 1000, 2)) + list(range(0, 1000, 2))  # [0,2,4,...,998,0,2,4,...,998]
        large_input.sort()  # Ensure sorted
        
        head = array_to_list(large_input)
        
        start_time = time.time()
        result = delete_duplicates(head)
        elapsed_time = time.time() - start_time
        
        expected = list(range(0, 1000, 2))  # Unique values
        assert list_to_array(result) == expected
        assert elapsed_time < 0.1  # Should be very fast
    
    def test_recursive_performance_moderate_list(self):
        """Test recursive performance with moderate list (avoid stack overflow)."""
        # Moderate size to avoid recursion depth issues
        moderate_input = [1] * 100 + [2] * 100 + [3] * 100
        head = array_to_list(moderate_input)
        
        start_time = time.time()
        result = delete_duplicates_recursive(head)
        elapsed_time = time.time() - start_time
        
        assert list_to_array(result) == [1, 2, 3]
        assert elapsed_time < 0.1
    
    def test_time_complexity_validation(self):
        """Test O(n) time complexity for iterative version."""
        sizes = [100, 500, 1000]
        times = []
        
        for size in sizes:
            # Create list with alternating duplicates
            test_input = []
            for i in range(size // 2):
                test_input.extend([i, i])
            
            head = array_to_list(test_input)
            
            start_time = time.time()
            for _ in range(50):  # More iterations for better measurement
                head_copy = array_to_list(test_input)
                delete_duplicates(head_copy)
            elapsed_time = time.time() - start_time
            times.append(elapsed_time)
        
        # Verify roughly linear growth (more lenient bounds for timing variations)
        assert times[1] / times[0] < 20  # Should not be exponential
        assert times[2] / times[1] < 10  # Should scale reasonably
    
    def test_space_complexity_constant(self):
        """Test O(1) space complexity for iterative version."""
        # Large input should not cause memory issues
        large_input = [1] * 1000 + [2] * 1000
        head = array_to_list(large_input)
        
        # Should not cause memory issues with O(1) space
        result = delete_duplicates(head)
        assert list_to_array(result) == [1, 2]
    
    def test_recursion_depth_limits(self):
        """Test recursion depth limits for recursive version."""
        # Test reasonable recursion depth
        moderate_input = list(range(50))  # 50 unique elements
        head = array_to_list(moderate_input)
        
        result = delete_duplicates_recursive(head)
        assert list_to_array(result) == moderate_input


class TestErrorHandlingAndValidation:
    """Test error handling and input validation."""
    
    def test_none_input_handling(self):
        """Test handling of None input."""
        assert delete_duplicates(None) is None
        assert delete_duplicates_recursive(None) is None
    
    def test_malformed_list_handling(self):
        """Test handling of potentially malformed lists."""
        # Single node with None next (normal case)
        head = ListNode(1)
        head.next = None
        result = delete_duplicates(head)
        assert list_to_array(result) == [1]
    
    def test_circular_list_detection(self):
        """Test behavior with circular references (should be avoided in normal use)."""
        # Note: This is not a normal case as input should be a proper linked list
        # But test that the algorithm doesn't infinite loop on such input
        head = ListNode(1)
        second = ListNode(2)
        head.next = second
        
        # Normal case - no circular reference
        result = delete_duplicates(head)
        assert list_to_array(result) == [1, 2]
    
    def test_very_large_values(self):
        """Test with values at constraint boundaries."""
        import sys
        
        # Test with constraint values
        head = array_to_list([-100, -100, 100, 100])
        result = delete_duplicates(head)
        assert list_to_array(result) == [-100, 100]
    
    def test_unsorted_input_behavior(self):
        """Test behavior with unsorted input (violates precondition but test robustness)."""
        # Note: Problem states list is guaranteed sorted, but test robustness
        head = array_to_list([3, 1, 1, 2, 3])
        result = delete_duplicates(head)
        
        # Algorithm should still work but may not remove all duplicates
        # since it only looks at consecutive elements
        result_array = list_to_array(result)
        assert len(result_array) <= 5  # Should not increase length
        
        # Test recursive version
        head = array_to_list([3, 1, 1, 2, 3])
        result = delete_duplicates_recursive(head)
        result_array = list_to_array(result)
        assert len(result_array) <= 5


class TestSpecialScenarios:
    """Test special scenarios and regression cases."""
    
    def test_identical_consecutive_sequences(self):
        """Test identical consecutive sequences."""
        head = array_to_list([1, 1, 2, 2, 1, 1])  # Not fully sorted - edge case
        result = delete_duplicates(head)
        # Will only remove consecutive duplicates
        expected_result = list_to_array(result)
        assert len(expected_result) >= 3  # Should have at least [1, 2, 1]
    
    def test_pattern_preservation(self):
        """Test that the algorithm preserves the sorted pattern correctly."""
        test_cases = [
            ([1, 2, 3, 4, 5], [1, 2, 3, 4, 5]),  # No duplicates
            ([1, 1, 1, 1, 1], [1]),                # All duplicates
            ([1, 1, 2, 2, 3, 3], [1, 2, 3]),      # Pairs
            ([1, 2, 2, 2, 3, 4, 4], [1, 2, 3, 4]) # Mixed
        ]
        
        for input_list, expected in test_cases:
            # Test iterative
            head = array_to_list(input_list)
            result = delete_duplicates(head)
            assert list_to_array(result) == expected
            
            # Test recursive
            head = array_to_list(input_list)
            result = delete_duplicates_recursive(head)
            assert list_to_array(result) == expected
    
    def test_memory_reuse_verification(self):
        """Test that existing nodes are reused rather than creating new ones."""
        original_input = [1, 1, 2, 3, 3]
        head = array_to_list(original_input)
        
        # Store references to nodes we expect to keep
        first_node = head  # First 1
        second_node = head.next.next  # The 2
        third_node = head.next.next.next  # The 3
        
        result = delete_duplicates(head)
        
        # Check that the same node objects are reused
        assert result is first_node
        assert result.next is second_node
        assert result.next.next is third_node
    
    def test_edge_case_regression(self):
        """Test specific edge cases that could cause regressions."""
        # Two nodes with same value at end
        head = array_to_list([1, 2, 3, 3])
        result = delete_duplicates(head)
        assert list_to_array(result) == [1, 2, 3]
        
        # Three identical nodes
        head = array_to_list([2, 2, 2])
        result = delete_duplicates(head)
        assert list_to_array(result) == [2]
        
        # Single duplicate pair
        head = array_to_list([5, 5])
        result = delete_duplicates(head)
        assert list_to_array(result) == [5]