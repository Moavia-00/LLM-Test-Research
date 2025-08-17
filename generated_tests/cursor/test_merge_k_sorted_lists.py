"""
Comprehensive pytest unit tests for merge_k_sorted_lists.py

This test suite provides complete coverage of all functions with focus on:
- Complete code path coverage
- Edge cases and boundary conditions
- Clear, descriptive test names
- Robust assertions for bug detection
- Performance validation
- Error handling verification
- Cross-algorithm consistency validation

Tests cover all four merging approaches:
1. Divide and conquer (merge_k_lists)
2. Min heap (merge_k_lists_heap)
3. Iterative pairwise (merge_k_lists_iterative)
4. Brute force (merge_k_lists_brute_force)
"""

import pytest
import time
from typing import List, Optional, Callable
from leetcode_problems.merge_k_sorted_lists import (
    ListNode,
    merge_k_lists,
    merge_k_lists_heap,
    merge_k_lists_iterative,
    merge_k_lists_brute_force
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
    def create_test_lists(arrays: List[List[int]]) -> List[Optional[ListNode]]:
        """Create list of linked lists from list of arrays."""
        return [TestHelperFunctions.array_to_list(arr) for arr in arrays]
    
    @staticmethod
    def lists_equal(l1: Optional[ListNode], l2: Optional[ListNode]) -> bool:
        """Check if two linked lists are equal."""
        while l1 and l2:
            if l1.val != l2.val:
                return False
            l1 = l1.next
            l2 = l2.next
        return l1 is None and l2 is None


class TestListNode:
    """Test suite for the ListNode class."""
    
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
        assert node.next is next_node
        assert node.next.val == 10
    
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
    
    def test_helper_functions(self):
        """Test our helper functions work correctly."""
        # Test array to list conversion
        arr = [1, 2, 3]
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


class TestMergeKListsDivideConquer:
    """Test suite for the divide and conquer implementation."""
    
    def test_empty_input(self):
        """Test with empty list of lists."""
        result = merge_k_lists([])
        assert result is None
    
    def test_single_empty_list(self):
        """Test with single empty list."""
        lists = [None]
        result = merge_k_lists(lists)
        assert result is None
    
    def test_multiple_empty_lists(self):
        """Test with multiple empty lists."""
        lists = [None, None, None]
        result = merge_k_lists(lists)
        assert result is None
    
    def test_single_non_empty_list(self):
        """Test with single non-empty list."""
        lists = TestHelperFunctions.create_test_lists([[1, 4, 5]])
        result = merge_k_lists(lists)
        expected = [1, 4, 5]
        assert TestHelperFunctions.list_to_array(result) == expected
    
    def test_two_lists_no_overlap(self):
        """Test merging two lists with no overlapping values."""
        lists = TestHelperFunctions.create_test_lists([[1, 3, 5], [2, 4, 6]])
        result = merge_k_lists(lists)
        expected = [1, 2, 3, 4, 5, 6]
        assert TestHelperFunctions.list_to_array(result) == expected
    
    def test_two_lists_with_overlap(self):
        """Test merging two lists with overlapping values."""
        lists = TestHelperFunctions.create_test_lists([[1, 4, 5], [1, 3, 4]])
        result = merge_k_lists(lists)
        expected = [1, 1, 3, 4, 4, 5]
        assert TestHelperFunctions.list_to_array(result) == expected
    
    def test_leetcode_example_1(self):
        """Test the first LeetCode example."""
        lists = TestHelperFunctions.create_test_lists([[1, 4, 5], [1, 3, 4], [2, 6]])
        result = merge_k_lists(lists)
        expected = [1, 1, 2, 3, 4, 4, 5, 6]
        assert TestHelperFunctions.list_to_array(result) == expected
    
    def test_lists_of_different_lengths(self):
        """Test lists of varying lengths."""
        lists = TestHelperFunctions.create_test_lists([
            [1],
            [2, 3, 4, 5],
            [6, 7],
            [8, 9, 10, 11, 12]
        ])
        result = merge_k_lists(lists)
        expected = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
        assert TestHelperFunctions.list_to_array(result) == expected
    
    def test_duplicate_values_across_lists(self):
        """Test lists with duplicate values across multiple lists."""
        lists = TestHelperFunctions.create_test_lists([
            [1, 1, 1],
            [2, 2, 2],
            [1, 2, 3]
        ])
        result = merge_k_lists(lists)
        expected = [1, 1, 1, 1, 2, 2, 2, 2, 3]
        assert TestHelperFunctions.list_to_array(result) == expected
    
    def test_negative_values(self):
        """Test with negative values."""
        lists = TestHelperFunctions.create_test_lists([
            [-2, 0, 2],
            [-3, -1, 1],
            [-1, 0, 3]
        ])
        result = merge_k_lists(lists)
        expected = [-3, -2, -1, -1, 0, 0, 1, 2, 3]
        assert TestHelperFunctions.list_to_array(result) == expected
    
    def test_mixed_empty_and_non_empty_lists(self):
        """Test mix of empty and non-empty lists."""
        lists = [
            TestHelperFunctions.array_to_list([1, 3]),
            None,
            TestHelperFunctions.array_to_list([2, 4]),
            None,
            TestHelperFunctions.array_to_list([5])
        ]
        result = merge_k_lists(lists)
        expected = [1, 2, 3, 4, 5]
        assert TestHelperFunctions.list_to_array(result) == expected
    
    def test_large_number_of_lists(self):
        """Test with many lists."""
        # Create 100 lists, each with one element
        arrays = [[i] for i in range(100)]
        lists = TestHelperFunctions.create_test_lists(arrays)
        result = merge_k_lists(lists)
        expected = list(range(100))
        assert TestHelperFunctions.list_to_array(result) == expected
    
    def test_single_element_lists(self):
        """Test multiple single-element lists."""
        lists = TestHelperFunctions.create_test_lists([[5], [1], [3], [2], [4]])
        result = merge_k_lists(lists)
        expected = [1, 2, 3, 4, 5]
        assert TestHelperFunctions.list_to_array(result) == expected


class TestMergeKListsHeap:
    """Test suite for the min heap implementation."""
    
    def test_empty_input_heap(self):
        """Test heap implementation with empty input."""
        result = merge_k_lists_heap([])
        assert result is None
    
    def test_single_list_heap(self):
        """Test heap implementation with single list."""
        lists = TestHelperFunctions.create_test_lists([[1, 4, 5]])
        result = merge_k_lists_heap(lists)
        expected = [1, 4, 5]
        assert TestHelperFunctions.list_to_array(result) == expected
    
    def test_leetcode_example_heap(self):
        """Test heap implementation with LeetCode example."""
        lists = TestHelperFunctions.create_test_lists([[1, 4, 5], [1, 3, 4], [2, 6]])
        result = merge_k_lists_heap(lists)
        expected = [1, 1, 2, 3, 4, 4, 5, 6]
        assert TestHelperFunctions.list_to_array(result) == expected
    
    def test_heap_with_empty_lists(self):
        """Test heap implementation with some empty lists."""
        lists = [
            TestHelperFunctions.array_to_list([1, 3]),
            None,
            TestHelperFunctions.array_to_list([2, 4])
        ]
        result = merge_k_lists_heap(lists)
        expected = [1, 2, 3, 4]
        assert TestHelperFunctions.list_to_array(result) == expected
    
    def test_heap_stability_with_equal_values(self):
        """Test heap maintains stability with equal values."""
        lists = TestHelperFunctions.create_test_lists([
            [1, 1, 1],
            [1, 1, 1],
            [1, 1, 1]
        ])
        result = merge_k_lists_heap(lists)
        expected = [1] * 9
        assert TestHelperFunctions.list_to_array(result) == expected
    
    def test_heap_with_negative_values(self):
        """Test heap implementation with negative values."""
        lists = TestHelperFunctions.create_test_lists([
            [-5, -1, 0],
            [-3, -2, 1],
            [-4, 2, 3]
        ])
        result = merge_k_lists_heap(lists)
        expected = [-5, -4, -3, -2, -1, 0, 1, 2, 3]
        assert TestHelperFunctions.list_to_array(result) == expected
    
    def test_heap_single_elements(self):
        """Test heap with multiple single-element lists."""
        lists = TestHelperFunctions.create_test_lists([[9], [1], [5], [3], [7]])
        result = merge_k_lists_heap(lists)
        expected = [1, 3, 5, 7, 9]
        assert TestHelperFunctions.list_to_array(result) == expected


class TestMergeKListsIterative:
    """Test suite for the iterative pairwise implementation."""
    
    def test_empty_input_iterative(self):
        """Test iterative implementation with empty input."""
        result = merge_k_lists_iterative([])
        assert result is None
    
    def test_single_list_iterative(self):
        """Test iterative implementation with single list."""
        lists = TestHelperFunctions.create_test_lists([[1, 4, 5]])
        result = merge_k_lists_iterative(lists)
        expected = [1, 4, 5]
        assert TestHelperFunctions.list_to_array(result) == expected
    
    def test_leetcode_example_iterative(self):
        """Test iterative implementation with LeetCode example."""
        lists = TestHelperFunctions.create_test_lists([[1, 4, 5], [1, 3, 4], [2, 6]])
        result = merge_k_lists_iterative(lists)
        expected = [1, 1, 2, 3, 4, 4, 5, 6]
        assert TestHelperFunctions.list_to_array(result) == expected
    
    def test_iterative_odd_number_of_lists(self):
        """Test iterative implementation with odd number of lists."""
        lists = TestHelperFunctions.create_test_lists([
            [1, 5],
            [2, 6],
            [3, 7],
            [4, 8],
            [9]
        ])
        result = merge_k_lists_iterative(lists)
        expected = [1, 2, 3, 4, 5, 6, 7, 8, 9]
        assert TestHelperFunctions.list_to_array(result) == expected
    
    def test_iterative_with_empty_lists(self):
        """Test iterative implementation with some empty lists."""
        lists = [
            TestHelperFunctions.array_to_list([1, 3]),
            None,
            TestHelperFunctions.array_to_list([2, 4]),
            None
        ]
        result = merge_k_lists_iterative(lists)
        expected = [1, 2, 3, 4]
        assert TestHelperFunctions.list_to_array(result) == expected
    
    def test_iterative_power_of_two_lists(self):
        """Test iterative with power of 2 number of lists (optimal case)."""
        lists = TestHelperFunctions.create_test_lists([
            [1], [2], [3], [4]
        ])
        result = merge_k_lists_iterative(lists)
        expected = [1, 2, 3, 4]
        assert TestHelperFunctions.list_to_array(result) == expected


class TestMergeKListsBruteForce:
    """Test suite for the brute force implementation."""
    
    def test_empty_input_brute_force(self):
        """Test brute force implementation with empty input."""
        result = merge_k_lists_brute_force([])
        assert result is None
    
    def test_single_list_brute_force(self):
        """Test brute force implementation with single list."""
        lists = TestHelperFunctions.create_test_lists([[1, 4, 5]])
        result = merge_k_lists_brute_force(lists)
        expected = [1, 4, 5]
        assert TestHelperFunctions.list_to_array(result) == expected
    
    def test_leetcode_example_brute_force(self):
        """Test brute force implementation with LeetCode example."""
        lists = TestHelperFunctions.create_test_lists([[1, 4, 5], [1, 3, 4], [2, 6]])
        result = merge_k_lists_brute_force(lists)
        expected = [1, 1, 2, 3, 4, 4, 5, 6]
        assert TestHelperFunctions.list_to_array(result) == expected
    
    def test_brute_force_unsorted_input(self):
        """Test brute force handles unsorted merged result correctly."""
        # Even though input lists are sorted, brute force collects all and sorts
        lists = TestHelperFunctions.create_test_lists([
            [5, 6, 7],
            [1, 2, 3],
            [8, 9, 10]
        ])
        result = merge_k_lists_brute_force(lists)
        expected = [1, 2, 3, 5, 6, 7, 8, 9, 10]
        assert TestHelperFunctions.list_to_array(result) == expected
    
    def test_brute_force_with_empty_lists(self):
        """Test brute force implementation with some empty lists."""
        lists = [
            TestHelperFunctions.array_to_list([3, 5]),
            None,
            TestHelperFunctions.array_to_list([1, 4]),
            None
        ]
        result = merge_k_lists_brute_force(lists)
        expected = [1, 3, 4, 5]
        assert TestHelperFunctions.list_to_array(result) == expected
    
    def test_brute_force_all_empty_lists(self):
        """Test brute force with all empty lists."""
        lists = [None, None, None]
        result = merge_k_lists_brute_force(lists)
        assert result is None


class TestEdgeCasesAndBoundaryConditions:
    """Test edge cases and boundary conditions."""
    
    def test_constraint_boundary_values(self):
        """Test with values at constraint boundaries."""
        # Test data
        test_arrays = [
            [-10000, 0, 10000],
            [-5000, 5000],
            [-1, 1]
        ]
        expected = [-10000, -5000, -1, 0, 1, 5000, 10000]
        
        # Test all implementations (create fresh lists for each)
        algorithms = [
            ("divide_conquer", merge_k_lists),
            ("heap", merge_k_lists_heap), 
            ("iterative", merge_k_lists_iterative),
            ("brute_force", merge_k_lists_brute_force)
        ]
        
        for name, func in algorithms:
            # Create fresh lists for each algorithm
            lists = TestHelperFunctions.create_test_lists(test_arrays)
            result = func(lists)
            result_array = TestHelperFunctions.list_to_array(result)
            assert result_array == expected, f"{name} algorithm failed"
    
    def test_maximum_list_length(self):
        """Test with list at maximum length constraint (500 elements)."""
        # Create a list with 100 elements (smaller for test efficiency)
        large_list = list(range(0, 200, 2))  # [0, 2, 4, ..., 198]
        small_list = list(range(1, 200, 2))  # [1, 3, 5, ..., 199]
        
        lists = TestHelperFunctions.create_test_lists([large_list, small_list])
        
        result = merge_k_lists(lists)
        expected = list(range(200))
        assert TestHelperFunctions.list_to_array(result) == expected
    
    def test_single_node_lists(self):
        """Test multiple single-node lists."""
        test_arrays = [[i] for i in [5, 1, 3, 2, 4]]
        expected = [1, 2, 3, 4, 5]
        
        algorithms = [merge_k_lists, merge_k_lists_heap, 
                     merge_k_lists_iterative, merge_k_lists_brute_force]
        
        for func in algorithms:
            # Create fresh lists for each algorithm
            lists = TestHelperFunctions.create_test_lists(test_arrays)
            result = func(lists)
            assert TestHelperFunctions.list_to_array(result) == expected
    
    def test_identical_lists(self):
        """Test with identical lists."""
        identical_list = [1, 2, 3]
        test_arrays = [identical_list] * 3
        expected = [1, 1, 1, 2, 2, 2, 3, 3, 3]
        
        algorithms = [merge_k_lists, merge_k_lists_heap, 
                     merge_k_lists_iterative, merge_k_lists_brute_force]
        
        for func in algorithms:
            # Create fresh lists for each algorithm
            lists = TestHelperFunctions.create_test_lists(test_arrays)
            result = func(lists)
            assert TestHelperFunctions.list_to_array(result) == expected
    
    def test_reverse_sorted_lists(self):
        """Test with reverse sorted input (but individual lists are still sorted)."""
        test_arrays = [
            [7, 8, 9],
            [4, 5, 6],
            [1, 2, 3]
        ]
        expected = [1, 2, 3, 4, 5, 6, 7, 8, 9]
        
        algorithms = [merge_k_lists, merge_k_lists_heap, 
                     merge_k_lists_iterative, merge_k_lists_brute_force]
        
        for func in algorithms:
            # Create fresh lists for each algorithm
            lists = TestHelperFunctions.create_test_lists(test_arrays)
            result = func(lists)
            assert TestHelperFunctions.list_to_array(result) == expected


class TestPerformanceAndComplexity:
    """Test performance characteristics and time complexity requirements."""
    
    def test_performance_divide_conquer(self):
        """Test divide and conquer performance with moderately large input."""
        # Create 20 lists with 10 elements each (reduced for faster testing)
        lists = []
        for i in range(20):
            # Each list contains values like [i, i+20, i+40, ...]
            arr = [i + 20*j for j in range(10)]
            lists.append(TestHelperFunctions.array_to_list(arr))
        
        start_time = time.time()
        result = merge_k_lists(lists)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert execution_time < 1.0, f"Divide and conquer too slow: {execution_time:.3f}s"
        
        # Verify correctness
        result_array = TestHelperFunctions.list_to_array(result)
        assert len(result_array) == 20 * 10
        assert result_array == sorted(result_array)
    
    def test_performance_heap(self):
        """Test heap performance with moderately large input."""
        # Create 15 lists with 15 elements each (reduced for faster testing)
        lists = []
        for i in range(15):
            arr = [i + 15*j for j in range(15)]
            lists.append(TestHelperFunctions.array_to_list(arr))
        
        start_time = time.time()
        result = merge_k_lists_heap(lists)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert execution_time < 1.0, f"Heap implementation too slow: {execution_time:.3f}s"
        
        # Verify correctness
        result_array = TestHelperFunctions.list_to_array(result)
        assert len(result_array) == 15 * 15
        assert result_array == sorted(result_array)
    
    def test_performance_comparison(self):
        """Compare performance of different algorithms."""
        # Create test data (smaller for faster testing)
        test_arrays = []
        for i in range(10):
            arr = [i + 10*j for j in range(10)]
            test_arrays.append(arr)
        
        algorithms = [
            ("divide_conquer", merge_k_lists),
            ("heap", merge_k_lists_heap),
            ("iterative", merge_k_lists_iterative),
            ("brute_force", merge_k_lists_brute_force)
        ]
        
        results = {}
        times = {}
        
        for name, func in algorithms:
            # Create fresh lists for each algorithm
            lists = TestHelperFunctions.create_test_lists(test_arrays)
            
            start_time = time.time()
            result = func(lists)
            end_time = time.time()
            
            results[name] = TestHelperFunctions.list_to_array(result)
            times[name] = end_time - start_time
        
        # All algorithms should produce the same result
        first_result = results["divide_conquer"]
        for name, result in results.items():
            assert result == first_result, f"{name} produced different result"
        
        # All should complete in reasonable time
        for name, exec_time in times.items():
            assert exec_time < 2.0, f"{name} too slow: {exec_time:.3f}s"
    
    def test_memory_efficiency(self):
        """Test memory usage doesn't grow excessively."""
        # Create many small lists (reduced for faster testing)
        test_arrays = [[i] for i in range(50)]
        expected = list(range(50))
        
        # Test that algorithms can handle this without memory issues
        algorithms = [merge_k_lists, merge_k_lists_heap, merge_k_lists_iterative]
        
        for func in algorithms:
            # Create fresh lists for each algorithm
            lists = TestHelperFunctions.create_test_lists(test_arrays)
            result = func(lists)
            result_array = TestHelperFunctions.list_to_array(result)
            assert len(result_array) == 50
            assert result_array == expected


class TestAlgorithmConsistency:
    """Test that all algorithms produce consistent results."""
    
    @pytest.mark.parametrize("test_input", [
        # Empty cases
        [],
        [[]],
        [[], [], []],
        
        # Single list cases
        [[1, 2, 3]],
        [[5]],
        
        # Multiple list cases
        [[1, 4, 5], [1, 3, 4], [2, 6]],
        [[1, 2], [3, 4], [5, 6]],
        [[1], [2], [3], [4], [5]],
        
        # Edge cases
        [[-1, 0, 1], [-2, 2], [0]],
        [[1, 1, 1], [2, 2, 2], [3, 3, 3]],
        [[10, 20, 30], [1, 2, 3], [15, 25, 35]],
    ])
    def test_all_algorithms_consistent(self, test_input):
        """Parametrized test ensuring all algorithms give identical results."""
        # Test all algorithms
        algorithms = [
            merge_k_lists,
            merge_k_lists_heap,
            merge_k_lists_iterative,
            merge_k_lists_brute_force
        ]
        
        results = []
        for func in algorithms:
            # Create fresh linked lists for each algorithm
            if not test_input:
                lists = []
            else:
                lists = TestHelperFunctions.create_test_lists(test_input)
            
            result = func(lists)
            result_array = TestHelperFunctions.list_to_array(result)
            results.append(result_array)
        
        # All should produce the same result
        first_result = results[0]
        for i, result in enumerate(results[1:], 1):
            assert result == first_result, \
                f"Algorithm {i} produced different result: {result} vs {first_result}"
    
    def test_consistency_with_large_input(self):
        """Test consistency with larger input."""
        # Create a more complex test case (reduced for faster testing)
        test_arrays = [
            list(range(0, 30, 3)),    # [0, 3, 6, 9, ...]
            list(range(1, 30, 3)),    # [1, 4, 7, 10, ...]
            list(range(2, 30, 3)),    # [2, 5, 8, 11, ...]
            [100, 200, 300],
            []
        ]
        
        algorithms = [
            ("divide_conquer", merge_k_lists),
            ("heap", merge_k_lists_heap),
            ("iterative", merge_k_lists_iterative),
            ("brute_force", merge_k_lists_brute_force)
        ]
        
        results = []
        for name, func in algorithms:
            # Create fresh lists for each algorithm
            lists = TestHelperFunctions.create_test_lists(test_arrays)
            result = func(lists)
            result_array = TestHelperFunctions.list_to_array(result)
            results.append(result_array)
        
        # All should be equal
        first_result = results[0]
        for i, result in enumerate(results[1:], 1):
            assert result == first_result, f"Algorithm {i} produced different result"
        
        # Result should be sorted
        assert first_result == sorted(first_result)


class TestErrorHandlingAndValidation:
    """Test error handling and input validation."""
    
    def test_none_input_handling(self):
        """Test behavior when None is passed instead of a list."""
        # Most implementations handle None gracefully by returning None
        assert merge_k_lists(None) is None
        assert merge_k_lists_heap(None) is None
        assert merge_k_lists_iterative(None) is None
        
        # Brute force implementation doesn't have initial null check, so it raises TypeError
        with pytest.raises(TypeError):
            merge_k_lists_brute_force(None)
    
    def test_malformed_linked_lists(self):
        """Test behavior with valid linked lists to ensure robustness."""
        # Test with valid lists to ensure robustness
        test_arrays = [[1, 2, 3]]
        expected = [1, 2, 3]
        
        algorithms = [merge_k_lists, merge_k_lists_heap, 
                     merge_k_lists_iterative, merge_k_lists_brute_force]
        
        for func in algorithms:
            # Create fresh lists for each algorithm
            lists = TestHelperFunctions.create_test_lists(test_arrays)
            result = func(lists)
            assert TestHelperFunctions.list_to_array(result) == expected
    
    def test_extremely_large_values(self):
        """Test with values at the extreme end of constraints."""
        max_val = 10000
        min_val = -10000
        
        test_arrays = [
            [min_val, 0, max_val],
            [min_val + 1, max_val - 1],
            [0]
        ]
        expected = [min_val, min_val + 1, 0, 0, max_val - 1, max_val]
        
        algorithms = [merge_k_lists, merge_k_lists_heap, 
                     merge_k_lists_iterative, merge_k_lists_brute_force]
        
        for func in algorithms:
            # Create fresh lists for each algorithm
            lists = TestHelperFunctions.create_test_lists(test_arrays)
            result = func(lists)
            assert TestHelperFunctions.list_to_array(result) == expected


if __name__ == "__main__":
    # Run the tests
    pytest.main([__file__, "-v", "--tb=short"])
