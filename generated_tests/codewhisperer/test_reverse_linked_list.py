import pytest
import time
import gc
from leetcode_problems.reverse_linked_list import ListNode, reverse_list, reverse_list_recursive, reverse_list_stack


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
    """Helper to convert linked list to Python list for easy comparison"""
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


class TestReverseList:
    
    def setup_method(self):
        """Setup for each test method"""
        self.functions = [reverse_list, reverse_list_recursive, reverse_list_stack]
    
    # Basic functionality tests
    def test_reverse_single_node(self):
        """Test reversing single node list"""
        for func in self.functions:
            head = create_linked_list([1])
            result = func(head)
            assert linked_list_to_list(result) == [1]
    
    def test_reverse_two_nodes(self):
        """Test reversing two-node list"""
        for func in self.functions:
            head = create_linked_list([1, 2])
            result = func(head)
            assert linked_list_to_list(result) == [2, 1]
    
    def test_reverse_multiple_nodes(self):
        """Test reversing multiple node list"""
        for func in self.functions:
            head = create_linked_list([1, 2, 3, 4, 5])
            result = func(head)
            assert linked_list_to_list(result) == [5, 4, 3, 2, 1]
    
    def test_reverse_empty_list(self):
        """Test reversing empty list"""
        for func in self.functions:
            result = func(None)
            assert result is None
    
    # Edge cases and boundary conditions
    def test_reverse_identical_values(self):
        """Test reversing list with identical values"""
        for func in self.functions:
            head = create_linked_list([5, 5, 5, 5])
            result = func(head)
            assert linked_list_to_list(result) == [5, 5, 5, 5]
    
    def test_reverse_negative_values(self):
        """Test reversing list with negative values"""
        for func in self.functions:
            head = create_linked_list([-1, -2, -3, -4])
            result = func(head)
            assert linked_list_to_list(result) == [-4, -3, -2, -1]
    
    def test_reverse_mixed_values(self):
        """Test reversing list with mixed positive/negative values"""
        for func in self.functions:
            head = create_linked_list([-5, 0, 3, -2, 1])
            result = func(head)
            assert linked_list_to_list(result) == [1, -2, 3, 0, -5]
    
    def test_reverse_zero_values(self):
        """Test reversing list with zero values"""
        for func in self.functions:
            head = create_linked_list([0, 0, 1, 0])
            result = func(head)
            assert linked_list_to_list(result) == [0, 1, 0, 0]
    
    def test_reverse_boundary_values(self):
        """Test reversing list with boundary constraint values"""
        for func in self.functions:
            head = create_linked_list([-5000, 5000, -1, 1, 0])
            result = func(head)
            assert linked_list_to_list(result) == [0, 1, -1, 5000, -5000]
    
    # Node integrity tests
    def test_maintains_node_objects(self):
        """Test that original node objects are reused"""
        original_values = [1, 2, 3, 4]
        head = create_linked_list(original_values)
        
        # Collect original nodes
        original_nodes = []
        current = head
        while current:
            original_nodes.append(current)
            current = current.next
        
        # Test iterative version (others create new connections)
        result = reverse_list(head)
        
        # Collect result nodes
        result_nodes = []
        current = result
        while current:
            result_nodes.append(current)
            current = current.next
        
        # Same nodes should be present
        assert set(id(node) for node in original_nodes) == set(id(node) for node in result_nodes)
    
    def test_no_cycles_created(self):
        """Test that no cycles are created during reversal"""
        for func in self.functions:
            head = create_linked_list([1, 2, 3, 4, 5])
            result = func(head)
            
            # Check for cycles using Floyd's algorithm
            if not result:
                continue
                
            slow = fast = result
            has_cycle = False
            
            while fast and fast.next:
                slow = slow.next
                fast = fast.next.next
                if slow == fast:
                    has_cycle = True
                    break
            
            assert not has_cycle, f"Cycle detected in result from {func.__name__}"
    
    def test_correct_node_count(self):
        """Test that node count is preserved"""
        for func in self.functions:
            original_values = [1, 2, 3, 4, 5, 6]
            head = create_linked_list(original_values)
            original_count = count_nodes(head)
            
            result = func(head)
            result_count = count_nodes(result)
            
            assert result_count == original_count
    
    # Performance tests
    def test_performance_large_list(self):
        """Test performance with large linked list"""
        # Use smaller size for recursive to avoid stack overflow
        test_cases = [
            (reverse_list, 5000),  # Iterative can handle full constraint
            (reverse_list_recursive, 500),  # Recursive limited by stack
            (reverse_list_stack, 5000)  # Stack approach can handle full constraint
        ]
        
        for func, size in test_cases:
            values = list(range(size))
            head = create_linked_list(values)
            
            start_time = time.time()
            result = func(head)
            end_time = time.time()
            
            # Should complete in reasonable time
            assert end_time - start_time < 1.0, f"{func.__name__} took too long"
            
            # Verify correctness
            result_list = linked_list_to_list(result)
            assert len(result_list) == size
            assert result_list == list(reversed(values))
    
    def test_performance_multiple_operations(self):
        """Test performance of multiple reverse operations"""
        for func in self.functions:
            operations = []
            for i in range(100):
                head = create_linked_list([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
                start_time = time.time()
                func(head)
                end_time = time.time()
                operations.append(end_time - start_time)
            
            # Average operation should be very fast
            avg_time = sum(operations) / len(operations)
            assert avg_time < 0.01, f"{func.__name__} average time too slow"
    
    # Memory efficiency tests
    def test_memory_efficiency_iterative(self):
        """Test memory efficiency of iterative approach"""
        gc.collect()
        initial_objects = len(gc.get_objects())
        
        head = create_linked_list([1, 2, 3, 4, 5])
        result = reverse_list(head)
        
        gc.collect()
        final_objects = len(gc.get_objects())
        
        # Should not create many new objects
        assert final_objects - initial_objects < 20
    
    def test_space_complexity_iterative_vs_recursive(self):
        """Test space complexity difference between approaches"""
        # Use smaller size for recursive to avoid stack overflow
        values = list(range(500))
        
        # Test iterative (should use O(1) space)
        head1 = create_linked_list(values)
        result1 = reverse_list(head1)
        assert linked_list_to_list(result1) == list(reversed(values))
        
        # Test recursive (uses O(n) space but limited by stack)
        head2 = create_linked_list(values)
        result2 = reverse_list_recursive(head2)
        assert linked_list_to_list(result2) == list(reversed(values))
        
        # Test stack approach
        head3 = create_linked_list(values)
        result3 = reverse_list_stack(head3)
        assert linked_list_to_list(result3) == list(reversed(values))
    
    # Error handling and edge cases
    def test_handles_none_input(self):
        """Test handling of None input"""
        for func in self.functions:
            result = func(None)
            assert result is None
    
    def test_single_node_edge_case(self):
        """Test single node as edge case"""
        for func in self.functions:
            head = ListNode(42)
            result = func(head)
            assert result.val == 42
            assert result.next is None
    
    # Stress tests
    def test_alternating_pattern(self):
        """Test with alternating value pattern"""
        for func in self.functions:
            values = [1, -1, 2, -2, 3, -3]
            head = create_linked_list(values)
            result = func(head)
            assert linked_list_to_list(result) == [-3, 3, -2, 2, -1, 1]
    
    def test_ascending_sequence(self):
        """Test with ascending sequence"""
        for func in self.functions:
            values = list(range(1, 11))
            head = create_linked_list(values)
            result = func(head)
            assert linked_list_to_list(result) == list(range(10, 0, -1))
    
    def test_descending_sequence(self):
        """Test with descending sequence"""
        for func in self.functions:
            values = list(range(10, 0, -1))
            head = create_linked_list(values)
            result = func(head)
            assert linked_list_to_list(result) == list(range(1, 11))
    
    def test_palindrome_sequence(self):
        """Test with palindromic sequence"""
        for func in self.functions:
            values = [1, 2, 3, 2, 1]
            head = create_linked_list(values)
            result = func(head)
            assert linked_list_to_list(result) == [1, 2, 3, 2, 1]
    
    # Function-specific tests
    def test_iterative_approach_specific(self):
        """Test specific behavior of iterative approach"""
        head = create_linked_list([1, 2, 3])
        original_head = head
        result = reverse_list(head)
        
        # Original head should now be the tail
        assert original_head.next is None
        assert result.val == 3
    
    def test_recursive_approach_specific(self):
        """Test specific behavior of recursive approach"""
        head = create_linked_list([1, 2, 3])
        result = reverse_list_recursive(head)
        
        # Should return correct head
        assert result.val == 3
        assert linked_list_to_list(result) == [3, 2, 1]
    
    def test_stack_approach_specific(self):
        """Test specific behavior of stack approach"""
        head = create_linked_list([1, 2, 3])
        result = reverse_list_stack(head)
        
        # Should return correct head
        assert result.val == 3
        assert linked_list_to_list(result) == [3, 2, 1]
    
    # Comprehensive pattern tests
    def test_various_lengths(self):
        """Test various list lengths"""
        for length in [0, 1, 2, 3, 5, 10, 50, 100]:
            values = list(range(length))
            expected = list(reversed(values)) if values else []
            
            for func in self.functions:
                head = create_linked_list(values)
                result = func(head)
                actual = linked_list_to_list(result)
                assert actual == expected, f"Failed for length {length} with {func.__name__}"
    
    def test_duplicate_values_patterns(self):
        """Test various duplicate value patterns"""
        test_cases = [
            [1, 1, 1, 1],
            [1, 2, 1, 2],
            [1, 1, 2, 2, 3, 3],
            [5, 5, 4, 4, 3, 3, 2, 2, 1, 1]
        ]
        
        for values in test_cases:
            expected = list(reversed(values))
            for func in self.functions:
                head = create_linked_list(values)
                result = func(head)
                assert linked_list_to_list(result) == expected
    
    def test_extreme_values(self):
        """Test with extreme values within constraints"""
        extreme_cases = [
            [-5000, -4999, 4999, 5000],
            [5000, -5000],
            [-5000, 0, 5000],
            [0, 0, 0, 0, 0]
        ]
        
        for values in extreme_cases:
            expected = list(reversed(values))
            for func in self.functions:
                head = create_linked_list(values)
                result = func(head)
                assert linked_list_to_list(result) == expected
    
    # Regression tests
    def test_no_memory_leaks(self):
        """Test for memory leaks in repeated operations"""
        for func in self.functions:
            initial_count = count_nodes(create_linked_list([1, 2, 3, 4, 5]))
            
            for _ in range(10):
                head = create_linked_list([1, 2, 3, 4, 5])
                result = func(head)
                final_count = count_nodes(result)
                assert final_count == initial_count
    
    def test_function_isolation(self):
        """Test that functions don't interfere with each other"""
        original_values = [1, 2, 3, 4, 5]
        
        # Test each function with fresh data
        results = []
        for func in self.functions:
            head = create_linked_list(original_values)
            result = func(head)
            results.append(linked_list_to_list(result))
        
        # All should produce same result
        expected = [5, 4, 3, 2, 1]
        for result in results:
            assert result == expected
    
    def test_idempotent_double_reverse(self):
        """Test that reversing twice returns original"""
        original_values = [1, 2, 3, 4, 5]
        
        for func in self.functions:
            # First reverse
            head1 = create_linked_list(original_values)
            reversed_once = func(head1)
            
            # Second reverse
            reversed_twice = func(reversed_once)
            final_result = linked_list_to_list(reversed_twice)
            
            assert final_result == original_values