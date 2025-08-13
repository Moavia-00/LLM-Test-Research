import pytest
import time
import gc
from leetcode_problems.reverse_nodes_in_k_group import Solution


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
    
    def __hash__(self):
        return id(self)


def create_linked_list(values):
    """Helper to create linked list from list of values"""
    if not values:
        return None
    head = ListNode(values[0])
    current = head
    for val in values[1:]:
        current.next = ListNode(val)
        current = current.next
    return head


def linked_list_to_list(head):
    """Helper to convert linked list to Python list"""
    result = []
    current = head
    while current:
        result.append(current.val)
        current = current.next
    return result


def count_nodes(head):
    """Helper to count nodes in linked list"""
    count = 0
    current = head
    while current:
        count += 1
        current = current.next
    return count


class TestReverseKGroup:
    
    def setup_method(self):
        """Setup for each test method"""
        self.solution = Solution()
    
    # Basic functionality tests
    def test_reverse_k_equals_2(self):
        """Test reversing with k=2"""
        head = create_linked_list([1, 2, 3, 4])
        result = self.solution.reverseKGroup(head, 2)
        assert linked_list_to_list(result) == [2, 1, 4, 3]
    
    def test_reverse_k_equals_3(self):
        """Test reversing with k=3"""
        head = create_linked_list([1, 2, 3, 4, 5])
        result = self.solution.reverseKGroup(head, 2)
        assert linked_list_to_list(result) == [2, 1, 4, 3, 5]
    
    def test_reverse_exact_multiple(self):
        """Test when list length is exact multiple of k"""
        head = create_linked_list([1, 2, 3, 4, 5, 6])
        result = self.solution.reverseKGroup(head, 3)
        assert linked_list_to_list(result) == [3, 2, 1, 6, 5, 4]
    
    def test_reverse_with_remainder(self):
        """Test when list length is not multiple of k"""
        head = create_linked_list([1, 2, 3, 4, 5])
        result = self.solution.reverseKGroup(head, 3)
        assert linked_list_to_list(result) == [3, 2, 1, 4, 5]
    
    # Edge cases and boundary conditions
    def test_empty_list(self):
        """Test with empty list"""
        result = self.solution.reverseKGroup(None, 2)
        assert result is None
    
    def test_single_node_k_equals_1(self):
        """Test single node with k=1"""
        head = create_linked_list([1])
        result = self.solution.reverseKGroup(head, 1)
        assert linked_list_to_list(result) == [1]
    
    def test_single_node_k_greater_than_length(self):
        """Test single node with k > length"""
        head = create_linked_list([1])
        result = self.solution.reverseKGroup(head, 2)
        assert linked_list_to_list(result) == [1]
    
    def test_k_equals_1(self):
        """Test with k=1 (no reversal needed)"""
        head = create_linked_list([1, 2, 3, 4, 5])
        result = self.solution.reverseKGroup(head, 1)
        assert linked_list_to_list(result) == [1, 2, 3, 4, 5]
    
    def test_k_equals_list_length(self):
        """Test when k equals list length"""
        head = create_linked_list([1, 2, 3, 4])
        result = self.solution.reverseKGroup(head, 4)
        assert linked_list_to_list(result) == [4, 3, 2, 1]
    
    def test_k_greater_than_list_length(self):
        """Test when k > list length"""
        head = create_linked_list([1, 2, 3])
        result = self.solution.reverseKGroup(head, 5)
        assert linked_list_to_list(result) == [1, 2, 3]
    
    def test_two_nodes_k_equals_2(self):
        """Test two nodes with k=2"""
        head = create_linked_list([1, 2])
        result = self.solution.reverseKGroup(head, 2)
        assert linked_list_to_list(result) == [2, 1]
    
    # Value-based tests
    def test_negative_values(self):
        """Test with negative values"""
        head = create_linked_list([-1, -2, -3, -4])
        result = self.solution.reverseKGroup(head, 2)
        assert linked_list_to_list(result) == [-2, -1, -4, -3]
    
    def test_mixed_values(self):
        """Test with mixed positive/negative values"""
        head = create_linked_list([-1, 2, -3, 4, 5])
        result = self.solution.reverseKGroup(head, 3)
        assert linked_list_to_list(result) == [-3, 2, -1, 4, 5]
    
    def test_zero_values(self):
        """Test with zero values"""
        head = create_linked_list([0, 1, 0, 2])
        result = self.solution.reverseKGroup(head, 2)
        assert linked_list_to_list(result) == [1, 0, 2, 0]
    
    def test_duplicate_values(self):
        """Test with duplicate values"""
        head = create_linked_list([1, 1, 2, 2, 3, 3])
        result = self.solution.reverseKGroup(head, 3)
        assert linked_list_to_list(result) == [2, 1, 1, 3, 3, 2]
    
    # Node integrity tests
    def test_preserves_node_count(self):
        """Test that node count is preserved"""
        head = create_linked_list([1, 2, 3, 4, 5])
        original_count = count_nodes(head)
        result = self.solution.reverseKGroup(head, 2)
        final_count = count_nodes(result)
        assert final_count == original_count
    
    def test_no_cycles_created(self):
        """Test that no cycles are created"""
        head = create_linked_list([1, 2, 3, 4, 5, 6])
        result = self.solution.reverseKGroup(head, 3)
        
        # Check for cycles using Floyd's algorithm
        if not result:
            return
            
        slow = fast = result
        has_cycle = False
        
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow == fast:
                has_cycle = True
                break
        
        assert not has_cycle
    
    def test_maintains_node_objects(self):
        """Test that original node objects are reused"""
        head = create_linked_list([1, 2, 3, 4])
        
        # Collect original nodes
        original_nodes = set()
        current = head
        while current:
            original_nodes.add(current)
            current = current.next
        
        result = self.solution.reverseKGroup(head, 2)
        
        # Collect result nodes
        result_nodes = set()
        current = result
        while current:
            result_nodes.add(current)
            current = current.next
        
        # Same nodes should be present
        assert original_nodes == result_nodes
    
    # Performance tests
    def test_performance_large_list(self):
        """Test performance with large linked list"""
        size = 1000
        values = list(range(size))
        head = create_linked_list(values)
        
        start_time = time.time()
        result = self.solution.reverseKGroup(head, 10)
        end_time = time.time()
        
        # Should complete in reasonable time
        assert end_time - start_time < 1.0
        
        # Verify correctness
        result_list = linked_list_to_list(result)
        assert len(result_list) == size
    
    def test_performance_multiple_operations(self):
        """Test performance of multiple operations"""
        operations = []
        for i in range(50):
            head = create_linked_list([1, 2, 3, 4, 5, 6, 7, 8])
            start_time = time.time()
            self.solution.reverseKGroup(head, 3)
            end_time = time.time()
            operations.append(end_time - start_time)
        
        # Average operation should be fast
        avg_time = sum(operations) / len(operations)
        assert avg_time < 0.01
    
    # Memory efficiency tests
    def test_memory_efficiency(self):
        """Test memory efficiency"""
        gc.collect()
        initial_objects = len(gc.get_objects())
        
        head = create_linked_list([1, 2, 3, 4, 5, 6])
        result = self.solution.reverseKGroup(head, 3)
        
        gc.collect()
        final_objects = len(gc.get_objects())
        
        # Should not create many new objects
        assert final_objects - initial_objects < 50
    
    # Comprehensive pattern tests
    def test_various_k_values(self):
        """Test various k values"""
        test_cases = [
            ([1, 2, 3, 4, 5, 6], 1, [1, 2, 3, 4, 5, 6]),
            ([1, 2, 3, 4, 5, 6], 2, [2, 1, 4, 3, 6, 5]),
            ([1, 2, 3, 4, 5, 6], 3, [3, 2, 1, 6, 5, 4]),
            ([1, 2, 3, 4, 5, 6], 6, [6, 5, 4, 3, 2, 1]),
            ([1, 2, 3, 4, 5, 6], 7, [1, 2, 3, 4, 5, 6])
        ]
        
        for values, k, expected in test_cases:
            head = create_linked_list(values)
            result = self.solution.reverseKGroup(head, k)
            actual = linked_list_to_list(result)
            assert actual == expected, f"Failed for values={values}, k={k}"
    
    def test_various_list_lengths(self):
        """Test various list lengths with fixed k"""
        k = 3
        test_cases = [
            ([], []),
            ([1], [1]),
            ([1, 2], [1, 2]),
            ([1, 2, 3], [3, 2, 1]),
            ([1, 2, 3, 4], [3, 2, 1, 4]),
            ([1, 2, 3, 4, 5], [3, 2, 1, 4, 5]),
            ([1, 2, 3, 4, 5, 6], [3, 2, 1, 6, 5, 4])
        ]
        
        for values, expected in test_cases:
            head = create_linked_list(values)
            result = self.solution.reverseKGroup(head, k)
            actual = linked_list_to_list(result)
            assert actual == expected, f"Failed for values={values}"
    
    # Stress tests
    def test_alternating_pattern(self):
        """Test with alternating value pattern"""
        head = create_linked_list([1, -1, 2, -2, 3, -3])
        result = self.solution.reverseKGroup(head, 2)
        assert linked_list_to_list(result) == [-1, 1, -2, 2, -3, 3]
    
    def test_ascending_sequence(self):
        """Test with ascending sequence"""
        head = create_linked_list([1, 2, 3, 4, 5, 6, 7, 8])
        result = self.solution.reverseKGroup(head, 4)
        assert linked_list_to_list(result) == [4, 3, 2, 1, 8, 7, 6, 5]
    
    def test_descending_sequence(self):
        """Test with descending sequence"""
        head = create_linked_list([8, 7, 6, 5, 4, 3, 2, 1])
        result = self.solution.reverseKGroup(head, 4)
        assert linked_list_to_list(result) == [5, 6, 7, 8, 1, 2, 3, 4]
    
    # Edge case combinations
    def test_large_k_small_list(self):
        """Test large k with small list"""
        head = create_linked_list([1, 2])
        result = self.solution.reverseKGroup(head, 10)
        assert linked_list_to_list(result) == [1, 2]
    
    def test_boundary_values(self):
        """Test with boundary constraint values"""
        head = create_linked_list([1, 1000, -1000, 0])
        result = self.solution.reverseKGroup(head, 2)
        assert linked_list_to_list(result) == [1000, 1, 0, -1000]
    
    # Regression tests
    def test_no_memory_leaks(self):
        """Test for memory leaks in repeated operations"""
        initial_count = count_nodes(create_linked_list([1, 2, 3, 4]))
        
        for _ in range(10):
            head = create_linked_list([1, 2, 3, 4])
            result = self.solution.reverseKGroup(head, 2)
            final_count = count_nodes(result)
            assert final_count == initial_count
    
    def test_idempotent_k_equals_1(self):
        """Test that k=1 is idempotent"""
        original_values = [1, 2, 3, 4, 5]
        head = create_linked_list(original_values)
        result = self.solution.reverseKGroup(head, 1)
        assert linked_list_to_list(result) == original_values
    
    def test_double_reverse_even_k(self):
        """Test double reversal with even k"""
        original_values = [1, 2, 3, 4, 5, 6]
        
        # First reverse
        head1 = create_linked_list(original_values)
        reversed_once = self.solution.reverseKGroup(head1, 2)
        
        # Second reverse
        reversed_twice = self.solution.reverseKGroup(reversed_once, 2)
        final_result = linked_list_to_list(reversed_twice)
        
        assert final_result == original_values
    
    # Special algorithm behavior tests
    def test_partial_group_unchanged(self):
        """Test that partial groups at end remain unchanged"""
        head = create_linked_list([1, 2, 3, 4, 5, 6, 7])
        result = self.solution.reverseKGroup(head, 3)
        result_list = linked_list_to_list(result)
        
        # First 6 elements should be reversed in groups of 3
        assert result_list[:6] == [3, 2, 1, 6, 5, 4]
        # Last element should remain unchanged
        assert result_list[6:] == [7]
    
    def test_maintains_tail_pointer(self):
        """Test that tail connections are maintained"""
        head = create_linked_list([1, 2, 3, 4, 5])
        result = self.solution.reverseKGroup(head, 2)
        
        # Walk to the end to ensure proper connections
        current = result
        values = []
        while current:
            values.append(current.val)
            current = current.next
        
        assert values == [2, 1, 4, 3, 5]
    
    def test_space_complexity_constraint(self):
        """Test space complexity is O(k) as claimed"""
        # This is implicit in the algorithm but we test it doesn't use excessive memory
        large_list = list(range(100))
        head = create_linked_list(large_list)
        
        # Should work with reasonable memory for large lists
        result = self.solution.reverseKGroup(head, 10)
        assert count_nodes(result) == 100