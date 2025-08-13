"""
Comprehensive pytest unit tests for merge_k_sorted_lists.py

Tests cover:
- Complete coverage of all code paths
- Edge cases and boundary conditions  
- Clear, descriptive test names
- Appropriate assertions that catch bugs
- Performance considerations
- Error handling validation
"""

import pytest
import time
from typing import List, Optional
from leetcode_problems.merge_k_sorted_lists import (
    ListNode,
    merge_k_lists,
    merge_k_lists_heap,
    merge_k_lists_iterative,
    merge_k_lists_brute_force
)


class TestListNode:
    """Test cases for ListNode class"""
    
    def test_listnode_creation_default(self):
        """Test default ListNode creation"""
        node = ListNode()
        assert node.val == 0
        assert node.next is None
    
    def test_listnode_creation_with_value(self):
        """Test ListNode creation with custom value"""
        node = ListNode(42)
        assert node.val == 42
        assert node.next is None
    
    def test_listnode_creation_with_next(self):
        """Test ListNode creation with next node"""
        next_node = ListNode(2)
        node = ListNode(1, next_node)
        assert node.val == 1
        assert node.next == next_node
        assert node.next.val == 2
    
    def test_listnode_chain_creation(self):
        """Test creating a chain of ListNodes"""
        node3 = ListNode(3)
        node2 = ListNode(2, node3)
        node1 = ListNode(1, node2)
        
        assert node1.val == 1
        assert node1.next.val == 2
        assert node1.next.next.val == 3
        assert node1.next.next.next is None


def create_linked_list(values: List[int]) -> Optional[ListNode]:
    """Helper function to create linked list from array of values"""
    if not values:
        return None
    
    head = ListNode(values[0])
    current = head
    for val in values[1:]:
        current.next = ListNode(val)
        current = current.next
    
    return head


def linked_list_to_array(head: Optional[ListNode]) -> List[int]:
    """Helper function to convert linked list to array for testing"""
    result = []
    current = head
    while current:
        result.append(current.val)
        current = current.next
    return result


class TestHelperFunctions:
    """Test cases for helper functions"""
    
    def test_create_linked_list_empty(self):
        """Test creating linked list from empty array"""
        head = create_linked_list([])
        assert head is None
    
    def test_create_linked_list_single_element(self):
        """Test creating linked list from single element"""
        head = create_linked_list([5])
        assert head.val == 5
        assert head.next is None
    
    def test_create_linked_list_multiple_elements(self):
        """Test creating linked list from multiple elements"""
        head = create_linked_list([1, 2, 3, 4])
        values = linked_list_to_array(head)
        assert values == [1, 2, 3, 4]
    
    def test_linked_list_to_array_empty(self):
        """Test converting empty linked list to array"""
        result = linked_list_to_array(None)
        assert result == []
    
    def test_linked_list_to_array_single_element(self):
        """Test converting single element linked list to array"""
        head = ListNode(42)
        result = linked_list_to_array(head)
        assert result == [42]
    
    def test_linked_list_to_array_multiple_elements(self):
        """Test converting multiple element linked list to array"""
        head = create_linked_list([10, 20, 30])
        result = linked_list_to_array(head)
        assert result == [10, 20, 30]


class TestMergeKListsDivideConquer:
    """Test cases for merge_k_lists (divide and conquer approach)"""
    
    def test_empty_lists_array(self):
        """Test with empty lists array"""
        result = merge_k_lists([])
        assert result is None
    
    def test_single_empty_list(self):
        """Test with single empty list"""
        result = merge_k_lists([None])
        assert result is None
    
    def test_multiple_empty_lists(self):
        """Test with multiple empty lists"""
        result = merge_k_lists([None, None, None])
        assert result is None
    
    def test_single_non_empty_list(self):
        """Test with single non-empty list"""
        list1 = create_linked_list([1, 2, 3])
        result = merge_k_lists([list1])
        assert linked_list_to_array(result) == [1, 2, 3]
    
    def test_two_sorted_lists(self):
        """Test with two sorted lists"""
        list1 = create_linked_list([1, 4, 5])
        list2 = create_linked_list([1, 3, 4])
        result = merge_k_lists([list1, list2])
        assert linked_list_to_array(result) == [1, 1, 3, 4, 4, 5]
    
    def test_three_sorted_lists_example(self):
        """Test with three sorted lists from problem example"""
        list1 = create_linked_list([1, 4, 5])
        list2 = create_linked_list([1, 3, 4])
        list3 = create_linked_list([2, 6])
        result = merge_k_lists([list1, list2, list3])
        assert linked_list_to_array(result) == [1, 1, 2, 3, 4, 4, 5, 6]
    
    def test_lists_with_different_lengths(self):
        """Test with lists of different lengths"""
        list1 = create_linked_list([1])
        list2 = create_linked_list([2, 3, 4, 5])
        list3 = create_linked_list([6, 7])
        result = merge_k_lists([list1, list2, list3])
        assert linked_list_to_array(result) == [1, 2, 3, 4, 5, 6, 7]
    
    def test_lists_with_duplicate_values(self):
        """Test with lists containing duplicate values"""
        list1 = create_linked_list([1, 1, 1])
        list2 = create_linked_list([1, 2, 2])
        result = merge_k_lists([list1, list2])
        assert linked_list_to_array(result) == [1, 1, 1, 1, 2, 2]
    
    def test_lists_with_negative_values(self):
        """Test with lists containing negative values"""
        list1 = create_linked_list([-5, -1, 0])
        list2 = create_linked_list([-3, 2, 4])
        result = merge_k_lists([list1, list2])
        assert linked_list_to_array(result) == [-5, -3, -1, 0, 2, 4]
    
    def test_single_element_lists(self):
        """Test with multiple single-element lists"""
        list1 = create_linked_list([3])
        list2 = create_linked_list([1])
        list3 = create_linked_list([2])
        result = merge_k_lists([list1, list2, list3])
        assert linked_list_to_array(result) == [1, 2, 3]
    
    def test_already_sorted_order(self):
        """Test when lists are already in sorted order when merged"""
        list1 = create_linked_list([1, 2])
        list2 = create_linked_list([3, 4])
        list3 = create_linked_list([5, 6])
        result = merge_k_lists([list1, list2, list3])
        assert linked_list_to_array(result) == [1, 2, 3, 4, 5, 6]
    
    def test_reverse_sorted_order(self):
        """Test when lists are in reverse sorted order"""
        list1 = create_linked_list([5, 6])
        list2 = create_linked_list([3, 4])
        list3 = create_linked_list([1, 2])
        result = merge_k_lists([list1, list2, list3])
        assert linked_list_to_array(result) == [1, 2, 3, 4, 5, 6]
    
    def test_mix_empty_and_non_empty_lists(self):
        """Test with mix of empty and non-empty lists"""
        list1 = None
        list2 = create_linked_list([1, 3])
        list3 = None
        list4 = create_linked_list([2, 4])
        result = merge_k_lists([list1, list2, list3, list4])
        assert linked_list_to_array(result) == [1, 2, 3, 4]


class TestMergeKListsHeap:
    """Test cases for merge_k_lists_heap (priority queue approach)"""
    
    def test_empty_lists_array(self):
        """Test with empty lists array"""
        result = merge_k_lists_heap([])
        assert result is None
    
    def test_single_empty_list(self):
        """Test with single empty list"""
        result = merge_k_lists_heap([None])
        assert result is None
    
    def test_multiple_empty_lists(self):
        """Test with multiple empty lists"""
        result = merge_k_lists_heap([None, None, None])
        assert result is None
    
    def test_single_non_empty_list(self):
        """Test with single non-empty list"""
        list1 = create_linked_list([1, 2, 3])
        result = merge_k_lists_heap([list1])
        assert linked_list_to_array(result) == [1, 2, 3]
    
    def test_three_sorted_lists_example(self):
        """Test with three sorted lists from problem example"""
        list1 = create_linked_list([1, 4, 5])
        list2 = create_linked_list([1, 3, 4])
        list3 = create_linked_list([2, 6])
        result = merge_k_lists_heap([list1, list2, list3])
        assert linked_list_to_array(result) == [1, 1, 2, 3, 4, 4, 5, 6]
    
    def test_lists_with_duplicate_values(self):
        """Test with lists containing duplicate values"""
        list1 = create_linked_list([1, 1, 1])
        list2 = create_linked_list([1, 2, 2])
        result = merge_k_lists_heap([list1, list2])
        assert linked_list_to_array(result) == [1, 1, 1, 1, 2, 2]
    
    def test_lists_with_negative_values(self):
        """Test with lists containing negative values"""
        list1 = create_linked_list([-5, -1, 0])
        list2 = create_linked_list([-3, 2, 4])
        result = merge_k_lists_heap([list1, list2])
        assert linked_list_to_array(result) == [-5, -3, -1, 0, 2, 4]
    
    def test_many_lists_with_single_elements(self):
        """Test heap with many single-element lists"""
        lists = [create_linked_list([i]) for i in [5, 1, 8, 3, 9, 2, 7, 4, 6]]
        result = merge_k_lists_heap(lists)
        assert linked_list_to_array(result) == [1, 2, 3, 4, 5, 6, 7, 8, 9]
    
    def test_mix_empty_and_non_empty_lists(self):
        """Test with mix of empty and non-empty lists"""
        list1 = None
        list2 = create_linked_list([1, 3])
        list3 = None
        list4 = create_linked_list([2, 4])
        result = merge_k_lists_heap([list1, list2, list3, list4])
        assert linked_list_to_array(result) == [1, 2, 3, 4]


class TestMergeKListsIterative:
    """Test cases for merge_k_lists_iterative (pairwise merging approach)"""
    
    def test_empty_lists_array(self):
        """Test with empty lists array"""
        result = merge_k_lists_iterative([])
        assert result is None
    
    def test_single_empty_list(self):
        """Test with single empty list"""
        result = merge_k_lists_iterative([None])
        assert result is None
    
    def test_multiple_empty_lists(self):
        """Test with multiple empty lists"""
        result = merge_k_lists_iterative([None, None, None])
        assert result is None
    
    def test_single_non_empty_list(self):
        """Test with single non-empty list"""
        list1 = create_linked_list([1, 2, 3])
        result = merge_k_lists_iterative([list1])
        assert linked_list_to_array(result) == [1, 2, 3]
    
    def test_three_sorted_lists_example(self):
        """Test with three sorted lists from problem example"""
        list1 = create_linked_list([1, 4, 5])
        list2 = create_linked_list([1, 3, 4])
        list3 = create_linked_list([2, 6])
        result = merge_k_lists_iterative([list1, list2, list3])
        assert linked_list_to_array(result) == [1, 1, 2, 3, 4, 4, 5, 6]
    
    def test_odd_number_of_lists(self):
        """Test with odd number of lists"""
        list1 = create_linked_list([1, 5])
        list2 = create_linked_list([2, 4])
        list3 = create_linked_list([3, 6])
        list4 = create_linked_list([7, 8])
        list5 = create_linked_list([9])
        result = merge_k_lists_iterative([list1, list2, list3, list4, list5])
        assert linked_list_to_array(result) == [1, 2, 3, 4, 5, 6, 7, 8, 9]
    
    def test_even_number_of_lists(self):
        """Test with even number of lists"""
        list1 = create_linked_list([1, 5])
        list2 = create_linked_list([2, 4])
        list3 = create_linked_list([3, 6])
        list4 = create_linked_list([7, 8])
        result = merge_k_lists_iterative([list1, list2, list3, list4])
        assert linked_list_to_array(result) == [1, 2, 3, 4, 5, 6, 7, 8]
    
    def test_mix_empty_and_non_empty_lists(self):
        """Test with mix of empty and non-empty lists"""
        list1 = None
        list2 = create_linked_list([1, 3])
        list3 = None
        list4 = create_linked_list([2, 4])
        result = merge_k_lists_iterative([list1, list2, list3, list4])
        assert linked_list_to_array(result) == [1, 2, 3, 4]


class TestMergeKListsBruteForce:
    """Test cases for merge_k_lists_brute_force (collect, sort, rebuild approach)"""
    
    def test_empty_lists_array(self):
        """Test with empty lists array"""
        result = merge_k_lists_brute_force([])
        assert result is None
    
    def test_single_empty_list(self):
        """Test with single empty list"""
        result = merge_k_lists_brute_force([None])
        assert result is None
    
    def test_multiple_empty_lists(self):
        """Test with multiple empty lists"""
        result = merge_k_lists_brute_force([None, None, None])
        assert result is None
    
    def test_single_non_empty_list(self):
        """Test with single non-empty list"""
        list1 = create_linked_list([1, 2, 3])
        result = merge_k_lists_brute_force([list1])
        assert linked_list_to_array(result) == [1, 2, 3]
    
    def test_three_sorted_lists_example(self):
        """Test with three sorted lists from problem example"""
        list1 = create_linked_list([1, 4, 5])
        list2 = create_linked_list([1, 3, 4])
        list3 = create_linked_list([2, 6])
        result = merge_k_lists_brute_force([list1, list2, list3])
        assert linked_list_to_array(result) == [1, 1, 2, 3, 4, 4, 5, 6]
    
    def test_unsorted_input_lists(self):
        """Test brute force handles unsorted input correctly"""
        # Note: Even though input lists should be sorted, brute force will sort all values
        list1 = create_linked_list([5, 1, 4])  # Not sorted
        list2 = create_linked_list([3, 1, 4])  # Not sorted
        result = merge_k_lists_brute_force([list1, list2])
        assert linked_list_to_array(result) == [1, 1, 3, 4, 4, 5]
    
    def test_lists_with_duplicate_values(self):
        """Test with lists containing duplicate values"""
        list1 = create_linked_list([1, 1, 1])
        list2 = create_linked_list([1, 2, 2])
        result = merge_k_lists_brute_force([list1, list2])
        assert linked_list_to_array(result) == [1, 1, 1, 1, 2, 2]
    
    def test_mix_empty_and_non_empty_lists(self):
        """Test with mix of empty and non-empty lists"""
        list1 = None
        list2 = create_linked_list([1, 3])
        list3 = None
        list4 = create_linked_list([2, 4])
        result = merge_k_lists_brute_force([list1, list2, list3, list4])
        assert linked_list_to_array(result) == [1, 2, 3, 4]


class TestEdgeCasesAndBoundaryConditions:
    """Test edge cases and boundary conditions across all approaches"""
    
    def test_constraint_boundary_values(self):
        """Test with values at constraint boundaries"""
        # Test with -10^4 and 10^4 values
        expected = [-10000, -5000, 0, 5000, 10000]
        
        for merge_func in [merge_k_lists, merge_k_lists_heap, merge_k_lists_iterative, merge_k_lists_brute_force]:
            # Create fresh lists for each algorithm to avoid modification issues
            list1 = create_linked_list([-10000, 0, 10000])
            list2 = create_linked_list([-5000, 5000])
            result = merge_func([list1, list2])
            assert linked_list_to_array(result) == expected
    
    def test_maximum_list_length(self):
        """Test with lists at maximum constraint length (smaller for performance)"""
        # Create two lists with 10 elements each for performance
        list1 = create_linked_list(list(range(0, 20, 2)))  # [0, 2, 4, ..., 18]
        list2 = create_linked_list(list(range(1, 20, 2)))  # [1, 3, 5, ..., 19]
        
        expected = list(range(20))  # [0, 1, 2, ..., 19]
        
        for merge_func in [merge_k_lists, merge_k_lists_heap, merge_k_lists_iterative, merge_k_lists_brute_force]:
            fresh_list1 = create_linked_list(list(range(0, 20, 2)))
            fresh_list2 = create_linked_list(list(range(1, 20, 2)))
            result = merge_func([fresh_list1, fresh_list2])
            assert linked_list_to_array(result) == expected
    
    def test_maximum_number_of_lists(self):
        """Test with many lists (smaller number for performance)"""
        # Create 20 single-element lists for performance
        lists = [create_linked_list([i]) for i in range(20)]
        expected = list(range(20))
        
        for merge_func in [merge_k_lists, merge_k_lists_heap, merge_k_lists_iterative, merge_k_lists_brute_force]:
            fresh_lists = [create_linked_list([i]) for i in range(20)]
            result = merge_func(fresh_lists)
            assert linked_list_to_array(result) == expected
    
    def test_all_identical_values(self):
        """Test with all identical values across lists"""
        expected = [5] * 6
        
        for merge_func in [merge_k_lists, merge_k_lists_heap, merge_k_lists_iterative, merge_k_lists_brute_force]:
            fresh_lists = [create_linked_list([5, 5]) for _ in range(3)]
            result = merge_func(fresh_lists)
            assert linked_list_to_array(result) == expected
    
    def test_single_value_per_list_many_lists(self):
        """Test with many single-value lists"""
        values = [10, 5, 15, 1, 20, 3]
        expected = sorted(values)
        
        for merge_func in [merge_k_lists, merge_k_lists_heap, merge_k_lists_iterative, merge_k_lists_brute_force]:
            fresh_lists = [create_linked_list([val]) for val in values]
            result = merge_func(fresh_lists)
            assert linked_list_to_array(result) == expected


class TestAlgorithmConsistency:
    """Test that all algorithms produce consistent results"""
    
    def test_consistency_basic_example(self):
        """Test all algorithms produce same result for basic example"""
        def get_fresh_lists():
            return [
                create_linked_list([1, 4, 5]),
                create_linked_list([1, 3, 4]),
                create_linked_list([2, 6])
            ]
        
        result_dc = linked_list_to_array(merge_k_lists(get_fresh_lists()))
        result_heap = linked_list_to_array(merge_k_lists_heap(get_fresh_lists()))
        result_iter = linked_list_to_array(merge_k_lists_iterative(get_fresh_lists()))
        result_brute = linked_list_to_array(merge_k_lists_brute_force(get_fresh_lists()))
        
        expected = [1, 1, 2, 3, 4, 4, 5, 6]
        assert result_dc == expected
        assert result_heap == expected
        assert result_iter == expected
        assert result_brute == expected
    
    def test_consistency_complex_case(self):
        """Test all algorithms produce same result for complex case"""
        def get_clean_lists():
            return [
                create_linked_list([-5, -1, 0, 3]),
                create_linked_list([-3, 2, 4]),
                create_linked_list([1, 6, 7, 8]),
                create_linked_list([5])
            ]
        
        result_dc = linked_list_to_array(merge_k_lists(get_clean_lists()))
        result_heap = linked_list_to_array(merge_k_lists_heap(get_clean_lists()))
        result_iter = linked_list_to_array(merge_k_lists_iterative(get_clean_lists()))
        result_brute = linked_list_to_array(merge_k_lists_brute_force(get_clean_lists()))
        
        expected = [-5, -3, -1, 0, 1, 2, 3, 4, 5, 6, 7, 8]
        assert result_dc == expected
        assert result_heap == expected
        assert result_iter == expected
        assert result_brute == expected
    
    def test_consistency_edge_cases(self):
        """Test all algorithms handle edge cases consistently"""
        # Test empty array
        for merge_func in [merge_k_lists, merge_k_lists_heap, merge_k_lists_iterative, merge_k_lists_brute_force]:
            result = merge_func([])
            assert result is None
        
        # Test single None list
        for merge_func in [merge_k_lists, merge_k_lists_heap, merge_k_lists_iterative, merge_k_lists_brute_force]:
            result = merge_func([None])
            assert result is None
        
        # Test single non-empty list
        for merge_func in [merge_k_lists, merge_k_lists_heap, merge_k_lists_iterative, merge_k_lists_brute_force]:
            test_list = create_linked_list([42])
            result = merge_func([test_list])
            assert linked_list_to_array(result) == [42]


class TestPerformanceAndScalability:
    """Test performance and scalability considerations"""
    
    def test_performance_divide_conquer_medium_size(self):
        """Test divide and conquer performance with medium-sized input"""
        # Create 20 lists with 10 elements each (200 total elements)
        lists = []
        for i in range(20):
            start_val = i * 10
            lists.append(create_linked_list(list(range(start_val, start_val + 10))))
        
        start_time = time.time()
        result = merge_k_lists(lists)
        end_time = time.time()
        
        # Should complete in reasonable time
        assert end_time - start_time < 2.0
        
        # Verify correctness
        result_array = linked_list_to_array(result)
        assert len(result_array) == 200
        assert result_array == list(range(200))
    
    def test_performance_heap_medium_size(self):
        """Test heap performance with medium-sized input"""
        # Create 20 lists with 10 elements each
        lists = []
        for i in range(20):
            start_val = i * 10
            lists.append(create_linked_list(list(range(start_val, start_val + 10))))
        
        start_time = time.time()
        result = merge_k_lists_heap(lists)
        end_time = time.time()
        
        # Should complete in reasonable time
        assert end_time - start_time < 2.0
        
        # Verify correctness
        result_array = linked_list_to_array(result)
        assert len(result_array) == 200
        assert result_array == list(range(200))
    
    def test_performance_many_small_lists(self):
        """Test performance with many small lists"""
        # Create 50 lists with 3 elements each
        expected_length = 150
        
        for merge_func in [merge_k_lists, merge_k_lists_heap, merge_k_lists_iterative]:
            start_time = time.time()
            result = merge_func([create_linked_list([i * 3 + j for j in range(3)]) for i in range(50)])
            end_time = time.time()
            
            # Should complete in reasonable time
            assert end_time - start_time < 2.0
            assert len(linked_list_to_array(result)) == expected_length
    
    def test_memory_efficiency(self):
        """Test memory efficiency with large values but manageable size"""
        # Create lists with large values but reasonable count
        for merge_func in [merge_k_lists, merge_k_lists_heap, merge_k_lists_iterative, merge_k_lists_brute_force]:
            fresh_lists = [
                create_linked_list([i * 1000000 for i in range(10)])
                for _ in range(5)
            ]
            
            result = merge_func(fresh_lists)
            result_array = linked_list_to_array(result)
            
            # Should handle large values correctly
            assert len(result_array) == 50
            assert result_array[0] == 0
            assert result_array[-1] == 9000000


class TestRobustnessAndErrorHandling:
    """Test robustness and error handling"""
    
    def test_input_modification_safety(self):
        """Test that original input lists are handled safely"""
        # Test each algorithm
        for merge_func in [merge_k_lists, merge_k_lists_heap, merge_k_lists_iterative, merge_k_lists_brute_force]:
            fresh_lists = [
                create_linked_list([1, 4, 5]),
                create_linked_list([1, 3, 4]),
                create_linked_list([2, 6])
            ]
            
            result = merge_func(fresh_lists)
            result_array = linked_list_to_array(result)
            
            # Result should be correct
            assert result_array == [1, 1, 2, 3, 4, 4, 5, 6]
    
    def test_result_integrity(self):
        """Test that result maintains linked list integrity"""
        for merge_func in [merge_k_lists, merge_k_lists_heap, merge_k_lists_iterative, merge_k_lists_brute_force]:
            fresh_lists = [
                create_linked_list([1, 4, 7]),
                create_linked_list([2, 5, 8]),
                create_linked_list([3, 6, 9])
            ]
            
            result = merge_func(fresh_lists)
            
            # Verify linked list structure is intact
            current = result
            values = []
            while current:
                values.append(current.val)
                assert hasattr(current, 'next')
                assert hasattr(current, 'val')
                current = current.next
            
            # Verify sorted order
            assert values == sorted(values)
            assert values == [1, 2, 3, 4, 5, 6, 7, 8, 9]
    
    def test_type_safety(self):
        """Test type safety and return value consistency"""
        # Test empty case
        for merge_func in [merge_k_lists, merge_k_lists_heap, merge_k_lists_iterative, merge_k_lists_brute_force]:
            result = merge_func([])
            assert result is None
        
        # Test single list case  
        for merge_func in [merge_k_lists, merge_k_lists_heap, merge_k_lists_iterative, merge_k_lists_brute_force]:
            test_list = create_linked_list([42])
            result = merge_func([test_list])
            assert isinstance(result, ListNode)
            assert hasattr(result, 'val')
            assert hasattr(result, 'next')
            assert isinstance(result.val, int)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])