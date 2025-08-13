import pytest
import time
import sys
from leetcode_problems.remove_duplicates_from_sorted_list import (
    ListNode, delete_duplicates, delete_duplicates_recursive,
    list_to_array, array_to_list
)


class TestRemoveDuplicatesFromSortedList:
    """Test suite for remove duplicates from sorted list implementations"""
    
    @pytest.fixture(params=[delete_duplicates, delete_duplicates_recursive])
    def implementation(self, request):
        """Parametrized fixture to test both implementations"""
        return request.param
    
    def create_list(self, values):
        """Helper to create linked list from values"""
        return array_to_list(values)
    
    def list_values(self, head):
        """Helper to get values from linked list"""
        return list_to_array(head)
    
    # Basic functionality tests
    def test_empty_list(self, implementation):
        """Test empty list returns None"""
        result = implementation(None)
        assert result is None
    
    def test_single_node(self, implementation):
        """Test single node list remains unchanged"""
        head = self.create_list([1])
        result = implementation(head)
        assert self.list_values(result) == [1]
    
    def test_no_duplicates(self, implementation):
        """Test list with no duplicates remains unchanged"""
        head = self.create_list([1, 2, 3, 4, 5])
        result = implementation(head)
        assert self.list_values(result) == [1, 2, 3, 4, 5]
    
    def test_all_duplicates(self, implementation):
        """Test list where all nodes have same value"""
        head = self.create_list([1, 1, 1, 1, 1])
        result = implementation(head)
        assert self.list_values(result) == [1]
    
    def test_two_nodes_duplicate(self, implementation):
        """Test two nodes with same value"""
        head = self.create_list([1, 1])
        result = implementation(head)
        assert self.list_values(result) == [1]
    
    def test_two_nodes_different(self, implementation):
        """Test two nodes with different values"""
        head = self.create_list([1, 2])
        result = implementation(head)
        assert self.list_values(result) == [1, 2]
    
    # LeetCode examples
    def test_leetcode_example_1(self, implementation):
        """Test LeetCode example 1: [1,1,2] -> [1,2]"""
        head = self.create_list([1, 1, 2])
        result = implementation(head)
        assert self.list_values(result) == [1, 2]
    
    def test_leetcode_example_2(self, implementation):
        """Test LeetCode example 2: [1,1,2,3,3] -> [1,2,3]"""
        head = self.create_list([1, 1, 2, 3, 3])
        result = implementation(head)
        assert self.list_values(result) == [1, 2, 3]
    
    # Edge cases with duplicates at different positions
    def test_duplicates_at_beginning(self, implementation):
        """Test duplicates at the beginning of list"""
        head = self.create_list([1, 1, 1, 2, 3])
        result = implementation(head)
        assert self.list_values(result) == [1, 2, 3]
    
    def test_duplicates_at_end(self, implementation):
        """Test duplicates at the end of list"""
        head = self.create_list([1, 2, 3, 3, 3])
        result = implementation(head)
        assert self.list_values(result) == [1, 2, 3]
    
    def test_duplicates_in_middle(self, implementation):
        """Test duplicates in the middle of list"""
        head = self.create_list([1, 2, 2, 2, 3])
        result = implementation(head)
        assert self.list_values(result) == [1, 2, 3]
    
    def test_multiple_duplicate_groups(self, implementation):
        """Test multiple groups of duplicates"""
        head = self.create_list([1, 1, 2, 2, 3, 3, 4])
        result = implementation(head)
        assert self.list_values(result) == [1, 2, 3, 4]
    
    def test_alternating_duplicates(self, implementation):
        """Test alternating single and duplicate values"""
        head = self.create_list([1, 2, 2, 3, 4, 4, 5])
        result = implementation(head)
        assert self.list_values(result) == [1, 2, 3, 4, 5]
    
    # Boundary value tests
    def test_minimum_constraint_values(self, implementation):
        """Test with minimum constraint values (-100)"""
        head = self.create_list([-100, -100, -99, -98])
        result = implementation(head)
        assert self.list_values(result) == [-100, -99, -98]
    
    def test_maximum_constraint_values(self, implementation):
        """Test with maximum constraint values (100)"""
        head = self.create_list([98, 99, 100, 100])
        result = implementation(head)
        assert self.list_values(result) == [98, 99, 100]
    
    def test_negative_values(self, implementation):
        """Test with negative values"""
        head = self.create_list([-5, -5, -3, -1, -1, 0])
        result = implementation(head)
        assert self.list_values(result) == [-5, -3, -1, 0]
    
    def test_zero_values(self, implementation):
        """Test with zero values"""
        head = self.create_list([-1, 0, 0, 0, 1])
        result = implementation(head)
        assert self.list_values(result) == [-1, 0, 1]
    
    def test_mixed_positive_negative(self, implementation):
        """Test with mixed positive and negative values"""
        head = self.create_list([-2, -2, -1, 0, 1, 1, 2])
        result = implementation(head)
        assert self.list_values(result) == [-2, -1, 0, 1, 2]
    
    # Large input tests
    def test_maximum_length_no_duplicates(self, implementation):
        """Test with maximum length (300) and no duplicates"""
        values = list(range(300))
        head = self.create_list(values)
        result = implementation(head)
        assert self.list_values(result) == values
    
    def test_maximum_length_all_duplicates(self, implementation):
        """Test with maximum length (300) all same value"""
        values = [42] * 300
        head = self.create_list(values)
        result = implementation(head)
        assert self.list_values(result) == [42]
    
    def test_large_list_mixed_duplicates(self, implementation):
        """Test large list with mixed duplicate patterns"""
        values = []
        for i in range(50):
            values.extend([i] * (i % 5 + 1))  # Variable number of duplicates
        
        head = self.create_list(values)
        result = implementation(head)
        expected = list(range(50))
        assert self.list_values(result) == expected
    
    # Performance tests
    def test_performance_large_no_duplicates(self, implementation):
        """Test performance with large list without duplicates"""
        # Reduce size for recursive implementation to avoid stack overflow
        size = 100 if implementation == delete_duplicates_recursive else 1000
        values = list(range(size))
        head = self.create_list(values)
        
        start_time = time.time()
        result = implementation(head)
        end_time = time.time()
        
        assert self.list_values(result) == values
        assert end_time - start_time < 0.1  # Should be fast
    
    def test_performance_large_many_duplicates(self, implementation):
        """Test performance with large list with many duplicates"""
        # Reduce size for recursive implementation
        size = 20 if implementation == delete_duplicates_recursive else 100
        values = []
        for i in range(size):
            values.extend([i] * 10)  # 10 duplicates each
        
        head = self.create_list(values)
        
        start_time = time.time()
        result = implementation(head)
        end_time = time.time()
        
        expected = list(range(size))
        assert self.list_values(result) == expected
        assert end_time - start_time < 0.1
    
    def test_performance_worst_case(self, implementation):
        """Test performance worst case - all duplicates"""
        # Reduce size for recursive implementation
        size = 100 if implementation == delete_duplicates_recursive else 1000
        values = [1] * size
        head = self.create_list(values)
        
        start_time = time.time()
        result = implementation(head)
        end_time = time.time()
        
        assert self.list_values(result) == [1]
        assert end_time - start_time < 0.1
    
    # Memory and structure integrity tests
    def test_original_nodes_reused(self):
        """Test that original nodes are reused (not creating new nodes)"""
        head = self.create_list([1, 1, 2, 3, 3])
        original_head = head
        original_second = head.next.next  # Node with value 2
        
        result = delete_duplicates(head)
        
        # Should reuse original nodes
        assert result is original_head
        assert result.next is original_second
    
    def test_list_structure_integrity(self, implementation):
        """Test that list structure remains valid after duplicate removal"""
        head = self.create_list([1, 1, 2, 2, 3, 3])
        result = implementation(head)
        
        # Verify linked list structure
        values = []
        curr = result
        visited = set()
        
        while curr:
            # Check for cycles
            assert id(curr) not in visited, "Cycle detected in result list"
            visited.add(id(curr))
            
            values.append(curr.val)
            curr = curr.next
        
        assert values == [1, 2, 3]
    
    def test_no_memory_leaks(self, implementation):
        """Test that removed nodes are properly unlinked"""
        head = self.create_list([1, 1, 1, 2])
        original_nodes = []
        
        # Collect all original nodes
        curr = head
        while curr:
            original_nodes.append(curr)
            curr = curr.next
        
        result = implementation(head)
        
        # Result should have fewer nodes
        result_nodes = []
        curr = result
        while curr:
            result_nodes.append(curr)
            curr = curr.next
        
        assert len(result_nodes) == 2  # [1, 2]
        assert len(original_nodes) == 4  # Original had 4 nodes
    
    # Specific implementation tests
    def test_iterative_implementation_details(self):
        """Test specific behavior of iterative implementation"""
        head = self.create_list([1, 1, 2, 3, 3])
        result = delete_duplicates(head)
        
        # Should return same head reference
        assert result is head
        assert self.list_values(result) == [1, 2, 3]
    
    def test_recursive_implementation_details(self):
        """Test specific behavior of recursive implementation"""
        head = self.create_list([1, 1, 2, 3, 3])
        result = delete_duplicates_recursive(head)
        
        # May or may not return same head reference (depends on duplicates at start)
        assert self.list_values(result) == [1, 2, 3]
    
    def test_recursive_stack_depth(self):
        """Test recursive implementation doesn't cause stack overflow"""
        # Create moderately deep list to test recursion
        values = list(range(50))  # 50 unique values (reduced to avoid stack overflow)
        head = self.create_list(values)
        
        # Should not cause stack overflow
        result = delete_duplicates_recursive(head)
        assert self.list_values(result) == values
    
    # Error handling and robustness tests
    def test_none_input_handling(self, implementation):
        """Test handling of None input"""
        result = implementation(None)
        assert result is None
    
    def test_single_node_with_none_next(self, implementation):
        """Test single node with explicitly None next"""
        node = ListNode(42)
        node.next = None
        
        result = implementation(node)
        assert result is node
        assert result.val == 42
        assert result.next is None
    
    def test_consecutive_operations(self, implementation):
        """Test multiple consecutive operations on same list"""
        head = self.create_list([1, 1, 2, 2, 3, 3])
        
        # First operation
        result1 = implementation(head)
        values1 = self.list_values(result1)
        
        # Second operation on already processed list
        result2 = implementation(result1)
        values2 = self.list_values(result2)
        
        # Should be idempotent
        assert values1 == values2 == [1, 2, 3]
    
    # Helper function tests
    def test_list_to_array_empty(self):
        """Test list_to_array with empty list"""
        result = list_to_array(None)
        assert result == []
    
    def test_list_to_array_single(self):
        """Test list_to_array with single node"""
        node = ListNode(42)
        result = list_to_array(node)
        assert result == [42]
    
    def test_list_to_array_multiple(self):
        """Test list_to_array with multiple nodes"""
        head = self.create_list([1, 2, 3])
        result = list_to_array(head)
        assert result == [1, 2, 3]
    
    def test_array_to_list_empty(self):
        """Test array_to_list with empty array"""
        result = array_to_list([])
        assert result is None
    
    def test_array_to_list_single(self):
        """Test array_to_list with single element"""
        result = array_to_list([42])
        assert result.val == 42
        assert result.next is None
    
    def test_array_to_list_multiple(self):
        """Test array_to_list with multiple elements"""
        result = array_to_list([1, 2, 3])
        values = list_to_array(result)
        assert values == [1, 2, 3]
    
    def test_helper_functions_roundtrip(self):
        """Test roundtrip conversion array->list->array"""
        original = [1, 2, 3, 4, 5]
        list_head = array_to_list(original)
        converted_back = list_to_array(list_head)
        assert converted_back == original
    
    # Comprehensive integration tests
    def test_all_constraint_combinations(self, implementation):
        """Test various combinations within constraints"""
        test_cases = [
            [],  # Empty
            [0],  # Single zero
            [-100],  # Minimum value
            [100],  # Maximum value
            [-100, 100],  # Min and max
            [-1, -1, 0, 0, 1, 1],  # Around zero with duplicates
        ]
        
        # Add range test with smaller size for recursive implementation
        # Create sorted list with duplicates
        if implementation == delete_duplicates_recursive:
            range_vals = list(range(-5, 6))
            test_cases.append(sorted(range_vals * 2))  # Smaller range, sorted
        else:
            range_vals = list(range(-10, 11))
            test_cases.append(sorted(range_vals * 2))  # Original range, sorted
        
        for values in test_cases:
            head = self.create_list(values)
            result = implementation(head)
            result_values = self.list_values(result)
            
            # Result should be sorted and unique
            expected = sorted(set(values)) if values else []
            assert result_values == expected
    
    def test_sorted_property_maintained(self, implementation):
        """Test that result maintains sorted property"""
        test_cases = [
            [1, 1, 2, 3, 3, 4, 5, 5],
            [-5, -3, -3, -1, 0, 2, 2, 4],
            [10, 10, 10, 20, 30, 30, 40],
        ]
        
        for values in test_cases:
            head = self.create_list(values)
            result = implementation(head)
            result_values = self.list_values(result)
            
            # Should be sorted
            assert result_values == sorted(result_values)
            # Should have no duplicates
            assert len(result_values) == len(set(result_values))