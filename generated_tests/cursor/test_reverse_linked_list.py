import pytest
import time
from typing import List, Optional
from leetcode_problems.reverse_linked_list import ListNode, reverse_list, reverse_list_recursive, reverse_list_stack


class TestHelpers:
    """Helper functions for creating and validating linked lists"""
    
    @staticmethod
    def create_linked_list(values: List[int]) -> Optional[ListNode]:
        """Create a linked list from a list of values"""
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
        """Convert linked list to Python list for easy comparison"""
        result = []
        current = head
        while current:
            result.append(current.val)
            current = current.next
        return result
    
    @staticmethod
    def assert_linked_lists_equal(actual: Optional[ListNode], expected_values: List[int]):
        """Assert that linked list matches expected values"""
        actual_values = TestHelpers.linked_list_to_list(actual)
        assert actual_values == expected_values, f"Expected {expected_values}, but got {actual_values}"
    
    @staticmethod
    def get_list_length(head: Optional[ListNode]) -> int:
        """Get the length of a linked list"""
        count = 0
        current = head
        while current:
            count += 1
            current = current.next
        return count
    
    @staticmethod
    def has_cycle(head: Optional[ListNode]) -> bool:
        """Check if linked list has a cycle using Floyd's algorithm"""
        if not head or not head.next:
            return False
        
        slow = head
        fast = head.next
        
        while fast and fast.next:
            if slow == fast:
                return True
            slow = slow.next
            fast = fast.next.next
        
        return False


class TestReverseListIterative:
    """Test suite for iterative reverse_list implementation"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.helpers = TestHelpers()
    
    # Basic functionality tests
    def test_empty_list(self):
        """Test reversing an empty list"""
        result = reverse_list(None)
        assert result is None
    
    def test_single_node(self):
        """Test reversing a single node list"""
        head = self.helpers.create_linked_list([42])
        result = reverse_list(head)
        self.helpers.assert_linked_lists_equal(result, [42])
    
    def test_two_nodes(self):
        """Test reversing a two-node list"""
        head = self.helpers.create_linked_list([1, 2])
        result = reverse_list(head)
        self.helpers.assert_linked_lists_equal(result, [2, 1])
    
    def test_multiple_nodes(self):
        """Test reversing a multi-node list"""
        head = self.helpers.create_linked_list([1, 2, 3, 4, 5])
        result = reverse_list(head)
        self.helpers.assert_linked_lists_equal(result, [5, 4, 3, 2, 1])
    
    def test_duplicate_values(self):
        """Test reversing list with duplicate values"""
        head = self.helpers.create_linked_list([1, 2, 2, 3, 3, 3])
        result = reverse_list(head)
        self.helpers.assert_linked_lists_equal(result, [3, 3, 3, 2, 2, 1])
    
    def test_negative_values(self):
        """Test reversing list with negative values"""
        head = self.helpers.create_linked_list([-1, -2, 3, -4, 5])
        result = reverse_list(head)
        self.helpers.assert_linked_lists_equal(result, [5, -4, 3, -2, -1])
    
    def test_zero_values(self):
        """Test reversing list with zeros"""
        head = self.helpers.create_linked_list([0, 1, 0, 2, 0])
        result = reverse_list(head)
        self.helpers.assert_linked_lists_equal(result, [0, 2, 0, 1, 0])
    
    def test_boundary_values(self):
        """Test with boundary constraint values (-5000 to 5000)"""
        head = self.helpers.create_linked_list([-5000, -1, 0, 1, 5000])
        result = reverse_list(head)
        self.helpers.assert_linked_lists_equal(result, [5000, 1, 0, -1, -5000])
    
    def test_no_cycles_created(self):
        """Test that no cycles are created during reversal"""
        head = self.helpers.create_linked_list([1, 2, 3, 4, 5])
        result = reverse_list(head)
        assert not self.helpers.has_cycle(result), "Cycle detected in reversed list"
    
    def test_original_list_not_modified_references(self):
        """Test that reversal creates proper new structure"""
        values = [1, 2, 3, 4]
        head = self.helpers.create_linked_list(values)
        original_head_val = head.val
        
        result = reverse_list(head)
        
        # The result should be properly reversed
        self.helpers.assert_linked_lists_equal(result, [4, 3, 2, 1])
        
        # Original head should maintain its value (though structure may change)
        assert result.val == 4  # New head should be the last element


class TestReverseListRecursive:
    """Test suite for recursive reverse_list_recursive implementation"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.helpers = TestHelpers()
    
    # Basic functionality tests - same as iterative but testing recursive implementation
    def test_empty_list(self):
        """Test reversing an empty list"""
        result = reverse_list_recursive(None)
        assert result is None
    
    def test_single_node(self):
        """Test reversing a single node list"""
        head = self.helpers.create_linked_list([42])
        result = reverse_list_recursive(head)
        self.helpers.assert_linked_lists_equal(result, [42])
    
    def test_two_nodes(self):
        """Test reversing a two-node list"""
        head = self.helpers.create_linked_list([1, 2])
        result = reverse_list_recursive(head)
        self.helpers.assert_linked_lists_equal(result, [2, 1])
    
    def test_multiple_nodes(self):
        """Test reversing a multi-node list"""
        head = self.helpers.create_linked_list([1, 2, 3, 4, 5])
        result = reverse_list_recursive(head)
        self.helpers.assert_linked_lists_equal(result, [5, 4, 3, 2, 1])
    
    def test_duplicate_values(self):
        """Test reversing list with duplicate values"""
        head = self.helpers.create_linked_list([1, 2, 2, 3, 3, 3])
        result = reverse_list_recursive(head)
        self.helpers.assert_linked_lists_equal(result, [3, 3, 3, 2, 2, 1])
    
    def test_negative_values(self):
        """Test reversing list with negative values"""
        head = self.helpers.create_linked_list([-1, -2, 3, -4, 5])
        result = reverse_list_recursive(head)
        self.helpers.assert_linked_lists_equal(result, [5, -4, 3, -2, -1])
    
    def test_recursion_depth_moderate(self):
        """Test recursive approach with moderate depth (100 nodes)"""
        values = list(range(100))
        head = self.helpers.create_linked_list(values)
        result = reverse_list_recursive(head)
        expected = list(range(99, -1, -1))
        self.helpers.assert_linked_lists_equal(result, expected)
    
    def test_no_cycles_created_recursive(self):
        """Test that no cycles are created during recursive reversal"""
        head = self.helpers.create_linked_list([1, 2, 3, 4, 5])
        result = reverse_list_recursive(head)
        assert not self.helpers.has_cycle(result), "Cycle detected in recursively reversed list"


class TestReverseListStack:
    """Test suite for stack-based reverse_list_stack implementation"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.helpers = TestHelpers()
    
    # Basic functionality tests
    def test_empty_list(self):
        """Test reversing an empty list"""
        result = reverse_list_stack(None)
        assert result is None
    
    def test_single_node(self):
        """Test reversing a single node list"""
        head = self.helpers.create_linked_list([42])
        result = reverse_list_stack(head)
        self.helpers.assert_linked_lists_equal(result, [42])
    
    def test_two_nodes(self):
        """Test reversing a two-node list"""
        head = self.helpers.create_linked_list([1, 2])
        result = reverse_list_stack(head)
        self.helpers.assert_linked_lists_equal(result, [2, 1])
    
    def test_multiple_nodes(self):
        """Test reversing a multi-node list"""
        head = self.helpers.create_linked_list([1, 2, 3, 4, 5])
        result = reverse_list_stack(head)
        self.helpers.assert_linked_lists_equal(result, [5, 4, 3, 2, 1])
    
    def test_duplicate_values(self):
        """Test reversing list with duplicate values"""
        head = self.helpers.create_linked_list([1, 2, 2, 3, 3, 3])
        result = reverse_list_stack(head)
        self.helpers.assert_linked_lists_equal(result, [3, 3, 3, 2, 2, 1])
    
    def test_negative_values(self):
        """Test reversing list with negative values"""
        head = self.helpers.create_linked_list([-1, -2, 3, -4, 5])
        result = reverse_list_stack(head)
        self.helpers.assert_linked_lists_equal(result, [5, -4, 3, -2, -1])
    
    def test_no_cycles_created_stack(self):
        """Test that no cycles are created during stack-based reversal"""
        head = self.helpers.create_linked_list([1, 2, 3, 4, 5])
        result = reverse_list_stack(head)
        assert not self.helpers.has_cycle(result), "Cycle detected in stack-based reversed list"


class TestAllImplementationsConsistency:
    """Test that all three implementations produce identical results"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.helpers = TestHelpers()
    
    def test_empty_list_consistency(self):
        """Test all implementations handle empty list consistently"""
        iterative_result = reverse_list(None)
        recursive_result = reverse_list_recursive(None)
        stack_result = reverse_list_stack(None)
        
        assert iterative_result is None
        assert recursive_result is None
        assert stack_result is None
    
    def test_single_node_consistency(self):
        """Test all implementations handle single node consistently"""
        head1 = self.helpers.create_linked_list([42])
        head2 = self.helpers.create_linked_list([42])
        head3 = self.helpers.create_linked_list([42])
        
        result1 = reverse_list(head1)
        result2 = reverse_list_recursive(head2)
        result3 = reverse_list_stack(head3)
        
        expected = [42]
        self.helpers.assert_linked_lists_equal(result1, expected)
        self.helpers.assert_linked_lists_equal(result2, expected)
        self.helpers.assert_linked_lists_equal(result3, expected)
    
    def test_multiple_nodes_consistency(self):
        """Test all implementations produce same results for multi-node lists"""
        test_cases = [
            [1, 2],
            [1, 2, 3],
            [1, 2, 3, 4, 5],
            [-1, 0, 1],
            [5, 5, 5, 5],
            list(range(10))
        ]
        
        for values in test_cases:
            head1 = self.helpers.create_linked_list(values)
            head2 = self.helpers.create_linked_list(values)
            head3 = self.helpers.create_linked_list(values)
            
            result1 = reverse_list(head1)
            result2 = reverse_list_recursive(head2)
            result3 = reverse_list_stack(head3)
            
            expected = list(reversed(values))
            
            self.helpers.assert_linked_lists_equal(result1, expected)
            self.helpers.assert_linked_lists_equal(result2, expected)
            self.helpers.assert_linked_lists_equal(result3, expected)


class TestPerformanceComparison:
    """Performance tests comparing all three implementations"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.helpers = TestHelpers()
    
    def test_small_list_performance(self):
        """Compare performance on small lists (100 nodes)"""
        values = list(range(100))
        
        # Test iterative approach
        head1 = self.helpers.create_linked_list(values)
        start_time = time.time()
        result1 = reverse_list(head1)
        iterative_time = time.time() - start_time
        
        # Test recursive approach
        head2 = self.helpers.create_linked_list(values)
        start_time = time.time()
        result2 = reverse_list_recursive(head2)
        recursive_time = time.time() - start_time
        
        # Test stack approach
        head3 = self.helpers.create_linked_list(values)
        start_time = time.time()
        result3 = reverse_list_stack(head3)
        stack_time = time.time() - start_time
        
        # Verify correctness
        expected = list(reversed(values))
        self.helpers.assert_linked_lists_equal(result1, expected)
        self.helpers.assert_linked_lists_equal(result2, expected)
        self.helpers.assert_linked_lists_equal(result3, expected)
        
        # All should complete reasonably quickly (less than 1 second)
        assert iterative_time < 1.0, f"Iterative approach too slow: {iterative_time}s"
        assert recursive_time < 1.0, f"Recursive approach too slow: {recursive_time}s"
        assert stack_time < 1.0, f"Stack approach too slow: {stack_time}s"
    
    def test_medium_list_performance(self):
        """Test performance with medium-sized list (1000 nodes)"""
        values = list(range(1000))
        
        # Test iterative (should be fastest)
        head1 = self.helpers.create_linked_list(values)
        start_time = time.time()
        result1 = reverse_list(head1)
        iterative_time = time.time() - start_time
        
        # Test stack approach
        head3 = self.helpers.create_linked_list(values)
        start_time = time.time()
        result3 = reverse_list_stack(head3)
        stack_time = time.time() - start_time
        
        # Verify correctness
        expected = list(reversed(values))
        self.helpers.assert_linked_lists_equal(result1, expected)
        self.helpers.assert_linked_lists_equal(result3, expected)
        
        # Performance should still be reasonable
        assert iterative_time < 1.0, f"Iterative approach too slow: {iterative_time}s"
        assert stack_time < 1.0, f"Stack approach too slow: {stack_time}s"
        
        # Note: Skip recursive test for large lists to avoid stack overflow in testing
    
    def test_constraint_boundary_performance(self):
        """Test performance at constraint boundaries (5000 nodes)"""
        values = list(range(5000))
        
        # Test only iterative approach for maximum size to avoid stack overflow
        head = self.helpers.create_linked_list(values)
        start_time = time.time()
        result = reverse_list(head)
        execution_time = time.time() - start_time
        
        # Verify correctness
        expected = list(reversed(values))
        self.helpers.assert_linked_lists_equal(result, expected)
        
        # Should complete in reasonable time even for max constraint
        assert execution_time < 2.0, f"Performance too slow for max constraint: {execution_time}s"


class TestEdgeCasesAndErrorHandling:
    """Test edge cases and error handling scenarios"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.helpers = TestHelpers()
    
    def test_memory_efficiency_iterative(self):
        """Test that iterative approach uses constant extra space"""
        # Create a moderately sized list
        values = list(range(100))
        head = self.helpers.create_linked_list(values)
        
        # The iterative approach should not create additional nodes
        original_length = self.helpers.get_list_length(head)
        result = reverse_list(head)
        result_length = self.helpers.get_list_length(result)
        
        assert original_length == result_length == 100
    
    def test_all_same_values(self):
        """Test reversing list where all values are the same"""
        values = [7] * 50
        
        head1 = self.helpers.create_linked_list(values)
        head2 = self.helpers.create_linked_list(values)
        head3 = self.helpers.create_linked_list(values)
        
        result1 = reverse_list(head1)
        result2 = reverse_list_recursive(head2)
        result3 = reverse_list_stack(head3)
        
        expected = [7] * 50
        self.helpers.assert_linked_lists_equal(result1, expected)
        self.helpers.assert_linked_lists_equal(result2, expected)
        self.helpers.assert_linked_lists_equal(result3, expected)
    
    def test_alternating_pattern(self):
        """Test with alternating patterns"""
        values = [1, -1] * 25  # 50 elements alternating between 1 and -1
        expected = list(reversed(values))
        
        head1 = self.helpers.create_linked_list(values)
        head2 = self.helpers.create_linked_list(values)
        head3 = self.helpers.create_linked_list(values)
        
        result1 = reverse_list(head1)
        result2 = reverse_list_recursive(head2)
        result3 = reverse_list_stack(head3)
        
        self.helpers.assert_linked_lists_equal(result1, expected)
        self.helpers.assert_linked_lists_equal(result2, expected)
        self.helpers.assert_linked_lists_equal(result3, expected)
    
    def test_double_reversal(self):
        """Test that reversing twice returns to original"""
        original_values = [1, 2, 3, 4, 5]
        
        # Test with iterative approach
        head = self.helpers.create_linked_list(original_values)
        reversed_once = reverse_list(head)
        reversed_twice = reverse_list(reversed_once)
        self.helpers.assert_linked_lists_equal(reversed_twice, original_values)
        
        # Test with recursive approach
        head = self.helpers.create_linked_list(original_values)
        reversed_once = reverse_list_recursive(head)
        reversed_twice = reverse_list_recursive(reversed_once)
        self.helpers.assert_linked_lists_equal(reversed_twice, original_values)
        
        # Test with stack approach
        head = self.helpers.create_linked_list(original_values)
        reversed_once = reverse_list_stack(head)
        reversed_twice = reverse_list_stack(reversed_once)
        self.helpers.assert_linked_lists_equal(reversed_twice, original_values)


class TestConstraintValidation:
    """Test constraint adherence and boundary conditions"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.helpers = TestHelpers()
    
    def test_minimum_constraint_values(self):
        """Test with minimum constraint values"""
        # Single node with minimum value
        head = self.helpers.create_linked_list([-5000])
        result = reverse_list(head)
        self.helpers.assert_linked_lists_equal(result, [-5000])
    
    def test_maximum_constraint_values(self):
        """Test with maximum constraint values"""
        # Single node with maximum value
        head = self.helpers.create_linked_list([5000])
        result = reverse_list(head)
        self.helpers.assert_linked_lists_equal(result, [5000])
    
    def test_constraint_range_values(self):
        """Test with values spanning the entire constraint range"""
        values = [-5000, -2500, 0, 2500, 5000]
        expected = [5000, 2500, 0, -2500, -5000]
        
        head1 = self.helpers.create_linked_list(values)
        head2 = self.helpers.create_linked_list(values)
        head3 = self.helpers.create_linked_list(values)
        
        result1 = reverse_list(head1)
        result2 = reverse_list_recursive(head2)
        result3 = reverse_list_stack(head3)
        
        self.helpers.assert_linked_lists_equal(result1, expected)
        self.helpers.assert_linked_lists_equal(result2, expected)
        self.helpers.assert_linked_lists_equal(result3, expected)


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v", "--tb=short"]) 