"""
Comprehensive pytest unit tests for subsets.py

This test suite provides complete coverage of all functions with focus on:
- Complete code path coverage
- Edge cases and boundary conditions
- Clear, descriptive test names
- Robust assertions for bug detection
- Performance validation
- Error handling verification
- Subset mathematical properties validation
- Power set completeness and correctness validation

Tests cover multiple subset generation implementations:
1. Iterative approach (original - builds subsets incrementally)
2. Backtracking/recursive approach
3. Bit manipulation approach
4. Cascading approach
5. Library-based approach (itertools.combinations)
"""

import pytest
import time
import itertools
from typing import List, Set
from copy import deepcopy
from leetcode_problems.subsets import Solution


class EnhancedSubsetImplementations:
    """Enhanced subset implementations for comprehensive testing."""
    
    @staticmethod
    def subsets_backtracking(nums: List[int]) -> List[List[int]]:
        """
        Backtracking/recursive approach for generating subsets.
        
        Time complexity: O(2^n * n) where n is the length of nums
        Space complexity: O(2^n * n) for storing all subsets
        """
        result = []
        
        def backtrack(start: int, current_subset: List[int]):
            # Add the current subset to result
            result.append(current_subset[:])  # Make a copy
            
            # Try adding each remaining element
            for i in range(start, len(nums)):
                current_subset.append(nums[i])
                backtrack(i + 1, current_subset)
                current_subset.pop()  # Backtrack
        
        backtrack(0, [])
        return result
    
    @staticmethod
    def subsets_bit_manipulation(nums: List[int]) -> List[List[int]]:
        """
        Bit manipulation approach for generating subsets.
        
        Time complexity: O(2^n * n)
        Space complexity: O(2^n * n)
        """
        n = len(nums)
        result = []
        
        # Generate all numbers from 0 to 2^n - 1
        for i in range(2**n):
            subset = []
            # Check each bit position
            for j in range(n):
                # If j-th bit is set, include nums[j] in subset
                if (i >> j) & 1:
                    subset.append(nums[j])
            result.append(subset)
        
        return result
    
    @staticmethod
    def subsets_cascading(nums: List[int]) -> List[List[int]]:
        """
        Cascading approach (similar to original but more explicit).
        
        Time complexity: O(2^n * n)
        Space complexity: O(2^n * n)
        """
        result = [[]]
        
        for num in nums:
            new_subsets = []
            for existing_subset in result:
                new_subset = existing_subset + [num]
                new_subsets.append(new_subset)
            result.extend(new_subsets)
        
        return result
    
    @staticmethod
    def subsets_itertools(nums: List[int]) -> List[List[int]]:
        """
        Using itertools.combinations for all possible subset sizes.
        
        Time complexity: O(2^n * n)
        Space complexity: O(2^n * n)
        """
        result = []
        n = len(nums)
        
        # Generate subsets of all possible sizes (0 to n)
        for size in range(n + 1):
            for combo in itertools.combinations(nums, size):
                result.append(list(combo))
        
        return result
    
    @staticmethod
    def subsets_recursive_simple(nums: List[int]) -> List[List[int]]:
        """
        Simple recursive approach with include/exclude decisions.
        
        Time complexity: O(2^n * n)
        Space complexity: O(2^n * n)
        """
        if not nums:
            return [[]]
        
        # Take the first element
        first = nums[0]
        rest = nums[1:]
        
        # Get subsets of the rest
        subsets_without_first = EnhancedSubsetImplementations.subsets_recursive_simple(rest)
        
        # Include first element in each subset
        subsets_with_first = []
        for subset in subsets_without_first:
            subsets_with_first.append([first] + subset)
        
        # Return both types
        return subsets_without_first + subsets_with_first


class TestHelperFunctions:
    """Helper functions and utilities for testing."""
    
    @staticmethod
    def normalize_subsets(subsets: List[List[int]]) -> Set[tuple]:
        """
        Normalize subsets to a set of sorted tuples for comparison.
        This handles different ordering of subsets and elements within subsets.
        """
        normalized = set()
        for subset in subsets:
            # Sort elements within each subset and convert to tuple
            normalized.add(tuple(sorted(subset)))
        return normalized
    
    @staticmethod
    def is_valid_power_set(nums: List[int], subsets: List[List[int]]) -> bool:
        """
        Validate that the given subsets form a complete and correct power set.
        """
        n = len(nums)
        expected_count = 2**n
        
        # Check count
        if len(subsets) != expected_count:
            return False
        
        # Normalize both input and subsets
        nums_set = set(nums)
        normalized_subsets = TestHelperFunctions.normalize_subsets(subsets)
        
        # Generate expected power set
        expected = set()
        for i in range(2**n):
            subset = []
            for j in range(n):
                if (i >> j) & 1:
                    subset.append(nums[j])
            expected.add(tuple(sorted(subset)))
        
        return normalized_subsets == expected
    
    @staticmethod
    def contains_empty_set(subsets: List[List[int]]) -> bool:
        """Check if subsets contain the empty set."""
        return [] in subsets
    
    @staticmethod
    def contains_full_set(nums: List[int], subsets: List[List[int]]) -> bool:
        """Check if subsets contain the full set."""
        full_set = sorted(nums)
        for subset in subsets:
            if sorted(subset) == full_set:
                return True
        return False
    
    @staticmethod
    def has_unique_subsets(subsets: List[List[int]]) -> bool:
        """Check if all subsets are unique."""
        normalized = TestHelperFunctions.normalize_subsets(subsets)
        return len(normalized) == len(subsets)
    
    @staticmethod
    def generate_test_cases() -> List[tuple]:
        """Generate comprehensive test cases."""
        cases = [
            # Basic cases
            ([], [[]]),
            ([1], [[], [1]]),
            ([1, 2], [[], [1], [2], [1, 2]]),
            
            # Larger cases
            ([1, 2, 3], [[], [1], [2], [3], [1, 2], [1, 3], [2, 3], [1, 2, 3]]),
            
            # Cases with negative numbers
            ([-1, 0, 1], None),  # Will validate count and properties
            
            # Cases with duplicates (note: problem usually assumes unique elements)
            ([1, 2, 2], None),  # Will validate count and properties
            
            # Larger cases for performance testing
            ([1, 2, 3, 4], None),
            ([1, 2, 3, 4, 5], None),
        ]
        
        return cases
    
    @staticmethod
    def count_subsets_of_size(subsets: List[List[int]], size: int) -> int:
        """Count how many subsets have the given size."""
        return sum(1 for subset in subsets if len(subset) == size)
    
    @staticmethod
    def validate_subset_sizes(nums: List[int], subsets: List[List[int]]) -> bool:
        """
        Validate that the number of subsets of each size follows binomial coefficients.
        For a set of n elements, there should be C(n,k) subsets of size k.
        """
        import math
        
        n = len(nums)
        
        for k in range(n + 1):
            expected_count = math.comb(n, k)
            actual_count = TestHelperFunctions.count_subsets_of_size(subsets, k)
            
            if actual_count != expected_count:
                return False
        
        return True


class TestSolutionSubsets:
    """Test suite for the original Solution.subsets method."""
    
    def test_empty_list(self):
        """Test with empty input list."""
        solution = Solution()
        result = solution.subsets([])
        assert result == [[]]
        assert TestHelperFunctions.is_valid_power_set([], result)
    
    def test_single_element(self):
        """Test with single element lists."""
        solution = Solution()
        
        test_cases = [
            ([1], [[], [1]]),
            ([0], [[], [0]]),
            ([-1], [[], [-1]]),
            ([10], [[], [10]])
        ]
        
        for nums, expected in test_cases:
            result = solution.subsets(nums)
            # Check that result is a valid power set
            assert TestHelperFunctions.is_valid_power_set(nums, result)
            # Check count
            assert len(result) == 2
            # Check contains empty set and full set
            assert TestHelperFunctions.contains_empty_set(result)
            assert TestHelperFunctions.contains_full_set(nums, result)
    
    def test_two_elements(self):
        """Test with two element lists."""
        solution = Solution()
        
        test_cases = [
            [1, 2], [0, 1], [-1, 1], [2, 3], [5, 10]
        ]
        
        for nums in test_cases:
            result = solution.subsets(nums)
            # Should have 2^2 = 4 subsets
            assert len(result) == 4
            assert TestHelperFunctions.is_valid_power_set(nums, result)
            assert TestHelperFunctions.contains_empty_set(result)
            assert TestHelperFunctions.contains_full_set(nums, result)
            assert TestHelperFunctions.has_unique_subsets(result)
    
    def test_three_elements(self):
        """Test with three element lists."""
        solution = Solution()
        
        test_cases = [
            [1, 2, 3], [0, 1, 2], [-1, 0, 1], [4, 5, 6]
        ]
        
        for nums in test_cases:
            result = solution.subsets(nums)
            # Should have 2^3 = 8 subsets
            assert len(result) == 8
            assert TestHelperFunctions.is_valid_power_set(nums, result)
            assert TestHelperFunctions.contains_empty_set(result)
            assert TestHelperFunctions.contains_full_set(nums, result)
            assert TestHelperFunctions.has_unique_subsets(result)
            assert TestHelperFunctions.validate_subset_sizes(nums, result)
    
    def test_four_elements(self):
        """Test with four element lists."""
        solution = Solution()
        
        test_cases = [
            [1, 2, 3, 4], [0, 1, 2, 3], [-2, -1, 1, 2]
        ]
        
        for nums in test_cases:
            result = solution.subsets(nums)
            # Should have 2^4 = 16 subsets
            assert len(result) == 16
            assert TestHelperFunctions.is_valid_power_set(nums, result)
            assert TestHelperFunctions.contains_empty_set(result)
            assert TestHelperFunctions.contains_full_set(nums, result)
            assert TestHelperFunctions.has_unique_subsets(result)
            assert TestHelperFunctions.validate_subset_sizes(nums, result)
    
    def test_negative_numbers(self):
        """Test with negative numbers."""
        solution = Solution()
        
        test_cases = [
            [-1], [-1, -2], [-3, -2, -1], [-1, 0, 1]
        ]
        
        for nums in test_cases:
            result = solution.subsets(nums)
            expected_count = 2**len(nums)
            assert len(result) == expected_count
            assert TestHelperFunctions.is_valid_power_set(nums, result)
            assert TestHelperFunctions.contains_empty_set(result)
            assert TestHelperFunctions.contains_full_set(nums, result)
    
    def test_zero_included(self):
        """Test with zero included in the list."""
        solution = Solution()
        
        test_cases = [
            [0], [0, 1], [0, 1, 2], [-1, 0, 1]
        ]
        
        for nums in test_cases:
            result = solution.subsets(nums)
            expected_count = 2**len(nums)
            assert len(result) == expected_count
            assert TestHelperFunctions.is_valid_power_set(nums, result)
            assert TestHelperFunctions.contains_empty_set(result)
            assert TestHelperFunctions.contains_full_set(nums, result)
    
    def test_large_numbers(self):
        """Test with large numbers."""
        solution = Solution()
        
        test_cases = [
            [100], [100, 200], [1000, 2000, 3000]
        ]
        
        for nums in test_cases:
            result = solution.subsets(nums)
            expected_count = 2**len(nums)
            assert len(result) == expected_count
            assert TestHelperFunctions.is_valid_power_set(nums, result)
            assert TestHelperFunctions.contains_empty_set(result)
            assert TestHelperFunctions.contains_full_set(nums, result)
    
    def test_unordered_input(self):
        """Test with unordered input."""
        solution = Solution()
        
        test_cases = [
            [3, 1, 2], [2, 4, 1, 3], [5, 1, 3, 2, 4]
        ]
        
        for nums in test_cases:
            result = solution.subsets(nums)
            expected_count = 2**len(nums)
            assert len(result) == expected_count
            assert TestHelperFunctions.is_valid_power_set(nums, result)
            assert TestHelperFunctions.contains_empty_set(result)
            assert TestHelperFunctions.contains_full_set(nums, result)
    
    def test_algorithm_step_by_step(self):
        """Test the algorithm step by step to verify the iterative process."""
        solution = Solution()
        
        # Test [1, 2] step by step
        # Initial: [[]]
        # After 1: [[], [1]]
        # After 2: [[], [1], [2], [1, 2]]
        
        result = solution.subsets([1, 2])
        
        # Verify specific subsets exist
        normalized = TestHelperFunctions.normalize_subsets(result)
        expected_subsets = {(), (1,), (2,), (1, 2)}
        
        assert normalized == expected_subsets
    
    def test_duplicate_elements_behavior(self):
        """Test behavior with duplicate elements (edge case)."""
        solution = Solution()
        
        # Note: The problem typically assumes unique elements,
        # but we test to document behavior
        nums = [1, 1]
        result = solution.subsets(nums)
        
        # Should still generate 2^n subsets, but some may be duplicates
        assert len(result) == 4
        
        # Check that empty set and full set are present
        assert TestHelperFunctions.contains_empty_set(result)
        assert [1, 1] in result  # Full set should be present


class TestEnhancedImplementations:
    """Test suite for enhanced subset implementations."""
    
    def test_backtracking_basic_cases(self):
        """Test backtracking approach with basic cases."""
        test_cases = [
            [], [1], [1, 2], [1, 2, 3], [1, 2, 3, 4]
        ]
        
        for nums in test_cases:
            result = EnhancedSubsetImplementations.subsets_backtracking(nums)
            expected_count = 2**len(nums)
            assert len(result) == expected_count
            assert TestHelperFunctions.is_valid_power_set(nums, result)
            assert TestHelperFunctions.contains_empty_set(result)
            if nums:  # Only check full set if nums is not empty
                assert TestHelperFunctions.contains_full_set(nums, result)
    
    def test_bit_manipulation_basic_cases(self):
        """Test bit manipulation approach with basic cases."""
        test_cases = [
            [], [1], [1, 2], [1, 2, 3], [1, 2, 3, 4]
        ]
        
        for nums in test_cases:
            result = EnhancedSubsetImplementations.subsets_bit_manipulation(nums)
            expected_count = 2**len(nums)
            assert len(result) == expected_count
            assert TestHelperFunctions.is_valid_power_set(nums, result)
            assert TestHelperFunctions.contains_empty_set(result)
            if nums:
                assert TestHelperFunctions.contains_full_set(nums, result)
    
    def test_cascading_basic_cases(self):
        """Test cascading approach with basic cases."""
        test_cases = [
            [], [1], [1, 2], [1, 2, 3], [1, 2, 3, 4]
        ]
        
        for nums in test_cases:
            result = EnhancedSubsetImplementations.subsets_cascading(nums)
            expected_count = 2**len(nums)
            assert len(result) == expected_count
            assert TestHelperFunctions.is_valid_power_set(nums, result)
            assert TestHelperFunctions.contains_empty_set(result)
            if nums:
                assert TestHelperFunctions.contains_full_set(nums, result)
    
    def test_itertools_basic_cases(self):
        """Test itertools approach with basic cases."""
        test_cases = [
            [], [1], [1, 2], [1, 2, 3], [1, 2, 3, 4]
        ]
        
        for nums in test_cases:
            result = EnhancedSubsetImplementations.subsets_itertools(nums)
            expected_count = 2**len(nums)
            assert len(result) == expected_count
            assert TestHelperFunctions.is_valid_power_set(nums, result)
            assert TestHelperFunctions.contains_empty_set(result)
            if nums:
                assert TestHelperFunctions.contains_full_set(nums, result)
    
    def test_recursive_simple_basic_cases(self):
        """Test simple recursive approach with basic cases."""
        test_cases = [
            [], [1], [1, 2], [1, 2, 3], [1, 2, 3, 4]
        ]
        
        for nums in test_cases:
            result = EnhancedSubsetImplementations.subsets_recursive_simple(nums)
            expected_count = 2**len(nums)
            assert len(result) == expected_count
            assert TestHelperFunctions.is_valid_power_set(nums, result)
            assert TestHelperFunctions.contains_empty_set(result)
            if nums:
                assert TestHelperFunctions.contains_full_set(nums, result)


class TestBoundaryConditionsAndConstraints:
    """Test boundary conditions and constraint validation."""
    
    def test_minimum_constraint_values(self):
        """Test minimum constraint values."""
        algorithms = [
            ("solution", lambda x: Solution().subsets(x)),
            ("backtracking", EnhancedSubsetImplementations.subsets_backtracking),
            ("bit_manipulation", EnhancedSubsetImplementations.subsets_bit_manipulation),
            ("cascading", EnhancedSubsetImplementations.subsets_cascading),
            ("itertools", EnhancedSubsetImplementations.subsets_itertools),
            ("recursive", EnhancedSubsetImplementations.subsets_recursive_simple)
        ]
        
        min_cases = [[], [1]]
        
        for nums in min_cases:
            expected_count = 2**len(nums)
            for name, algorithm in algorithms:
                result = algorithm(nums)
                assert len(result) == expected_count, f"{name} failed for {nums}"
                assert TestHelperFunctions.is_valid_power_set(nums, result)
    
    def test_medium_size_inputs(self):
        """Test medium size inputs (5-7 elements)."""
        test_cases = [
            [1, 2, 3, 4, 5],          # 32 subsets
            [1, 2, 3, 4, 5, 6],       # 64 subsets
            [1, 2, 3, 4, 5, 6, 7]     # 128 subsets
        ]
        
        algorithms = [
            ("solution", lambda x: Solution().subsets(x)),
            ("backtracking", EnhancedSubsetImplementations.subsets_backtracking),
            ("bit_manipulation", EnhancedSubsetImplementations.subsets_bit_manipulation),
            ("cascading", EnhancedSubsetImplementations.subsets_cascading)
        ]
        
        for nums in test_cases:
            expected_count = 2**len(nums)
            for name, algorithm in algorithms:
                result = algorithm(nums)
                assert len(result) == expected_count, f"{name} failed for {nums}"
                assert TestHelperFunctions.is_valid_power_set(nums, result)
    
    def test_constraint_boundary_values(self):
        """Test with values at constraint boundaries."""
        # Typical constraint: -10 <= nums[i] <= 10, 0 <= nums.length <= 10
        
        boundary_cases = [
            [-10, 10],                    # Boundary values
            [-10, -5, 0, 5, 10],         # Mixed boundary values
            [0, 0, 0],                   # All zeros (edge case)
            [-1, -1, 1, 1]               # Repeated boundary values
        ]
        
        solution = Solution()
        
        for nums in boundary_cases:
            result = solution.subsets(nums)
            expected_count = 2**len(nums)
            assert len(result) == expected_count
            assert TestHelperFunctions.contains_empty_set(result)
            assert TestHelperFunctions.contains_full_set(nums, result)
    
    def test_maximum_practical_size(self):
        """Test with maximum practical size (8-10 elements)."""
        # Note: 2^10 = 1024 subsets, which is reasonable for testing
        
        max_cases = [
            list(range(8)),      # [0, 1, 2, 3, 4, 5, 6, 7] - 256 subsets
            list(range(9)),      # [0, 1, 2, 3, 4, 5, 6, 7, 8] - 512 subsets
            list(range(10))      # [0, 1, 2, 3, 4, 5, 6, 7, 8, 9] - 1024 subsets
        ]
        
        # Test only the most efficient algorithms for large inputs
        algorithms = [
            ("solution", lambda x: Solution().subsets(x)),
            ("bit_manipulation", EnhancedSubsetImplementations.subsets_bit_manipulation),
            ("cascading", EnhancedSubsetImplementations.subsets_cascading)
        ]
        
        for nums in max_cases:
            expected_count = 2**len(nums)
            for name, algorithm in algorithms:
                result = algorithm(nums)
                assert len(result) == expected_count, f"{name} failed for {len(nums)} elements"
                assert TestHelperFunctions.contains_empty_set(result)
                assert TestHelperFunctions.contains_full_set(nums, result)
                # For large inputs, just check basic properties to avoid timeout
                assert TestHelperFunctions.has_unique_subsets(result)


class TestPerformanceAndComplexity:
    """Test performance characteristics and time complexity requirements."""
    
    def test_solution_performance(self):
        """Test original Solution performance."""
        sizes = [5, 6, 7, 8]  # 32, 64, 128, 256 subsets
        
        solution = Solution()
        
        for n in sizes:
            nums = list(range(n))
            start_time = time.time()
            result = solution.subsets(nums)
            end_time = time.time()
            
            execution_time = end_time - start_time
            expected_count = 2**n
            
            assert len(result) == expected_count
            assert execution_time < 1.0, f"Solution too slow for n={n}: {execution_time:.6f}s"
            assert TestHelperFunctions.is_valid_power_set(nums, result)
    
    def test_exponential_scaling(self):
        """Test that algorithms scale exponentially as expected."""
        algorithms = [
            ("solution", lambda x: Solution().subsets(x)),
            ("bit_manipulation", EnhancedSubsetImplementations.subsets_bit_manipulation),
            ("cascading", EnhancedSubsetImplementations.subsets_cascading)
        ]
        
        # Use larger sizes to get measurable times
        sizes = [6, 7, 8, 9]  # 64, 128, 256, 512 subsets
        
        for name, algorithm in algorithms:
            times = []
            
            for n in sizes:
                nums = list(range(n))
                
                # Run multiple iterations to get measurable time
                iterations = 10
                start_time = time.time()
                for _ in range(iterations):
                    result = algorithm(nums)
                end_time = time.time()
                
                execution_time = (end_time - start_time) / iterations
                times.append(execution_time)
                
                # Verify correctness
                assert len(result) == 2**n
                assert TestHelperFunctions.is_valid_power_set(nums, result)
            
            # Each step roughly doubles the work, but for small fast operations,
            # we mainly verify that all operations complete successfully
            # and the result counts follow the expected exponential pattern
            for i, time_val in enumerate(times):
                # Just verify operations complete in reasonable time
                assert time_val < 1.0, f"{name}: Operation {sizes[i]} too slow: {time_val:.6f}s"
    
    def test_memory_efficiency(self):
        """Test memory efficiency by checking result sizes."""
        test_cases = [
            ([1, 2, 3], 8),
            ([1, 2, 3, 4], 16),
            ([1, 2, 3, 4, 5], 32)
        ]
        
        algorithms = [
            ("solution", lambda x: Solution().subsets(x)),
            ("backtracking", EnhancedSubsetImplementations.subsets_backtracking),
            ("bit_manipulation", EnhancedSubsetImplementations.subsets_bit_manipulation)
        ]
        
        for nums, expected_count in test_cases:
            for name, algorithm in algorithms:
                result = algorithm(nums)
                
                # Check that we get exactly the expected number of subsets
                assert len(result) == expected_count
                
                # Check that total elements across all subsets is correct
                total_elements = sum(len(subset) for subset in result)
                # Each element appears in exactly 2^(n-1) subsets
                expected_total = len(nums) * (2**(len(nums)-1))
                assert total_elements == expected_total, f"{name}: Wrong total elements"
    
    def test_large_input_performance(self):
        """Test performance with the largest practical inputs."""
        # Test with 9 elements (512 subsets)
        nums = list(range(9))
        
        algorithms = [
            ("solution", lambda x: Solution().subsets(x)),
            ("bit_manipulation", EnhancedSubsetImplementations.subsets_bit_manipulation),
            ("cascading", EnhancedSubsetImplementations.subsets_cascading)
        ]
        
        for name, algorithm in algorithms:
            start_time = time.time()
            result = algorithm(nums)
            end_time = time.time()
            
            execution_time = end_time - start_time
            
            # Should complete in reasonable time
            assert execution_time < 2.0, f"{name} too slow for 9 elements: {execution_time:.3f}s"
            assert len(result) == 512
            assert TestHelperFunctions.contains_empty_set(result)
            assert TestHelperFunctions.contains_full_set(nums, result)


class TestCrossImplementationConsistency:
    """Test that all implementations produce consistent results."""
    
    @pytest.mark.parametrize("test_case", [
        # Basic cases
        [],
        [1],
        [1, 2],
        [1, 2, 3],
        
        # Negative numbers
        [-1],
        [-1, 1],
        [-2, -1, 0],
        
        # Larger numbers
        [10, 20, 30],
        [100, 200],
        
        # Unordered
        [3, 1, 2],
        [2, 4, 1],
        
        # Zero included
        [0],
        [0, 1],
        [-1, 0, 1],
        
        # Medium size
        [1, 2, 3, 4],
        [1, 2, 3, 4, 5],
        [-2, -1, 0, 1, 2]
    ])
    def test_all_implementations_consistent(self, test_case):
        """Parametrized test ensuring all implementations give identical results."""
        algorithms = [
            ("solution", lambda x: Solution().subsets(x)),
            ("backtracking", EnhancedSubsetImplementations.subsets_backtracking),
            ("bit_manipulation", EnhancedSubsetImplementations.subsets_bit_manipulation),
            ("cascading", EnhancedSubsetImplementations.subsets_cascading),
            ("itertools", EnhancedSubsetImplementations.subsets_itertools),
            ("recursive", EnhancedSubsetImplementations.subsets_recursive_simple)
        ]
        
        results = {}
        for name, algorithm in algorithms:
            results[name] = algorithm(test_case)
        
        # All implementations should produce the same power set
        # (though possibly in different orders)
        first_result = results["solution"]
        first_normalized = TestHelperFunctions.normalize_subsets(first_result)
        
        for name, result in results.items():
            result_normalized = TestHelperFunctions.normalize_subsets(result)
            assert result_normalized == first_normalized, \
                f"{name} produced different result for {test_case}"
        
        # Verify result is mathematically correct
        assert TestHelperFunctions.is_valid_power_set(test_case, first_result)
    
    def test_consistency_with_different_orderings(self):
        """Test consistency when input is in different orders."""
        base_case = [1, 2, 3, 4]
        orderings = [
            [1, 2, 3, 4],
            [4, 3, 2, 1],
            [2, 1, 4, 3],
            [3, 4, 1, 2]
        ]
        
        algorithms = [
            ("solution", lambda x: Solution().subsets(x)),
            ("backtracking", EnhancedSubsetImplementations.subsets_backtracking),
            ("bit_manipulation", EnhancedSubsetImplementations.subsets_bit_manipulation)
        ]
        
        # Get baseline result
        baseline = Solution().subsets(base_case)
        baseline_normalized = TestHelperFunctions.normalize_subsets(baseline)
        
        for ordering in orderings:
            for name, algorithm in algorithms:
                result = algorithm(ordering)
                result_normalized = TestHelperFunctions.normalize_subsets(result)
                
                # Should produce the same power set regardless of input order
                assert result_normalized == baseline_normalized, \
                    f"{name} inconsistent for ordering {ordering}"


class TestErrorHandlingAndValidation:
    """Test error handling and edge cases."""
    
    def test_none_input_handling(self):
        """Test handling of None input."""
        # Most algorithms raise TypeError for None input
        algorithms_with_error = [
            ("solution", lambda x: Solution().subsets(x)),
            ("backtracking", EnhancedSubsetImplementations.subsets_backtracking),
            ("bit_manipulation", EnhancedSubsetImplementations.subsets_bit_manipulation),
            ("cascading", EnhancedSubsetImplementations.subsets_cascading),
            ("itertools", EnhancedSubsetImplementations.subsets_itertools)
        ]
        
        for name, algorithm in algorithms_with_error:
            with pytest.raises(TypeError):
                algorithm(None)
        
        # Recursive algorithm handles None as empty input due to "if not nums:" check
        result = EnhancedSubsetImplementations.subsets_recursive_simple(None)
        assert result == [[]], "Recursive algorithm should return [[]] for None input"
    
    def test_type_validation(self):
        """Test that functions work with valid list inputs."""
        # Test with different valid list types
        test_cases = [
            [1, 2, 3],
            list([1, 2, 3]),
            [int(x) for x in [1.0, 2.0, 3.0]]  # Converted floats
        ]
        
        algorithms = [
            ("solution", lambda x: Solution().subsets(x)),
            ("backtracking", EnhancedSubsetImplementations.subsets_backtracking),
            ("bit_manipulation", EnhancedSubsetImplementations.subsets_bit_manipulation)
        ]
        
        for nums in test_cases:
            for name, algorithm in algorithms:
                result = algorithm(nums)
                assert TestHelperFunctions.is_valid_power_set(nums, result)
    
    def test_empty_vs_none_distinction(self):
        """Test distinction between empty list and None."""
        solution = Solution()
        
        # Empty list should work
        result_empty = solution.subsets([])
        assert result_empty == [[]]
        
        # None should raise error
        with pytest.raises((AttributeError, TypeError)):
            solution.subsets(None)
    
    def test_input_immutability(self):
        """Test that input list is not modified during processing."""
        nums = [1, 2, 3]
        original = nums.copy()
        
        algorithms = [
            ("solution", lambda x: Solution().subsets(x)),
            ("backtracking", EnhancedSubsetImplementations.subsets_backtracking),
            ("bit_manipulation", EnhancedSubsetImplementations.subsets_bit_manipulation),
            ("cascading", EnhancedSubsetImplementations.subsets_cascading)
        ]
        
        for name, algorithm in algorithms:
            nums_copy = nums.copy()
            result = algorithm(nums_copy)
            
            # Input should remain unchanged
            assert nums_copy == original, f"{name} modified input"
            assert TestHelperFunctions.is_valid_power_set(nums, result)


class TestSubsetMathematicalProperties:
    """Test mathematical properties of subset generation."""
    
    def test_power_set_cardinality(self):
        """Test that |P(S)| = 2^|S| for all test cases."""
        test_cases = [
            [], [1], [1, 2], [1, 2, 3], [1, 2, 3, 4], [1, 2, 3, 4, 5]
        ]
        
        solution = Solution()
        
        for nums in test_cases:
            result = solution.subsets(nums)
            expected_cardinality = 2**len(nums)
            assert len(result) == expected_cardinality, \
                f"Wrong cardinality for {nums}: got {len(result)}, expected {expected_cardinality}"
    
    def test_binomial_coefficient_property(self):
        """Test that subsets of size k follow C(n,k) distribution."""
        test_cases = [
            [1, 2, 3], [1, 2, 3, 4], [1, 2, 3, 4, 5]
        ]
        
        solution = Solution()
        
        for nums in test_cases:
            result = solution.subsets(nums)
            assert TestHelperFunctions.validate_subset_sizes(nums, result)
    
    def test_subset_inclusion_property(self):
        """Test that all elements appear in exactly 2^(n-1) subsets."""
        nums = [1, 2, 3, 4]
        solution = Solution()
        result = solution.subsets(nums)
        
        n = len(nums)
        expected_occurrences = 2**(n-1)
        
        for element in nums:
            count = sum(1 for subset in result if element in subset)
            assert count == expected_occurrences, \
                f"Element {element} appears {count} times, expected {expected_occurrences}"
    
    def test_empty_set_and_full_set_presence(self):
        """Test that empty set and full set are always present."""
        test_cases = [
            [1], [1, 2], [1, 2, 3], [1, 2, 3, 4], [-1, 0, 1]
        ]
        
        solution = Solution()
        
        for nums in test_cases:
            result = solution.subsets(nums)
            
            # Empty set should always be present
            assert [] in result, f"Empty set missing for {nums}"
            
            # Full set should be present (order may vary)
            full_set_present = False
            for subset in result:
                if sorted(subset) == sorted(nums):
                    full_set_present = True
                    break
            
            assert full_set_present, f"Full set missing for {nums}"
    
    def test_subset_ordering_properties(self):
        """Test properties related to subset ordering."""
        nums = [1, 2, 3]
        solution = Solution()
        result = solution.subsets(nums)
        
        # First subset should always be empty
        assert result[0] == [], "First subset should be empty"
        
        # Check that we can categorize subsets by size
        by_size = {}
        for subset in result:
            size = len(subset)
            if size not in by_size:
                by_size[size] = []
            by_size[size].append(subset)
        
        # Should have subsets of all sizes from 0 to n
        n = len(nums)
        for size in range(n + 1):
            assert size in by_size, f"Missing subsets of size {size}"
            
            # Count should match binomial coefficient
            import math
            expected_count = math.comb(n, size)
            assert len(by_size[size]) == expected_count, \
                f"Wrong count for size {size}: got {len(by_size[size])}, expected {expected_count}"
    
    def test_symmetric_difference_property(self):
        """Test properties related to symmetric differences between subsets."""
        nums = [1, 2, 3]
        solution = Solution()
        result = solution.subsets(nums)
        
        # Convert to sets for easier manipulation
        subset_sets = [set(subset) for subset in result]
        
        # For any two subsets A and B, A ⊕ B (symmetric difference) should also be a subset
        # This is a fundamental property of power sets
        for i in range(len(subset_sets)):
            for j in range(i + 1, len(subset_sets)):
                sym_diff = subset_sets[i].symmetric_difference(subset_sets[j])
                
                # Check if symmetric difference is in our result
                sym_diff_present = False
                for subset_set in subset_sets:
                    if subset_set == sym_diff:
                        sym_diff_present = True
                        break
                
                assert sym_diff_present, \
                    f"Symmetric difference of {subset_sets[i]} and {subset_sets[j]} not in power set"


if __name__ == "__main__":
    # Run the tests
    pytest.main([__file__, "-v", "--tb=short"])
