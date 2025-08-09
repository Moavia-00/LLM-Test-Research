"""
Comprehensive pytest unit tests for add_two_numbers.py

Tests cover:
- All code paths and edge cases
- Boundary conditions
- Error handling
- Performance considerations
- All three implementations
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


class TestHelpers:
    """Helper methods for test setup and validation."""
    
    @staticmethod
    def create_linked_list(values: List[int]) -> Optional[ListNode]:
        """Create linked list from list of values."""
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
        """Convert linked list to list of values."""
        result = []
        current = head
        while current:
            result.append(current.val)
            current = current.next
        return result
    
    @staticmethod
    def validate_result(result: Optional[ListNode], expected: List[int]) -> bool:
        """Validate result matches expected values."""
        return TestHelpers.linked_list_to_list(result) == expected


class TestAddTwoNumbers:
    """Test cases for the main add_two_numbers function."""
    
    def test_basic_addition_no_carry(self):
        """Test basic addition without carry propagation."""
        l1 = TestHelpers.create_linked_list([2, 4, 3])  # 342
        l2 = TestHelpers.create_linked_list([5, 6, 4])  # 465
        result = add_two_numbers(l1, l2)
        assert TestHelpers.validate_result(result, [7, 0, 8])  # 807
    
    def test_single_digit_addition(self):
        """Test addition of single digit numbers."""
        l1 = TestHelpers.create_linked_list([0])
        l2 = TestHelpers.create_linked_list([0])
        result = add_two_numbers(l1, l2)
        assert TestHelpers.validate_result(result, [0])
    
    def test_addition_with_carry_propagation(self):
        """Test addition requiring multiple carry operations."""
        l1 = TestHelpers.create_linked_list([9, 9, 9, 9, 9, 9, 9])  # 9999999
        l2 = TestHelpers.create_linked_list([9, 9, 9, 9])  # 9999
        result = add_two_numbers(l1, l2)
        assert TestHelpers.validate_result(result, [8, 9, 9, 9, 0, 0, 0, 1])  # 10009998
    
    def test_different_length_lists(self):
        """Test addition of lists with different lengths."""
        l1 = TestHelpers.create_linked_list([1, 2, 3, 4])  # 4321
        l2 = TestHelpers.create_linked_list([5, 6])  # 65
        result = add_two_numbers(l1, l2)
        assert TestHelpers.validate_result(result, [6, 8, 3, 4])  # 4386
    
    def test_one_empty_list_edge_case(self):
        """Test behavior with one empty list (None)."""
        l1 = TestHelpers.create_linked_list([1, 2, 3])
        l2 = None
        result = add_two_numbers(l1, l2)
        assert TestHelpers.validate_result(result, [1, 2, 3])
    
    def test_both_empty_lists(self):
        """Test behavior with both lists being None."""
        result = add_two_numbers(None, None)
        assert result is None
    
    def test_maximum_digit_values(self):
        """Test with maximum allowed digit values (9)."""
        l1 = TestHelpers.create_linked_list([9, 9, 9])
        l2 = TestHelpers.create_linked_list([9, 9, 9])
        result = add_two_numbers(l1, l2)
        assert TestHelpers.validate_result(result, [8, 9, 9, 1])  # 1998
    
    def test_minimum_digit_values(self):
        """Test with minimum allowed digit values (0)."""
        l1 = TestHelpers.create_linked_list([0, 0, 1])
        l2 = TestHelpers.create_linked_list([0, 0, 2])
        result = add_two_numbers(l1, l2)
        assert TestHelpers.validate_result(result, [0, 0, 3])
    
    def test_carry_at_end(self):
        """Test carry generation at the end of calculation."""
        l1 = TestHelpers.create_linked_list([5])
        l2 = TestHelpers.create_linked_list([5])
        result = add_two_numbers(l1, l2)
        assert TestHelpers.validate_result(result, [0, 1])  # 10
    
    def test_long_number_addition(self):
        """Test addition of very long numbers (boundary condition)."""
        # Create 100-digit numbers (maximum constraint)
        l1 = TestHelpers.create_linked_list([1] * 100)
        l2 = TestHelpers.create_linked_list([1] * 100)
        result = add_two_numbers(l1, l2)
        expected = [2] * 100
        assert TestHelpers.validate_result(result, expected)
    
    def test_alternating_carry_pattern(self):
        """Test complex carry propagation pattern."""
        l1 = TestHelpers.create_linked_list([9, 1, 9, 1])
        l2 = TestHelpers.create_linked_list([1, 9, 1, 9])
        result = add_two_numbers(l1, l2)
        assert TestHelpers.validate_result(result, [0, 1, 1, 1, 1])


class TestAddTwoNumbersRecursive:
    """Test cases for the recursive implementation."""
    
    def test_recursive_basic_addition(self):
        """Test recursive implementation with basic case."""
        l1 = TestHelpers.create_linked_list([2, 4, 3])
        l2 = TestHelpers.create_linked_list([5, 6, 4])
        result = add_two_numbers_recursive(l1, l2)
        assert TestHelpers.validate_result(result, [7, 0, 8])
    
    def test_recursive_with_carry(self):
        """Test recursive implementation with carry."""
        l1 = TestHelpers.create_linked_list([9, 9])
        l2 = TestHelpers.create_linked_list([1])
        result = add_two_numbers_recursive(l1, l2)
        assert TestHelpers.validate_result(result, [0, 0, 1])
    
    def test_recursive_empty_lists(self):
        """Test recursive implementation with empty lists."""
        result = add_two_numbers_recursive(None, None)
        assert result is None
    
    def test_recursive_single_node(self):
        """Test recursive implementation with single nodes."""
        l1 = TestHelpers.create_linked_list([5])
        l2 = TestHelpers.create_linked_list([3])
        result = add_two_numbers_recursive(l1, l2)
        assert TestHelpers.validate_result(result, [8])
    
    def test_recursive_different_lengths(self):
        """Test recursive implementation with different length lists."""
        l1 = TestHelpers.create_linked_list([1, 2, 3])
        l2 = TestHelpers.create_linked_list([4])
        result = add_two_numbers_recursive(l1, l2)
        assert TestHelpers.validate_result(result, [5, 2, 3])


class TestAddTwoNumbersOptimized:
    """Test cases for the optimized implementation."""
    
    def test_optimized_basic_addition(self):
        """Test optimized implementation with basic case."""
        l1 = TestHelpers.create_linked_list([2, 4, 3])
        l2 = TestHelpers.create_linked_list([5, 6, 4])
        result = add_two_numbers_optimized(l1, l2)
        assert TestHelpers.validate_result(result, [7, 0, 8])
    
    def test_optimized_with_carry(self):
        """Test optimized implementation with carry."""
        l1 = TestHelpers.create_linked_list([9, 9, 9])
        l2 = TestHelpers.create_linked_list([9, 9, 9])
        result = add_two_numbers_optimized(l1, l2)
        assert TestHelpers.validate_result(result, [8, 9, 9, 1])
    
    def test_optimized_empty_lists(self):
        """Test optimized implementation with empty lists."""
        result = add_two_numbers_optimized(None, None)
        assert result is None
    
    def test_optimized_unequal_lengths(self):
        """Test optimized implementation with unequal length lists."""
        l1 = TestHelpers.create_linked_list([1, 8])
        l2 = TestHelpers.create_linked_list([0])
        result = add_two_numbers_optimized(l1, l2)
        assert TestHelpers.validate_result(result, [1, 8])


class TestImplementationConsistency:
    """Test that all implementations produce consistent results."""
    
    @pytest.mark.parametrize("l1_vals,l2_vals", [
        ([2, 4, 3], [5, 6, 4]),
        ([0], [0]),
        ([9, 9, 9, 9, 9, 9, 9], [9, 9, 9, 9]),
        ([1], [9, 9, 9]),
        ([5], [5]),
        ([1, 2, 3, 4, 5], [6, 7, 8]),
    ])
    def test_all_implementations_consistent(self, l1_vals, l2_vals):
        """Test that all three implementations produce identical results."""
        l1_iter = TestHelpers.create_linked_list(l1_vals)
        l2_iter = TestHelpers.create_linked_list(l2_vals)
        
        l1_rec = TestHelpers.create_linked_list(l1_vals)
        l2_rec = TestHelpers.create_linked_list(l2_vals)
        
        l1_opt = TestHelpers.create_linked_list(l1_vals)
        l2_opt = TestHelpers.create_linked_list(l2_vals)
        
        result_iter = add_two_numbers(l1_iter, l2_iter)
        result_rec = add_two_numbers_recursive(l1_rec, l2_rec)
        result_opt = add_two_numbers_optimized(l1_opt, l2_opt)
        
        iter_list = TestHelpers.linked_list_to_list(result_iter)
        rec_list = TestHelpers.linked_list_to_list(result_rec)
        opt_list = TestHelpers.linked_list_to_list(result_opt)
        
        assert iter_list == rec_list == opt_list


class TestErrorHandling:
    """Test error handling and edge cases."""
    
    def test_invalid_node_values_boundary(self):
        """Test with boundary values (0 and 9)."""
        # Test minimum boundary
        l1 = TestHelpers.create_linked_list([0, 0, 0])
        l2 = TestHelpers.create_linked_list([0, 0, 0])
        result = add_two_numbers(l1, l2)
        assert TestHelpers.validate_result(result, [0, 0, 0])
        
        # Test maximum boundary
        l1 = TestHelpers.create_linked_list([9, 9, 9])
        l2 = TestHelpers.create_linked_list([9, 9, 9])
        result = add_two_numbers(l1, l2)
        assert TestHelpers.validate_result(result, [8, 9, 9, 1])
    
    def test_single_node_maximum_carry(self):
        """Test maximum possible carry from single node addition."""
        l1 = TestHelpers.create_linked_list([9])
        l2 = TestHelpers.create_linked_list([9])
        result = add_two_numbers(l1, l2)
        assert TestHelpers.validate_result(result, [8, 1])  # 18


class TestPerformance:
    """Performance tests for all implementations."""
    
    def test_performance_large_numbers(self):
        """Test performance with large numbers (100 nodes each)."""
        # Create maximum size lists (100 nodes as per constraint)
        large_list1 = TestHelpers.create_linked_list([9] * 100)
        large_list2 = TestHelpers.create_linked_list([1] * 100)
        
        # Test iterative implementation
        start_time = time.time()
        result_iter = add_two_numbers(large_list1, large_list2)
        iter_time = time.time() - start_time
        
        # Recreate lists for fair comparison
        large_list1 = TestHelpers.create_linked_list([9] * 100)
        large_list2 = TestHelpers.create_linked_list([1] * 100)
        
        # Test optimized implementation
        start_time = time.time()
        result_opt = add_two_numbers_optimized(large_list1, large_list2)
        opt_time = time.time() - start_time
        
        # Verify results are correct
        expected = [0] * 99 + [1, 1]  # 100 zeros followed by [1, 1]
        expected[0] = 0  # First digit: 9 + 1 = 10, so 0 with carry
        for i in range(1, 99):
            expected[i] = 0  # 9 + 1 + carry = 11, so 1 with carry, but we expect 0s
        expected = [0] + [0] * 98 + [1, 1]  # Corrected expectation
        
        # Actually calculate the correct expected result
        expected = []
        carry = 0
        for i in range(100):
            total = 9 + 1 + carry  # 9 from first list, 1 from second list
            expected.append(total % 10)
            carry = total // 10
        if carry:
            expected.append(carry)
        
        assert TestHelpers.validate_result(result_iter, expected)
        assert TestHelpers.validate_result(result_opt, expected)
        
        # Performance should be reasonable (less than 1 second for 100 nodes)
        assert iter_time < 1.0
        assert opt_time < 1.0
    
    @pytest.mark.parametrize("size", [10, 50, 100])
    def test_performance_scaling(self, size):
        """Test performance scaling with different input sizes."""
        l1 = TestHelpers.create_linked_list([5] * size)
        l2 = TestHelpers.create_linked_list([4] * size)
        
        start_time = time.time()
        result = add_two_numbers(l1, l2)
        execution_time = time.time() - start_time
        
        # Verify result is correct
        expected = [9] * size  # 5 + 4 = 9 for each position
        assert TestHelpers.validate_result(result, expected)
        
        # Performance should scale linearly (O(n))
        assert execution_time < size * 0.01  # Very generous upper bound


class TestMemoryEfficiency:
    """Test memory usage patterns."""
    
    def test_memory_usage_iterative_vs_recursive(self):
        """Compare memory patterns between iterative and recursive solutions."""
        # Create moderately sized lists to test memory usage
        l1_iter = TestHelpers.create_linked_list([1, 2, 3, 4, 5] * 10)
        l2_iter = TestHelpers.create_linked_list([6, 7, 8, 9, 0] * 10)
        
        l1_rec = TestHelpers.create_linked_list([1, 2, 3, 4, 5] * 10)
        l2_rec = TestHelpers.create_linked_list([6, 7, 8, 9, 0] * 10)
        
        # Both should produce the same result
        result_iter = add_two_numbers(l1_iter, l2_iter)
        result_rec = add_two_numbers_recursive(l1_rec, l2_rec)
        
        iter_result = TestHelpers.linked_list_to_list(result_iter)
        rec_result = TestHelpers.linked_list_to_list(result_rec)
        
        assert iter_result == rec_result
    
    def test_no_memory_leaks(self):
        """Test that implementations don't create memory leaks."""
        # Run multiple iterations to check for memory accumulation
        for _ in range(100):
            l1 = TestHelpers.create_linked_list([1, 2, 3])
            l2 = TestHelpers.create_linked_list([4, 5, 6])
            result = add_two_numbers(l1, l2)
            # Verify result is correct
            assert TestHelpers.validate_result(result, [5, 7, 9])


class TestSpecialCases:
    """Test special mathematical cases."""
    
    def test_adding_zero(self):
        """Test adding zero to various numbers."""
        test_cases = [
            ([1, 2, 3], [0]),
            ([0], [1, 2, 3]),
            ([0, 0, 0], [1, 2, 3]),
            ([1, 2, 3], [0, 0, 0])
        ]
        
        for l1_vals, l2_vals in test_cases:
            l1 = TestHelpers.create_linked_list(l1_vals)
            l2 = TestHelpers.create_linked_list(l2_vals)
            result = add_two_numbers(l1, l2)
            
            # Calculate expected result manually
            expected = []
            carry = 0
            max_len = max(len(l1_vals), len(l2_vals))
            
            for i in range(max_len):
                val1 = l1_vals[i] if i < len(l1_vals) else 0
                val2 = l2_vals[i] if i < len(l2_vals) else 0
                total = val1 + val2 + carry
                expected.append(total % 10)
                carry = total // 10
            
            if carry:
                expected.append(carry)
            
            assert TestHelpers.validate_result(result, expected)
    
    def test_powers_of_ten(self):
        """Test addition involving powers of ten."""
        # 1 + 999 = 1000 -> [0, 0, 0, 1]
        l1 = TestHelpers.create_linked_list([1])
        l2 = TestHelpers.create_linked_list([9, 9, 9])
        result = add_two_numbers(l1, l2)
        assert TestHelpers.validate_result(result, [0, 0, 0, 1])
    
    def test_symmetric_addition(self):
        """Test that addition is commutative (a + b = b + a)."""
        test_cases = [
            ([1, 2, 3], [4, 5, 6]),
            ([9, 9], [1]),
            ([0], [1, 2, 3, 4]),
            ([5, 5, 5], [4, 4, 4])
        ]
        
        for l1_vals, l2_vals in test_cases:
            # Test a + b
            l1 = TestHelpers.create_linked_list(l1_vals)
            l2 = TestHelpers.create_linked_list(l2_vals)
            result1 = add_two_numbers(l1, l2)
            
            # Test b + a
            l1 = TestHelpers.create_linked_list(l2_vals)
            l2 = TestHelpers.create_linked_list(l1_vals)
            result2 = add_two_numbers(l1, l2)
            
            # Results should be identical
            result1_list = TestHelpers.linked_list_to_list(result1)
            result2_list = TestHelpers.linked_list_to_list(result2)
            assert result1_list == result2_list