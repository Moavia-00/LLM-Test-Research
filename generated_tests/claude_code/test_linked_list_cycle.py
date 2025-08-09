import pytest
import time
from typing import Optional, List
from leetcode_problems.linked_list_cycle import ListNode, has_cycle, has_cycle_hash_set


class LinkedListTestHelper:
    """Helper class for creating and manipulating linked lists for testing."""
    
    @staticmethod
    def create_linear_list(values: List[int]) -> Optional[ListNode]:
        """Create a linear linked list from a list of values."""
        if not values:
            return None
        
        head = ListNode(values[0])
        current = head
        
        for val in values[1:]:
            current.next = ListNode(val)
            current = current.next
        
        return head
    
    @staticmethod
    def create_cycle_at_position(values: List[int], pos: int) -> Optional[ListNode]:
        """Create a linked list with a cycle at the specified position."""
        if not values:
            return None
        
        nodes = []
        head = ListNode(values[0])
        nodes.append(head)
        current = head
        
        # Create all nodes
        for val in values[1:]:
            current.next = ListNode(val)
            current = current.next
            nodes.append(current)
        
        # Create cycle if pos is valid
        if 0 <= pos < len(nodes):
            current.next = nodes[pos]
        
        return head
    
    @staticmethod
    def create_self_cycle() -> ListNode:
        """Create a single node that points to itself."""
        node = ListNode(1)
        node.next = node
        return node
    
    @staticmethod
    def get_list_length_before_cycle(head: Optional[ListNode], max_steps: int = 10000) -> int:
        """Get the length of the list before hitting a cycle (for validation)."""
        if not head:
            return 0
        
        current = head
        count = 0
        visited = set()
        
        while current and count < max_steps:
            if current in visited:
                break
            visited.add(current)
            current = current.next
            count += 1
        
        return count


class TestLinkedListCycle:
    """
    Test suite for the Linked List Cycle detection algorithms.
    
    Tests both Floyd's Cycle Detection (tortoise and hare) and hash set approaches
    to ensure consistent behavior across different implementations.
    """
    
    def setup_method(self):
        self.helper = LinkedListTestHelper()

    def test_empty_list(self):
        """Test with empty list (None head)"""
        assert has_cycle(None) is False
        assert has_cycle_hash_set(None) is False

    def test_single_node_no_cycle(self):
        """Test single node with no cycle"""
        head = ListNode(1)
        assert has_cycle(head) is False
        assert has_cycle_hash_set(head) is False

    def test_single_node_self_cycle(self):
        """Test single node pointing to itself"""
        head = self.helper.create_self_cycle()
        assert has_cycle(head) is True
        assert has_cycle_hash_set(head) is True

    def test_two_nodes_no_cycle(self):
        """Test two nodes with no cycle"""
        head = self.helper.create_linear_list([1, 2])
        assert has_cycle(head) is False
        assert has_cycle_hash_set(head) is False

    def test_two_nodes_with_cycle(self):
        """Test two nodes with cycle"""
        head = self.helper.create_cycle_at_position([1, 2], 0)
        assert has_cycle(head) is True
        assert has_cycle_hash_set(head) is True

    def test_basic_examples_from_problem(self):
        """Test the examples provided in the problem description"""
        # Example 1: [3,2,0,-4], pos = 1
        head = self.helper.create_cycle_at_position([3, 2, 0, -4], 1)
        assert has_cycle(head) is True
        assert has_cycle_hash_set(head) is True
        
        # Example 2: [1,2], pos = 0  
        head = self.helper.create_cycle_at_position([1, 2], 0)
        assert has_cycle(head) is True
        assert has_cycle_hash_set(head) is True
        
        # Example 3: [1], pos = -1 (no cycle)
        head = self.helper.create_linear_list([1])
        assert has_cycle(head) is False
        assert has_cycle_hash_set(head) is False

    def test_linear_lists_various_lengths(self):
        """Test linear lists of various lengths"""
        for length in [1, 2, 3, 5, 10, 100]:
            values = list(range(length))
            head = self.helper.create_linear_list(values)
            assert has_cycle(head) is False, f"Linear list of length {length} should not have cycle"
            assert has_cycle_hash_set(head) is False, f"Hash set method failed for linear list length {length}"

    def test_cycles_at_different_positions(self):
        """Test cycles at different positions in the list"""
        values = [1, 2, 3, 4, 5]
        
        # Test cycle at each valid position
        for pos in range(len(values)):
            head = self.helper.create_cycle_at_position(values, pos)
            assert has_cycle(head) is True, f"Should detect cycle at position {pos}"
            assert has_cycle_hash_set(head) is True, f"Hash set method should detect cycle at position {pos}"

    def test_cycle_at_tail(self):
        """Test cycle where tail points to tail (self-loop at end)"""
        # Create list: 1 -> 2 -> 3 -> 3 (3 points to itself)
        head = ListNode(1)
        head.next = ListNode(2)
        head.next.next = ListNode(3)
        head.next.next.next = head.next.next  # Point to itself
        
        assert has_cycle(head) is True
        assert has_cycle_hash_set(head) is True

    def test_cycle_at_head(self):
        """Test cycle where head is part of the cycle"""
        # Test where first node is part of cycle
        head = self.helper.create_cycle_at_position([1, 2, 3, 4], 0)
        assert has_cycle(head) is True
        assert has_cycle_hash_set(head) is True

    def test_large_linear_list(self):
        """Test performance with large linear list"""
        large_values = list(range(1000))
        head = self.helper.create_linear_list(large_values)
        
        start_time = time.time()
        result_floyd = has_cycle(head)
        floyd_time = time.time() - start_time
        
        start_time = time.time()
        result_hash = has_cycle_hash_set(head)
        hash_time = time.time() - start_time
        
        assert result_floyd is False
        assert result_hash is False
        
        # Both should complete quickly
        assert floyd_time < 1.0
        assert hash_time < 1.0

    def test_large_list_with_cycle(self):
        """Test performance with large list containing a cycle"""
        large_values = list(range(1000))
        head = self.helper.create_cycle_at_position(large_values, 500)  # Cycle in middle
        
        start_time = time.time()
        result_floyd = has_cycle(head)
        floyd_time = time.time() - start_time
        
        start_time = time.time()
        result_hash = has_cycle_hash_set(head)
        hash_time = time.time() - start_time
        
        assert result_floyd is True
        assert result_hash is True
        
        # Both should complete quickly
        assert floyd_time < 1.0
        assert hash_time < 1.0

    def test_duplicate_values_no_cycle(self):
        """Test list with duplicate values but no cycle"""
        head = self.helper.create_linear_list([1, 2, 1, 2, 1])
        assert has_cycle(head) is False
        assert has_cycle_hash_set(head) is False

    def test_duplicate_values_with_cycle(self):
        """Test list with duplicate values and a cycle"""
        head = self.helper.create_cycle_at_position([1, 2, 1, 2, 1], 1)
        assert has_cycle(head) is True
        assert has_cycle_hash_set(head) is True

    def test_negative_values(self):
        """Test lists with negative values"""
        # Linear list with negative values
        head = self.helper.create_linear_list([-10, -5, 0, 5, 10])
        assert has_cycle(head) is False
        assert has_cycle_hash_set(head) is False
        
        # Cycle with negative values
        head = self.helper.create_cycle_at_position([-10, -5, 0, 5, 10], 2)
        assert has_cycle(head) is True
        assert has_cycle_hash_set(head) is True

    def test_boundary_values(self):
        """Test with boundary values from constraints"""
        # Test with maximum and minimum values
        head = self.helper.create_linear_list([-100000, 0, 100000])
        assert has_cycle(head) is False
        assert has_cycle_hash_set(head) is False
        
        # Same values with cycle
        head = self.helper.create_cycle_at_position([-100000, 0, 100000], 0)
        assert has_cycle(head) is True
        assert has_cycle_hash_set(head) is True

    def test_consistent_behavior_between_methods(self):
        """Test that both methods return consistent results"""
        test_cases = [
            # (values, cycle_pos)
            ([], None),  # Empty list
            ([1], None),  # Single node, no cycle
            ([1, 2], None),  # Two nodes, no cycle
            ([1, 2], 0),  # Two nodes, cycle at pos 0
            ([1, 2, 3, 4, 5], None),  # Linear list
            ([1, 2, 3, 4, 5], 0),  # Cycle at head
            ([1, 2, 3, 4, 5], 2),  # Cycle in middle
            ([1, 2, 3, 4, 5], 4),  # Cycle at tail
        ]
        
        for values, cycle_pos in test_cases:
            if not values:
                head = None
            elif cycle_pos is None:
                head = self.helper.create_linear_list(values)
            else:
                head = self.helper.create_cycle_at_position(values, cycle_pos)
            
            result_floyd = has_cycle(head)
            result_hash = has_cycle_hash_set(head)
            
            assert result_floyd == result_hash, f"Methods disagree for values={values}, cycle_pos={cycle_pos}"


class TestLinkedListCycleEdgeCases:
    """Test suite for edge cases and boundary conditions."""
    
    def setup_method(self):
        self.helper = LinkedListTestHelper()

    def test_immediate_cycle_detection(self):
        """Test that cycles are detected as soon as pointers meet"""
        # Create a very short cycle
        head = ListNode(1)
        second = ListNode(2)
        head.next = second
        second.next = head  # Creates 1 -> 2 -> 1 -> 2 ...
        
        assert has_cycle(head) is True
        assert has_cycle_hash_set(head) is True

    def test_cycle_detection_timing(self):
        """Test that cycle detection doesn't take too long even with cycles"""
        # Create a list with a long lead-in before the cycle
        values = list(range(100))  # 0 to 99
        head = self.helper.create_cycle_at_position(values, 90)  # Cycle near end
        
        start_time = time.time()
        result = has_cycle(head)
        duration = time.time() - start_time
        
        assert result is True
        assert duration < 0.1  # Should be very fast

    def test_floyd_algorithm_correctness(self):
        """Test specific aspects of Floyd's algorithm correctness"""
        # Test that slow and fast pointers work correctly
        values = [1, 2, 3, 4, 5, 6]
        head = self.helper.create_cycle_at_position(values, 2)  # Cycle: 3->4->5->6->3
        
        # Manual verification that algorithm should detect cycle
        assert has_cycle(head) is True

    def test_hash_set_method_memory_usage(self):
        """Test hash set method with focus on memory considerations"""
        # Create a reasonably large list to test memory usage
        values = list(range(500))
        head = self.helper.create_linear_list(values)
        
        # Should handle this without issues
        assert has_cycle_hash_set(head) is False
        
        # Test with cycle
        head = self.helper.create_cycle_at_position(values, 250)
        assert has_cycle_hash_set(head) is True

    def test_node_identity_vs_value(self):
        """Test that algorithms use node identity, not values"""
        # Create two separate nodes with same value
        node1 = ListNode(1)
        node2 = ListNode(1)  # Same value as node1
        node3 = ListNode(2)
        
        node1.next = node2
        node2.next = node3
        node3.next = node1  # Cycle back to node1 (not node2 with same value)
        
        assert has_cycle(node1) is True
        assert has_cycle_hash_set(node1) is True

    def test_very_long_cycle(self):
        """Test detection of very long cycles"""
        # Create a cycle that encompasses most of the list
        values = list(range(50))
        head = self.helper.create_cycle_at_position(values, 5)  # Long cycle
        
        assert has_cycle(head) is True
        assert has_cycle_hash_set(head) is True

    def test_multiple_potential_cycle_points(self):
        """Test lists where multiple nodes could theoretically create cycles"""
        # Although a list can only have one cycle, test various structures
        values = [1, 2, 3, 4, 5, 6, 7, 8]
        
        for cycle_pos in [0, 2, 4, 6]:  # Test cycles at various positions
            head = self.helper.create_cycle_at_position(values, cycle_pos)
            assert has_cycle(head) is True, f"Failed to detect cycle at position {cycle_pos}"
            assert has_cycle_hash_set(head) is True, f"Hash method failed for cycle at position {cycle_pos}"


class TestLinkedListCyclePerformance:
    """Test suite focusing on performance characteristics."""
    
    def setup_method(self):
        self.helper = LinkedListTestHelper()

    def test_time_complexity_linear_list(self):
        """Test time complexity for linear lists of increasing size"""
        sizes = [100, 200, 500, 1000]
        floyd_times = []
        hash_times = []
        
        for size in sizes:
            values = list(range(size))
            head = self.helper.create_linear_list(values)
            
            # Test Floyd's algorithm
            start_time = time.time()
            result_floyd = has_cycle(head)
            floyd_time = time.time() - start_time
            floyd_times.append(floyd_time)
            assert result_floyd is False
            
            # Test hash set method
            start_time = time.time()
            result_hash = has_cycle_hash_set(head)
            hash_time = time.time() - start_time
            hash_times.append(hash_time)
            assert result_hash is False
        
        # Times should be reasonable and not grow exponentially
        assert all(t < 0.1 for t in floyd_times), f"Floyd times too slow: {floyd_times}"
        assert all(t < 0.1 for t in hash_times), f"Hash times too slow: {hash_times}"

    def test_early_cycle_detection_performance(self):
        """Test performance when cycle is detected early"""
        # Create cycle at the beginning
        head = self.helper.create_cycle_at_position([1, 2, 3, 4, 5], 0)
        
        start_time = time.time()
        result = has_cycle(head)
        duration = time.time() - start_time
        
        assert result is True
        assert duration < 0.01  # Should be very fast for early detection

    def test_late_cycle_detection_performance(self):
        """Test performance when cycle is at the end"""
        values = list(range(1000))
        head = self.helper.create_cycle_at_position(values, 900)  # Cycle near end
        
        start_time = time.time()
        result = has_cycle(head)
        duration = time.time() - start_time
        
        assert result is True
        assert duration < 0.1  # Should still be reasonably fast

    def test_worst_case_performance(self):
        """Test worst-case performance scenarios"""
        # Worst case: very long list with cycle at the very end
        values = list(range(2000))
        head = self.helper.create_cycle_at_position(values, 1990)
        
        # Floyd's algorithm
        start_time = time.time()
        result_floyd = has_cycle(head)
        floyd_duration = time.time() - start_time
        
        # Hash set method  
        start_time = time.time()
        result_hash = has_cycle_hash_set(head)
        hash_duration = time.time() - start_time
        
        assert result_floyd is True
        assert result_hash is True
        assert floyd_duration < 0.5
        assert hash_duration < 0.5

    def test_space_complexity_comparison(self):
        """Test space complexity characteristics of both methods"""
        # Floyd's method should use O(1) space regardless of list size
        # Hash set method uses O(n) space
        
        values = list(range(1000))
        head = self.helper.create_linear_list(values)
        
        # Both should work, but we can't directly measure memory usage
        # We can at least verify they both complete successfully
        assert has_cycle(head) is False
        assert has_cycle_hash_set(head) is False


class TestLinkedListCycleBugDetection:
    """Test suite designed to catch common bugs and implementation issues."""
    
    def setup_method(self):
        self.helper = LinkedListTestHelper()

    def test_null_pointer_handling(self):
        """Test proper handling of null pointers"""
        # Empty list
        assert has_cycle(None) is False
        assert has_cycle_hash_set(None) is False
        
        # Single node pointing to None
        node = ListNode(1)
        assert has_cycle(node) is False
        assert has_cycle_hash_set(node) is False

    def test_off_by_one_errors(self):
        """Test for off-by-one errors in pointer movement"""
        # Two node cycle
        node1 = ListNode(1)
        node2 = ListNode(2)
        node1.next = node2
        node2.next = node1
        
        assert has_cycle(node1) is True
        assert has_cycle_hash_set(node1) is True

    def test_infinite_loop_prevention(self):
        """Test that algorithms don't get stuck in infinite loops"""
        # This is implicitly tested by having cycles that should be detected
        # If there were infinite loops, the tests would hang
        
        head = self.helper.create_self_cycle()
        
        # Set a timeout implicitly by expecting fast completion
        start_time = time.time()
        result = has_cycle(head)
        duration = time.time() - start_time
        
        assert result is True
        assert duration < 0.01  # Should detect immediately

    def test_pointer_initialization_bugs(self):
        """Test for bugs in pointer initialization"""
        # Test that both pointers start correctly
        values = [1, 2, 3]
        head = self.helper.create_linear_list(values)
        
        # Should not detect false cycles due to incorrect initialization
        assert has_cycle(head) is False
        assert has_cycle_hash_set(head) is False

    def test_cycle_detection_logic_bugs(self):
        """Test for bugs in cycle detection logic"""
        # Test case that might fool incorrect implementations
        values = [1, 2, 3, 4, 5, 6]
        
        # No cycle case
        head = self.helper.create_linear_list(values)
        assert has_cycle(head) is False
        assert has_cycle_hash_set(head) is False
        
        # With cycle case
        head = self.helper.create_cycle_at_position(values, 3)
        assert has_cycle(head) is True
        assert has_cycle_hash_set(head) is True

    def test_edge_case_regression_prevention(self):
        """Test to prevent regression of edge cases"""
        edge_cases = [
            # (description, head_creation_function, expected_result)
            ("Empty list", lambda: None, False),
            ("Single node no cycle", lambda: ListNode(1), False),
            ("Single node self cycle", lambda: self.helper.create_self_cycle(), True),
            ("Two nodes no cycle", lambda: self.helper.create_linear_list([1, 2]), False),
            ("Two nodes with cycle", lambda: self.helper.create_cycle_at_position([1, 2], 0), True),
        ]
        
        for description, create_head, expected in edge_cases:
            head = create_head()
            result_floyd = has_cycle(head)
            result_hash = has_cycle_hash_set(head)
            
            assert result_floyd == expected, f"Floyd method failed for: {description}"
            assert result_hash == expected, f"Hash method failed for: {description}"
            assert result_floyd == result_hash, f"Methods disagree for: {description}"


class TestLinkedListCycleIntegration:
    """Integration test suite for comprehensive validation."""
    
    def setup_method(self):
        self.helper = LinkedListTestHelper()

    def test_comprehensive_cycle_detection_validation(self):
        """Comprehensive test covering many scenarios"""
        test_scenarios = [
            # (values, cycle_position, expected_result, description)
            ([], None, False, "Empty list"),
            ([1], None, False, "Single node no cycle"),
            ([1, 2], None, False, "Two nodes no cycle"),
            ([1, 2, 3], None, False, "Three nodes no cycle"),
            ([1, 2, 3, 4, 5], None, False, "Five nodes no cycle"),
            ([1], 0, True, "Single node self cycle"),
            ([1, 2], 0, True, "Two nodes cycle to head"),
            ([1, 2], 1, True, "Two nodes cycle to second"),
            ([1, 2, 3], 0, True, "Three nodes cycle to head"),
            ([1, 2, 3], 1, True, "Three nodes cycle to middle"),
            ([1, 2, 3], 2, True, "Three nodes cycle to tail"),
            (list(range(10)), 5, True, "Large list with middle cycle"),
            (list(range(100)), 0, True, "Large list with head cycle"),
            (list(range(100)), 99, True, "Large list with tail cycle"),
        ]
        
        for values, cycle_pos, expected, description in test_scenarios:
            if not values:
                head = None
            elif cycle_pos is None:
                head = self.helper.create_linear_list(values)
            else:
                head = self.helper.create_cycle_at_position(values, cycle_pos)
            
            result_floyd = has_cycle(head)
            result_hash = has_cycle_hash_set(head)
            
            assert result_floyd == expected, f"Floyd failed for {description}"
            assert result_hash == expected, f"Hash failed for {description}"
            assert result_floyd == result_hash, f"Methods disagree for {description}"

    def test_algorithm_robustness(self):
        """Test robustness of algorithms across various inputs"""
        # Test with various data types and edge values
        test_values = [
            [0],
            [-1, -2, -3],
            [100000, -100000],
            [1, 1, 1, 1],  # Duplicate values
            list(range(1000)),  # Large range
        ]
        
        for values in test_values:
            # Test linear version
            head = self.helper.create_linear_list(values)
            floyd_result = has_cycle(head)
            hash_result = has_cycle_hash_set(head)
            assert floyd_result is False
            assert hash_result is False
            assert floyd_result == hash_result
            
            # Test with cycle if list has multiple nodes
            if len(values) > 1:
                head = self.helper.create_cycle_at_position(values, 0)
                floyd_result = has_cycle(head)
                hash_result = has_cycle_hash_set(head)
                assert floyd_result is True
                assert hash_result is True
                assert floyd_result == hash_result

    def test_stress_testing(self):
        """Stress test both algorithms"""
        # Test many different configurations
        for list_size in [10, 50, 100]:
            for cycle_pos in [0, list_size // 2, list_size - 1] if list_size > 1 else [0]:
                values = list(range(list_size))
                head = self.helper.create_cycle_at_position(values, cycle_pos)
                
                result_floyd = has_cycle(head)
                result_hash = has_cycle_hash_set(head)
                
                assert result_floyd is True
                assert result_hash is True
                assert result_floyd == result_hash

    def test_implementation_consistency(self):
        """Test that both implementations are consistent across all test cases"""
        # This test runs the same scenarios on both algorithms to ensure consistency
        test_cases = []
        
        # Add various test cases
        for size in [0, 1, 2, 5, 10, 50]:
            if size == 0:
                test_cases.append((None, False))
            else:
                values = list(range(size))
                
                # Linear case
                head = self.helper.create_linear_list(values)
                test_cases.append((head, False))
                
                # Cycle cases
                if size > 1:
                    for pos in [0, size // 2, size - 1]:
                        head = self.helper.create_cycle_at_position(values.copy(), pos)
                        test_cases.append((head, True))
        
        # Test all cases
        for head, expected in test_cases:
            floyd_result = has_cycle(head)
            hash_result = has_cycle_hash_set(head)
            
            assert floyd_result == expected
            assert hash_result == expected
            assert floyd_result == hash_result