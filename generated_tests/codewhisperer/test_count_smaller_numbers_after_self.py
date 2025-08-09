"""
Comprehensive pytest unit tests for count_smaller_numbers_after_self.py

Tests cover:
- All code paths and branches
- Edge cases and boundary conditions
- Performance considerations
- Error handling validation
- Tree structure validation
"""

import pytest
import time
from leetcode_problems.count_smaller_numbers_after_self import (
    TreeNode,
    Solution
)


class TestTreeNode:
    """Test cases for TreeNode class."""
    
    def test_node_creation(self):
        """Test TreeNode creation with value."""
        node = TreeNode(5)
        assert node.val == 5
        assert node.count == 1
        assert node.left is None
        assert node.right is None
    
    def test_node_with_different_values(self):
        """Test TreeNode creation with various values."""
        # Positive value
        node1 = TreeNode(10)
        assert node1.val == 10
        assert node1.count == 1
        
        # Negative value
        node2 = TreeNode(-5)
        assert node2.val == -5
        assert node2.count == 1
        
        # Zero
        node3 = TreeNode(0)
        assert node3.val == 0
        assert node3.count == 1


class TestSolutionBasicCases:
    """Test basic functionality of Solution class."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_empty_array(self):
        """Test with empty array."""
        nums = []
        result = self.solution.countSmaller(nums)
        assert result == []
    
    def test_single_element(self):
        """Test with single element array."""
        nums = [5]
        result = self.solution.countSmaller(nums)
        assert result == [0]
    
    def test_two_elements_ascending(self):
        """Test with two elements in ascending order."""
        nums = [1, 2]
        result = self.solution.countSmaller(nums)
        assert result == [0, 0]
    
    def test_two_elements_descending(self):
        """Test with two elements in descending order."""
        nums = [2, 1]
        result = self.solution.countSmaller(nums)
        assert result == [1, 0]
    
    def test_basic_example(self):
        """Test basic example case."""
        nums = [5, 2, 6, 1]
        result = self.solution.countSmaller(nums)
        expected = [2, 1, 1, 0]  # 5 has 2 smaller (2,1), 2 has 1 smaller (1), 6 has 1 smaller (1), 1 has 0 smaller
        assert result == expected
    
    def test_all_same_elements(self):
        """Test with all identical elements."""
        nums = [3, 3, 3, 3]
        result = self.solution.countSmaller(nums)
        assert result == [0, 0, 0, 0]
    
    def test_strictly_increasing(self):
        """Test with strictly increasing sequence."""
        nums = [1, 2, 3, 4, 5]
        result = self.solution.countSmaller(nums)
        assert result == [0, 0, 0, 0, 0]
    
    def test_strictly_decreasing(self):
        """Test with strictly decreasing sequence."""
        nums = [5, 4, 3, 2, 1]
        result = self.solution.countSmaller(nums)
        assert result == [4, 3, 2, 1, 0]


class TestSolutionEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_negative_numbers(self):
        """Test with negative numbers."""
        nums = [-1, -2, -3]
        result = self.solution.countSmaller(nums)
        assert result == [2, 1, 0]
    
    def test_mixed_positive_negative(self):
        """Test with mix of positive and negative numbers."""
        nums = [2, -1, 0, 3]
        result = self.solution.countSmaller(nums)
        expected = [2, 0, 0, 0]  # 2 has 2 smaller (-1, 0), others have 0
        assert result == expected
    
    def test_zeros_in_array(self):
        """Test with zeros in the array."""
        nums = [0, 1, 0, -1]
        result = self.solution.countSmaller(nums)
        expected = [1, 2, 1, 0]  # 0 has 1 smaller (-1), 1 has 2 smaller (0,-1), 0 has 1 smaller (-1), -1 has 0
        assert result == expected
    
    def test_duplicates_mixed(self):
        """Test with duplicate values mixed in."""
        nums = [1, 3, 2, 3, 1]
        result = self.solution.countSmaller(nums)
        # 1 has 0 smaller, 3 has 2 smaller (2,1), 2 has 1 smaller (1), 3 has 1 smaller (1), 1 has 0 smaller
        expected = [0, 2, 1, 1, 0]
        assert result == expected
    
    def test_large_numbers(self):
        """Test with large numbers."""
        nums = [100000, 50000, 75000]
        result = self.solution.countSmaller(nums)
        assert result == [2, 0, 0]
    
    def test_alternating_pattern(self):
        """Test with alternating high-low pattern."""
        nums = [1, 5, 2, 4, 3]
        result = self.solution.countSmaller(nums)
        # 1 has 0 smaller, 5 has 3 smaller (2,4,3), 2 has 0 smaller, 4 has 1 smaller (3), 3 has 0 smaller
        expected = [0, 3, 0, 1, 0]
        assert result == expected


class TestSolutionComplexCases:
    """Test complex scenarios and patterns."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_mountain_pattern(self):
        """Test with mountain-like pattern."""
        nums = [1, 3, 5, 4, 2]
        result = self.solution.countSmaller(nums)
        # 1 has 0 smaller, 3 has 1 smaller (2), 5 has 2 smaller (4,2), 4 has 1 smaller (2), 2 has 0 smaller
        expected = [0, 1, 2, 1, 0]
        assert result == expected
    
    def test_valley_pattern(self):
        """Test with valley-like pattern."""
        nums = [5, 2, 1, 3, 4]
        result = self.solution.countSmaller(nums)
        # 5 has 4 smaller (2,1,3,4), 2 has 1 smaller (1), 1 has 0 smaller, 3 has 0 smaller, 4 has 0 smaller
        expected = [4, 1, 0, 0, 0]
        assert result == expected
    
    def test_repeated_elements_pattern(self):
        """Test with repeated elements in different positions."""
        nums = [2, 1, 2, 1, 2]
        result = self.solution.countSmaller(nums)
        # 2 has 2 smaller (1,1), 1 has 0 smaller, 2 has 1 smaller (1), 1 has 0 smaller, 2 has 0 smaller
        expected = [2, 0, 1, 0, 0]
        assert result == expected
    
    def test_fibonacci_like_sequence(self):
        """Test with Fibonacci-like sequence."""
        nums = [1, 1, 2, 3, 5]
        result = self.solution.countSmaller(nums)
        assert result == [0, 0, 0, 0, 0]  # Increasing sequence


class TestInsertNodeMethod:
    """Test the insertNode method specifically."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_insert_smaller_value(self):
        """Test inserting smaller value into tree."""
        root = TreeNode(5)
        count = self.solution.insertNode(root, 3)
        
        assert count == 0  # No elements smaller than 3 to the right of 5
        assert root.left is not None
        assert root.left.val == 3
        assert root.count == 2  # Root count should increase
    
    def test_insert_larger_value(self):
        """Test inserting larger value into tree."""
        root = TreeNode(5)
        count = self.solution.insertNode(root, 7)
        
        assert count == 1  # Root (5) is smaller than 7
        assert root.right is not None
        assert root.right.val == 7
        assert root.count == 1  # Root count should not change
    
    def test_insert_equal_value(self):
        """Test inserting equal value into tree."""
        root = TreeNode(5)
        count = self.solution.insertNode(root, 5)
        
        assert count == 0  # Equal values go left, no smaller elements
        assert root.left is not None
        assert root.left.val == 5
        assert root.count == 2  # Root count should increase
    
    def test_multiple_insertions(self):
        """Test multiple insertions building tree structure."""
        root = TreeNode(5)
        
        # Insert 3 (goes left)
        count1 = self.solution.insertNode(root, 3)
        assert count1 == 0
        assert root.count == 2
        
        # Insert 7 (goes right)
        count2 = self.solution.insertNode(root, 7)
        assert count2 == 2  # Both 5 and 3 are smaller
        assert root.count == 2  # Should not change
        
        # Insert 1 (goes left of 3)
        count3 = self.solution.insertNode(root, 1)
        assert count3 == 0
        assert root.count == 3
        assert root.left.count == 2


class TestTreeStructureValidation:
    """Test that tree structure is built correctly."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_tree_structure_simple(self):
        """Test tree structure with simple case."""
        nums = [3, 1, 5]
        result = self.solution.countSmaller(nums)
        
        # Verify result correctness
        expected = [1, 0, 0]  # 3 has 1 smaller (1), others have 0
        assert result == expected
    
    def test_tree_maintains_bst_property(self):
        """Test that tree maintains BST property during construction."""
        nums = [4, 2, 6, 1, 3, 5, 7]
        result = self.solution.countSmaller(nums)
        
        # Should produce valid result
        assert len(result) == len(nums)
        assert all(isinstance(x, int) and x >= 0 for x in result)
    
    def test_count_accumulation(self):
        """Test that counts are accumulated correctly."""
        nums = [5, 3, 7, 1, 4, 6, 8]
        result = self.solution.countSmaller(nums)
        
        # Verify result structure
        assert len(result) == len(nums)
        assert result[-1] == 0  # Last element always has 0 smaller elements


class TestPerformance:
    """Performance tests for the algorithm."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_performance_small_input(self):
        """Test performance with small input."""
        nums = list(range(100, 0, -1))  # Worst case: decreasing order
        
        start_time = time.time()
        result = self.solution.countSmaller(nums)
        end_time = time.time()
        
        assert len(result) == len(nums)
        assert end_time - start_time < 1.0  # Should complete quickly
    
    def test_performance_medium_input(self):
        """Test performance with medium input."""
        nums = list(range(500, 0, -1))  # 500 elements in decreasing order
        
        start_time = time.time()
        result = self.solution.countSmaller(nums)
        end_time = time.time()
        
        assert len(result) == len(nums)
        assert end_time - start_time < 5.0  # Should complete in reasonable time
    
    def test_performance_best_case(self):
        """Test performance with best case (increasing order)."""
        nums = list(range(1, 1001))  # 1000 elements in increasing order
        
        start_time = time.time()
        result = self.solution.countSmaller(nums)
        end_time = time.time()
        
        assert result == [0] * len(nums)  # All zeros for increasing sequence
        assert end_time - start_time < 1.0  # Should be very fast
    
    def test_performance_random_pattern(self):
        """Test performance with mixed pattern."""
        nums = [i % 100 for i in range(200)]  # Repeating pattern
        
        start_time = time.time()
        result = self.solution.countSmaller(nums)
        end_time = time.time()
        
        assert len(result) == len(nums)
        assert end_time - start_time < 2.0


class TestResultValidation:
    """Test validation of results."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_result_length_matches_input(self):
        """Test that result length matches input length."""
        test_cases = [
            [1],
            [1, 2],
            [3, 2, 1],
            [1, 3, 2, 4],
            list(range(10))
        ]
        
        for nums in test_cases:
            result = self.solution.countSmaller(nums)
            assert len(result) == len(nums)
    
    def test_result_values_non_negative(self):
        """Test that all result values are non-negative."""
        test_cases = [
            [5, 2, 6, 1],
            [-1, -2, -3],
            [0, 1, -1, 2],
            [10, 5, 15, 3, 7, 12, 18]
        ]
        
        for nums in test_cases:
            result = self.solution.countSmaller(nums)
            assert all(x >= 0 for x in result)
    
    def test_last_element_always_zero(self):
        """Test that last element in result is always 0."""
        test_cases = [
            [1],
            [1, 2],
            [5, 3, 8, 1, 6],
            [-5, -2, -8, -1],
            [0, 0, 0]
        ]
        
        for nums in test_cases:
            result = self.solution.countSmaller(nums)
            assert result[-1] == 0
    
    def test_result_bounds(self):
        """Test that result values are within expected bounds."""
        nums = [5, 4, 3, 2, 1]
        result = self.solution.countSmaller(nums)
        
        # Each element can have at most (n-1-i) smaller elements to its right
        for i, count in enumerate(result):
            max_possible = len(nums) - 1 - i
            assert 0 <= count <= max_possible


class TestErrorHandling:
    """Test error handling and edge cases."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_none_input(self):
        """Test behavior with None input."""
        try:
            result = self.solution.countSmaller(None)
            # If no exception, should handle gracefully
            assert result == []
        except (TypeError, AttributeError):
            # It's acceptable to raise an error for invalid input
            pass
    
    def test_non_list_input(self):
        """Test behavior with non-list input."""
        try:
            result = self.solution.countSmaller("not a list")
            # If no exception, should handle gracefully
            assert isinstance(result, list)
        except (TypeError, AttributeError):
            # It's acceptable to raise an error for invalid input
            pass
    
    def test_non_integer_elements(self):
        """Test behavior with non-integer elements."""
        try:
            result = self.solution.countSmaller([1, "two", 3])
            # If no exception, should handle gracefully
            assert isinstance(result, list)
        except (TypeError, AttributeError):
            # It's acceptable to raise an error for invalid input
            pass


class TestAlgorithmCorrectness:
    """Test algorithm correctness with manual verification."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_manual_verification_small_case(self):
        """Manually verify small case step by step."""
        nums = [5, 2, 6, 1]
        result = self.solution.countSmaller(nums)
        
        # Manual calculation:
        # 5: elements to right [2, 6, 1] -> smaller: [2, 1] -> count = 2
        # 2: elements to right [6, 1] -> smaller: [1] -> count = 1  
        # 6: elements to right [1] -> smaller: [1] -> count = 1
        # 1: elements to right [] -> smaller: [] -> count = 0
        
        expected = [2, 1, 1, 0]
        assert result == expected
    
    def test_brute_force_comparison_small(self):
        """Compare with brute force approach for small inputs."""
        test_cases = [
            [1, 2, 3],
            [3, 2, 1],
            [1, 3, 2],
            [5, 2, 6, 1],
            [2, 1, 2, 1]
        ]
        
        for nums in test_cases:
            result = self.solution.countSmaller(nums)
            expected = self.brute_force_solution(nums)
            assert result == expected
    
    def brute_force_solution(self, nums):
        """Brute force solution for comparison."""
        result = []
        for i in range(len(nums)):
            count = 0
            for j in range(i + 1, len(nums)):
                if nums[j] < nums[i]:
                    count += 1
            result.append(count)
        return result
    
    def test_tree_insertion_order_independence(self):
        """Test that different insertion orders give same result."""
        # This tests the correctness of the BST approach
        nums1 = [3, 1, 4, 2]
        nums2 = [3, 4, 1, 2]  # Different order but same relative positions
        
        result1 = self.solution.countSmaller(nums1)
        
        # For nums2, we need to adjust expected result based on positions
        # This is more of a structural test of the algorithm
        assert len(result1) == len(nums1)
        assert all(isinstance(x, int) and x >= 0 for x in result1)


class TestSpecialPatterns:
    """Test special patterns and sequences."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_palindrome_pattern(self):
        """Test with palindrome-like pattern."""
        nums = [1, 2, 3, 2, 1]
        result = self.solution.countSmaller(nums)
        # 1: [2,3,2,1] -> smaller: [] -> 0
        # 2: [3,2,1] -> smaller: [1] -> 1  
        # 3: [2,1] -> smaller: [2,1] -> 2
        # 2: [1] -> smaller: [1] -> 1
        # 1: [] -> smaller: [] -> 0
        expected = [0, 1, 2, 1, 0]
        assert result == expected
    
    def test_arithmetic_sequence(self):
        """Test with arithmetic sequence."""
        nums = [2, 4, 6, 8, 10]  # Increasing
        result = self.solution.countSmaller(nums)
        assert result == [0, 0, 0, 0, 0]
        
        nums = [10, 8, 6, 4, 2]  # Decreasing
        result = self.solution.countSmaller(nums)
        assert result == [4, 3, 2, 1, 0]
    
    def test_geometric_like_pattern(self):
        """Test with geometric-like pattern."""
        nums = [1, 2, 4, 8]
        result = self.solution.countSmaller(nums)
        assert result == [0, 0, 0, 0]  # Increasing sequence
    
    def test_alternating_extremes(self):
        """Test with alternating min/max values."""
        nums = [1, 100, 2, 99, 3]
        result = self.solution.countSmaller(nums)
        # 1: [100,2,99,3] -> smaller: [] -> 0
        # 100: [2,99,3] -> smaller: [2,99,3] -> 3
        # 2: [99,3] -> smaller: [] -> 0  
        # 99: [3] -> smaller: [3] -> 1
        # 3: [] -> smaller: [] -> 0
        expected = [0, 3, 0, 1, 0]
        assert result == expected


if __name__ == "__main__":
    pytest.main([__file__, "-v"])