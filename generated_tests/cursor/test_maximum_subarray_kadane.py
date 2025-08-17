"""
Comprehensive pytest unit tests for Maximum Subarray (Kadane's Algorithm) implementation.

Tests cover:
- Complete code path coverage
- Edge cases and boundary conditions
- Performance considerations
- Error handling validation
- Algorithm correctness verification
- Various array patterns and compositions
"""

import pytest
import random
from leetcode_problems.maximum_subarray_kadane import Solution


class TestMaxSubArrayBasicFunctionality:
    """Test suite for basic functionality."""
    
    def setup_method(self):
        """Set up test instance."""
        self.solution = Solution()
    
    def test_empty_array(self):
        """Test with empty array."""
        nums = []
        result = self.solution.maxSubArray(nums)
        assert result == 0
    
    def test_single_positive_element(self):
        """Test with single positive element."""
        nums = [5]
        result = self.solution.maxSubArray(nums)
        assert result == 5
    
    def test_single_negative_element(self):
        """Test with single negative element."""
        nums = [-3]
        result = self.solution.maxSubArray(nums)
        assert result == -3
    
    def test_single_zero_element(self):
        """Test with single zero element."""
        nums = [0]
        result = self.solution.maxSubArray(nums)
        assert result == 0
    
    def test_all_positive_numbers(self):
        """Test with all positive numbers."""
        nums = [1, 2, 3, 4, 5]
        result = self.solution.maxSubArray(nums)
        assert result == 15  # Sum of all elements
    
    def test_all_negative_numbers(self):
        """Test with all negative numbers."""
        nums = [-5, -2, -8, -1, -4]
        result = self.solution.maxSubArray(nums)
        assert result == -1  # Maximum single element
    
    def test_mixed_positive_negative(self):
        """Test with mixed positive and negative numbers."""
        nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
        result = self.solution.maxSubArray(nums)
        assert result == 6  # [4, -1, 2, 1]
    
    def test_leetcode_example_1(self):
        """Test with LeetCode example 1."""
        nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
        result = self.solution.maxSubArray(nums)
        assert result == 6  # [4, -1, 2, 1]
    
    def test_leetcode_example_2(self):
        """Test with LeetCode example 2."""
        nums = [1]
        result = self.solution.maxSubArray(nums)
        assert result == 1
    
    def test_leetcode_example_3(self):
        """Test with LeetCode example 3."""
        nums = [5, 4, -1, 7, 8]
        result = self.solution.maxSubArray(nums)
        assert result == 23  # Sum of all elements


class TestMaxSubArrayEdgeCases:
    """Test suite for edge cases."""
    
    def setup_method(self):
        """Set up test instance."""
        self.solution = Solution()
    
    def test_two_elements_both_positive(self):
        """Test with two positive elements."""
        nums = [3, 7]
        result = self.solution.maxSubArray(nums)
        assert result == 10  # Sum of both
    
    def test_two_elements_both_negative(self):
        """Test with two negative elements."""
        nums = [-5, -2]
        result = self.solution.maxSubArray(nums)
        assert result == -2  # Maximum single element
    
    def test_two_elements_mixed(self):
        """Test with two mixed elements."""
        nums = [-5, 3]
        result = self.solution.maxSubArray(nums)
        assert result == 3  # Second element only
    
    def test_alternating_positive_negative(self):
        """Test with alternating positive and negative."""
        nums = [1, -1, 1, -1, 1]
        result = self.solution.maxSubArray(nums)
        assert result == 1  # Any single positive element
    
    def test_large_positive_followed_by_negative(self):
        """Test large positive followed by smaller negative."""
        nums = [10, -3, 2]
        result = self.solution.maxSubArray(nums)
        assert result == 10  # [10] is the maximum subarray
    
    def test_large_negative_followed_by_positive(self):
        """Test large negative followed by positive."""
        nums = [-10, 5, 3]
        result = self.solution.maxSubArray(nums)
        assert result == 8  # [5, 3]
    
    def test_zeros_only(self):
        """Test array with only zeros."""
        nums = [0, 0, 0, 0]
        result = self.solution.maxSubArray(nums)
        assert result == 0
    
    def test_zeros_mixed_with_negatives(self):
        """Test zeros mixed with negative numbers."""
        nums = [-3, 0, -1, 0, -2]
        result = self.solution.maxSubArray(nums)
        assert result == 0  # Zero is maximum
    
    def test_zeros_mixed_with_positives(self):
        """Test zeros mixed with positive numbers."""
        nums = [0, 2, 0, 3, 0]
        result = self.solution.maxSubArray(nums)
        assert result == 5  # [0, 2, 0, 3, 0] or [2, 0, 3]


class TestMaxSubArrayBoundaryConditions:
    """Test boundary conditions and special patterns."""
    
    def setup_method(self):
        """Set up test instance."""
        self.solution = Solution()
    
    def test_mountain_pattern(self):
        """Test mountain pattern (increasing then decreasing)."""
        nums = [1, 2, 3, 2, 1]
        result = self.solution.maxSubArray(nums)
        assert result == 9  # Sum of all elements
    
    def test_valley_pattern(self):
        """Test valley pattern (decreasing then increasing)."""
        nums = [3, 2, 1, 2, 3]
        result = self.solution.maxSubArray(nums)
        assert result == 11  # Sum of all elements
    
    def test_strictly_increasing(self):
        """Test strictly increasing array."""
        nums = [1, 2, 4, 8, 16]
        result = self.solution.maxSubArray(nums)
        assert result == 31  # Sum of all elements
    
    def test_strictly_decreasing_positive(self):
        """Test strictly decreasing positive array."""
        nums = [16, 8, 4, 2, 1]
        result = self.solution.maxSubArray(nums)
        assert result == 31  # Sum of all elements
    
    def test_strictly_decreasing_negative(self):
        """Test strictly decreasing negative array."""
        nums = [-1, -2, -4, -8, -16]
        result = self.solution.maxSubArray(nums)
        assert result == -1  # Maximum single element
    
    def test_plateau_pattern(self):
        """Test plateau pattern (flat in middle)."""
        nums = [1, 5, 5, 5, 1]
        result = self.solution.maxSubArray(nums)
        assert result == 17  # Sum of all elements
    
    def test_single_peak(self):
        """Test single peak surrounded by negatives."""
        nums = [-2, -1, 10, -1, -2]
        result = self.solution.maxSubArray(nums)
        assert result == 10  # Just the peak
    
    def test_multiple_peaks(self):
        """Test multiple peaks separated by valleys."""
        nums = [5, -3, 5, -3, 5]
        result = self.solution.maxSubArray(nums)
        assert result == 9  # [5, -3, 5, -3, 5]
    
    def test_gradual_decline_then_rise(self):
        """Test gradual decline followed by rise."""
        nums = [10, 5, 0, -5, -10, 8, 15]
        result = self.solution.maxSubArray(nums)
        assert result == 23  # [8, 15]
    
    def test_sandwich_pattern(self):
        """Test positive-negative-positive sandwich."""
        nums = [3, -1, 4]
        result = self.solution.maxSubArray(nums)
        assert result == 6  # [3, -1, 4]


class TestMaxSubArrayParametrized:
    """Parametrized tests for comprehensive coverage."""
    
    def setup_method(self):
        """Set up test instance."""
        self.solution = Solution()
    
    @pytest.mark.parametrize("nums,expected", [
        ([1], 1),
        ([0], 0),
        ([-1], -1),
        ([1, 2], 3),
        ([-1, -2], -1),
        ([1, -1], 1),
        ([-1, 1], 1),
        ([1, 2, 3], 6),
        ([-1, -2, -3], -1),
        ([5, -3, 5], 7),
        ([1, -3, 2, 1, -1], 3),
        ([2, -3, 4, -1, 2, 1], 6),
    ])
    def test_various_small_arrays(self, nums, expected):
        """Test various small arrays with known results."""
        result = self.solution.maxSubArray(nums)
        assert result == expected
    
    @pytest.mark.parametrize("size", [1, 2, 5, 10, 100])
    def test_all_ones_various_sizes(self, size):
        """Test arrays of all ones with various sizes."""
        nums = [1] * size
        result = self.solution.maxSubArray(nums)
        assert result == size
    
    @pytest.mark.parametrize("size", [1, 2, 5, 10, 100])
    def test_all_negative_ones_various_sizes(self, size):
        """Test arrays of all -1s with various sizes."""
        nums = [-1] * size
        result = self.solution.maxSubArray(nums)
        assert result == -1  # Single element is maximum
    
    @pytest.mark.parametrize("value", [-100, -50, -1, 0, 1, 50, 100])
    def test_single_element_various_values(self, value):
        """Test single element arrays with various values."""
        nums = [value]
        result = self.solution.maxSubArray(nums)
        assert result == value


class TestMaxSubArrayPerformance:
    """Performance tests for large arrays."""
    
    def setup_method(self):
        """Set up test instance."""
        self.solution = Solution()
    
    def test_large_array_all_positive(self):
        """Test performance with large array of positive numbers."""
        size = 10000
        nums = list(range(1, size + 1))
        
        import time
        start_time = time.time()
        result = self.solution.maxSubArray(nums)
        end_time = time.time()
        
        expected = size * (size + 1) // 2  # Sum of 1 to size
        assert result == expected
        assert end_time - start_time < 1.0  # Should complete within 1 second
    
    def test_large_array_all_negative(self):
        """Test performance with large array of negative numbers."""
        size = 10000
        nums = [-i for i in range(1, size + 1)]
        
        import time
        start_time = time.time()
        result = self.solution.maxSubArray(nums)
        end_time = time.time()
        
        assert result == -1  # Maximum single element
        assert end_time - start_time < 1.0  # Should complete within 1 second
    
    def test_large_array_alternating(self):
        """Test performance with large alternating array."""
        size = 10000
        nums = [1 if i % 2 == 0 else -1 for i in range(size)]
        
        import time
        start_time = time.time()
        result = self.solution.maxSubArray(nums)
        end_time = time.time()
        
        assert result == 1  # Single positive element
        assert end_time - start_time < 1.0  # Should complete within 1 second
    
    def test_large_array_random_pattern(self):
        """Test performance with large random pattern."""
        random.seed(42)  # For reproducible tests
        size = 5000
        nums = [random.randint(-100, 100) for _ in range(size)]
        
        import time
        start_time = time.time()
        result = self.solution.maxSubArray(nums)
        end_time = time.time()
        
        assert isinstance(result, int)
        assert end_time - start_time < 1.0  # Should complete within 1 second
    
    def test_worst_case_performance(self):
        """Test worst-case performance scenario."""
        # Worst case might be alternating large positive/negative
        size = 5000
        nums = []
        for i in range(size):
            if i % 2 == 0:
                nums.append(1000)
            else:
                nums.append(-999)
        
        import time
        start_time = time.time()
        result = self.solution.maxSubArray(nums)
        end_time = time.time()
        
        assert isinstance(result, int)
        assert result > 0  # Should find positive subarray
        assert end_time - start_time < 1.0  # Should complete within 1 second


class TestMaxSubArrayErrorHandling:
    """Test error handling and edge conditions."""
    
    def setup_method(self):
        """Set up test instance."""
        self.solution = Solution()
    
    def test_none_input(self):
        """Test with None input."""
        result = self.solution.maxSubArray(None)
        assert result == 0  # Implementation returns 0 for falsy input
    
    def test_empty_list_input(self):
        """Test with empty list."""
        result = self.solution.maxSubArray([])
        assert result == 0  # Implementation returns 0 for empty list
    
    def test_false_input(self):
        """Test with False input."""
        result = self.solution.maxSubArray(False)
        assert result == 0  # Implementation returns 0 for falsy input
    
    def test_zero_input(self):
        """Test with zero input."""
        result = self.solution.maxSubArray(0)
        assert result == 0  # Implementation returns 0 for falsy input
    
    def test_string_input(self):
        """Test with string input."""
        try:
            # This might cause a TypeError or other error
            result = self.solution.maxSubArray("hello")
            # If it doesn't crash, verify the actual behavior
            assert result == 'o'  # Algorithm finds max character lexicographically
        except (TypeError, AttributeError):
            # If it crashes, that's acceptable behavior
            pass
    
    def test_non_list_iterable(self):
        """Test with non-list iterable."""
        try:
            # Test with tuple (should work)
            result = self.solution.maxSubArray((1, 2, 3))
            assert result == 6  # Should work like a list
        except (TypeError, AttributeError):
            # If it crashes, that's acceptable behavior
            pass
    
    def test_mixed_type_elements(self):
        """Test with mixed type elements."""
        try:
            # This should cause an error during max() operations
            result = self.solution.maxSubArray([1, "2", 3])
            assert isinstance(result, int)
        except (TypeError, AttributeError):
            # Expected behavior - can't compare int and string
            pass
    
    def test_float_elements(self):
        """Test with float elements."""
        nums = [1.5, -2.3, 4.7, -1.2, 3.8]
        result = self.solution.maxSubArray(nums)
        assert isinstance(result, float)
        assert abs(result - 7.3) < 0.001  # [4.7, -1.2, 3.8]


class TestMaxSubArrayAlgorithmCorrectness:
    """Test algorithm correctness and edge cases specific to Kadane's algorithm."""
    
    def setup_method(self):
        """Set up test instance."""
        self.solution = Solution()
    
    def test_kadane_reset_behavior(self):
        """Test Kadane's algorithm reset behavior."""
        # When cumulative sum becomes negative, algorithm should reset
        nums = [5, -10, 3, 4]
        result = self.solution.maxSubArray(nums)
        assert result == 7  # [3, 4], not [5, -10, 3, 4]
    
    def test_kadane_continuation_behavior(self):
        """Test Kadane's algorithm continuation behavior."""
        # When cumulative sum is positive, algorithm should continue
        nums = [2, -1, 3, -1, 4]
        result = self.solution.maxSubArray(nums)
        assert result == 7  # [2, -1, 3, -1, 4]
    
    def test_maximum_at_beginning(self):
        """Test when maximum subarray is at the beginning."""
        nums = [5, 4, -10, 1, 2]
        result = self.solution.maxSubArray(nums)
        assert result == 9  # [5, 4]
    
    def test_maximum_at_end(self):
        """Test when maximum subarray is at the end."""
        nums = [1, 2, -10, 5, 4]
        result = self.solution.maxSubArray(nums)
        assert result == 9  # [5, 4]
    
    def test_maximum_in_middle(self):
        """Test when maximum subarray is in the middle."""
        nums = [-1, 5, 4, -1]
        result = self.solution.maxSubArray(nums)
        assert result == 9  # [5, 4]
    
    def test_multiple_equal_maxima(self):
        """Test when there are multiple subarrays with same maximum sum."""
        nums = [3, -3, 3, -3, 3]
        result = self.solution.maxSubArray(nums)
        assert result == 3  # Any single 3
    
    def test_current_sum_tracking(self):
        """Test current sum tracking logic."""
        nums = [1, -3, 2, 1, -1]
        result = self.solution.maxSubArray(nums)
        assert result == 3  # [2, 1]
    
    def test_result_update_timing(self):
        """Test result update timing in algorithm."""
        nums = [2, -8, 3, -2, 4, -10, 6]
        result = self.solution.maxSubArray(nums)
        assert result == 6  # [6] at the end
    
    def test_boundary_sum_calculation(self):
        """Test boundary sum calculation."""
        nums = [-1, 0, -1]
        result = self.solution.maxSubArray(nums)
        assert result == 0  # [0] in the middle


class TestMaxSubArraySpecialCases:
    """Test special cases and mathematical properties."""
    
    def setup_method(self):
        """Set up test instance."""
        self.solution = Solution()
    
    def test_very_large_numbers(self):
        """Test with very large numbers."""
        nums = [1000000, -999999, 1000000]
        result = self.solution.maxSubArray(nums)
        assert result == 1000001  # [1000000, -999999, 1000000]
    
    def test_very_small_numbers(self):
        """Test with very small numbers."""
        nums = [-1000000, 999999, -1000000]
        result = self.solution.maxSubArray(nums)
        assert result == 999999  # [999999]
    
    def test_symmetric_positive(self):
        """Test symmetric positive array."""
        nums = [1, 2, 3, 2, 1]
        result = self.solution.maxSubArray(nums)
        assert result == 9  # Sum of all elements
    
    def test_symmetric_with_negatives(self):
        """Test symmetric array with negatives."""
        nums = [-1, 2, 3, 2, -1]
        result = self.solution.maxSubArray(nums)
        assert result == 7  # [2, 3, 2]
    
    def test_fibonacci_like_pattern(self):
        """Test Fibonacci-like pattern."""
        nums = [1, 1, 2, 3, 5, -10, 8]
        result = self.solution.maxSubArray(nums)
        assert result == 12  # [1, 1, 2, 3, 5]
    
    def test_powers_of_two(self):
        """Test powers of two pattern."""
        nums = [1, 2, 4, 8, -15, 16]
        result = self.solution.maxSubArray(nums)
        assert result == 16  # [16] at the end
    
    def test_arithmetic_progression(self):
        """Test arithmetic progression."""
        nums = [2, 4, 6, 8, 10]
        result = self.solution.maxSubArray(nums)
        assert result == 30  # Sum of all elements
    
    def test_geometric_progression(self):
        """Test geometric progression."""
        nums = [1, 3, 9, 27]
        result = self.solution.maxSubArray(nums)
        assert result == 40  # Sum of all elements
    
    def test_oscillating_values(self):
        """Test oscillating values around zero."""
        nums = [1, -1, 2, -2, 3, -3, 4]
        result = self.solution.maxSubArray(nums)
        assert result == 4  # [4] at the end
    
    def test_prime_numbers(self):
        """Test with prime numbers."""
        nums = [2, 3, 5, 7, 11, -20, 13]
        result = self.solution.maxSubArray(nums)
        assert result == 28  # [2, 3, 5, 7, 11]


class TestMaxSubArrayStressTests:
    """Stress tests for robustness."""
    
    def setup_method(self):
        """Set up test instance."""
        self.solution = Solution()
    
    def test_many_small_positives(self):
        """Test many small positive numbers."""
        nums = [0.1] * 1000
        result = self.solution.maxSubArray(nums)
        assert abs(result - 100.0) < 0.001  # Sum of all elements
    
    def test_many_small_negatives(self):
        """Test many small negative numbers."""
        nums = [-0.1] * 1000
        result = self.solution.maxSubArray(nums)
        assert abs(result - (-0.1)) < 0.001  # Single element
    
    def test_random_walk_pattern(self):
        """Test random walk pattern."""
        random.seed(123)
        nums = []
        current = 0
        for _ in range(1000):
            step = random.choice([-1, 1])
            current += step
            nums.append(current)
        
        result = self.solution.maxSubArray(nums)
        assert isinstance(result, int)
    
    def test_sine_wave_pattern(self):
        """Test sine wave-like pattern."""
        import math
        nums = [int(10 * math.sin(i * 0.1)) for i in range(100)]
        
        result = self.solution.maxSubArray(nums)
        assert isinstance(result, int)
        assert result > 0  # Should find some positive subarray
    
    def test_repeated_patterns(self):
        """Test repeated patterns."""
        base_pattern = [3, -2, 1, -1]
        nums = base_pattern * 250  # 1000 elements
        
        result = self.solution.maxSubArray(nums)
        assert isinstance(result, int)
        assert result > 0  # Pattern has positive sum


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v"])
