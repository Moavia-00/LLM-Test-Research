import pytest
import copy
from typing import List, Optional

# Import the solution and ListNode class
from leetcode_problems.reverse_nodes_in_k_group import Solution, ListNode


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


def count_nodes(head: Optional[ListNode]) -> int:
    """Helper function to count nodes in a linked list."""
    count = 0
    current = head
    while current:
        count += 1
        current = current.next
    return count


def verify_list_integrity(head: Optional[ListNode]) -> bool:
    """Helper function to verify linked list has no cycles."""
    if not head:
        return True
    
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
        if slow == fast:
            return False  # Cycle detected
    return True


def copy_linked_list(head: Optional[ListNode]) -> Optional[ListNode]:
    """Helper function to create a deep copy of a linked list."""
    if not head:
        return None
    
    new_head = ListNode(head.val)
    current_old = head.next
    current_new = new_head
    
    while current_old:
        current_new.next = ListNode(current_old.val)
        current_new = current_new.next
        current_old = current_old.next
    
    return new_head


class TestReverseKGroup:
    """Comprehensive test suite for reverseKGroup method."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    # Test Case 1: Basic functionality tests
    def test_empty_list(self):
        """Test reversing empty list with any k value."""
        result = self.solution.reverseKGroup(None, 2)
        assert result is None
    
    def test_single_node_k1(self):
        """Test single node with k=1."""
        head = ListNode(5)
        result = self.solution.reverseKGroup(head, 1)
        assert result.val == 5
        assert result.next is None
    
    def test_single_node_k_greater_than_length(self):
        """Test single node with k > list length."""
        head = ListNode(5)
        result = self.solution.reverseKGroup(head, 3)
        assert result.val == 5
        assert result.next is None
    
    def test_two_nodes_k1(self):
        """Test two nodes with k=1 (no change expected)."""
        head = create_linked_list([1, 2])
        result = self.solution.reverseKGroup(head, 1)
        expected = [1, 2]
        assert linked_list_to_list(result) == expected
    
    def test_two_nodes_k2(self):
        """Test two nodes with k=2."""
        head = create_linked_list([1, 2])
        result = self.solution.reverseKGroup(head, 2)
        expected = [2, 1]
        assert linked_list_to_list(result) == expected
    
    def test_two_nodes_k_greater_than_length(self):
        """Test two nodes with k > list length."""
        head = create_linked_list([1, 2])
        result = self.solution.reverseKGroup(head, 5)
        expected = [1, 2]  # Should remain unchanged
        assert linked_list_to_list(result) == expected
    
    # Test Case 2: Example cases from problem description
    def test_example_case_1(self):
        """Test example: [1,2,3,4,5] with k=2 -> [2,1,4,3,5]."""
        head = create_linked_list([1, 2, 3, 4, 5])
        result = self.solution.reverseKGroup(head, 2)
        expected = [2, 1, 4, 3, 5]
        assert linked_list_to_list(result) == expected
    
    def test_example_case_2(self):
        """Test example: [1,2,3,4,5] with k=3 -> [3,2,1,4,5]."""
        head = create_linked_list([1, 2, 3, 4, 5])
        result = self.solution.reverseKGroup(head, 3)
        expected = [3, 2, 1, 4, 5]
        assert linked_list_to_list(result) == expected
    
    def test_example_case_3(self):
        """Test example: [1,2,3,4,5] with k=1 -> [1,2,3,4,5]."""
        head = create_linked_list([1, 2, 3, 4, 5])
        result = self.solution.reverseKGroup(head, 1)
        expected = [1, 2, 3, 4, 5]
        assert linked_list_to_list(result) == expected
    
    def test_example_case_4(self):
        """Test example: [1,2,3,4,5] with k=5 -> [5,4,3,2,1]."""
        head = create_linked_list([1, 2, 3, 4, 5])
        result = self.solution.reverseKGroup(head, 5)
        expected = [5, 4, 3, 2, 1]
        assert linked_list_to_list(result) == expected
    
    # Test Case 3: Edge cases with k values
    def test_k_equals_list_length(self):
        """Test when k equals the exact list length."""
        test_cases = [
            ([1], 1, [1]),
            ([1, 2], 2, [2, 1]),
            ([1, 2, 3], 3, [3, 2, 1]),
            ([1, 2, 3, 4], 4, [4, 3, 2, 1]),
        ]
        
        for input_list, k, expected in test_cases:
            head = create_linked_list(input_list)
            result = self.solution.reverseKGroup(head, k)
            assert linked_list_to_list(result) == expected, \
                f"Failed for input {input_list}, k={k}"
    
    def test_k_greater_than_list_length(self):
        """Test when k is greater than list length."""
        test_cases = [
            ([1], 2, [1]),
            ([1, 2], 3, [1, 2]),
            ([1, 2, 3], 5, [1, 2, 3]),
            ([1, 2, 3, 4], 10, [1, 2, 3, 4]),
        ]
        
        for input_list, k, expected in test_cases:
            head = create_linked_list(input_list)
            result = self.solution.reverseKGroup(head, k)
            assert linked_list_to_list(result) == expected, \
                f"Failed for input {input_list}, k={k}"
    
    def test_k_equals_1(self):
        """Test when k=1 (no reversal should occur)."""
        test_cases = [
            [1],
            [1, 2],
            [1, 2, 3, 4, 5],
            [10, 9, 8, 7, 6],
            [-1, -2, -3]
        ]
        
        for input_list in test_cases:
            head = create_linked_list(input_list)
            result = self.solution.reverseKGroup(head, 1)
            assert linked_list_to_list(result) == input_list, \
                f"Failed for input {input_list}"
    
    # Test Case 4: Multiple complete groups
    def test_multiple_complete_groups_k2(self):
        """Test multiple complete groups with k=2."""
        head = create_linked_list([1, 2, 3, 4, 5, 6])
        result = self.solution.reverseKGroup(head, 2)
        expected = [2, 1, 4, 3, 6, 5]
        assert linked_list_to_list(result) == expected
    
    def test_multiple_complete_groups_k3(self):
        """Test multiple complete groups with k=3."""
        head = create_linked_list([1, 2, 3, 4, 5, 6, 7, 8, 9])
        result = self.solution.reverseKGroup(head, 3)
        expected = [3, 2, 1, 6, 5, 4, 9, 8, 7]
        assert linked_list_to_list(result) == expected
    
    def test_multiple_groups_with_remainder(self):
        """Test multiple groups with remaining incomplete group."""
        head = create_linked_list([1, 2, 3, 4, 5, 6, 7, 8])
        result = self.solution.reverseKGroup(head, 3)
        expected = [3, 2, 1, 6, 5, 4, 7, 8]  # Last group [7,8] remains unchanged
        assert linked_list_to_list(result) == expected
    
    # Test Case 5: Lists with special values
    def test_duplicate_values(self):
        """Test reversing list with duplicate values."""
        head = create_linked_list([1, 1, 2, 2, 3, 3])
        result = self.solution.reverseKGroup(head, 2)
        expected = [1, 1, 2, 2, 3, 3]
        assert linked_list_to_list(result) == expected
    
    def test_all_same_values(self):
        """Test reversing list where all values are the same."""
        head = create_linked_list([5, 5, 5, 5, 5])
        result = self.solution.reverseKGroup(head, 3)
        expected = [5, 5, 5, 5, 5]  # Should look the same
        assert linked_list_to_list(result) == expected
    
    def test_negative_values(self):
        """Test reversing list with negative values."""
        head = create_linked_list([-1, -2, 3, -4, 5, -6])
        result = self.solution.reverseKGroup(head, 2)
        expected = [-2, -1, -4, 3, -6, 5]
        assert linked_list_to_list(result) == expected
    
    def test_zero_values(self):
        """Test reversing list containing zero values."""
        head = create_linked_list([0, 1, 0, 2, 0])
        result = self.solution.reverseKGroup(head, 2)
        expected = [1, 0, 2, 0, 0]
        assert linked_list_to_list(result) == expected
    
    # Test Case 6: Large values and boundary conditions
    def test_large_positive_values(self):
        """Test with large positive values."""
        head = create_linked_list([1000, 2000, 3000, 4000])
        result = self.solution.reverseKGroup(head, 2)
        expected = [2000, 1000, 4000, 3000]
        assert linked_list_to_list(result) == expected
    
    def test_large_negative_values(self):
        """Test with large negative values."""
        head = create_linked_list([-1000, -2000, -3000, -4000])
        result = self.solution.reverseKGroup(head, 2)
        expected = [-2000, -1000, -4000, -3000]
        assert linked_list_to_list(result) == expected
    
    def test_mixed_large_values(self):
        """Test with mixed large positive and negative values."""
        head = create_linked_list([-10000, 10000, -5000, 5000])
        result = self.solution.reverseKGroup(head, 2)
        expected = [10000, -10000, 5000, -5000]
        assert linked_list_to_list(result) == expected
    
    # Test Case 7: Different group sizes
    def test_various_k_values_same_list(self):
        """Test the same list with different k values."""
        original_values = [1, 2, 3, 4, 5, 6, 7, 8]
        test_cases = [
            (1, [1, 2, 3, 4, 5, 6, 7, 8]),
            (2, [2, 1, 4, 3, 6, 5, 8, 7]),
            (3, [3, 2, 1, 6, 5, 4, 7, 8]),
            (4, [4, 3, 2, 1, 8, 7, 6, 5]),
            (5, [5, 4, 3, 2, 1, 6, 7, 8]),
            (8, [8, 7, 6, 5, 4, 3, 2, 1]),
            (10, [1, 2, 3, 4, 5, 6, 7, 8]),  # k > length
        ]
        
        for k, expected in test_cases:
            head = create_linked_list(original_values)
            result = self.solution.reverseKGroup(head, k)
            assert linked_list_to_list(result) == expected, \
                f"Failed for k={k}"
    
    # Test Case 8: Even and odd length lists
    def test_even_length_lists(self):
        """Test various even-length lists."""
        test_cases = [
            ([1, 2], 2, [2, 1]),
            ([1, 2, 3, 4], 2, [2, 1, 4, 3]),
            ([1, 2, 3, 4, 5, 6], 3, [3, 2, 1, 6, 5, 4]),
        ]
        
        for input_list, k, expected in test_cases:
            head = create_linked_list(input_list)
            result = self.solution.reverseKGroup(head, k)
            assert linked_list_to_list(result) == expected
    
    def test_odd_length_lists(self):
        """Test various odd-length lists."""
        test_cases = [
            ([1], 1, [1]),
            ([1, 2, 3], 2, [2, 1, 3]),
            ([1, 2, 3, 4, 5], 2, [2, 1, 4, 3, 5]),
            ([1, 2, 3, 4, 5, 6, 7], 3, [3, 2, 1, 6, 5, 4, 7]),
        ]
        
        for input_list, k, expected in test_cases:
            head = create_linked_list(input_list)
            result = self.solution.reverseKGroup(head, k)
            assert linked_list_to_list(result) == expected
    
    # Test Case 9: Structure integrity tests
    def test_node_reuse_and_integrity(self):
        """Test that original nodes are reused and list structure is maintained."""
        head = create_linked_list([1, 2, 3, 4])
        original_node_count = count_nodes(head)
        
        result = self.solution.reverseKGroup(head, 2)
        
        # Check list integrity
        assert verify_list_integrity(result)
        
        # Check node count remains the same
        assert count_nodes(result) == original_node_count
        
        # Check result correctness
        assert linked_list_to_list(result) == [2, 1, 4, 3]
    
    def test_no_memory_leaks(self):
        """Test that no nodes are lost or duplicated."""
        for list_size in [2, 4, 6, 8, 10]:
            for k in range(1, list_size + 2):
                original_values = list(range(1, list_size + 1))
                head = create_linked_list(original_values)
                original_count = count_nodes(head)
                
                result = self.solution.reverseKGroup(head, k)
                result_count = count_nodes(result)
                
                assert result_count == original_count, \
                    f"Node count mismatch for size {list_size}, k={k}"
                assert verify_list_integrity(result), \
                    f"List integrity failed for size {list_size}, k={k}"
    
    # Test Case 10: Performance and stress tests
    def test_large_list_performance(self):
        """Test performance with a larger list."""
        import time
        
        # Create a list of 1000 elements
        large_values = list(range(1, 1001))
        head = create_linked_list(large_values)
        
        start_time = time.time()
        result = self.solution.reverseKGroup(head, 3)
        end_time = time.time()
        
        # Should complete quickly
        assert end_time - start_time < 2.0  # Should take less than 2 seconds
        
        # Verify correctness for first few groups
        result_list = linked_list_to_list(result)
        assert result_list[:6] == [3, 2, 1, 6, 5, 4]
        assert len(result_list) == 1000
    
    def test_stress_various_k_values(self):
        """Stress test with various k values on moderate-sized list."""
        base_values = list(range(1, 21))  # 20 elements
        
        for k in range(1, 25):  # Test k from 1 to 24
            head = create_linked_list(base_values)
            result = self.solution.reverseKGroup(head, k)
            
            # Basic integrity checks
            assert verify_list_integrity(result)
            assert count_nodes(result) == len(base_values)
            
            result_list = linked_list_to_list(result)
            assert len(result_list) == len(base_values)
    
    # Test Case 11: Algorithmic correctness validation
    def test_value_swapping_correctness(self):
        """Test that the value swapping logic works correctly."""
        # Test with distinct values to ensure proper swapping
        head = create_linked_list([10, 20, 30, 40])
        result = self.solution.reverseKGroup(head, 2)
        expected = [20, 10, 40, 30]
        assert linked_list_to_list(result) == expected
        
        # Test with k=3
        head = create_linked_list([1, 2, 3, 4, 5, 6])
        result = self.solution.reverseKGroup(head, 3)
        expected = [3, 2, 1, 6, 5, 4]
        assert linked_list_to_list(result) == expected
    
    def test_incomplete_group_handling(self):
        """Test that incomplete groups at the end are handled correctly."""
        test_cases = [
            ([1, 2, 3], 2, [2, 1, 3]),      # 1 element remaining
            ([1, 2, 3, 4, 5], 3, [3, 2, 1, 4, 5]),  # 2 elements remaining
            ([1, 2, 3, 4], 3, [3, 2, 1, 4]),        # 1 element remaining
            ([1, 2, 3, 4, 5, 6, 7], 4, [4, 3, 2, 1, 5, 6, 7]),  # 3 elements remaining
        ]
        
        for input_list, k, expected in test_cases:
            head = create_linked_list(input_list)
            result = self.solution.reverseKGroup(head, k)
            assert linked_list_to_list(result) == expected, \
                f"Failed for input {input_list}, k={k}"
    
    # Test Case 12: Special patterns and edge cases
    def test_palindromic_sequences(self):
        """Test with palindromic sequences."""
        head = create_linked_list([1, 2, 1, 2, 1])
        result = self.solution.reverseKGroup(head, 2)
        expected = [2, 1, 2, 1, 1]
        assert linked_list_to_list(result) == expected
    
    def test_ascending_descending_pattern(self):
        """Test with ascending then descending pattern."""
        head = create_linked_list([1, 2, 3, 3, 2, 1])
        result = self.solution.reverseKGroup(head, 3)
        expected = [3, 2, 1, 1, 2, 3]
        assert linked_list_to_list(result) == expected
    
    def test_alternating_values(self):
        """Test with alternating high/low values."""
        head = create_linked_list([100, 1, 100, 1, 100, 1])
        result = self.solution.reverseKGroup(head, 2)
        expected = [1, 100, 1, 100, 1, 100]
        assert linked_list_to_list(result) == expected
    
    # Test Case 13: Boundary and constraint validation
    def test_k_boundary_values(self):
        """Test k at its boundary values."""
        values = [1, 2, 3, 4, 5]
        
        # k = 1 (minimum meaningful value)
        head = create_linked_list(values)
        result = self.solution.reverseKGroup(head, 1)
        assert linked_list_to_list(result) == values
        
        # k = length (maximum meaningful value)
        head = create_linked_list(values)
        result = self.solution.reverseKGroup(head, 5)
        assert linked_list_to_list(result) == [5, 4, 3, 2, 1]
    
    def test_implementation_specific_edge_cases(self):
        """Test edge cases specific to this implementation."""
        # Test when k//2 == 0 (k=1)
        head = create_linked_list([1, 2, 3])
        result = self.solution.reverseKGroup(head, 1)
        assert linked_list_to_list(result) == [1, 2, 3]
        
        # Test when k is even vs odd
        head = create_linked_list([1, 2, 3, 4])
        result_even = self.solution.reverseKGroup(head, 2)
        assert linked_list_to_list(result_even) == [2, 1, 4, 3]
        
        head = create_linked_list([1, 2, 3])
        result_odd = self.solution.reverseKGroup(head, 3)
        assert linked_list_to_list(result_odd) == [3, 2, 1]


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
    
    def test_create_linked_list_multiple(self):
        """Test creating multi-node linked list."""
        result = create_linked_list([1, 2, 3])
        assert result.val == 1
        assert result.next.val == 2
        assert result.next.next.val == 3
        assert result.next.next.next is None
    
    def test_linked_list_to_list_empty(self):
        """Test converting empty linked list to list."""
        result = linked_list_to_list(None)
        assert result == []
    
    def test_linked_list_to_list_multiple(self):
        """Test converting multi-node linked list to list."""
        head = create_linked_list([1, 2, 3])
        result = linked_list_to_list(head)
        assert result == [1, 2, 3]
    
    def test_count_nodes_empty(self):
        """Test counting nodes in empty list."""
        assert count_nodes(None) == 0
    
    def test_count_nodes_multiple(self):
        """Test counting nodes in multi-node list."""
        head = create_linked_list([1, 2, 3, 4, 5])
        assert count_nodes(head) == 5
    
    def test_verify_list_integrity_normal(self):
        """Test integrity check on normal list."""
        head = create_linked_list([1, 2, 3])
        assert verify_list_integrity(head) is True
    
    def test_verify_list_integrity_empty(self):
        """Test integrity check on empty list."""
        assert verify_list_integrity(None) is True
    
    def test_copy_linked_list(self):
        """Test copying a linked list."""
        original = create_linked_list([1, 2, 3])
        copy = copy_linked_list(original)
        
        assert linked_list_to_list(copy) == [1, 2, 3]
        
        # Verify it's actually a different object
        assert copy is not original
        assert copy.next is not original.next


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v", "--tb=short"])
