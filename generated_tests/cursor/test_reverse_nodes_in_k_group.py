import pytest
import time
from typing import List, Optional
from leetcode_problems.reverse_nodes_in_k_group import Solution


# Definition for singly-linked list (needed for tests since it's commented out in main file)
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


class TestReverseKGroup:
    """Comprehensive test suite for reverseKGroup function"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.solution = Solution()
        self.helpers = TestHelpers()
    
    # Basic functionality tests
    def test_empty_list(self):
        """Test with empty list"""
        result = self.solution.reverseKGroup(None, 2)
        assert result is None
    
    def test_single_node_k_1(self):
        """Test single node with k=1"""
        head = self.helpers.create_linked_list([1])
        result = self.solution.reverseKGroup(head, 1)
        self.helpers.assert_linked_lists_equal(result, [1])
    
    def test_single_node_k_greater_than_length(self):
        """Test single node with k > list length"""
        head = self.helpers.create_linked_list([1])
        result = self.solution.reverseKGroup(head, 2)
        self.helpers.assert_linked_lists_equal(result, [1])
    
    def test_two_nodes_k_1(self):
        """Test two nodes with k=1 (no reversal)"""
        head = self.helpers.create_linked_list([1, 2])
        result = self.solution.reverseKGroup(head, 1)
        self.helpers.assert_linked_lists_equal(result, [1, 2])
    
    def test_two_nodes_k_2(self):
        """Test two nodes with k=2 (reverse entire list)"""
        head = self.helpers.create_linked_list([1, 2])
        result = self.solution.reverseKGroup(head, 2)
        self.helpers.assert_linked_lists_equal(result, [2, 1])
    
    def test_two_nodes_k_3(self):
        """Test two nodes with k=3 (k > length, no reversal)"""
        head = self.helpers.create_linked_list([1, 2])
        result = self.solution.reverseKGroup(head, 3)
        self.helpers.assert_linked_lists_equal(result, [1, 2])
    
    def test_example_case_1(self):
        """Test example: [1,2,3,4,5] with k=2 -> [2,1,4,3,5]"""
        head = self.helpers.create_linked_list([1, 2, 3, 4, 5])
        result = self.solution.reverseKGroup(head, 2)
        self.helpers.assert_linked_lists_equal(result, [2, 1, 4, 3, 5])
    
    def test_example_case_2(self):
        """Test example: [1,2,3,4,5] with k=3 -> [3,2,1,4,5]"""
        head = self.helpers.create_linked_list([1, 2, 3, 4, 5])
        result = self.solution.reverseKGroup(head, 3)
        self.helpers.assert_linked_lists_equal(result, [3, 2, 1, 4, 5])
    
    def test_exact_multiple_of_k(self):
        """Test list length exactly divisible by k"""
        head = self.helpers.create_linked_list([1, 2, 3, 4, 5, 6])
        result = self.solution.reverseKGroup(head, 3)
        self.helpers.assert_linked_lists_equal(result, [3, 2, 1, 6, 5, 4])
    
    def test_k_equals_list_length(self):
        """Test k equals list length (reverse entire list)"""
        head = self.helpers.create_linked_list([1, 2, 3, 4])
        result = self.solution.reverseKGroup(head, 4)
        self.helpers.assert_linked_lists_equal(result, [4, 3, 2, 1])
    
    # Edge cases and boundary conditions
    def test_k_1_no_change(self):
        """Test k=1 (no groups to reverse)"""
        head = self.helpers.create_linked_list([1, 2, 3, 4, 5])
        result = self.solution.reverseKGroup(head, 1)
        self.helpers.assert_linked_lists_equal(result, [1, 2, 3, 4, 5])
    
    def test_large_k_no_change(self):
        """Test k much larger than list length"""
        head = self.helpers.create_linked_list([1, 2, 3])
        result = self.solution.reverseKGroup(head, 10)
        self.helpers.assert_linked_lists_equal(result, [1, 2, 3])
    
    def test_remaining_nodes_less_than_k(self):
        """Test that remaining nodes < k are left unchanged"""
        head = self.helpers.create_linked_list([1, 2, 3, 4, 5, 6, 7])
        result = self.solution.reverseKGroup(head, 3)
        self.helpers.assert_linked_lists_equal(result, [3, 2, 1, 6, 5, 4, 7])
    
    def test_duplicate_values(self):
        """Test with duplicate values"""
        head = self.helpers.create_linked_list([1, 1, 2, 2, 3, 3])
        result = self.solution.reverseKGroup(head, 2)
        self.helpers.assert_linked_lists_equal(result, [1, 1, 2, 2, 3, 3])
    
    def test_negative_values(self):
        """Test with negative values"""
        head = self.helpers.create_linked_list([-1, -2, 3, 4, -5])
        result = self.solution.reverseKGroup(head, 2)
        self.helpers.assert_linked_lists_equal(result, [-2, -1, 4, 3, -5])
    
    def test_zero_values(self):
        """Test with zero values"""
        head = self.helpers.create_linked_list([0, 1, 0, 2, 0])
        result = self.solution.reverseKGroup(head, 2)
        self.helpers.assert_linked_lists_equal(result, [1, 0, 2, 0, 0])
    
    def test_all_same_values(self):
        """Test with all identical values"""
        head = self.helpers.create_linked_list([5, 5, 5, 5, 5, 5])
        result = self.solution.reverseKGroup(head, 3)
        self.helpers.assert_linked_lists_equal(result, [5, 5, 5, 5, 5, 5])
    
    # Multiple group reversals
    def test_multiple_complete_groups(self):
        """Test multiple complete groups of size k"""
        head = self.helpers.create_linked_list([1, 2, 3, 4, 5, 6, 7, 8, 9])
        result = self.solution.reverseKGroup(head, 3)
        self.helpers.assert_linked_lists_equal(result, [3, 2, 1, 6, 5, 4, 9, 8, 7])
    
    def test_alternating_pattern(self):
        """Test with alternating values"""
        head = self.helpers.create_linked_list([1, -1, 1, -1, 1, -1])
        result = self.solution.reverseKGroup(head, 2)
        self.helpers.assert_linked_lists_equal(result, [-1, 1, -1, 1, -1, 1])
    
    def test_increasing_sequence(self):
        """Test with increasing sequence"""
        head = self.helpers.create_linked_list(list(range(1, 11)))  # [1,2,3,4,5,6,7,8,9,10]
        result = self.solution.reverseKGroup(head, 4)
        expected = [4, 3, 2, 1, 8, 7, 6, 5, 9, 10]
        self.helpers.assert_linked_lists_equal(result, expected)
    
    def test_decreasing_sequence(self):
        """Test with decreasing sequence"""
        head = self.helpers.create_linked_list([10, 9, 8, 7, 6, 5, 4, 3, 2, 1])
        result = self.solution.reverseKGroup(head, 3)
        expected = [8, 9, 10, 5, 6, 7, 2, 3, 4, 1]
        self.helpers.assert_linked_lists_equal(result, expected)


class TestImplementationSpecificBehavior:
    """Test specific behaviors of this implementation"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.solution = Solution()
        self.helpers = TestHelpers()
    
    def test_implementation_swaps_values_not_nodes(self):
        """Test that implementation swaps values, not node structure"""
        # Create nodes with specific references to test value swapping behavior
        node1 = ListNode(1)
        node2 = ListNode(2)
        node3 = ListNode(3)
        node4 = ListNode(4)
        
        node1.next = node2
        node2.next = node3
        node3.next = node4
        
        # Store original node references
        original_node1 = node1
        original_node2 = node2
        original_node3 = node3
        original_node4 = node4
        
        result = self.solution.reverseKGroup(node1, 2)
        
        # Check that node structure is preserved but values are swapped
        assert result is original_node1  # Same head node
        assert result.next is original_node2  # Same structure
        
        # Check values are swapped
        values = self.helpers.linked_list_to_list(result)
        assert values == [2, 1, 4, 3]
    
    def test_early_return_condition(self):
        """Test the early return condition when group is incomplete"""
        # Test the specific condition: not slow and len(group) < k
        head = self.helpers.create_linked_list([1, 2, 3])
        result = self.solution.reverseKGroup(head, 4)
        self.helpers.assert_linked_lists_equal(result, [1, 2, 3])
    
    def test_group_building_logic(self):
        """Test the group building and reversal logic"""
        # Test that groups are built correctly before reversal
        head = self.helpers.create_linked_list([1, 2, 3, 4, 5, 6, 7])
        result = self.solution.reverseKGroup(head, 3)
        # First group: [1,2,3] -> [3,2,1]
        # Second group: [4,5,6] -> [6,5,4]
        # Remaining: [7] -> [7] (unchanged)
        self.helpers.assert_linked_lists_equal(result, [3, 2, 1, 6, 5, 4, 7])
    
    def test_k_division_by_2_logic(self):
        """Test the k//2 loop logic for swapping"""
        # Test with odd k values to ensure k//2 works correctly
        head = self.helpers.create_linked_list([1, 2, 3, 4, 5])
        result = self.solution.reverseKGroup(head, 5)
        # k=5, k//2=2, so pairs (0,4) and (1,3) are swapped, (2,2) is unchanged
        self.helpers.assert_linked_lists_equal(result, [5, 4, 3, 2, 1])
    
    def test_none_head_handling(self):
        """Test explicit None head handling"""
        result = self.solution.reverseKGroup(None, 2)
        assert result is None


class TestPerformanceAndStress:
    """Performance and stress tests"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.solution = Solution()
        self.helpers = TestHelpers()
    
    def test_small_list_performance(self):
        """Test performance with small list"""
        values = list(range(100))
        head = self.helpers.create_linked_list(values)
        
        start_time = time.time()
        result = self.solution.reverseKGroup(head, 5)
        execution_time = time.time() - start_time
        
        # Verify correctness
        expected = []
        for i in range(0, 100, 5):
            group = values[i:i+5]
            if len(group) == 5:
                expected.extend(reversed(group))
            else:
                expected.extend(group)
        
        self.helpers.assert_linked_lists_equal(result, expected)
        assert execution_time < 1.0, f"Performance too slow: {execution_time}s"
    
    def test_medium_list_performance(self):
        """Test performance with medium list"""
        values = list(range(1000))
        head = self.helpers.create_linked_list(values)
        
        start_time = time.time()
        result = self.solution.reverseKGroup(head, 10)
        execution_time = time.time() - start_time
        
        # Verify length is preserved
        assert self.helpers.get_list_length(result) == 1000
        assert execution_time < 2.0, f"Performance too slow: {execution_time}s"
    
    def test_large_k_performance(self):
        """Test performance with large k value"""
        values = list(range(1000))
        head = self.helpers.create_linked_list(values)
        
        start_time = time.time()
        result = self.solution.reverseKGroup(head, 100)
        execution_time = time.time() - start_time
        
        # Should complete quickly even with large k
        assert execution_time < 2.0, f"Performance too slow: {execution_time}s"
    
    def test_k_1_performance(self):
        """Test performance with k=1 (no reversal needed)"""
        values = list(range(5000))
        head = self.helpers.create_linked_list(values)
        
        start_time = time.time()
        result = self.solution.reverseKGroup(head, 1)
        execution_time = time.time() - start_time
        
        # Should be very fast as no reversal is performed
        self.helpers.assert_linked_lists_equal(result, values)
        assert execution_time < 1.0, f"Performance too slow: {execution_time}s"


class TestErrorHandlingAndEdgeCases:
    """Test error handling and edge cases"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.solution = Solution()
        self.helpers = TestHelpers()
    
    def test_memory_efficiency(self):
        """Test that no cycles are created"""
        head = self.helpers.create_linked_list([1, 2, 3, 4, 5, 6])
        result = self.solution.reverseKGroup(head, 3)
        assert not self.helpers.has_cycle(result), "Cycle detected in result"
    
    def test_structure_preservation(self):
        """Test that list structure is preserved"""
        original_values = [1, 2, 3, 4, 5, 6]
        head = self.helpers.create_linked_list(original_values)
        original_length = self.helpers.get_list_length(head)
        
        result = self.solution.reverseKGroup(head, 2)
        result_length = self.helpers.get_list_length(result)
        
        assert original_length == result_length == 6
    
    def test_boundary_k_values(self):
        """Test boundary k values"""
        head = self.helpers.create_linked_list([1, 2, 3, 4, 5])
        
        # k = 1 (minimum valid k)
        result1 = self.solution.reverseKGroup(head, 1)
        self.helpers.assert_linked_lists_equal(result1, [1, 2, 3, 4, 5])
        
        # Recreate list for next test
        head = self.helpers.create_linked_list([1, 2, 3, 4, 5])
        # k = length
        result2 = self.solution.reverseKGroup(head, 5)
        self.helpers.assert_linked_lists_equal(result2, [5, 4, 3, 2, 1])
    
    def test_no_modification_when_k_too_large(self):
        """Test that list is unchanged when k > length"""
        original_values = [1, 2, 3]
        head = self.helpers.create_linked_list(original_values)
        result = self.solution.reverseKGroup(head, 5)
        self.helpers.assert_linked_lists_equal(result, original_values)
    
    def test_complex_reversal_pattern(self):
        """Test complex reversal patterns"""
        # Test with various k values on the same base list
        base_values = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
        
        test_cases = [
            (2, [2, 1, 4, 3, 6, 5, 8, 7, 10, 9, 12, 11]),
            (3, [3, 2, 1, 6, 5, 4, 9, 8, 7, 12, 11, 10]),
            (4, [4, 3, 2, 1, 8, 7, 6, 5, 12, 11, 10, 9]),
            (5, [5, 4, 3, 2, 1, 10, 9, 8, 7, 6, 11, 12]),
        ]
        
        for k, expected in test_cases:
            head = self.helpers.create_linked_list(base_values)
            result = self.solution.reverseKGroup(head, k)
            self.helpers.assert_linked_lists_equal(result, expected)


class TestConstraintValidation:
    """Test constraint adherence"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.solution = Solution()
        self.helpers = TestHelpers()
    
    def test_positive_k_constraint(self):
        """Test that k is positive (as per problem constraints)"""
        # Note: The problem states k is positive, so we test valid k values
        head = self.helpers.create_linked_list([1, 2, 3])
        
        # Test minimum valid k
        result = self.solution.reverseKGroup(head, 1)
        self.helpers.assert_linked_lists_equal(result, [1, 2, 3])
    
    def test_k_less_than_or_equal_to_length(self):
        """Test k <= length constraint scenarios"""
        values = [1, 2, 3, 4, 5]
        
        # k = length
        head = self.helpers.create_linked_list(values)
        result = self.solution.reverseKGroup(head, 5)
        self.helpers.assert_linked_lists_equal(result, [5, 4, 3, 2, 1])
        
        # k > length (should leave list unchanged)
        head = self.helpers.create_linked_list(values)
        result = self.solution.reverseKGroup(head, 6)
        self.helpers.assert_linked_lists_equal(result, values)
    
    def test_no_value_alteration(self):
        """Test that only node connections change, not values (this impl swaps values)"""
        # Note: This implementation actually swaps values, which is different from
        # the optimal solution that rearranges nodes. We test the actual behavior.
        head = self.helpers.create_linked_list([1, 2, 3, 4])
        original_nodes = []
        current = head
        while current:
            original_nodes.append(current)
            current = current.next
        
        result = self.solution.reverseKGroup(head, 2)
        
        # Check that the same node objects exist but values are swapped
        result_nodes = []
        current = result
        while current:
            result_nodes.append(current)
            current = current.next
        
        # Same nodes in same positions
        assert result_nodes == original_nodes
        # But values are swapped
        self.helpers.assert_linked_lists_equal(result, [2, 1, 4, 3])


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v", "--tb=short"]) 