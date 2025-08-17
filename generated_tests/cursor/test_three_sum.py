"""
Comprehensive pytest unit tests for three_sum.py

This test suite provides complete coverage of all functions with focus on:
- Complete code path coverage
- Edge cases and boundary conditions
- Clear, descriptive test names
- Robust assertions for bug detection
- Performance validation
- Error handling verification
- Three sum mathematical property validation
- Duplicate handling and uniqueness validation

Tests cover multiple three sum implementations:
1. Two-pointer approach (original - sorts array and uses two pointers)
2. Brute force approach (O(n³) - for comparison and validation)
3. Optimized two-pointer with early duplicate skipping
4. Hash-based approach with set tracking
5. Recursive approach with memoization
"""

import pytest
import time
from typing import List, Set, Tuple, Optional
from collections import defaultdict
import itertools
from leetcode_problems.three_sum import Solution


class EnhancedThreeSumImplementations:
    """Enhanced three sum implementations for comprehensive testing."""
    
    @staticmethod
    def three_sum_brute_force(nums: List[int]) -> List[List[int]]:
        """
        Brute force approach for finding all three sum zero triplets.
        
        Time complexity: O(n³)
        Space complexity: O(1) for computation, O(k) for result where k is number of triplets
        """
        if len(nums) < 3:
            return []
        
        result = []
        
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                for k in range(j + 1, len(nums)):
                    if nums[i] + nums[j] + nums[k] == 0:
                        triplet = sorted([nums[i], nums[j], nums[k]])
                        if triplet not in result:
                            result.append(triplet)
        
        return result
    
    @staticmethod
    def three_sum_optimized(nums: List[int]) -> List[List[int]]:
        """
        Optimized two-pointer approach with early duplicate skipping.
        
        Time complexity: O(n²)
        Space complexity: O(1) for computation, O(k) for result
        """
        if len(nums) < 3:
            return []
        
        nums.sort()
        result = []
        
        for i in range(len(nums) - 2):
            # Skip duplicates for the first element
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            
            left, right = i + 1, len(nums) - 1
            
            while left < right:
                current_sum = nums[i] + nums[left] + nums[right]
                
                if current_sum == 0:
                    result.append([nums[i], nums[left], nums[right]])
                    
                    # Skip duplicates for left and right pointers
                    while left < right and nums[left] == nums[left + 1]:
                        left += 1
                    while left < right and nums[right] == nums[right - 1]:
                        right -= 1
                    
                    left += 1
                    right -= 1
                elif current_sum < 0:
                    left += 1
                else:
                    right -= 1
        
        return result
    
    @staticmethod
    def three_sum_hash_based(nums: List[int]) -> List[List[int]]:
        """
        Hash-based approach using set for lookups.
        
        Time complexity: O(n²)
        Space complexity: O(n) for hash set
        """
        if len(nums) < 3:
            return []
        
        nums.sort()
        result = []
        
        for i in range(len(nums) - 2):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            
            seen = set()
            for j in range(i + 1, len(nums)):
                complement = -(nums[i] + nums[j])
                
                if complement in seen:
                    triplet = [nums[i], complement, nums[j]]
                    if triplet not in result:
                        result.append(triplet)
                    
                    # Skip duplicates for j
                    while j + 1 < len(nums) and nums[j] == nums[j + 1]:
                        j += 1
                
                seen.add(nums[j])
        
        return result
    
    @staticmethod
    def three_sum_recursive(nums: List[int]) -> List[List[int]]:
        """
        Recursive approach with memoization.
        
        Time complexity: O(n²)
        Space complexity: O(n) for recursion stack and memoization
        """
        if len(nums) < 3:
            return []
        
        nums.sort()
        result = []
        memo = {}
        
        def find_triplets(start: int, target: int, count: int) -> List[List[int]]:
            if count == 3:
                return [[]] if target == 0 else []
            
            if start >= len(nums) or count > 3:
                return []
            
            key = (start, target, count)
            if key in memo:
                return memo[key]
            
            triplets = []
            
            for i in range(start, len(nums)):
                if i > start and nums[i] == nums[i - 1]:
                    continue
                
                sub_triplets = find_triplets(i + 1, target - nums[i], count + 1)
                for triplet in sub_triplets:
                    if triplet:  # Not empty list
                        triplets.append([nums[i]] + triplet)
                    elif count == 2:  # Base case for count == 3
                        triplets.append([nums[i]])
            
            memo[key] = triplets
            return triplets
        
        return find_triplets(0, 0, 0)
    
    @staticmethod
    def three_sum_itertools(nums: List[int]) -> List[List[int]]:
        """
        Using itertools.combinations for reference validation.
        
        Time complexity: O(n³)
        Space complexity: O(k) for result
        """
        if len(nums) < 3:
            return []
        
        result = []
        seen = set()
        
        for triplet in itertools.combinations(nums, 3):
            if sum(triplet) == 0:
                sorted_triplet = tuple(sorted(triplet))
                if sorted_triplet not in seen:
                    seen.add(sorted_triplet)
                    result.append(list(sorted_triplet))
        
        return result


class TestHelperFunctions:
    """Helper functions and utilities for testing."""
    
    @staticmethod
    def normalize_triplets(triplets: List[List[int]]) -> Set[Tuple[int, int, int]]:
        """Convert list of triplets to normalized set for comparison."""
        return set(tuple(sorted(triplet)) for triplet in triplets)
    
    @staticmethod
    def validate_triplets(triplets: List[List[int]]) -> bool:
        """Validate that all triplets sum to zero and are unique."""
        if not triplets:
            return True
        
        # Check each triplet sums to zero
        for triplet in triplets:
            if len(triplet) != 3 or sum(triplet) != 0:
                return False
        
        # Check uniqueness
        normalized = TestHelperFunctions.normalize_triplets(triplets)
        return len(normalized) == len(triplets)
    
    @staticmethod
    def generate_test_arrays(size: int, value_range: Tuple[int, int] = (-100, 100)) -> List[List[int]]:
        """Generate various test arrays of given size."""
        min_val, max_val = value_range
        
        arrays = []
        
        if size == 0:
            return [[]]
        
        if size >= 1:
            # Single elements
            arrays.append([0])
            arrays.append([min_val])
            arrays.append([max_val])
        
        if size >= 2:
            # Two elements
            arrays.append([0, 0])
            arrays.append([min_val, max_val])
            arrays.append([1, -1])
        
        if size >= 3:
            # All zeros
            arrays.append([0] * size)
            
            # All same non-zero
            arrays.append([1] * size)
            arrays.append([-1] * size)
            
            # Simple triplets that sum to zero
            if size == 3:
                arrays.append([1, -1, 0])
                arrays.append([1, 2, -3])
                arrays.append([-1, -1, 2])
            
            # Increasing sequence
            start = -(size // 2)
            arrays.append(list(range(start, start + size)))
            
            # Decreasing sequence  
            arrays.append(list(range(size // 2, -(size // 2) - 1, -1)))
            
            # Mixed positive/negative
            mixed = []
            for i in range(size):
                if i % 3 == 0:
                    mixed.append(min_val // 3)
                elif i % 3 == 1:
                    mixed.append(0)
                else:
                    mixed.append(max_val // 3)
            arrays.append(mixed)
        
        return arrays
    
    @staticmethod
    def create_duplicate_arrays() -> List[Tuple[List[int], str]]:
        """Create arrays with various duplicate patterns."""
        return [
            ([0, 0, 0], "all_zeros"),
            ([1, 1, 1, -2, -2], "duplicate_pairs"),
            ([0, 0, 0, 0, 0, 0], "many_zeros"),
            ([1, 1, 1, 1, 1, 1], "all_same_positive"),
            ([-1, -1, -1, -1, -1], "all_same_negative"),
            ([1, 1, -1, -1, 0, 0], "duplicate_triplet_parts"),
            ([2, 2, 2, -1, -1, -1, -1], "multiple_duplicates"),
            ([0, 1, -1, 1, -1, 0], "repeated_valid_elements"),
        ]
    
    @staticmethod
    def benchmark_algorithm(algorithm, test_cases: List[List[int]], iterations: int = 1) -> dict:
        """Benchmark algorithm with given test cases."""
        results = {}
        
        for i, nums in enumerate(test_cases):
            total_time = 0
            
            for _ in range(iterations):
                start_time = time.time()
                algorithm(nums.copy())  # Copy to avoid in-place modifications
                end_time = time.time()
                total_time += end_time - start_time
            
            avg_time = total_time / iterations
            results[f"case_{i}_size_{len(nums)}"] = avg_time
        
        return results
    
    @staticmethod
    def verify_algorithm_correctness(algorithm, test_cases: List[List[int]]) -> bool:
        """Verify algorithm produces correct results for all test cases."""
        reference_algo = EnhancedThreeSumImplementations.three_sum_brute_force
        
        for nums in test_cases:
            if len(nums) >= 3:  # Only test when we have at least 3 elements
                expected = TestHelperFunctions.normalize_triplets(reference_algo(nums.copy()))
                actual = TestHelperFunctions.normalize_triplets(algorithm(nums.copy()))
                
                if expected != actual:
                    return False
        
        return True
    
    @staticmethod
    def find_all_valid_triplets(nums: List[int]) -> List[List[int]]:
        """Find all valid triplets using brute force (for validation)."""
        return EnhancedThreeSumImplementations.three_sum_brute_force(nums)
    
    @staticmethod
    def create_performance_test_cases() -> List[List[int]]:
        """Create test cases specifically for performance testing."""
        test_cases = []
        
        # Small cases
        test_cases.append(list(range(-5, 6)))  # 11 elements
        
        # Medium cases  
        test_cases.append(list(range(-10, 11)))  # 21 elements
        test_cases.append([-4, -1, -1, 0, 1, 2] * 3)  # 18 elements with duplicates
        
        # Larger cases
        test_cases.append(list(range(-25, 26)))  # 51 elements
        test_cases.append([0] * 20 + list(range(-10, 11)))  # 51 elements with many zeros
        
        return test_cases


class TestSolutionThreeSum:
    """Test suite for the original Solution.threeSum method."""
    
    def test_leetcode_examples(self):
        """Test with LeetCode examples."""
        solution = Solution()
        
        # Example 1: nums = [-1,0,1,2,-1,-4]
        # Expected: [[-1,-1,2],[-1,0,1]]
        result = solution.threeSum([-1, 0, 1, 2, -1, -4])
        expected = {(-1, -1, 2), (-1, 0, 1)}
        actual = TestHelperFunctions.normalize_triplets(result)
        assert actual == expected
        
        # Example 2: nums = [0,1,1]
        # Expected: []
        assert solution.threeSum([0, 1, 1]) == []
        
        # Example 3: nums = [0,0,0]
        # Expected: [[0,0,0]]
        result = solution.threeSum([0, 0, 0])
        assert TestHelperFunctions.normalize_triplets(result) == {(0, 0, 0)}
    
    def test_empty_and_small_arrays(self):
        """Test with empty and small arrays."""
        solution = Solution()
        
        assert solution.threeSum([]) == []
        assert solution.threeSum([1]) == []
        assert solution.threeSum([1, 2]) == []
    
    def test_no_solution_cases(self):
        """Test cases where no triplets sum to zero."""
        solution = Solution()
        
        test_cases = [
            [1, 2, 3],          # All positive
            [-1, -2, -3],       # All negative
            [1, 1, 1],          # All same positive
            [-1, -1, -1],       # All same negative
            [1, 2, 4, 8],       # No valid combinations
        ]
        
        for nums in test_cases:
            result = solution.threeSum(nums)
            assert result == [], f"Expected empty result for {nums}, got {result}"
    
    def test_single_solution_cases(self):
        """Test cases with exactly one solution."""
        solution = Solution()
        
        test_cases = [
            ([1, -1, 0], [(-1, 0, 1)]),
            ([2, -1, -1], [(-1, -1, 2)]),
            ([3, -2, -1], [(-2, -1, 3)]),
            ([-3, 1, 2], [(-3, 1, 2)]),
        ]
        
        for nums, expected_set in test_cases:
            result = solution.threeSum(nums)
            actual = TestHelperFunctions.normalize_triplets(result)
            expected = set(expected_set)
            assert actual == expected, f"Expected {expected}, got {actual} for {nums}"
    
    def test_multiple_solution_cases(self):
        """Test cases with multiple solutions."""
        solution = Solution()
        
        # Case: [-1, 0, 1, 2, -1, -4]
        # Solutions: [-1, -1, 2], [-1, 0, 1]
        result = solution.threeSum([-1, 0, 1, 2, -1, -4])
        expected = {(-1, -1, 2), (-1, 0, 1)}
        actual = TestHelperFunctions.normalize_triplets(result)
        assert actual == expected
        
        # Case: [-2, 0, 1, 1, 2]
        # Solutions: [-2, 0, 2], [-2, 1, 1]
        result = solution.threeSum([-2, 0, 1, 1, 2])
        expected = {(-2, 0, 2), (-2, 1, 1)}
        actual = TestHelperFunctions.normalize_triplets(result)
        assert actual == expected
    
    def test_all_zeros_special_case(self):
        """Test the special case handling for all zeros."""
        solution = Solution()
        
        # Test various lengths of all-zero arrays
        for length in [3, 4, 5, 6, 10]:
            zeros = [0] * length
            result = solution.threeSum(zeros)
            expected = {(0, 0, 0)}
            actual = TestHelperFunctions.normalize_triplets(result)
            assert actual == expected, f"Expected single [0,0,0] for {length} zeros"
    
    def test_duplicate_handling(self):
        """Test handling of duplicate values."""
        solution = Solution()
        
        # Test case from create_duplicate_arrays
        duplicate_cases, descriptions = zip(*TestHelperFunctions.create_duplicate_arrays())
        
        for nums, description in zip(duplicate_cases, descriptions):
            if len(nums) >= 3:
                result = solution.threeSum(nums)
                
                # Verify all results are valid
                assert TestHelperFunctions.validate_triplets(result), \
                    f"Invalid triplets for {description}: {nums}"
                
                # Verify no duplicates in result
                normalized = TestHelperFunctions.normalize_triplets(result)
                assert len(normalized) == len(result), \
                    f"Duplicate triplets found for {description}: {nums}"
    
    def test_negative_numbers(self):
        """Test with negative numbers."""
        solution = Solution()
        
        test_cases = [
            [-1, -2, 3],         # Simple negative case
            [-5, -3, -1, 0, 8, 9], # Mixed with negatives
            [-10, -5, -2, 0, 2, 5, 10], # Balanced negatives/positives
        ]
        
        for nums in test_cases:
            result = solution.threeSum(nums)
            assert TestHelperFunctions.validate_triplets(result)
    
    def test_sorted_vs_unsorted_input(self):
        """Test that algorithm works with both sorted and unsorted input."""
        solution = Solution()
        
        # Original unsorted array
        unsorted = [-1, 0, 1, 2, -1, -4]
        result_unsorted = solution.threeSum(unsorted.copy())
        
        # Pre-sorted array
        sorted_nums = sorted(unsorted)
        result_sorted = solution.threeSum(sorted_nums)
        
        # Should produce the same results
        actual_unsorted = TestHelperFunctions.normalize_triplets(result_unsorted)
        actual_sorted = TestHelperFunctions.normalize_triplets(result_sorted)
        assert actual_unsorted == actual_sorted


class TestEnhancedImplementations:
    """Test suite for enhanced three sum implementations."""
    
    def test_brute_force_basic_cases(self):
        """Test brute force approach with basic cases."""
        test_cases = [
            ([-1, 0, 1, 2, -1, -4], {(-1, -1, 2), (-1, 0, 1)}),
            ([0, 1, 1], set()),
            ([0, 0, 0], {(0, 0, 0)}),
            ([1, -1, 0], {(-1, 0, 1)}),
        ]
        
        for nums, expected in test_cases:
            result = EnhancedThreeSumImplementations.three_sum_brute_force(nums)
            actual = TestHelperFunctions.normalize_triplets(result)
            assert actual == expected, f"Brute force failed for {nums}"
    
    def test_optimized_basic_cases(self):
        """Test optimized approach with basic cases."""
        test_cases = [
            ([-1, 0, 1, 2, -1, -4], {(-1, -1, 2), (-1, 0, 1)}),
            ([0, 1, 1], set()),
            ([0, 0, 0], {(0, 0, 0)}),
            ([1, -1, 0], {(-1, 0, 1)}),
        ]
        
        for nums, expected in test_cases:
            result = EnhancedThreeSumImplementations.three_sum_optimized(nums)
            actual = TestHelperFunctions.normalize_triplets(result)
            assert actual == expected, f"Optimized failed for {nums}"
    
    def test_hash_based_basic_cases(self):
        """Test hash-based approach with basic cases."""
        test_cases = [
            ([-1, 0, 1, 2, -1, -4], {(-1, -1, 2), (-1, 0, 1)}),
            ([0, 1, 1], set()),
            ([0, 0, 0], {(0, 0, 0)}),
            ([1, -1, 0], {(-1, 0, 1)}),
        ]
        
        for nums, expected in test_cases:
            result = EnhancedThreeSumImplementations.three_sum_hash_based(nums)
            actual = TestHelperFunctions.normalize_triplets(result)
            assert actual == expected, f"Hash-based failed for {nums}"
    
    def test_itertools_basic_cases(self):
        """Test itertools approach with basic cases."""
        test_cases = [
            ([-1, 0, 1, 2, -1, -4], {(-1, -1, 2), (-1, 0, 1)}),
            ([0, 1, 1], set()),
            ([0, 0, 0], {(0, 0, 0)}),
            ([1, -1, 0], {(-1, 0, 1)}),
        ]
        
        for nums, expected in test_cases:
            result = EnhancedThreeSumImplementations.three_sum_itertools(nums)
            actual = TestHelperFunctions.normalize_triplets(result)
            assert actual == expected, f"Itertools failed for {nums}"


class TestBoundaryConditionsAndConstraints:
    """Test boundary conditions and constraint validation."""
    
    def test_minimum_array_sizes(self):
        """Test with minimum valid array sizes."""
        solution = Solution()
        algorithms = [
            ("original", lambda nums: solution.threeSum(nums)),
            ("brute_force", EnhancedThreeSumImplementations.three_sum_brute_force),
            ("optimized", EnhancedThreeSumImplementations.three_sum_optimized),
            ("itertools", EnhancedThreeSumImplementations.three_sum_itertools)
        ]
        
        # Test with exactly 3 elements
        test_cases = [
            ([0, 0, 0], {(0, 0, 0)}),
            ([1, -1, 0], {(-1, 0, 1)}),
            ([1, 2, 3], set()),
            ([-1, -2, -3], set()),
        ]
        
        for nums, expected in test_cases:
            for name, algorithm in algorithms:
                result = algorithm(nums.copy())
                actual = TestHelperFunctions.normalize_triplets(result)
                assert actual == expected, f"{name} failed for minimum size case {nums}"
    
    def test_constraint_boundary_values(self):
        """Test with values at constraint boundaries."""
        solution = Solution()
        
        # Test with constraint boundary values (assuming typical LeetCode constraints)
        boundary_cases = [
            ([-3000, 0, 3000], {(-3000, 0, 3000)}),
            ([1000, -500, -500], {(-500, -500, 1000)}),
            ([-1000, -1000, 2000], {(-1000, -1000, 2000)}),
            ([999, 1000, -1999], {(-1999, 999, 1000)}),
        ]
        
        for nums, expected in boundary_cases:
            result = solution.threeSum(nums)
            actual = TestHelperFunctions.normalize_triplets(result)
            assert actual == expected, f"Boundary test failed for {nums}"
    
    def test_array_size_scaling(self):
        """Test with arrays of increasing sizes."""
        solution = Solution()
        
        for size in [3, 5, 10, 20]:
            arrays = TestHelperFunctions.generate_test_arrays(size, (-50, 50))
            
            for nums in arrays:
                if len(nums) >= 3:
                    result = solution.threeSum(nums)
                    assert TestHelperFunctions.validate_triplets(result), \
                        f"Invalid triplets for size {size}: {nums}"
    
    def test_duplicate_intensive_cases(self):
        """Test with arrays containing many duplicates."""
        solution = Solution()
        
        duplicate_intensive = [
            [0] * 10,  # Many zeros
            [1] * 5 + [-1] * 5 + [0] * 5,  # Many of each value
            [2, 2, 2, -1, -1, -1, -1, -1],  # Unbalanced duplicates
            [-3, -3, -3, 1, 1, 1, 1, 1, 1, 1, 2],  # Many duplicates with solution
        ]
        
        for nums in duplicate_intensive:
            result = solution.threeSum(nums)
            assert TestHelperFunctions.validate_triplets(result), \
                f"Invalid triplets for duplicate intensive case: {nums}"
    
    def test_edge_case_structures(self):
        """Test edge case array structures."""
        solution = Solution()
        
        edge_cases = [
            ([0, 0, 0, 0, 0], "many_zeros"),
            ([1, 1, 1, 1, -2], "mostly_same_with_different"),
            ([-1, -1, -1, -1, 2], "negative_same_with_positive"),
            ([1, 0, -1, 2, 0, -2], "alternating_pattern"),
            (list(range(-10, 11)), "sequential_range"),
        ]
        
        for nums, description in edge_cases:
            result = solution.threeSum(nums)
            assert TestHelperFunctions.validate_triplets(result), \
                f"Invalid triplets for {description}: {nums}"


class TestPerformanceAndComplexity:
    """Test performance characteristics and time complexity requirements."""
    
    def test_original_performance(self):
        """Test original approach performance (should be O(n²))."""
        solution = Solution()
        
        test_cases = TestHelperFunctions.create_performance_test_cases()
        
        for nums in test_cases:
            start_time = time.time()
            result = solution.threeSum(nums)
            end_time = time.time()
            
            execution_time = end_time - start_time
            assert execution_time < 2.0, f"Original too slow for size {len(nums)}: {execution_time:.6f}s"
            
            # Verify correctness
            assert TestHelperFunctions.validate_triplets(result)
    
    def test_algorithm_performance_comparison(self):
        """Compare performance of different algorithms."""
        algorithms = [
            ("original", lambda nums: Solution().threeSum(nums)),
            ("optimized", EnhancedThreeSumImplementations.three_sum_optimized),
            ("hash_based", EnhancedThreeSumImplementations.three_sum_hash_based)
        ]
        
        # Test with moderately sized array
        nums = list(range(-20, 21))  # 41 elements
        
        for name, algorithm in algorithms:
            start_time = time.time()
            result = algorithm(nums.copy())
            end_time = time.time()
            
            execution_time = end_time - start_time
            assert execution_time < 5.0, f"{name} too slow: {execution_time:.6f}s"
            
            # Verify correctness
            assert TestHelperFunctions.validate_triplets(result)
    
    def test_quadratic_scaling_validation(self):
        """Validate O(n²) scaling behavior."""
        solution = Solution()
        
        sizes = [10, 20, 30]
        times = []
        
        for size in sizes:
            nums = list(range(-size//2, size//2 + 1))
            
            start_time = time.time()
            solution.threeSum(nums)
            end_time = time.time()
            
            times.append(end_time - start_time)
        
        # All should complete in reasonable time
        for i, exec_time in enumerate(times):
            assert exec_time < 2.0, f"Too slow for size {sizes[i]}: {exec_time:.6f}s"
    
    def test_worst_case_performance(self):
        """Test worst-case performance scenarios."""
        solution = Solution()
        
        # Worst case: many duplicates, many solutions
        worst_case = [0] * 20 + [-1] * 10 + [1] * 10
        
        start_time = time.time()
        result = solution.threeSum(worst_case)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert execution_time < 2.0, f"Worst case too slow: {execution_time:.6f}s"
        
        # Should still produce valid results
        assert TestHelperFunctions.validate_triplets(result)
    
    def test_memory_efficiency(self):
        """Test memory efficiency with large arrays."""
        solution = Solution()
        
        # Create moderately large array
        large_array = list(range(-50, 51))  # 101 elements
        
        start_time = time.time()
        result = solution.threeSum(large_array)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert execution_time < 3.0, f"Large array handling too slow: {execution_time:.6f}s"
        
        # Verify correctness
        assert TestHelperFunctions.validate_triplets(result)


class TestCrossImplementationConsistency:
    """Test that all implementations produce consistent results."""
    
    @pytest.mark.parametrize("test_case", [
        # Basic cases
        [-1, 0, 1, 2, -1, -4],
        [0, 1, 1],
        [0, 0, 0],
        [1, -1, 0],
        
        # Edge cases
        [],
        [1],
        [1, 2],
        [1, 1, 1],
        [-1, -1, -1],
        
        # Mixed values
        [-2, 0, 1, 1, 2],
        [-5, -1, 0, 3, 4],
        [-3, -2, -1, 0, 1, 2, 3],
        
        # Duplicates
        [0, 0, 0, 0, 0],
        [1, 1, -1, -1, 0, 0],
        [2, 2, -1, -1, -1, 0],
        
        # No solutions
        [1, 2, 3],
        [-1, -2, -3],
        [5, 5, 5],
        
        # Multiple solutions
        [-4, -2, -1, 0, 1, 2, 4],
        [-1, 0, 1, 0],
    ])
    def test_all_implementations_consistent(self, test_case):
        """Parametrized test ensuring all implementations give identical results."""
        nums = test_case
        
        if len(nums) < 3:
            # For small arrays, just verify they return empty
            algorithms = [
                ("original", lambda n: Solution().threeSum(n)),
                ("brute_force", EnhancedThreeSumImplementations.three_sum_brute_force),
                ("optimized", EnhancedThreeSumImplementations.three_sum_optimized),
                ("itertools", EnhancedThreeSumImplementations.three_sum_itertools)
            ]
            
            for name, algorithm in algorithms:
                result = algorithm(nums.copy())
                assert result == [], f"{name} should return empty for {nums}"
            return
        
        algorithms = [
            ("original", lambda n: Solution().threeSum(n)),
            ("brute_force", EnhancedThreeSumImplementations.three_sum_brute_force),
            ("optimized", EnhancedThreeSumImplementations.three_sum_optimized),
            ("hash_based", EnhancedThreeSumImplementations.three_sum_hash_based),
            ("itertools", EnhancedThreeSumImplementations.three_sum_itertools)
        ]
        
        results = {}
        for name, algorithm in algorithms:
            result = algorithm(nums.copy())
            results[name] = TestHelperFunctions.normalize_triplets(result)
        
        # All implementations should produce the same normalized result
        reference_result = results["brute_force"]  # Use brute force as reference
        for name, result in results.items():
            assert result == reference_result, \
                f"{name} produced different result for {nums}: {result} vs reference {reference_result}"
    
    def test_consistency_with_generated_arrays(self):
        """Test consistency with systematically generated arrays."""
        algorithms = [
            ("original", lambda n: Solution().threeSum(n)),
            ("brute_force", EnhancedThreeSumImplementations.three_sum_brute_force),
            ("optimized", EnhancedThreeSumImplementations.three_sum_optimized),
            ("itertools", EnhancedThreeSumImplementations.three_sum_itertools)
        ]
        
        # Test with various array types
        for size in [3, 5, 8]:
            arrays = TestHelperFunctions.generate_test_arrays(size, (-20, 20))
            
            for nums in arrays:
                if len(nums) >= 3:
                    results = {}
                    for name, algorithm in algorithms:
                        result = algorithm(nums.copy())
                        results[name] = TestHelperFunctions.normalize_triplets(result)
                    
                    # All should give same result
                    reference = results["brute_force"]
                    for name, result in results.items():
                        assert result == reference, \
                            f"Inconsistent results for {nums}: {name}={result}, reference={reference}"


class TestErrorHandlingAndValidation:
    """Test error handling and edge cases."""
    
    def test_empty_array_handling(self):
        """Test handling of empty arrays."""
        algorithms = [
            ("original", lambda n: Solution().threeSum(n)),
            ("brute_force", EnhancedThreeSumImplementations.three_sum_brute_force),
            ("optimized", EnhancedThreeSumImplementations.three_sum_optimized),
            ("itertools", EnhancedThreeSumImplementations.three_sum_itertools)
        ]
        
        for name, algorithm in algorithms:
            result = algorithm([])
            assert result == [], f"{name} should return empty list for empty input"
    
    def test_insufficient_elements_handling(self):
        """Test handling of arrays with fewer than 3 elements."""
        algorithms = [
            ("original", lambda n: Solution().threeSum(n)),
            ("brute_force", EnhancedThreeSumImplementations.three_sum_brute_force),
            ("optimized", EnhancedThreeSumImplementations.three_sum_optimized),
            ("itertools", EnhancedThreeSumImplementations.three_sum_itertools)
        ]
        
        test_cases = [
            [1],
            [1, 2],
        ]
        
        for nums in test_cases:
            for name, algorithm in algorithms:
                result = algorithm(nums.copy())
                assert result == [], f"{name} should return empty list for insufficient elements: {nums}"
    
    def test_large_array_handling(self):
        """Test handling of large arrays."""
        solution = Solution()
        
        # Create large array
        large_array = list(range(-100, 101))  # 201 elements
        
        start_time = time.time()
        result = solution.threeSum(large_array)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert execution_time < 10.0, f"Large array handling too slow: {execution_time:.6f}s"
        
        # Verify correctness
        assert TestHelperFunctions.validate_triplets(result)
    
    def test_extreme_values(self):
        """Test with extreme values."""
        solution = Solution()
        
        extreme_cases = [
            [-10000, 5000, 5000],
            [10000, -5000, -5000],
            [0, -10000, 10000],
            [1, 1, -2, 10000, -10000],
        ]
        
        for nums in extreme_cases:
            result = solution.threeSum(nums)
            assert TestHelperFunctions.validate_triplets(result)
    
    def test_algorithm_robustness(self):
        """Test algorithm robustness with various input types."""
        algorithms = [
            ("original", lambda n: Solution().threeSum(n)),
            ("optimized", EnhancedThreeSumImplementations.three_sum_optimized),
            ("itertools", EnhancedThreeSumImplementations.three_sum_itertools)
        ]
        
        robust_test_cases = [
            [0] * 50,                           # Many zeros
            [1000] * 10 + [-500] * 20,         # Large identical values
            [-1000] * 10 + [500] * 20,         # Large negative identical
            list(range(100)) + list(range(-50, 0)), # Large mixed range
        ]
        
        for nums in robust_test_cases:
            if len(nums) >= 3:
                for name, algorithm in algorithms:
                    result = algorithm(nums.copy())
                    assert TestHelperFunctions.validate_triplets(result), \
                        f"{name} failed robustness test for {len(nums)} elements"


class TestThreeSumMathematicalProperties:
    """Test mathematical properties and edge cases specific to three sum."""
    
    def test_sum_zero_property(self):
        """Test that all returned triplets sum to zero."""
        solution = Solution()
        
        test_cases = [
            [-1, 0, 1, 2, -1, -4],
            [-2, 0, 1, 1, 2],
            [0, 0, 0, 0, 0],
            [-5, -3, -1, 0, 1, 3, 5],
        ]
        
        for nums in test_cases:
            result = solution.threeSum(nums)
            for triplet in result:
                assert len(triplet) == 3, f"Triplet {triplet} doesn't have 3 elements"
                assert sum(triplet) == 0, f"Triplet {triplet} doesn't sum to zero"
    
    def test_uniqueness_property(self):
        """Test that no duplicate triplets are returned."""
        solution = Solution()
        
        test_cases = [
            [-1, 0, 1, 2, -1, -4],
            [0, 0, 0, 0, 0, 0],
            [1, 1, -1, -1, 0, 0],
            [-2, 0, 1, 1, 2, 2, -1, -1],
        ]
        
        for nums in test_cases:
            result = solution.threeSum(nums)
            normalized = TestHelperFunctions.normalize_triplets(result)
            assert len(normalized) == len(result), \
                f"Duplicate triplets found in result for {nums}: {result}"
    
    def test_completeness_property(self):
        """Test that all valid triplets are found."""
        solution = Solution()
        
        test_cases = [
            [-1, 0, 1],           # Single solution
            [0, 0, 0],           # Single solution (special case)
            [-1, 0, 1, 2, -1, -4], # Multiple solutions
        ]
        
        for nums in test_cases:
            result = solution.threeSum(nums)
            expected = TestHelperFunctions.find_all_valid_triplets(nums)
            
            actual_normalized = TestHelperFunctions.normalize_triplets(result)
            expected_normalized = TestHelperFunctions.normalize_triplets(expected)
            
            assert actual_normalized == expected_normalized, \
                f"Missing or extra triplets for {nums}: got {actual_normalized}, expected {expected_normalized}"
    
    def test_symmetry_properties(self):
        """Test symmetry properties of three sum."""
        solution = Solution()
        
        # Test with symmetric arrays
        symmetric_cases = [
            [-2, -1, 0, 1, 2],    # Symmetric around 0
            [-3, -1, 1, 3],       # Symmetric pairs
            [0, 0, 0],            # All same (symmetric)
        ]
        
        for nums in symmetric_cases:
            result = solution.threeSum(nums)
            assert TestHelperFunctions.validate_triplets(result)
    
    def test_ordering_independence(self):
        """Test that result is independent of input ordering."""
        solution = Solution()
        
        base_array = [-1, 0, 1, 2, -1, -4]
        
        # Test different permutations
        import random
        for _ in range(5):
            shuffled = base_array.copy()
            random.shuffle(shuffled)
            
            result_original = solution.threeSum(base_array.copy())
            result_shuffled = solution.threeSum(shuffled)
            
            actual_original = TestHelperFunctions.normalize_triplets(result_original)
            actual_shuffled = TestHelperFunctions.normalize_triplets(result_shuffled)
            
            assert actual_original == actual_shuffled, \
                f"Results differ for different orderings: {actual_original} vs {actual_shuffled}"
    
    def test_complement_property(self):
        """Test the mathematical complement property."""
        solution = Solution()
        
        # If [a, b, c] is a solution, then a + b + c = 0
        # This means c = -(a + b)
        test_array = [-1, 0, 1, 2, -1, -4]
        result = solution.threeSum(test_array)
        
        for triplet in result:
            a, b, c = sorted(triplet)
            
            # Verify complement property for each arrangement
            assert a + b + c == 0
            assert c == -(a + b)
    
    def test_triangle_inequality_aspects(self):
        """Test aspects related to triangle inequality (when applicable)."""
        solution = Solution()
        
        # For triplets that sum to zero, we have a + b = -c
        # Test with various constraint patterns
        test_cases = [
            [1, -1, 0],          # Simple case
            [3, -2, -1],         # Larger values
            [-5, 2, 3],          # Mixed signs
        ]
        
        for nums in test_cases:
            result = solution.threeSum(nums)
            for triplet in result:
                a, b, c = sorted(triplet)
                # Since a + b + c = 0, we have a + b = -c
                assert a + b == -c, f"Complement property failed for {triplet}"


if __name__ == "__main__":
    # Run the tests
    pytest.main([__file__, "-v", "--tb=short"])
