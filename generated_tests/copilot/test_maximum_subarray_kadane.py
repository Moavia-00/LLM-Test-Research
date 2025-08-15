import pytest
import time
import random
from leetcode_problems.maximum_subarray_kadane import Solution


class TestMaximumSubarrayKadane:
    """Comprehensive test suite for the Maximum Subarray problem using Kadane's Algorithm."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def run_test_cases(self, test_cases, test_name):
        """Helper method to run test cases with descriptive error messages."""
        for i, (input_array, expected) in enumerate(test_cases):
            result = self.solution.maxSubArray(input_array)
            assert result == expected, f"{test_name} - Case {i+1}: input={input_array}, expected={expected}, got={result}"
    
    # Basic functionality tests
    def test_empty_array(self):
        """Test maxSubArray with empty array."""
        test_cases = [
            ([], 0),  # Empty array should return 0
        ]
        self.run_test_cases(test_cases, "Empty array")
    
    def test_single_element_arrays(self):
        """Test maxSubArray with single element arrays."""
        test_cases = [
            ([1], 1),       # Single positive element
            ([0], 0),       # Single zero element
            ([-1], -1),     # Single negative element
            ([5], 5),       # Single larger positive
            ([-10], -10),   # Single larger negative
            ([100], 100),   # Boundary positive value
            ([-100], -100), # Boundary negative value
        ]
        self.run_test_cases(test_cases, "Single element arrays")
    
    def test_two_element_arrays(self):
        """Test maxSubArray with two element arrays."""
        test_cases = [
            ([1, 2], 3),      # Both positive - sum is maximum
            ([-1, -2], -1),   # Both negative - larger element is maximum
            ([1, -2], 1),     # Mixed - positive element is maximum
            ([-1, 2], 2),     # Mixed - positive element is maximum
            ([5, -3], 5),     # Positive larger than sum
            ([-5, 10], 10),   # Positive much larger
            ([0, 0], 0),      # Both zeros
            ([0, 5], 5),      # Zero and positive
            ([0, -5], 0),     # Zero and negative
        ]
        self.run_test_cases(test_cases, "Two element arrays")
    
    def test_all_positive_arrays(self):
        """Test maxSubArray with all positive elements."""
        test_cases = [
            ([1, 2, 3], 6),           # Simple increasing
            ([3, 2, 1], 6),           # Simple decreasing
            ([1, 4, 2, 3], 10),       # Mixed order
            ([5, 5, 5], 15),          # All same positive
            ([1, 1, 1, 1, 1], 5),     # All ones
            ([2, 4, 6, 8], 20),       # Even numbers
            ([1, 3, 5, 7], 16),       # Odd numbers
        ]
        self.run_test_cases(test_cases, "All positive arrays")
    
    def test_all_negative_arrays(self):
        """Test maxSubArray with all negative elements."""
        test_cases = [
            ([-1, -2, -3], -1),       # Simple - largest is maximum
            ([-3, -2, -1], -1),       # Different order
            ([-5, -1, -3], -1),       # Non-sequential
            ([-2, -2, -2], -2),       # All same negative
            ([-10, -5, -15, -3], -3), # Larger array
            ([-100, -50, -25], -25),  # Larger negative values
        ]
        self.run_test_cases(test_cases, "All negative arrays")
    
    def test_mixed_arrays_classic_cases(self):
        """Test classic mixed positive/negative cases."""
        test_cases = [
            ([-2, 1, -3, 4, -1, 2, 1, -5, 4], 6),  # LeetCode example: [4,-1,2,1] = 6
            ([1, -3, 2, 1, -1], 3),                 # [2,1] = 3
            ([5, -3, 5], 7),                        # [5,-3,5] = 7
            ([-1, 0, -2], 0),                       # Zero is maximum
            ([1, -1, 1], 1),                        # Either 1 is maximum
            ([-2, 3, -1, 2], 4),                    # [3,-1,2] = 4
        ]
        self.run_test_cases(test_cases, "Mixed arrays classic")
    
    def test_arrays_with_zeros(self):
        """Test arrays containing zero elements."""
        test_cases = [
            ([0, 1, 0], 1),           # Zero with positive
            ([0, -1, 0], 0),          # Zero with negative
            ([1, 0, 2], 3),           # Zero in middle, sum all
            ([-1, 0, -2], 0),         # Zero is best among negatives
            ([0, 0, 0], 0),           # All zeros
            ([5, 0, -3, 0, 2], 5),    # Multiple zeros
            ([0, 1, 2, 0, 3], 6),     # Zeros at ends and middle
        ]
        self.run_test_cases(test_cases, "Arrays with zeros")
    
    def test_alternating_patterns(self):
        """Test arrays with alternating positive/negative patterns."""
        test_cases = [
            ([1, -1, 1, -1], 1),          # Simple alternating
            ([2, -1, 2, -1], 3),          # [2,-1,2] = 3
            ([3, -2, 4, -1], 5),          # [3,-2,4] = 5
            ([-1, 2, -1, 2], 3),          # [2,-1,2] = 3
            ([5, -1, 3, -2, 4], 9),       # [5,-1,3,-2,4] = 9
            ([1, -5, 1, -5, 1], 1),       # Large negative gaps
        ]
        self.run_test_cases(test_cases, "Alternating patterns")
    
    def test_kadane_algorithm_specific_cases(self):
        """Test cases that specifically test Kadane's algorithm logic."""
        test_cases = [
            # Case where we reset the current sum
            ([1, -5, 4], 4),              # Reset at 4
            ([2, -8, 3, 4], 7),           # Reset at 3, continue with 4
            ([5, -10, 1, 2, 3], 6),       # Reset at 1, sum [1,2,3]
            
            # Case where we keep extending
            ([1, 2, -1, 3], 5),           # [1,2,-1,3] = 5
            ([4, -1, 2, 1], 6),           # [4,-1,2,1] = 6
            
            # Edge cases for max comparison
            ([3, -4, 2, -1, 2], 3),       # Max at beginning
            ([-4, 3, -1, 2], 4),          # [3,-1,2] = 4
        ]
        self.run_test_cases(test_cases, "Kadane algorithm specific")
    
    # Edge cases and boundary conditions
    def test_large_arrays(self):
        """Test with larger arrays to ensure algorithm efficiency."""
        # Create array with known maximum subarray
        large_positive = [1] * 1000  # Sum = 1000
        result = self.solution.maxSubArray(large_positive)
        assert result == 1000, f"Large positive array: expected 1000, got {result}"
        
        # Create array with all negative
        large_negative = [-1] * 1000  # Max = -1
        result = self.solution.maxSubArray(large_negative)
        assert result == -1, f"Large negative array: expected -1, got {result}"
        
        # Create mixed array with known pattern
        mixed_array = [5, -2, 4, -1, 3] * 100  # Pattern repeats 100 times
        result = self.solution.maxSubArray(mixed_array)
        # Each pattern [5,-2,4,-1,3] sums to 9, so maximum should be at least 9
        assert result >= 9, f"Large mixed array: expected >= 9, got {result}"
    
    def test_boundary_values(self):
        """Test with boundary values as per problem constraints."""
        test_cases = [
            # Assuming typical constraints like -10^4 to 10^4
            ([10000], 10000),                    # Maximum positive
            ([-10000], -10000),                  # Maximum negative
            ([10000, -5000, 8000], 13000),       # Large mixed
            ([-1000, 10000, -500], 10000),       # Large positive in middle
            ([5000, -10000, 6000], 6000),        # Reset due to large negative
        ]
        self.run_test_cases(test_cases, "Boundary values")
    
    def test_subarray_at_different_positions(self):
        """Test cases where maximum subarray is at different positions."""
        test_cases = [
            # Maximum at beginning
            ([5, 4, -10, 1, 2], 9),          # [5,4] = 9
            
            # Maximum at end
            ([1, -10, 5, 4], 9),             # [5,4] = 9
            
            # Maximum in middle
            ([-1, 5, 4, -1], 9),             # [5,4] = 9
            
            # Maximum spans entire array
            ([1, 2, 3, 4], 10),              # [1,2,3,4] = 10
            
            # Maximum is single element in middle
            ([-5, 10, -3], 10),              # [10] = 10
        ]
        self.run_test_cases(test_cases, "Subarray positions")
    
    # Return value and type validation
    def test_return_type_validation(self):
        """Test that maxSubArray returns correct types."""
        test_arrays = [
            [],
            [1],
            [1, 2, 3],
            [-1, -2, -3],
            [1, -2, 3],
        ]
        
        for arr in test_arrays:
            result = self.solution.maxSubArray(arr)
            assert isinstance(result, int), f"Result should be int for {arr}, got {type(result)}"
    
    def test_return_value_bounds(self):
        """Test return value bounds and constraints."""
        # For positive arrays, result should be sum of all elements
        positive_array = [1, 2, 3, 4, 5]
        result = self.solution.maxSubArray(positive_array)
        expected_sum = sum(positive_array)
        assert result == expected_sum, f"Positive array sum: expected {expected_sum}, got {result}"
        
        # For negative arrays, result should be the maximum element
        negative_array = [-5, -2, -8, -1]
        result = self.solution.maxSubArray(negative_array)
        expected_max = max(negative_array)
        assert result == expected_max, f"Negative array max: expected {expected_max}, got {result}"
        
        # Result should never be less than the maximum element
        test_arrays = [
            [1, -5, 2, -3],
            [-2, 3, -4, 1],
            [5, -10, 3, 2],
        ]
        
        for arr in test_arrays:
            result = self.solution.maxSubArray(arr)
            max_element = max(arr)
            assert result >= max_element, f"Result {result} should be >= max element {max_element} for {arr}"
    
    # Performance tests
    def test_performance_large_input(self):
        """Test performance with large input arrays."""
        # Test with large array
        large_array = list(range(-5000, 5001))  # 10,001 elements
        
        start_time = time.time()
        result = self.solution.maxSubArray(large_array)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert execution_time < 1.0, f"Large array test took too long: {execution_time:.3f}s"
        assert isinstance(result, int), "Result should be integer"
        
        # Verify result makes sense (sum of positive numbers)
        expected = sum(i for i in range(1, 5001))  # Sum of 1 to 5000
        assert result == expected, f"Large array result: expected {expected}, got {result}"
    
    def test_performance_worst_case_pattern(self):
        """Test performance with worst-case patterns."""
        # Alternating pattern that might cause issues
        alternating = []
        for i in range(10000):
            alternating.append(1 if i % 2 == 0 else -1)
        
        start_time = time.time()
        result = self.solution.maxSubArray(alternating)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert execution_time < 0.5, f"Alternating pattern took too long: {execution_time:.3f}s"
        assert result == 1, f"Alternating pattern: expected 1, got {result}"
    
    def test_time_complexity_validation(self):
        """Test that algorithm has linear time complexity."""
        sizes = [1000, 2000, 4000]
        times = []
        
        for size in sizes:
            # Create array with mixed pattern
            test_array = [i % 10 - 5 for i in range(size)]
            
            start_time = time.time()
            self.solution.maxSubArray(test_array)
            end_time = time.time()
            
            execution_time = end_time - start_time
            times.append(execution_time)
        
        # Time should scale roughly linearly
        for i in range(1, len(times)):
            if times[i-1] > 0:  # Avoid division by zero
                ratio = times[i] / times[i-1]
                assert ratio < 5, f"Time complexity seems non-linear: ratio {ratio:.2f} at size {sizes[i]}"
    
    # Algorithm correctness validation
    def test_algorithm_correctness_brute_force_comparison(self):
        """Test against brute force solution for smaller arrays."""
        def brute_force_max_subarray(nums):
            """Brute force O(n²) solution for comparison."""
            if not nums:
                return 0
            
            max_sum = nums[0]
            n = len(nums)
            
            for i in range(n):
                current_sum = 0
                for j in range(i, n):
                    current_sum += nums[j]
                    max_sum = max(max_sum, current_sum)
            
            return max_sum
        
        # Test with various small arrays
        test_arrays = [
            [1],
            [-1],
            [1, 2],
            [-1, -2],
            [1, -2, 3],
            [-2, 1, -3, 4, -1, 2, 1, -5, 4],
            [5, -3, 5],
            [-1, 0, -2],
            [1, -1, 1, -1, 1],
        ]
        
        for arr in test_arrays:
            kadane_result = self.solution.maxSubArray(arr)
            brute_force_result = brute_force_max_subarray(arr)
            assert kadane_result == brute_force_result, \
                f"Array {arr}: Kadane={kadane_result}, BruteForce={brute_force_result}"
    
    def test_current_sum_reset_logic(self):
        """Test the logic for resetting current sum in Kadane's algorithm."""
        # These test cases specifically test when currSum should reset vs continue
        test_cases = [
            # Case where continuing is better than resetting
            ([1, -1, 2], 2),              # currSum continues: 1-1+2=2
            
            # Case where resetting is better
            ([1, -5, 3], 3),              # currSum resets at 3
            
            # Edge case where reset vs continue gives same result
            ([-1, 1, -1, 1], 1),          # Either single 1 is maximum
            
            # Case with multiple resets
            ([3, -5, 2, -3, 4], 4),       # Reset at 2, then at 4
        ]
        self.run_test_cases(test_cases, "Current sum reset logic")
    
    def test_maximum_tracking_logic(self):
        """Test the logic for tracking the maximum sum found so far."""
        test_cases = [
            # Maximum updated at beginning
            ([5, -2, 1], 5),              # Max is 5 initially, then currSum=3
            
            # Maximum updated in middle  
            ([1, 2, -5, 1], 3),           # Max becomes 3 at [1,2]
            
            # Maximum updated at end
            ([1, -2, 3], 3),              # Max becomes 3 at end
            
            # Maximum never updated after initialization
            ([-5, -1, -3], -1),           # Max stays at -1 from start
        ]
        self.run_test_cases(test_cases, "Maximum tracking logic")
    
    # Input validation and robustness
    def test_input_format_validation(self):
        """Test that algorithm handles expected input formats correctly."""
        # Test with list of integers
        result = self.solution.maxSubArray([1, 2, 3])
        assert isinstance(result, int), "Should handle list of integers"
        
        # Test with empty list
        result = self.solution.maxSubArray([])
        assert result == 0, "Should handle empty list"
    
    def test_array_modification_safety(self):
        """Test that the algorithm doesn't modify the input array."""
        original_array = [1, -3, 2, 1, -1]
        original_copy = original_array.copy()
        
        self.solution.maxSubArray(original_array)
        
        assert original_array == original_copy, "Input array should not be modified"
    
    # Stress tests
    def test_random_arrays(self):
        """Test with randomly generated arrays."""
        random.seed(42)  # For reproducible tests
        
        for _ in range(20):
            # Generate random array
            length = random.randint(1, 100)
            array = [random.randint(-50, 50) for _ in range(length)]
            
            # Test should not crash and return valid result
            result = self.solution.maxSubArray(array)
            assert isinstance(result, int), f"Random array should return int, got {type(result)}"
            
            # Result should be at least the maximum element
            max_element = max(array)
            assert result >= max_element, f"Result {result} should be >= max element {max_element}"
    
    def test_extreme_values(self):
        """Test with extreme but valid values."""
        # Very large positive numbers
        large_positive = [1000000, -1, 999999]
        result = self.solution.maxSubArray(large_positive)
        assert result == 1999998, f"Large positive: expected 1999998, got {result}"
        
        # Very large negative numbers  
        large_negative = [-1000000, -1, -999999]
        result = self.solution.maxSubArray(large_negative)
        assert result == -1, f"Large negative: expected -1, got {result}"
    
    def test_monotonic_sequences(self):
        """Test with monotonic increasing and decreasing sequences."""
        # Strictly increasing
        increasing = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
        result = self.solution.maxSubArray(increasing)
        expected = sum(increasing)
        assert result == expected, f"Increasing sequence: expected {expected}, got {result}"
        
        # Strictly decreasing positive
        decreasing_pos = [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
        result = self.solution.maxSubArray(decreasing_pos)
        expected = sum(decreasing_pos)
        assert result == expected, f"Decreasing positive: expected {expected}, got {result}"
        
        # Strictly decreasing negative
        decreasing_neg = [-1, -2, -3, -4, -5]
        result = self.solution.maxSubArray(decreasing_neg)
        assert result == -1, f"Decreasing negative: expected -1, got {result}"
    
    def test_equal_elements(self):
        """Test arrays with all equal elements."""
        test_cases = [
            ([3, 3, 3, 3], 12),           # All positive equal
            ([-2, -2, -2, -2], -2),       # All negative equal
            ([0, 0, 0, 0], 0),            # All zeros
            ([1, 1, 1], 3),               # Short positive equal
            ([-5, -5], -5),               # Short negative equal
        ]
        self.run_test_cases(test_cases, "Equal elements")
    
    def test_palindromic_arrays(self):
        """Test arrays that are palindromic."""
        test_cases = [
            ([1, 2, 1], 4),               # Positive palindrome
            ([-1, 2, -1], 2),             # Mixed palindrome
            ([3, -1, 0, -1, 3], 4),       # Longer mixed palindrome
            ([-2, -1, -2], -1),           # Negative palindrome
        ]
        self.run_test_cases(test_cases, "Palindromic arrays")
    
    def test_edge_case_combinations(self):
        """Test combinations of edge cases."""
        test_cases = [
            # Zero surrounded by negatives
            ([-3, 0, -2], 0),
            
            # Single positive surrounded by large negatives
            ([-100, 1, -100], 1),
            
            # Multiple zeros
            ([0, 0, 1, 0, 0], 1),
            
            # Alternating with zeros
            ([1, 0, -1, 0, 2], 2),        # Maximum subarray is [2] or [0,2] or entire array = 2
        ]
        self.run_test_cases(test_cases, "Edge case combinations")
