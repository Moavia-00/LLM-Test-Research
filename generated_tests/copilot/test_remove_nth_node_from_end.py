import pytest
import time
from typing import Optional, List
from leetcode_problems.remove_nth_node_from_end import Solution


class ListNode:
    """Definition for singly-linked list."""
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class TestRemoveNthNodeFromEnd:
    """Comprehensive test suite for Remove Nth Node From End of List"""
    
    def setup_method(self):
        """Setup method to initialize Solution instance for each test"""
        self.solution = Solution()
    
    def _create_linked_list(self, values: List[int]) -> Optional[ListNode]:
        """Helper method to create linked list from list of values"""
        if not values:
            return None
        
        head = ListNode(values[0])
        current = head
        for val in values[1:]:
            current.next = ListNode(val)
            current = current.next
        return head
    
    def _linked_list_to_list(self, head: Optional[ListNode]) -> List[int]:
        """Helper method to convert linked list to list of values"""
        result = []
        current = head
        while current:
            result.append(current.val)
            current = current.next
        return result
    
    def _get_list_length(self, head: Optional[ListNode]) -> int:
        """Helper method to get length of linked list"""
        length = 0
        current = head
        while current:
            length += 1
            current = current.next
        return length
    
    def _verify_list_integrity(self, head: Optional[ListNode]) -> bool:
        """Helper method to verify linked list integrity (no cycles)"""
        if not head:
            return True
        
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow == fast:
                return False  # Cycle detected
        return True
    
    # ==================== BASIC FUNCTIONALITY TESTS ====================
    
    def test_empty_list(self):
        """Test removeNthFromEnd with empty list"""
        result = self.solution.removeNthFromEnd(None, 1)
        assert result is None, "Empty list should return None"
    
    def test_single_node_remove_first(self):
        """Test removeNthFromEnd with single node, removing the 1st from end"""
        head = self._create_linked_list([1])
        result = self.solution.removeNthFromEnd(head, 1)
        assert result is None, "Removing only node should return None"
    
    def test_two_nodes_remove_first(self):
        """Test removeNthFromEnd with two nodes, removing 1st from end"""
        head = self._create_linked_list([1, 2])
        result = self.solution.removeNthFromEnd(head, 1)
        result_list = self._linked_list_to_list(result)
        assert result_list == [1], "Should remove last node, leaving [1]"
        assert self._verify_list_integrity(result), "List should have no cycles"
    
    def test_two_nodes_remove_second(self):
        """Test removeNthFromEnd with two nodes, removing 2nd from end"""
        head = self._create_linked_list([1, 2])
        result = self.solution.removeNthFromEnd(head, 2)
        result_list = self._linked_list_to_list(result)
        assert result_list == [2], "Should remove first node, leaving [2]"
        assert self._verify_list_integrity(result), "List should have no cycles"
    
    def test_multiple_nodes_remove_last(self):
        """Test removeNthFromEnd removing last node from multiple nodes"""
        head = self._create_linked_list([1, 2, 3, 4, 5])
        result = self.solution.removeNthFromEnd(head, 1)
        result_list = self._linked_list_to_list(result)
        assert result_list == [1, 2, 3, 4], "Should remove last node"
        assert self._verify_list_integrity(result), "List should have no cycles"
    
    def test_multiple_nodes_remove_first(self):
        """Test removeNthFromEnd removing first node from multiple nodes"""
        head = self._create_linked_list([1, 2, 3, 4, 5])
        result = self.solution.removeNthFromEnd(head, 5)
        result_list = self._linked_list_to_list(result)
        assert result_list == [2, 3, 4, 5], "Should remove first node"
        assert self._verify_list_integrity(result), "List should have no cycles"
    
    def test_multiple_nodes_remove_middle(self):
        """Test removeNthFromEnd removing middle node from multiple nodes"""
        head = self._create_linked_list([1, 2, 3, 4, 5])
        result = self.solution.removeNthFromEnd(head, 3)
        result_list = self._linked_list_to_list(result)
        assert result_list == [1, 2, 4, 5], "Should remove 3rd from end (value 3)"
        assert self._verify_list_integrity(result), "List should have no cycles"
    
    # ==================== EDGE CASES AND BOUNDARY CONDITIONS ====================
    
    def test_remove_head_with_various_lengths(self):
        """Test removeNthFromEnd removing head node with various list lengths"""
        test_cases = [
            ([1], 1, None),
            ([1, 2], 2, [2]),
            ([1, 2, 3], 3, [2, 3]),
            ([1, 2, 3, 4], 4, [2, 3, 4]),
            ([1, 2, 3, 4, 5], 5, [2, 3, 4, 5]),
        ]
        
        for input_list, n, expected in test_cases:
            head = self._create_linked_list(input_list)
            result = self.solution.removeNthFromEnd(head, n)
            if expected is None:
                assert result is None, f"Expected None for input {input_list}, n={n}"
            else:
                result_list = self._linked_list_to_list(result)
                assert result_list == expected, f"Expected {expected} for input {input_list}, n={n}, got {result_list}"
                assert self._verify_list_integrity(result), "List should have no cycles"
    
    def test_remove_tail_with_various_lengths(self):
        """Test removeNthFromEnd removing tail node with various list lengths"""
        test_cases = [
            ([1], 1, None),
            ([1, 2], 1, [1]),
            ([1, 2, 3], 1, [1, 2]),
            ([1, 2, 3, 4], 1, [1, 2, 3]),
            ([1, 2, 3, 4, 5], 1, [1, 2, 3, 4]),
        ]
        
        for input_list, n, expected in test_cases:
            head = self._create_linked_list(input_list)
            result = self.solution.removeNthFromEnd(head, n)
            if expected is None:
                assert result is None, f"Expected None for input {input_list}, n={n}"
            else:
                result_list = self._linked_list_to_list(result)
                assert result_list == expected, f"Expected {expected} for input {input_list}, n={n}, got {result_list}"
                assert self._verify_list_integrity(result), "List should have no cycles"
    
    def test_remove_middle_positions(self):
        """Test removeNthFromEnd removing middle positions"""
        # Test with odd length list
        head = self._create_linked_list([1, 2, 3, 4, 5])
        
        # Remove 2nd from end
        result = self.solution.removeNthFromEnd(head, 2)
        result_list = self._linked_list_to_list(result)
        assert result_list == [1, 2, 3, 5], "Should remove 2nd from end (value 4)"
        
        # Test with even length list
        head = self._create_linked_list([1, 2, 3, 4, 5, 6])
        
        # Remove 3rd from end
        result = self.solution.removeNthFromEnd(head, 3)
        result_list = self._linked_list_to_list(result)
        assert result_list == [1, 2, 3, 5, 6], "Should remove 3rd from end (value 4)"
        assert self._verify_list_integrity(result), "List should have no cycles"
    
    def test_large_n_values_edge_cases(self):
        """Test removeNthFromEnd with n equal to list length"""
        test_cases = [
            ([1, 2, 3, 4, 5], 5),  # Remove head
            ([1, 2, 3, 4, 5, 6, 7], 7),  # Remove head
            ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 10),  # Remove head
        ]
        
        for input_list, n in test_cases:
            head = self._create_linked_list(input_list)
            original_length = len(input_list)
            result = self.solution.removeNthFromEnd(head, n)
            
            # Should remove head, so result starts with second element
            result_list = self._linked_list_to_list(result)
            expected = input_list[1:]
            assert result_list == expected, f"Expected {expected} for input {input_list}, n={n}, got {result_list}"
            assert len(result_list) == original_length - 1, "Should remove exactly one node"
            assert self._verify_list_integrity(result), "List should have no cycles"
    
    def test_consecutive_removals(self):
        """Test multiple consecutive removals to verify list integrity"""
        # Start with a longer list and remove nodes one by one
        original_list = [1, 2, 3, 4, 5, 6, 7]
        head = self._create_linked_list(original_list)
        
        # Remove last node (n=1)
        head = self.solution.removeNthFromEnd(head, 1)
        result_list = self._linked_list_to_list(head)
        assert result_list == [1, 2, 3, 4, 5, 6], "First removal should work"
        assert self._verify_list_integrity(head), "List should have no cycles"
        
        # Remove new last node (n=1)
        head = self.solution.removeNthFromEnd(head, 1)
        result_list = self._linked_list_to_list(head)
        assert result_list == [1, 2, 3, 4, 5], "Second removal should work"
        assert self._verify_list_integrity(head), "List should have no cycles"
        
        # Remove middle node (n=3)
        head = self.solution.removeNthFromEnd(head, 3)
        result_list = self._linked_list_to_list(head)
        assert result_list == [1, 2, 4, 5], "Third removal should work"
        assert self._verify_list_integrity(head), "List should have no cycles"
    
    # ==================== ALGORITHM CORRECTNESS TESTS ====================
    
    def test_two_pointer_algorithm_correctness(self):
        """Test that two-pointer algorithm correctly identifies target node"""
        # Test with known positions to verify algorithm correctness
        test_cases = [
            # (input_list, n, expected_removed_value, expected_result)
            ([10, 20, 30, 40, 50], 1, 50, [10, 20, 30, 40]),
            ([10, 20, 30, 40, 50], 2, 40, [10, 20, 30, 50]),
            ([10, 20, 30, 40, 50], 3, 30, [10, 20, 40, 50]),
            ([10, 20, 30, 40, 50], 4, 20, [10, 30, 40, 50]),
            ([10, 20, 30, 40, 50], 5, 10, [20, 30, 40, 50]),
        ]
        
        for input_list, n, expected_removed, expected_result in test_cases:
            head = self._create_linked_list(input_list)
            result = self.solution.removeNthFromEnd(head, n)
            result_list = self._linked_list_to_list(result)
            
            assert result_list == expected_result, f"Expected {expected_result} for input {input_list}, n={n}, got {result_list}"
            assert expected_removed not in result_list, f"Removed value {expected_removed} should not be in result"
            assert len(result_list) == len(input_list) - 1, "Should remove exactly one node"
            assert self._verify_list_integrity(result), "List should have no cycles"
    
    def test_pointer_gap_validation(self):
        """Test that the gap between pointers is maintained correctly"""
        # This test validates the two-pointer algorithm maintains correct gap
        test_cases = [
            ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 3),  # Gap of 3
            ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5),  # Gap of 5
            ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 1),  # Gap of 1
            ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 10), # Gap of 10 (remove head)
        ]
        
        for input_list, n in test_cases:
            head = self._create_linked_list(input_list)
            original_length = len(input_list)
            result = self.solution.removeNthFromEnd(head, n)
            result_list = self._linked_list_to_list(result)
            
            # Verify correct node was removed
            expected_removed_index = original_length - n  # 0-based index
            expected_result = input_list[:expected_removed_index] + input_list[expected_removed_index + 1:]
            
            assert result_list == expected_result, f"Algorithm failed for n={n}, expected {expected_result}, got {result_list}"
            assert self._verify_list_integrity(result), "List should have no cycles"
    
    def test_reference_pointer_traversal(self):
        """Test that reference pointer traversal works correctly"""
        # Test edge case where ref pointer reaches end exactly
        head = self._create_linked_list([1, 2, 3, 4, 5])
        
        # When n=5, ref should become None after n steps, indicating head removal
        result = self.solution.removeNthFromEnd(head, 5)
        result_list = self._linked_list_to_list(result)
        assert result_list == [2, 3, 4, 5], "Should remove head when ref becomes None"
        assert self._verify_list_integrity(result), "List should have no cycles"
    
    # ==================== PERFORMANCE AND STRESS TESTS ====================
    
    def test_performance_with_large_list(self):
        """Test removeNthFromEnd performance with large list"""
        # Create a moderately large list
        large_list = list(range(1, 1001))  # 1000 elements
        head = self._create_linked_list(large_list)
        
        start_time = time.time()
        
        # Remove middle element
        result = self.solution.removeNthFromEnd(head, 500)
        
        end_time = time.time()
        
        # Verify correctness
        result_list = self._linked_list_to_list(result)
        expected = large_list[:500] + large_list[501:]  # Remove element at index 500
        assert result_list == expected, "Large list removal should be correct"
        assert len(result_list) == 999, "Should have 999 elements after removal"
        
        # Verify performance (should be O(n))
        assert (end_time - start_time) < 0.1, "Should complete within reasonable time for large list"
        assert self._verify_list_integrity(result), "Large list should have no cycles"
    
    def test_performance_remove_head_large_list(self):
        """Test removeNthFromEnd performance when removing head from large list"""
        large_list = list(range(1, 501))  # 500 elements
        head = self._create_linked_list(large_list)
        
        start_time = time.time()
        
        # Remove head (n = length)
        result = self.solution.removeNthFromEnd(head, 500)
        
        end_time = time.time()
        
        # Verify correctness
        result_list = self._linked_list_to_list(result)
        expected = large_list[1:]  # Remove first element
        assert result_list == expected, "Head removal from large list should be correct"
        
        # Verify performance
        assert (end_time - start_time) < 0.05, "Head removal should be fast even for large list"
        assert self._verify_list_integrity(result), "Large list should have no cycles"
    
    def test_performance_remove_tail_large_list(self):
        """Test removeNthFromEnd performance when removing tail from large list"""
        large_list = list(range(1, 501))  # 500 elements
        head = self._create_linked_list(large_list)
        
        start_time = time.time()
        
        # Remove tail (n = 1)
        result = self.solution.removeNthFromEnd(head, 1)
        
        end_time = time.time()
        
        # Verify correctness
        result_list = self._linked_list_to_list(result)
        expected = large_list[:-1]  # Remove last element
        assert result_list == expected, "Tail removal from large list should be correct"
        
        # Verify performance
        assert (end_time - start_time) < 0.05, "Tail removal should complete in reasonable time"
        assert self._verify_list_integrity(result), "Large list should have no cycles"
    
    # ==================== MEMORY AND OBJECT INTEGRITY TESTS ====================
    
    def test_memory_no_leaks(self):
        """Test that removed nodes are properly unlinked"""
        head = self._create_linked_list([1, 2, 3, 4, 5])
        
        # Get reference to node that will be removed
        current = head
        for _ in range(2):  # Get 3rd node (will be removed when n=3)
            current = current.next
        node_to_be_removed = current
        
        # Remove the node
        result = self.solution.removeNthFromEnd(head, 3)
        
        # Verify the removed node is not reachable from result
        result_values = self._linked_list_to_list(result)
        assert node_to_be_removed.val not in result_values, "Removed node value should not be in result"
        
        # Verify list integrity
        assert self._verify_list_integrity(result), "Result list should have no cycles"
    
    def test_original_nodes_preserved(self):
        """Test that non-removed nodes maintain their references"""
        head = self._create_linked_list([1, 2, 3, 4, 5])
        
        # Get references to nodes that should be preserved
        first_node = head
        second_node = head.next
        
        # Remove middle node (n=3, removes value 3)
        result = self.solution.removeNthFromEnd(head, 3)
        
        # Verify preserved nodes are still in the list
        assert result is first_node, "Head reference should be preserved"
        assert result.next is second_node, "Second node reference should be preserved"
        
        # Verify correctness
        result_list = self._linked_list_to_list(result)
        assert result_list == [1, 2, 4, 5], "Result should be correct"
        assert self._verify_list_integrity(result), "Result should have no cycles"
    
    def test_head_removal_returns_new_head(self):
        """Test that head removal returns correct new head"""
        head = self._create_linked_list([1, 2, 3, 4, 5])
        original_second = head.next
        
        # Remove head
        result = self.solution.removeNthFromEnd(head, 5)
        
        # Verify new head is the original second node
        assert result is original_second, "New head should be the original second node"
        assert result.val == 2, "New head should have value 2"
        
        # Verify result
        result_list = self._linked_list_to_list(result)
        assert result_list == [2, 3, 4, 5], "Result should start with original second node"
        assert self._verify_list_integrity(result), "Result should have no cycles"
    
    # ==================== PARAMETRIZED TESTS ====================
    
    @pytest.mark.parametrize("input_list,n,expected", [
        # Basic cases
        ([1], 1, None),
        ([1, 2], 1, [1]),
        ([1, 2], 2, [2]),
        ([1, 2, 3], 1, [1, 2]),
        ([1, 2, 3], 2, [1, 3]),
        ([1, 2, 3], 3, [2, 3]),
        
        # Longer lists
        ([1, 2, 3, 4, 5], 1, [1, 2, 3, 4]),
        ([1, 2, 3, 4, 5], 2, [1, 2, 3, 5]),
        ([1, 2, 3, 4, 5], 3, [1, 2, 4, 5]),
        ([1, 2, 3, 4, 5], 4, [1, 3, 4, 5]),
        ([1, 2, 3, 4, 5], 5, [2, 3, 4, 5]),
        
        # Various lengths
        ([10, 20, 30, 40], 2, [10, 20, 40]),
        ([10, 20, 30, 40, 50, 60], 3, [10, 20, 30, 50, 60]),
        ([1, 2, 3, 4, 5, 6, 7], 4, [1, 2, 3, 5, 6, 7]),
    ])
    def test_parametrized_cases(self, input_list, n, expected):
        """Parametrized test covering various input combinations"""
        head = self._create_linked_list(input_list)
        result = self.solution.removeNthFromEnd(head, n)
        
        if expected is None:
            assert result is None, f"Expected None for input {input_list}, n={n}"
        else:
            result_list = self._linked_list_to_list(result)
            assert result_list == expected, f"Expected {expected} for input {input_list}, n={n}, got {result_list}"
            assert self._verify_list_integrity(result), "Result should have no cycles"
    
    # ==================== PROPERTY-BASED TESTS ====================
    
    def test_result_length_property(self):
        """Property test: result should have one less node than input"""
        test_cases = [
            [1, 2, 3, 4, 5],
            [10, 20, 30],
            [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
            [100],
        ]
        
        for input_list in test_cases:
            for n in range(1, len(input_list) + 1):
                head = self._create_linked_list(input_list)
                original_length = len(input_list)
                result = self.solution.removeNthFromEnd(head, n)
                
                if original_length == 1:
                    assert result is None, f"Single node removal should return None"
                else:
                    result_length = self._get_list_length(result)
                    assert result_length == original_length - 1, f"Result should have {original_length - 1} nodes, got {result_length}"
    
    def test_node_values_preserved_property(self):
        """Property test: all non-removed node values should be preserved"""
        test_cases = [
            ([1, 2, 3, 4, 5], 3),
            ([10, 20, 30, 40], 2),
            ([1, 2, 3, 4, 5, 6, 7], 1),
            ([100, 200, 300], 3),
        ]
        
        for input_list, n in test_cases:
            head = self._create_linked_list(input_list)
            original_length = len(input_list)
            result = self.solution.removeNthFromEnd(head, n)
            
            if original_length == 1:
                continue  # Skip single node case
            
            result_list = self._linked_list_to_list(result)
            
            # Calculate which value should be removed
            removed_index = original_length - n
            removed_value = input_list[removed_index]
            
            # Verify removed value is not in result
            assert removed_value not in result_list, f"Removed value {removed_value} should not be in result"
            
            # Verify all other values are preserved
            expected_values = input_list[:removed_index] + input_list[removed_index + 1:]
            assert result_list == expected_values, f"Expected preserved values {expected_values}, got {result_list}"
    
    def test_order_preservation_property(self):
        """Property test: relative order of remaining nodes should be preserved"""
        test_cases = [
            [1, 2, 3, 4, 5, 6, 7],
            [10, 20, 30, 40, 50],
            [100, 200, 300, 400],
        ]
        
        for input_list in test_cases:
            for n in range(1, len(input_list) + 1):
                head = self._create_linked_list(input_list)
                result = self.solution.removeNthFromEnd(head, n)
                
                if len(input_list) == 1:
                    continue  # Skip single node case
                
                result_list = self._linked_list_to_list(result)
                
                # Verify result is a subsequence of input with one element removed
                removed_index = len(input_list) - n
                expected = input_list[:removed_index] + input_list[removed_index + 1:]
                assert result_list == expected, f"Order not preserved: expected {expected}, got {result_list}"
    
    # ==================== ROBUSTNESS AND ERROR HANDLING TESTS ====================
    
    def test_list_integrity_after_operations(self):
        """Test that list integrity is maintained after various operations"""
        test_cases = [
            ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], [1, 5, 3, 7]),  # Multiple operations
            ([1, 2, 3, 4, 5], [2, 1, 1]),  # Remove multiple times
        ]
        
        for input_list, removal_sequence in test_cases:
            head = self._create_linked_list(input_list)
            
            for n in removal_sequence:
                if head is None:
                    break
                current_length = self._get_list_length(head)
                if n <= current_length:
                    head = self.solution.removeNthFromEnd(head, n)
                    assert self._verify_list_integrity(head), f"List integrity failed after removing {n}th from end"
    
    def test_extreme_values_handling(self):
        """Test handling of extreme input values"""
        # Test with larger node values
        large_values = [1000000, 2000000, 3000000, 4000000, 5000000]
        head = self._create_linked_list(large_values)
        result = self.solution.removeNthFromEnd(head, 3)
        result_list = self._linked_list_to_list(result)
        expected = [1000000, 2000000, 4000000, 5000000]
        assert result_list == expected, "Should handle large values correctly"
        assert self._verify_list_integrity(result), "Result should have no cycles"
        
        # Test with negative values
        negative_values = [-5, -3, -1, 0, 1, 3, 5]
        head = self._create_linked_list(negative_values)
        result = self.solution.removeNthFromEnd(head, 4)
        result_list = self._linked_list_to_list(result)
        expected = [-5, -3, -1, 1, 3, 5]  # Remove 0 (4th from end)
        assert result_list == expected, "Should handle negative values correctly"
        assert self._verify_list_integrity(result), "Result should have no cycles"


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v", "--tb=short"])
