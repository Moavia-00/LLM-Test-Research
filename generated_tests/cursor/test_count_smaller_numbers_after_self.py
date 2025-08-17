"""
Comprehensive pytest unit tests for count_smaller_numbers_after_self.py

This test suite provides complete coverage of the Count of Smaller Numbers After Self implementation
including edge cases, boundary conditions, performance tests, and error handling.

Problem: Given an integer array nums, return an integer array counts where counts[i] 
is the number of smaller elements to the right of nums[i].
"""

import pytest
import time
from typing import List
from leetcode_problems.count_smaller_numbers_after_self import Solution, TreeNode


class TestTreeNodeBasicFunctionality:
    """Test basic TreeNode functionality."""
    
    def test_tree_node_creation(self):
        """Test TreeNode creation with default values."""
        node = TreeNode(5)
        assert node.val == 5
        assert node.count == 1
        assert node.left is None
        assert node.right is None
    
    def test_tree_node_creation_different_values(self):
        """Test TreeNode creation with different values."""
        test_values = [0, -5, 10, 100, -100]
        
        for val in test_values:
            node = TreeNode(val)
            assert node.val == val
            assert node.count == 1
            assert node.left is None
            assert node.right is None
    
    def test_tree_node_modification(self):
        """Test TreeNode modification after creation."""
        node = TreeNode(5)
        
        # Modify count
        node.count = 3
        assert node.count == 3
        
        # Add children
        left_child = TreeNode(3)
        right_child = TreeNode(7)
        node.left = left_child
        node.right = right_child
        
        assert node.left is left_child
        assert node.right is right_child


class TestSolutionBasicFunctionality:
    """Test basic functionality of the Solution class."""
    
    @pytest.fixture
    def solution(self):
        """Fixture providing Solution instance."""
        return Solution()
    
    def test_empty_array(self, solution):
        """Test with empty array."""
        nums = []
        result = solution.countSmaller(nums)
        assert result == []
    
    def test_single_element(self, solution):
        """Test with single element array."""
        nums = [5]
        result = solution.countSmaller(nums)
        assert result == [0]
    
    def test_two_elements_ascending(self, solution):
        """Test with two elements in ascending order."""
        nums = [1, 2]
        result = solution.countSmaller(nums)
        assert result == [0, 0]
    
    def test_two_elements_descending(self, solution):
        """Test with two elements in descending order."""
        nums = [2, 1]
        result = solution.countSmaller(nums)
        assert result == [1, 0]
    
    def test_basic_example_case_1(self, solution):
        """Test basic example from problem description."""
        nums = [5, 2, 6, 1]
        result = solution.countSmaller(nums)
        expected = [2, 1, 1, 0]
        assert result == expected
    
    def test_basic_example_case_2(self, solution):
        """Test another basic example."""
        nums = [1, 2, 3, 4, 5]
        result = solution.countSmaller(nums)
        expected = [0, 0, 0, 0, 0]
        assert result == expected
    
    def test_basic_example_case_3(self, solution):
        """Test reverse sorted array."""
        nums = [5, 4, 3, 2, 1]
        result = solution.countSmaller(nums)
        expected = [4, 3, 2, 1, 0]
        assert result == expected
    
    def test_duplicate_elements(self, solution):
        """Test with duplicate elements."""
        nums = [2, 2, 2, 2]
        result = solution.countSmaller(nums)
        expected = [0, 0, 0, 0]
        assert result == expected
    
    def test_mixed_duplicates(self, solution):
        """Test with mixed values including duplicates."""
        nums = [2, 1, 2, 1]
        result = solution.countSmaller(nums)
        expected = [2, 0, 1, 0]
        assert result == expected


class TestSolutionComplexScenarios:
    """Test complex scenarios and edge cases."""
    
    @pytest.fixture
    def solution(self):
        """Fixture providing Solution instance."""
        return Solution()
    
    def test_negative_numbers(self, solution):
        """Test with negative numbers."""
        nums = [-1, -2, 0, 1]
        result = solution.countSmaller(nums)
        expected = [1, 0, 0, 0]
        assert result == expected
    
    def test_all_negative_numbers(self, solution):
        """Test with all negative numbers."""
        nums = [-5, -2, -8, -1]
        result = solution.countSmaller(nums)
        expected = [1, 1, 0, 0]
        assert result == expected
    
    def test_mixed_positive_negative(self, solution):
        """Test with mixed positive and negative numbers."""
        nums = [3, -1, 0, 2, -2]
        result = solution.countSmaller(nums)
        expected = [4, 1, 1, 1, 0]
        assert result == expected
    
    def test_zeros_included(self, solution):
        """Test with zeros included."""
        nums = [0, 0, 1, 0, -1]
        result = solution.countSmaller(nums)
        expected = [1, 1, 2, 1, 0]
        assert result == expected
    
    def test_large_range_values(self, solution):
        """Test with large range of values."""
        nums = [100, -100, 50, -50, 0]
        result = solution.countSmaller(nums)
        expected = [4, 0, 2, 0, 0]
        assert result == expected
    
    def test_alternating_pattern(self, solution):
        """Test with alternating high-low pattern."""
        nums = [10, 1, 9, 2, 8, 3]
        result = solution.countSmaller(nums)
        expected = [5, 0, 3, 0, 1, 0]
        assert result == expected
    
    def test_pyramid_pattern(self, solution):
        """Test with pyramid-like pattern."""
        nums = [1, 3, 5, 4, 2]
        result = solution.countSmaller(nums)
        expected = [0, 1, 2, 1, 0]
        assert result == expected
    
    def test_complex_duplicates_pattern(self, solution):
        """Test complex pattern with duplicates."""
        nums = [5, 2, 6, 1, 2, 6, 1]
        result = solution.countSmaller(nums)
        expected = [4, 2, 3, 0, 1, 1, 0]
        assert result == expected


class TestEdgeCasesAndBoundaryConditions:
    """Test edge cases and boundary conditions."""
    
    @pytest.fixture
    def solution(self):
        """Fixture providing Solution instance."""
        return Solution()
    
    def test_minimum_array_size(self, solution):
        """Test with minimum valid array sizes."""
        # Empty array
        assert solution.countSmaller([]) == []
        
        # Single element
        assert solution.countSmaller([42]) == [0]
    
    def test_maximum_element_values(self, solution):
        """Test with large positive/negative values."""
        # Large positive values
        nums = [10000, 5000, 15000, 1000]
        result = solution.countSmaller(nums)
        expected = [2, 1, 1, 0]
        assert result == expected
        
        # Large negative values
        nums = [-10000, -5000, -15000, -1000]
        result = solution.countSmaller(nums)
        expected = [1, 1, 0, 0]
        assert result == expected
    
    def test_identical_elements_large_array(self, solution):
        """Test with all identical elements in larger array."""
        nums = [7] * 10
        result = solution.countSmaller(nums)
        expected = [0] * 10
        assert result == expected
    
    def test_strictly_increasing_sequence(self, solution):
        """Test with strictly increasing sequence."""
        nums = list(range(1, 11))  # [1, 2, 3, ..., 10]
        result = solution.countSmaller(nums)
        expected = [0] * 10
        assert result == expected
    
    def test_strictly_decreasing_sequence(self, solution):
        """Test with strictly decreasing sequence."""
        nums = list(range(10, 0, -1))  # [10, 9, 8, ..., 1]
        result = solution.countSmaller(nums)
        expected = list(range(9, -1, -1))  # [9, 8, 7, ..., 0]
        assert result == expected
    
    def test_boundary_value_transitions(self, solution):
        """Test transitions around boundary values."""
        # Around zero
        nums = [-1, 0, 1]
        result = solution.countSmaller(nums)
        expected = [0, 0, 0]
        assert result == expected
        
        # Mixed around zero
        nums = [1, 0, -1]
        result = solution.countSmaller(nums)
        expected = [2, 1, 0]
        assert result == expected
    
    def test_repeated_patterns(self, solution):
        """Test with repeated patterns."""
        # Repeated ascending pattern
        nums = [1, 2, 3, 1, 2, 3]
        result = solution.countSmaller(nums)
        expected = [0, 1, 2, 0, 0, 0]
        assert result == expected


class TestInputValidationAndErrorHandling:
    """Test input validation and error handling."""
    
    @pytest.fixture
    def solution(self):
        """Fixture providing Solution instance."""
        return Solution()
    
    def test_none_input(self, solution):
        """Test handling of None input."""
        with pytest.raises((TypeError, AttributeError)):
            solution.countSmaller(None)
    
    def test_non_list_input(self, solution):
        """Test handling of non-list input."""
        # String input is handled as iterable of characters
        result = solution.countSmaller("123")
        assert result == [0, 0, 0]  # Characters '1', '2', '3' are compared as strings
        
        # Integer input should raise error
        with pytest.raises((TypeError, AttributeError)):
            solution.countSmaller(123)
        
        # Set and tuple should raise errors due to lack of indexing or ordering
        with pytest.raises((TypeError, AttributeError)):
            solution.countSmaller({1, 2, 3})
        
        # Tuple might work as it's iterable and indexable
        try:
            result = solution.countSmaller((1, 2, 3))
            expected = solution.countSmaller([1, 2, 3])
            assert result == expected
        except (TypeError, AttributeError):
            # This is also acceptable behavior
            pass
    
    def test_non_integer_elements(self, solution):
        """Test handling of non-integer elements."""
        # Mixed string and int will cause comparison error
        with pytest.raises((TypeError, ValueError, AttributeError)):
            solution.countSmaller([1, "2", 3])
        
        # None in list will cause comparison error
        with pytest.raises((TypeError, ValueError, AttributeError)):
            solution.countSmaller([1, None, 3])
        
        # Nested structures will cause comparison error
        with pytest.raises((TypeError, ValueError, AttributeError)):
            solution.countSmaller([1, [2], 3])
        
        with pytest.raises((TypeError, ValueError, AttributeError)):
            solution.countSmaller([1, {2}, 3])
    
    def test_mixed_numeric_types(self, solution):
        """Test handling of mixed numeric types."""
        # Test with floats that are effectively integers
        nums_float = [5.0, 2.0, 6.0, 1.0]
        
        try:
            result = solution.countSmaller(nums_float)
            # If it works, should match integer equivalent
            nums_int = [5, 2, 6, 1]
            expected = solution.countSmaller(nums_int)
            assert result == expected
        except (TypeError, ValueError):
            # This is also acceptable behavior
            pass


class TestPerformanceCharacteristics:
    """Test performance characteristics and scalability."""
    
    @pytest.fixture
    def solution(self):
        """Fixture providing Solution instance."""
        return Solution()
    
    def test_small_array_performance(self, solution):
        """Test performance with small arrays."""
        test_sizes = [10, 50, 100]
        
        for size in test_sizes:
            nums = list(range(size, 0, -1))  # Worst case: decreasing order
            
            start_time = time.perf_counter()
            result = solution.countSmaller(nums)
            end_time = time.perf_counter()
            
            execution_time = end_time - start_time
            
            # Should complete quickly for small arrays
            assert execution_time < 1.0, f"Size {size} took too long: {execution_time}s"
            assert len(result) == size, f"Result length should match input size"
    
    def test_medium_array_performance(self, solution):
        """Test performance with medium arrays."""
        test_sizes = [500, 1000]
        
        for size in test_sizes:
            nums = list(range(size, 0, -1))  # Worst case
            
            start_time = time.perf_counter()
            result = solution.countSmaller(nums)
            end_time = time.perf_counter()
            
            execution_time = end_time - start_time
            
            # Should complete reasonably quickly for medium arrays
            assert execution_time < 5.0, f"Size {size} took too long: {execution_time}s"
            assert len(result) == size, f"Result length should match input size"
    
    def test_performance_different_patterns(self, solution):
        """Test performance with different input patterns."""
        size = 200
        patterns = [
            ("sorted_asc", list(range(size))),
            ("sorted_desc", list(range(size, 0, -1))),
            ("alternating", [i if i % 2 == 0 else size - i for i in range(size)]),
            ("duplicates", [i // 10 for i in range(size)])
        ]
        
        for pattern_name, nums in patterns:
            start_time = time.perf_counter()
            result = solution.countSmaller(nums)
            end_time = time.perf_counter()
            
            execution_time = end_time - start_time
            
            # All patterns should complete in reasonable time
            assert execution_time < 3.0, f"Pattern {pattern_name} took too long: {execution_time}s"
            assert len(result) == size, f"Pattern {pattern_name} result length incorrect"
    
    def test_memory_efficiency(self, solution):
        """Test memory efficiency of the solution."""
        size = 1000
        nums = list(range(size))
        
        # Should handle this size without memory issues
        result = solution.countSmaller(nums)
        
        assert result is not None, "Should return valid result"
        assert len(result) == size, "Should return correct length result"
    
    def test_worst_case_performance(self, solution):
        """Test worst-case performance (reverse sorted array)."""
        size = 300
        nums = list(range(size, 0, -1))  # Reverse sorted - worst case for BST
        
        start_time = time.perf_counter()
        result = solution.countSmaller(nums)
        end_time = time.perf_counter()
        
        execution_time = end_time - start_time
        
        # Even worst case should complete in reasonable time
        assert execution_time < 10.0, f"Worst case took too long: {execution_time}s"
        
        # Verify correctness of worst case
        expected = list(range(size - 1, -1, -1))
        assert result == expected, "Worst case result incorrect"


class TestAlgorithmCorrectness:
    """Test algorithmic correctness and mathematical properties."""
    
    @pytest.fixture
    def solution(self):
        """Fixture providing Solution instance."""
        return Solution()
    
    def test_result_array_length(self, solution):
        """Test that result array has same length as input."""
        test_cases = [
            [1],
            [1, 2],
            [3, 1, 4, 1, 5],
            list(range(20))
        ]
        
        for nums in test_cases:
            result = solution.countSmaller(nums)
            assert len(result) == len(nums), f"Result length mismatch for {nums}"
    
    def test_last_element_always_zero(self, solution):
        """Test that last element of result is always 0."""
        test_cases = [
            [5],
            [1, 2],
            [5, 2, 6, 1],
            [10, 5, 8, 3, 9, 1],
            list(range(10, 0, -1))
        ]
        
        for nums in test_cases:
            result = solution.countSmaller(nums)
            assert result[-1] == 0, f"Last element should be 0 for {nums}, got {result}"
    
    def test_non_negative_counts(self, solution):
        """Test that all counts are non-negative."""
        test_cases = [
            [5, 2, 6, 1],
            [-5, -2, -6, -1],
            [0, 1, -1, 2],
            list(range(-10, 11))
        ]
        
        for nums in test_cases:
            result = solution.countSmaller(nums)
            for i, count in enumerate(result):
                assert count >= 0, f"Negative count {count} at index {i} for {nums}"
    
    def test_maximum_possible_count(self, solution):
        """Test that counts don't exceed maximum possible values."""
        test_cases = [
            [5, 4, 3, 2, 1],  # Decreasing: max counts
            [1, 2, 3, 4, 5],  # Increasing: min counts
            [3, 1, 4, 1, 5, 9, 2, 6]  # Mixed
        ]
        
        for nums in test_cases:
            result = solution.countSmaller(nums)
            for i, count in enumerate(result):
                max_possible = len(nums) - i - 1
                assert count <= max_possible, f"Count {count} exceeds max {max_possible} at index {i}"
    
    def test_correctness_with_brute_force_verification(self, solution):
        """Test correctness by comparing with brute force approach."""
        test_cases = [
            [5, 2, 6, 1],
            [1, 2, 3, 4, 5],
            [5, 4, 3, 2, 1],
            [2, 1, 2, 1],
            [0, -1, 1, -2, 2]
        ]
        
        def brute_force_count_smaller(nums):
            """Brute force O(n²) solution for verification."""
            result = []
            for i in range(len(nums)):
                count = 0
                for j in range(i + 1, len(nums)):
                    if nums[j] < nums[i]:
                        count += 1
                result.append(count)
            return result
        
        for nums in test_cases:
            result = solution.countSmaller(nums)
            expected = brute_force_count_smaller(nums)
            assert result == expected, f"Mismatch for {nums}: got {result}, expected {expected}"


class TestTreeStructureAndInsertion:
    """Test the internal tree structure and insertion logic."""
    
    @pytest.fixture
    def solution(self):
        """Fixture providing Solution instance."""
        return Solution()
    
    def test_insert_node_functionality(self, solution):
        """Test insertNode method functionality."""
        # Create initial tree with root
        root = TreeNode(5)
        
        # Insert smaller value (should go left)
        count = solution.insertNode(root, 3)
        assert count == 0  # No smaller elements to the right
        assert root.left is not None
        assert root.left.val == 3
        assert root.count == 2  # Root count should increase
        
        # Insert larger value (should go right)
        count = solution.insertNode(root, 7)
        assert count == 2  # 2 elements (root and left child) are smaller
        assert root.right is not None
        assert root.right.val == 7
    
    def test_insert_node_equal_values(self, solution):
        """Test insertNode with equal values."""
        root = TreeNode(5)
        
        # Insert equal value (should go left)
        count = solution.insertNode(root, 5)
        assert count == 0  # No smaller elements
        assert root.left is not None
        assert root.left.val == 5
        assert root.count == 2
    
    def test_tree_balance_characteristics(self, solution):
        """Test characteristics of the built tree structure."""
        # Test with sorted input (worst case for BST)
        nums = [1, 2, 3, 4, 5]
        result = solution.countSmaller(nums)
        
        # Should still produce correct result despite unbalanced tree
        expected = [0, 0, 0, 0, 0]
        assert result == expected
    
    def test_tree_building_process(self, solution):
        """Test the tree building process step by step."""
        nums = [3, 1, 4, 2]
        
        # Manual verification of tree building
        # Start with last element: 2
        # Insert 4: 4 > 2, count = 1 (2 is smaller)
        # Insert 1: 1 < 4, 1 < 2, count = 0
        # Insert 3: 3 > 2, 3 < 4, count = 1 (2 is smaller)
        
        result = solution.countSmaller(nums)
        expected = [2, 0, 1, 0]  # Corrected expected value
        assert result == expected


class TestRegressionAndStabilityTests:
    """Regression tests to catch potential future bugs."""
    
    @pytest.fixture
    def solution(self):
        """Fixture providing Solution instance."""
        return Solution()
    
    def test_known_correct_results(self, solution):
        """Test against known correct results to prevent regression."""
        known_test_cases = [
            ([], []),
            ([1], [0]),
            ([2, 1], [1, 0]),
            ([1, 2], [0, 0]),
            ([5, 2, 6, 1], [2, 1, 1, 0]),
            ([1, 2, 3, 4, 5], [0, 0, 0, 0, 0]),
            ([5, 4, 3, 2, 1], [4, 3, 2, 1, 0]),
            ([2, 1, 2, 1], [2, 0, 1, 0])
        ]
        
        for nums, expected in known_test_cases:
            result = solution.countSmaller(nums)
            assert result == expected, f"Regression: {nums} expected {expected}, got {result}"
    
    def test_stability_across_multiple_runs(self, solution):
        """Test that multiple runs return consistent results."""
        test_cases = [
            [5, 2, 6, 1],
            [1, 2, 3, 4, 5],
            [5, 4, 3, 2, 1]
        ]
        
        for nums in test_cases:
            # Run multiple times
            results = [solution.countSmaller(nums.copy()) for _ in range(5)]
            
            # All results should be identical
            first_result = results[0]
            for i, result in enumerate(results[1:], 1):
                assert result == first_result, f"Inconsistent result on run {i+1} for {nums}"
    
    def test_complex_realistic_scenarios(self, solution):
        """Test with complex realistic scenarios."""
        # Stock prices scenario
        stock_prices = [100, 80, 60, 70, 60, 75, 85]
        result = solution.countSmaller(stock_prices)
        assert len(result) == len(stock_prices)
        assert result[-1] == 0
        assert all(count >= 0 for count in result)
        
        # Test scores scenario
        test_scores = [95, 87, 92, 78, 85, 90, 88]
        result = solution.countSmaller(test_scores)
        assert len(result) == len(test_scores)
        assert result[-1] == 0
        assert all(count >= 0 for count in result)
    
    def test_boundary_transitions_detailed(self, solution):
        """Test detailed boundary transitions."""
        # Transitions around specific values
        boundary_cases = [
            [-1, 0, 1],
            [0, 0, 0],
            [1, 1, 1],
            [-5, -5, 5, 5],
            [10, -10, 10, -10]
        ]
        
        for nums in boundary_cases:
            result = solution.countSmaller(nums)
            
            # Basic validity checks
            assert len(result) == len(nums), f"Length mismatch for {nums}"
            assert result[-1] == 0, f"Last element should be 0 for {nums}"
            assert all(count >= 0 for count in result), f"Negative counts for {nums}"


if __name__ == "__main__":
    # Run tests if script is executed directly
    pytest.main([__file__, "-v", "--tb=short"])
