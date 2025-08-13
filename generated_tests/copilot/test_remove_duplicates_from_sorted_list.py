import pytest
import time
from typing import Optional, List
from leetcode_problems.remove_duplicates_from_sorted_list import (
    ListNode, 
    delete_duplicates, 
    delete_duplicates_recursive,
    list_to_array,
    array_to_list
)


class TestRemoveDuplicatesFromSortedList:
    """Comprehensive test suite for LeetCode Problem 83: Remove Duplicates from Sorted List"""
    
    def setup_method(self):
        """Setup method to prepare test environment"""
        pass
    
    # ==================== HELPER FUNCTION TESTS ====================
    
    def test_array_to_list_conversion(self):
        """Test conversion from array to linked list"""
        # Test empty array
        assert array_to_list([]) is None
        
        # Test single element
        head = array_to_list([1])
        assert head.val == 1
        assert head.next is None
        
        # Test multiple elements
        head = array_to_list([1, 2, 3])
        assert head.val == 1
        assert head.next.val == 2
        assert head.next.next.val == 3
        assert head.next.next.next is None
    
    def test_list_to_array_conversion(self):
        """Test conversion from linked list to array"""
        # Test empty list
        assert list_to_array(None) == []
        
        # Test single element
        head = ListNode(1)
        assert list_to_array(head) == [1]
        
        # Test multiple elements
        head = ListNode(1)
        head.next = ListNode(2)
        head.next.next = ListNode(3)
        assert list_to_array(head) == [1, 2, 3]
    
    def test_helper_functions_roundtrip(self):
        """Test that array -> list -> array conversion preserves data"""
        test_arrays = [
            [],
            [1],
            [1, 2, 3],
            [1, 1, 2, 3, 3],
            [-100, -50, 0, 50, 100],
            [5, 5, 5, 5, 5]
        ]
        
        for arr in test_arrays:
            head = array_to_list(arr)
            result = list_to_array(head)
            assert result == arr, f"Roundtrip failed for {arr}"
    
    # ==================== BASIC FUNCTIONALITY TESTS ====================
    
    def test_empty_list_iterative(self):
        """Test delete_duplicates with empty list"""
        result = delete_duplicates(None)
        assert result is None
    
    def test_empty_list_recursive(self):
        """Test delete_duplicates_recursive with empty list"""
        result = delete_duplicates_recursive(None)
        assert result is None
    
    def test_single_node_iterative(self):
        """Test delete_duplicates with single node"""
        head = array_to_list([1])
        result = delete_duplicates(head)
        assert list_to_array(result) == [1]
    
    def test_single_node_recursive(self):
        """Test delete_duplicates_recursive with single node"""
        head = array_to_list([1])
        result = delete_duplicates_recursive(head)
        assert list_to_array(result) == [1]
    
    def test_no_duplicates_iterative(self):
        """Test delete_duplicates with no duplicates"""
        head = array_to_list([1, 2, 3, 4, 5])
        result = delete_duplicates(head)
        assert list_to_array(result) == [1, 2, 3, 4, 5]
    
    def test_no_duplicates_recursive(self):
        """Test delete_duplicates_recursive with no duplicates"""
        head = array_to_list([1, 2, 3, 4, 5])
        result = delete_duplicates_recursive(head)
        assert list_to_array(result) == [1, 2, 3, 4, 5]
    
    # ==================== LEETCODE EXAMPLE TESTS ====================
    
    def test_leetcode_example_1_iterative(self):
        """Test LeetCode Example 1: [1,1,2] -> [1,2] (iterative)"""
        head = array_to_list([1, 1, 2])
        result = delete_duplicates(head)
        assert list_to_array(result) == [1, 2]
    
    def test_leetcode_example_1_recursive(self):
        """Test LeetCode Example 1: [1,1,2] -> [1,2] (recursive)"""
        head = array_to_list([1, 1, 2])
        result = delete_duplicates_recursive(head)
        assert list_to_array(result) == [1, 2]
    
    def test_leetcode_example_2_iterative(self):
        """Test LeetCode Example 2: [1,1,2,3,3] -> [1,2,3] (iterative)"""
        head = array_to_list([1, 1, 2, 3, 3])
        result = delete_duplicates(head)
        assert list_to_array(result) == [1, 2, 3]
    
    def test_leetcode_example_2_recursive(self):
        """Test LeetCode Example 2: [1,1,2,3,3] -> [1,2,3] (recursive)"""
        head = array_to_list([1, 1, 2, 3, 3])
        result = delete_duplicates_recursive(head)
        assert list_to_array(result) == [1, 2, 3]
    
    # ==================== DUPLICATE PATTERN TESTS ====================
    
    def test_all_duplicates_iterative(self):
        """Test delete_duplicates when all elements are duplicates"""
        head = array_to_list([5, 5, 5, 5, 5])
        result = delete_duplicates(head)
        assert list_to_array(result) == [5]
    
    def test_all_duplicates_recursive(self):
        """Test delete_duplicates_recursive when all elements are duplicates"""
        head = array_to_list([5, 5, 5, 5, 5])
        result = delete_duplicates_recursive(head)
        assert list_to_array(result) == [5]
    
    def test_duplicates_at_beginning_iterative(self):
        """Test delete_duplicates with duplicates at the beginning"""
        head = array_to_list([1, 1, 1, 2, 3, 4])
        result = delete_duplicates(head)
        assert list_to_array(result) == [1, 2, 3, 4]
    
    def test_duplicates_at_beginning_recursive(self):
        """Test delete_duplicates_recursive with duplicates at the beginning"""
        head = array_to_list([1, 1, 1, 2, 3, 4])
        result = delete_duplicates_recursive(head)
        assert list_to_array(result) == [1, 2, 3, 4]
    
    def test_duplicates_at_end_iterative(self):
        """Test delete_duplicates with duplicates at the end"""
        head = array_to_list([1, 2, 3, 4, 4, 4])
        result = delete_duplicates(head)
        assert list_to_array(result) == [1, 2, 3, 4]
    
    def test_duplicates_at_end_recursive(self):
        """Test delete_duplicates_recursive with duplicates at the end"""
        head = array_to_list([1, 2, 3, 4, 4, 4])
        result = delete_duplicates_recursive(head)
        assert list_to_array(result) == [1, 2, 3, 4]
    
    def test_duplicates_in_middle_iterative(self):
        """Test delete_duplicates with duplicates in the middle"""
        head = array_to_list([1, 2, 2, 2, 3, 4])
        result = delete_duplicates(head)
        assert list_to_array(result) == [1, 2, 3, 4]
    
    def test_duplicates_in_middle_recursive(self):
        """Test delete_duplicates_recursive with duplicates in the middle"""
        head = array_to_list([1, 2, 2, 2, 3, 4])
        result = delete_duplicates_recursive(head)
        assert list_to_array(result) == [1, 2, 3, 4]
    
    def test_multiple_duplicate_groups_iterative(self):
        """Test delete_duplicates with multiple groups of duplicates"""
        head = array_to_list([1, 1, 2, 2, 3, 3, 4, 4])
        result = delete_duplicates(head)
        assert list_to_array(result) == [1, 2, 3, 4]
    
    def test_multiple_duplicate_groups_recursive(self):
        """Test delete_duplicates_recursive with multiple groups of duplicates"""
        head = array_to_list([1, 1, 2, 2, 3, 3, 4, 4])
        result = delete_duplicates_recursive(head)
        assert list_to_array(result) == [1, 2, 3, 4]
    
    def test_alternating_patterns_iterative(self):
        """Test delete_duplicates with alternating duplicate patterns"""
        head = array_to_list([1, 2, 2, 3, 4, 4, 5])
        result = delete_duplicates(head)
        assert list_to_array(result) == [1, 2, 3, 4, 5]
    
    def test_alternating_patterns_recursive(self):
        """Test delete_duplicates_recursive with alternating duplicate patterns"""
        head = array_to_list([1, 2, 2, 3, 4, 4, 5])
        result = delete_duplicates_recursive(head)
        assert list_to_array(result) == [1, 2, 3, 4, 5]
    
    # ==================== EDGE CASES AND BOUNDARY CONDITIONS ====================
    
    def test_two_identical_nodes_iterative(self):
        """Test delete_duplicates with exactly two identical nodes"""
        head = array_to_list([1, 1])
        result = delete_duplicates(head)
        assert list_to_array(result) == [1]
    
    def test_two_identical_nodes_recursive(self):
        """Test delete_duplicates_recursive with exactly two identical nodes"""
        head = array_to_list([1, 1])
        result = delete_duplicates_recursive(head)
        assert list_to_array(result) == [1]
    
    def test_two_different_nodes_iterative(self):
        """Test delete_duplicates with exactly two different nodes"""
        head = array_to_list([1, 2])
        result = delete_duplicates(head)
        assert list_to_array(result) == [1, 2]
    
    def test_two_different_nodes_recursive(self):
        """Test delete_duplicates_recursive with exactly two different nodes"""
        head = array_to_list([1, 2])
        result = delete_duplicates_recursive(head)
        assert list_to_array(result) == [1, 2]
    
    def test_constraint_boundary_values_iterative(self):
        """Test delete_duplicates with constraint boundary values (-100, 100)"""
        head = array_to_list([-100, -100, 0, 0, 100, 100])
        result = delete_duplicates(head)
        assert list_to_array(result) == [-100, 0, 100]
    
    def test_constraint_boundary_values_recursive(self):
        """Test delete_duplicates_recursive with constraint boundary values"""
        head = array_to_list([-100, -100, 0, 0, 100, 100])
        result = delete_duplicates_recursive(head)
        assert list_to_array(result) == [-100, 0, 100]
    
    def test_negative_values_iterative(self):
        """Test delete_duplicates with negative values"""
        head = array_to_list([-5, -5, -3, -3, -1, -1])
        result = delete_duplicates(head)
        assert list_to_array(result) == [-5, -3, -1]
    
    def test_negative_values_recursive(self):
        """Test delete_duplicates_recursive with negative values"""
        head = array_to_list([-5, -5, -3, -3, -1, -1])
        result = delete_duplicates_recursive(head)
        assert list_to_array(result) == [-5, -3, -1]
    
    def test_zero_values_iterative(self):
        """Test delete_duplicates with zero values"""
        head = array_to_list([0, 0, 0, 0])
        result = delete_duplicates(head)
        assert list_to_array(result) == [0]
    
    def test_zero_values_recursive(self):
        """Test delete_duplicates_recursive with zero values"""
        head = array_to_list([0, 0, 0, 0])
        result = delete_duplicates_recursive(head)
        assert list_to_array(result) == [0]
    
    # ==================== PERFORMANCE AND STRESS TESTS ====================
    
    def test_large_list_no_duplicates_iterative(self):
        """Test delete_duplicates performance with large list without duplicates"""
        large_list = list(range(100))  # [0, 1, 2, ..., 99]
        head = array_to_list(large_list)
        
        start_time = time.time()
        result = delete_duplicates(head)
        end_time = time.time()
        
        assert list_to_array(result) == large_list
        assert (end_time - start_time) < 0.1  # Should complete quickly
    
    def test_large_list_no_duplicates_recursive(self):
        """Test delete_duplicates_recursive performance with large list without duplicates"""
        large_list = list(range(100))  # [0, 1, 2, ..., 99]
        head = array_to_list(large_list)
        
        start_time = time.time()
        result = delete_duplicates_recursive(head)
        end_time = time.time()
        
        assert list_to_array(result) == large_list
        assert (end_time - start_time) < 0.1  # Should complete quickly
    
    def test_large_list_all_duplicates_iterative(self):
        """Test delete_duplicates performance with large list of all duplicates"""
        large_list = [1] * 100  # [1, 1, 1, ..., 1] (100 times)
        head = array_to_list(large_list)
        
        start_time = time.time()
        result = delete_duplicates(head)
        end_time = time.time()
        
        assert list_to_array(result) == [1]
        assert (end_time - start_time) < 0.1  # Should complete quickly
    
    def test_large_list_all_duplicates_recursive(self):
        """Test delete_duplicates_recursive performance with large list of all duplicates"""
        large_list = [1] * 100  # [1, 1, 1, ..., 1] (100 times)
        head = array_to_list(large_list)
        
        start_time = time.time()
        result = delete_duplicates_recursive(head)
        end_time = time.time()
        
        assert list_to_array(result) == [1]
        assert (end_time - start_time) < 0.1  # Should complete quickly
    
    def test_maximum_constraint_list_iterative(self):
        """Test delete_duplicates with maximum constraint list (300 nodes)"""
        # Create list with pattern: [1,1,2,2,3,3,...,150,150]
        large_list = []
        for i in range(1, 151):  # 150 unique values, each duplicated = 300 nodes
            large_list.extend([i, i])
        
        head = array_to_list(large_list)
        result = delete_duplicates(head)
        expected = list(range(1, 151))
        
        assert list_to_array(result) == expected
    
    def test_maximum_constraint_list_recursive(self):
        """Test delete_duplicates_recursive with maximum constraint list (300 nodes)"""
        # Create list with pattern: [1,1,2,2,3,3,...,150,150]
        large_list = []
        for i in range(1, 151):  # 150 unique values, each duplicated = 300 nodes
            large_list.extend([i, i])
        
        head = array_to_list(large_list)
        result = delete_duplicates_recursive(head)
        expected = list(range(1, 151))
        
        assert list_to_array(result) == expected
    
    # ==================== ALGORITHM COMPARISON TESTS ====================
    
    def test_iterative_vs_recursive_consistency(self):
        """Test that iterative and recursive solutions produce identical results"""
        test_cases = [
            [],
            [1],
            [1, 1],
            [1, 2],
            [1, 1, 2],
            [1, 1, 2, 3, 3],
            [1, 1, 1, 1, 1],
            [1, 2, 2, 3, 3, 4, 4, 5],
            [-5, -5, -3, -1, 0, 0, 1, 1],
            list(range(10)),
            [5] * 10
        ]
        
        for test_case in test_cases:
            head1 = array_to_list(test_case.copy())
            head2 = array_to_list(test_case.copy())
            
            result1 = delete_duplicates(head1)
            result2 = delete_duplicates_recursive(head2)
            
            array1 = list_to_array(result1)
            array2 = list_to_array(result2)
            
            assert array1 == array2, f"Inconsistency for input {test_case}: iterative={array1}, recursive={array2}"
    
    # ==================== MEMORY AND OBJECT INTEGRITY TESTS ====================
    
    def test_original_nodes_preserved_when_possible_iterative(self):
        """Test that delete_duplicates preserves original nodes when possible"""
        head = array_to_list([1, 2, 3])
        original_head = head
        
        result = delete_duplicates(head)
        
        # Head should be the same object (no duplicates to remove)
        assert result is original_head
        assert result.val == 1
        assert result.next.val == 2
        assert result.next.next.val == 3
    
    def test_memory_cleanup_iterative(self):
        """Test that delete_duplicates properly unlinks duplicate nodes"""
        head = array_to_list([1, 1, 2])
        original_second_node = head.next
        
        result = delete_duplicates(head)
        
        # The duplicate node should be unlinked
        assert result.val == 1
        assert result.next.val == 2
        # Original second node should not be in the final list
        assert result.next is not original_second_node
    
    def test_node_value_integrity_iterative(self):
        """Test that node values remain unchanged during processing"""
        original_values = [1, 1, 2, 3, 3, 4]
        head = array_to_list(original_values)
        
        # Store references to all nodes before processing
        nodes = []
        curr = head
        while curr:
            nodes.append((curr, curr.val))
            curr = curr.next
        
        result = delete_duplicates(head)
        
        # Verify that node values weren't modified
        for node, original_val in nodes:
            assert node.val == original_val, "Node value was modified during processing"
    
    # ==================== PARAMETRIZED TESTS ====================
    
    @pytest.mark.parametrize("input_list,expected", [
        # Basic cases
        ([], []),
        ([1], [1]),
        ([1, 2], [1, 2]),
        ([1, 1], [1]),
        
        # LeetCode examples
        ([1, 1, 2], [1, 2]),
        ([1, 1, 2, 3, 3], [1, 2, 3]),
        
        # Various duplicate patterns
        ([1, 1, 1], [1]),
        ([1, 2, 2, 3], [1, 2, 3]),
        ([1, 2, 3, 3], [1, 2, 3]),
        ([1, 1, 2, 2, 3, 3], [1, 2, 3]),
        
        # Edge values
        ([-100, -100, 100, 100], [-100, 100]),
        ([0, 0, 0], [0]),
        ([-1, -1, 0, 1, 1], [-1, 0, 1]),
        
        # No duplicates
        ([1, 2, 3, 4, 5], [1, 2, 3, 4, 5]),
        ([-5, -3, -1, 1, 3, 5], [-5, -3, -1, 1, 3, 5]),
    ])
    def test_parametrized_iterative(self, input_list, expected):
        """Parametrized test for delete_duplicates (iterative)"""
        head = array_to_list(input_list)
        result = delete_duplicates(head)
        assert list_to_array(result) == expected
    
    @pytest.mark.parametrize("input_list,expected", [
        # Basic cases
        ([], []),
        ([1], [1]),
        ([1, 2], [1, 2]),
        ([1, 1], [1]),
        
        # LeetCode examples
        ([1, 1, 2], [1, 2]),
        ([1, 1, 2, 3, 3], [1, 2, 3]),
        
        # Various duplicate patterns
        ([1, 1, 1], [1]),
        ([1, 2, 2, 3], [1, 2, 3]),
        ([1, 2, 3, 3], [1, 2, 3]),
        ([1, 1, 2, 2, 3, 3], [1, 2, 3]),
        
        # Edge values
        ([-100, -100, 100, 100], [-100, 100]),
        ([0, 0, 0], [0]),
        ([-1, -1, 0, 1, 1], [-1, 0, 1]),
        
        # No duplicates
        ([1, 2, 3, 4, 5], [1, 2, 3, 4, 5]),
        ([-5, -3, -1, 1, 3, 5], [-5, -3, -1, 1, 3, 5]),
    ])
    def test_parametrized_recursive(self, input_list, expected):
        """Parametrized test for delete_duplicates_recursive"""
        head = array_to_list(input_list)
        result = delete_duplicates_recursive(head)
        assert list_to_array(result) == expected
    
    # ==================== PROPERTY-BASED TESTS ====================
    
    def test_result_length_property_iterative(self):
        """Property test: result length should be <= input length (iterative)"""
        test_cases = [
            [1, 1, 2, 3, 3],
            [1, 1, 1, 1, 1],
            [1, 2, 3, 4, 5],
            [],
            [1]
        ]
        
        for test_case in test_cases:
            head = array_to_list(test_case)
            result = delete_duplicates(head)
            result_array = list_to_array(result)
            
            assert len(result_array) <= len(test_case), f"Result length {len(result_array)} > input length {len(test_case)}"
    
    def test_sorted_order_property_iterative(self):
        """Property test: result should maintain sorted order (iterative)"""
        test_cases = [
            [1, 1, 2, 3, 3],
            [1, 2, 2, 2, 3, 4, 4],
            [-5, -3, -1, 0, 1, 1, 2],
            [1]
        ]
        
        for test_case in test_cases:
            head = array_to_list(test_case)
            result = delete_duplicates(head)
            result_array = list_to_array(result)
            
            # Check if result is sorted
            for i in range(len(result_array) - 1):
                assert result_array[i] <= result_array[i + 1], f"Result not sorted: {result_array}"
    
    def test_unique_elements_property_iterative(self):
        """Property test: result should contain only unique elements (iterative)"""
        test_cases = [
            [1, 1, 2, 3, 3],
            [1, 1, 1, 1, 1],
            [1, 2, 2, 3, 4, 4, 5],
        ]
        
        for test_case in test_cases:
            head = array_to_list(test_case)
            result = delete_duplicates(head)
            result_array = list_to_array(result)
            
            # Check if all elements are unique
            unique_elements = set(result_array)
            assert len(unique_elements) == len(result_array), f"Duplicates found in result: {result_array}"
    
    # ==================== ERROR HANDLING AND ROBUSTNESS TESTS ====================
    
    def test_none_input_handling_iterative(self):
        """Test delete_duplicates handles None input gracefully"""
        result = delete_duplicates(None)
        assert result is None
    
    def test_none_input_handling_recursive(self):
        """Test delete_duplicates_recursive handles None input gracefully"""
        result = delete_duplicates_recursive(None)
        assert result is None
    
    def test_single_node_with_none_next_iterative(self):
        """Test delete_duplicates with single node having None next"""
        node = ListNode(42)
        node.next = None
        result = delete_duplicates(node)
        assert result.val == 42
        assert result.next is None
    
    def test_single_node_with_none_next_recursive(self):
        """Test delete_duplicates_recursive with single node having None next"""
        node = ListNode(42)
        node.next = None
        result = delete_duplicates_recursive(node)
        assert result.val == 42
        assert result.next is None


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v", "--tb=short"])
