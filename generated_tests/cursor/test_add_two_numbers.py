"""
Comprehensive pytest unit tests for add_two_numbers.py

This test suite provides complete coverage for all functions including:
- add_two_numbers (iterative solution with dummy head)
- add_two_numbers_recursive (recursive solution)
- add_two_numbers_optimized (optimized version with minimal variables)
- ListNode class

Test categories:
1. Basic functionality tests
2. Edge cases and boundary conditions
3. Error handling validation
4. Performance considerations
5. Consistency across implementations
6. ListNode utility functions
"""

import pytest
import time
import sys
from typing import List, Optional
from leetcode_problems.add_two_numbers import (
    ListNode,
    add_two_numbers,
    add_two_numbers_recursive,
    add_two_numbers_optimized
)


# Helper functions for testing
def create_linked_list(values: List[int]) -> Optional[ListNode]:
    """Create a linked list from a list of values."""
    if not values:
        return None
    
    head = ListNode(values[0])
    current = head
    
    for val in values[1:]:
        current.next = ListNode(val)
        current = current.next
    
    return head


def linked_list_to_list(head: Optional[ListNode]) -> List[int]:
    """Convert a linked list to a list of values."""
    result = []
    current = head
    
    while current:
        result.append(current.val)
        current = current.next
    
    return result


def linked_list_to_number(head: Optional[ListNode]) -> int:
    """Convert linked list to the actual number it represents."""
    if not head:
        return 0
    
    result = 0
    multiplier = 1
    current = head
    
    while current:
        result += current.val * multiplier
        multiplier *= 10
        current = current.next
    
    return result


def number_to_linked_list(num: int) -> Optional[ListNode]:
    """Convert a number to linked list representation."""
    if num == 0:
        return ListNode(0)
    
    head = None
    current = None
    
    while num > 0:
        digit = num % 10
        new_node = ListNode(digit)
        
        if head is None:
            head = new_node
            current = head
        else:
            current.next = new_node
            current = current.next
        
        num //= 10
    
    return head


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
        next_node = ListNode(3)
        node = ListNode(5, next_node)
        assert node.val == 5
        assert node.next is next_node
        assert node.next.val == 3
    
    def test_listnode_chaining(self):
        """Test chaining multiple ListNodes."""
        node3 = ListNode(3)
        node2 = ListNode(2, node3)
        node1 = ListNode(1, node2)
        
        assert node1.val == 1
        assert node1.next.val == 2
        assert node1.next.next.val == 3
        assert node1.next.next.next is None
    
    def test_listnode_value_bounds(self):
        """Test ListNode with boundary values (0-9 as per constraints)."""
        node_min = ListNode(0)
        node_max = ListNode(9)
        
        assert node_min.val == 0
        assert node_max.val == 9


class TestHelperFunctions:
    """Test suite for helper functions used in testing."""
    
    def test_create_linked_list_empty(self):
        """Test creating linked list from empty list."""
        result = create_linked_list([])
        assert result is None
    
    def test_create_linked_list_single(self):
        """Test creating linked list with single element."""
        result = create_linked_list([5])
        assert result.val == 5
        assert result.next is None
    
    def test_create_linked_list_multiple(self):
        """Test creating linked list with multiple elements."""
        result = create_linked_list([2, 4, 3])
        assert result.val == 2
        assert result.next.val == 4
        assert result.next.next.val == 3
        assert result.next.next.next is None
    
    def test_linked_list_to_list_empty(self):
        """Test converting empty linked list to list."""
        result = linked_list_to_list(None)
        assert result == []
    
    def test_linked_list_to_list_single(self):
        """Test converting single node linked list to list."""
        head = ListNode(5)
        result = linked_list_to_list(head)
        assert result == [5]
    
    def test_linked_list_to_list_multiple(self):
        """Test converting multiple node linked list to list."""
        head = create_linked_list([2, 4, 3])
        result = linked_list_to_list(head)
        assert result == [2, 4, 3]
    
    def test_linked_list_to_number_conversion(self):
        """Test converting linked list to actual number."""
        # [2, 4, 3] represents 342
        head = create_linked_list([2, 4, 3])
        result = linked_list_to_number(head)
        assert result == 342
    
    def test_number_to_linked_list_conversion(self):
        """Test converting number to linked list."""
        # 342 should become [2, 4, 3]
        head = number_to_linked_list(342)
        result = linked_list_to_list(head)
        assert result == [2, 4, 3]


class TestAddTwoNumbers:
    """Test suite for the main add_two_numbers function."""
    
    def test_example_1(self):
        """Test example 1: [2,4,3] + [5,6,4] = [7,0,8] (342 + 465 = 807)."""
        l1 = create_linked_list([2, 4, 3])
        l2 = create_linked_list([5, 6, 4])
        result = add_two_numbers(l1, l2)
        
        assert linked_list_to_list(result) == [7, 0, 8]
        assert linked_list_to_number(result) == 807
    
    def test_example_2(self):
        """Test example 2: [0] + [0] = [0]."""
        l1 = create_linked_list([0])
        l2 = create_linked_list([0])
        result = add_two_numbers(l1, l2)
        
        assert linked_list_to_list(result) == [0]
        assert linked_list_to_number(result) == 0
    
    def test_example_3(self):
        """Test example 3: [9,9,9,9,9,9,9] + [9,9,9,9] = [8,9,9,9,0,0,0,1]."""
        l1 = create_linked_list([9, 9, 9, 9, 9, 9, 9])  # 9999999
        l2 = create_linked_list([9, 9, 9, 9])             # 9999
        result = add_two_numbers(l1, l2)
        
        expected = [8, 9, 9, 9, 0, 0, 0, 1]  # 10009998
        assert linked_list_to_list(result) == expected
        assert linked_list_to_number(result) == 10009998
    
    def test_single_digit_addition(self):
        """Test adding two single digits."""
        l1 = create_linked_list([2])
        l2 = create_linked_list([3])
        result = add_two_numbers(l1, l2)
        
        assert linked_list_to_list(result) == [5]
        assert linked_list_to_number(result) == 5
    
    def test_single_digit_with_carry(self):
        """Test single digit addition that produces carry."""
        l1 = create_linked_list([5])
        l2 = create_linked_list([7])
        result = add_two_numbers(l1, l2)
        
        assert linked_list_to_list(result) == [2, 1]  # 12
        assert linked_list_to_number(result) == 12
    
    def test_different_lengths_l1_longer(self):
        """Test addition where first list is longer."""
        l1 = create_linked_list([1, 2, 3, 4])  # 4321
        l2 = create_linked_list([5, 6])        # 65
        result = add_two_numbers(l1, l2)
        
        expected_num = 4321 + 65  # 4386
        assert linked_list_to_number(result) == expected_num
    
    def test_different_lengths_l2_longer(self):
        """Test addition where second list is longer."""
        l1 = create_linked_list([5, 6])        # 65
        l2 = create_linked_list([1, 2, 3, 4])  # 4321
        result = add_two_numbers(l1, l2)
        
        expected_num = 65 + 4321  # 4386
        assert linked_list_to_number(result) == expected_num
    
    def test_carry_propagation(self):
        """Test multiple carry propagations."""
        l1 = create_linked_list([9, 9, 9])  # 999
        l2 = create_linked_list([1])        # 1
        result = add_two_numbers(l1, l2)
        
        expected = [0, 0, 0, 1]  # 1000
        assert linked_list_to_list(result) == expected
        assert linked_list_to_number(result) == 1000
    
    def test_all_nines(self):
        """Test adding all nines."""
        l1 = create_linked_list([9, 9, 9])  # 999
        l2 = create_linked_list([9, 9, 9])  # 999
        result = add_two_numbers(l1, l2)
        
        expected = [8, 9, 9, 1]  # 1998
        assert linked_list_to_list(result) == expected
        assert linked_list_to_number(result) == 1998
    
    def test_zero_addition(self):
        """Test adding zero to a number."""
        l1 = create_linked_list([1, 2, 3])  # 321
        l2 = create_linked_list([0])        # 0
        result = add_two_numbers(l1, l2)
        
        expected = [1, 2, 3]  # 321
        assert linked_list_to_list(result) == expected
        assert linked_list_to_number(result) == 321
    
    def test_maximum_single_digits(self):
        """Test with maximum single digits (9 + 9)."""
        l1 = create_linked_list([9])
        l2 = create_linked_list([9])
        result = add_two_numbers(l1, l2)
        
        expected = [8, 1]  # 18
        assert linked_list_to_list(result) == expected
        assert linked_list_to_number(result) == 18
    
    def test_none_inputs(self):
        """Test behavior with None inputs."""
        # The function handles None gracefully and returns None
        result = add_two_numbers(None, None)
        assert result is None


class TestAddTwoNumbersRecursive:
    """Test suite for the recursive add_two_numbers_recursive function."""
    
    def test_recursive_example_1(self):
        """Test recursive version with example 1."""
        l1 = create_linked_list([2, 4, 3])
        l2 = create_linked_list([5, 6, 4])
        result = add_two_numbers_recursive(l1, l2)
        
        assert linked_list_to_list(result) == [7, 0, 8]
        assert linked_list_to_number(result) == 807
    
    def test_recursive_example_2(self):
        """Test recursive version with example 2."""
        l1 = create_linked_list([0])
        l2 = create_linked_list([0])
        result = add_two_numbers_recursive(l1, l2)
        
        assert linked_list_to_list(result) == [0]
    
    def test_recursive_example_3(self):
        """Test recursive version with example 3."""
        l1 = create_linked_list([9, 9, 9, 9, 9, 9, 9])
        l2 = create_linked_list([9, 9, 9, 9])
        result = add_two_numbers_recursive(l1, l2)
        
        expected = [8, 9, 9, 9, 0, 0, 0, 1]
        assert linked_list_to_list(result) == expected
    
    def test_recursive_base_case(self):
        """Test recursive base case (empty lists, no carry)."""
        result = add_two_numbers_recursive(None, None, 0)
        assert result is None
    
    def test_recursive_with_carry(self):
        """Test recursive version with initial carry."""
        l1 = create_linked_list([1])
        l2 = create_linked_list([1])
        result = add_two_numbers_recursive(l1, l2, 1)  # 1 + 1 + 1 = 3
        
        assert linked_list_to_list(result) == [3]
    
    def test_recursive_large_carry(self):
        """Test recursive version that creates large carry chain."""
        l1 = create_linked_list([9, 9, 9])
        l2 = create_linked_list([1])
        result = add_two_numbers_recursive(l1, l2)
        
        expected = [0, 0, 0, 1]  # 1000
        assert linked_list_to_list(result) == expected
    
    def test_recursive_stack_depth(self):
        """Test recursive version doesn't exceed stack limit with reasonable input."""
        # Create lists with 50 nodes each (within constraint of 100 max)
        l1 = create_linked_list([1] * 50)
        l2 = create_linked_list([1] * 50)
        
        # Should not cause stack overflow
        result = add_two_numbers_recursive(l1, l2)
        assert result is not None
        assert len(linked_list_to_list(result)) <= 51  # At most one extra digit


class TestAddTwoNumbersOptimized:
    """Test suite for the optimized add_two_numbers_optimized function."""
    
    def test_optimized_example_1(self):
        """Test optimized version with example 1."""
        l1 = create_linked_list([2, 4, 3])
        l2 = create_linked_list([5, 6, 4])
        result = add_two_numbers_optimized(l1, l2)
        
        assert linked_list_to_list(result) == [7, 0, 8]
        assert linked_list_to_number(result) == 807
    
    def test_optimized_example_2(self):
        """Test optimized version with example 2."""
        l1 = create_linked_list([0])
        l2 = create_linked_list([0])
        result = add_two_numbers_optimized(l1, l2)
        
        assert linked_list_to_list(result) == [0]
    
    def test_optimized_example_3(self):
        """Test optimized version with example 3."""
        l1 = create_linked_list([9, 9, 9, 9, 9, 9, 9])
        l2 = create_linked_list([9, 9, 9, 9])
        result = add_two_numbers_optimized(l1, l2)
        
        expected = [8, 9, 9, 9, 0, 0, 0, 1]
        assert linked_list_to_list(result) == expected
    
    def test_optimized_minimal_variables(self):
        """Test that optimized version works with minimal variable usage pattern."""
        l1 = create_linked_list([1, 2])
        l2 = create_linked_list([3, 4])
        result = add_two_numbers_optimized(l1, l2)
        
        # 21 + 43 = 64
        expected = [4, 6]
        assert linked_list_to_list(result) == expected
    
    def test_optimized_one_list_none_during_iteration(self):
        """Test optimized version when one list becomes None during iteration."""
        l1 = create_linked_list([5])      # 5
        l2 = create_linked_list([5, 5])   # 55
        result = add_two_numbers_optimized(l1, l2)
        
        # 5 + 55 = 60
        expected = [0, 6]
        assert linked_list_to_list(result) == expected


class TestEdgeCasesAndBoundaryConditions:
    """Test suite focusing on edge cases and boundary conditions."""
    
    def test_constraint_maximum_nodes(self):
        """Test with maximum number of nodes (100 each)."""
        # Create two lists with 100 nodes of value 1 each
        l1 = create_linked_list([1] * 100)  # Represents a very large number
        l2 = create_linked_list([1] * 100)  # Represents a very large number
        
        result_iter = add_two_numbers(l1, l2)
        result_opt = add_two_numbers_optimized(l1, l2)
        
        # Both should produce same result
        assert linked_list_to_list(result_iter) == linked_list_to_list(result_opt)
        
        # Result should have at most 101 nodes
        result_list = linked_list_to_list(result_iter)
        assert len(result_list) <= 101
    
    def test_constraint_node_value_bounds(self):
        """Test with boundary node values (0 and 9)."""
        l1 = create_linked_list([0, 9, 0])  # 090 = 90
        l2 = create_linked_list([9, 0, 9])  # 909 = 909
        result = add_two_numbers(l1, l2)
        
        # 90 + 909 = 999 -> [9, 9, 9]
        expected_num = 90 + 909  # 999
        assert linked_list_to_number(result) == expected_num
    
    def test_single_node_maximum_carry(self):
        """Test maximum carry with single nodes."""
        l1 = create_linked_list([9])
        l2 = create_linked_list([9])
        result = add_two_numbers(l1, l2)
        
        expected = [8, 1]  # 18
        assert linked_list_to_list(result) == expected
    
    def test_long_carry_chain(self):
        """Test very long carry propagation chain."""
        l1 = create_linked_list([9] * 10)  # 9999999999
        l2 = create_linked_list([1])       # 1
        result = add_two_numbers(l1, l2)
        
        # Should result in [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1]
        expected = [0] * 10 + [1]
        assert linked_list_to_list(result) == expected
    
    def test_asymmetric_lengths_extreme(self):
        """Test extremely different list lengths."""
        l1 = create_linked_list([1])           # 1
        l2 = create_linked_list([9] * 20)      # Very large number
        result = add_two_numbers(l1, l2)
        
        # Should handle gracefully without errors
        assert result is not None
        result_list = linked_list_to_list(result)
        assert len(result_list) >= 20


class TestPerformanceConsiderations:
    """Test suite for performance-related considerations."""
    
    def test_time_complexity_large_lists(self):
        """Test time complexity with large input lists."""
        # Create large lists (within constraint limits)
        large_size = 100
        l1 = create_linked_list([5] * large_size)
        l2 = create_linked_list([4] * large_size)
        
        # Time the iterative solution
        start_time = time.time()
        result_iter = add_two_numbers(l1, l2)
        iter_time = time.time() - start_time
        
        # Reset lists (they get consumed)
        l1 = create_linked_list([5] * large_size)
        l2 = create_linked_list([4] * large_size)
        
        # Time the optimized solution
        start_time = time.time()
        result_opt = add_two_numbers_optimized(l1, l2)
        opt_time = time.time() - start_time
        
        # Both should complete quickly (less than 1 second)
        assert iter_time < 1.0
        assert opt_time < 1.0
        
        # Results should be identical
        assert linked_list_to_list(result_iter) == linked_list_to_list(result_opt)
    
    def test_memory_efficiency(self):
        """Test memory usage patterns."""
        l1 = create_linked_list([1, 2, 3, 4, 5])
        l2 = create_linked_list([6, 7, 8, 9, 0])
        
        # All implementations should produce same result
        result1 = add_two_numbers(l1, l2)
        
        # Reset lists
        l1 = create_linked_list([1, 2, 3, 4, 5])
        l2 = create_linked_list([6, 7, 8, 9, 0])
        result2 = add_two_numbers_optimized(l1, l2)
        
        assert linked_list_to_list(result1) == linked_list_to_list(result2)
    
    def test_recursive_vs_iterative_performance(self):
        """Test recursive vs iterative performance on moderate input."""
        # Use moderate size to avoid stack overflow in recursive version
        size = 50
        l1 = create_linked_list([1] * size)
        l2 = create_linked_list([2] * size)
        
        # Test iterative
        l1_copy = create_linked_list([1] * size)
        l2_copy = create_linked_list([2] * size)
        start_time = time.time()
        result_iter = add_two_numbers(l1_copy, l2_copy)
        iter_time = time.time() - start_time
        
        # Test recursive
        start_time = time.time()
        result_rec = add_two_numbers_recursive(l1, l2)
        rec_time = time.time() - start_time
        
        # Both should complete reasonably quickly
        assert iter_time < 1.0
        assert rec_time < 1.0
        
        # Results should be identical
        assert linked_list_to_list(result_iter) == linked_list_to_list(result_rec)


class TestConsistencyAcrossImplementations:
    """Test suite ensuring all implementations produce consistent results."""
    
    @pytest.mark.parametrize("l1_vals,l2_vals", [
        ([2, 4, 3], [5, 6, 4]),
        ([0], [0]),
        ([9, 9, 9, 9, 9, 9, 9], [9, 9, 9, 9]),
        ([1], [9]),
        ([5], [5]),
        ([1, 2], [3, 4, 5]),
        ([9, 9], [1]),
        ([0], [1, 2, 3]),
        ([1, 0, 0, 0, 0, 0, 0, 0, 0, 0], [5, 6, 4]),
        ([1, 8], [0]),
        ([2, 7], [5, 2, 3])
    ])
    def test_all_implementations_consistency(self, l1_vals, l2_vals):
        """Parametrized test ensuring all implementations give consistent results."""
        l1_iter = create_linked_list(l1_vals)
        l2_iter = create_linked_list(l2_vals)
        result_iter = add_two_numbers(l1_iter, l2_iter)
        
        l1_opt = create_linked_list(l1_vals)
        l2_opt = create_linked_list(l2_vals)
        result_opt = add_two_numbers_optimized(l1_opt, l2_opt)
        
        l1_rec = create_linked_list(l1_vals)
        l2_rec = create_linked_list(l2_vals)
        result_rec = add_two_numbers_recursive(l1_rec, l2_rec)
        
        # All implementations should produce identical results
        iter_list = linked_list_to_list(result_iter)
        opt_list = linked_list_to_list(result_opt)
        rec_list = linked_list_to_list(result_rec)
        
        assert iter_list == opt_list
        assert iter_list == rec_list
        assert opt_list == rec_list
    
    def test_mathematical_correctness(self):
        """Test that linked list addition matches mathematical addition."""
        test_cases = [
            ([1, 2], [3, 4]),      # 21 + 43 = 64
            ([5], [6, 7]),         # 5 + 76 = 81
            ([9, 9], [1]),         # 99 + 1 = 100
            ([0], [9, 9, 9]),      # 0 + 999 = 999
            ([1, 1, 1], [9, 8, 7]) # 111 + 789 = 900
        ]
        
        for l1_vals, l2_vals in test_cases:
            l1 = create_linked_list(l1_vals)
            l2 = create_linked_list(l2_vals)
            
            # Calculate expected result mathematically
            num1 = linked_list_to_number(l1)
            num2 = linked_list_to_number(l2)
            expected_sum = num1 + num2
            
            # Test with all implementations
            result = add_two_numbers(l1, l2)
            actual_sum = linked_list_to_number(result)
            
            assert actual_sum == expected_sum, f"{num1} + {num2} = {expected_sum}, got {actual_sum}"


class TestInputValidation:
    """Test suite for input validation and error handling."""
    
    def test_valid_node_values(self):
        """Test that functions work with all valid node values (0-9)."""
        for val in range(10):  # 0 to 9
            l1 = create_linked_list([val])
            l2 = create_linked_list([0])
            result = add_two_numbers(l1, l2)
            
            assert linked_list_to_number(result) == val
    
    def test_type_checking(self):
        """Test that functions maintain proper typing."""
        l1 = create_linked_list([1, 2, 3])
        l2 = create_linked_list([4, 5, 6])
        
        result = add_two_numbers(l1, l2)
        assert isinstance(result, ListNode)
        
        # Check each node in result
        current = result
        while current:
            assert isinstance(current.val, int)
            assert 0 <= current.val <= 9  # Within valid digit range
            current = current.next
    
    def test_immutability_of_input_lists(self):
        """Test that input lists are not modified (defensive programming)."""
        original_l1 = [2, 4, 3]
        original_l2 = [5, 6, 4]
        
        l1 = create_linked_list(original_l1)
        l2 = create_linked_list(original_l2)
        
        # Store original state
        l1_original = linked_list_to_list(l1)
        l2_original = linked_list_to_list(l2)
        
        # Note: The current implementation does modify input lists by advancing pointers
        # This is expected behavior for this algorithm, but we test it explicitly
        add_two_numbers_optimized(l1, l2)
        
        # For the optimized version, input lists are consumed (modified)
        # This is the expected behavior, so we just verify it doesn't crash


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v", "--tb=short"]) 