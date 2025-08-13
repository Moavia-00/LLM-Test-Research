import pytest
import time
import random
from leetcode_problems.maximum_subarray_kadane import Solution


class TestMaxSubArray:
    """Comprehensive test cases for maxSubArray method."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_empty_array(self):
        """Test with empty array returns 0."""
        assert self.solution.maxSubArray([]) == 0
    
    def test_single_positive_element(self):
        """Test with single positive element."""
        assert self.solution.maxSubArray([5]) == 5
        assert self.solution.maxSubArray([1]) == 1
        assert self.solution.maxSubArray([100]) == 100
    
    def test_single_negative_element(self):
        """Test with single negative element."""
        assert self.solution.maxSubArray([-1]) == -1
        assert self.solution.maxSubArray([-5]) == -5
        assert self.solution.maxSubArray([-100]) == -100
    
    def test_single_zero_element(self):
        """Test with single zero element."""
        assert self.solution.maxSubArray([0]) == 0
    
    def test_all_positive_numbers(self):
        """Test with array of all positive numbers."""
        assert self.solution.maxSubArray([1, 2, 3, 4, 5]) == 15
        assert self.solution.maxSubArray([2, 4, 6, 8]) == 20
        assert self.solution.maxSubArray([10, 20, 30]) == 60
    
    def test_all_negative_numbers(self):
        """Test with array of all negative numbers."""
        assert self.solution.maxSubArray([-1, -2, -3, -4]) == -1
        assert self.solution.maxSubArray([-5, -1, -3, -2]) == -1
        assert self.solution.maxSubArray([-10, -20, -5]) == -5
    
    def test_mixed_positive_negative(self):
        """Test with mixed positive and negative numbers."""
        assert self.solution.maxSubArray([1, -2, 3, -1, 2]) == 4  # [3, -1, 2]
        assert self.solution.maxSubArray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6  # [4, -1, 2, 1]
        assert self.solution.maxSubArray([5, -3, 2, -1, 4]) == 7  # [5, -3, 2, -1, 4]
    
    def test_alternating_positive_negative(self):
        """Test with alternating positive and negative numbers."""
        assert self.solution.maxSubArray([1, -1, 1, -1, 1]) == 1
        assert self.solution.maxSubArray([2, -1, 2, -1, 2]) == 4  # [2, -1, 2, -1, 2]
        assert self.solution.maxSubArray([5, -2, 3, -1, 4]) == 9  # [5, -2, 3, -1, 4]
    
    def test_zeros_in_array(self):
        """Test with zeros in the array."""
        assert self.solution.maxSubArray([0, 0, 0]) == 0
        assert self.solution.maxSubArray([1, 0, 2]) == 3
        assert self.solution.maxSubArray([-1, 0, -2]) == 0
        assert self.solution.maxSubArray([0, -1, 0, 2, 0]) == 2
    
    def test_large_positive_subarray(self):
        """Test with large positive subarray in middle."""
        assert self.solution.maxSubArray([-1, -2, 10, 20, 30, -1, -2]) == 60
        assert self.solution.maxSubArray([-5, 1, 2, 3, 4, 5, -10]) == 15
    
    def test_maximum_at_beginning(self):
        """Test when maximum subarray is at the beginning."""
        assert self.solution.maxSubArray([5, 4, 3, -10, -20]) == 12  # [5, 4, 3]
        assert self.solution.maxSubArray([10, -100, 1, 2]) == 10
    
    def test_maximum_at_end(self):
        """Test when maximum subarray is at the end."""
        assert self.solution.maxSubArray([-10, -20, 3, 4, 5]) == 12  # [3, 4, 5]
        assert self.solution.maxSubArray([1, 2, -100, 10]) == 10
    
    def test_entire_array_is_maximum(self):
        """Test when entire array is the maximum subarray."""
        assert self.solution.maxSubArray([1, 2, 3, 4, 5]) == 15
        assert self.solution.maxSubArray([2, -1, 2, -1, 2]) == 4
    
    def test_leetcode_example(self):
        """Test with LeetCode example."""
        assert self.solution.maxSubArray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
    
    def test_two_elements_both_positive(self):
        """Test with two positive elements."""
        assert self.solution.maxSubArray([1, 2]) == 3
        assert self.solution.maxSubArray([5, 10]) == 15
    
    def test_two_elements_both_negative(self):
        """Test with two negative elements."""
        assert self.solution.maxSubArray([-1, -2]) == -1
        assert self.solution.maxSubArray([-5, -3]) == -3
    
    def test_two_elements_mixed(self):
        """Test with two elements, one positive and one negative."""
        assert self.solution.maxSubArray([1, -2]) == 1
        assert self.solution.maxSubArray([-2, 1]) == 1
        assert self.solution.maxSubArray([5, -3]) == 5
        assert self.solution.maxSubArray([-3, 5]) == 5
    
    def test_large_numbers(self):
        """Test with large numbers."""
        assert self.solution.maxSubArray([1000, -500, 2000]) == 2500
        assert self.solution.maxSubArray([-1000, 2000, -500, 1000]) == 2500
    
    def test_very_large_numbers(self):
        """Test with very large numbers within typical constraints."""
        large_num = 10**4
        assert self.solution.maxSubArray([large_num]) == large_num
        assert self.solution.maxSubArray([-large_num, large_num]) == large_num
        assert self.solution.maxSubArray([large_num, large_num]) == 2 * large_num


class TestEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_none_input(self):
        """Test with None input."""
        assert self.solution.maxSubArray(None) == 0
    
    def test_minimum_array_size(self):
        """Test with minimum valid array sizes."""
        assert self.solution.maxSubArray([1]) == 1
        assert self.solution.maxSubArray([1, 2]) == 3
    
    def test_maximum_negative_followed_by_positive(self):
        """Test pattern where large negative is followed by positive."""
        assert self.solution.maxSubArray([-100, 1, 2, 3]) == 6
        assert self.solution.maxSubArray([-1000, 10, 20]) == 30
    
    def test_positive_followed_by_maximum_negative(self):
        """Test pattern where positive is followed by large negative."""
        assert self.solution.maxSubArray([1, 2, 3, -100]) == 6
        assert self.solution.maxSubArray([10, 20, -1000]) == 30
    
    def test_symmetric_arrays(self):
        """Test with symmetric arrays."""
        assert self.solution.maxSubArray([1, 2, 3, 2, 1]) == 9
        assert self.solution.maxSubArray([-1, -2, -3, -2, -1]) == -1
        assert self.solution.maxSubArray([5, -1, 0, -1, 5]) == 8
    
    def test_plateau_pattern(self):
        """Test with plateau-like patterns."""
        assert self.solution.maxSubArray([1, 1, 1, 1, 1]) == 5
        assert self.solution.maxSubArray([-1, -1, -1, -1]) == -1
        assert self.solution.maxSubArray([0, 0, 0, 0]) == 0
    
    def test_mountain_pattern(self):
        """Test with mountain-like patterns."""
        assert self.solution.maxSubArray([1, 2, 3, 2, 1]) == 9
        assert self.solution.maxSubArray([1, 3, 5, 3, 1]) == 13
    
    def test_valley_pattern(self):
        """Test with valley-like patterns."""
        assert self.solution.maxSubArray([5, 3, 1, 3, 5]) == 17
        assert self.solution.maxSubArray([10, 5, 2, 5, 10]) == 32


class TestPerformance:
    """Performance-focused test cases."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_large_array_all_positive(self):
        """Test performance with large array of positive numbers."""
        size = 10000
        nums = [1] * size
        
        start_time = time.time()
        result = self.solution.maxSubArray(nums)
        end_time = time.time()
        
        assert result == size
        assert end_time - start_time < 1.0  # Should complete in under 1 second
    
    def test_large_array_all_negative(self):
        """Test performance with large array of negative numbers."""
        size = 10000
        nums = [-1] * size
        
        start_time = time.time()
        result = self.solution.maxSubArray(nums)
        end_time = time.time()
        
        assert result == -1
        assert end_time - start_time < 1.0
    
    def test_large_array_alternating(self):
        """Test performance with large alternating array."""
        size = 10000
        nums = [1 if i % 2 == 0 else -1 for i in range(size)]
        
        start_time = time.time()
        result = self.solution.maxSubArray(nums)
        end_time = time.time()
        
        assert result == 1
        assert end_time - start_time < 1.0
    
    def test_large_array_random_pattern(self):
        """Test performance with large random array."""
        size = 10000
        random.seed(42)  # For reproducible results
        nums = [random.randint(-100, 100) for _ in range(size)]
        
        start_time = time.time()
        result = self.solution.maxSubArray(nums)
        end_time = time.time()
        
        assert isinstance(result, int)
        assert end_time - start_time < 1.0
    
    def test_worst_case_performance(self):
        """Test worst-case performance scenario."""
        # Alternating large positive and small negative
        size = 10000
        nums = []
        for i in range(size // 2):
            nums.extend([1000, -1])
        
        start_time = time.time()
        result = self.solution.maxSubArray(nums)
        end_time = time.time()
        
        assert result > 0
        assert end_time - start_time < 1.0


class TestAlgorithmCorrectness:
    """Test algorithmic correctness and Kadane's algorithm properties."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_kadane_property_continuous_subarray(self):
        """Test that result represents a continuous subarray sum."""
        # For array [1, -3, 2, 1, -1], max subarray is [2, 1] = 3
        assert self.solution.maxSubArray([1, -3, 2, 1, -1]) == 3
        
        # For array [-1, 2, 3, -5, 4], max subarray is [2, 3] = 5
        assert self.solution.maxSubArray([-1, 2, 3, -5, 4]) == 5
    
    def test_kadane_vs_brute_force_small_arrays(self):
        """Test Kadane's result matches brute force for small arrays."""
        def brute_force_max_subarray(nums):
            if not nums:
                return 0
            max_sum = float('-inf')
            for i in range(len(nums)):
                current_sum = 0
                for j in range(i, len(nums)):
                    current_sum += nums[j]
                    max_sum = max(max_sum, current_sum)
            return max_sum
        
        test_arrays = [
            [1, -2, 3],
            [-1, 2, -3, 4],
            [1, 2, 3],
            [-1, -2, -3],
            [5, -3, 2, -1, 4],
            [0, -1, 2, -1, 0]
        ]
        
        for nums in test_arrays:
            kadane_result = self.solution.maxSubArray(nums)
            brute_force_result = brute_force_max_subarray(nums)
            assert kadane_result == brute_force_result, f"Failed for {nums}"
    
    def test_optimal_substructure_property(self):
        """Test that algorithm maintains optimal substructure."""
        # If we know max subarray ending at position i,
        # max subarray ending at i+1 is either:
        # 1. nums[i+1] alone, or
        # 2. nums[i+1] + max_ending_here[i]
        
        nums = [1, -3, 2, 1, -1]
        result = self.solution.maxSubArray(nums)
        
        # Manually verify the optimal substructure
        # At index 0: max_ending = 1, max_so_far = 1
        # At index 1: max_ending = max(-3, 1-3) = -2, max_so_far = 1
        # At index 2: max_ending = max(2, -2+2) = 2, max_so_far = 2
        # At index 3: max_ending = max(1, 2+1) = 3, max_so_far = 3
        # At index 4: max_ending = max(-1, 3-1) = 2, max_so_far = 3
        
        assert result == 3
    
    def test_greedy_choice_property(self):
        """Test that greedy choices lead to optimal solution."""
        # At each step, we make the locally optimal choice
        # This should lead to the globally optimal solution
        
        nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
        result = self.solution.maxSubArray(nums)
        
        # The optimal subarray is [4, -1, 2, 1] with sum 6
        assert result == 6


class TestSpecialCases:
    """Test special mathematical and boundary cases."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_integer_overflow_prevention(self):
        """Test behavior with numbers that could cause overflow."""
        # Python handles big integers automatically, but test large values
        large_positive = 10**6
        large_negative = -10**6
        
        assert self.solution.maxSubArray([large_positive]) == large_positive
        assert self.solution.maxSubArray([large_negative]) == large_negative
        assert self.solution.maxSubArray([large_positive, large_negative]) == large_positive
    
    def test_floating_point_like_behavior(self):
        """Test with very small positive and negative numbers."""
        # Even though we use integers, test small values
        assert self.solution.maxSubArray([1, -1, 1]) == 1
        assert self.solution.maxSubArray([-1, 1, -1]) == 1
    
    def test_maximum_constraint_values(self):
        """Test with values at typical constraint boundaries."""
        # Typical LeetCode constraints: -10^4 <= nums[i] <= 10^4
        max_val = 10**4
        min_val = -10**4
        
        assert self.solution.maxSubArray([max_val]) == max_val
        assert self.solution.maxSubArray([min_val]) == min_val
        assert self.solution.maxSubArray([max_val, min_val, max_val]) == max_val
    
    def test_sum_equals_zero_cases(self):
        """Test cases where maximum subarray sum equals zero."""
        assert self.solution.maxSubArray([0]) == 0
        assert self.solution.maxSubArray([-1, 1]) == 1
        assert self.solution.maxSubArray([1, -1]) == 1
        assert self.solution.maxSubArray([-2, 0, -1]) == 0


class TestInputValidation:
    """Test input validation and error handling."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_empty_list_handling(self):
        """Test handling of empty list."""
        assert self.solution.maxSubArray([]) == 0
    
    def test_none_handling(self):
        """Test handling of None input."""
        assert self.solution.maxSubArray(None) == 0
    
    def test_non_integer_elements(self):
        """Test behavior with non-integer elements."""
        # The current implementation assumes integers
        # These tests document current behavior
        try:
            result = self.solution.maxSubArray([1.5, 2.5])
            assert isinstance(result, (int, float))
        except (TypeError, AttributeError):
            # If implementation doesn't handle floats, that's acceptable
            pass
    
    def test_very_long_array(self):
        """Test with very long array to check memory usage."""
        size = 100000
        nums = [1, -1] * (size // 2)
        
        result = self.solution.maxSubArray(nums)
        assert result == 1  # Maximum subarray is just [1]


if __name__ == "__main__":
    pytest.main([__file__, "-v"])