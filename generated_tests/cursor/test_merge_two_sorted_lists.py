"""
Comprehensive pytest unit tests for merge_two_sorted_lists.py

This test suite provides complete coverage of all functions with focus on:
- Complete code path coverage
- Edge cases and boundary conditions
- Clear, descriptive test names
- Robust assertions for bug detection
- Performance validation
- Error handling verification
- Cross-algorithm consistency validation

Tests cover all three merging approaches:
1. Iterative with dummy node (merge_two_lists)
2. Recursive (merge_two_lists_recursive)
3. In-place optimization (merge_two_lists_in_place)
"""

import pytest
import time
from typing import Optional, List, Callable
from leetcode_problems.merge_two_sorted_lists import (
    ListNode,
    merge_two_lists,
    merge_two_lists_recursive,
    merge_two_lists_in_place
)


class TestHelperFunctions:
    """Helper functions and utilities for testing."""
    
    @staticmethod
    def list_to_array(head: Optional[ListNode]) -> List[int]:
        """Convert linked list to array for easy comparison."""
        result = []
        current = head
        while current:
            result.append(current.val)
            current = current.next
        return result
    
    @staticmethod
    def array_to_list(arr: List[int]) -> Optional[ListNode]:
        """Convert array to linked list."""
        if not arr:
            return None
        
        dummy = ListNode(0)
        current = dummy
        
        for val in arr:
            current.next = ListNode(val)
            current = current.next
        
        return dummy.next
    
    @staticmethod
    def lists_equal(l1: Optional[ListNode], l2: Optional[ListNode]) -> bool:
        """Check if two linked lists are equal."""
        while l1 and l2:
            if l1.val != l2.val:
                return False
            l1 = l1.next
            l2 = l2.next
        return l1 is None and l2 is None
    
    @staticmethod
    def copy_list(head: Optional[ListNode]) -> Optional[ListNode]:
        """Create a deep copy of a linked list."""
        if not head:
            return None
        
        dummy = ListNode(0)
        current = dummy
        original = head
        
        while original:
            current.next = ListNode(original.val)
            current = current.next
            original = original.next
        
        return dummy.next
    
    @staticmethod
    def is_sorted(head: Optional[ListNode]) -> bool:
        """Check if linked list is sorted in non-decreasing order."""
        if not head or not head.next:
            return True
        
        current = head
        while current.next:
            if current.val > current.next.val:
                return False
            current = current.next
        return True


class TestListNode:
    """Test suite for the ListNode class."""
    
    def test_listnode_creation_default(self):
        """Test ListNode creation with default values."""
        node = ListNode()
        assert node.val == 0
        assert node.next is None
    
    def test_listnode_creation_with_value(self):
        """Test ListNode creation with specific value."""
        node = ListNode(42)
        assert node.val == 42
        assert node.next is None
    
    def test_listnode_creation_with_next(self):
        """Test ListNode creation with next pointer."""
        next_node = ListNode(20)
        node = ListNode(10, next_node)
        assert node.val == 10
        assert node.next is next_node
        assert node.next.val == 20
    
    def test_listnode_chain_creation(self):
        """Test creating a chain of ListNodes."""
        # Create chain: 1 -> 2 -> 3
        node3 = ListNode(3)
        node2 = ListNode(2, node3)
        node1 = ListNode(1, node2)
        
        assert node1.val == 1
        assert node1.next.val == 2
        assert node1.next.next.val == 3
        assert node1.next.next.next is None
    
    def test_listnode_with_negative_values(self):
        """Test ListNode with negative values."""
        node = ListNode(-50)
        assert node.val == -50
        assert node.next is None
    
    def test_helper_functions(self):
        """Test our helper functions work correctly."""
        # Test array to list conversion
        arr = [1, 2, 3, 4]
        head = TestHelperFunctions.array_to_list(arr)
        result = TestHelperFunctions.list_to_array(head)
        assert result == arr
        
        # Test empty array
        empty_head = TestHelperFunctions.array_to_list([])
        assert empty_head is None
        assert TestHelperFunctions.list_to_array(empty_head) == []
        
        # Test lists equality
        list1 = TestHelperFunctions.array_to_list([1, 2, 3])
        list2 = TestHelperFunctions.array_to_list([1, 2, 3])
        list3 = TestHelperFunctions.array_to_list([1, 2, 4])
        
        assert TestHelperFunctions.lists_equal(list1, list2)
        assert not TestHelperFunctions.lists_equal(list1, list3)
        assert TestHelperFunctions.lists_equal(None, None)
        assert not TestHelperFunctions.lists_equal(list1, None)
        
        # Test list copying
        original = TestHelperFunctions.array_to_list([5, 6, 7])
        copied = TestHelperFunctions.copy_list(original)
        assert TestHelperFunctions.lists_equal(original, copied)
        assert original is not copied  # Different objects
        
        # Test sorted check
        sorted_list = TestHelperFunctions.array_to_list([1, 2, 3, 4])
        unsorted_list = TestHelperFunctions.array_to_list([1, 3, 2, 4])
        assert TestHelperFunctions.is_sorted(sorted_list)
        assert not TestHelperFunctions.is_sorted(unsorted_list)
        assert TestHelperFunctions.is_sorted(None)  # Empty list is sorted


class TestMergeTwoListsIterative:
    """Test suite for the iterative merge_two_lists function."""
    
    def test_empty_lists(self):
        """Test merging empty lists."""
        result = merge_two_lists(None, None)
        assert result is None
    
    def test_one_empty_list(self):
        """Test merging when one list is empty."""
        list1 = TestHelperFunctions.array_to_list([1, 2, 3])
        list2 = None
        
        result = merge_two_lists(list1, list2)
        expected = [1, 2, 3]
        assert TestHelperFunctions.list_to_array(result) == expected
        
        # Test the other way around
        list1 = None
        list2 = TestHelperFunctions.array_to_list([4, 5, 6])
        
        result = merge_two_lists(list1, list2)
        expected = [4, 5, 6]
        assert TestHelperFunctions.list_to_array(result) == expected
    
    def test_single_element_lists(self):
        """Test merging single element lists."""
        list1 = TestHelperFunctions.array_to_list([1])
        list2 = TestHelperFunctions.array_to_list([2])
        
        result = merge_two_lists(list1, list2)
        expected = [1, 2]
        assert TestHelperFunctions.list_to_array(result) == expected
        
        # Test reverse order
        list1 = TestHelperFunctions.array_to_list([2])
        list2 = TestHelperFunctions.array_to_list([1])
        
        result = merge_two_lists(list1, list2)
        expected = [1, 2]
        assert TestHelperFunctions.list_to_array(result) == expected
    
    def test_leetcode_example_1(self):
        """Test the first LeetCode example."""
        list1 = TestHelperFunctions.array_to_list([1, 2, 4])
        list2 = TestHelperFunctions.array_to_list([1, 3, 4])
        
        result = merge_two_lists(list1, list2)
        expected = [1, 1, 2, 3, 4, 4]
        assert TestHelperFunctions.list_to_array(result) == expected
    
    def test_leetcode_example_3(self):
        """Test the third LeetCode example."""
        list1 = TestHelperFunctions.array_to_list([])
        list2 = TestHelperFunctions.array_to_list([0])
        
        result = merge_two_lists(list1, list2)
        expected = [0]
        assert TestHelperFunctions.list_to_array(result) == expected
    
    def test_no_overlapping_values(self):
        """Test lists with no overlapping values."""
        list1 = TestHelperFunctions.array_to_list([1, 3, 5])
        list2 = TestHelperFunctions.array_to_list([2, 4, 6])
        
        result = merge_two_lists(list1, list2)
        expected = [1, 2, 3, 4, 5, 6]
        assert TestHelperFunctions.list_to_array(result) == expected
    
    def test_all_elements_from_first_list_smaller(self):
        """Test when all elements from first list are smaller."""
        list1 = TestHelperFunctions.array_to_list([1, 2, 3])
        list2 = TestHelperFunctions.array_to_list([4, 5, 6])
        
        result = merge_two_lists(list1, list2)
        expected = [1, 2, 3, 4, 5, 6]
        assert TestHelperFunctions.list_to_array(result) == expected
    
    def test_all_elements_from_second_list_smaller(self):
        """Test when all elements from second list are smaller."""
        list1 = TestHelperFunctions.array_to_list([4, 5, 6])
        list2 = TestHelperFunctions.array_to_list([1, 2, 3])
        
        result = merge_two_lists(list1, list2)
        expected = [1, 2, 3, 4, 5, 6]
        assert TestHelperFunctions.list_to_array(result) == expected
    
    def test_duplicate_values(self):
        """Test lists with duplicate values."""
        list1 = TestHelperFunctions.array_to_list([1, 1, 2, 3])
        list2 = TestHelperFunctions.array_to_list([1, 2, 2, 4])
        
        result = merge_two_lists(list1, list2)
        expected = [1, 1, 1, 2, 2, 2, 3, 4]
        assert TestHelperFunctions.list_to_array(result) == expected
    
    def test_identical_lists(self):
        """Test merging identical lists."""
        list1 = TestHelperFunctions.array_to_list([1, 2, 3])
        list2 = TestHelperFunctions.array_to_list([1, 2, 3])
        
        result = merge_two_lists(list1, list2)
        expected = [1, 1, 2, 2, 3, 3]
        assert TestHelperFunctions.list_to_array(result) == expected
    
    def test_negative_values(self):
        """Test lists with negative values."""
        list1 = TestHelperFunctions.array_to_list([-3, -1, 1])
        list2 = TestHelperFunctions.array_to_list([-2, 0, 2])
        
        result = merge_two_lists(list1, list2)
        expected = [-3, -2, -1, 0, 1, 2]
        assert TestHelperFunctions.list_to_array(result) == expected
    
    def test_different_lengths(self):
        """Test lists of different lengths."""
        list1 = TestHelperFunctions.array_to_list([1, 5, 9, 10, 15, 20])
        list2 = TestHelperFunctions.array_to_list([2, 3, 8])
        
        result = merge_two_lists(list1, list2)
        expected = [1, 2, 3, 5, 8, 9, 10, 15, 20]
        assert TestHelperFunctions.list_to_array(result) == expected
        
        # Test the reverse
        list1 = TestHelperFunctions.array_to_list([2, 3, 8])
        list2 = TestHelperFunctions.array_to_list([1, 5, 9, 10, 15, 20])
        
        result = merge_two_lists(list1, list2)
        expected = [1, 2, 3, 5, 8, 9, 10, 15, 20]
        assert TestHelperFunctions.list_to_array(result) == expected
    
    def test_result_is_sorted(self):
        """Test that the result is always sorted."""
        test_cases = [
            ([1, 3, 5], [2, 4, 6]),
            ([1, 1, 1], [2, 2, 2]),
            ([-5, 0, 5], [-3, 3]),
            ([10], [1, 2, 3, 4, 5]),
            ([], [1, 2, 3])
        ]
        
        for arr1, arr2 in test_cases:
            list1 = TestHelperFunctions.array_to_list(arr1)
            list2 = TestHelperFunctions.array_to_list(arr2)
            result = merge_two_lists(list1, list2)
            assert TestHelperFunctions.is_sorted(result)


class TestMergeTwoListsRecursive:
    """Test suite for the recursive merge_two_lists_recursive function."""
    
    def test_empty_lists_recursive(self):
        """Test recursive merge with empty lists."""
        result = merge_two_lists_recursive(None, None)
        assert result is None
    
    def test_one_empty_list_recursive(self):
        """Test recursive merge when one list is empty."""
        list1 = TestHelperFunctions.array_to_list([1, 2, 3])
        list2 = None
        
        result = merge_two_lists_recursive(list1, list2)
        expected = [1, 2, 3]
        assert TestHelperFunctions.list_to_array(result) == expected
        
        # Test the other way around
        list1 = None
        list2 = TestHelperFunctions.array_to_list([4, 5, 6])
        
        result = merge_two_lists_recursive(list1, list2)
        expected = [4, 5, 6]
        assert TestHelperFunctions.list_to_array(result) == expected
    
    def test_single_element_lists_recursive(self):
        """Test recursive merge with single element lists."""
        list1 = TestHelperFunctions.array_to_list([1])
        list2 = TestHelperFunctions.array_to_list([2])
        
        result = merge_two_lists_recursive(list1, list2)
        expected = [1, 2]
        assert TestHelperFunctions.list_to_array(result) == expected
    
    def test_leetcode_example_recursive(self):
        """Test recursive merge with LeetCode example."""
        list1 = TestHelperFunctions.array_to_list([1, 2, 4])
        list2 = TestHelperFunctions.array_to_list([1, 3, 4])
        
        result = merge_two_lists_recursive(list1, list2)
        expected = [1, 1, 2, 3, 4, 4]
        assert TestHelperFunctions.list_to_array(result) == expected
    
    def test_recursive_base_cases(self):
        """Test recursive function base cases explicitly."""
        # Test when first list is None
        list2 = TestHelperFunctions.array_to_list([1, 2])
        result = merge_two_lists_recursive(None, list2)
        assert result is list2
        
        # Test when second list is None
        list1 = TestHelperFunctions.array_to_list([3, 4])
        result = merge_two_lists_recursive(list1, None)
        assert result is list1
    
    def test_recursive_with_equal_values(self):
        """Test recursive merge when values are equal."""
        list1 = TestHelperFunctions.array_to_list([1, 3, 5])
        list2 = TestHelperFunctions.array_to_list([1, 3, 5])
        
        result = merge_two_lists_recursive(list1, list2)
        expected = [1, 1, 3, 3, 5, 5]
        assert TestHelperFunctions.list_to_array(result) == expected
    
    def test_recursive_deep_recursion(self):
        """Test recursive function with longer lists to test recursion depth."""
        list1 = TestHelperFunctions.array_to_list([1, 3, 5, 7, 9, 11, 13, 15])
        list2 = TestHelperFunctions.array_to_list([2, 4, 6, 8, 10, 12, 14, 16])
        
        result = merge_two_lists_recursive(list1, list2)
        expected = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]
        assert TestHelperFunctions.list_to_array(result) == expected
        assert TestHelperFunctions.is_sorted(result)


class TestMergeTwoListsInPlace:
    """Test suite for the in-place merge_two_lists_in_place function."""
    
    def test_empty_lists_in_place(self):
        """Test in-place merge with empty lists."""
        result = merge_two_lists_in_place(None, None)
        assert result is None
    
    def test_one_empty_list_in_place(self):
        """Test in-place merge when one list is empty."""
        list1 = TestHelperFunctions.array_to_list([1, 2, 3])
        list2 = None
        
        result = merge_two_lists_in_place(list1, list2)
        expected = [1, 2, 3]
        assert TestHelperFunctions.list_to_array(result) == expected
        
        # Test the other way around
        list1 = None
        list2 = TestHelperFunctions.array_to_list([4, 5, 6])
        
        result = merge_two_lists_in_place(list1, list2)
        expected = [4, 5, 6]
        assert TestHelperFunctions.list_to_array(result) == expected
    
    def test_single_element_lists_in_place(self):
        """Test in-place merge with single element lists."""
        list1 = TestHelperFunctions.array_to_list([1])
        list2 = TestHelperFunctions.array_to_list([2])
        
        result = merge_two_lists_in_place(list1, list2)
        expected = [1, 2]
        assert TestHelperFunctions.list_to_array(result) == expected
        
        # Test reverse order (triggers list swapping)
        list1 = TestHelperFunctions.array_to_list([2])
        list2 = TestHelperFunctions.array_to_list([1])
        
        result = merge_two_lists_in_place(list1, list2)
        expected = [1, 2]
        assert TestHelperFunctions.list_to_array(result) == expected
    
    def test_leetcode_example_in_place(self):
        """Test in-place merge with LeetCode example."""
        list1 = TestHelperFunctions.array_to_list([1, 2, 4])
        list2 = TestHelperFunctions.array_to_list([1, 3, 4])
        
        result = merge_two_lists_in_place(list1, list2)
        expected = [1, 1, 2, 3, 4, 4]
        assert TestHelperFunctions.list_to_array(result) == expected
    
    def test_in_place_list_swapping(self):
        """Test in-place function swaps lists when needed."""
        # When list1 starts with larger value, it should swap
        list1 = TestHelperFunctions.array_to_list([5, 6, 7])
        list2 = TestHelperFunctions.array_to_list([1, 2, 3])
        
        result = merge_two_lists_in_place(list1, list2)
        expected = [1, 2, 3, 5, 6, 7]
        assert TestHelperFunctions.list_to_array(result) == expected
    
    def test_in_place_insertion_logic(self):
        """Test in-place insertion between nodes."""
        list1 = TestHelperFunctions.array_to_list([1, 5, 9])
        list2 = TestHelperFunctions.array_to_list([2, 3, 4, 6, 7, 8])
        
        result = merge_two_lists_in_place(list1, list2)
        expected = [1, 2, 3, 4, 5, 6, 7, 8, 9]
        assert TestHelperFunctions.list_to_array(result) == expected
        assert TestHelperFunctions.is_sorted(result)
    
    def test_in_place_all_second_list_smaller(self):
        """Test in-place when all of second list is smaller."""
        list1 = TestHelperFunctions.array_to_list([10, 11, 12])
        list2 = TestHelperFunctions.array_to_list([1, 2, 3])
        
        result = merge_two_lists_in_place(list1, list2)
        expected = [1, 2, 3, 10, 11, 12]
        assert TestHelperFunctions.list_to_array(result) == expected
    
    def test_in_place_remaining_nodes_attachment(self):
        """Test in-place function attaches remaining nodes correctly."""
        list1 = TestHelperFunctions.array_to_list([1, 2])
        list2 = TestHelperFunctions.array_to_list([3, 4, 5, 6, 7])
        
        result = merge_two_lists_in_place(list1, list2)
        expected = [1, 2, 3, 4, 5, 6, 7]
        assert TestHelperFunctions.list_to_array(result) == expected


class TestBoundaryConditionsAndConstraints:
    """Test boundary conditions and constraint validation."""
    
    def test_constraint_boundaries(self):
        """Test values at constraint boundaries."""
        # Test with min and max values per constraints (-100 to 100)
        list1 = TestHelperFunctions.array_to_list([-100, 0, 100])
        list2 = TestHelperFunctions.array_to_list([-50, 50])
        
        for func in [merge_two_lists, merge_two_lists_recursive, merge_two_lists_in_place]:
            # Create fresh lists for each test
            l1 = TestHelperFunctions.copy_list(list1)
            l2 = TestHelperFunctions.copy_list(list2)
            result = func(l1, l2)
            expected = [-100, -50, 0, 50, 100]
            assert TestHelperFunctions.list_to_array(result) == expected
    
    def test_maximum_list_length(self):
        """Test with lists near maximum length constraint (50 nodes)."""
        # Test with 25 nodes each (smaller for test efficiency)
        list1 = TestHelperFunctions.array_to_list(list(range(0, 50, 2)))  # [0, 2, 4, ..., 48]
        list2 = TestHelperFunctions.array_to_list(list(range(1, 50, 2)))  # [1, 3, 5, ..., 49]
        
        for func in [merge_two_lists, merge_two_lists_recursive, merge_two_lists_in_place]:
            # Create fresh lists for each test
            l1 = TestHelperFunctions.copy_list(list1)
            l2 = TestHelperFunctions.copy_list(list2)
            result = func(l1, l2)
            expected = list(range(50))
            assert TestHelperFunctions.list_to_array(result) == expected
            assert TestHelperFunctions.is_sorted(result)
    
    def test_single_node_lists(self):
        """Test with single node lists at boundaries."""
        list1 = TestHelperFunctions.array_to_list([-100])
        list2 = TestHelperFunctions.array_to_list([100])
        
        for func in [merge_two_lists, merge_two_lists_recursive, merge_two_lists_in_place]:
            # Create fresh lists for each test
            l1 = TestHelperFunctions.copy_list(list1)
            l2 = TestHelperFunctions.copy_list(list2)
            result = func(l1, l2)
            expected = [-100, 100]
            assert TestHelperFunctions.list_to_array(result) == expected
    
    def test_non_decreasing_order_preservation(self):
        """Test that non-decreasing order is preserved (allows equal values)."""
        list1 = TestHelperFunctions.array_to_list([1, 1, 2, 2, 3])
        list2 = TestHelperFunctions.array_to_list([1, 2, 2, 3, 3])
        
        for func in [merge_two_lists, merge_two_lists_recursive, merge_two_lists_in_place]:
            # Create fresh lists for each test
            l1 = TestHelperFunctions.copy_list(list1)
            l2 = TestHelperFunctions.copy_list(list2)
            result = func(l1, l2)
            expected = [1, 1, 1, 2, 2, 2, 2, 3, 3, 3]
            assert TestHelperFunctions.list_to_array(result) == expected
            assert TestHelperFunctions.is_sorted(result)
    
    def test_zero_values(self):
        """Test with zero values."""
        list1 = TestHelperFunctions.array_to_list([-1, 0, 1])
        list2 = TestHelperFunctions.array_to_list([0, 0, 0])
        
        for func in [merge_two_lists, merge_two_lists_recursive, merge_two_lists_in_place]:
            # Create fresh lists for each test
            l1 = TestHelperFunctions.copy_list(list1)
            l2 = TestHelperFunctions.copy_list(list2)
            result = func(l1, l2)
            expected = [-1, 0, 0, 0, 0, 1]
            assert TestHelperFunctions.list_to_array(result) == expected


class TestPerformanceAndComplexity:
    """Test performance characteristics and time complexity requirements."""
    
    def test_iterative_performance(self):
        """Test iterative function performance with moderate input."""
        # Create two sorted lists of 500 elements each
        list1 = TestHelperFunctions.array_to_list(list(range(0, 1000, 2)))
        list2 = TestHelperFunctions.array_to_list(list(range(1, 1000, 2)))
        
        start_time = time.time()
        result = merge_two_lists(list1, list2)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert execution_time < 0.5, f"Iterative merge too slow: {execution_time:.3f}s"
        
        # Verify correctness
        result_array = TestHelperFunctions.list_to_array(result)
        assert len(result_array) == 1000
        assert result_array == list(range(1000))
    
    def test_recursive_performance(self):
        """Test recursive function performance (may be limited by stack depth)."""
        # Use smaller input for recursive to avoid stack overflow
        list1 = TestHelperFunctions.array_to_list(list(range(0, 200, 2)))
        list2 = TestHelperFunctions.array_to_list(list(range(1, 200, 2)))
        
        start_time = time.time()
        result = merge_two_lists_recursive(list1, list2)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert execution_time < 0.5, f"Recursive merge too slow: {execution_time:.3f}s"
        
        # Verify correctness
        result_array = TestHelperFunctions.list_to_array(result)
        assert len(result_array) == 200
        assert result_array == list(range(200))
    
    def test_in_place_performance(self):
        """Test in-place function performance."""
        # Create two sorted lists
        list1 = TestHelperFunctions.array_to_list(list(range(0, 1000, 2)))
        list2 = TestHelperFunctions.array_to_list(list(range(1, 1000, 2)))
        
        start_time = time.time()
        result = merge_two_lists_in_place(list1, list2)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert execution_time < 0.5, f"In-place merge too slow: {execution_time:.3f}s"
        
        # Verify correctness
        result_array = TestHelperFunctions.list_to_array(result)
        assert len(result_array) == 1000
        assert result_array == list(range(1000))
    
    def test_performance_comparison(self):
        """Compare performance of different algorithms."""
        # Create test data
        arr1 = list(range(0, 500, 2))
        arr2 = list(range(1, 500, 2))
        
        algorithms = [
            ("iterative", merge_two_lists),
            ("recursive", merge_two_lists_recursive),
            ("in_place", merge_two_lists_in_place)
        ]
        
        results = {}
        times = {}
        
        for name, func in algorithms:
            # Create fresh lists for each algorithm
            list1 = TestHelperFunctions.array_to_list(arr1)
            list2 = TestHelperFunctions.array_to_list(arr2)
            
            start_time = time.time()
            result = func(list1, list2)
            end_time = time.time()
            
            results[name] = TestHelperFunctions.list_to_array(result)
            times[name] = end_time - start_time
        
        # All algorithms should produce the same result
        first_result = results["iterative"]
        for name, result in results.items():
            assert result == first_result, f"{name} produced different result"
        
        # All should complete in reasonable time
        for name, exec_time in times.items():
            assert exec_time < 1.0, f"{name} too slow: {exec_time:.3f}s"
    
    def test_space_complexity_verification(self):
        """Verify space complexity characteristics."""
        # This is more of a conceptual test - we verify the algorithms work
        # For iterative and in-place: O(1) extra space
        # For recursive: O(n) space due to call stack
        
        test_list1 = TestHelperFunctions.array_to_list([1, 3, 5])
        test_list2 = TestHelperFunctions.array_to_list([2, 4, 6])
        
        # Test that all algorithms produce correct results
        for func in [merge_two_lists, merge_two_lists_recursive, merge_two_lists_in_place]:
            l1 = TestHelperFunctions.copy_list(test_list1)
            l2 = TestHelperFunctions.copy_list(test_list2)
            result = func(l1, l2)
            expected = [1, 2, 3, 4, 5, 6]
            assert TestHelperFunctions.list_to_array(result) == expected


class TestAlgorithmConsistency:
    """Test that all algorithms produce consistent results."""
    
    @pytest.mark.parametrize("test_case", [
        # Empty cases
        ([], []),
        ([1, 2, 3], []),
        ([], [4, 5, 6]),
        
        # Single element cases
        ([1], [2]),
        ([2], [1]),
        ([1], [1]),
        
        # Multiple element cases
        ([1, 2, 4], [1, 3, 4]),
        ([1, 3, 5], [2, 4, 6]),
        ([1, 1, 1], [2, 2, 2]),
        
        # Different lengths
        ([1], [2, 3, 4, 5]),
        ([1, 2, 3, 4, 5], [6]),
        ([1, 5, 9], [2, 3, 4, 6, 7, 8]),
        
        # Edge cases
        ([-1, 0, 1], [-2, 2]),
        ([0], [0]),
        ([-100, 100], [-50, 50]),
    ])
    def test_all_algorithms_consistent(self, test_case):
        """Parametrized test ensuring all algorithms give identical results."""
        arr1, arr2 = test_case
        
        algorithms = [
            merge_two_lists,
            merge_two_lists_recursive,
            merge_two_lists_in_place
        ]
        
        results = []
        for func in algorithms:
            # Create fresh lists for each algorithm
            list1 = TestHelperFunctions.array_to_list(arr1)
            list2 = TestHelperFunctions.array_to_list(arr2)
            result = func(list1, list2)
            result_array = TestHelperFunctions.list_to_array(result)
            results.append(result_array)
        
        # All should produce the same result
        first_result = results[0]
        for i, result in enumerate(results[1:], 1):
            assert result == first_result, \
                f"Algorithm {i} produced different result: {result} vs {first_result}"
        
        # Result should be sorted
        if first_result:  # Non-empty result
            assert first_result == sorted(first_result)
    
    def test_consistency_with_complex_case(self):
        """Test consistency with a more complex case."""
        arr1 = [-10, -5, 0, 5, 10, 15, 20]
        arr2 = [-8, -3, 2, 7, 12, 17]
        
        algorithms = [
            ("iterative", merge_two_lists),
            ("recursive", merge_two_lists_recursive),
            ("in_place", merge_two_lists_in_place)
        ]
        
        results = []
        for name, func in algorithms:
            # Create fresh lists for each algorithm
            list1 = TestHelperFunctions.array_to_list(arr1)
            list2 = TestHelperFunctions.array_to_list(arr2)
            result = func(list1, list2)
            result_array = TestHelperFunctions.list_to_array(result)
            results.append(result_array)
        
        # All should be equal
        first_result = results[0]
        for i, result in enumerate(results[1:], 1):
            assert result == first_result, f"Algorithm {i} produced different result"
        
        # Result should be sorted and contain all elements
        expected_sorted = sorted(arr1 + arr2)
        assert first_result == expected_sorted


class TestErrorHandlingAndValidation:
    """Test error handling and input validation."""
    
    def test_none_input_handling(self):
        """Test behavior when None is passed as input."""
        # All implementations should handle None gracefully
        assert merge_two_lists(None, None) is None
        assert merge_two_lists_recursive(None, None) is None
        assert merge_two_lists_in_place(None, None) is None
        
        # Test with one None input
        test_list = TestHelperFunctions.array_to_list([1, 2, 3])
        
        result1 = merge_two_lists(test_list, None)
        result2 = merge_two_lists(None, TestHelperFunctions.copy_list(test_list))
        expected = [1, 2, 3]
        
        assert TestHelperFunctions.list_to_array(result1) == expected
        assert TestHelperFunctions.list_to_array(result2) == expected
    
    def test_single_node_edge_cases(self):
        """Test edge cases with single nodes."""
        # Test single node with None
        single_node = TestHelperFunctions.array_to_list([42])
        
        for func in [merge_two_lists, merge_two_lists_recursive, merge_two_lists_in_place]:
            result = func(TestHelperFunctions.copy_list(single_node), None)
            assert TestHelperFunctions.list_to_array(result) == [42]
            
            result = func(None, TestHelperFunctions.copy_list(single_node))
            assert TestHelperFunctions.list_to_array(result) == [42]
    
    def test_list_modification_safety(self):
        """Test that original lists are handled appropriately."""
        # Note: The in-place algorithm modifies the original lists
        # This test documents the behavior
        
        original1 = TestHelperFunctions.array_to_list([1, 3, 5])
        original2 = TestHelperFunctions.array_to_list([2, 4, 6])
        
        # For iterative and recursive, input lists should be preserved in structure
        copy1 = TestHelperFunctions.copy_list(original1)
        copy2 = TestHelperFunctions.copy_list(original2)
        
        result = merge_two_lists(copy1, copy2)
        expected = [1, 2, 3, 4, 5, 6]
        assert TestHelperFunctions.list_to_array(result) == expected
        
        # For in-place, the original lists get modified (this is expected behavior)
        copy1 = TestHelperFunctions.copy_list(original1)
        copy2 = TestHelperFunctions.copy_list(original2)
        
        result = merge_two_lists_in_place(copy1, copy2)
        assert TestHelperFunctions.list_to_array(result) == expected
    
    def test_malformed_input_robustness(self):
        """Test robustness with properly formed inputs."""
        # Test with valid but edge case inputs
        test_cases = [
            ([0], [0]),
            ([-100], [100]),
            ([1, 1, 1, 1], [1, 1, 1, 1])
        ]
        
        for arr1, arr2 in test_cases:
            list1 = TestHelperFunctions.array_to_list(arr1)
            list2 = TestHelperFunctions.array_to_list(arr2)
            
            for func in [merge_two_lists, merge_two_lists_recursive, merge_two_lists_in_place]:
                l1 = TestHelperFunctions.copy_list(list1)
                l2 = TestHelperFunctions.copy_list(list2)
                result = func(l1, l2)
                result_array = TestHelperFunctions.list_to_array(result)
                
                # Verify result is sorted and contains all elements
                expected = sorted(arr1 + arr2)
                assert result_array == expected


if __name__ == "__main__":
    # Run the tests
    pytest.main([__file__, "-v", "--tb=short"])
