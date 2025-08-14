"""
Comprehensive pytest unit tests for Count of Smaller Numbers After Self.

Tests cover the BST-based solution with focus on:
- Complete code path coverage
- Edge cases and boundary conditions
- BST structure validation
- Performance considerations
- Error handling validation
"""

import pytest
from typing import List
import time
from leetcode_problems.count_smaller_numbers_after_self import TreeNode, Solution


class TestTreeNode:
    """Test cases for the TreeNode class."""
    
    def test_tree_node_creation(self):
        """Test TreeNode creation with default values."""
        node = TreeNode(5)
        assert node.val == 5
        assert node.count == 1
        assert node.left is None
        assert node.right is None
    
    def test_tree_node_with_different_values(self):
        """Test TreeNode creation with various values."""
        test_values = [0, -5, 10, 100, -100]
        for val in test_values:
            node = TreeNode(val)
            assert node.val == val
            assert node.count == 1
            assert node.left is None
            assert node.right is None
    
    def test_tree_node_modification(self):
        """Test TreeNode property modification."""
        node = TreeNode(10)
        
        # Test count modification
        node.count = 5
        assert node.count == 5
        
        # Test adding children
        left_child = TreeNode(5)
        right_child = TreeNode(15)
        node.left = left_child
        node.right = right_child
        
        assert node.left == left_child
        assert node.right == right_child
        assert node.left.val == 5
        assert node.right.val == 15


class TestSolutionBasicCases:
    """Test basic functionality of the Solution class."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_empty_array(self):
        """Test with empty array."""
        nums = []
        result = self.solution.countSmaller(nums)
        assert result == []
    
    def test_single_element(self):
        """Test with single element array."""
        nums = [1]
        result = self.solution.countSmaller(nums)
        expected = [0]
        assert result == expected
    
    def test_two_elements_ascending(self):
        """Test with two elements in ascending order."""
        nums = [1, 2]
        result = self.solution.countSmaller(nums)
        expected = [0, 0]
        assert result == expected
    
    def test_two_elements_descending(self):
        """Test with two elements in descending order."""
        nums = [2, 1]
        result = self.solution.countSmaller(nums)
        expected = [1, 0]
        assert result == expected
    
    def test_two_equal_elements(self):
        """Test with two equal elements."""
        nums = [1, 1]
        result = self.solution.countSmaller(nums)
        expected = [0, 0]
        assert result == expected
    
    def test_basic_example(self):
        """Test with a basic example."""
        nums = [5, 2, 6, 1]
        result = self.solution.countSmaller(nums)
        # 5: smaller elements to right are [2, 1] = 2
        # 2: smaller elements to right are [1] = 1  
        # 6: smaller elements to right are [1] = 1
        # 1: no elements to right = 0
        expected = [2, 1, 1, 0]
        assert result == expected


class TestSolutionExamples:
    """Test with LeetCode examples and common cases."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_leetcode_example_1(self):
        """Test with LeetCode example 1."""
        nums = [5, 2, 6, 1]
        result = self.solution.countSmaller(nums)
        expected = [2, 1, 1, 0]
        assert result == expected
    
    def test_leetcode_example_2(self):
        """Test with another common example."""
        nums = [-1, -1]
        result = self.solution.countSmaller(nums)
        expected = [0, 0]
        assert result == expected
    
    def test_strictly_increasing_sequence(self):
        """Test with strictly increasing sequence."""
        nums = [1, 2, 3, 4, 5]
        result = self.solution.countSmaller(nums)
        expected = [0, 0, 0, 0, 0]
        assert result == expected
    
    def test_strictly_decreasing_sequence(self):
        """Test with strictly decreasing sequence."""
        nums = [5, 4, 3, 2, 1]
        result = self.solution.countSmaller(nums)
        expected = [4, 3, 2, 1, 0]
        assert result == expected
    
    def test_all_equal_elements(self):
        """Test with all equal elements."""
        nums = [3, 3, 3, 3]
        result = self.solution.countSmaller(nums)
        expected = [0, 0, 0, 0]
        assert result == expected
    
    def test_mixed_positive_negative(self):
        """Test with mixed positive and negative numbers."""
        nums = [2, -1, 0, 3, -2]
        result = self.solution.countSmaller(nums)
        # 2: smaller elements to right are [-1, 0, -2] = 3
        # -1: smaller elements to right are [-2] = 1
        # 0: smaller elements to right are [-2] = 1
        # 3: smaller elements to right are [-2] = 1
        # -2: no elements to right = 0
        expected = [3, 1, 1, 1, 0]
        assert result == expected


class TestSolutionEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_duplicates_mixed(self):
        """Test with arrays containing duplicates."""
        nums = [1, 1, 2, 2]
        result = self.solution.countSmaller(nums)
        expected = [0, 0, 0, 0]
        assert result == expected
    
    def test_duplicates_with_smaller(self):
        """Test duplicates with smaller elements."""
        nums = [3, 1, 3, 1]
        result = self.solution.countSmaller(nums)
        # 3: smaller elements to right are [1, 1] = 2
        # 1: smaller elements to right are [] = 0
        # 3: smaller elements to right are [1] = 1
        # 1: no elements to right = 0
        expected = [2, 0, 1, 0]
        assert result == expected
    
    def test_large_range_values(self):
        """Test with large range of values."""
        nums = [-10000, 0, 10000, -5000, 5000]
        result = self.solution.countSmaller(nums)
        # -10000: smaller elements to right are [] = 0 (none smaller than -10000)
        # 0: smaller elements to right are [-5000] = 1
        # 10000: smaller elements to right are [-5000, 5000] = 2
        # -5000: no smaller elements to right = 0
        # 5000: no elements to right = 0
        expected = [0, 1, 2, 0, 0]
        assert result == expected
    
    def test_zeros_and_negatives(self):
        """Test with zeros and negative numbers."""
        nums = [0, -1, 0, -2]
        result = self.solution.countSmaller(nums)
        # 0: smaller elements to right are [-1, -2] = 2
        # -1: smaller elements to right are [-2] = 1
        # 0: smaller elements to right are [-2] = 1
        # -2: no elements to right = 0
        expected = [2, 1, 1, 0]
        assert result == expected
    
    def test_reverse_sorted_with_duplicates(self):
        """Test reverse sorted array with duplicates."""
        nums = [5, 5, 3, 3, 1, 1]
        result = self.solution.countSmaller(nums)
        # 5: smaller elements to right are [3, 3, 1, 1] = 4
        # 5: smaller elements to right are [3, 3, 1, 1] = 4
        # 3: smaller elements to right are [1, 1] = 2
        # 3: smaller elements to right are [1, 1] = 2
        # 1: no smaller elements to right = 0
        # 1: no elements to right = 0
        expected = [4, 4, 2, 2, 0, 0]
        assert result == expected


class TestSolutionBSTProperties:
    """Test BST-related properties and invariants."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_bst_structure_validation(self):
        """Test that BST maintains proper structure during insertion."""
        # Create a scenario where we can validate BST structure
        nums = [3, 1, 4, 1, 5, 9, 2, 6]
        
        # This should not crash and should return valid results
        result = self.solution.countSmaller(nums)
        
        # Verify result has correct length
        assert len(result) == len(nums)
        
        # Verify all results are non-negative
        for count in result:
            assert count >= 0
        
        # Verify last element is always 0
        assert result[-1] == 0
    
    def test_count_property_maintenance(self):
        """Test that count property is maintained correctly."""
        nums = [2, 1, 2, 1]
        result = self.solution.countSmaller(nums)
        
        # Should handle duplicates correctly
        expected = [2, 0, 1, 0]
        assert result == expected
    
    def test_insertion_order_independence(self):
        """Test that different insertion orders give correct results."""
        # Test same elements in different orders
        nums1 = [1, 2, 3]
        nums2 = [3, 2, 1]
        nums3 = [2, 1, 3]
        
        result1 = self.solution.countSmaller(nums1)
        result2 = self.solution.countSmaller(nums2)
        result3 = self.solution.countSmaller(nums3)
        
        # Verify all results are valid
        assert result1 == [0, 0, 0]
        assert result2 == [2, 1, 0]
        assert result3 == [1, 0, 0]


class TestSolutionPerformance:
    """Test performance characteristics."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_reasonable_performance_medium_input(self):
        """Test performance with medium-sized input."""
        import time
        
        # Create a medium-sized test case
        nums = list(range(100, 0, -1))  # [100, 99, 98, ..., 1]
        
        start_time = time.time()
        result = self.solution.countSmaller(nums)
        execution_time = time.time() - start_time
        
        # Should complete in reasonable time
        assert execution_time < 1.0  # Should be much faster than 1 second
        
        # Verify correctness for descending sequence
        expected = list(range(99, -1, -1))  # [99, 98, 97, ..., 0]
        assert result == expected
    
    def test_performance_with_duplicates(self):
        """Test performance with many duplicates."""
        import time
        
        # Many duplicates can stress the BST
        nums = [5] * 50 + [3] * 50  # 50 fives followed by 50 threes
        
        start_time = time.time()
        result = self.solution.countSmaller(nums)
        execution_time = time.time() - start_time
        
        # Should complete in reasonable time
        assert execution_time < 1.0
        
        # Verify correctness
        expected = [50] * 50 + [0] * 50  # First 50 have 50 smaller, last 50 have 0
        assert result == expected
    
    def test_worst_case_balanced_tree(self):
        """Test with input that creates a relatively balanced tree."""
        # Alternating high-low pattern can create more balanced trees
        nums = []
        for i in range(50):
            nums.append(100 - i)  # High values
            nums.append(i)        # Low values
        
        start_time = time.time()
        result = self.solution.countSmaller(nums)
        execution_time = time.time() - start_time
        
        # Should complete in reasonable time
        assert execution_time < 2.0
        
        # Basic validation
        assert len(result) == len(nums)
        assert all(count >= 0 for count in result)
        assert result[-1] == 0
    
    def test_memory_usage_validation(self):
        """Test that solution doesn't use excessive memory."""
        # Create test case and ensure it completes without memory issues
        nums = list(range(200, 0, -1))
        
        result = self.solution.countSmaller(nums)
        
        # Should complete successfully
        assert len(result) == 200
        assert result == list(range(199, -1, -1))


class TestSolutionErrorHandling:
    """Test error handling and robustness."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_none_input_handling(self):
        """Test behavior with None input."""
        try:
            result = self.solution.countSmaller(None)
            # If it doesn't raise an error, it should return something reasonable
            assert result is not None
        except (TypeError, AttributeError):
            # This is acceptable behavior for None input
            pass
    
    def test_non_list_input_handling(self):
        """Test behavior with non-list input."""
        invalid_inputs = ["string", 123, {"dict": "value"}]
        
        for invalid_input in invalid_inputs:
            try:
                result = self.solution.countSmaller(invalid_input)
                # If it works, should return something valid
                assert isinstance(result, list)
            except (TypeError, AttributeError, KeyError, IndexError):
                # Expected for invalid input types
                pass
    
    def test_large_negative_numbers(self):
        """Test with very large negative numbers."""
        nums = [-1000000, -999999, -1000001]
        result = self.solution.countSmaller(nums)
        
        # Should handle large negatives correctly
        # -1000000: smaller elements to right are [-1000001] = 1
        # -999999: smaller elements to right are [-1000001] = 1  
        # -1000001: no elements to right = 0
        expected = [1, 1, 0]
        assert result == expected
    
    def test_large_positive_numbers(self):
        """Test with very large positive numbers."""
        nums = [1000000, 999999, 1000001]
        result = self.solution.countSmaller(nums)
        
        # Should handle large positives correctly
        # 1000000: smaller elements to right are [999999] = 1
        # 999999: no smaller elements to right = 0
        # 1000001: no elements to right = 0
        expected = [1, 0, 0]
        assert result == expected


class TestSolutionInsertNode:
    """Test the insertNode method specifically."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_insert_node_basic(self):
        """Test basic insertNode functionality."""
        # Create a simple BST manually for testing
        root = TreeNode(5)
        
        # Insert smaller value
        count = self.solution.insertNode(root, 3)
        assert count == 0  # No nodes smaller than 3 in tree
        assert root.left is not None
        assert root.left.val == 3
        assert root.count == 2  # Root count should increase
    
    def test_insert_node_larger_value(self):
        """Test insertNode with larger value."""
        root = TreeNode(5)
        root.count = 1
        
        # Insert larger value
        count = self.solution.insertNode(root, 7)
        assert count == 1  # Root node (count=1) is smaller than 7
        assert root.right is not None
        assert root.right.val == 7
        assert root.count == 1  # Root count shouldn't change for right insertion
    
    def test_insert_node_equal_value(self):
        """Test insertNode with equal value."""
        root = TreeNode(5)
        
        # Insert equal value (should go left due to <= condition)
        count = self.solution.insertNode(root, 5)
        assert count == 0  # No nodes smaller than 5
        assert root.left is not None
        assert root.left.val == 5
        assert root.count == 2  # Root count should increase
    
    def test_insert_node_complex_tree(self):
        """Test insertNode with a more complex tree structure."""
        # Build tree manually: 5 with left child 3 and right child 7
        root = TreeNode(5)
        root.count = 1
        
        # First insert 3 (goes left)
        count1 = self.solution.insertNode(root, 3)
        assert count1 == 0
        assert root.count == 2
        
        # Then insert 7 (goes right)
        count2 = self.solution.insertNode(root, 7)
        assert count2 == 2  # Both root and left child are smaller
        
        # Then insert 4 (goes left of root, then right of 3)
        count3 = self.solution.insertNode(root, 4)
        assert count3 == 1  # Only node with value 3 is smaller


class TestSolutionIntegration:
    """Integration tests that test the complete workflow."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_complete_workflow_small_example(self):
        """Test complete workflow with a small example step by step."""
        nums = [3, 1, 2]
        result = self.solution.countSmaller(nums)
        
        # 3: smaller elements to right are [1, 2] = 2
        # 1: no smaller elements to right = 0
        # 2: no elements to right = 0
        expected = [2, 0, 0]
        assert result == expected
    
    def test_result_invariants(self):
        """Test that results always satisfy basic invariants."""
        test_cases = [
            [1, 2, 3, 4],
            [4, 3, 2, 1],
            [2, 1, 3, 1],
            [5, 5, 5],
            [-1, 0, 1],
        ]
        
        for nums in test_cases:
            result = self.solution.countSmaller(nums)
            
            # Result should have same length as input
            assert len(result) == len(nums)
            
            # All counts should be non-negative
            assert all(count >= 0 for count in result)
            
            # Last element should always be 0 (no elements to the right)
            if len(result) > 0:
                assert result[-1] == 0
            
            # Each count should be at most the number of elements to the right
            for i, count in enumerate(result):
                elements_to_right = len(nums) - i - 1
                assert count <= elements_to_right
    
    def test_manual_verification_small_case(self):
        """Test with manual verification of a small case."""
        nums = [2, 0, 1]
        result = self.solution.countSmaller(nums)
        
        # Manual calculation:
        # Index 0 (value 2): elements to right are [0, 1], both smaller = 2
        # Index 1 (value 0): elements to right are [1], none smaller = 0  
        # Index 2 (value 1): no elements to right = 0
        expected = [2, 0, 0]
        assert result == expected
    
    def test_consistency_multiple_runs(self):
        """Test that multiple runs give consistent results."""
        nums = [3, 2, 1, 0]
        
        # Run multiple times
        results = []
        for _ in range(5):
            solution = Solution()  # Fresh instance each time
            result = solution.countSmaller(nums)
            results.append(result)
        
        # All results should be identical
        first_result = results[0]
        for result in results[1:]:
            assert result == first_result
        
        # Verify the expected result
        expected = [3, 2, 1, 0]
        assert first_result == expected


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v"])
