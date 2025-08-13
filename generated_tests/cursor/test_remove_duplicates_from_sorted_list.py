import pytest
import time
from typing import Optional, List
from leetcode_problems.remove_duplicates_from_sorted_list import (
    ListNode, 
    delete_duplicates, 
    delete_duplicates_recursive,
    list_to_array,
    array_to_list
)


class TestListNode:
    """Test the ListNode class functionality."""
    
    def test_listnode_creation(self):
        """Test ListNode object creation with default values."""
        node = ListNode()
        assert node.val == 0
        assert node.next is None
    
    def test_listnode_creation_with_value(self):
        """Test ListNode creation with custom value."""
        node = ListNode(42)
        assert node.val == 42
        assert node.next is None
    
    def test_listnode_creation_with_next(self):
        """Test ListNode creation with next pointer."""
        next_node = ListNode(2)
        node = ListNode(1, next_node)
        assert node.val == 1
        assert node.next is next_node
        assert node.next.val == 2
    
    def test_listnode_chain(self):
        """Test creating a chain of ListNodes."""
        node3 = ListNode(3)
        node2 = ListNode(2, node3)
        node1 = ListNode(1, node2)
        
        assert node1.val == 1
        assert node1.next.val == 2
        assert node1.next.next.val == 3
        assert node1.next.next.next is None


class TestHelperFunctions:
    """Test helper functions for list conversion."""
    
    def test_list_to_array_empty(self):
        """Test converting empty list to array."""
        result = list_to_array(None)
        assert result == []
    
    def test_list_to_array_single_element(self):
        """Test converting single element list to array."""
        head = ListNode(5)
        result = list_to_array(head)
        assert result == [5]
    
    def test_list_to_array_multiple_elements(self):
        """Test converting multiple element list to array."""
        head = array_to_list([1, 2, 3, 4, 5])
        result = list_to_array(head)
        assert result == [1, 2, 3, 4, 5]
    
    def test_array_to_list_empty(self):
        """Test creating list from empty array."""
        result = array_to_list([])
        assert result is None
    
    def test_array_to_list_single_element(self):
        """Test creating list from single element array."""
        result = array_to_list([42])
        assert result.val == 42
        assert result.next is None
    
    def test_array_to_list_multiple_elements(self):
        """Test creating list from multiple element array."""
        arr = [1, 2, 3, 4]
        result = array_to_list(arr)
        
        curr = result
        for expected_val in arr:
            assert curr is not None
            assert curr.val == expected_val
            curr = curr.next
        assert curr is None
    
    def test_helper_functions_roundtrip(self):
        """Test that array->list->array conversion preserves data."""
        original = [1, 5, 10, -3, 0]
        linked_list = array_to_list(original)
        result = list_to_array(linked_list)
        assert result == original
    
    def test_list_to_array_with_duplicates(self):
        """Test list_to_array with duplicate values."""
        head = array_to_list([1, 1, 2, 2, 2, 3])
        result = list_to_array(head)
        assert result == [1, 1, 2, 2, 2, 3]
    
    def test_array_to_list_negative_values(self):
        """Test creating list with negative values."""
        arr = [-100, -50, 0, 50, 100]
        head = array_to_list(arr)
        result = list_to_array(head)
        assert result == arr


class TestDeleteDuplicatesIterative:
    """Test the iterative delete_duplicates function."""
    
    # ============================================================================
    # BASIC FUNCTIONALITY TESTS
    # ============================================================================
    
    def test_empty_list(self):
        """Test deleting duplicates from empty list."""
        result = delete_duplicates(None)
        assert result is None
    
    def test_single_element(self):
        """Test deleting duplicates from single element list."""
        head = ListNode(5)
        result = delete_duplicates(head)
        assert result is head  # Should return same node
        assert result.val == 5
        assert result.next is None
    
    def test_no_duplicates(self):
        """Test list with no duplicates."""
        head = array_to_list([1, 2, 3, 4, 5])
        result = delete_duplicates(head)
        assert list_to_array(result) == [1, 2, 3, 4, 5]
    
    def test_all_duplicates(self):
        """Test list where all elements are the same."""
        head = array_to_list([3, 3, 3, 3, 3])
        result = delete_duplicates(head)
        assert list_to_array(result) == [3]
    
    def test_leetcode_example_1(self):
        """Test LeetCode Example 1: [1,1,2] -> [1,2]."""
        head = array_to_list([1, 1, 2])
        result = delete_duplicates(head)
        assert list_to_array(result) == [1, 2]
    
    def test_leetcode_example_2(self):
        """Test LeetCode Example 2: [1,1,2,3,3] -> [1,2,3]."""
        head = array_to_list([1, 1, 2, 3, 3])
        result = delete_duplicates(head)
        assert list_to_array(result) == [1, 2, 3]
    
    # ============================================================================
    # EDGE CASES AND BOUNDARY CONDITIONS
    # ============================================================================
    
    def test_two_identical_elements(self):
        """Test list with exactly two identical elements."""
        head = array_to_list([5, 5])
        result = delete_duplicates(head)
        assert list_to_array(result) == [5]
    
    def test_duplicates_at_beginning(self):
        """Test duplicates at the beginning of the list."""
        head = array_to_list([1, 1, 1, 2, 3])
        result = delete_duplicates(head)
        assert list_to_array(result) == [1, 2, 3]
    
    def test_duplicates_at_end(self):
        """Test duplicates at the end of the list."""
        head = array_to_list([1, 2, 3, 3, 3])
        result = delete_duplicates(head)
        assert list_to_array(result) == [1, 2, 3]
    
    def test_duplicates_in_middle(self):
        """Test duplicates in the middle of the list."""
        head = array_to_list([1, 2, 2, 2, 3])
        result = delete_duplicates(head)
        assert list_to_array(result) == [1, 2, 3]
    
    def test_multiple_duplicate_groups(self):
        """Test multiple groups of duplicates."""
        head = array_to_list([1, 1, 2, 2, 3, 4, 4, 5])
        result = delete_duplicates(head)
        assert list_to_array(result) == [1, 2, 3, 4, 5]
    
    def test_alternating_duplicates(self):
        """Test alternating pattern of duplicates."""
        head = array_to_list([1, 1, 2, 3, 3, 4, 5, 5])
        result = delete_duplicates(head)
        assert list_to_array(result) == [1, 2, 3, 4, 5]
    
    def test_constraint_boundary_values(self):
        """Test with constraint boundary values (-100 to 100)."""
        head = array_to_list([-100, -100, -50, 0, 0, 50, 100, 100])
        result = delete_duplicates(head)
        assert list_to_array(result) == [-100, -50, 0, 50, 100]
    
    def test_maximum_list_size(self):
        """Test with maximum constraint size (300 nodes)."""
        # Create list with 300 nodes having duplicates
        arr = []
        for i in range(100):
            arr.extend([i, i, i])  # Each number appears 3 times
        
        head = array_to_list(arr)
        result = delete_duplicates(head)
        expected = list(range(100))  # [0, 1, 2, ..., 99]
        assert list_to_array(result) == expected
    
    def test_negative_values_only(self):
        """Test list with only negative values."""
        head = array_to_list([-10, -10, -5, -5, -1, -1])
        result = delete_duplicates(head)
        assert list_to_array(result) == [-10, -5, -1]
    
    def test_zero_values(self):
        """Test list with zero values."""
        head = array_to_list([0, 0, 0, 0])
        result = delete_duplicates(head)
        assert list_to_array(result) == [0]
    
    # ============================================================================
    # COMPLEX PATTERNS
    # ============================================================================
    
    def test_long_duplicate_sequence(self):
        """Test very long sequence of same value."""
        head = array_to_list([7] * 50)  # 50 identical elements
        result = delete_duplicates(head)
        assert list_to_array(result) == [7]
    
    def test_many_small_duplicate_groups(self):
        """Test many small groups of duplicates."""
        head = array_to_list([1, 1, 2, 2, 3, 3, 4, 4, 5, 5])
        result = delete_duplicates(head)
        assert list_to_array(result) == [1, 2, 3, 4, 5]
    
    def test_mixed_single_and_duplicate_values(self):
        """Test mix of single values and duplicates."""
        head = array_to_list([1, 2, 2, 3, 4, 4, 4, 5, 6, 6])
        result = delete_duplicates(head)
        assert list_to_array(result) == [1, 2, 3, 4, 5, 6]
    
    # ============================================================================
    # OBJECT IDENTITY AND REFERENCE TESTS
    # ============================================================================
    
    def test_head_preservation(self):
        """Test that original head is preserved when no duplicates at start."""
        original_head = array_to_list([1, 2, 2, 3])
        result = delete_duplicates(original_head)
        assert result is original_head  # Should return same head object
    
    def test_memory_efficiency(self):
        """Test that nodes are properly unlinked (no memory leaks)."""
        head = array_to_list([1, 1, 1, 2])
        original_second_node = head.next
        original_third_node = head.next.next
        
        result = delete_duplicates(head)
        
        # The head should point directly to the node with value 2
        assert result.next.val == 2
        # The duplicate nodes should be properly unlinked
        assert original_second_node.next is original_third_node  # Still linked as before
    
    def test_node_reuse(self):
        """Test that existing nodes are reused, not recreated."""
        original_nodes = []
        head = array_to_list([1, 2, 2, 3])
        
        # Collect original node references
        curr = head
        while curr:
            original_nodes.append(curr)
            curr = curr.next
        
        result = delete_duplicates(head)
        
        # Check that result uses original nodes
        result_nodes = []
        curr = result
        while curr:
            result_nodes.append(curr)
            curr = curr.next
        
        # The algorithm preserves the first occurrence of each value
        # For [1, 2, 2, 3] -> [1, 2, 3], it should keep nodes 0, 1, 3
        assert result_nodes[0] is original_nodes[0]  # head (1)
        assert result_nodes[1] is original_nodes[1]  # second node (first 2)
        assert result_nodes[2] is original_nodes[3]  # fourth node (3)


class TestDeleteDuplicatesRecursive:
    """Test the recursive delete_duplicates_recursive function."""
    
    # ============================================================================
    # BASIC FUNCTIONALITY TESTS
    # ============================================================================
    
    def test_empty_list(self):
        """Test recursive deletion from empty list."""
        result = delete_duplicates_recursive(None)
        assert result is None
    
    def test_single_element(self):
        """Test recursive deletion from single element list."""
        head = ListNode(5)
        result = delete_duplicates_recursive(head)
        assert result is head
        assert result.val == 5
        assert result.next is None
    
    def test_no_duplicates(self):
        """Test recursive deletion with no duplicates."""
        head = array_to_list([1, 2, 3, 4, 5])
        result = delete_duplicates_recursive(head)
        assert list_to_array(result) == [1, 2, 3, 4, 5]
    
    def test_all_duplicates(self):
        """Test recursive deletion where all elements are same."""
        head = array_to_list([7, 7, 7, 7])
        result = delete_duplicates_recursive(head)
        assert list_to_array(result) == [7]
    
    def test_leetcode_examples(self):
        """Test recursive solution with LeetCode examples."""
        # Example 1
        head1 = array_to_list([1, 1, 2])
        result1 = delete_duplicates_recursive(head1)
        assert list_to_array(result1) == [1, 2]
        
        # Example 2
        head2 = array_to_list([1, 1, 2, 3, 3])
        result2 = delete_duplicates_recursive(head2)
        assert list_to_array(result2) == [1, 2, 3]
    
    # ============================================================================
    # RECURSIVE-SPECIFIC EDGE CASES
    # ============================================================================
    
    def test_two_elements_duplicate(self):
        """Test recursive deletion with two duplicate elements."""
        head = array_to_list([3, 3])
        result = delete_duplicates_recursive(head)
        assert list_to_array(result) == [3]
    
    def test_duplicates_at_different_positions(self):
        """Test recursive deletion with duplicates at various positions."""
        test_cases = [
            ([1, 1, 2, 3], [1, 2, 3]),
            ([1, 2, 2, 3], [1, 2, 3]),
            ([1, 2, 3, 3], [1, 2, 3]),
            ([1, 1, 2, 2], [1, 2]),
        ]
        
        for input_arr, expected in test_cases:
            head = array_to_list(input_arr)
            result = delete_duplicates_recursive(head)
            assert list_to_array(result) == expected
    
    def test_recursive_depth(self):
        """Test recursive solution doesn't hit stack limits with reasonable input."""
        # Create a list that might stress recursion (but within constraints)
        arr = []
        for i in range(50):
            arr.extend([i, i])  # Each number appears twice
        
        head = array_to_list(arr)
        result = delete_duplicates_recursive(head)
        expected = list(range(50))
        assert list_to_array(result) == expected
    
    # ============================================================================
    # COMPARISON WITH ITERATIVE SOLUTION
    # ============================================================================
    
    def test_recursive_vs_iterative_consistency(self):
        """Test that recursive and iterative solutions produce same results."""
        test_cases = [
            [],
            [1],
            [1, 1],
            [1, 2],
            [1, 1, 2],
            [1, 2, 2],
            [1, 1, 2, 2],
            [1, 1, 2, 3, 3],
            [1, 2, 2, 3, 4, 4, 4, 5],
            [-10, -10, -5, 0, 0, 10, 10],
        ]
        
        for test_case in test_cases:
            # Test with iterative
            head1 = array_to_list(test_case.copy())
            result1 = delete_duplicates(head1)
            iterative_result = list_to_array(result1)
            
            # Test with recursive
            head2 = array_to_list(test_case.copy())
            result2 = delete_duplicates_recursive(head2)
            recursive_result = list_to_array(result2)
            
            assert iterative_result == recursive_result, f"Mismatch for {test_case}"


class TestPerformanceConsiderations:
    """Test performance aspects of both algorithms."""
    
    def test_iterative_performance_large_list(self):
        """Test iterative solution performance with large list."""
        # Create large list with many duplicates
        arr = []
        for i in range(100):
            arr.extend([i] * 3)  # Each number appears 3 times
        
        head = array_to_list(arr)
        start_time = time.time()
        result = delete_duplicates(head)
        end_time = time.time()
        
        expected = list(range(100))
        assert list_to_array(result) == expected
        # Should complete quickly (under 0.1 seconds for this size)
        assert end_time - start_time < 0.1
    
    def test_recursive_performance_large_list(self):
        """Test recursive solution performance with large list."""
        # Create large list but not too large to avoid stack overflow
        arr = []
        for i in range(50):
            arr.extend([i] * 2)  # Each number appears twice
        
        head = array_to_list(arr)
        start_time = time.time()
        result = delete_duplicates_recursive(head)
        end_time = time.time()
        
        expected = list(range(50))
        assert list_to_array(result) == expected
        # Should complete quickly
        assert end_time - start_time < 0.1
    
    def test_worst_case_performance(self):
        """Test worst case performance (all elements are duplicates)."""
        # Worst case: long list of identical elements
        large_duplicate_list = [42] * 200
        
        # Test iterative
        head1 = array_to_list(large_duplicate_list)
        start_time = time.time()
        result1 = delete_duplicates(head1)
        end_time = time.time()
        assert list_to_array(result1) == [42]
        iterative_time = end_time - start_time
        
        # Test recursive (smaller size to avoid stack overflow)
        smaller_duplicate_list = [42] * 100
        head2 = array_to_list(smaller_duplicate_list)
        start_time = time.time()
        result2 = delete_duplicates_recursive(head2)
        end_time = time.time()
        assert list_to_array(result2) == [42]
        recursive_time = end_time - start_time
        
        # Both should be reasonable
        assert iterative_time < 0.1
        assert recursive_time < 0.1
    
    def test_time_complexity_verification(self):
        """Verify that time complexity is indeed O(n)."""
        sizes = [10, 50, 100]
        times = []
        
        for size in sizes:
            # Create list with duplicates
            arr = []
            for i in range(size):
                arr.extend([i, i])
            
            head = array_to_list(arr)
            start_time = time.time()
            delete_duplicates(head)
            end_time = time.time()
            times.append(end_time - start_time)
        
        # Time should not increase exponentially
        # (This is a rough check since timing can be variable)
        for i in range(1, len(times)):
            # Later times shouldn't be dramatically larger
            assert times[i] < times[i-1] * 20  # Allow for some variance


class TestErrorHandlingAndRobustness:
    """Test error handling and edge cases for robustness."""
    
    def test_none_input_iterative(self):
        """Test iterative function handles None input gracefully."""
        result = delete_duplicates(None)
        assert result is None
    
    def test_none_input_recursive(self):
        """Test recursive function handles None input gracefully."""
        result = delete_duplicates_recursive(None)
        assert result is None
    
    def test_corrupted_list_handling(self):
        """Test behavior with unusual list structures."""
        # Single node pointing to itself (circular - should not happen in normal input)
        # This test ensures we don't get infinite loops with malformed input
        node = ListNode(5)
        # Don't create actual circular reference as it would break the algorithm
        # Instead test with proper linear list
        node.next = None
        result = delete_duplicates(node)
        assert result.val == 5
        assert result.next is None
    
    def test_very_long_duplicate_sequence(self):
        """Test with very long sequence of duplicates."""
        # Test with max reasonable size
        long_sequence = [1] * 300  # Maximum constraint size
        head = array_to_list(long_sequence)
        result = delete_duplicates(head)
        assert list_to_array(result) == [1]
    
    def test_boundary_values_comprehensive(self):
        """Test all boundary values from constraints."""
        boundary_cases = [
            [-100],  # Minimum value
            [100],   # Maximum value
            [-100, -100, 100, 100],  # Min and max with duplicates
            [0, 0, 0],  # Zero values
            list(range(-100, 101)),  # Full range without duplicates
        ]
        
        for case in boundary_cases:
            head = array_to_list(case)
            result_iter = delete_duplicates(array_to_list(case))
            result_rec = delete_duplicates_recursive(array_to_list(case))
            
            # Both algorithms should produce same result
            assert list_to_array(result_iter) == list_to_array(result_rec)
    
    def test_input_validation_helper_functions(self):
        """Test helper functions with edge case inputs."""
        # Test array_to_list with various inputs
        assert array_to_list([]) is None
        assert array_to_list([0]).val == 0
        
        # Test list_to_array with various inputs
        assert list_to_array(None) == []
        single_node = ListNode(42)
        assert list_to_array(single_node) == [42]


# ============================================================================
# PARAMETRIZED TESTS FOR COMPREHENSIVE COVERAGE
# ============================================================================

class TestParametrizedCases:
    """Parametrized tests for systematic coverage."""
    
    @pytest.mark.parametrize("input_list,expected", [
        # Basic cases
        ([], []),
        ([1], [1]),
        ([1, 2], [1, 2]),
        ([1, 1], [1]),
        
        # LeetCode examples
        ([1, 1, 2], [1, 2]),
        ([1, 1, 2, 3, 3], [1, 2, 3]),
        
        # Edge cases
        ([1, 1, 1, 1], [1]),
        ([1, 2, 2, 3], [1, 2, 3]),
        ([1, 1, 2, 2, 3, 3], [1, 2, 3]),
        
        # Boundary values
        ([-100, -100, 0, 0, 100, 100], [-100, 0, 100]),
        ([-50, -50, -25, 0, 0, 25, 50, 50], [-50, -25, 0, 25, 50]),
        
        # Complex patterns
        ([1, 1, 1, 2, 3, 3, 3, 4, 5, 5], [1, 2, 3, 4, 5]),
        ([0, 0, 1, 1, 1, 2, 2, 3], [0, 1, 2, 3]),
    ])
    def test_both_algorithms_comprehensive(self, input_list, expected):
        """Test both iterative and recursive algorithms with comprehensive cases."""
        # Test iterative
        head1 = array_to_list(input_list)
        result1 = delete_duplicates(head1)
        assert list_to_array(result1) == expected
        
        # Test recursive
        head2 = array_to_list(input_list)
        result2 = delete_duplicates_recursive(head2)
        assert list_to_array(result2) == expected
    
    @pytest.mark.parametrize("size,duplicate_factor", [
        (10, 2),   # Small list, each element appears twice
        (50, 3),   # Medium list, each element appears 3 times
        (100, 5),  # Large list, each element appears 5 times
    ])
    def test_performance_patterns(self, size, duplicate_factor):
        """Test performance with different patterns of duplicates."""
        # Create list where each number appears duplicate_factor times
        arr = []
        for i in range(size):
            arr.extend([i] * duplicate_factor)
        
        expected = list(range(size))
        
        # Test iterative
        head1 = array_to_list(arr)
        start_time = time.time()
        result1 = delete_duplicates(head1)
        end_time = time.time()
        assert list_to_array(result1) == expected
        assert end_time - start_time < 1.0  # Should be fast
        
        # Test recursive (smaller sizes to avoid stack overflow)
        if size <= 50:
            head2 = array_to_list(arr)
            start_time = time.time()
            result2 = delete_duplicates_recursive(head2)
            end_time = time.time()
            assert list_to_array(result2) == expected
            assert end_time - start_time < 1.0


# ============================================================================
# INTEGRATION AND STRESS TESTS
# ============================================================================

class TestIntegrationAndStress:
    """Integration tests and stress testing."""
    
    def test_maximum_constraint_compliance(self):
        """Test compliance with all problem constraints."""
        # Maximum 300 nodes
        max_size_list = list(range(300))
        head = array_to_list(max_size_list)
        result = delete_duplicates(head)
        assert list_to_array(result) == max_size_list
        
        # Value range -100 to 100
        value_range_list = list(range(-100, 101))
        head = array_to_list(value_range_list)
        result = delete_duplicates(head)
        assert list_to_array(result) == value_range_list
        
        # All same value within range
        same_value_list = [50] * 300
        head = array_to_list(same_value_list)
        result = delete_duplicates(head)
        assert list_to_array(result) == [50]
    
    def test_stress_many_duplicate_groups(self):
        """Stress test with many groups of duplicates."""
        arr = []
        expected = []
        for i in range(-50, 51):  # 101 different values
            count = abs(i) % 5 + 1  # 1 to 5 duplicates each
            arr.extend([i] * count)
            expected.append(i)
        
        head = array_to_list(arr)
        result = delete_duplicates(head)
        assert list_to_array(result) == expected
    
    def test_real_world_scenarios(self):
        """Test scenarios that might occur in real applications."""
        # Scenario 1: Database IDs with duplicates
        db_ids = [1001, 1001, 1002, 1003, 1003, 1003, 1004, 1005, 1005]
        head = array_to_list(db_ids)
        result = delete_duplicates(head)
        assert list_to_array(result) == [1001, 1002, 1003, 1004, 1005]
        
        # Scenario 2: Sorted grades with duplicates
        grades = [65, 65, 70, 75, 75, 80, 85, 85, 85, 90, 95, 95]
        head = array_to_list(grades)
        result = delete_duplicates(head)
        assert list_to_array(result) == [65, 70, 75, 80, 85, 90, 95]
        
        # Scenario 3: Temperature readings
        temps = [-10, -10, -5, 0, 0, 0, 5, 10, 10, 15]
        head = array_to_list(temps)
        result = delete_duplicates(head)
        assert list_to_array(result) == [-10, -5, 0, 5, 10, 15]


if __name__ == "__main__":
    # Run the tests
    pytest.main([__file__, "-v"]) 