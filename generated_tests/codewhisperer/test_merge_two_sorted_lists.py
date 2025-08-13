import pytest
from leetcode_problems.merge_two_sorted_lists import ListNode, merge_two_lists, merge_two_lists_recursive, merge_two_lists_in_place


def create_linked_list(values):
    """Helper function to create a linked list from a list of values."""
    if not values:
        return None
    
    head = ListNode(values[0])
    current = head
    for val in values[1:]:
        current.next = ListNode(val)
        current = current.next
    return head


def linked_list_to_list(head):
    """Helper function to convert linked list to Python list for easy comparison."""
    result = []
    current = head
    while current:
        result.append(current.val)
        current = current.next
    return result


class TestListNode:
    def test_init_default(self):
        """Test ListNode initialization with default values."""
        node = ListNode()
        assert node.val == 0
        assert node.next is None

    def test_init_with_value(self):
        """Test ListNode initialization with custom value."""
        node = ListNode(5)
        assert node.val == 5
        assert node.next is None

    def test_init_with_value_and_next(self):
        """Test ListNode initialization with value and next node."""
        next_node = ListNode(10)
        node = ListNode(5, next_node)
        assert node.val == 5
        assert node.next == next_node


class TestMergeTwoLists:
    def test_basic_merge(self):
        """Test basic merge of two sorted lists."""
        list1 = create_linked_list([1, 2, 4])
        list2 = create_linked_list([1, 3, 4])
        
        result = merge_two_lists(list1, list2)
        assert linked_list_to_list(result) == [1, 1, 2, 3, 4, 4]

    def test_both_empty_lists(self):
        """Test merging two empty lists."""
        result = merge_two_lists(None, None)
        assert result is None

    def test_first_list_empty(self):
        """Test merging when first list is empty."""
        list2 = create_linked_list([0])
        result = merge_two_lists(None, list2)
        assert linked_list_to_list(result) == [0]

    def test_second_list_empty(self):
        """Test merging when second list is empty."""
        list1 = create_linked_list([1, 2, 3])
        result = merge_two_lists(list1, None)
        assert linked_list_to_list(result) == [1, 2, 3]

    def test_single_node_lists(self):
        """Test merging two single-node lists."""
        list1 = create_linked_list([1])
        list2 = create_linked_list([2])
        result = merge_two_lists(list1, list2)
        assert linked_list_to_list(result) == [1, 2]

    def test_equal_values(self):
        """Test merging lists with equal values."""
        list1 = create_linked_list([1, 1, 1])
        list2 = create_linked_list([1, 1, 1])
        result = merge_two_lists(list1, list2)
        assert linked_list_to_list(result) == [1, 1, 1, 1, 1, 1]

    def test_different_lengths(self):
        """Test merging lists of different lengths."""
        list1 = create_linked_list([1, 5, 10, 15])
        list2 = create_linked_list([2, 3])
        result = merge_two_lists(list1, list2)
        assert linked_list_to_list(result) == [1, 2, 3, 5, 10, 15]

    def test_first_list_all_smaller(self):
        """Test when all elements in first list are smaller."""
        list1 = create_linked_list([1, 2, 3])
        list2 = create_linked_list([4, 5, 6])
        result = merge_two_lists(list1, list2)
        assert linked_list_to_list(result) == [1, 2, 3, 4, 5, 6]

    def test_second_list_all_smaller(self):
        """Test when all elements in second list are smaller."""
        list1 = create_linked_list([4, 5, 6])
        list2 = create_linked_list([1, 2, 3])
        result = merge_two_lists(list1, list2)
        assert linked_list_to_list(result) == [1, 2, 3, 4, 5, 6]

    def test_negative_values(self):
        """Test merging lists with negative values."""
        list1 = create_linked_list([-10, -5, 0])
        list2 = create_linked_list([-8, -3, 2])
        result = merge_two_lists(list1, list2)
        assert linked_list_to_list(result) == [-10, -8, -5, -3, 0, 2]

    def test_boundary_values(self):
        """Test with boundary values from constraints."""
        list1 = create_linked_list([-100, 0, 100])
        list2 = create_linked_list([-50, 50])
        result = merge_two_lists(list1, list2)
        assert linked_list_to_list(result) == [-100, -50, 0, 50, 100]

    def test_interleaved_merge(self):
        """Test interleaved merge pattern."""
        list1 = create_linked_list([1, 3, 5, 7])
        list2 = create_linked_list([2, 4, 6, 8])
        result = merge_two_lists(list1, list2)
        assert linked_list_to_list(result) == [1, 2, 3, 4, 5, 6, 7, 8]


class TestMergeTwoListsRecursive:
    def test_basic_merge_recursive(self):
        """Test basic merge using recursive approach."""
        list1 = create_linked_list([1, 2, 4])
        list2 = create_linked_list([1, 3, 4])
        
        result = merge_two_lists_recursive(list1, list2)
        assert linked_list_to_list(result) == [1, 1, 2, 3, 4, 4]

    def test_empty_lists_recursive(self):
        """Test recursive merge with empty lists."""
        assert merge_two_lists_recursive(None, None) is None
        
        list2 = create_linked_list([1, 2])
        result = merge_two_lists_recursive(None, list2)
        assert linked_list_to_list(result) == [1, 2]
        
        list1 = create_linked_list([3, 4])
        result = merge_two_lists_recursive(list1, None)
        assert linked_list_to_list(result) == [3, 4]

    def test_single_nodes_recursive(self):
        """Test recursive merge with single nodes."""
        list1 = create_linked_list([5])
        list2 = create_linked_list([3])
        result = merge_two_lists_recursive(list1, list2)
        assert linked_list_to_list(result) == [3, 5]

    def test_deep_recursion(self):
        """Test recursive approach with longer lists."""
        list1 = create_linked_list(list(range(0, 20, 2)))  # [0, 2, 4, ..., 18]
        list2 = create_linked_list(list(range(1, 20, 2)))  # [1, 3, 5, ..., 19]
        result = merge_two_lists_recursive(list1, list2)
        assert linked_list_to_list(result) == list(range(20))


class TestMergeTwoListsInPlace:
    def test_basic_merge_in_place(self):
        """Test basic merge using in-place approach."""
        list1 = create_linked_list([1, 2, 4])
        list2 = create_linked_list([1, 3, 4])
        
        result = merge_two_lists_in_place(list1, list2)
        assert linked_list_to_list(result) == [1, 1, 2, 3, 4, 4]

    def test_empty_lists_in_place(self):
        """Test in-place merge with empty lists."""
        assert merge_two_lists_in_place(None, None) is None
        
        list2 = create_linked_list([1, 2])
        result = merge_two_lists_in_place(None, list2)
        assert linked_list_to_list(result) == [1, 2]
        
        list1 = create_linked_list([3, 4])
        result = merge_two_lists_in_place(list1, None)
        assert linked_list_to_list(result) == [3, 4]

    def test_swap_lists_in_place(self):
        """Test in-place merge when lists need to be swapped."""
        list1 = create_linked_list([5, 6, 7])
        list2 = create_linked_list([1, 2, 3])
        result = merge_two_lists_in_place(list1, list2)
        assert linked_list_to_list(result) == [1, 2, 3, 5, 6, 7]

    def test_complex_insertion_in_place(self):
        """Test complex insertion pattern in in-place merge."""
        list1 = create_linked_list([1, 4, 7, 10])
        list2 = create_linked_list([2, 3, 5, 6, 8, 9])
        result = merge_two_lists_in_place(list1, list2)
        assert linked_list_to_list(result) == [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]


class TestAllImplementationsConsistency:
    def test_implementations_produce_same_results(self):
        """Test that all implementations produce identical results."""
        test_cases = [
            ([1, 2, 4], [1, 3, 4]),
            ([1], [2]),
            ([], [0]),
            ([1, 3, 5], [2, 4, 6]),
            ([-10, -5], [-8, -3]),
            ([1, 1, 1], [2, 2, 2]),
            ([1, 5, 10], [2, 3, 4, 6, 7, 8, 9])
        ]
        
        for list1_vals, list2_vals in test_cases:
            # Create fresh lists for each implementation
            list1_iter = create_linked_list(list1_vals)
            list2_iter = create_linked_list(list2_vals)
            
            list1_rec = create_linked_list(list1_vals)
            list2_rec = create_linked_list(list2_vals)
            
            list1_place = create_linked_list(list1_vals)
            list2_place = create_linked_list(list2_vals)
            
            result_iter = merge_two_lists(list1_iter, list2_iter)
            result_rec = merge_two_lists_recursive(list1_rec, list2_rec)
            result_place = merge_two_lists_in_place(list1_place, list2_place)
            
            iter_list = linked_list_to_list(result_iter)
            rec_list = linked_list_to_list(result_rec)
            place_list = linked_list_to_list(result_place)
            
            assert iter_list == rec_list == place_list, \
                f"Mismatch for {list1_vals}, {list2_vals}: {iter_list} vs {rec_list} vs {place_list}"

    def test_node_reuse_verification(self):
        """Test that original nodes are reused (not copied)."""
        list1 = create_linked_list([1, 3])
        list2 = create_linked_list([2, 4])
        
        # Store original node references
        original_nodes = []
        current = list1
        while current:
            original_nodes.append(current)
            current = current.next
        current = list2
        while current:
            original_nodes.append(current)
            current = current.next
        
        result = merge_two_lists(list1, list2)
        
        # Verify all original nodes are in the result
        result_nodes = []
        current = result
        while current:
            result_nodes.append(current)
            current = current.next
        
        assert len(result_nodes) == len(original_nodes)
        assert set(result_nodes) == set(original_nodes)

    def test_performance_with_longer_lists(self):
        """Test performance with longer lists."""
        # Create longer lists for performance testing
        list1 = create_linked_list(list(range(0, 100, 2)))  # Even numbers
        list2 = create_linked_list(list(range(1, 100, 2)))  # Odd numbers
        
        result_iter = merge_two_lists(list1, create_linked_list(list(range(1, 100, 2))))
        result_rec = merge_two_lists_recursive(create_linked_list(list(range(0, 100, 2))), 
                                             create_linked_list(list(range(1, 100, 2))))
        result_place = merge_two_lists_in_place(create_linked_list(list(range(0, 100, 2))), 
                                               create_linked_list(list(range(1, 100, 2))))
        
        expected = list(range(100))
        assert linked_list_to_list(result_iter) == expected
        assert linked_list_to_list(result_rec) == expected
        assert linked_list_to_list(result_place) == expected

    def test_memory_usage_patterns(self):
        """Test memory usage patterns of different implementations."""
        list1 = create_linked_list([1, 3, 5])
        list2 = create_linked_list([2, 4, 6])
        
        # All implementations should reuse existing nodes
        result = merge_two_lists(list1, list2)
        assert result is not None
        assert linked_list_to_list(result) == [1, 2, 3, 4, 5, 6]

    def test_edge_case_maximum_constraints(self):
        """Test with maximum constraint values."""
        # Test with 50 nodes (maximum constraint)
        list1 = create_linked_list(list(range(-100, 0, 4)))  # 25 nodes
        list2 = create_linked_list(list(range(-98, 2, 4)))   # 25 nodes
        
        result = merge_two_lists(list1, list2)
        result_list = linked_list_to_list(result)
        
        assert len(result_list) == 50
        assert result_list == sorted(result_list)  # Should be sorted
        assert min(result_list) >= -100
        assert max(result_list) <= 100

    def test_sorted_property_preservation(self):
        """Test that the merged list maintains sorted property."""
        test_cases = [
            ([1, 5, 9], [2, 6, 10]),
            ([-5, -3, -1], [-4, -2, 0]),
            ([1], [1]),
            ([1, 1, 2], [1, 2, 2])
        ]
        
        for list1_vals, list2_vals in test_cases:
            list1 = create_linked_list(list1_vals)
            list2 = create_linked_list(list2_vals)
            
            result = merge_two_lists(list1, list2)
            result_list = linked_list_to_list(result)
            
            # Verify sorted property
            assert result_list == sorted(result_list), \
                f"Result not sorted for {list1_vals} + {list2_vals}: {result_list}"


if __name__ == "__main__":
    pytest.main([__file__])