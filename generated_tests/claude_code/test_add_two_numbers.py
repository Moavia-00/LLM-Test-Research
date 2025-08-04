"""
Comprehensive pytest unit tests for add_two_numbers.py

Tests cover:
- All three implementations (iterative, recursive, optimized)
- Edge cases and boundary conditions
- Performance considerations
- Error handling validation
- Complete code path coverage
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


class TestAddTwoNumbers:
    """Test suite for all add_two_numbers implementations."""
    
    def create_linked_list(self, digits: List[int]) -> Optional[ListNode]:
        """Helper to create linked list from list of digits."""
        if not digits:
            return None
        
        head = ListNode(digits[0])
        current = head
        for digit in digits[1:]:
            current.next = ListNode(digit)
            current = current.next
        return head
    
    def linked_list_to_list(self, head: Optional[ListNode]) -> List[int]:
        """Helper to convert linked list to list of digits."""
        result = []
        current = head
        while current:
            result.append(current.val)
            current = current.next
        return result
    
    @pytest.fixture(params=[
        add_two_numbers,
        add_two_numbers_recursive,
        add_two_numbers_optimized
    ])
    def add_function(self, request):
        """Parameterized fixture to test all three implementations."""
        return request.param
    
    def test_basic_addition_no_carry(self, add_function):
        """Test basic addition without carry propagation."""
        # 21 + 34 = 55 (reversed: [1,2] + [4,3] = [5,5])
        l1 = self.create_linked_list([1, 2])
        l2 = self.create_linked_list([4, 3])
        result = add_function(l1, l2)
        assert self.linked_list_to_list(result) == [5, 5]
    
    def test_basic_addition_with_carry(self, add_function):
        """Test addition with carry propagation."""
        # 342 + 465 = 807 (reversed: [2,4,3] + [5,6,4] = [7,0,8])
        l1 = self.create_linked_list([2, 4, 3])
        l2 = self.create_linked_list([5, 6, 4])
        result = add_function(l1, l2)
        assert self.linked_list_to_list(result) == [7, 0, 8]
    
    def test_single_digit_addition(self, add_function):
        """Test addition of single digits."""
        # 0 + 0 = 0
        l1 = self.create_linked_list([0])
        l2 = self.create_linked_list([0])
        result = add_function(l1, l2)
        assert self.linked_list_to_list(result) == [0]
        
        # 5 + 5 = 10 (carry case)
        l1 = self.create_linked_list([5])
        l2 = self.create_linked_list([5])
        result = add_function(l1, l2)
        assert self.linked_list_to_list(result) == [0, 1]
    
    def test_different_length_lists(self, add_function):
        """Test addition with different length lists."""
        # 9999 + 1 = 10000 (reversed: [9,9,9,9] + [1] = [0,0,0,0,1])
        l1 = self.create_linked_list([9, 9, 9, 9])
        l2 = self.create_linked_list([1])
        result = add_function(l1, l2)
        assert self.linked_list_to_list(result) == [0, 0, 0, 0, 1]
        
        # 1 + 9999 = 10000 (test commutativity)
        l1 = self.create_linked_list([1])
        l2 = self.create_linked_list([9, 9, 9, 9])
        result = add_function(l1, l2)
        assert self.linked_list_to_list(result) == [0, 0, 0, 0, 1]
    
    def test_maximum_carry_propagation(self, add_function):
        """Test maximum carry propagation scenario."""
        # 9999999 + 9999 = 10009998 (reversed: [9,9,9,9,9,9,9] + [9,9,9,9] = [8,9,9,9,0,0,0,1])
        l1 = self.create_linked_list([9, 9, 9, 9, 9, 9, 9])
        l2 = self.create_linked_list([9, 9, 9, 9])
        result = add_function(l1, l2)
        assert self.linked_list_to_list(result) == [8, 9, 9, 9, 0, 0, 0, 1]
    
    def test_all_nines(self, add_function):
        """Test addition of all 9s to trigger maximum carries."""
        # 999 + 999 = 1998 (reversed: [9,9,9] + [9,9,9] = [8,9,9,1])
        l1 = self.create_linked_list([9, 9, 9])
        l2 = self.create_linked_list([9, 9, 9])
        result = add_function(l1, l2)
        assert self.linked_list_to_list(result) == [8, 9, 9, 1]
    
    def test_one_empty_list(self, add_function):
        """Test addition with one empty list (None)."""
        # Test with first list None
        l1 = None
        l2 = self.create_linked_list([1, 2, 3])
        result = add_function(l1, l2)
        assert self.linked_list_to_list(result) == [1, 2, 3]
        
        # Test with second list None
        l1 = self.create_linked_list([4, 5, 6])
        l2 = None
        result = add_function(l1, l2)
        assert self.linked_list_to_list(result) == [4, 5, 6]
    
    def test_both_empty_lists(self, add_function):
        """Test addition with both lists empty (None)."""
        result = add_function(None, None)
        assert result is None
    
    def test_large_numbers(self, add_function):
        """Test addition of large numbers for correctness."""
        # Create large numbers: 123456789 + 987654321 = 1111111110
        # Reversed: [9,8,7,6,5,4,3,2,1] + [1,2,3,4,5,6,7,8,9] = [0,1,1,1,1,1,1,1,1,1]
        l1 = self.create_linked_list([9, 8, 7, 6, 5, 4, 3, 2, 1])
        l2 = self.create_linked_list([1, 2, 3, 4, 5, 6, 7, 8, 9])
        result = add_function(l1, l2)
        assert self.linked_list_to_list(result) == [0, 1, 1, 1, 1, 1, 1, 1, 1, 1]
    
    def test_trailing_zeros(self, add_function):
        """Test numbers that result in trailing zeros."""
        # 100 + 200 = 300 (reversed: [0,0,1] + [0,0,2] = [0,0,3])
        l1 = self.create_linked_list([0, 0, 1])
        l2 = self.create_linked_list([0, 0, 2])
        result = add_function(l1, l2)
        assert self.linked_list_to_list(result) == [0, 0, 3]
    
    def test_boundary_digit_values(self, add_function):
        """Test boundary values for digits (0 and 9)."""
        # Test all 0s
        l1 = self.create_linked_list([0, 0, 0])
        l2 = self.create_linked_list([0])
        result = add_function(l1, l2)
        assert self.linked_list_to_list(result) == [0, 0, 0]
        
        # Test mixing 0s and 9s
        l1 = self.create_linked_list([0, 9, 0])
        l2 = self.create_linked_list([1, 0, 9])
        result = add_function(l1, l2)
        assert self.linked_list_to_list(result) == [1, 9, 9]
    
    def test_single_carry_at_end(self, add_function):
        """Test scenarios where carry occurs only at the end."""
        # 99 + 1 = 100 (reversed: [9,9] + [1] = [0,0,1])
        l1 = self.create_linked_list([9, 9])
        l2 = self.create_linked_list([1])
        result = add_function(l1, l2)
        assert self.linked_list_to_list(result) == [0, 0, 1]
    
    def test_no_carry_throughout(self, add_function):
        """Test addition with no carry at any position."""
        # 1111 + 2222 = 3333 (reversed: [1,1,1,1] + [2,2,2,2] = [3,3,3,3])
        l1 = self.create_linked_list([1, 1, 1, 1])
        l2 = self.create_linked_list([2, 2, 2, 2])
        result = add_function(l1, l2)
        assert self.linked_list_to_list(result) == [3, 3, 3, 3]
    
    def test_maximum_length_constraint(self, add_function):
        """Test with maximum length according to constraints (100 nodes)."""
        # Create two 50-digit numbers
        digits1 = [1] * 50
        digits2 = [1] * 50
        l1 = self.create_linked_list(digits1)
        l2 = self.create_linked_list(digits2)
        result = add_function(l1, l2)
        expected = [2] * 50
        assert self.linked_list_to_list(result) == expected
    
    def test_alternating_carry_pattern(self, add_function):
        """Test alternating carry propagation pattern."""
        # 595 + 595 = 1190 (reversed: [5,9,5] + [5,9,5] = [0,9,1,1])
        l1 = self.create_linked_list([5, 9, 5])
        l2 = self.create_linked_list([5, 9, 5])
        result = add_function(l1, l2)
        assert self.linked_list_to_list(result) == [0, 9, 1, 1]


class TestErrorHandling:
    """Test error handling and input validation."""
    
    def test_invalid_node_values(self):
        """Test behavior with invalid node values (outside 0-9 range)."""
        # Create node with invalid value
        node = ListNode(10)
        
        # The functions should still work but results may be unexpected
        # This tests robustness rather than correctness
        l1 = ListNode(10)
        l2 = ListNode(5)
        
        result = add_two_numbers(l1, l2)
        assert result.val == 5  # 10 + 5 = 15, digit = 15 % 10 = 5
        assert result.next.val == 1  # carry = 15 // 10 = 1
    
    def test_negative_values(self):
        """Test behavior with negative values (not in spec but testing robustness)."""
        l1 = ListNode(-1)
        l2 = ListNode(2)
        
        result = add_two_numbers(l1, l2)
        assert result.val == 1  # -1 + 2 = 1


class TestPerformance:
    """Performance tests for the implementations."""
    
    def create_large_number(self, length: int, digit: int = 9) -> ListNode:
        """Create a large number with specified length and digit."""
        head = ListNode(digit)
        current = head
        for _ in range(length - 1):
            current.next = ListNode(digit)
            current = current.next
        return head
    
    @pytest.mark.performance
    def test_performance_large_numbers(self):
        """Test performance with large numbers."""
        # Create two 1000-digit numbers
        l1 = self.create_large_number(1000, 9)
        l2 = self.create_large_number(1000, 1)
        
        # Test iterative version
        start_time = time.time()
        result1 = add_two_numbers(l1, l2)
        iterative_time = time.time() - start_time
        
        # Recreate lists for fair comparison
        l1 = self.create_large_number(1000, 9)
        l2 = self.create_large_number(1000, 1)
        
        # Test optimized version
        start_time = time.time()
        result2 = add_two_numbers_optimized(l1, l2)
        optimized_time = time.time() - start_time
        
        # Both should complete in reasonable time (< 1 second)
        assert iterative_time < 1.0
        assert optimized_time < 1.0
        
        # Results should be identical
        def lists_equal(head1, head2):
            while head1 and head2:
                if head1.val != head2.val:
                    return False
                head1 = head1.next
                head2 = head2.next
            return head1 is None and head2 is None
        
        assert lists_equal(result1, result2)
    
    @pytest.mark.performance
    def test_memory_efficiency(self):
        """Test that functions don't create excessive temporary objects."""
        import gc
        
        # Force garbage collection
        gc.collect()
        initial_objects = len(gc.get_objects())
        
        # Create and process large numbers
        l1 = self.create_large_number(500, 7)
        l2 = self.create_large_number(500, 3)
        
        result = add_two_numbers_optimized(l1, l2)
        
        # Verify result exists
        assert result is not None
        
        # Clean up
        del l1, l2, result
        gc.collect()
        
        final_objects = len(gc.get_objects())
        
        # Should not have excessive object growth
        object_growth = final_objects - initial_objects
        assert object_growth < 100  # Allow some growth but not excessive


class TestRecursiveSpecific:
    """Tests specific to the recursive implementation."""
    
    def test_recursion_depth(self):
        """Test recursive implementation with deep recursion."""
        # Test with moderately deep recursion (100 levels)
        digits = [1] * 100
        l1 = self.create_linked_list(digits)
        l2 = self.create_linked_list(digits)
        
        # Should not cause stack overflow
        result = add_two_numbers_recursive(l1, l2)
        assert result is not None
        
        # Verify correctness
        expected = [2] * 100
        assert self.linked_list_to_list(result) == expected
    
    def create_linked_list(self, digits):
        """Helper method for recursive tests."""
        if not digits:
            return None
        head = ListNode(digits[0])
        current = head
        for digit in digits[1:]:
            current.next = ListNode(digit)
            current = current.next
        return head
    
    def linked_list_to_list(self, head):
        """Helper method for recursive tests."""
        result = []
        current = head
        while current:
            result.append(current.val)
            current = current.next
        return result


class TestEdgeCasesComprehensive:
    """Comprehensive edge case testing."""
    
    def create_linked_list(self, digits):
        """Helper method."""
        if not digits:
            return None
        head = ListNode(digits[0])
        current = head
        for digit in digits[1:]:
            current.next = ListNode(digit)
            current = current.next
        return head
    
    def linked_list_to_list(self, head):
        """Helper method."""
        result = []
        current = head
        while current:
            result.append(current.val)
            current = current.next
        return result
    
    @pytest.fixture(params=[
        add_two_numbers,
        add_two_numbers_recursive,
        add_two_numbers_optimized
    ])
    def add_function(self, request):
        """Parameterized fixture."""
        return request.param
    
    def test_extreme_length_difference(self, add_function):
        """Test with extreme length differences."""
        # Very short + very long
        l1 = self.create_linked_list([9])
        l2 = self.create_linked_list([1] * 50)
        result = add_function(l1, l2)
        
        # 9 + 11111...1 (50 ones) = 11111...10 (49 ones followed by 10)
        # In reverse: [9] + [1,1,1,...] = [0,2,1,1,1,...]
        expected = [0, 2] + [1] * 48  # 9+1=10 (0 carry 1), 1+carry=2, rest are 1s
        assert self.linked_list_to_list(result) == expected
    
    def test_consecutive_carries(self, add_function):
        """Test multiple consecutive carries."""
        # 9999 + 1 = 10000
        l1 = self.create_linked_list([9, 9, 9, 9])
        l2 = self.create_linked_list([1])
        result = add_function(l1, l2)
        assert self.linked_list_to_list(result) == [0, 0, 0, 0, 1]
    
    def test_no_final_carry(self, add_function):
        """Test cases where intermediate carries don't result in final carry."""
        # 19 + 81 = 100, but no final carry beyond expected digits
        l1 = self.create_linked_list([9, 1])  # 19
        l2 = self.create_linked_list([1, 8])  # 81
        result = add_function(l1, l2)
        assert self.linked_list_to_list(result) == [0, 0, 1]  # 100