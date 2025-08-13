import pytest
from leetcode_problems.reverse_linked_list_ii import Solution


# Definition for singly-linked list (needed for tests)
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
    
    def __eq__(self, other):
        """Enable comparison between ListNode objects for testing"""
        if not isinstance(other, ListNode):
            return False
        current_self = self
        current_other = other
        
        while current_self and current_other:
            if current_self.val != current_other.val:
                return False
            current_self = current_self.next
            current_other = current_other.next
        
        return current_self is None and current_other is None


class TestHelpers:
    """Helper functions for creating and converting linked lists"""
    
    @staticmethod
    def create_linked_list(values):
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
    def linked_list_to_list(head):
        """Convert linked list to Python list for easy comparison"""
        result = []
        current = head
        while current:
            result.append(current.val)
            current = current.next
        return result
    
    @staticmethod
    def assert_linked_lists_equal(actual, expected_values):
        """Assert that linked list matches expected values"""
        actual_values = TestHelpers.linked_list_to_list(actual)
        assert actual_values == expected_values, f"Expected {expected_values}, but got {actual_values}"


class TestReverseBetween:
    """Comprehensive test suite for reverseBetween function"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.solution = Solution()
        self.helpers = TestHelpers()
    
    # Basic functionality tests
    def test_reverse_single_element_range(self):
        """Test reversing a single element (m == n)"""
        # [1,2,3,4,5], m=3, n=3 -> [1,2,3,4,5]
        head = self.helpers.create_linked_list([1, 2, 3, 4, 5])
        result = self.solution.reverseBetween(head, 3, 3)
        self.helpers.assert_linked_lists_equal(result, [1, 2, 3, 4, 5])
    
    def test_reverse_two_elements(self):
        """Test reversing two consecutive elements"""
        # [1,2,3,4,5], m=2, n=3 -> [1,3,2,4,5]
        head = self.helpers.create_linked_list([1, 2, 3, 4, 5])
        result = self.solution.reverseBetween(head, 2, 3)
        self.helpers.assert_linked_lists_equal(result, [1, 3, 2, 4, 5])
    
    def test_reverse_middle_portion(self):
        """Test reversing a middle portion of the list"""
        # [1,2,3,4,5], m=2, n=4 -> [1,4,3,2,5]
        head = self.helpers.create_linked_list([1, 2, 3, 4, 5])
        result = self.solution.reverseBetween(head, 2, 4)
        self.helpers.assert_linked_lists_equal(result, [1, 4, 3, 2, 5])
    
    def test_reverse_entire_list(self):
        """Test reversing the entire list"""
        # [1,2,3,4,5], m=1, n=5 -> [5,4,3,2,1]
        head = self.helpers.create_linked_list([1, 2, 3, 4, 5])
        result = self.solution.reverseBetween(head, 1, 5)
        self.helpers.assert_linked_lists_equal(result, [5, 4, 3, 2, 1])
    
    def test_reverse_from_beginning(self):
        """Test reversing from the beginning to middle"""
        # [1,2,3,4,5], m=1, n=3 -> [3,2,1,4,5]
        head = self.helpers.create_linked_list([1, 2, 3, 4, 5])
        result = self.solution.reverseBetween(head, 1, 3)
        self.helpers.assert_linked_lists_equal(result, [3, 2, 1, 4, 5])
    
    def test_reverse_to_end(self):
        """Test reversing from middle to the end"""
        # [1,2,3,4,5], m=3, n=5 -> [1,2,5,4,3]
        head = self.helpers.create_linked_list([1, 2, 3, 4, 5])
        result = self.solution.reverseBetween(head, 3, 5)
        self.helpers.assert_linked_lists_equal(result, [1, 2, 5, 4, 3])
    
    # Edge cases and boundary conditions
    def test_single_node_list(self):
        """Test with a single node list"""
        # [1], m=1, n=1 -> [1]
        head = self.helpers.create_linked_list([1])
        result = self.solution.reverseBetween(head, 1, 1)
        self.helpers.assert_linked_lists_equal(result, [1])
    
    def test_two_node_list_reverse_both(self):
        """Test with two node list reversing both"""
        # [1,2], m=1, n=2 -> [2,1]
        head = self.helpers.create_linked_list([1, 2])
        result = self.solution.reverseBetween(head, 1, 2)
        self.helpers.assert_linked_lists_equal(result, [2, 1])
    
    def test_two_node_list_reverse_first(self):
        """Test with two node list reversing only first"""
        # [1,2], m=1, n=1 -> [1,2]
        head = self.helpers.create_linked_list([1, 2])
        result = self.solution.reverseBetween(head, 1, 1)
        self.helpers.assert_linked_lists_equal(result, [1, 2])
    
    def test_two_node_list_reverse_second(self):
        """Test with two node list reversing only second"""
        # [1,2], m=2, n=2 -> [1,2]
        head = self.helpers.create_linked_list([1, 2])
        result = self.solution.reverseBetween(head, 2, 2)
        self.helpers.assert_linked_lists_equal(result, [1, 2])
    
    def test_minimum_valid_range(self):
        """Test minimum valid range (m=1, n=1)"""
        head = self.helpers.create_linked_list([5, 3, 8, 1])
        result = self.solution.reverseBetween(head, 1, 1)
        self.helpers.assert_linked_lists_equal(result, [5, 3, 8, 1])
    
    def test_large_list_partial_reverse(self):
        """Test with a larger list and partial reverse"""
        # Test with 10 elements, reverse middle portion
        values = list(range(1, 11))  # [1,2,3,4,5,6,7,8,9,10]
        head = self.helpers.create_linked_list(values)
        result = self.solution.reverseBetween(head, 4, 7)
        expected = [1, 2, 3, 7, 6, 5, 4, 8, 9, 10]
        self.helpers.assert_linked_lists_equal(result, expected)
    
    def test_duplicate_values(self):
        """Test with duplicate values in the list"""
        # [1,2,2,3,3,3,4], m=2, n=6 -> [1,3,3,3,2,2,4]
        head = self.helpers.create_linked_list([1, 2, 2, 3, 3, 3, 4])
        result = self.solution.reverseBetween(head, 2, 6)
        self.helpers.assert_linked_lists_equal(result, [1, 3, 3, 3, 2, 2, 4])
    
    def test_negative_values(self):
        """Test with negative values"""
        # [-1,-2,3,-4,5], m=2, n=4 -> [-1,-4,3,-2,5]
        head = self.helpers.create_linked_list([-1, -2, 3, -4, 5])
        result = self.solution.reverseBetween(head, 2, 4)
        self.helpers.assert_linked_lists_equal(result, [-1, -4, 3, -2, 5])
    
    def test_zero_values(self):
        """Test with zero values"""
        # [0,1,0,2,0], m=1, n=3 -> [0,1,0,2,0]
        head = self.helpers.create_linked_list([0, 1, 0, 2, 0])
        result = self.solution.reverseBetween(head, 2, 4)
        self.helpers.assert_linked_lists_equal(result, [0, 2, 0, 1, 0])
    
    # Performance and stress tests
    def test_large_list_performance(self):
        """Test with a large list to check performance"""
        # Create a list with 1000 elements
        large_values = list(range(1000))
        head = self.helpers.create_linked_list(large_values)
        
        # Reverse middle portion (indices 400-600)
        result = self.solution.reverseBetween(head, 401, 601)
        
        # Verify the result
        expected = (list(range(400)) + 
                   list(range(600, 399, -1)) + 
                   list(range(601, 1000)))
        self.helpers.assert_linked_lists_equal(result, expected)
    
    def test_maximum_range_large_list(self):
        """Test reversing entire large list"""
        values = list(range(100))
        head = self.helpers.create_linked_list(values)
        result = self.solution.reverseBetween(head, 1, 100)
        expected = list(range(99, -1, -1))
        self.helpers.assert_linked_lists_equal(result, expected)
    
    # Error boundary tests (testing edge cases of the algorithm)
    def test_adjacent_positions(self):
        """Test reversing adjacent positions at various points"""
        # Test m=1, n=2
        head = self.helpers.create_linked_list([1, 2, 3, 4])
        result = self.solution.reverseBetween(head, 1, 2)
        self.helpers.assert_linked_lists_equal(result, [2, 1, 3, 4])
        
        # Test m=3, n=4 (last two elements)
        head = self.helpers.create_linked_list([1, 2, 3, 4])
        result = self.solution.reverseBetween(head, 3, 4)
        self.helpers.assert_linked_lists_equal(result, [1, 2, 4, 3])
    
    def test_list_integrity_after_reverse(self):
        """Test that the original list structure is properly maintained"""
        original_values = [1, 2, 3, 4, 5, 6]
        head = self.helpers.create_linked_list(original_values)
        
        # Store original next relationships for verification
        result = self.solution.reverseBetween(head, 2, 5)
        
        # Verify no cycles were created by using object id tracking
        visited = set()
        current = result
        count = 0
        while current and count < 20:  # Prevent infinite loop, normal list should be 6 elements
            node_id = id(current)
            assert node_id not in visited, "Cycle detected in result list"
            visited.add(node_id)
            current = current.next
            count += 1
        
        # Verify correct values
        self.helpers.assert_linked_lists_equal(result, [1, 5, 4, 3, 2, 6])
    
    def test_m_equals_n_various_positions(self):
        """Test m == n at different positions"""
        values = [10, 20, 30, 40, 50]
        
        for pos in range(1, 6):
            head = self.helpers.create_linked_list(values)
            result = self.solution.reverseBetween(head, pos, pos)
            self.helpers.assert_linked_lists_equal(result, values)
    
    # Additional edge cases based on the implementation
    def test_preserve_original_list_reference_structure(self):
        """Test that non-reversed portions maintain their structure"""
        # Create nodes with specific references to test pointer integrity
        node1 = ListNode(1)
        node2 = ListNode(2)
        node3 = ListNode(3)
        node4 = ListNode(4)
        node5 = ListNode(5)
        
        node1.next = node2
        node2.next = node3
        node3.next = node4
        node4.next = node5
        
        result = self.solution.reverseBetween(node1, 2, 4)
        
        # Check that node1 is still the first node and node5 is still reachable
        assert result.val == 1
        current = result
        values = []
        while current:
            values.append(current.val)
            current = current.next
        
        assert values == [1, 4, 3, 2, 5]


class TestErrorHandling:
    """Test error handling and invalid inputs"""
    
    def setup_method(self):
        self.solution = Solution()
        self.helpers = TestHelpers()
    
    def test_none_head(self):
        """Test behavior with None head - should be handled gracefully"""
        # Note: The current implementation doesn't explicitly handle None
        # This test documents the expected behavior
        try:
            result = self.solution.reverseBetween(None, 1, 1)
            # If it doesn't crash, verify the result
            assert result is None or self.helpers.linked_list_to_list(result) == []
        except (AttributeError, TypeError):
            # If it crashes with None, that's also acceptable behavior
            # as the problem constraints typically assume valid input
            pass
    
    # Note: The problem typically assumes 1 <= m <= n <= length of list
    # so we don't test invalid m/n values as they're outside problem constraints


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v", "--tb=short"]) 