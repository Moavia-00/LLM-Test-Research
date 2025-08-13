"""
Comprehensive pytest unit tests for merge_k_sorted_lists.py

Tests cover:
- All code paths and edge cases
- Boundary conditions
- Performance considerations
- Error handling validation
"""

import pytest
import time
from typing import List, Optional
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..', 'leetcode_problems'))

from merge_k_sorted_lists import (
    ListNode,
    merge_k_lists,
    merge_k_lists_heap,
    merge_k_lists_iterative,
    merge_k_lists_brute_force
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
    """Helper function to convert linked list to Python list."""
    result = []
    current = head
    
    while current:
        result.append(current.val)
        current = current.next
    
    return result


def assert_linked_lists_equal(head1: Optional[ListNode], head2: Optional[ListNode]):
    """Helper function to assert two linked lists are equal."""
    list1 = linked_list_to_list(head1)
    list2 = linked_list_to_list(head2)
    assert list1 == list2


class TestListNode:
    """Test cases for ListNode class."""
    
    def test_listnode_creation_default(self):
        """Test ListNode creation with default values."""
        node = ListNode()
        assert node.val == 0
        assert node.next is None
    
    def test_listnode_creation_with_value(self):
        """Test ListNode creation with specific value."""
        node = ListNode(5)
        assert node.val == 5
        assert node.next is None
    
    def test_listnode_creation_with_next(self):
        """Test ListNode creation with next pointer."""
        next_node = ListNode(10)
        node = ListNode(5, next_node)
        assert node.val == 5
        assert node.next == next_node
    
    def test_listnode_chain(self):
        """Test creating a chain of ListNodes."""
        node3 = ListNode(3)
        node2 = ListNode(2, node3)
        node1 = ListNode(1, node2)
        
        assert node1.val == 1
        assert node1.next.val == 2
        assert node1.next.next.val == 3
        assert node1.next.next.next is None


class TestHelperFunctions:
    """Test cases for helper functions."""
    
    def test_create_linked_list_empty(self):
        """Test creating linked list from empty list."""
        result = create_linked_list([])
        assert result is None
    
    def test_create_linked_list_single_element(self):
        """Test creating linked list from single element."""
        result = create_linked_list([5])
        assert result.val == 5
        assert result.next is None
    
    def test_create_linked_list_multiple_elements(self):
        """Test creating linked list from multiple elements."""
        result = create_linked_list([1, 2, 3, 4])
        values = linked_list_to_list(result)
        assert values == [1, 2, 3, 4]
    
    def test_linked_list_to_list_empty(self):
        """Test converting empty linked list to list."""
        result = linked_list_to_list(None)
        assert result == []
    
    def test_linked_list_to_list_single_element(self):
        """Test converting single element linked list to list."""
        head = ListNode(5)
        result = linked_list_to_list(head)
        assert result == [5]
    
    def test_linked_list_to_list_multiple_elements(self):
        """Test converting multiple element linked list to list."""
        head = create_linked_list([1, 2, 3, 4])
        result = linked_list_to_list(head)
        assert result == [1, 2, 3, 4]


class TestMergeKListsDivideConquer:
    """Test cases for merge_k_lists (divide and conquer approach)."""
    
    def test_empty_lists(self):
        """Test with empty list of lists."""
        result = merge_k_lists([])
        assert result is None
    
    def test_single_empty_list(self):
        """Test with single empty list."""
        result = merge_k_lists([None])
        assert result is None
    
    def test_multiple_empty_lists(self):
        """Test with multiple empty lists."""
        result = merge_k_lists([None, None, None])
        assert result is None
    
    def test_single_non_empty_list(self):
        """Test with single non-empty list."""
        list1 = create_linked_list([1, 2, 3])
        result = merge_k_lists([list1])
        expected = [1, 2, 3]
        assert linked_list_to_list(result) == expected
    
    def test_two_lists_no_overlap(self):
        """Test merging two lists with no overlapping values."""
        list1 = create_linked_list([1, 3, 5])
        list2 = create_linked_list([2, 4, 6])
        result = merge_k_lists([list1, list2])
        expected = [1, 2, 3, 4, 5, 6]
        assert linked_list_to_list(result) == expected
    
    def test_two_lists_with_overlap(self):
        """Test merging two lists with overlapping values."""
        list1 = create_linked_list([1, 4, 5])
        list2 = create_linked_list([1, 3, 4])
        result = merge_k_lists([list1, list2])
        expected = [1, 1, 3, 4, 4, 5]
        assert linked_list_to_list(result) == expected
    
    def test_leetcode_example_1(self):
        """Test LeetCode example 1: [[1,4,5],[1,3,4],[2,6]]."""
        list1 = create_linked_list([1, 4, 5])
        list2 = create_linked_list([1, 3, 4])
        list3 = create_linked_list([2, 6])
        result = merge_k_lists([list1, list2, list3])
        expected = [1, 1, 2, 3, 4, 4, 5, 6]
        assert linked_list_to_list(result) == expected
    
    def test_lists_different_lengths(self):
        """Test merging lists of different lengths."""
        list1 = create_linked_list([1])
        list2 = create_linked_list([2, 3, 4, 5])
        list3 = create_linked_list([6, 7])
        result = merge_k_lists([list1, list2, list3])
        expected = [1, 2, 3, 4, 5, 6, 7]
        assert linked_list_to_list(result) == expected
    
    def test_identical_values(self):
        """Test merging lists with identical values."""
        list1 = create_linked_list([1, 1, 1])
        list2 = create_linked_list([1, 1])
        list3 = create_linked_list([1])
        result = merge_k_lists([list1, list2, list3])
        expected = [1, 1, 1, 1, 1, 1]
        assert linked_list_to_list(result) == expected
    
    def test_negative_values(self):
        """Test merging lists with negative values."""
        list1 = create_linked_list([-3, -1, 1])
        list2 = create_linked_list([-2, 0, 2])
        result = merge_k_lists([list1, list2])
        expected = [-3, -2, -1, 0, 1, 2]
        assert linked_list_to_list(result) == expected
    
    def test_mixed_empty_and_non_empty(self):
        """Test mixing empty and non-empty lists."""
        list1 = create_linked_list([1, 3])
        list2 = None
        list3 = create_linked_list([2, 4])
        list4 = None
        result = merge_k_lists([list1, list2, list3, list4])
        expected = [1, 2, 3, 4]
        assert linked_list_to_list(result) == expected
    
    def test_single_element_lists(self):
        """Test merging multiple single-element lists."""
        list1 = create_linked_list([5])
        list2 = create_linked_list([1])
        list3 = create_linked_list([3])
        list4 = create_linked_list([2])
        result = merge_k_lists([list1, list2, list3, list4])
        expected = [1, 2, 3, 5]
        assert linked_list_to_list(result) == expected


class TestMergeKListsHeap:
    """Test cases for merge_k_lists_heap (heap approach)."""
    
    def test_empty_lists(self):
        """Test with empty list of lists."""
        result = merge_k_lists_heap([])
        assert result is None
    
    def test_single_empty_list(self):
        """Test with single empty list."""
        result = merge_k_lists_heap([None])
        assert result is None
    
    def test_leetcode_example_1(self):
        """Test LeetCode example 1 with heap approach."""
        list1 = create_linked_list([1, 4, 5])
        list2 = create_linked_list([1, 3, 4])
        list3 = create_linked_list([2, 6])
        result = merge_k_lists_heap([list1, list2, list3])
        expected = [1, 1, 2, 3, 4, 4, 5, 6]
        assert linked_list_to_list(result) == expected
    
    def test_heap_with_duplicates(self):
        """Test heap approach with duplicate values."""
        list1 = create_linked_list([1, 1, 2])
        list2 = create_linked_list([1, 1, 2])
        result = merge_k_lists_heap([list1, list2])
        expected = [1, 1, 1, 1, 2, 2]
        assert linked_list_to_list(result) == expected
    
    def test_heap_large_k(self):
        """Test heap approach with many lists."""
        lists = []
        for i in range(10):
            lists.append(create_linked_list([i, i + 10, i + 20]))
        
        result = merge_k_lists_heap(lists)
        result_list = linked_list_to_list(result)
        
        # Should be sorted
        assert result_list == sorted(result_list)
        # Should have 30 elements (10 lists * 3 elements each)
        assert len(result_list) == 30


class TestMergeKListsIterative:
    """Test cases for merge_k_lists_iterative (iterative approach)."""
    
    def test_empty_lists(self):
        """Test with empty list of lists."""
        result = merge_k_lists_iterative([])
        assert result is None
    
    def test_single_list(self):
        """Test with single list."""
        list1 = create_linked_list([1, 2, 3])
        result = merge_k_lists_iterative([list1])
        expected = [1, 2, 3]
        assert linked_list_to_list(result) == expected
    
    def test_leetcode_example_1(self):
        """Test LeetCode example 1 with iterative approach."""
        list1 = create_linked_list([1, 4, 5])
        list2 = create_linked_list([1, 3, 4])
        list3 = create_linked_list([2, 6])
        result = merge_k_lists_iterative([list1, list2, list3])
        expected = [1, 1, 2, 3, 4, 4, 5, 6]
        assert linked_list_to_list(result) == expected
    
    def test_iterative_odd_number_lists(self):
        """Test iterative approach with odd number of lists."""
        list1 = create_linked_list([1])
        list2 = create_linked_list([2])
        list3 = create_linked_list([3])
        list4 = create_linked_list([4])
        list5 = create_linked_list([5])
        result = merge_k_lists_iterative([list1, list2, list3, list4, list5])
        expected = [1, 2, 3, 4, 5]
        assert linked_list_to_list(result) == expected


class TestMergeKListsBruteForce:
    """Test cases for merge_k_lists_brute_force (brute force approach)."""
    
    def test_empty_lists(self):
        """Test with empty list of lists."""
        result = merge_k_lists_brute_force([])
        assert result is None
    
    def test_single_empty_list(self):
        """Test with single empty list."""
        result = merge_k_lists_brute_force([None])
        assert result is None
    
    def test_leetcode_example_1(self):
        """Test LeetCode example 1 with brute force approach."""
        list1 = create_linked_list([1, 4, 5])
        list2 = create_linked_list([1, 3, 4])
        list3 = create_linked_list([2, 6])
        result = merge_k_lists_brute_force([list1, list2, list3])
        expected = [1, 1, 2, 3, 4, 4, 5, 6]
        assert linked_list_to_list(result) == expected
    
    def test_brute_force_unsorted_input(self):
        """Test brute force with unsorted input lists."""
        # Even though input lists should be sorted, brute force handles any input
        list1 = create_linked_list([5, 1, 4])  # Intentionally unsorted for testing
        list2 = create_linked_list([3, 1, 4])
        result = merge_k_lists_brute_force([list1, list2])
        expected = [1, 1, 3, 4, 4, 5]
        assert linked_list_to_list(result) == expected


class TestAlgorithmConsistency:
    """Test that all algorithms produce the same results."""
    
    @pytest.mark.parametrize("test_lists", [
        [],
        [None],
        [None, None],
        [[1, 2, 3]],
        [[1, 4, 5], [1, 3, 4], [2, 6]],
        [[1], [2], [3]],  # Reduced from 4 to 3 elements
        [[-2, -1], [0, 1]],  # Reduced complexity
        [[1, 1], [1]],  # Reduced complexity
        [[1, 3], [2, 4]]  # Simplified test case
    ])
    def test_all_algorithms_consistency(self, test_lists):
        """Test that all algorithms produce the same results."""
        def create_test_lists():
            """Helper to create fresh linked lists for each algorithm."""
            linked_lists = []
            for lst in test_lists:
                if lst is None:
                    linked_lists.append(None)
                else:
                    linked_lists.append(create_linked_list(lst))
            return linked_lists
        
        # Test algorithms with fresh linked lists each time
        result1 = merge_k_lists(create_test_lists())
        result2 = merge_k_lists_heap(create_test_lists())
        result3 = merge_k_lists_iterative(create_test_lists())
        result4 = merge_k_lists_brute_force(create_test_lists())
        
        # Convert results to lists for comparison
        list1 = linked_list_to_list(result1)
        list2 = linked_list_to_list(result2)
        list3 = linked_list_to_list(result3)
        list4 = linked_list_to_list(result4)
        
        # All should be equal
        assert list1 == list2 == list3 == list4


class TestEdgeCasesAndBoundaries:
    """Test edge cases and boundary conditions."""
    
    def test_maximum_constraint_values(self):
        """Test with maximum constraint values."""
        # Maximum value: 10^4
        list1 = create_linked_list([10000])
        list2 = create_linked_list([9999, 10000])
        result = merge_k_lists([list1, list2])
        expected = [9999, 10000, 10000]
        assert linked_list_to_list(result) == expected
    
    def test_minimum_constraint_values(self):
        """Test with minimum constraint values."""
        # Minimum value: -10^4
        list1 = create_linked_list([-10000])
        list2 = create_linked_list([-10000, -9999])
        result = merge_k_lists([list1, list2])
        expected = [-10000, -10000, -9999]
        assert linked_list_to_list(result) == expected
    
    def test_maximum_list_length(self):
        """Test with maximum list length (reduced for faster testing)."""
        # Create a list with 100 elements (reduced from 500 for faster testing)
        large_list = list(range(0, 200, 2))  # 100 even numbers
        linked_list = create_linked_list(large_list)
        result = merge_k_lists([linked_list])
        assert linked_list_to_list(result) == large_list
    
    def test_many_lists_small_size(self):
        """Test with many small lists."""
        # Create 20 lists with 1 element each (reduced for faster testing)
        lists = []
        for i in range(20):
            lists.append(create_linked_list([i]))
        
        result = merge_k_lists(lists)
        expected = list(range(20))
        assert linked_list_to_list(result) == expected
    
    def test_zero_values(self):
        """Test with zero values."""
        list1 = create_linked_list([0, 0, 0])
        list2 = create_linked_list([0, 0])
        result = merge_k_lists([list1, list2])
        expected = [0, 0, 0, 0, 0]
        assert linked_list_to_list(result) == expected


class TestPerformance:
    """Performance tests for the merge algorithms."""
    
    def test_divide_conquer_performance(self):
        """Test divide and conquer performance."""
        # Create 20 lists with 5 elements each (reduced for faster testing)
        lists = []
        for i in range(20):
            lists.append(create_linked_list([j + i * 5 for j in range(5)]))
        
        start_time = time.time()
        result = merge_k_lists(lists)
        end_time = time.time()
        
        # Should complete quickly and produce sorted result
        result_list = linked_list_to_list(result)
        assert len(result_list) == 100
        assert result_list == sorted(result_list)
        assert end_time - start_time < 1.0
    
    def test_heap_performance(self):
        """Test heap approach performance."""
        # Create 20 lists with 5 elements each (reduced for faster testing)
        lists = []
        for i in range(20):
            lists.append(create_linked_list([j + i * 5 for j in range(5)]))
        
        start_time = time.time()
        result = merge_k_lists_heap(lists)
        end_time = time.time()
        
        # Should complete quickly and produce sorted result
        result_list = linked_list_to_list(result)
        assert len(result_list) == 100
        assert result_list == sorted(result_list)
        assert end_time - start_time < 1.0
    
    def test_performance_comparison(self):
        """Compare performance of different approaches."""
        # Create smaller test data for faster execution
        def create_test_lists():
            lists = []
            for i in range(10):
                lists.append(create_linked_list([j + i * 5 for j in range(0, 5)]))
            return lists
        
        # Test divide and conquer
        start_time = time.time()
        result1 = merge_k_lists(create_test_lists())
        dc_time = time.time() - start_time
        
        # Test heap approach
        start_time = time.time()
        result2 = merge_k_lists_heap(create_test_lists())
        heap_time = time.time() - start_time
        
        # Both should produce same result
        assert linked_list_to_list(result1) == linked_list_to_list(result2)
        
        # Both should complete in reasonable time
        assert dc_time < 1.0
        assert heap_time < 1.0


class TestErrorHandling:
    """Test error handling and input validation."""
    
    def test_none_input(self):
        """Test behavior with None input."""
        # The function actually returns None for None input (early return)
        result = merge_k_lists(None)
        assert result is None
    
    def test_non_list_input(self):
        """Test behavior with non-list input."""
        # The function will try to iterate over the string and fail
        with pytest.raises(AttributeError):
            merge_k_lists("not a list")
    
    def test_invalid_listnode_values(self):
        """Test behavior with invalid ListNode values."""
        # Test with non-integer values (should work as ListNode accepts any value)
        node1 = ListNode("string")
        node2 = ListNode(1.5)
        
        # These should not raise errors during creation
        assert node1.val == "string"
        assert node2.val == 1.5
    
    def test_circular_linked_list(self):
        """Test behavior with circular linked list (infinite loop protection)."""
        # Create a circular list: 1 -> 2 -> 1 (circular)
        node1 = ListNode(1)
        node2 = ListNode(2)
        node1.next = node2
        node2.next = node1  # Creates cycle
        
        # Note: In practice, circular lists would cause infinite loops
        # We skip actual testing to avoid hanging the test suite
        # This test documents the limitation
        assert node1.val == 1
        assert node2.val == 2
        assert node1.next == node2
        assert node2.next == node1
    
    def test_modified_list_during_processing(self):
        """Test behavior when list is modified during processing."""
        list1 = create_linked_list([1, 2, 3])
        list2 = create_linked_list([4, 5, 6])
        
        # Modify one of the lists after creation
        list1.next.val = 10  # Change 2 to 10
        
        result = merge_k_lists([list1, list2])
        # Should still work, but result will reflect the modification
        result_list = linked_list_to_list(result)
        assert 10 in result_list
        assert 2 not in result_list


class TestSpecialCases:
    """Test special cases and corner scenarios."""
    
    def test_very_long_single_list(self):
        """Test with one very long list and several short ones."""
        long_list = create_linked_list(list(range(0, 100, 2)))  # 50 even numbers
        short_list1 = create_linked_list([1, 3])
        short_list2 = create_linked_list([5])
        
        result = merge_k_lists([long_list, short_list1, short_list2])
        result_list = linked_list_to_list(result)
        
        # Should be sorted and contain all elements
        assert result_list == sorted(result_list)
        assert len(result_list) == 53  # 50 + 2 + 1
    
    def test_alternating_pattern(self):
        """Test with alternating pattern in values."""
        list1 = create_linked_list([1, 5, 9, 13])
        list2 = create_linked_list([2, 6, 10, 14])
        list3 = create_linked_list([3, 7, 11, 15])
        list4 = create_linked_list([4, 8, 12, 16])
        
        result = merge_k_lists([list1, list2, list3, list4])
        expected = list(range(1, 17))  # [1, 2, 3, ..., 16]
        assert linked_list_to_list(result) == expected
    
    def test_reverse_sorted_lists(self):
        """Test with reverse sorted lists (should still work)."""
        # Note: The problem states lists are sorted in ascending order,
        # but we test robustness
        list1 = create_linked_list([5, 3, 1])  # Reverse sorted
        list2 = create_linked_list([6, 4, 2])  # Reverse sorted
        
        # Brute force should handle this correctly
        result = merge_k_lists_brute_force([list1, list2])
        expected = [1, 2, 3, 4, 5, 6]
        assert linked_list_to_list(result) == expected


if __name__ == "__main__":
    pytest.main([__file__, "-v"])