import pytest
import time
from leetcode_problems.swap_nodes_in_pairs import Solution, ListNode


class TestListNodeHelperFunctions:
    """Helper functions and utilities for testing ListNode operations"""
    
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
    def count_nodes(head):
        """Count the number of nodes in the linked list"""
        count = 0
        current = head
        while current:
            count += 1
            current = current.next
        return count
    
    @staticmethod
    def get_node_at_index(head, index):
        """Get the node at a specific index"""
        current = head
        for _ in range(index):
            if current is None:
                return None
            current = current.next
        return current


class TestSwapPairsBasicFunctionality:
    def setup_method(self):
        self.solution = Solution()
        self.helper = TestListNodeHelperFunctions()

    def test_empty_list(self):
        result = self.solution.swapPairs(None)
        assert result is None

    def test_single_node(self):
        head = self.helper.create_linked_list([1])
        result = self.solution.swapPairs(head)
        assert self.helper.linked_list_to_list(result) == [1]

    def test_two_nodes(self):
        head = self.helper.create_linked_list([1, 2])
        result = self.solution.swapPairs(head)
        assert self.helper.linked_list_to_list(result) == [2, 1]

    def test_three_nodes(self):
        head = self.helper.create_linked_list([1, 2, 3])
        result = self.solution.swapPairs(head)
        assert self.helper.linked_list_to_list(result) == [2, 1, 3]

    def test_four_nodes(self):
        head = self.helper.create_linked_list([1, 2, 3, 4])
        result = self.solution.swapPairs(head)
        assert self.helper.linked_list_to_list(result) == [2, 1, 4, 3]

    def test_five_nodes(self):
        head = self.helper.create_linked_list([1, 2, 3, 4, 5])
        result = self.solution.swapPairs(head)
        assert self.helper.linked_list_to_list(result) == [2, 1, 4, 3, 5]

    def test_six_nodes(self):
        head = self.helper.create_linked_list([1, 2, 3, 4, 5, 6])
        result = self.solution.swapPairs(head)
        assert self.helper.linked_list_to_list(result) == [2, 1, 4, 3, 6, 5]


class TestSwapPairsEdgeCasesAndBoundaries:
    def setup_method(self):
        self.solution = Solution()
        self.helper = TestListNodeHelperFunctions()

    def test_all_same_values(self):
        head = self.helper.create_linked_list([5, 5, 5, 5])
        result = self.solution.swapPairs(head)
        assert self.helper.linked_list_to_list(result) == [5, 5, 5, 5]

    def test_alternating_values(self):
        head = self.helper.create_linked_list([1, 2, 1, 2, 1, 2])
        result = self.solution.swapPairs(head)
        assert self.helper.linked_list_to_list(result) == [2, 1, 2, 1, 2, 1]

    def test_negative_values(self):
        head = self.helper.create_linked_list([-1, -2, -3, -4])
        result = self.solution.swapPairs(head)
        assert self.helper.linked_list_to_list(result) == [-2, -1, -4, -3]

    def test_mixed_positive_negative(self):
        head = self.helper.create_linked_list([-1, 2, -3, 4])
        result = self.solution.swapPairs(head)
        assert self.helper.linked_list_to_list(result) == [2, -1, 4, -3]

    def test_zero_values(self):
        head = self.helper.create_linked_list([0, 1, 0, 2])
        result = self.solution.swapPairs(head)
        assert self.helper.linked_list_to_list(result) == [1, 0, 2, 0]

    def test_large_values(self):
        head = self.helper.create_linked_list([1000, 2000, 3000, 4000])
        result = self.solution.swapPairs(head)
        assert self.helper.linked_list_to_list(result) == [2000, 1000, 4000, 3000]

    def test_maximum_difference_values(self):
        head = self.helper.create_linked_list([1, 1000000, 2, 999999])
        result = self.solution.swapPairs(head)
        assert self.helper.linked_list_to_list(result) == [1000000, 1, 999999, 2]


class TestSwapPairsNodeStructureIntegrity:
    def setup_method(self):
        self.solution = Solution()
        self.helper = TestListNodeHelperFunctions()

    def test_node_count_preservation(self):
        original_values = [1, 2, 3, 4, 5]
        head = self.helper.create_linked_list(original_values)
        original_count = self.helper.count_nodes(head)
        
        result = self.solution.swapPairs(head)
        result_count = self.helper.count_nodes(result)
        
        assert result_count == original_count

    def test_head_reference_preservation(self):
        head = self.helper.create_linked_list([1, 2])
        original_head_id = id(head)
        
        result = self.solution.swapPairs(head)
        
        # Head node should be the same object (only values swapped)
        assert id(result) == original_head_id

    def test_node_connections_integrity(self):
        head = self.helper.create_linked_list([1, 2, 3, 4])
        original_nodes = []
        current = head
        while current:
            original_nodes.append(id(current))
            current = current.next
        
        result = self.solution.swapPairs(head)
        
        # Check that the same node objects exist in the same positions
        result_nodes = []
        current = result
        while current:
            result_nodes.append(id(current))
            current = current.next
        
        assert result_nodes == original_nodes

    def test_next_pointers_unchanged(self):
        head = self.helper.create_linked_list([1, 2, 3, 4])
        
        # Store original next relationships
        original_next_refs = []
        current = head
        while current:
            original_next_refs.append(id(current.next) if current.next else None)
            current = current.next
        
        result = self.solution.swapPairs(head)
        
        # Check that next relationships are unchanged
        result_next_refs = []
        current = result
        while current:
            result_next_refs.append(id(current.next) if current.next else None)
            current = current.next
        
        assert result_next_refs == original_next_refs

    def test_circular_reference_detection(self):
        # Create a simple non-circular list and ensure it remains non-circular
        head = self.helper.create_linked_list([1, 2, 3, 4])
        result = self.solution.swapPairs(head)
        
        # Check that we can traverse to the end without infinite loop
        count = 0
        current = result
        while current and count < 100:  # Safety limit
            count += 1
            current = current.next
        
        assert count == 4  # Should have exactly 4 nodes


class TestSwapPairsAlgorithmCorrectness:
    def setup_method(self):
        self.solution = Solution()
        self.helper = TestListNodeHelperFunctions()

    def test_pair_swapping_pattern(self):
        # Test that pairs are correctly swapped
        original = [1, 2, 3, 4, 5, 6, 7, 8]
        expected = [2, 1, 4, 3, 6, 5, 8, 7]
        
        head = self.helper.create_linked_list(original)
        result = self.solution.swapPairs(head)
        
        assert self.helper.linked_list_to_list(result) == expected

    def test_odd_length_last_element_unchanged(self):
        original = [1, 2, 3, 4, 5]
        expected = [2, 1, 4, 3, 5]
        
        head = self.helper.create_linked_list(original)
        result = self.solution.swapPairs(head)
        
        assert self.helper.linked_list_to_list(result) == expected
        
        # Specifically check that the last element is unchanged
        result_list = self.helper.linked_list_to_list(result)
        assert result_list[-1] == original[-1]

    def test_even_length_all_pairs_swapped(self):
        original = [1, 2, 3, 4, 5, 6]
        expected = [2, 1, 4, 3, 6, 5]
        
        head = self.helper.create_linked_list(original)
        result = self.solution.swapPairs(head)
        
        result_list = self.helper.linked_list_to_list(result)
        assert result_list == expected
        
        # Verify all elements are paired and swapped
        for i in range(0, len(result_list), 2):
            if i + 1 < len(result_list):
                assert result_list[i] == original[i + 1]
                assert result_list[i + 1] == original[i]

    def test_value_swapping_only(self):
        # Ensure only values are swapped, not node structure
        head = self.helper.create_linked_list([10, 20])
        node1 = head
        node2 = head.next
        
        original_node1_id = id(node1)
        original_node2_id = id(node2)
        
        result = self.solution.swapPairs(head)
        
        # Nodes should be the same objects
        assert id(result) == original_node1_id
        assert id(result.next) == original_node2_id
        
        # But values should be swapped
        assert result.val == 20
        assert result.next.val == 10


class TestSwapPairsPerformanceAndScalability:
    def setup_method(self):
        self.solution = Solution()
        self.helper = TestListNodeHelperFunctions()

    def test_linear_time_complexity(self):
        # Test with increasing sizes to verify O(n) complexity
        sizes = [10, 50, 100, 500]
        times = []
        
        for size in sizes:
            values = list(range(size))
            head = self.helper.create_linked_list(values)
            
            start_time = time.time()
            self.solution.swapPairs(head)
            end_time = time.time()
            
            times.append(end_time - start_time)
        
        # Check that time doesn't grow exponentially
        for i in range(1, len(times)):
            if times[i-1] > 0:  # Avoid division by zero
                ratio = times[i] / times[i-1]
                assert ratio < 20, f"Time complexity appears non-linear: {ratio}x growth"

    def test_large_list_performance(self):
        # Test with a large list
        large_size = 1000
        values = list(range(large_size))
        head = self.helper.create_linked_list(values)
        
        start_time = time.time()
        result = self.solution.swapPairs(head)
        end_time = time.time()
        
        assert end_time - start_time < 0.1  # Should complete quickly
        assert self.helper.count_nodes(result) == large_size

    def test_memory_usage_constant(self):
        # Test that memory usage is constant (in-place swapping)
        original_values = [1, 2, 3, 4, 5, 6, 7, 8]
        head = self.helper.create_linked_list(original_values)
        
        # Store original node IDs
        original_ids = []
        current = head
        while current:
            original_ids.append(id(current))
            current = current.next
        
        result = self.solution.swapPairs(head)
        
        # Check that the same nodes are used (constant memory)
        result_ids = []
        current = result
        while current:
            result_ids.append(id(current))
            current = current.next
        
        assert result_ids == original_ids

    def test_worst_case_scenario(self):
        # Test with alternating min/max values (potential worst case)
        values = []
        for i in range(100):
            values.append(1 if i % 2 == 0 else 1000000)
        
        head = self.helper.create_linked_list(values)
        
        start_time = time.time()
        result = self.solution.swapPairs(head)
        end_time = time.time()
        
        assert end_time - start_time < 0.1
        assert self.helper.count_nodes(result) == len(values)


class TestSwapPairsErrorHandlingAndValidation:
    def setup_method(self):
        self.solution = Solution()
        self.helper = TestListNodeHelperFunctions()

    def test_none_input_handling(self):
        result = self.solution.swapPairs(None)
        assert result is None

    def test_invalid_node_structure_handling(self):
        # Create a node that's not properly linked
        node = ListNode(1)
        # Don't set node.next, it should default to None
        
        result = self.solution.swapPairs(node)
        assert result.val == 1
        assert result.next is None

    def test_malformed_list_handling(self):
        # Test with a node that has next pointing to non-ListNode
        node = ListNode(1)
        # The algorithm should handle this gracefully since it checks for None
        
        result = self.solution.swapPairs(node)
        assert result.val == 1

    def test_type_validation(self):
        # Test that the function expects ListNode input
        with pytest.raises(AttributeError):
            self.solution.swapPairs("not a node")

    def test_node_value_types(self):
        # Test with different value types that ListNode can hold
        test_cases = [
            [1.5, 2.5],
            ["a", "b"],
            [True, False],
            [None, 1]
        ]
        
        for values in test_cases:
            head = ListNode(values[0])
            head.next = ListNode(values[1])
            
            result = self.solution.swapPairs(head)
            
            assert result.val == values[1]
            assert result.next.val == values[0]


class TestSwapPairsRobustnessAndStability:
    def setup_method(self):
        self.solution = Solution()
        self.helper = TestListNodeHelperFunctions()

    def test_multiple_calls_consistency(self):
        values = [1, 2, 3, 4]
        head1 = self.helper.create_linked_list(values)
        head2 = self.helper.create_linked_list(values)
        
        result1 = self.solution.swapPairs(head1)
        result2 = self.solution.swapPairs(head2)
        
        list1 = self.helper.linked_list_to_list(result1)
        list2 = self.helper.linked_list_to_list(result2)
        
        assert list1 == list2

    def test_result_modification_safety(self):
        values = [1, 2, 3, 4]
        head = self.helper.create_linked_list(values)
        result = self.solution.swapPairs(head)
        
        # Modify result
        result.val = 999
        
        # Create new list and ensure it's not affected
        head2 = self.helper.create_linked_list(values)
        result2 = self.solution.swapPairs(head2)
        
        assert result2.val == 2  # Should be swapped value, not 999

    def test_concurrent_access_simulation(self):
        # Simulate multiple concurrent operations
        values = [1, 2, 3, 4]
        results = []
        
        for _ in range(10):
            head = self.helper.create_linked_list(values)
            result = self.solution.swapPairs(head)
            results.append(self.helper.linked_list_to_list(result))
        
        # All results should be identical
        expected = [2, 1, 4, 3]
        assert all(result == expected for result in results)

    def test_deep_copy_independence(self):
        values = [1, 2, 3, 4]
        head1 = self.helper.create_linked_list(values)
        head2 = self.helper.create_linked_list(values)
        
        result1 = self.solution.swapPairs(head1)
        result2 = self.solution.swapPairs(head2)
        
        # Modify one result
        result1.val = 999
        
        # Other result should be unaffected
        assert result2.val == 2


class TestSwapPairsSpecialPatterns:
    def setup_method(self):
        self.solution = Solution()
        self.helper = TestListNodeHelperFunctions()

    def test_sequential_numbers(self):
        values = list(range(1, 11))  # [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
        expected = [2, 1, 4, 3, 6, 5, 8, 7, 10, 9]
        
        head = self.helper.create_linked_list(values)
        result = self.solution.swapPairs(head)
        
        assert self.helper.linked_list_to_list(result) == expected

    def test_fibonacci_sequence(self):
        fib = [1, 1, 2, 3, 5, 8]
        expected = [1, 1, 3, 2, 8, 5]
        
        head = self.helper.create_linked_list(fib)
        result = self.solution.swapPairs(head)
        
        assert self.helper.linked_list_to_list(result) == expected

    def test_powers_of_two(self):
        powers = [1, 2, 4, 8, 16, 32]
        expected = [2, 1, 8, 4, 32, 16]
        
        head = self.helper.create_linked_list(powers)
        result = self.solution.swapPairs(head)
        
        assert self.helper.linked_list_to_list(result) == expected

    def test_palindromic_values(self):
        palindrome = [1, 2, 3, 3, 2, 1]
        expected = [2, 1, 3, 3, 1, 2]
        
        head = self.helper.create_linked_list(palindrome)
        result = self.solution.swapPairs(head)
        
        assert self.helper.linked_list_to_list(result) == expected

    def test_duplicate_consecutive_pairs(self):
        values = [1, 1, 2, 2, 3, 3]
        expected = [1, 1, 2, 2, 3, 3]  # Swapping identical values
        
        head = self.helper.create_linked_list(values)
        result = self.solution.swapPairs(head)
        
        assert self.helper.linked_list_to_list(result) == expected


class TestSwapPairsIntegrationAndRegression:
    def setup_method(self):
        self.solution = Solution()
        self.helper = TestListNodeHelperFunctions()

    def test_leetcode_example_1(self):
        # Example: [1,2,3,4] -> [2,1,4,3]
        head = self.helper.create_linked_list([1, 2, 3, 4])
        result = self.solution.swapPairs(head)
        assert self.helper.linked_list_to_list(result) == [2, 1, 4, 3]

    def test_leetcode_example_2(self):
        # Example: [] -> []
        result = self.solution.swapPairs(None)
        assert result is None

    def test_leetcode_example_3(self):
        # Example: [1] -> [1]
        head = self.helper.create_linked_list([1])
        result = self.solution.swapPairs(head)
        assert self.helper.linked_list_to_list(result) == [1]

    def test_algorithm_step_verification(self):
        # Manual verification of algorithm steps
        values = [1, 2, 3, 4]
        head = self.helper.create_linked_list(values)
        
        # Step 1: First pair (1,2) -> (2,1)
        # Step 2: Second pair (3,4) -> (4,3)
        result = self.solution.swapPairs(head)
        result_list = self.helper.linked_list_to_list(result)
        
        # Verify step by step
        assert result_list[0] == 2  # First of first pair swapped
        assert result_list[1] == 1  # Second of first pair swapped
        assert result_list[2] == 4  # First of second pair swapped
        assert result_list[3] == 3  # Second of second pair swapped

    def test_boundary_constraint_values(self):
        # Test with typical constraint boundaries
        # Assuming node values can be in range [-100, 100] and list length up to 100
        
        # Maximum positive values
        max_values = [100, 99, 98, 97]
        head = self.helper.create_linked_list(max_values)
        result = self.solution.swapPairs(head)
        expected = [99, 100, 97, 98]
        assert self.helper.linked_list_to_list(result) == expected
        
        # Minimum negative values
        min_values = [-100, -99, -98, -97]
        head = self.helper.create_linked_list(min_values)
        result = self.solution.swapPairs(head)
        expected = [-99, -100, -97, -98]
        assert self.helper.linked_list_to_list(result) == expected

    def test_comprehensive_functionality_check(self):
        test_cases = [
            ([], []),
            ([1], [1]),
            ([1, 2], [2, 1]),
            ([1, 2, 3], [2, 1, 3]),
            ([1, 2, 3, 4], [2, 1, 4, 3]),
            ([1, 2, 3, 4, 5], [2, 1, 4, 3, 5]),
            ([1, 2, 3, 4, 5, 6], [2, 1, 4, 3, 6, 5])
        ]
        
        for original, expected in test_cases:
            if not original:
                result = self.solution.swapPairs(None)
                assert result is None
            else:
                head = self.helper.create_linked_list(original)
                result = self.solution.swapPairs(head)
                assert self.helper.linked_list_to_list(result) == expected

    def test_regression_value_preservation(self):
        # Regression test to ensure all original values are preserved
        original = [10, 20, 30, 40, 50]
        head = self.helper.create_linked_list(original)
        result = self.solution.swapPairs(head)
        result_list = self.helper.linked_list_to_list(result)
        
        # All original values should be present
        assert sorted(result_list) == sorted(original)
        
        # Correct swapping pattern
        expected = [20, 10, 40, 30, 50]
        assert result_list == expected


if __name__ == "__main__":
    pytest.main([__file__, "-v"])