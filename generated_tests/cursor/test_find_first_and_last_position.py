"""
Comprehensive pytest unit tests for find_first_and_last_position.py

This test suite provides complete coverage of the Find First and Last Position implementation
including edge cases, boundary conditions, performance tests, and error handling.

Problem: Given an array of integers nums sorted in non-decreasing order, find the starting 
and ending position of a given target value. If target is not found, return [-1, -1].
"""

import pytest
import time
from typing import List
from leetcode_problems.find_first_and_last_position import Solution


class TestSolutionBasicFunctionality:
    """Test basic functionality of the Solution class."""
    
    @pytest.fixture
    def solution(self):
        """Fixture providing Solution instance."""
        return Solution()
    
    def test_empty_array(self, solution):
        """Test with empty array."""
        nums = []
        target = 5
        result = solution.searchRange(nums, target)
        assert result == [-1, -1]
    
    def test_single_element_found(self, solution):
        """Test with single element array where target is found."""
        nums = [5]
        target = 5
        result = solution.searchRange(nums, target)
        assert result == [0, 0]
    
    def test_single_element_not_found(self, solution):
        """Test with single element array where target is not found."""
        nums = [5]
        target = 3
        result = solution.searchRange(nums, target)
        assert result == [-1, -1]
    
    def test_target_not_in_array(self, solution):
        """Test when target is not in the array."""
        nums = [1, 2, 3, 4, 6, 7, 8]
        target = 5
        result = solution.searchRange(nums, target)
        assert result == [-1, -1]
    
    def test_single_occurrence(self, solution):
        """Test when target appears exactly once."""
        nums = [1, 2, 3, 4, 5, 6, 7]
        target = 4
        result = solution.searchRange(nums, target)
        assert result == [3, 3]
    
    def test_multiple_occurrences_middle(self, solution):
        """Test when target appears multiple times in the middle."""
        nums = [1, 2, 3, 3, 3, 4, 5]
        target = 3
        result = solution.searchRange(nums, target)
        assert result == [2, 4]
    
    def test_multiple_occurrences_beginning(self, solution):
        """Test when target appears multiple times at the beginning."""
        nums = [1, 1, 1, 2, 3, 4, 5]
        target = 1
        result = solution.searchRange(nums, target)
        assert result == [0, 2]
    
    def test_multiple_occurrences_end(self, solution):
        """Test when target appears multiple times at the end."""
        nums = [1, 2, 3, 4, 5, 5, 5]
        target = 5
        result = solution.searchRange(nums, target)
        assert result == [4, 6]
    
    def test_all_elements_same(self, solution):
        """Test when all elements in array are the same as target."""
        nums = [3, 3, 3, 3, 3]
        target = 3
        result = solution.searchRange(nums, target)
        assert result == [0, 4]
    
    def test_two_elements_both_target(self, solution):
        """Test with two elements, both are target."""
        nums = [2, 2]
        target = 2
        result = solution.searchRange(nums, target)
        assert result == [0, 1]
    
    def test_two_elements_first_target(self, solution):
        """Test with two elements, first is target."""
        nums = [2, 3]
        target = 2
        result = solution.searchRange(nums, target)
        assert result == [0, 0]
    
    def test_two_elements_second_target(self, solution):
        """Test with two elements, second is target."""
        nums = [1, 2]
        target = 2
        result = solution.searchRange(nums, target)
        assert result == [1, 1]


class TestEdgeCasesAndBoundaryConditions:
    """Test edge cases and boundary conditions."""
    
    @pytest.fixture
    def solution(self):
        """Fixture providing Solution instance."""
        return Solution()
    
    def test_target_smaller_than_all_elements(self, solution):
        """Test when target is smaller than all elements."""
        nums = [5, 6, 7, 8, 9]
        target = 3
        result = solution.searchRange(nums, target)
        assert result == [-1, -1]
    
    def test_target_larger_than_all_elements(self, solution):
        """Test when target is larger than all elements."""
        nums = [1, 2, 3, 4, 5]
        target = 10
        result = solution.searchRange(nums, target)
        assert result == [-1, -1]
    
    def test_target_at_first_position(self, solution):
        """Test when target is at the first position."""
        nums = [1, 2, 3, 4, 5]
        target = 1
        result = solution.searchRange(nums, target)
        assert result == [0, 0]
    
    def test_target_at_last_position(self, solution):
        """Test when target is at the last position."""
        nums = [1, 2, 3, 4, 5]
        target = 5
        result = solution.searchRange(nums, target)
        assert result == [4, 4]
    
    def test_large_array_single_occurrence(self, solution):
        """Test with large array and single occurrence."""
        nums = list(range(1, 1001))  # [1, 2, 3, ..., 1000]
        target = 500
        result = solution.searchRange(nums, target)
        assert result == [499, 499]  # 0-indexed
    
    def test_large_array_multiple_occurrences(self, solution):
        """Test with large array and multiple occurrences."""
        nums = [1] * 100 + [2] * 200 + [3] * 300 + [4] * 400
        target = 3
        result = solution.searchRange(nums, target)
        assert result == [300, 599]  # positions 300-599 contain value 3
    
    def test_negative_numbers(self, solution):
        """Test with negative numbers."""
        nums = [-5, -3, -1, 0, 1, 3, 5]
        target = -3
        result = solution.searchRange(nums, target)
        assert result == [1, 1]
    
    def test_negative_target_multiple_occurrences(self, solution):
        """Test with negative target appearing multiple times."""
        nums = [-5, -5, -3, -3, -3, -1, 0]
        target = -3
        result = solution.searchRange(nums, target)
        assert result == [2, 4]
    
    def test_zero_target(self, solution):
        """Test with zero as target."""
        nums = [-2, -1, 0, 0, 0, 1, 2]
        target = 0
        result = solution.searchRange(nums, target)
        assert result == [2, 4]
    
    def test_duplicates_throughout_array(self, solution):
        """Test array with many duplicate sections."""
        nums = [1, 1, 2, 2, 2, 3, 3, 4, 4, 4, 4, 5]
        target = 4
        result = solution.searchRange(nums, target)
        assert result == [7, 10]


class TestSpecialNumericalScenarios:
    """Test scenarios with special numerical values."""
    
    @pytest.fixture
    def solution(self):
        """Fixture providing Solution instance."""
        return Solution()
    
    def test_large_numbers(self, solution):
        """Test with large numbers."""
        nums = [1000000, 2000000, 3000000, 3000000, 4000000]
        target = 3000000
        result = solution.searchRange(nums, target)
        assert result == [2, 3]
    
    def test_very_large_numbers(self, solution):
        """Test with very large numbers."""
        large_num = 10**9
        nums = [large_num - 1, large_num, large_num, large_num + 1]
        target = large_num
        result = solution.searchRange(nums, target)
        assert result == [1, 2]
    
    def test_maximum_integer_values(self, solution):
        """Test with maximum integer values."""
        max_int = 2**31 - 1
        nums = [max_int - 2, max_int - 1, max_int, max_int]
        target = max_int
        result = solution.searchRange(nums, target)
        assert result == [2, 3]
    
    def test_minimum_integer_values(self, solution):
        """Test with minimum integer values."""
        min_int = -(2**31)
        nums = [min_int, min_int, min_int + 1, min_int + 2]
        target = min_int
        result = solution.searchRange(nums, target)
        assert result == [0, 1]
    
    def test_mixed_large_and_small_numbers(self, solution):
        """Test with mix of large and small numbers."""
        nums = [-1000000, -1, 0, 1, 1000000, 1000000, 1000000]
        target = 1000000
        result = solution.searchRange(nums, target)
        assert result == [4, 6]


class TestInputValidationAndErrorHandling:
    """Test input validation and error handling."""
    
    @pytest.fixture
    def solution(self):
        """Fixture providing Solution instance."""
        return Solution()
    
    def test_none_array(self, solution):
        """Test handling of None array."""
        nums = None
        target = 5
        result = solution.searchRange(nums, target)
        assert result == [-1, -1]
    
    def test_non_list_input(self, solution):
        """Test handling of non-list input for nums."""
        # String input - raises TypeError during comparison
        with pytest.raises(TypeError):
            solution.searchRange("123", 5)
        
        # Integer input - raises TypeError (no len())
        with pytest.raises(TypeError):
            solution.searchRange(123, 5)
        
        # Dictionary input - raises KeyError during indexing
        with pytest.raises(KeyError):
            solution.searchRange({'a': 'b'}, 5)
        
        # Tuple input works (supports indexing and len())
        result = solution.searchRange((1, 2, 3), 2)
        assert result == [1, 1], "Tuple should work as it supports indexing"
    
    def test_non_integer_target(self, solution):
        """Test handling of non-integer target."""
        nums = [1, 2, 3, 4, 5]
        invalid_targets = ["5", 5.0, None, [5]]
        
        for invalid_target in invalid_targets:
            try:
                result = solution.searchRange(nums, invalid_target)
                # If it works (e.g., 5.0 might be comparable), verify result is valid
                assert isinstance(result, list) and len(result) == 2
            except (TypeError, ValueError):
                # This is also acceptable behavior
                pass
    
    def test_non_integer_array_elements(self, solution):
        """Test handling of non-integer array elements."""
        nums = [1, 2, "3", 4, 5]
        target = 3
        
        with pytest.raises((TypeError, ValueError)):
            solution.searchRange(nums, target)
    
    def test_mixed_types_in_array(self, solution):
        """Test handling of mixed types in array."""
        nums = [1, 2.5, 3, None, 5]
        target = 3
        
        with pytest.raises((TypeError, ValueError)):
            solution.searchRange(nums, target)
    
    def test_unsorted_array(self, solution):
        """Test behavior with unsorted array (undefined behavior)."""
        nums = [3, 1, 4, 1, 5, 9, 2]
        target = 1
        
        # Algorithm assumes sorted array, so result might be incorrect
        result = solution.searchRange(nums, target)
        assert isinstance(result, list) and len(result) == 2
        # We don't assert correctness since input violates preconditions


class TestPerformanceCharacteristics:
    """Test performance characteristics and scalability."""
    
    @pytest.fixture
    def solution(self):
        """Fixture providing Solution instance."""
        return Solution()
    
    def test_small_array_performance(self, solution):
        """Test performance with small arrays."""
        test_cases = [
            ([1, 2, 3, 4, 5], 3),
            ([1, 1, 1, 1, 1], 1),
            ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5),
            (list(range(50)), 25)
        ]
        
        for nums, target in test_cases:
            start_time = time.perf_counter()
            result = solution.searchRange(nums, target)
            end_time = time.perf_counter()
            
            execution_time = end_time - start_time
            
            # Should complete very quickly for small arrays
            assert execution_time < 0.1, f"Small array took too long: {execution_time}s"
            assert isinstance(result, list) and len(result) == 2
    
    def test_medium_array_performance(self, solution):
        """Test performance with medium arrays."""
        # Medium-sized arrays
        nums = list(range(10000))
        target = 5000
        
        start_time = time.perf_counter()
        result = solution.searchRange(nums, target)
        end_time = time.perf_counter()
        
        execution_time = end_time - start_time
        
        # Should complete quickly due to O(log n) complexity
        assert execution_time < 0.1, f"Medium array took too long: {execution_time}s"
        assert result == [5000, 5000]
    
    def test_large_array_performance(self, solution):
        """Test performance with large arrays."""
        # Large array
        nums = list(range(100000))
        target = 50000
        
        start_time = time.perf_counter()
        result = solution.searchRange(nums, target)
        end_time = time.perf_counter()
        
        execution_time = end_time - start_time
        
        # Should still complete quickly due to O(log n) complexity
        assert execution_time < 0.5, f"Large array took too long: {execution_time}s"
        assert result == [50000, 50000]
    
    def test_performance_with_many_duplicates(self, solution):
        """Test performance when array has many duplicate values."""
        # Array with many duplicates
        nums = [1] * 50000 + [2] * 50000
        target = 1
        
        start_time = time.perf_counter()
        result = solution.searchRange(nums, target)
        end_time = time.perf_counter()
        
        execution_time = end_time - start_time
        
        # Should handle duplicates efficiently
        assert execution_time < 0.5, f"Duplicate-heavy array took too long: {execution_time}s"
        assert result == [0, 49999]
    
    def test_worst_case_performance(self, solution):
        """Test worst-case performance scenario."""
        # Worst case: target not found in large array
        nums = list(range(100000))
        target = -1  # Not in array
        
        start_time = time.perf_counter()
        result = solution.searchRange(nums, target)
        end_time = time.perf_counter()
        
        execution_time = end_time - start_time
        
        # Should still be fast due to binary search
        assert execution_time < 0.5, f"Worst case took too long: {execution_time}s"
        assert result == [-1, -1]
    
    def test_binary_search_efficiency(self, solution):
        """Test that algorithm achieves O(log n) time complexity."""
        # Test with progressively larger arrays
        sizes = [1000, 10000, 100000]
        times = []
        
        for size in sizes:
            nums = list(range(size))
            target = size // 2
            
            start_time = time.perf_counter()
            solution.searchRange(nums, target)
            end_time = time.perf_counter()
            
            times.append(end_time - start_time)
        
        # With O(log n) complexity, time shouldn't grow dramatically
        # Even 100x size increase should be manageable
        assert times[-1] < times[0] * 50, "Time complexity appears worse than O(log n)"


class TestAlgorithmCorrectness:
    """Test algorithmic correctness and mathematical properties."""
    
    @pytest.fixture
    def solution(self):
        """Fixture providing Solution instance."""
        return Solution()
    
    def test_result_format_consistency(self, solution):
        """Test that results always follow expected format."""
        test_cases = [
            ([], 1),
            ([1], 1),
            ([1], 2),
            ([1, 2, 3], 2),
            ([1, 1, 1], 1),
            ([1, 2, 2, 2, 3], 2)
        ]
        
        for nums, target in test_cases:
            result = solution.searchRange(nums, target)
            
            # Should always return list of exactly 2 integers
            assert isinstance(result, list), f"Result should be list for {nums}, {target}"
            assert len(result) == 2, f"Result should have length 2 for {nums}, {target}"
            assert all(isinstance(x, int) for x in result), f"Result should contain integers for {nums}, {target}"
    
    def test_range_validity(self, solution):
        """Test that returned ranges are valid."""
        test_cases = [
            ([1, 2, 3, 4, 5], 3),
            ([1, 1, 2, 2, 2, 3], 2),
            ([5, 5, 5, 5, 5], 5),
            ([1, 2, 3, 4, 5, 6, 7], 4)
        ]
        
        for nums, target in test_cases:
            result = solution.searchRange(nums, target)
            first, last = result
            
            if first != -1:  # Target found
                assert 0 <= first <= last < len(nums), f"Invalid range for {nums}, {target}: {result}"
                assert nums[first] == target, f"First position incorrect for {nums}, {target}"
                assert nums[last] == target, f"Last position incorrect for {nums}, {target}"
                
                # Check that range is minimal (no target outside range)
                if first > 0:
                    assert nums[first - 1] != target, f"Range not minimal (left) for {nums}, {target}"
                if last < len(nums) - 1:
                    assert nums[last + 1] != target, f"Range not minimal (right) for {nums}, {target}"
            else:  # Target not found
                assert last == -1, f"Inconsistent not-found result for {nums}, {target}: {result}"
    
    def test_completeness_property(self, solution):
        """Test that all occurrences are captured in the range."""
        test_cases = [
            ([1, 2, 2, 2, 3], 2),
            ([5, 5, 5, 5, 5], 5),
            ([1, 3, 3, 3, 3, 3, 5], 3),
            ([0, 1, 1, 1, 1, 1, 1, 2], 1)
        ]
        
        for nums, target in test_cases:
            result = solution.searchRange(nums, target)
            first, last = result
            
            if first != -1:
                # Count actual occurrences
                actual_count = nums.count(target)
                range_count = last - first + 1
                
                assert range_count == actual_count, (
                    f"Range doesn't capture all occurrences for {nums}, {target}: "
                    f"range={result}, actual_count={actual_count}, range_count={range_count}"
                )
    
    def test_boundary_correctness(self, solution):
        """Test correctness at array boundaries."""
        # Target at beginning
        nums = [1, 1, 2, 3, 4]
        result = solution.searchRange(nums, 1)
        assert result == [0, 1]
        
        # Target at end
        nums = [1, 2, 3, 4, 4]
        result = solution.searchRange(nums, 4)
        assert result == [3, 4]
        
        # Single element at beginning
        nums = [1, 2, 3, 4, 5]
        result = solution.searchRange(nums, 1)
        assert result == [0, 0]
        
        # Single element at end
        nums = [1, 2, 3, 4, 5]
        result = solution.searchRange(nums, 5)
        assert result == [4, 4]


class TestRegressionAndStabilityTests:
    """Regression tests to catch potential future bugs."""
    
    @pytest.fixture
    def solution(self):
        """Fixture providing Solution instance."""
        return Solution()
    
    def test_known_correct_results(self, solution):
        """Test against known correct results to prevent regression."""
        known_cases = {
            (tuple([]), 1): [-1, -1],
            (tuple([1]), 1): [0, 0],
            (tuple([1]), 2): [-1, -1],
            (tuple([1, 2, 3]), 2): [1, 1],
            (tuple([1, 1, 1]), 1): [0, 2],
            (tuple([1, 2, 2, 2, 3]), 2): [1, 3],
            (tuple([5, 7, 7, 8, 8, 10]), 8): [3, 4],
            (tuple([5, 7, 7, 8, 8, 10]), 6): [-1, -1],
            (tuple([1, 2, 3, 4, 5, 6]), 4): [3, 3]
        }
        
        for (nums_tuple, target), expected in known_cases.items():
            nums = list(nums_tuple)
            result = solution.searchRange(nums, target)
            assert result == expected, (
                f"Regression: searchRange({nums}, {target}) expected {expected}, got {result}"
            )
    
    def test_stability_across_multiple_calls(self, solution):
        """Test that multiple calls return consistent results."""
        test_cases = [
            ([1, 2, 2, 2, 3], 2),
            ([5, 7, 7, 8, 8, 10], 8),
            ([1, 1, 1, 1, 1], 1),
            ([1, 2, 3, 4, 5], 6)
        ]
        
        for nums, target in test_cases:
            # Call function multiple times
            results = [solution.searchRange(nums.copy(), target) for _ in range(5)]
            
            # All results should be identical
            first_result = results[0]
            for i, result in enumerate(results[1:], 1):
                assert result == first_result, (
                    f"Inconsistent result on call {i+1} for searchRange({nums}, {target})"
                )
    
    def test_complex_realistic_scenarios(self, solution):
        """Test with complex realistic scenarios."""
        # Realistic data scenarios
        test_cases = [
            # Student scores (many duplicates)
            ([65, 70, 75, 75, 75, 80, 85, 90, 95], 75),
            # Timestamps (sorted, some duplicates)
            ([1000, 1005, 1010, 1010, 1015, 1020, 1025], 1010),
            # Product IDs (sorted, sparse)
            ([101, 203, 305, 407, 509, 611, 713], 407),
            # Binary-like data
            ([0, 0, 0, 1, 1, 1, 1], 1)
        ]
        
        for nums, target in test_cases:
            result = solution.searchRange(nums, target)
            assert isinstance(result, list) and len(result) == 2
            
            # Verify correctness
            first, last = result
            if first != -1:
                assert 0 <= first <= last < len(nums)
                assert nums[first] == target and nums[last] == target
    
    def test_edge_case_preservation(self, solution):
        """Test that edge cases continue to work correctly."""
        edge_cases = [
            # Empty array
            ([], 1),
            # Single element found
            ([42], 42),
            # Single element not found
            ([42], 43),
            # All elements same
            ([7, 7, 7, 7], 7),
            # Two elements
            ([1, 2], 1),
            ([1, 2], 2),
            ([1, 1], 1),
            # Large range
            ([1] * 1000, 1),
        ]
        
        for nums, target in edge_cases:
            result = solution.searchRange(nums, target)
            assert isinstance(result, list) and len(result) == 2
            
            # Verify basic correctness properties
            first, last = result
            if first == -1:
                assert last == -1
                assert target not in nums
            else:
                assert 0 <= first <= last < len(nums)
                assert nums[first] == target
                assert nums[last] == target


if __name__ == "__main__":
    # Run tests if script is executed directly
    pytest.main([__file__, "-v", "--tb=short"])
