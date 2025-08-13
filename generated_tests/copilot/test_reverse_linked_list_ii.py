import pytest
import sys
from typing import List, Optional

# Import the solution
from leetcode_problems.reverse_linked_list_ii import Solution


class ListNode:
    """Definition for singly-linked list."""
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
    
    def __eq__(self, other):
        """Custom equality check for testing purposes."""
        if not isinstance(other, ListNode):
            return False
        
        current_self = self
        current_other = other
        
        while current_self and current_other:
            if current_self.val != current_other.val:
                return False
            current_self = current_self.next
            current_other = current_other.next
        
        # Both should be None at the end
        return current_self is None and current_other is None
    
    def __repr__(self):
        """String representation for debugging."""
        values = []
        current = self
        while current:
            values.append(str(current.val))
            current = current.next
        return " -> ".join(values)


def create_linked_list(values: List[int]) -> Optional[ListNode]:
    """Helper function to create a linked list from a list of values."""
    if not values:
        return None
    
    head = ListNode(values[0])
    current = head
    
    for val in values[1:]:
        current.next = ListNode(val)
        current = current.next
    
    return head


def linked_list_to_list(head: Optional[ListNode]) -> List[int]:
    """Helper function to convert linked list to Python list for easier testing."""
    result = []
    current = head
    while current:
        result.append(current.val)
        current = current.next
    return result


class TestReverseBetween:
    """Comprehensive test suite for reverseBetween method."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    # Test Case 1: Basic functionality
    def test_reverse_middle_portion_basic(self):
        """Test reversing a middle portion of linked list."""
        # Input: 1->2->3->4->5, m=2, n=4
        # Expected: 1->4->3->2->5
        head = create_linked_list([1, 2, 3, 4, 5])
        result = self.solution.reverseBetween(head, 2, 4)
        expected = [1, 4, 3, 2, 5]
        assert linked_list_to_list(result) == expected
    
    def test_reverse_from_beginning(self):
        """Test reversing from the first node."""
        # Input: 1->2->3->4->5, m=1, n=3
        # Expected: 3->2->1->4->5
        head = create_linked_list([1, 2, 3, 4, 5])
        result = self.solution.reverseBetween(head, 1, 3)
        expected = [3, 2, 1, 4, 5]
        assert linked_list_to_list(result) == expected
    
    def test_reverse_to_end(self):
        """Test reversing from middle to the end."""
        # Input: 1->2->3->4->5, m=3, n=5
        # Expected: 1->2->5->4->3
        head = create_linked_list([1, 2, 3, 4, 5])
        result = self.solution.reverseBetween(head, 3, 5)
        expected = [1, 2, 5, 4, 3]
        assert linked_list_to_list(result) == expected
    
    def test_reverse_entire_list(self):
        """Test reversing the entire linked list."""
        # Input: 1->2->3->4->5, m=1, n=5
        # Expected: 5->4->3->2->1
        head = create_linked_list([1, 2, 3, 4, 5])
        result = self.solution.reverseBetween(head, 1, 5)
        expected = [5, 4, 3, 2, 1]
        assert linked_list_to_list(result) == expected
    
    # Test Case 2: Edge cases - single node scenarios
    def test_single_node_list_same_positions(self):
        """Test single node list where m equals n."""
        # Input: 1, m=1, n=1
        # Expected: 1 (no change)
        head = create_linked_list([1])
        result = self.solution.reverseBetween(head, 1, 1)
        expected = [1]
        assert linked_list_to_list(result) == expected
    
    def test_single_node_reversal_in_longer_list(self):
        """Test reversing a single node in a longer list."""
        # Input: 1->2->3->4->5, m=3, n=3
        # Expected: 1->2->3->4->5 (no change)
        head = create_linked_list([1, 2, 3, 4, 5])
        result = self.solution.reverseBetween(head, 3, 3)
        expected = [1, 2, 3, 4, 5]
        assert linked_list_to_list(result) == expected
    
    # Test Case 3: Edge cases - two node scenarios
    def test_two_node_list_reverse_both(self):
        """Test reversing both nodes in a two-node list."""
        # Input: 1->2, m=1, n=2
        # Expected: 2->1
        head = create_linked_list([1, 2])
        result = self.solution.reverseBetween(head, 1, 2)
        expected = [2, 1]
        assert linked_list_to_list(result) == expected
    
    def test_two_adjacent_nodes_in_longer_list(self):
        """Test reversing two adjacent nodes in a longer list."""
        # Input: 1->2->3->4->5, m=2, n=3
        # Expected: 1->3->2->4->5
        head = create_linked_list([1, 2, 3, 4, 5])
        result = self.solution.reverseBetween(head, 2, 3)
        expected = [1, 3, 2, 4, 5]
        assert linked_list_to_list(result) == expected
    
    # Test Case 4: Boundary conditions
    def test_reverse_first_two_nodes(self):
        """Test reversing first two nodes."""
        # Input: 1->2->3->4->5, m=1, n=2
        # Expected: 2->1->3->4->5
        head = create_linked_list([1, 2, 3, 4, 5])
        result = self.solution.reverseBetween(head, 1, 2)
        expected = [2, 1, 3, 4, 5]
        assert linked_list_to_list(result) == expected
    
    def test_reverse_last_two_nodes(self):
        """Test reversing last two nodes."""
        # Input: 1->2->3->4->5, m=4, n=5
        # Expected: 1->2->3->5->4
        head = create_linked_list([1, 2, 3, 4, 5])
        result = self.solution.reverseBetween(head, 4, 5)
        expected = [1, 2, 3, 5, 4]
        assert linked_list_to_list(result) == expected
    
    # Test Case 5: Different list sizes
    def test_three_node_list_reverse_all(self):
        """Test reversing entire three-node list."""
        # Input: 1->2->3, m=1, n=3
        # Expected: 3->2->1
        head = create_linked_list([1, 2, 3])
        result = self.solution.reverseBetween(head, 1, 3)
        expected = [3, 2, 1]
        assert linked_list_to_list(result) == expected
    
    def test_large_list_partial_reverse(self):
        """Test reversing portion of a larger list."""
        # Input: 1->2->3->4->5->6->7->8->9->10, m=3, n=7
        # Expected: 1->2->7->6->5->4->3->8->9->10
        head = create_linked_list([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
        result = self.solution.reverseBetween(head, 3, 7)
        expected = [1, 2, 7, 6, 5, 4, 3, 8, 9, 10]
        assert linked_list_to_list(result) == expected
    
    # Test Case 6: Lists with duplicate values
    def test_duplicate_values_basic(self):
        """Test reversing list with duplicate values."""
        # Input: 1->2->2->3->3, m=2, n=4
        # Expected: 1->3->2->2->3
        head = create_linked_list([1, 2, 2, 3, 3])
        result = self.solution.reverseBetween(head, 2, 4)
        expected = [1, 3, 2, 2, 3]
        assert linked_list_to_list(result) == expected
    
    def test_all_same_values(self):
        """Test reversing list where all values are the same."""
        # Input: 5->5->5->5->5, m=2, n=4
        # Expected: 5->5->5->5->5 (visually same but structure should be correct)
        head = create_linked_list([5, 5, 5, 5, 5])
        result = self.solution.reverseBetween(head, 2, 4)
        expected = [5, 5, 5, 5, 5]
        assert linked_list_to_list(result) == expected
    
    # Test Case 7: Negative numbers and zero
    def test_negative_numbers(self):
        """Test reversing list with negative numbers."""
        # Input: -1->-2->3->-4->5, m=2, n=4
        # Expected: -1->-4->3->-2->5
        head = create_linked_list([-1, -2, 3, -4, 5])
        result = self.solution.reverseBetween(head, 2, 4)
        expected = [-1, -4, 3, -2, 5]
        assert linked_list_to_list(result) == expected
    
    def test_with_zero_values(self):
        """Test reversing list containing zero values."""
        # Input: 0->1->0->2->0, m=1, n=3
        # Expected: 0->1->0->2->0
        head = create_linked_list([0, 1, 0, 2, 0])
        result = self.solution.reverseBetween(head, 1, 3)
        expected = [0, 1, 0, 2, 0]
        assert linked_list_to_list(result) == expected
    
    # Test Case 8: Edge case validation
    def test_m_equals_n_various_positions(self):
        """Test m equals n at various positions."""
        test_cases = [
            ([1, 2, 3, 4, 5], 1, 1, [1, 2, 3, 4, 5]),
            ([1, 2, 3, 4, 5], 3, 3, [1, 2, 3, 4, 5]),
            ([1, 2, 3, 4, 5], 5, 5, [1, 2, 3, 4, 5]),
        ]
        
        for input_list, m, n, expected in test_cases:
            head = create_linked_list(input_list)
            result = self.solution.reverseBetween(head, m, n)
            assert linked_list_to_list(result) == expected, f"Failed for input {input_list}, m={m}, n={n}"
    
    # Test Case 9: Performance and stress testing
    def test_large_list_performance(self):
        """Test performance with a larger list."""
        # Create a list of 1000 elements
        large_list = list(range(1, 1001))
        head = create_linked_list(large_list)
        
        # Reverse middle portion (elements 100-900)
        result = self.solution.reverseBetween(head, 100, 900)
        result_list = linked_list_to_list(result)
        
        # Verify the structure
        assert len(result_list) == 1000
        assert result_list[:99] == large_list[:99]  # First 99 elements unchanged
        assert result_list[900:] == large_list[900:]  # Last 100 elements unchanged
        assert result_list[99:900] == large_list[99:900][::-1]  # Middle portion reversed
    
    def test_maximum_range_reversal(self):
        """Test reversing the maximum possible range."""
        # Test with different list sizes
        for size in [10, 50, 100]:
            input_list = list(range(1, size + 1))
            head = create_linked_list(input_list)
            result = self.solution.reverseBetween(head, 1, size)
            expected = input_list[::-1]
            assert linked_list_to_list(result) == expected, f"Failed for size {size}"
    
    # Test Case 10: Memory and reference integrity
    def test_node_reference_integrity(self):
        """Test that original nodes are reused, not copied."""
        head = create_linked_list([1, 2, 3, 4, 5])
        original_nodes = []
        current = head
        while current:
            original_nodes.append(current)
            current = current.next
        
        result = self.solution.reverseBetween(head, 2, 4)
        
        # Verify that the same node objects are used
        result_list = linked_list_to_list(result)
        assert result_list == [1, 4, 3, 2, 5]
        
        # Check that we're actually reusing nodes (memory efficiency)
        result_nodes = []
        current = result
        while current:
            result_nodes.append(current)
            current = current.next
        
        # All original nodes should be present in result (though in different order)
        assert len(original_nodes) == len(result_nodes)
        
        # Check that specific nodes are reused by comparing identity
        original_node_ids = [id(node) for node in original_nodes]
        result_node_ids = [id(node) for node in result_nodes]
        
        # All original node IDs should be present in result
        assert set(original_node_ids) == set(result_node_ids)
    
    # Test Case 11: Comprehensive integration tests
    def test_multiple_operations_same_list(self):
        """Test multiple reverse operations on the same conceptual list structure."""
        # This tests the robustness of the implementation
        test_scenarios = [
            ([1, 2, 3, 4, 5, 6], 2, 5, [1, 5, 4, 3, 2, 6]),
            ([1, 5, 4, 3, 2, 6], 1, 2, [5, 1, 4, 3, 2, 6]),
            ([5, 1, 4, 3, 2, 6], 3, 6, [5, 1, 6, 2, 3, 4]),
        ]
        
        for input_list, m, n, expected in test_scenarios:
            head = create_linked_list(input_list)
            result = self.solution.reverseBetween(head, m, n)
            assert linked_list_to_list(result) == expected
    
    # Test Case 12: Edge cases with specific patterns
    def test_alternating_pattern(self):
        """Test reversing sections of lists with alternating patterns."""
        # Input: 1->0->1->0->1->0, m=2, n=5
        # Expected: 1->1->0->1->0->0
        head = create_linked_list([1, 0, 1, 0, 1, 0])
        result = self.solution.reverseBetween(head, 2, 5)
        expected = [1, 1, 0, 1, 0, 0]
        assert linked_list_to_list(result) == expected
    
    def test_ascending_descending_pattern(self):
        """Test with ascending then descending pattern."""
        # Input: 1->2->3->4->3->2->1, m=2, n=6
        # Expected: 1->2->3->4->3->2->1
        head = create_linked_list([1, 2, 3, 4, 3, 2, 1])
        result = self.solution.reverseBetween(head, 2, 6)
        expected = [1, 2, 3, 4, 3, 2, 1]
        assert linked_list_to_list(result) == expected


# Additional utility tests for our helper functions
class TestHelperFunctions:
    """Test our helper functions to ensure they work correctly."""
    
    def test_create_linked_list_empty(self):
        """Test creating empty linked list."""
        result = create_linked_list([])
        assert result is None
    
    def test_create_linked_list_single(self):
        """Test creating single-node linked list."""
        result = create_linked_list([42])
        assert result.val == 42
        assert result.next is None
    
    def test_linked_list_to_list_empty(self):
        """Test converting empty linked list to list."""
        result = linked_list_to_list(None)
        assert result == []
    
    def test_linked_list_equality(self):
        """Test ListNode equality method."""
        list1 = create_linked_list([1, 2, 3])
        list2 = create_linked_list([1, 2, 3])
        list3 = create_linked_list([1, 2, 4])
        
        assert list1 == list2
        assert list1 != list3
        assert list1 != None
        assert list1 != "not a list"


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v", "--tb=short"])
