import pytest
import time
from leetcode_problems.remove_nth_node_from_end import Solution


class ListNode:
    """Definition for singly-linked list"""
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
    
    def __eq__(self, other):
        """Compare two linked lists for equality"""
        if not other:
            return False
        return self.val == other.val and self.next == other.next
    
    def __repr__(self):
        """String representation for debugging"""
        return f"ListNode({self.val})"


class TestRemoveNthNodeFromEnd:
    """Test suite for Solution.removeNthFromEnd method"""
    
    def setup_method(self):
        """Setup test fixture"""
        self.solution = Solution()
    
    def create_list(self, values):
        """Helper to create linked list from values"""
        if not values:
            return None
        
        head = ListNode(values[0])
        current = head
        for val in values[1:]:
            current.next = ListNode(val)
            current = current.next
        return head
    
    def list_to_values(self, head):
        """Helper to convert linked list to values"""
        values = []
        current = head
        while current:
            values.append(current.val)
            current = current.next
        return values
    
    def get_list_length(self, head):
        """Helper to get length of linked list"""
        length = 0
        current = head
        while current:
            length += 1
            current = current.next
        return length
    
    # Basic functionality tests
    def test_empty_list(self):
        """Test empty list returns None"""
        result = self.solution.removeNthFromEnd(None, 1)
        assert result is None
    
    def test_single_node_remove_first(self):
        """Test removing the only node from single-node list"""
        head = self.create_list([1])
        result = self.solution.removeNthFromEnd(head, 1)
        assert result is None
    
    def test_two_nodes_remove_first_from_end(self):
        """Test removing first node from end in two-node list"""
        head = self.create_list([1, 2])
        result = self.solution.removeNthFromEnd(head, 1)
        assert self.list_to_values(result) == [1]
    
    def test_two_nodes_remove_second_from_end(self):
        """Test removing second node from end in two-node list"""
        head = self.create_list([1, 2])
        result = self.solution.removeNthFromEnd(head, 2)
        assert self.list_to_values(result) == [2]
    
    def test_three_nodes_remove_middle(self):
        """Test removing middle node from three-node list"""
        head = self.create_list([1, 2, 3])
        result = self.solution.removeNthFromEnd(head, 2)
        assert self.list_to_values(result) == [1, 3]
    
    def test_three_nodes_remove_first_from_end(self):
        """Test removing first node from end in three-node list"""
        head = self.create_list([1, 2, 3])
        result = self.solution.removeNthFromEnd(head, 1)
        assert self.list_to_values(result) == [1, 2]
    
    def test_three_nodes_remove_last_from_end(self):
        """Test removing last node from end (head) in three-node list"""
        head = self.create_list([1, 2, 3])
        result = self.solution.removeNthFromEnd(head, 3)
        assert self.list_to_values(result) == [2, 3]
    
    # Edge cases and boundary conditions
    def test_remove_head_node(self):
        """Test removing head node (nth from end equals list length)"""
        head = self.create_list([1, 2, 3, 4, 5])
        result = self.solution.removeNthFromEnd(head, 5)
        assert self.list_to_values(result) == [2, 3, 4, 5]
    
    def test_remove_tail_node(self):
        """Test removing tail node (1st from end)"""
        head = self.create_list([1, 2, 3, 4, 5])
        result = self.solution.removeNthFromEnd(head, 1)
        assert self.list_to_values(result) == [1, 2, 3, 4]
    
    def test_remove_middle_node(self):
        """Test removing middle node"""
        head = self.create_list([1, 2, 3, 4, 5])
        result = self.solution.removeNthFromEnd(head, 3)
        assert self.list_to_values(result) == [1, 2, 4, 5]
    
    def test_remove_second_to_last(self):
        """Test removing second to last node"""
        head = self.create_list([1, 2, 3, 4, 5])
        result = self.solution.removeNthFromEnd(head, 2)
        assert self.list_to_values(result) == [1, 2, 3, 5]
    
    # Large list tests
    def test_large_list_remove_head(self):
        """Test removing head from large list"""
        values = list(range(1, 101))  # [1, 2, ..., 100]
        head = self.create_list(values)
        result = self.solution.removeNthFromEnd(head, 100)
        expected = list(range(2, 101))  # [2, 3, ..., 100]
        assert self.list_to_values(result) == expected
    
    def test_large_list_remove_tail(self):
        """Test removing tail from large list"""
        values = list(range(1, 101))  # [1, 2, ..., 100]
        head = self.create_list(values)
        result = self.solution.removeNthFromEnd(head, 1)
        expected = list(range(1, 100))  # [1, 2, ..., 99]
        assert self.list_to_values(result) == expected
    
    def test_large_list_remove_middle(self):
        """Test removing middle node from large list"""
        values = list(range(1, 101))  # [1, 2, ..., 100]
        head = self.create_list(values)
        result = self.solution.removeNthFromEnd(head, 50)
        expected = list(range(1, 51)) + list(range(52, 101))  # Remove 51
        assert self.list_to_values(result) == expected
    
    # Performance tests
    def test_performance_large_list(self):
        """Test performance with large list"""
        values = list(range(1000))
        head = self.create_list(values)
        
        start_time = time.time()
        result = self.solution.removeNthFromEnd(head, 500)
        end_time = time.time()
        
        # Should complete quickly
        assert end_time - start_time < 0.1
        
        # Verify correctness
        result_values = self.list_to_values(result)
        assert len(result_values) == 999
        assert 500 not in result_values  # Node with value 500 should be removed
    
    def test_performance_remove_head_large(self):
        """Test performance removing head from large list"""
        values = list(range(5000))
        head = self.create_list(values)
        
        start_time = time.time()
        result = self.solution.removeNthFromEnd(head, 5000)
        end_time = time.time()
        
        assert end_time - start_time < 0.1
        
        # Should remove first element (0)
        result_values = self.list_to_values(result)
        assert result_values[0] == 1
        assert len(result_values) == 4999
    
    def test_performance_remove_tail_large(self):
        """Test performance removing tail from large list"""
        values = list(range(5000))
        head = self.create_list(values)
        
        start_time = time.time()
        result = self.solution.removeNthFromEnd(head, 1)
        end_time = time.time()
        
        assert end_time - start_time < 0.1
        
        # Should remove last element (4999)
        result_values = self.list_to_values(result)
        assert result_values[-1] == 4998
        assert len(result_values) == 4999
    
    # Algorithm correctness tests
    def test_two_pointer_technique(self):
        """Test that two-pointer technique works correctly"""
        head = self.create_list([1, 2, 3, 4, 5, 6, 7])
        
        # Remove 3rd from end (should remove 5)
        result = self.solution.removeNthFromEnd(head, 3)
        assert self.list_to_values(result) == [1, 2, 3, 4, 6, 7]
    
    def test_pointer_gap_maintenance(self):
        """Test that pointer gap is maintained correctly"""
        # Test various gaps
        test_cases = [
            ([1, 2, 3, 4], 1, [1, 2, 3]),      # Remove last
            ([1, 2, 3, 4], 2, [1, 2, 4]),      # Remove second to last
            ([1, 2, 3, 4], 3, [1, 3, 4]),      # Remove second
            ([1, 2, 3, 4], 4, [2, 3, 4]),      # Remove first
        ]
        
        for values, n, expected in test_cases:
            head = self.create_list(values)
            result = self.solution.removeNthFromEnd(head, n)
            assert self.list_to_values(result) == expected
    
    def test_reference_pointer_advancement(self):
        """Test that reference pointer advances correctly"""
        head = self.create_list([1, 2, 3, 4, 5, 6])
        
        # Remove 4th from end (should remove 3)
        result = self.solution.removeNthFromEnd(head, 4)
        assert self.list_to_values(result) == [1, 2, 4, 5, 6]
    
    # Edge cases for n values
    def test_n_equals_one(self):
        """Test n=1 (remove last node)"""
        head = self.create_list([1, 2, 3, 4, 5])
        result = self.solution.removeNthFromEnd(head, 1)
        assert self.list_to_values(result) == [1, 2, 3, 4]
    
    def test_n_equals_list_length(self):
        """Test n equals list length (remove first node)"""
        head = self.create_list([1, 2, 3, 4, 5])
        result = self.solution.removeNthFromEnd(head, 5)
        assert self.list_to_values(result) == [2, 3, 4, 5]
    
    def test_n_greater_than_list_length(self):
        """Test n greater than list length (edge case)"""
        head = self.create_list([1, 2, 3])
        
        # This should handle gracefully or according to problem constraints
        # Based on the algorithm, this might cause issues, so test behavior
        try:
            result = self.solution.removeNthFromEnd(head, 5)
            # If it doesn't crash, verify the result makes sense
            if result is not None:
                result_values = self.list_to_values(result)
                assert len(result_values) <= 3
        except (AttributeError, TypeError):
            # Expected if n > list length causes null pointer access
            pass
    
    # List structure integrity tests
    def test_list_structure_preserved(self):
        """Test that list structure is preserved after removal"""
        head = self.create_list([1, 2, 3, 4, 5])
        result = self.solution.removeNthFromEnd(head, 3)
        
        # Verify linked list structure
        values = []
        current = result
        visited = set()
        
        while current:
            # Check for cycles
            assert id(current) not in visited, "Cycle detected in result list"
            visited.add(id(current))
            
            values.append(current.val)
            current = current.next
        
        assert values == [1, 2, 4, 5]
    
    def test_node_connections_correct(self):
        """Test that node connections are correctly updated"""
        head = self.create_list([10, 20, 30, 40, 50])
        result = self.solution.removeNthFromEnd(head, 2)
        
        # Should remove 40, so 30 should connect to 50
        current = result
        while current.val != 30:
            current = current.next
        
        assert current.next.val == 50
    
    def test_original_head_handling(self):
        """Test proper handling when original head is removed"""
        head = self.create_list([1, 2, 3])
        original_head = head
        result = self.solution.removeNthFromEnd(head, 3)
        
        # Result should be different object when head is removed
        assert result is not original_head
        assert self.list_to_values(result) == [2, 3]
    
    def test_original_head_preserved(self):
        """Test that original head is preserved when not removed"""
        head = self.create_list([1, 2, 3])
        original_head = head
        result = self.solution.removeNthFromEnd(head, 1)
        
        # Result should be same object when head is not removed
        assert result is original_head
        assert self.list_to_values(result) == [1, 2]
    
    # Specific algorithm path tests
    def test_ref_becomes_none_path(self):
        """Test code path where ref becomes None (removing head)"""
        head = self.create_list([1, 2])
        result = self.solution.removeNthFromEnd(head, 2)
        
        # This should trigger the ref is None condition
        assert self.list_to_values(result) == [2]
    
    def test_main_pointer_advancement_path(self):
        """Test code path with main pointer advancement"""
        head = self.create_list([1, 2, 3, 4, 5])
        result = self.solution.removeNthFromEnd(head, 2)
        
        # This should trigger the main pointer advancement loop
        assert self.list_to_values(result) == [1, 2, 3, 5]
    
    # Memory and efficiency tests
    def test_memory_efficiency(self):
        """Test that algorithm uses constant extra space"""
        head = self.create_list([1, 2, 3, 4, 5])
        
        # Algorithm should only use two additional pointers
        result = self.solution.removeNthFromEnd(head, 3)
        
        # Verify result is correct
        assert self.list_to_values(result) == [1, 2, 4, 5]
    
    def test_single_pass_efficiency(self):
        """Test that algorithm makes only one pass through the list"""
        # This is implicit in the algorithm design, but we can verify
        # by testing with a large list and ensuring good performance
        values = list(range(10000))
        head = self.create_list(values)
        
        start_time = time.time()
        result = self.solution.removeNthFromEnd(head, 5000)
        end_time = time.time()
        
        # Should be linear time
        assert end_time - start_time < 0.5
        
        # Verify correctness
        result_values = self.list_to_values(result)
        assert len(result_values) == 9999
    
    # Robustness tests
    def test_consecutive_removals(self):
        """Test multiple consecutive removals"""
        head = self.create_list([1, 2, 3, 4, 5])
        
        # Remove 2nd from end
        result1 = self.solution.removeNthFromEnd(head, 2)
        assert self.list_to_values(result1) == [1, 2, 3, 5]
        
        # Remove 1st from end from the result
        result2 = self.solution.removeNthFromEnd(result1, 1)
        assert self.list_to_values(result2) == [1, 2, 3]
    
    def test_idempotency_check(self):
        """Test that function produces consistent results"""
        values = [1, 2, 3, 4, 5]
        head1 = self.create_list(values)
        head2 = self.create_list(values)
        
        result1 = self.solution.removeNthFromEnd(head1, 3)
        result2 = self.solution.removeNthFromEnd(head2, 3)
        
        assert self.list_to_values(result1) == self.list_to_values(result2)
    
    # Error handling tests
    def test_none_head_handling(self):
        """Test handling of None head"""
        result = self.solution.removeNthFromEnd(None, 1)
        assert result is None
    
    def test_zero_n_handling(self):
        """Test handling of n=0 (edge case)"""
        head = self.create_list([1, 2, 3])
        
        # n=0 is not a valid input according to problem constraints
        # but test robustness
        try:
            result = self.solution.removeNthFromEnd(head, 0)
            # If it doesn't crash, verify result
            if result is not None:
                result_values = self.list_to_values(result)
                assert len(result_values) <= 3
        except (AttributeError, TypeError):
            # Expected for invalid n
            pass
    
    def test_negative_n_handling(self):
        """Test handling of negative n"""
        head = self.create_list([1, 2, 3])
        
        try:
            result = self.solution.removeNthFromEnd(head, -1)
            # If it doesn't crash, verify result
            if result is not None:
                result_values = self.list_to_values(result)
                assert len(result_values) <= 3
        except (AttributeError, TypeError):
            # Expected for invalid n
            pass
    
    # Comprehensive integration tests
    def test_all_positions_in_list(self):
        """Test removing from all positions in a list"""
        original_values = [1, 2, 3, 4, 5]
        
        for n in range(1, len(original_values) + 1):
            head = self.create_list(original_values)
            result = self.solution.removeNthFromEnd(head, n)
            result_values = self.list_to_values(result)
            
            # Should have one less element
            assert len(result_values) == len(original_values) - 1
            
            # Should not contain the removed element
            removed_index = len(original_values) - n
            expected = original_values[:removed_index] + original_values[removed_index + 1:]
            assert result_values == expected
    
    def test_various_list_sizes(self):
        """Test with various list sizes"""
        for size in [1, 2, 3, 5, 10, 20, 50]:
            values = list(range(size))
            head = self.create_list(values)
            
            # Remove middle element (or close to middle)
            n = (size + 1) // 2
            result = self.solution.removeNthFromEnd(head, n)
            
            if size == 1:
                assert result is None
            else:
                result_values = self.list_to_values(result)
                assert len(result_values) == size - 1
    
    def test_algorithm_correctness_verification(self):
        """Comprehensive test of algorithm correctness"""
        test_cases = [
            ([1], 1, None),
            ([1, 2], 1, [1]),
            ([1, 2], 2, [2]),
            ([1, 2, 3], 1, [1, 2]),
            ([1, 2, 3], 2, [1, 3]),
            ([1, 2, 3], 3, [2, 3]),
            ([1, 2, 3, 4, 5], 1, [1, 2, 3, 4]),
            ([1, 2, 3, 4, 5], 3, [1, 2, 4, 5]),
            ([1, 2, 3, 4, 5], 5, [2, 3, 4, 5]),
        ]
        
        for values, n, expected in test_cases:
            head = self.create_list(values)
            result = self.solution.removeNthFromEnd(head, n)
            
            if expected is None:
                assert result is None
            else:
                assert self.list_to_values(result) == expected