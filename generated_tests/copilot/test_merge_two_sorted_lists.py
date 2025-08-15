"""
Comprehensive pytest unit tests for merge_two_sorted_lists.py

Tests cover:
- All three merge algorithms: iterative, recursive, in-place
- ListNode class functionality
- Edge cases: empty lists, single nodes, None inputs
- Boundary conditions: duplicate values, negative numbers, constraint limits
- Performance considerations for different algorithm approaches
- Error handling validation
- Correctness verification across all implementations
"""

import pytest
import time
from typing import List, Optional
from leetcode_problems.merge_two_sorted_lists import (
    ListNode,
    merge_two_lists,
    merge_two_lists_recursive,
    merge_two_lists_in_place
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
    """Helper function to convert linked list to Python list for easy comparison."""
    result = []
    current = head
    
    while current:
        result.append(current.val)
        current = current.next
    
    return result


class TestListNode:
    """Test the ListNode class functionality."""
    
    def test_listnode_creation_default(self):
        """Test default ListNode creation."""
        node = ListNode()
        assert node.val == 0
        assert node.next is None
    
    def test_listnode_creation_with_value(self):
        """Test ListNode creation with specific value."""
        node = ListNode(42)
        assert node.val == 42
        assert node.next is None
    
    def test_listnode_creation_with_next(self):
        """Test ListNode creation with value and next pointer."""
        next_node = ListNode(2)
        node = ListNode(1, next_node)
        assert node.val == 1
        assert node.next == next_node
        assert node.next.val == 2
    
    def test_listnode_negative_value(self):
        """Test ListNode creation with negative value."""
        node = ListNode(-100)
        assert node.val == -100
        assert node.next is None
    
    def test_listnode_boundary_values(self):
        """Test ListNode with constraint boundary values."""
        # Test minimum constraint value
        min_node = ListNode(-100)
        assert min_node.val == -100
        
        # Test maximum constraint value
        max_node = ListNode(100)
        assert max_node.val == 100


class TestHelperFunctions:
    """Test helper functions for creating and converting linked lists."""
    
    def test_create_linked_list_empty(self):
        """Test creating linked list from empty list."""
        result = create_linked_list([])
        assert result is None
    
    def test_create_linked_list_single_element(self):
        """Test creating linked list with single element."""
        result = create_linked_list([42])
        assert result.val == 42
        assert result.next is None
    
    def test_create_linked_list_multiple_elements(self):
        """Test creating linked list with multiple elements."""
        result = create_linked_list([1, 2, 3, 4, 5])
        values = linked_list_to_list(result)
        assert values == [1, 2, 3, 4, 5]
    
    def test_create_linked_list_negative_values(self):
        """Test creating linked list with negative values."""
        result = create_linked_list([-5, -3, -1, 0, 2])
        values = linked_list_to_list(result)
        assert values == [-5, -3, -1, 0, 2]
    
    def test_linked_list_to_list_empty(self):
        """Test converting empty linked list to list."""
        result = linked_list_to_list(None)
        assert result == []
    
    def test_linked_list_to_list_single_element(self):
        """Test converting single element linked list to list."""
        node = ListNode(42)
        result = linked_list_to_list(node)
        assert result == [42]
    
    def test_linked_list_to_list_multiple_elements(self):
        """Test converting multiple element linked list to list."""
        head = create_linked_list([1, 3, 5, 7, 9])
        result = linked_list_to_list(head)
        assert result == [1, 3, 5, 7, 9]


class TestMergeTwoListsIterative:
    """Test the iterative implementation (main function)."""
    
    def test_merge_both_empty_lists(self):
        """Test merging two empty lists."""
        result = merge_two_lists(None, None)
        assert result is None
    
    def test_merge_first_empty_second_non_empty(self):
        """Test merging empty first list with non-empty second list."""
        list2 = create_linked_list([1, 3, 5])
        result = merge_two_lists(None, list2)
        assert linked_list_to_list(result) == [1, 3, 5]
    
    def test_merge_first_non_empty_second_empty(self):
        """Test merging non-empty first list with empty second list."""
        list1 = create_linked_list([2, 4, 6])
        result = merge_two_lists(list1, None)
        assert linked_list_to_list(result) == [2, 4, 6]
    
    def test_merge_single_element_lists(self):
        """Test merging two single-element lists."""
        list1 = create_linked_list([1])
        list2 = create_linked_list([2])
        result = merge_two_lists(list1, list2)
        assert linked_list_to_list(result) == [1, 2]
    
    def test_merge_single_element_lists_reverse_order(self):
        """Test merging single-element lists in reverse order."""
        list1 = create_linked_list([3])
        list2 = create_linked_list([1])
        result = merge_two_lists(list1, list2)
        assert linked_list_to_list(result) == [1, 3]
    
    def test_merge_basic_example_from_problem(self):
        """Test the basic example from problem statement."""
        list1 = create_linked_list([1, 2, 4])
        list2 = create_linked_list([1, 3, 4])
        result = merge_two_lists(list1, list2)
        assert linked_list_to_list(result) == [1, 1, 2, 3, 4, 4]
    
    def test_merge_different_length_lists(self):
        """Test merging lists of different lengths."""
        list1 = create_linked_list([1, 5, 9])
        list2 = create_linked_list([2, 3, 4, 6, 7, 8])
        result = merge_two_lists(list1, list2)
        assert linked_list_to_list(result) == [1, 2, 3, 4, 5, 6, 7, 8, 9]
    
    def test_merge_first_list_all_smaller(self):
        """Test when all elements in first list are smaller than second."""
        list1 = create_linked_list([1, 2, 3])
        list2 = create_linked_list([4, 5, 6])
        result = merge_two_lists(list1, list2)
        assert linked_list_to_list(result) == [1, 2, 3, 4, 5, 6]
    
    def test_merge_second_list_all_smaller(self):
        """Test when all elements in second list are smaller than first."""
        list1 = create_linked_list([4, 5, 6])
        list2 = create_linked_list([1, 2, 3])
        result = merge_two_lists(list1, list2)
        assert linked_list_to_list(result) == [1, 2, 3, 4, 5, 6]
    
    def test_merge_with_negative_numbers(self):
        """Test merging lists with negative numbers."""
        list1 = create_linked_list([-5, -1, 1])
        list2 = create_linked_list([-3, 0, 2])
        result = merge_two_lists(list1, list2)
        assert linked_list_to_list(result) == [-5, -3, -1, 0, 1, 2]
    
    def test_merge_with_duplicate_values(self):
        """Test merging lists with duplicate values."""
        list1 = create_linked_list([1, 1, 3, 3])
        list2 = create_linked_list([2, 2, 3, 4])
        result = merge_two_lists(list1, list2)
        assert linked_list_to_list(result) == [1, 1, 2, 2, 3, 3, 3, 4]
    
    def test_merge_all_identical_values(self):
        """Test merging lists where all values are identical."""
        list1 = create_linked_list([5, 5, 5])
        list2 = create_linked_list([5, 5])
        result = merge_two_lists(list1, list2)
        assert linked_list_to_list(result) == [5, 5, 5, 5, 5]
    
    def test_merge_constraint_boundary_values(self):
        """Test merging with constraint boundary values."""
        list1 = create_linked_list([-100, -50, 0])
        list2 = create_linked_list([50, 100])
        result = merge_two_lists(list1, list2)
        assert linked_list_to_list(result) == [-100, -50, 0, 50, 100]
    
    def test_merge_maximum_length_lists(self):
        """Test merging lists at maximum constraint length."""
        # Create lists with 25 elements each (total 50, at constraint limit)
        list1_vals = list(range(0, 50, 2))  # Even numbers 0 to 48
        list2_vals = list(range(1, 50, 2))  # Odd numbers 1 to 49
        
        list1 = create_linked_list(list1_vals)
        list2 = create_linked_list(list2_vals)
        result = merge_two_lists(list1, list2)
        
        expected = sorted(list1_vals + list2_vals)
        assert linked_list_to_list(result) == expected


class TestMergeTwoListsRecursive:
    """Test the recursive implementation."""
    
    def test_recursive_both_empty_lists(self):
        """Test recursive merge with both empty lists."""
        result = merge_two_lists_recursive(None, None)
        assert result is None
    
    def test_recursive_first_empty_second_non_empty(self):
        """Test recursive merge with empty first list."""
        list2 = create_linked_list([1, 3, 5])
        result = merge_two_lists_recursive(None, list2)
        assert linked_list_to_list(result) == [1, 3, 5]
    
    def test_recursive_first_non_empty_second_empty(self):
        """Test recursive merge with empty second list."""
        list1 = create_linked_list([2, 4, 6])
        result = merge_two_lists_recursive(list1, None)
        assert linked_list_to_list(result) == [2, 4, 6]
    
    def test_recursive_basic_example(self):
        """Test recursive merge with basic example."""
        list1 = create_linked_list([1, 2, 4])
        list2 = create_linked_list([1, 3, 4])
        result = merge_two_lists_recursive(list1, list2)
        assert linked_list_to_list(result) == [1, 1, 2, 3, 4, 4]
    
    def test_recursive_single_elements(self):
        """Test recursive merge with single elements."""
        list1 = create_linked_list([1])
        list2 = create_linked_list([2])
        result = merge_two_lists_recursive(list1, list2)
        assert linked_list_to_list(result) == [1, 2]
    
    def test_recursive_different_lengths(self):
        """Test recursive merge with different length lists."""
        list1 = create_linked_list([1, 5])
        list2 = create_linked_list([2, 3, 4, 6])
        result = merge_two_lists_recursive(list1, list2)
        assert linked_list_to_list(result) == [1, 2, 3, 4, 5, 6]
    
    def test_recursive_with_negatives(self):
        """Test recursive merge with negative values."""
        list1 = create_linked_list([-2, 0, 2])
        list2 = create_linked_list([-1, 1])
        result = merge_two_lists_recursive(list1, list2)
        assert linked_list_to_list(result) == [-2, -1, 0, 1, 2]
    
    def test_recursive_deep_recursion_limit(self):
        """Test recursive implementation with moderately deep recursion."""
        # Create two lists that will cause alternating recursion
        list1_vals = list(range(0, 20, 2))  # Even numbers 0 to 18
        list2_vals = list(range(1, 20, 2))  # Odd numbers 1 to 19
        
        list1 = create_linked_list(list1_vals)
        list2 = create_linked_list(list2_vals)
        result = merge_two_lists_recursive(list1, list2)
        
        expected = sorted(list1_vals + list2_vals)
        assert linked_list_to_list(result) == expected


class TestMergeTwoListsInPlace:
    """Test the in-place implementation."""
    
    def test_in_place_both_empty_lists(self):
        """Test in-place merge with both empty lists."""
        result = merge_two_lists_in_place(None, None)
        assert result is None
    
    def test_in_place_first_empty_second_non_empty(self):
        """Test in-place merge with empty first list."""
        list2 = create_linked_list([1, 3, 5])
        result = merge_two_lists_in_place(None, list2)
        assert linked_list_to_list(result) == [1, 3, 5]
    
    def test_in_place_first_non_empty_second_empty(self):
        """Test in-place merge with empty second list."""
        list1 = create_linked_list([2, 4, 6])
        result = merge_two_lists_in_place(list1, None)
        assert linked_list_to_list(result) == [2, 4, 6]
    
    def test_in_place_basic_example(self):
        """Test in-place merge with basic example."""
        list1 = create_linked_list([1, 2, 4])
        list2 = create_linked_list([1, 3, 4])
        result = merge_two_lists_in_place(list1, list2)
        assert linked_list_to_list(result) == [1, 1, 2, 3, 4, 4]
    
    def test_in_place_swap_lists_when_needed(self):
        """Test in-place merge when lists need to be swapped."""
        list1 = create_linked_list([3, 5, 7])
        list2 = create_linked_list([1, 2, 4])
        result = merge_two_lists_in_place(list1, list2)
        assert linked_list_to_list(result) == [1, 2, 3, 4, 5, 7]
    
    def test_in_place_single_elements(self):
        """Test in-place merge with single elements."""
        list1 = create_linked_list([2])
        list2 = create_linked_list([1])
        result = merge_two_lists_in_place(list1, list2)
        assert linked_list_to_list(result) == [1, 2]
    
    def test_in_place_interleaved_values(self):
        """Test in-place merge with interleaved values."""
        list1 = create_linked_list([1, 3, 5, 7])
        list2 = create_linked_list([2, 4, 6, 8])
        result = merge_two_lists_in_place(list1, list2)
        assert linked_list_to_list(result) == [1, 2, 3, 4, 5, 6, 7, 8]
    
    def test_in_place_all_second_list_smaller(self):
        """Test in-place merge when second list elements are all smaller."""
        list1 = create_linked_list([5, 6, 7])
        list2 = create_linked_list([1, 2, 3])
        result = merge_two_lists_in_place(list1, list2)
        assert linked_list_to_list(result) == [1, 2, 3, 5, 6, 7]
    
    def test_in_place_complex_interleaving(self):
        """Test in-place merge with complex interleaving pattern."""
        list1 = create_linked_list([1, 4, 6, 9, 10])
        list2 = create_linked_list([2, 3, 5, 7, 8, 11])
        result = merge_two_lists_in_place(list1, list2)
        assert linked_list_to_list(result) == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]


class TestAlgorithmConsistency:
    """Test that all three algorithms produce consistent results."""
    
    @pytest.mark.parametrize("test_input", [
        # Edge cases
        ([], []),
        ([1], []),
        ([], [2]),
        ([1], [2]),
        ([2], [1]),
        
        # Basic cases
        ([1, 2, 4], [1, 3, 4]),
        ([1, 3, 5], [2, 4, 6]),
        ([1, 2, 3], [4, 5, 6]),
        ([4, 5, 6], [1, 2, 3]),
        
        # With negatives
        ([-5, -1, 1], [-3, 0, 2]),
        ([-100, -50], [0, 50, 100]),
        
        # With duplicates
        ([1, 1, 3], [2, 3, 3]),
        ([5, 5, 5], [5, 5]),
        
        # Different lengths
        ([1], [2, 3, 4, 5, 6]),
        ([1, 7, 8, 9], [2]),
        ([1, 3, 5, 7, 9], [2, 4, 6, 8]),
    ])
    def test_all_algorithms_produce_same_result(self, test_input):
        """Test that all three algorithms produce identical results."""
        list1_vals, list2_vals = test_input
        
        # Create fresh linked lists for each algorithm
        def create_test_lists():
            list1 = create_linked_list(list1_vals) if list1_vals else None
            list2 = create_linked_list(list2_vals) if list2_vals else None
            return list1, list2
        
        # Test all algorithms
        list1, list2 = create_test_lists()
        result_iterative = merge_two_lists(list1, list2)
        
        list1, list2 = create_test_lists()
        result_recursive = merge_two_lists_recursive(list1, list2)
        
        list1, list2 = create_test_lists()
        result_in_place = merge_two_lists_in_place(list1, list2)
        
        # Convert results to lists for comparison
        list_iterative = linked_list_to_list(result_iterative)
        list_recursive = linked_list_to_list(result_recursive)
        list_in_place = linked_list_to_list(result_in_place)
        
        # All should be equal
        assert list_iterative == list_recursive == list_in_place
        
        # Result should be sorted
        assert list_iterative == sorted(list_iterative)
    
    def test_algorithms_preserve_sorted_order(self):
        """Test that all algorithms maintain sorted order."""
        test_cases = [
            ([1, 5, 9, 13], [2, 6, 10, 14]),
            ([1, 3, 5, 7], [2, 4, 6, 8]),
            ([-5, -3, -1], [-4, -2, 0]),
            ([0], [-1, 1]),
        ]
        
        for list1_vals, list2_vals in test_cases:
            algorithms = [
                ("iterative", merge_two_lists),
                ("recursive", merge_two_lists_recursive),
                ("in_place", merge_two_lists_in_place)
            ]
            
            for name, algorithm in algorithms:
                list1 = create_linked_list(list1_vals)
                list2 = create_linked_list(list2_vals)
                result = algorithm(list1, list2)
                result_list = linked_list_to_list(result)
                
                # Check that result is sorted
                assert result_list == sorted(result_list), f"Algorithm {name} failed sorting test"


class TestEdgeCasesAndBoundaries:
    """Test edge cases and boundary conditions."""
    
    def test_constraint_maximum_node_count(self):
        """Test with maximum number of nodes (50 each)."""
        # Create two lists with 25 elements each (total 50)
        list1_vals = list(range(0, 50, 2))  # Even numbers
        list2_vals = list(range(1, 50, 2))  # Odd numbers
        
        list1 = create_linked_list(list1_vals)
        list2 = create_linked_list(list2_vals)
        
        result = merge_two_lists(list1, list2)
        result_list = linked_list_to_list(result)
        
        assert len(result_list) == 50
        assert result_list == sorted(result_list)
    
    def test_constraint_value_boundaries(self):
        """Test with boundary values (-100 to 100)."""
        list1 = create_linked_list([-100, -50, 0])
        list2 = create_linked_list([50, 100])
        
        result = merge_two_lists(list1, list2)
        expected = [-100, -50, 0, 50, 100]
        assert linked_list_to_list(result) == expected
    
    def test_non_decreasing_order_with_duplicates(self):
        """Test that algorithms handle non-decreasing (allows equal) order correctly."""
        list1 = create_linked_list([1, 1, 2, 2])
        list2 = create_linked_list([1, 2, 2, 3])
        
        result = merge_two_lists(list1, list2)
        expected = [1, 1, 1, 2, 2, 2, 2, 3]
        assert linked_list_to_list(result) == expected
    
    def test_single_node_merge_scenarios(self):
        """Test various single node merge scenarios."""
        # Single node with multi-node list at start
        list1 = create_linked_list([0])
        list2 = create_linked_list([1, 2, 3])
        result = merge_two_lists(list1, list2)
        assert linked_list_to_list(result) == [0, 1, 2, 3]
        
        # Single node with multi-node list in middle
        list1 = create_linked_list([2])
        list2 = create_linked_list([1, 3, 4])
        result = merge_two_lists(list1, list2)
        assert linked_list_to_list(result) == [1, 2, 3, 4]
        
        # Single node with multi-node list at end
        list1 = create_linked_list([5])
        list2 = create_linked_list([1, 2, 3])
        result = merge_two_lists(list1, list2)
        assert linked_list_to_list(result) == [1, 2, 3, 5]


class TestPerformanceConsiderations:
    """Test performance characteristics of different algorithms."""
    
    def test_performance_comparison_small_input(self):
        """Compare performance of all algorithms on small input."""
        list1_vals = [1, 3, 5, 7, 9, 11, 13, 15]
        list2_vals = [2, 4, 6, 8, 10, 12, 14, 16]
        
        algorithms = [
            ("iterative", merge_two_lists),
            ("recursive", merge_two_lists_recursive),
            ("in_place", merge_two_lists_in_place)
        ]
        
        results = {}
        
        for name, algorithm in algorithms:
            list1 = create_linked_list(list1_vals)
            list2 = create_linked_list(list2_vals)
            
            start_time = time.time()
            result = algorithm(list1, list2)
            end_time = time.time()
            
            results[name] = {
                'time': end_time - start_time,
                'result': linked_list_to_list(result)
            }
        
        # All should produce same result
        expected_result = sorted(list1_vals + list2_vals)
        for name, data in results.items():
            assert data['result'] == expected_result
            assert data['time'] < 0.1  # Should complete very quickly
    
    def test_iterative_algorithm_scalability(self):
        """Test iterative algorithm with larger input."""
        # Create moderately large lists
        list1_vals = list(range(0, 100, 2))  # 50 even numbers
        list2_vals = list(range(1, 100, 2))  # 50 odd numbers
        
        list1 = create_linked_list(list1_vals)
        list2 = create_linked_list(list2_vals)
        
        start_time = time.time()
        result = merge_two_lists(list1, list2)
        end_time = time.time()
        
        # Should complete quickly
        assert end_time - start_time < 0.1
        
        # Result should be correct
        result_list = linked_list_to_list(result)
        expected = sorted(list1_vals + list2_vals)
        assert result_list == expected
        assert len(result_list) == 100
    
    def test_recursive_stack_depth_moderate(self):
        """Test recursive algorithm with moderate stack depth."""
        # Create lists that will cause moderate recursion depth
        list1_vals = [i for i in range(0, 40, 4)]  # Every 4th number starting from 0
        list2_vals = [i for i in range(1, 40, 4)]  # Every 4th number starting from 1
        
        list1 = create_linked_list(list1_vals)
        list2 = create_linked_list(list2_vals)
        
        start_time = time.time()
        result = merge_two_lists_recursive(list1, list2)
        end_time = time.time()
        
        # Should complete without stack overflow
        assert end_time - start_time < 0.1
        result_list = linked_list_to_list(result)
        expected = sorted(list1_vals + list2_vals)
        assert result_list == expected
    
    def test_in_place_memory_efficiency(self):
        """Test in-place algorithm memory characteristics."""
        # The in-place algorithm should reuse existing nodes
        list1 = create_linked_list([1, 4, 7, 10])
        list2 = create_linked_list([2, 3, 5, 6, 8, 9])
        
        start_time = time.time()
        result = merge_two_lists_in_place(list1, list2)
        end_time = time.time()
        
        # Should be efficient
        assert end_time - start_time < 0.1
        
        # Should produce correct result
        result_list = linked_list_to_list(result)
        expected = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
        assert result_list == expected


class TestErrorHandling:
    """Test error handling and robustness."""
    
    def test_algorithms_handle_none_inputs_gracefully(self):
        """Test that algorithms handle None inputs without crashing."""
        algorithms = [merge_two_lists, merge_two_lists_recursive, merge_two_lists_in_place]
        
        for algorithm in algorithms:
            # All None inputs should return None
            result = algorithm(None, None)
            assert result is None
            
            # One None input should return the other list
            test_list = create_linked_list([1, 2, 3])
            result1 = algorithm(None, test_list)
            result2 = algorithm(test_list, None)
            
            # Note: algorithms may modify original lists, so we test the values
            assert linked_list_to_list(result1) == [1, 2, 3]
            assert linked_list_to_list(result2) == [1, 2, 3]
    
    def test_algorithms_handle_single_node_edge_cases(self):
        """Test algorithms with various single node combinations."""
        algorithms = [merge_two_lists, merge_two_lists_recursive, merge_two_lists_in_place]
        
        test_cases = [
            ([1], [2]),
            ([2], [1]),
            ([0], [0]),
            ([-100], [100]),
            ([50], [-50]),
        ]
        
        for algorithm in algorithms:
            for list1_vals, list2_vals in test_cases:
                list1 = create_linked_list(list1_vals)
                list2 = create_linked_list(list2_vals)
                result = algorithm(list1, list2)
                result_list = linked_list_to_list(result)
                expected = sorted(list1_vals + list2_vals)
                assert result_list == expected
    
    def test_algorithms_preserve_node_integrity(self):
        """Test that merged lists maintain proper node structure."""
        list1 = create_linked_list([1, 3, 5])
        list2 = create_linked_list([2, 4, 6])
        
        result = merge_two_lists(list1, list2)
        
        # Walk through result and verify node structure
        current = result
        expected_values = [1, 2, 3, 4, 5, 6]
        
        for expected_val in expected_values:
            assert current is not None, "Unexpected end of list"
            assert current.val == expected_val, f"Expected {expected_val}, got {current.val}"
            current = current.next
        
        # Should reach end of list
        assert current is None, "List longer than expected"
    
    def test_empty_list_node_values_unchanged(self):
        """Test that empty inputs don't affect returned node values."""
        test_list = create_linked_list([42, 84, 126])
        
        # Test with None as first parameter
        result1 = merge_two_lists(None, test_list)
        assert linked_list_to_list(result1) == [42, 84, 126]
        
        # Create fresh list for second test
        test_list2 = create_linked_list([42, 84, 126])
        # Test with None as second parameter  
        result2 = merge_two_lists(test_list2, None)
        assert linked_list_to_list(result2) == [42, 84, 126]


if __name__ == "__main__":
    # Allow running tests directly
    pytest.main([__file__, "-v"])
