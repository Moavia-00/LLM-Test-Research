import pytest
import time
from leetcode_problems.swap_nodes_in_pairs import Solution, ListNode


class TestSwapNodesInPairs:
    """Comprehensive test suite for the swapPairs method."""
    
    def setup_method(self):
        """Setup method to initialize Solution instance for each test."""
        self.solution = Solution()
    
    def create_linked_list(self, values):
        """Helper method to create a linked list from a list of values."""
        if not values:
            return None
        
        head = ListNode(values[0])
        current = head
        for val in values[1:]:
            current.next = ListNode(val)
            current = current.next
        return head
    
    def linked_list_to_list(self, head):
        """Helper method to convert linked list to Python list for easy comparison."""
        result = []
        current = head
        while current:
            result.append(current.val)
            current = current.next
        return result
    
    def get_list_length(self, head):
        """Helper method to get the length of a linked list."""
        length = 0
        current = head
        while current:
            length += 1
            current = current.next
        return length
    
    # Basic functionality tests
    def test_swap_pairs_empty_list(self):
        """Test empty linked list."""
        head = None
        result = self.solution.swapPairs(head)
        assert result is None
    
    def test_swap_pairs_single_node(self):
        """Test single node linked list."""
        head = ListNode(1)
        result = self.solution.swapPairs(head)
        assert result.val == 1
        assert result.next is None
    
    def test_swap_pairs_two_nodes(self):
        """Test two nodes linked list."""
        head = self.create_linked_list([1, 2])
        result = self.solution.swapPairs(head)
        result_list = self.linked_list_to_list(result)
        assert result_list == [2, 1]
    
    def test_swap_pairs_three_nodes(self):
        """Test three nodes linked list."""
        head = self.create_linked_list([1, 2, 3])
        result = self.solution.swapPairs(head)
        result_list = self.linked_list_to_list(result)
        assert result_list == [2, 1, 3]
    
    def test_swap_pairs_four_nodes(self):
        """Test four nodes linked list (two complete pairs)."""
        head = self.create_linked_list([1, 2, 3, 4])
        result = self.solution.swapPairs(head)
        result_list = self.linked_list_to_list(result)
        assert result_list == [2, 1, 4, 3]
    
    def test_swap_pairs_five_nodes(self):
        """Test five nodes linked list (two pairs + one remaining)."""
        head = self.create_linked_list([1, 2, 3, 4, 5])
        result = self.solution.swapPairs(head)
        result_list = self.linked_list_to_list(result)
        assert result_list == [2, 1, 4, 3, 5]
    
    def test_swap_pairs_six_nodes(self):
        """Test six nodes linked list (three complete pairs)."""
        head = self.create_linked_list([1, 2, 3, 4, 5, 6])
        result = self.solution.swapPairs(head)
        result_list = self.linked_list_to_list(result)
        assert result_list == [2, 1, 4, 3, 6, 5]
    
    # Edge cases and boundary conditions
    def test_swap_pairs_negative_values(self):
        """Test with negative values."""
        head = self.create_linked_list([-1, -2, -3, -4])
        result = self.solution.swapPairs(head)
        result_list = self.linked_list_to_list(result)
        assert result_list == [-2, -1, -4, -3]
    
    def test_swap_pairs_mixed_values(self):
        """Test with mixed positive and negative values."""
        head = self.create_linked_list([-1, 2, -3, 4, 5])
        result = self.solution.swapPairs(head)
        result_list = self.linked_list_to_list(result)
        assert result_list == [2, -1, 4, -3, 5]
    
    def test_swap_pairs_zero_values(self):
        """Test with zero values."""
        head = self.create_linked_list([0, 1, 0, 2])
        result = self.solution.swapPairs(head)
        result_list = self.linked_list_to_list(result)
        assert result_list == [1, 0, 2, 0]
    
    def test_swap_pairs_duplicate_values(self):
        """Test with duplicate values."""
        head = self.create_linked_list([1, 1, 2, 2, 3, 3])
        result = self.solution.swapPairs(head)
        result_list = self.linked_list_to_list(result)
        assert result_list == [1, 1, 2, 2, 3, 3]
    
    def test_swap_pairs_all_same_values(self):
        """Test with all identical values."""
        head = self.create_linked_list([5, 5, 5, 5, 5])
        result = self.solution.swapPairs(head)
        result_list = self.linked_list_to_list(result)
        assert result_list == [5, 5, 5, 5, 5]
    
    def test_swap_pairs_large_values(self):
        """Test with large values."""
        head = self.create_linked_list([1000, 2000, 3000, 4000])
        result = self.solution.swapPairs(head)
        result_list = self.linked_list_to_list(result)
        assert result_list == [2000, 1000, 4000, 3000]
    
    # Structure preservation tests
    def test_swap_pairs_preserves_list_structure(self):
        """Test that the linked list structure is preserved."""
        head = self.create_linked_list([1, 2, 3, 4])
        original_length = self.get_list_length(head)
        
        result = self.solution.swapPairs(head)
        result_length = self.get_list_length(result)
        
        assert result_length == original_length
        assert result is head  # Same head node reference
    
    def test_swap_pairs_maintains_node_connections(self):
        """Test that node connections are properly maintained."""
        head = self.create_linked_list([1, 2, 3, 4, 5, 6])
        result = self.solution.swapPairs(head)
        
        # Verify all nodes are properly connected
        current = result
        count = 0
        while current:
            count += 1
            current = current.next
        
        assert count == 6
    
    def test_swap_pairs_no_node_creation(self):
        """Test that no new nodes are created, only values are swapped."""
        original_values = [1, 2, 3, 4]
        head = self.create_linked_list(original_values)
        
        # Store original node references
        nodes = []
        current = head
        while current:
            nodes.append(current)
            current = current.next
        
        result = self.solution.swapPairs(head)
        
        # Verify same nodes exist in same positions
        current = result
        index = 0
        while current:
            assert current is nodes[index]  # Same node object
            current = current.next
            index += 1
    
    # Algorithm correctness tests
    def test_swap_pairs_even_length_lists(self):
        """Test various even-length lists."""
        test_cases = [
            ([1, 2], [2, 1]),
            ([1, 2, 3, 4], [2, 1, 4, 3]),
            ([1, 2, 3, 4, 5, 6], [2, 1, 4, 3, 6, 5]),
            ([1, 2, 3, 4, 5, 6, 7, 8], [2, 1, 4, 3, 6, 5, 8, 7])
        ]
        
        for input_vals, expected in test_cases:
            head = self.create_linked_list(input_vals)
            result = self.solution.swapPairs(head)
            result_list = self.linked_list_to_list(result)
            assert result_list == expected
    
    def test_swap_pairs_odd_length_lists(self):
        """Test various odd-length lists."""
        test_cases = [
            ([1], [1]),
            ([1, 2, 3], [2, 1, 3]),
            ([1, 2, 3, 4, 5], [2, 1, 4, 3, 5]),
            ([1, 2, 3, 4, 5, 6, 7], [2, 1, 4, 3, 6, 5, 7])
        ]
        
        for input_vals, expected in test_cases:
            head = self.create_linked_list(input_vals)
            result = self.solution.swapPairs(head)
            result_list = self.linked_list_to_list(result)
            assert result_list == expected
    
    def test_swap_pairs_pattern_verification(self):
        """Test that swapping follows the correct pattern."""
        head = self.create_linked_list([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
        result = self.solution.swapPairs(head)
        result_list = self.linked_list_to_list(result)
        
        # Verify pattern: (1,2) -> (2,1), (3,4) -> (4,3), etc.
        expected = [2, 1, 4, 3, 6, 5, 8, 7, 10, 9]
        assert result_list == expected
    
    # Performance tests
    def test_swap_pairs_large_list_performance(self):
        """Test performance with large linked list."""
        # Create list with 10000 nodes
        large_values = list(range(1, 10001))
        head = self.create_linked_list(large_values)
        
        start_time = time.time()
        result = self.solution.swapPairs(head)
        end_time = time.time()
        
        # Verify correctness
        result_list = self.linked_list_to_list(result)
        assert len(result_list) == 10000
        
        # Verify first few swaps
        assert result_list[0] == 2
        assert result_list[1] == 1
        assert result_list[2] == 4
        assert result_list[3] == 3
        
        # Should complete quickly
        assert end_time - start_time < 1.0
    
    def test_swap_pairs_linear_time_complexity(self):
        """Test that algorithm runs in O(n) time."""
        sizes = [1000, 2000, 4000]
        times = []
        
        for size in sizes:
            values = list(range(size))
            head = self.create_linked_list(values)
            
            start_time = time.time()
            self.solution.swapPairs(head)
            end_time = time.time()
            
            times.append(end_time - start_time)
        
        # Verify linear growth (allowing for variance)
        if times[0] > 0:
            ratio = times[2] / times[0]
            assert ratio < 10  # Should be roughly 4x, allow some variance
    
    # Return value validation
    def test_swap_pairs_return_type(self):
        """Test that method returns correct type."""
        # Test with non-empty list
        head = self.create_linked_list([1, 2, 3])
        result = self.solution.swapPairs(head)
        assert isinstance(result, ListNode)
        
        # Test with empty list
        result_empty = self.solution.swapPairs(None)
        assert result_empty is None
    
    def test_swap_pairs_returns_head(self):
        """Test that method returns the head of the modified list."""
        head = self.create_linked_list([1, 2, 3, 4])
        original_head = head
        
        result = self.solution.swapPairs(head)
        
        # Should return the same head reference
        assert result is original_head
    
    # Input validation and edge cases
    def test_swap_pairs_none_input(self):
        """Test with None input."""
        result = self.solution.swapPairs(None)
        assert result is None
    
    def test_swap_pairs_single_node_next_none(self):
        """Test single node with next explicitly set to None."""
        head = ListNode(42)
        head.next = None
        
        result = self.solution.swapPairs(head)
        assert result.val == 42
        assert result.next is None
    
    # Comprehensive integration tests
    def test_swap_pairs_comprehensive_validation(self):
        """Comprehensive validation with multiple scenarios."""
        test_scenarios = [
            # (input_values, expected_output)
            ([], None),
            ([1], [1]),
            ([1, 2], [2, 1]),
            ([1, 2, 3], [2, 1, 3]),
            ([1, 2, 3, 4], [2, 1, 4, 3]),
            ([1, 2, 3, 4, 5], [2, 1, 4, 3, 5]),
            ([-1, -2, -3, -4], [-2, -1, -4, -3]),
            ([0, 1, 2, 3], [1, 0, 3, 2])
        ]
        
        for input_vals, expected in test_scenarios:
            if not input_vals:
                result = self.solution.swapPairs(None)
                assert result is None
            else:
                head = self.create_linked_list(input_vals)
                result = self.solution.swapPairs(head)
                result_list = self.linked_list_to_list(result)
                assert result_list == expected
    
    def test_swap_pairs_stress_test(self):
        """Stress test with various list configurations."""
        # Test different lengths
        for length in range(1, 21):
            values = list(range(1, length + 1))
            head = self.create_linked_list(values)
            result = self.solution.swapPairs(head)
            result_list = self.linked_list_to_list(result)
            
            # Verify length is preserved
            assert len(result_list) == length
            
            # Verify swapping pattern
            for i in range(0, length - 1, 2):
                if i + 1 < length:
                    # Pair should be swapped
                    assert result_list[i] == values[i + 1]
                    assert result_list[i + 1] == values[i]
                else:
                    # Odd element should remain in place
                    assert result_list[i] == values[i]
    
    def test_swap_pairs_memory_efficiency(self):
        """Test that algorithm doesn't create unnecessary objects."""
        import gc
        
        # Force garbage collection
        gc.collect()
        initial_objects = len(gc.get_objects())
        
        # Create and process list
        head = self.create_linked_list([1, 2, 3, 4, 5, 6])
        self.solution.swapPairs(head)
        
        # Force garbage collection again
        gc.collect()
        final_objects = len(gc.get_objects())
        
        # Should not create many new objects (allowing some variance for test overhead)
        object_increase = final_objects - initial_objects
        assert object_increase < 50  # Reasonable threshold
    
    def test_swap_pairs_idempotent_operation(self):
        """Test that applying swap twice returns to original state."""
        original_values = [1, 2, 3, 4, 5, 6]
        head = self.create_linked_list(original_values)
        
        # Apply swap twice
        self.solution.swapPairs(head)
        self.solution.swapPairs(head)
        
        result_list = self.linked_list_to_list(head)
        assert result_list == original_values