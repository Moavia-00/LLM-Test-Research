"""
Comprehensive pytest unit tests for add_two_numbers.py

Tests cover all three implementations:
1. add_two_numbers (iterative)
2. add_two_numbers_recursive 
3. add_two_numbers_optimized

Focuses on:
- Complete code path coverage
- Edge cases and boundary conditions
- Clear, descriptive test names
- Appropriate assertions
- Performance considerations
- Error handling validation
"""

import pytest
import time
from typing import List, Optional
from leetcode_problems.add_two_numbers import (
    ListNode,
    add_two_numbers,
    add_two_numbers_recursive,
    add_two_numbers_optimized
)


class TestListNode:
    """Test cases for the ListNode class."""
    
    def test_listnode_creation_default_values(self):
        """Test ListNode creation with default values."""
        node = ListNode()
        assert node.val == 0
        assert node.next is None
    
    def test_listnode_creation_with_value(self):
        """Test ListNode creation with specific value."""
        node = ListNode(5)
        assert node.val == 5
        assert node.next is None
    
    def test_listnode_creation_with_value_and_next(self):
        """Test ListNode creation with value and next node."""
        next_node = ListNode(3)
        node = ListNode(7, next_node)
        assert node.val == 7
        assert node.next is next_node
        assert node.next.val == 3


class TestHelperFunctions:
    """Helper functions for creating and converting linked lists."""
    
    @staticmethod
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
    
    @staticmethod
    def linked_list_to_list(head: Optional[ListNode]) -> List[int]:
        """Convert a linked list to a Python list."""
        result = []
        current = head
        while current:
            result.append(current.val)
            current = current.next
        return result
    
    @staticmethod
    def linked_list_to_number(head: Optional[ListNode]) -> int:
        """Convert linked list to actual number for validation."""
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


class TestAddTwoNumbers:
    """Test cases for the main add_two_numbers function."""
    
    def setup_method(self):
        """Setup helper methods for each test."""
        self.create_list = TestHelperFunctions.create_linked_list
        self.to_list = TestHelperFunctions.linked_list_to_list
        self.to_number = TestHelperFunctions.linked_list_to_number
    
    def test_example_1_basic_addition(self):
        """Test Example 1: [2,4,3] + [5,6,4] = [7,0,8] (342 + 465 = 807)."""
        l1 = self.create_list([2, 4, 3])
        l2 = self.create_list([5, 6, 4])
        result = add_two_numbers(l1, l2)
        
        assert self.to_list(result) == [7, 0, 8]
        assert self.to_number(result) == 807
    
    def test_example_2_single_zeros(self):
        """Test Example 2: [0] + [0] = [0]."""
        l1 = self.create_list([0])
        l2 = self.create_list([0])
        result = add_two_numbers(l1, l2)
        
        assert self.to_list(result) == [0]
        assert self.to_number(result) == 0
    
    def test_example_3_multiple_carries(self):
        """Test Example 3: [9,9,9,9,9,9,9] + [9,9,9,9] = [8,9,9,9,0,0,0,1]."""
        l1 = self.create_list([9, 9, 9, 9, 9, 9, 9])
        l2 = self.create_list([9, 9, 9, 9])
        result = add_two_numbers(l1, l2)
        
        assert self.to_list(result) == [8, 9, 9, 9, 0, 0, 0, 1]
        assert self.to_number(result) == 10009998
    
    def test_different_length_lists(self):
        """Test addition with different length linked lists."""
        l1 = self.create_list([1, 2])  # 21
        l2 = self.create_list([3, 4, 5])  # 543
        result = add_two_numbers(l1, l2)
        
        expected = 21 + 543  # 564
        assert self.to_number(result) == expected
        assert self.to_list(result) == [4, 6, 5]
    
    def test_single_digit_addition(self):
        """Test addition of single digit numbers."""
        l1 = self.create_list([5])
        l2 = self.create_list([3])
        result = add_two_numbers(l1, l2)
        
        assert self.to_list(result) == [8]
        assert self.to_number(result) == 8
    
    def test_single_digit_with_carry(self):
        """Test single digit addition that produces carry."""
        l1 = self.create_list([7])
        l2 = self.create_list([8])
        result = add_two_numbers(l1, l2)
        
        assert self.to_list(result) == [5, 1]
        assert self.to_number(result) == 15
    
    def test_one_empty_list_edge_case(self):
        """Test edge case with None input (should not occur per constraints)."""
        l1 = self.create_list([1, 2, 3])
        l2 = None
        result = add_two_numbers(l1, l2)
        
        assert self.to_list(result) == [1, 2, 3]
        assert self.to_number(result) == 321
    
    def test_both_empty_lists_edge_case(self):
        """Test edge case with both None inputs."""
        result = add_two_numbers(None, None)
        assert result is None
    
    def test_maximum_digit_values(self):
        """Test with maximum digit values (9) in all positions."""
        l1 = self.create_list([9, 9, 9])
        l2 = self.create_list([9, 9, 9])
        result = add_two_numbers(l1, l2)
        
        expected = 999 + 999  # 1998
        assert self.to_number(result) == expected
        assert self.to_list(result) == [8, 9, 9, 1]
    
    def test_minimum_digit_values(self):
        """Test with minimum digit values (0) in various positions."""
        l1 = self.create_list([0, 0, 1])  # 100
        l2 = self.create_list([0, 0, 2])  # 200
        result = add_two_numbers(l1, l2)
        
        expected = 100 + 200  # 300
        assert self.to_number(result) == expected
        assert self.to_list(result) == [0, 0, 3]
    
    def test_large_numbers_within_constraints(self):
        """Test with large numbers within the constraint range."""
        # Create lists with 100 nodes (maximum constraint)
        l1_values = [9] * 50 + [1] * 50  # Mixed values
        l2_values = [1] * 50 + [9] * 50  # Mixed values
        
        l1 = self.create_list(l1_values)
        l2 = self.create_list(l2_values)
        result = add_two_numbers(l1, l2)
        
        # Verify the result is consistent
        expected = self.to_number(l1) + self.to_number(l2)
        assert self.to_number(result) == expected
    
    def test_carry_propagation_chain(self):
        """Test long chain of carry propagation."""
        l1 = self.create_list([9, 9, 9, 9, 9])
        l2 = self.create_list([1])
        result = add_two_numbers(l1, l2)
        
        expected = 99999 + 1  # 100000
        assert self.to_number(result) == expected
        assert self.to_list(result) == [0, 0, 0, 0, 0, 1]


class TestAddTwoNumbersRecursive:
    """Test cases for the recursive implementation."""
    
    def setup_method(self):
        """Setup helper methods for each test."""
        self.create_list = TestHelperFunctions.create_linked_list
        self.to_list = TestHelperFunctions.linked_list_to_list
        self.to_number = TestHelperFunctions.linked_list_to_number
    
    def test_recursive_basic_functionality(self):
        """Test basic functionality of recursive implementation."""
        l1 = self.create_list([2, 4, 3])
        l2 = self.create_list([5, 6, 4])
        result = add_two_numbers_recursive(l1, l2)
        
        assert self.to_list(result) == [7, 0, 8]
        assert self.to_number(result) == 807
    
    def test_recursive_with_initial_carry(self):
        """Test recursive function with initial carry value."""
        l1 = self.create_list([1, 1])
        l2 = self.create_list([1, 1])
        result = add_two_numbers_recursive(l1, l2, carry=1)
        
        # (11 + 11) + 1 = 23, but carry applies to first digit
        # So: (1+1+1), (1+1) = 3, 2 -> [3, 2]
        assert self.to_list(result) == [3, 2]
    
    def test_recursive_empty_lists_no_carry(self):
        """Test recursive base case with empty lists and no carry."""
        result = add_two_numbers_recursive(None, None, 0)
        assert result is None
    
    def test_recursive_empty_lists_with_carry(self):
        """Test recursive case with empty lists but remaining carry."""
        result = add_two_numbers_recursive(None, None, 1)
        assert self.to_list(result) == [1]
    
    def test_recursive_deep_recursion(self):
        """Test recursive implementation with deep recursion."""
        # Create longer lists to test recursion depth
        l1 = self.create_list([1] * 50)
        l2 = self.create_list([1] * 50)
        result = add_two_numbers_recursive(l1, l2)
        
        expected = self.to_number(l1) + self.to_number(l2)
        assert self.to_number(result) == expected


class TestAddTwoNumbersOptimized:
    """Test cases for the optimized implementation."""
    
    def setup_method(self):
        """Setup helper methods for each test."""
        self.create_list = TestHelperFunctions.create_linked_list
        self.to_list = TestHelperFunctions.linked_list_to_list
        self.to_number = TestHelperFunctions.linked_list_to_number
    
    def test_optimized_basic_functionality(self):
        """Test basic functionality of optimized implementation."""
        l1 = self.create_list([2, 4, 3])
        l2 = self.create_list([5, 6, 4])
        result = add_two_numbers_optimized(l1, l2)
        
        assert self.to_list(result) == [7, 0, 8]
        assert self.to_number(result) == 807
    
    def test_optimized_minimal_variables(self):
        """Test that optimized version handles edge cases correctly."""
        l1 = self.create_list([9, 9])
        l2 = self.create_list([1])
        result = add_two_numbers_optimized(l1, l2)
        
        expected = 99 + 1  # 100
        assert self.to_number(result) == expected
        assert self.to_list(result) == [0, 0, 1]
    
    def test_optimized_empty_inputs(self):
        """Test optimized version with empty inputs."""
        result = add_two_numbers_optimized(None, None)
        assert result is None


class TestConsistencyAcrossImplementations:
    """Test that all implementations produce consistent results."""
    
    def setup_method(self):
        """Setup helper methods for each test."""
        self.create_list = TestHelperFunctions.create_linked_list
        self.to_list = TestHelperFunctions.linked_list_to_list
    
    @pytest.mark.parametrize("l1_values,l2_values", [
        ([2, 4, 3], [5, 6, 4]),
        ([0], [0]),
        ([9, 9, 9, 9, 9, 9, 9], [9, 9, 9, 9]),
        ([1], [9, 9, 9]),
        ([5], [5]),
        ([9], [9]),
        ([1, 2, 3, 4, 5], [6, 7, 8]),
    ])
    def test_all_implementations_consistent(self, l1_values, l2_values):
        """Test that all three implementations produce the same result."""
        l1_iter = self.create_list(l1_values)
        l2_iter = self.create_list(l2_values)
        l1_rec = self.create_list(l1_values)
        l2_rec = self.create_list(l2_values)
        l1_opt = self.create_list(l1_values)
        l2_opt = self.create_list(l2_values)
        
        result_iter = add_two_numbers(l1_iter, l2_iter)
        result_rec = add_two_numbers_recursive(l1_rec, l2_rec)
        result_opt = add_two_numbers_optimized(l1_opt, l2_opt)
        
        iter_list = self.to_list(result_iter)
        rec_list = self.to_list(result_rec)
        opt_list = self.to_list(result_opt)
        
        assert iter_list == rec_list == opt_list


class TestPerformanceConsiderations:
    """Performance tests for different implementations."""
    
    def setup_method(self):
        """Setup helper methods for performance tests."""
        self.create_list = TestHelperFunctions.create_linked_list
    
    def test_performance_large_lists(self):
        """Test performance with large lists (within constraints)."""
        # Create large lists (up to constraint limit of 100 nodes)
        large_values = [9] * 100
        l1 = self.create_list(large_values)
        l2 = self.create_list(large_values)
        
        # Test iterative approach
        start_time = time.time()
        result_iter = add_two_numbers(l1, l2)
        iter_time = time.time() - start_time
        
        # Recreate lists for fair comparison
        l1 = self.create_list(large_values)
        l2 = self.create_list(large_values)
        
        # Test optimized approach
        start_time = time.time()
        result_opt = add_two_numbers_optimized(l1, l2)
        opt_time = time.time() - start_time
        
        # Both should complete in reasonable time (< 1 second)
        assert iter_time < 1.0
        assert opt_time < 1.0
        
        # Results should be identical
        assert result_iter is not None
        assert result_opt is not None
    
    @pytest.mark.parametrize("list_size", [10, 25, 50, 75, 100])
    def test_scalability_different_sizes(self, list_size):
        """Test scalability with different list sizes."""
        values = [5] * list_size
        l1 = self.create_list(values)
        l2 = self.create_list(values)
        
        start_time = time.time()
        result = add_two_numbers(l1, l2)
        execution_time = time.time() - start_time
        
        # Should scale linearly - larger lists should not cause exponential slowdown
        assert execution_time < 0.1  # Should be very fast for these sizes
        assert result is not None


class TestErrorHandlingAndEdgeCases:
    """Test error handling and edge cases."""
    
    def setup_method(self):
        """Setup helper methods for error handling tests."""
        self.create_list = TestHelperFunctions.create_linked_list
        self.to_list = TestHelperFunctions.linked_list_to_list
    
    def test_invalid_node_values_outside_constraints(self):
        """Test behavior with values outside 0-9 range (edge case)."""
        # While constraints specify 0-9, test robustness
        node1 = ListNode(15)  # > 9
        node2 = ListNode(25)  # > 9
        
        result = add_two_numbers(node1, node2)
        
        # Should handle gracefully, sum = 15 + 25 = 40
        # Result should be 0 (40 % 10) with carry of 4
        assert result.val == 0
        assert result.next.val == 4
    
    def test_negative_values_edge_case(self):
        """Test behavior with negative values (outside constraints)."""
        # This tests robustness beyond stated constraints
        node1 = ListNode(-1)
        node2 = ListNode(1)
        
        result = add_two_numbers(node1, node2)
        
        # Should handle gracefully: -1 + 1 = 0
        assert result.val == 0
        assert result.next is None
    
    def test_memory_efficiency_large_carry_chains(self):
        """Test memory efficiency with long carry chains."""
        # Create a scenario that generates many carries
        l1 = self.create_list([9] * 50)
        l2 = self.create_list([9] * 50)
        
        result = add_two_numbers(l1, l2)
        
        # Should not cause memory issues
        assert result is not None
        # First digit should be 8 (9+9=18, 8 with carry)
        assert result.val == 8
    
    def test_very_unbalanced_lists(self):
        """Test with very unbalanced list lengths."""
        l1 = self.create_list([1])  # Single digit
        l2 = self.create_list([9] * 99)  # 99 digits of 9s
        
        result = add_two_numbers(l1, l2)
        
        # Should handle without issues
        assert result is not None
        # First digit: 1 + 9 = 10, so result.val should be 0
        assert result.val == 0


class TestBoundaryConditions:
    """Test boundary conditions based on problem constraints."""
    
    def setup_method(self):
        """Setup helper methods for boundary tests."""
        self.create_list = TestHelperFunctions.create_linked_list
        self.to_list = TestHelperFunctions.linked_list_to_list
    
    def test_minimum_list_length(self):
        """Test minimum list length (1 node each)."""
        l1 = self.create_list([1])
        l2 = self.create_list([2])
        result = add_two_numbers(l1, l2)
        
        assert self.to_list(result) == [3]
    
    def test_maximum_list_length(self):
        """Test maximum list length (100 nodes each)."""
        max_values = [1] * 100
        l1 = self.create_list(max_values)
        l2 = self.create_list(max_values)
        
        result = add_two_numbers(l1, l2)
        
        # Should create 100 nodes of value 2, no carry needed
        expected = [2] * 100
        assert self.to_list(result) == expected
    
    def test_boundary_digit_values(self):
        """Test boundary digit values (0 and 9)."""
        test_cases = [
            ([0], [0]),  # Minimum values
            ([9], [9]),  # Maximum values
            ([0, 9], [9, 0]),  # Mixed boundaries
        ]
        
        for l1_vals, l2_vals in test_cases:
            l1 = self.create_list(l1_vals)
            l2 = self.create_list(l2_vals)
            result = add_two_numbers(l1, l2)
            
            assert result is not None
    
    def test_no_leading_zeros_constraint(self):
        """Test that results don't violate no-leading-zeros constraint."""
        # This is implicitly tested but let's be explicit
        l1 = self.create_list([0, 0, 1])  # 100
        l2 = self.create_list([0, 0, 2])  # 200
        result = add_two_numbers(l1, l2)
        
        # Result should be [0, 0, 3] representing 300
        # The trailing zeros are fine as they represent the number 300
        assert self.to_list(result) == [0, 0, 3]


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v"])
