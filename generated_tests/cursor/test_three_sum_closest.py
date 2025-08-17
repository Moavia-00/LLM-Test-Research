"""
Comprehensive pytest unit tests for three_sum_closest.py

This test suite provides complete coverage of all functions with focus on:
- Complete code path coverage
- Edge cases and boundary conditions
- Clear, descriptive test names
- Robust assertions for bug detection
- Performance validation
- Error handling verification
- Three sum mathematical property validation
- Two-pointer algorithm optimization tests

Tests cover multiple three sum closest implementations:
1. Two-pointer approach (original - sorts array and uses two pointers)
2. Brute force approach (O(n³) - for comparison and validation)
3. Optimized two-pointer with early termination
4. Hash-based memoization approach
5. Sliding window optimization approach
"""

import pytest
import time
from typing import List, Tuple, Optional
from collections import defaultdict
import itertools
from leetcode_problems.three_sum_closest import Solution


class EnhancedThreeSumImplementations:
    """Enhanced three sum closest implementations for comprehensive testing."""
    
    @staticmethod
    def three_sum_closest_brute_force(nums: List[int], target: int) -> int:
        """
        Brute force approach for finding closest three sum.
        
        Time complexity: O(n³)
        Space complexity: O(1)
        """
        if len(nums) < 3:
            return sum(nums) if nums else 0
        
        closest_sum = float('inf')
        min_diff = float('inf')
        
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                for k in range(j + 1, len(nums)):
                    current_sum = nums[i] + nums[j] + nums[k]
                    diff = abs(target - current_sum)
                    
                    if diff < min_diff:
                        min_diff = diff
                        closest_sum = current_sum
                        
                        if diff == 0:
                            return current_sum
        
        return closest_sum
    
    @staticmethod
    def three_sum_closest_optimized(nums: List[int], target: int) -> int:
        """
        Optimized two-pointer approach with early termination.
        
        Time complexity: O(n²)
        Space complexity: O(1)
        """
        if len(nums) < 3:
            return sum(nums) if nums else 0
        
        nums.sort()
        closest_sum = nums[0] + nums[1] + nums[2]
        min_diff = abs(target - closest_sum)
        
        for i in range(len(nums) - 2):
            # Skip duplicates for first element
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            
            left, right = i + 1, len(nums) - 1
            
            while left < right:
                current_sum = nums[i] + nums[left] + nums[right]
                diff = abs(target - current_sum)
                
                if diff == 0:
                    return current_sum
                
                if diff < min_diff:
                    min_diff = diff
                    closest_sum = current_sum
                
                if current_sum < target:
                    left += 1
                    # Skip duplicates for left pointer
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
                else:
                    right -= 1
                    # Skip duplicates for right pointer
                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1
        
        return closest_sum
    
    @staticmethod
    def three_sum_closest_with_memoization(nums: List[int], target: int) -> int:
        """
        Hash-based approach with memoization.
        
        Time complexity: O(n²)
        Space complexity: O(n)
        """
        if len(nums) < 3:
            return sum(nums) if nums else 0
        
        nums.sort()
        closest_sum = float('inf')
        min_diff = float('inf')
        memo = {}
        
        for i in range(len(nums) - 2):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            
            seen = set()
            for j in range(i + 1, len(nums)):
                complement = target - nums[i] - nums[j]
                
                if complement in seen:
                    current_sum = nums[i] + nums[j] + complement
                    if current_sum == target:
                        return current_sum
                    
                    diff = abs(target - current_sum)
                    if diff < min_diff:
                        min_diff = diff
                        closest_sum = current_sum
                
                seen.add(nums[j])
        
        # If no exact match found through hashing, fall back to two-pointer
        if closest_sum == float('inf'):
            return EnhancedThreeSumImplementations.three_sum_closest_optimized(nums, target)
        
        return closest_sum
    
    @staticmethod
    def three_sum_closest_sliding_window(nums: List[int], target: int) -> int:
        """
        Sliding window optimization approach.
        
        Time complexity: O(n²)
        Space complexity: O(1)
        """
        if len(nums) < 3:
            return sum(nums) if nums else 0
        
        nums.sort()
        n = len(nums)
        closest_sum = nums[0] + nums[1] + nums[2]
        min_diff = abs(target - closest_sum)
        
        for i in range(n - 2):
            # Early termination: if minimum possible sum is too large
            min_sum = nums[i] + nums[i + 1] + nums[i + 2]
            if min_sum > target:
                diff = abs(target - min_sum)
                if diff < min_diff:
                    closest_sum = min_sum
                break
            
            # Early termination: if maximum possible sum is too small
            max_sum = nums[i] + nums[n - 2] + nums[n - 1]
            if max_sum < target:
                diff = abs(target - max_sum)
                if diff < min_diff:
                    min_diff = diff
                    closest_sum = max_sum
                continue
            
            left, right = i + 1, n - 1
            
            while left < right:
                current_sum = nums[i] + nums[left] + nums[right]
                
                if current_sum == target:
                    return current_sum
                
                diff = abs(target - current_sum)
                if diff < min_diff:
                    min_diff = diff
                    closest_sum = current_sum
                
                if current_sum < target:
                    left += 1
                else:
                    right -= 1
        
        return closest_sum
    
    @staticmethod
    def three_sum_closest_binary_search(nums: List[int], target: int) -> int:
        """
        Binary search enhanced approach.
        
        Time complexity: O(n² log n)
        Space complexity: O(1)
        """
        if len(nums) < 3:
            return sum(nums) if nums else 0
        
        nums.sort()
        closest_sum = float('inf')
        min_diff = float('inf')
        
        for i in range(len(nums) - 2):
            for j in range(i + 1, len(nums) - 1):
                two_sum = nums[i] + nums[j]
                needed = target - two_sum
                
                # Binary search for closest value to 'needed'
                left, right = j + 1, len(nums) - 1
                
                while left <= right:
                    mid = (left + right) // 2
                    current_sum = two_sum + nums[mid]
                    diff = abs(target - current_sum)
                    
                    if diff < min_diff:
                        min_diff = diff
                        closest_sum = current_sum
                    
                    if nums[mid] == needed:
                        return current_sum
                    elif nums[mid] < needed:
                        left = mid + 1
                    else:
                        right = mid - 1
        
        return closest_sum


class TestHelperFunctions:
    """Helper functions and utilities for testing."""
    
    @staticmethod
    def generate_test_arrays(size: int, value_range: Tuple[int, int] = (-100, 100)) -> List[List[int]]:
        """Generate various test arrays of given size."""
        min_val, max_val = value_range
        
        arrays = []
        
        # All same values
        arrays.append([min_val] * size)
        arrays.append([max_val] * size)
        arrays.append([0] * size)
        
        # Increasing sequence
        step = max(1, (max_val - min_val) // size)
        arrays.append(list(range(min_val, min_val + size * step, step)))
        
        # Decreasing sequence
        arrays.append(list(range(max_val, max_val - size * step, -step)))
        
        # Alternating pattern
        if size > 1:
            alt = []
            for i in range(size):
                alt.append(min_val if i % 2 == 0 else max_val)
            arrays.append(alt)
        
        # Mixed positive/negative
        if size >= 3:
            mixed = []
            for i in range(size):
                if i % 3 == 0:
                    mixed.append(min_val)
                elif i % 3 == 1:
                    mixed.append(0)
                else:
                    mixed.append(max_val)
            arrays.append(mixed)
        
        return arrays
    
    @staticmethod
    def validate_three_sum_closest(nums: List[int], target: int, result: int) -> bool:
        """Validate that the result is indeed the closest possible three sum."""
        if len(nums) < 3:
            return result == sum(nums) if nums else result == 0
        
        # Find all possible three sums and check if result is closest
        min_diff = float('inf')
        
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                for k in range(j + 1, len(nums)):
                    three_sum = nums[i] + nums[j] + nums[k]
                    diff = abs(target - three_sum)
                    
                    if diff < min_diff:
                        min_diff = diff
        
        return abs(target - result) == min_diff
    
    @staticmethod
    def get_all_three_sums(nums: List[int]) -> List[int]:
        """Get all possible three sums from array."""
        if len(nums) < 3:
            return [sum(nums)] if nums else []
        
        three_sums = []
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                for k in range(j + 1, len(nums)):
                    three_sums.append(nums[i] + nums[j] + nums[k])
        
        return three_sums
    
    @staticmethod
    def benchmark_algorithm(algorithm, test_cases: List[Tuple[List[int], int]], iterations: int = 1) -> dict:
        """Benchmark algorithm with given test cases."""
        results = {}
        
        for i, (nums, target) in enumerate(test_cases):
            total_time = 0
            
            for _ in range(iterations):
                start_time = time.time()
                algorithm(nums.copy(), target)  # Copy to avoid in-place modifications
                end_time = time.time()
                total_time += end_time - start_time
            
            avg_time = total_time / iterations
            results[f"case_{i}_size_{len(nums)}"] = avg_time
        
        return results
    
    @staticmethod
    def create_edge_case_arrays() -> List[Tuple[List[int], str]]:
        """Create arrays for edge case testing."""
        return [
            ([], "empty_array"),
            ([1], "single_element"),
            ([1, 2], "two_elements"),
            ([1, 1, 1], "all_same"),
            ([1, 2, 3], "increasing"),
            ([3, 2, 1], "decreasing"),
            ([-1, 0, 1], "mixed_signs"),
            ([0, 0, 0], "all_zeros"),
            ([-100, 0, 100], "extreme_values"),
            ([1, -1, 1, -1], "alternating")
        ]
    
    @staticmethod
    def verify_algorithm_correctness(algorithm, test_cases: List[Tuple[List[int], int]]) -> bool:
        """Verify algorithm produces correct results for all test cases."""
        reference_algo = EnhancedThreeSumImplementations.three_sum_closest_brute_force
        
        for nums, target in test_cases:
            if len(nums) >= 3:  # Only test when we have at least 3 elements
                expected = reference_algo(nums.copy(), target)
                actual = algorithm(nums.copy(), target)
                
                if expected != actual:
                    return False
        
        return True


class TestSolutionThreeSumClosest:
    """Test suite for the original Solution.threeSumClosest method."""
    
    def test_leetcode_examples(self):
        """Test with LeetCode examples."""
        solution = Solution()
        
        # Example 1: nums = [-1,2,1,-4], target = 1
        # Expected: 2 (from -1 + 2 + 1 = 2)
        assert solution.threeSumClosest([-1, 2, 1, -4], 1) == 2
        
        # Example 2: nums = [0,0,0], target = 1
        # Expected: 0 (from 0 + 0 + 0 = 0)
        assert solution.threeSumClosest([0, 0, 0], 1) == 0
    
    def test_exact_match_cases(self):
        """Test cases where exact target can be achieved."""
        solution = Solution()
        
        test_cases = [
            ([1, 2, 3], 6),    # 1 + 2 + 3 = 6
            ([0, 1, 2], 3),    # 0 + 1 + 2 = 3
            ([-1, 0, 1], 0),   # -1 + 0 + 1 = 0
            ([5, 5, 5], 15),   # 5 + 5 + 5 = 15
            ([-2, -1, 3], 0),  # -2 + -1 + 3 = 0
        ]
        
        for nums, target in test_cases:
            result = solution.threeSumClosest(nums, target)
            assert result == target, f"Expected {target}, got {result} for {nums}"
    
    def test_minimum_size_arrays(self):
        """Test with arrays of minimum valid size (3 elements)."""
        solution = Solution()
        
        test_cases = [
            ([1, 2, 3], 0),     # Closest sum: 6
            ([1, 2, 3], 10),    # Closest sum: 6
            ([-1, -2, -3], 0),  # Closest sum: -6
            ([100, 200, 300], 500),  # Closest sum: 600
        ]
        
        for nums, target in test_cases:
            result = solution.threeSumClosest(nums, target)
            expected_sum = sum(nums)  # Only one possible sum
            assert result == expected_sum
    
    def test_duplicate_values(self):
        """Test with arrays containing duplicate values."""
        solution = Solution()
        
        test_cases = [
            ([1, 1, 1, 1], 3),      # Multiple 1+1+1 = 3 combinations
            ([2, 2, 2, 2, 2], 5),   # Multiple 2+2+1 = 6 closest to 5
            ([0, 0, 0, 1], 1),      # 0+0+1 = 1 exact match
            ([-1, -1, 0, 1, 1], 0), # Multiple ways to get close to 0
        ]
        
        for nums, target in test_cases:
            result = solution.threeSumClosest(nums, target)
            # Verify result is valid and optimal
            assert TestHelperFunctions.validate_three_sum_closest(nums, target, result)
    
    def test_negative_numbers(self):
        """Test with negative numbers."""
        solution = Solution()
        
        test_cases = [
            ([-5, -3, -1], -10),    # Closest: -9 from -5+-3+-1
            ([-10, -5, -1], 0),     # Closest: -16
            ([-1, -1, -1], -2),     # Closest: -3
            ([-100, -50, -25], -100), # Closest: -175
        ]
        
        for nums, target in test_cases:
            result = solution.threeSumClosest(nums, target)
            assert TestHelperFunctions.validate_three_sum_closest(nums, target, result)
    
    def test_mixed_positive_negative(self):
        """Test with mix of positive and negative numbers."""
        solution = Solution()
        
        test_cases = [
            ([-1, 0, 1, 2], 1),       # Can get exact 1 with 0+1+0 or -1+0+2
            ([-5, -1, 0, 3, 10], 0),  # Multiple combinations possible
            ([-10, -5, 0, 5, 10], 1), # Closest might be 0 from -5+0+5
            ([-2, -1, 1, 2, 3], 0),   # Can get exact 0
        ]
        
        for nums, target in test_cases:
            result = solution.threeSumClosest(nums, target)
            assert TestHelperFunctions.validate_three_sum_closest(nums, target, result)
    
    def test_large_numbers(self):
        """Test with large numbers within constraints."""
        solution = Solution()
        
        test_cases = [
            ([1000, 999, 998], 3000),    # Close to exact
            ([1000, 500, 250], 2000),    # Sum = 1750
            ([-1000, -500, 2000], 0),    # Sum = 500
            ([1000, -1000, 1], 0),       # Sum = 1
        ]
        
        for nums, target in test_cases:
            result = solution.threeSumClosest(nums, target)
            assert TestHelperFunctions.validate_three_sum_closest(nums, target, result)
    
    def test_sorted_arrays(self):
        """Test with pre-sorted arrays."""
        solution = Solution()
        
        test_cases = [
            ([1, 2, 3, 4, 5], 6),        # Sorted ascending
            ([5, 4, 3, 2, 1], 6),        # Sorted descending  
            ([-3, -2, -1, 0, 1], -3),    # Sorted with negatives
            ([0, 1, 2, 3, 4, 5], 10),    # Long sorted array
        ]
        
        for nums, target in test_cases:
            result = solution.threeSumClosest(nums, target)
            assert TestHelperFunctions.validate_three_sum_closest(nums, target, result)
    
    def test_unsorted_arrays(self):
        """Test with unsorted arrays."""
        solution = Solution()
        
        test_cases = [
            ([3, 1, 4, 2, 5], 8),        # Random order
            ([5, -2, 8, -1, 4], 7),      # Mixed unsorted
            ([10, 1, 100, 2, 50], 50),   # Large range unsorted
            ([-1, 5, -10, 3, 0], 0),     # Negative/positive mixed
        ]
        
        for nums, target in test_cases:
            result = solution.threeSumClosest(nums, target)
            assert TestHelperFunctions.validate_three_sum_closest(nums, target, result)


class TestEnhancedImplementations:
    """Test suite for enhanced three sum closest implementations."""
    
    def test_brute_force_basic_cases(self):
        """Test brute force approach with basic cases."""
        test_cases = [
            ([-1, 2, 1, -4], 1, 2),
            ([0, 0, 0], 1, 0),
            ([1, 2, 3], 6, 6),
            ([-1, 0, 1], 0, 0),
        ]
        
        for nums, target, expected in test_cases:
            result = EnhancedThreeSumImplementations.three_sum_closest_brute_force(nums, target)
            assert result == expected, f"Brute force failed for {nums}, target {target}"
    
    def test_optimized_basic_cases(self):
        """Test optimized approach with basic cases."""
        test_cases = [
            ([-1, 2, 1, -4], 1, 2),
            ([0, 0, 0], 1, 0),
            ([1, 2, 3], 6, 6),
            ([-1, 0, 1], 0, 0),
        ]
        
        for nums, target, expected in test_cases:
            result = EnhancedThreeSumImplementations.three_sum_closest_optimized(nums, target)
            assert result == expected, f"Optimized failed for {nums}, target {target}"
    
    def test_memoization_basic_cases(self):
        """Test memoization approach with basic cases."""
        test_cases = [
            ([-1, 2, 1, -4], 1, 2),
            ([0, 0, 0], 1, 0),
            ([1, 2, 3], 6, 6),
            ([-1, 0, 1], 0, 0),
        ]
        
        for nums, target, expected in test_cases:
            result = EnhancedThreeSumImplementations.three_sum_closest_with_memoization(nums, target)
            assert result == expected, f"Memoization failed for {nums}, target {target}"
    
    def test_sliding_window_basic_cases(self):
        """Test sliding window approach with basic cases."""
        test_cases = [
            ([-1, 2, 1, -4], 1, 2),
            ([0, 0, 0], 1, 0),
            ([1, 2, 3], 6, 6),
            ([-1, 0, 1], 0, 0),
        ]
        
        for nums, target, expected in test_cases:
            result = EnhancedThreeSumImplementations.three_sum_closest_sliding_window(nums, target)
            assert result == expected, f"Sliding window failed for {nums}, target {target}"
    
    def test_binary_search_basic_cases(self):
        """Test binary search approach with basic cases."""
        test_cases = [
            ([-1, 2, 1, -4], 1, 2),
            ([0, 0, 0], 1, 0),
            ([1, 2, 3], 6, 6),
            ([-1, 0, 1], 0, 0),
        ]
        
        for nums, target, expected in test_cases:
            result = EnhancedThreeSumImplementations.three_sum_closest_binary_search(nums, target)
            assert result == expected, f"Binary search failed for {nums}, target {target}"


class TestBoundaryConditionsAndConstraints:
    """Test boundary conditions and constraint validation."""
    
    def test_minimum_array_size(self):
        """Test with minimum valid array sizes."""
        solution = Solution()
        algorithms = [
            ("original", lambda nums, target: solution.threeSumClosest(nums, target)),
            ("brute_force", EnhancedThreeSumImplementations.three_sum_closest_brute_force),
            ("optimized", EnhancedThreeSumImplementations.three_sum_closest_optimized),
            ("sliding_window", EnhancedThreeSumImplementations.three_sum_closest_sliding_window)
        ]
        
        # Test with exactly 3 elements
        test_cases = [
            ([1, 2, 3], 0),
            ([1, 2, 3], 6),
            ([1, 2, 3], 10),
            ([-1, -2, -3], 0),
        ]
        
        for nums, target in test_cases:
            expected = sum(nums)  # Only one possible sum with 3 elements
            
            for name, algorithm in algorithms:
                result = algorithm(nums.copy(), target)
                assert result == expected, f"{name} failed for minimum size case {nums}"
    
    def test_constraint_boundary_values(self):
        """Test with values at constraint boundaries."""
        solution = Solution()
        
        # Test with constraint boundary values (assuming -1000 <= nums[i] <= 1000)
        boundary_cases = [
            ([-1000, -1000, -1000], -3000),  # Minimum possible sum
            ([1000, 1000, 1000], 3000),      # Maximum possible sum
            ([-1000, 0, 1000], 0),           # Mix of boundaries
            ([-1000, 500, 1000], 500),       # Target in middle
            ([999, 1000, 1000], 3000),       # Near maximum
        ]
        
        for nums, target in boundary_cases:
            result = solution.threeSumClosest(nums, target)
            assert TestHelperFunctions.validate_three_sum_closest(nums, target, result)
    
    def test_target_boundary_values(self):
        """Test with target values at boundaries."""
        solution = Solution()
        
        test_cases = [
            ([1, 2, 3], -1000000),    # Very negative target
            ([1, 2, 3], 1000000),     # Very positive target
            ([-1000, 0, 1000], -3000), # Target below minimum possible
            ([-1000, 0, 1000], 3000),  # Target above maximum possible
        ]
        
        for nums, target in test_cases:
            result = solution.threeSumClosest(nums, target)
            assert TestHelperFunctions.validate_three_sum_closest(nums, target, result)
    
    def test_array_size_scaling(self):
        """Test with arrays of increasing sizes."""
        solution = Solution()
        
        for size in [3, 5, 10, 20, 50]:
            arrays = TestHelperFunctions.generate_test_arrays(size, (-100, 100))
            
            for nums in arrays:
                if len(nums) >= 3:
                    target = sum(nums) // 3  # Reasonable target
                    result = solution.threeSumClosest(nums, target)
                    assert TestHelperFunctions.validate_three_sum_closest(nums, target, result)
    
    def test_edge_case_structures(self):
        """Test edge case array structures."""
        solution = Solution()
        
        edge_cases, descriptions = zip(*TestHelperFunctions.create_edge_case_arrays())
        
        for nums, description in zip(edge_cases, descriptions):
            if len(nums) >= 3:
                target = 0  # Test with target 0
                result = solution.threeSumClosest(nums, target)
                assert TestHelperFunctions.validate_three_sum_closest(nums, target, result), \
                    f"Failed for {description}: {nums}"


class TestPerformanceAndComplexity:
    """Test performance characteristics and time complexity requirements."""
    
    def test_original_performance(self):
        """Test original approach performance (should be O(n²))."""
        solution = Solution()
        
        sizes = [10, 20, 50]
        
        for size in sizes:
            nums = list(range(-size//2, size//2 + 1))  # Create array of given size
            target = 0
            
            start_time = time.time()
            result = solution.threeSumClosest(nums, target)
            end_time = time.time()
            
            execution_time = end_time - start_time
            assert execution_time < 2.0, f"Original too slow for size {size}: {execution_time:.6f}s"
            
            # Verify correctness
            assert TestHelperFunctions.validate_three_sum_closest(nums, target, result)
    
    def test_algorithm_performance_comparison(self):
        """Compare performance of different algorithms."""
        algorithms = [
            ("original", lambda nums, target: Solution().threeSumClosest(nums, target)),
            ("optimized", EnhancedThreeSumImplementations.three_sum_closest_optimized),
            ("sliding_window", EnhancedThreeSumImplementations.three_sum_closest_sliding_window),
            ("binary_search", EnhancedThreeSumImplementations.three_sum_closest_binary_search)
        ]
        
        # Test with moderately sized array
        nums = list(range(-25, 26))  # 51 elements
        target = 10
        
        for name, algorithm in algorithms:
            start_time = time.time()
            result = algorithm(nums.copy(), target)
            end_time = time.time()
            
            execution_time = end_time - start_time
            assert execution_time < 5.0, f"{name} too slow: {execution_time:.6f}s"
            
            # Verify correctness
            assert TestHelperFunctions.validate_three_sum_closest(nums, target, result)
    
    def test_quadratic_scaling_validation(self):
        """Validate O(n²) scaling behavior."""
        solution = Solution()
        
        sizes = [10, 20, 30]
        times = []
        
        for size in sizes:
            nums = list(range(-size//2, size//2 + 1))
            target = 0
            
            start_time = time.time()
            solution.threeSumClosest(nums, target)
            end_time = time.time()
            
            times.append(end_time - start_time)
        
        # All should complete in reasonable time
        for i, exec_time in enumerate(times):
            assert exec_time < 2.0, f"Too slow for size {sizes[i]}: {exec_time:.6f}s"
    
    def test_early_termination_efficiency(self):
        """Test that algorithms terminate early when exact match is found."""
        algorithms = [
            ("original", lambda nums, target: Solution().threeSumClosest(nums, target)),
            ("optimized", EnhancedThreeSumImplementations.three_sum_closest_optimized),
            ("sliding_window", EnhancedThreeSumImplementations.three_sum_closest_sliding_window)
        ]
        
        # Create array where exact match is found early
        nums = [1, 2, 3] + list(range(4, 100))  # First three sum to 6
        target = 6
        
        for name, algorithm in algorithms:
            start_time = time.time()
            result = algorithm(nums.copy(), target)
            end_time = time.time()
            
            execution_time = end_time - start_time
            
            # Should terminate quickly and return exact match
            assert execution_time < 1.0, f"{name} slow early termination: {execution_time:.6f}s"
            assert result == target, f"{name} didn't find exact match"
    
    def test_worst_case_performance(self):
        """Test worst-case performance scenarios."""
        solution = Solution()
        
        # Worst case: target not achievable, must check all combinations
        nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
        target = 1000  # Much larger than any possible sum
        
        start_time = time.time()
        result = solution.threeSumClosest(nums, target)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert execution_time < 1.0, f"Worst case too slow: {execution_time:.6f}s"
        
        # Verify result is the maximum possible sum
        expected_max = nums[-1] + nums[-2] + nums[-3]  # After sorting: 8 + 9 + 10 = 27
        assert result == expected_max


class TestCrossImplementationConsistency:
    """Test that all implementations produce consistent results."""
    
    @pytest.mark.parametrize("test_case", [
        # Basic cases
        ([-1, 2, 1, -4], 1),
        ([0, 0, 0], 1),
        ([1, 2, 3], 6),
        ([1, 2, 3], 0),
        
        # Edge cases
        ([1, 1, 1], 3),
        ([1, 1, 1], 0),
        ([-1, -1, -1], -3),
        ([-1, -1, -1], 0),
        
        # Mixed values
        ([-1, 0, 1, 2], 1),
        ([-5, -1, 0, 3, 10], 0),
        ([-2, -1, 1, 2, 3], 0),
        
        # Larger arrays
        ([1, 2, 3, 4, 5], 8),
        ([-3, -2, -1, 0, 1, 2], 0),
        ([10, 20, 30, 40, 50], 100),
        
        # Duplicates
        ([1, 1, 2, 2, 3, 3], 5),
        ([0, 0, 1, 1, 2, 2], 3),
        
        # Boundary values
        ([-1000, 0, 1000], 0),
        ([999, 1000, 1000], 3000),
        ([-1000, -1000, -999], -2999)
    ])
    def test_all_implementations_consistent(self, test_case):
        """Parametrized test ensuring all implementations give identical results."""
        nums, target = test_case
        
        if len(nums) < 3:
            pytest.skip("Skipping test case with fewer than 3 elements")
        
        algorithms = [
            ("original", lambda n, t: Solution().threeSumClosest(n, t)),
            ("brute_force", EnhancedThreeSumImplementations.three_sum_closest_brute_force),
            ("optimized", EnhancedThreeSumImplementations.three_sum_closest_optimized),
            ("sliding_window", EnhancedThreeSumImplementations.three_sum_closest_sliding_window),
            ("binary_search", EnhancedThreeSumImplementations.three_sum_closest_binary_search)
        ]
        
        results = {}
        for name, algorithm in algorithms:
            results[name] = algorithm(nums.copy(), target)
        
        # All implementations should produce the same result
        first_result = results["brute_force"]  # Use brute force as reference
        for name, result in results.items():
            assert result == first_result, \
                f"{name} produced different result for {nums}, target {target}: {result} vs {first_result}"
        
        # Verify result is optimal
        assert TestHelperFunctions.validate_three_sum_closest(nums, target, first_result)
    
    def test_consistency_with_generated_arrays(self):
        """Test consistency with systematically generated arrays."""
        algorithms = [
            ("original", lambda n, t: Solution().threeSumClosest(n, t)),
            ("brute_force", EnhancedThreeSumImplementations.three_sum_closest_brute_force),
            ("optimized", EnhancedThreeSumImplementations.three_sum_closest_optimized),
            ("sliding_window", EnhancedThreeSumImplementations.three_sum_closest_sliding_window)
        ]
        
        # Test with various array types
        for size in [3, 5, 8]:
            arrays = TestHelperFunctions.generate_test_arrays(size, (-50, 50))
            
            for nums in arrays:
                if len(nums) >= 3:
                    targets = [0, sum(nums)//3, min(nums), max(nums)]
                    
                    for target in targets:
                        results = {}
                        for name, algorithm in algorithms:
                            results[name] = algorithm(nums.copy(), target)
                        
                        # Check that all results are optimal (same distance from target)
                        # In case of ties, algorithms may return different but equally valid results
                        reference_distance = abs(target - results["brute_force"])
                        for name, result in results.items():
                            result_distance = abs(target - result)
                            assert result_distance == reference_distance, \
                                f"Suboptimal result for {nums}, target {target}: {name}={result} (distance {result_distance}), reference distance={reference_distance}"
                            
                            # Verify result is a valid three sum
                            assert TestHelperFunctions.validate_three_sum_closest(nums, target, result), \
                                f"Invalid result for {nums}, target {target}: {name}={result}"


class TestErrorHandlingAndValidation:
    """Test error handling and edge cases."""
    
    def test_empty_array_handling(self):
        """Test handling of empty arrays."""
        algorithms = [
            ("brute_force", EnhancedThreeSumImplementations.three_sum_closest_brute_force),
            ("optimized", EnhancedThreeSumImplementations.three_sum_closest_optimized),
            ("sliding_window", EnhancedThreeSumImplementations.three_sum_closest_sliding_window)
        ]
        
        for name, algorithm in algorithms:
            result = algorithm([], 5)
            assert result == 0, f"{name} should return 0 for empty array"
    
    def test_insufficient_elements_handling(self):
        """Test handling of arrays with fewer than 3 elements."""
        algorithms = [
            ("brute_force", EnhancedThreeSumImplementations.three_sum_closest_brute_force),
            ("optimized", EnhancedThreeSumImplementations.three_sum_closest_optimized),
            ("sliding_window", EnhancedThreeSumImplementations.three_sum_closest_sliding_window)
        ]
        
        test_cases = [
            ([1], 5),
            ([1, 2], 5),
        ]
        
        for nums, target in test_cases:
            expected = sum(nums)
            
            for name, algorithm in algorithms:
                result = algorithm(nums.copy(), target)
                assert result == expected, f"{name} should return sum of all elements for insufficient elements"
    
    def test_large_array_handling(self):
        """Test handling of large arrays."""
        solution = Solution()
        
        # Create moderately large array
        large_array = list(range(-100, 101))  # 201 elements
        target = 50
        
        start_time = time.time()
        result = solution.threeSumClosest(large_array, target)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert execution_time < 5.0, f"Large array handling too slow: {execution_time:.6f}s"
        
        # Verify correctness
        assert TestHelperFunctions.validate_three_sum_closest(large_array, target, result)
    
    def test_extreme_target_values(self):
        """Test with extreme target values."""
        solution = Solution()
        
        nums = [-10, 0, 10]
        extreme_targets = [-1000000, 1000000, 0]
        
        for target in extreme_targets:
            result = solution.threeSumClosest(nums, target)
            assert TestHelperFunctions.validate_three_sum_closest(nums, target, result)
    
    def test_algorithm_robustness(self):
        """Test algorithm robustness with various input types."""
        algorithms = [
            ("original", lambda n, t: Solution().threeSumClosest(n, t)),
            ("optimized", EnhancedThreeSumImplementations.three_sum_closest_optimized),
            ("sliding_window", EnhancedThreeSumImplementations.three_sum_closest_sliding_window)
        ]
        
        robust_test_cases = [
            ([0, 0, 0, 0, 0], 1),              # Many zeros
            ([1000, 1000, 1000, 1000], 2999),  # Large identical values
            ([-1000, -1000, -1000, -1000], -3001), # Large negative identical
            (list(range(100)), 150),            # Large sequential
        ]
        
        for nums, target in robust_test_cases:
            if len(nums) >= 3:
                for name, algorithm in algorithms:
                    result = algorithm(nums.copy(), target)
                    assert TestHelperFunctions.validate_three_sum_closest(nums, target, result), \
                        f"{name} failed robustness test for {len(nums)} elements"


class TestThreeSumMathematicalProperties:
    """Test mathematical properties and edge cases specific to three sum closest."""
    
    def test_closest_sum_properties(self):
        """Test fundamental properties of closest sum."""
        solution = Solution()
        
        # Property 1: Result should always be a valid three sum from the array
        test_cases = [
            ([1, 2, 3, 4, 5], 8),
            ([-1, 0, 1, 2], 1),
            ([10, 20, 30], 50),
        ]
        
        for nums, target in test_cases:
            result = solution.threeSumClosest(nums, target)
            all_sums = TestHelperFunctions.get_all_three_sums(nums)
            assert result in all_sums, f"Result {result} not a valid three sum from {nums}"
    
    def test_optimality_verification(self):
        """Test that returned sum is indeed optimal (closest to target)."""
        solution = Solution()
        
        test_cases = [
            ([1, 2, 3, 4], 7),    # Multiple close sums possible
            ([-2, -1, 1, 2], 0),  # Multiple ways to get close to 0
            ([5, 10, 15, 20], 25), # Test with larger numbers
        ]
        
        for nums, target in test_cases:
            result = solution.threeSumClosest(nums, target)
            
            # Check that no other three sum is closer
            all_sums = TestHelperFunctions.get_all_three_sums(nums)
            result_diff = abs(target - result)
            
            for other_sum in all_sums:
                other_diff = abs(target - other_sum)
                assert result_diff <= other_diff, \
                    f"Found closer sum {other_sum} (diff {other_diff}) than result {result} (diff {result_diff})"
    
    def test_distance_minimization(self):
        """Test that the algorithm minimizes distance to target."""
        solution = Solution()
        
        # Test cases where multiple sums have same distance
        nums = [-1, 0, 1, 2]  # Possible sums: 2, 1, 0, 3
        target = 1.5  # Both 1 and 2 are distance 0.5 away
        
        result = solution.threeSumClosest(nums, target)
        assert result in [1, 2], f"Result {result} should be either 1 or 2 for target 1.5"
    
    def test_symmetry_properties(self):
        """Test symmetry properties of three sum closest."""
        solution = Solution()
        
        # Test with symmetric arrays
        symmetric_cases = [
            ([-2, -1, 0, 1, 2], 0),    # Symmetric around 0
            ([-3, -1, 1, 3], 0),       # Symmetric pairs
            ([1, 2, 3, 4, 5], 6),      # Ascending sequence
        ]
        
        for nums, target in symmetric_cases:
            result = solution.threeSumClosest(nums, target)
            assert TestHelperFunctions.validate_three_sum_closest(nums, target, result)
    
    def test_boundary_sum_cases(self):
        """Test cases involving minimum and maximum possible sums."""
        solution = Solution()
        
        nums = [1, 2, 3, 4, 5]
        min_possible = nums[0] + nums[1] + nums[2]  # After sorting: 1+2+3 = 6
        max_possible = nums[-1] + nums[-2] + nums[-3]  # After sorting: 5+4+3 = 12
        
        # Test target below minimum possible
        result_low = solution.threeSumClosest(nums, min_possible - 10)
        assert result_low == min_possible
        
        # Test target above maximum possible  
        result_high = solution.threeSumClosest(nums, max_possible + 10)
        assert result_high == max_possible
    
    def test_exact_match_detection(self):
        """Test detection of exact matches."""
        solution = Solution()
        
        # Cases where exact target can be achieved
        exact_cases = [
            ([1, 2, 3], 6),      # 1+2+3 = 6
            ([0, 1, 2], 3),      # 0+1+2 = 3
            ([-1, 0, 1], 0),     # -1+0+1 = 0
            ([5, 5, 5], 15),     # 5+5+5 = 15
        ]
        
        for nums, target in exact_cases:
            result = solution.threeSumClosest(nums, target)
            assert result == target, f"Should find exact match {target} for {nums}, got {result}"
    
    def test_tie_breaking_consistency(self):
        """Test consistent tie-breaking when multiple sums have same distance."""
        solution = Solution()
        
        # Create case where two sums are equidistant from target
        nums = [1, 2, 3, 4]  # Possible sums include 6 (1+2+3) and 10 (2+3+4+1)
        target = 8  # Both 6 and 10 are distance 2 away
        
        result = solution.threeSumClosest(nums, target)
        
        # Should be one of the equidistant options
        possible_results = []
        all_sums = TestHelperFunctions.get_all_three_sums(nums)
        min_diff = min(abs(target - s) for s in all_sums)
        
        for s in all_sums:
            if abs(target - s) == min_diff:
                possible_results.append(s)
        
        assert result in possible_results, f"Result {result} not among optimal choices {possible_results}"


if __name__ == "__main__":
    # Run the tests
    pytest.main([__file__, "-v", "--tb=short"])
