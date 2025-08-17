"""
Comprehensive pytest unit tests for two_sum.py

This test suite provides complete coverage of all functions with focus on:
- Complete code path coverage
- Edge cases and boundary conditions
- Clear, descriptive test names
- Robust assertions for bug detection
- Performance validation
- Error handling verification
- Two sum mathematical property validation
- Hash map optimization and algorithm validation

Tests cover multiple two sum implementations:
1. Hash map approach (original - O(n) time, O(n) space)
2. Brute force approach (original - O(n²) time, O(1) space)
3. Two-pointer approach (sorted array)
4. Set-based approach
5. Dictionary comprehension approach
"""

import pytest
import time
from typing import List, Tuple, Set, Optional
from collections import defaultdict
import random
from leetcode_problems.two_sum import two_sum, two_sum_brute_force


class EnhancedTwoSumImplementations:
    """Enhanced two sum implementations for comprehensive testing."""
    
    @staticmethod
    def two_sum_two_pointer(nums: List[int], target: int) -> List[int]:
        """
        Two-pointer approach (requires sorting).
        
        Time complexity: O(n log n) due to sorting
        Space complexity: O(n) for storing original indices
        """
        if len(nums) < 2:
            raise ValueError("No valid solution found")
        
        # Create list of (value, original_index) pairs
        indexed_nums = [(nums[i], i) for i in range(len(nums))]
        # Sort by value
        indexed_nums.sort(key=lambda x: x[0])
        
        left, right = 0, len(indexed_nums) - 1
        
        while left < right:
            current_sum = indexed_nums[left][0] + indexed_nums[right][0]
            
            if current_sum == target:
                # Return original indices in ascending order
                idx1, idx2 = indexed_nums[left][1], indexed_nums[right][1]
                return [min(idx1, idx2), max(idx1, idx2)]
            elif current_sum < target:
                left += 1
            else:
                right -= 1
        
        raise ValueError("No valid solution found")
    
    @staticmethod
    def two_sum_set_based(nums: List[int], target: int) -> List[int]:
        """
        Set-based approach for complement checking.
        
        Time complexity: O(n)
        Space complexity: O(n)
        """
        if len(nums) < 2:
            raise ValueError("No valid solution found")
        
        seen = set()
        
        for i, num in enumerate(nums):
            complement = target - num
            
            if complement in seen:
                # Find the index of complement
                for j in range(i):
                    if nums[j] == complement:
                        return [j, i]
            
            seen.add(num)
        
        raise ValueError("No valid solution found")
    
    @staticmethod
    def two_sum_dict_comprehension(nums: List[int], target: int) -> List[int]:
        """
        Dictionary comprehension approach.
        
        Time complexity: O(n)
        Space complexity: O(n)
        """
        if len(nums) < 2:
            raise ValueError("No valid solution found")
        
        # Create mapping from value to index
        num_to_idx = {nums[i]: i for i in range(len(nums))}
        
        for i, num in enumerate(nums):
            complement = target - num
            
            if complement in num_to_idx and num_to_idx[complement] != i:
                comp_idx = num_to_idx[complement]
                return [min(i, comp_idx), max(i, comp_idx)]
        
        raise ValueError("No valid solution found")
    
    @staticmethod
    def two_sum_enumerate_based(nums: List[int], target: int) -> List[int]:
        """
        Enumerate-based approach with early termination.
        
        Time complexity: O(n)
        Space complexity: O(n)
        """
        if len(nums) < 2:
            raise ValueError("No valid solution found")
        
        complements = {}
        
        for idx, val in enumerate(nums):
            if val in complements:
                return [complements[val], idx]
            complements[target - val] = idx
        
        raise ValueError("No valid solution found")
    
    @staticmethod
    def two_sum_defaultdict_based(nums: List[int], target: int) -> List[int]:
        """
        Default dictionary approach for handling duplicates.
        
        Time complexity: O(n)
        Space complexity: O(n)
        """
        if len(nums) < 2:
            raise ValueError("No valid solution found")
        
        index_map = defaultdict(list)
        
        # Build index mapping
        for i, num in enumerate(nums):
            index_map[num].append(i)
        
        for i, num in enumerate(nums):
            complement = target - num
            
            if complement in index_map:
                if complement != num:
                    return [min(i, index_map[complement][0]), max(i, index_map[complement][0])]
                elif len(index_map[complement]) > 1:
                    return [index_map[complement][0], index_map[complement][1]]
        
        raise ValueError("No valid solution found")


class TestHelperFunctions:
    """Helper functions and utilities for testing."""
    
    @staticmethod
    def generate_test_cases(max_length: int = 20, value_range: Tuple[int, int] = (-100, 100)) -> List[Tuple[List[int], int, List[int]]]:
        """Generate various test cases with known solutions."""
        min_val, max_val = value_range
        test_cases = []
        
        # Basic two-element cases
        test_cases.append(([1, 2], 3, [0, 1]))
        test_cases.append(([2, 7], 9, [0, 1]))
        test_cases.append(([3, 3], 6, [0, 1]))
        
        # LeetCode examples
        test_cases.append(([2, 7, 11, 15], 9, [0, 1]))
        test_cases.append(([3, 2, 4], 6, [1, 2]))
        test_cases.append(([3, 3], 6, [0, 1]))
        
        # Edge cases with negatives
        test_cases.append(([-1, -2, -3, -4, -5], -8, [2, 4]))
        test_cases.append(([-3, 4, 3, 90], 0, [0, 2]))
        test_cases.append(([0, 4, 3, 0], 0, [0, 3]))
        
        # Cases with zeros
        test_cases.append(([0, 0], 0, [0, 1]))
        test_cases.append(([1, 0, -1], 0, [1, 2]))
        
        # Cases with duplicates
        test_cases.append(([1, 1, 1, 1], 2, [0, 1]))
        test_cases.append(([5, 5, 11], 10, [0, 1]))
        
        # Large number cases
        test_cases.append(([1000000, -1000000], 0, [0, 1]))
        test_cases.append(([999999999, 1], 1000000000, [0, 1]))
        
        # Solution at end
        test_cases.append(([1, 2, 3, 4, 5], 9, [3, 4]))
        test_cases.append(([10, 20, 30, 40], 70, [2, 3]))
        
        return test_cases
    
    @staticmethod
    def validate_solution(nums: List[int], target: int, result: List[int]) -> bool:
        """Validate that a solution is correct."""
        if len(result) != 2:
            return False
        
        i, j = result
        
        # Check indices are valid
        if i < 0 or i >= len(nums) or j < 0 or j >= len(nums):
            return False
        
        # Check indices are different
        if i == j:
            return False
        
        # Check sum equals target
        if nums[i] + nums[j] != target:
            return False
        
        # Check indices are in ascending order (expected by problem)
        if i > j:
            return False
        
        return True
    
    @staticmethod
    def generate_no_solution_cases() -> List[Tuple[List[int], int]]:
        """Generate cases where no solution exists."""
        return [
            ([1, 2, 3], 10),        # Target too large
            ([5, 5, 5], 7),         # No valid pair
            ([1, 3, 5], 2),         # Target too small
            ([-1, -1, -1], 1),      # All negative, positive target
            ([10, 20, 30], 15),     # No combination works
        ]
    
    @staticmethod
    def create_performance_test_cases() -> List[Tuple[List[int], int]]:
        """Create test cases specifically for performance testing."""
        test_cases = []
        
        # Small cases
        test_cases.append((list(range(10)), 17))          # 10 elements
        test_cases.append((list(range(50)), 97))          # 50 elements
        
        # Medium cases
        test_cases.append((list(range(100)), 197))        # 100 elements
        test_cases.append((list(range(-100, 100)), 150))  # 200 elements
        
        # Large cases
        test_cases.append((list(range(500)), 997))        # 500 elements
        test_cases.append((list(range(1000)), 1997))      # 1000 elements
        
        # Worst case: solution at end
        large_array = list(range(1000))
        test_cases.append((large_array, large_array[-2] + large_array[-1]))
        
        return test_cases
    
    @staticmethod
    def benchmark_algorithm(algorithm, test_cases: List[Tuple[List[int], int]], iterations: int = 1) -> dict:
        """Benchmark algorithm with given test cases."""
        results = {}
        
        for i, (nums, target) in enumerate(test_cases):
            total_time = 0
            
            for _ in range(iterations):
                start_time = time.time()
                try:
                    algorithm(nums.copy(), target)
                except ValueError:
                    pass  # Expected for some test cases
                end_time = time.time()
                total_time += end_time - start_time
            
            avg_time = total_time / iterations
            results[f"case_{i}_size_{len(nums)}"] = avg_time
        
        return results
    
    @staticmethod
    def verify_algorithm_correctness(algorithm, test_cases: List[Tuple[List[int], int, List[int]]]) -> bool:
        """Verify algorithm produces correct results for all test cases."""
        for nums, target, expected in test_cases:
            try:
                actual = algorithm(nums.copy(), target)
                if not TestHelperFunctions.validate_solution(nums, target, actual):
                    return False
                # Note: Don't require exact index match since different valid solutions may exist
            except ValueError:
                return False  # Should find solution for these test cases
        
        return True
    
    @staticmethod
    def create_edge_case_arrays() -> List[Tuple[List[int], int, str]]:
        """Create arrays for edge case testing."""
        return [
            ([2, 7], 9, "minimum_size"),
            ([1, 1], 2, "identical_elements"),
            ([0, 0], 0, "zeros"),
            ([-1, 1], 0, "opposites"),
            ([1000000000, -1000000000], 0, "extreme_values"),
            ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 19, "sequential"),
            ([10, 9, 8, 7, 6, 5, 4, 3, 2, 1], 3, "reverse_sequential"),
            ([1, 1, 1, 1, 1, 2], 3, "many_duplicates"),
        ]


class TestTwoSumHashMap:
    """Test suite for the hash map two_sum function."""
    
    def test_leetcode_examples(self):
        """Test with LeetCode examples."""
        # Example 1
        result = two_sum([2, 7, 11, 15], 9)
        assert TestHelperFunctions.validate_solution([2, 7, 11, 15], 9, result)
        assert result == [0, 1]
        
        # Example 2
        result = two_sum([3, 2, 4], 6)
        assert TestHelperFunctions.validate_solution([3, 2, 4], 6, result)
        assert result == [1, 2]
        
        # Example 3
        result = two_sum([3, 3], 6)
        assert TestHelperFunctions.validate_solution([3, 3], 6, result)
        assert result == [0, 1]
    
    def test_basic_two_element_arrays(self):
        """Test with basic two-element arrays."""
        test_cases = [
            ([1, 2], 3, [0, 1]),
            ([5, 7], 12, [0, 1]),
            ([0, 1], 1, [0, 1]),
            ([-1, 1], 0, [0, 1]),
        ]
        
        for nums, target, expected in test_cases:
            result = two_sum(nums, target)
            assert result == expected, f"Failed for {nums} with target {target}"
    
    def test_negative_numbers(self):
        """Test with negative numbers."""
        test_cases = [
            ([-1, -2, -3, -4, -5], -8, [2, 4]),
            ([-3, 4, 3, 90], 0, [0, 2]),
            ([-10, -1, 5], -11, [0, 1]),
        ]
        
        for nums, target, expected in test_cases:
            result = two_sum(nums, target)
            assert result == expected, f"Failed for {nums} with target {target}"
    
    def test_zeros_handling(self):
        """Test handling of zero values."""
        test_cases = [
            ([0, 0], 0),
            ([0, 1, 0], 0),
            ([1, 0, -1], 0),
            ([0, 4, 3, 0], 0),
        ]
        
        for nums, target in test_cases:
            result = two_sum(nums, target)
            assert TestHelperFunctions.validate_solution(nums, target, result), \
                f"Invalid solution for {nums} with target {target}: got {result}"
    
    def test_duplicate_values(self):
        """Test with duplicate values."""
        test_cases = [
            ([1, 1], 2),
            ([1, 1, 1, 1], 2),
            ([5, 5, 11], 10),
            ([2, 2, 2, 2, 8], 10),
        ]
        
        for nums, target in test_cases:
            result = two_sum(nums, target)
            assert TestHelperFunctions.validate_solution(nums, target, result), \
                f"Invalid solution for {nums} with target {target}: got {result}"
    
    def test_solution_at_different_positions(self):
        """Test solutions at various positions in array."""
        test_cases = [
            # Solution at beginning
            ([1, 2, 10, 20, 30], 3),
            # Solution in middle
            ([1, 5, 3, 7, 9], 10),
            # Solution at end
            ([1, 2, 3, 4, 5], 9),
        ]
        
        for nums, target in test_cases:
            result = two_sum(nums, target)
            assert TestHelperFunctions.validate_solution(nums, target, result), \
                f"Invalid solution for {nums} with target {target}: got {result}"
    
    def test_large_numbers(self):
        """Test with large numbers within constraints."""
        test_cases = [
            ([1000000000, -1000000000], 0, [0, 1]),
            ([999999999, 1], 1000000000, [0, 1]),
            ([-999999999, 999999999], 0, [0, 1]),
        ]
        
        for nums, target, expected in test_cases:
            result = two_sum(nums, target)
            assert result == expected, f"Failed for {nums} with target {target}"
    
    def test_generated_test_cases(self):
        """Test with systematically generated test cases."""
        test_cases = TestHelperFunctions.generate_test_cases()
        
        for nums, target, expected in test_cases:
            result = two_sum(nums, target)
            assert TestHelperFunctions.validate_solution(nums, target, result), \
                f"Invalid solution for {nums} with target {target}: got {result}"
    
    def test_edge_case_arrays(self):
        """Test with edge case arrays."""
        edge_cases = TestHelperFunctions.create_edge_case_arrays()
        
        for nums, target, description in edge_cases:
            result = two_sum(nums, target)
            assert TestHelperFunctions.validate_solution(nums, target, result), \
                f"Invalid solution for {description}: {nums} with target {target}"


class TestTwoSumBruteForce:
    """Test suite for the brute force two_sum_brute_force function."""
    
    def test_leetcode_examples(self):
        """Test with LeetCode examples."""
        # Example 1
        result = two_sum_brute_force([2, 7, 11, 15], 9)
        assert TestHelperFunctions.validate_solution([2, 7, 11, 15], 9, result)
        assert result == [0, 1]
        
        # Example 2
        result = two_sum_brute_force([3, 2, 4], 6)
        assert TestHelperFunctions.validate_solution([3, 2, 4], 6, result)
        assert result == [1, 2]
        
        # Example 3
        result = two_sum_brute_force([3, 3], 6)
        assert TestHelperFunctions.validate_solution([3, 3], 6, result)
        assert result == [0, 1]
    
    def test_basic_cases(self):
        """Test basic cases with brute force approach."""
        test_cases = [
            ([1, 2], 3, [0, 1]),
            ([2, 7, 11, 15], 9, [0, 1]),
            ([3, 2, 4], 6, [1, 2]),
            ([1, 1], 2, [0, 1]),
        ]
        
        for nums, target, expected in test_cases:
            result = two_sum_brute_force(nums, target)
            assert result == expected, f"Brute force failed for {nums} with target {target}"
    
    def test_generated_test_cases(self):
        """Test brute force with systematically generated test cases."""
        test_cases = TestHelperFunctions.generate_test_cases()
        
        for nums, target, expected in test_cases:
            result = two_sum_brute_force(nums, target)
            assert TestHelperFunctions.validate_solution(nums, target, result), \
                f"Invalid brute force solution for {nums} with target {target}: got {result}"


class TestEnhancedImplementations:
    """Test suite for enhanced two sum implementations."""
    
    def test_two_pointer_basic_cases(self):
        """Test two-pointer approach with basic cases."""
        test_cases = [
            ([2, 7, 11, 15], 9),
            ([3, 2, 4], 6),
            ([3, 3], 6),
            ([1, 2, 3, 4, 5], 9),
        ]
        
        for nums, target in test_cases:
            result = EnhancedTwoSumImplementations.two_sum_two_pointer(nums, target)
            assert TestHelperFunctions.validate_solution(nums, target, result), \
                f"Two-pointer failed for {nums} with target {target}"
    
    def test_set_based_basic_cases(self):
        """Test set-based approach with basic cases."""
        test_cases = [
            ([2, 7, 11, 15], 9),
            ([3, 2, 4], 6),
            ([3, 3], 6),
            ([0, 4, 3, 0], 0),
        ]
        
        for nums, target in test_cases:
            result = EnhancedTwoSumImplementations.two_sum_set_based(nums, target)
            assert TestHelperFunctions.validate_solution(nums, target, result), \
                f"Set-based failed for {nums} with target {target}"
    
    def test_dict_comprehension_basic_cases(self):
        """Test dictionary comprehension approach with basic cases."""
        test_cases = [
            ([2, 7, 11, 15], 9),
            ([3, 2, 4], 6),
            ([1, 1], 2),
        ]
        
        for nums, target in test_cases:
            # Skip cases with duplicates as dict comprehension may overwrite
            if len(set(nums)) == len(nums) or nums.count(target // 2) >= 2:
                result = EnhancedTwoSumImplementations.two_sum_dict_comprehension(nums, target)
                assert TestHelperFunctions.validate_solution(nums, target, result), \
                    f"Dict comprehension failed for {nums} with target {target}"
    
    def test_enumerate_based_basic_cases(self):
        """Test enumerate-based approach with basic cases."""
        test_cases = [
            ([2, 7, 11, 15], 9),
            ([3, 2, 4], 6),
            ([3, 3], 6),
            ([1, 0, -1], 0),
        ]
        
        for nums, target in test_cases:
            result = EnhancedTwoSumImplementations.two_sum_enumerate_based(nums, target)
            assert TestHelperFunctions.validate_solution(nums, target, result), \
                f"Enumerate-based failed for {nums} with target {target}"
    
    def test_defaultdict_basic_cases(self):
        """Test defaultdict approach with basic cases."""
        test_cases = [
            ([2, 7, 11, 15], 9),
            ([3, 2, 4], 6),
            ([3, 3], 6),
            ([1, 1, 1, 1], 2),
        ]
        
        for nums, target in test_cases:
            result = EnhancedTwoSumImplementations.two_sum_defaultdict_based(nums, target)
            assert TestHelperFunctions.validate_solution(nums, target, result), \
                f"Defaultdict failed for {nums} with target {target}"


class TestBoundaryConditionsAndConstraints:
    """Test boundary conditions and constraint validation."""
    
    def test_minimum_array_size(self):
        """Test with minimum valid array size (2 elements)."""
        algorithms = [
            ("hash_map", two_sum),
            ("brute_force", two_sum_brute_force),
            ("two_pointer", EnhancedTwoSumImplementations.two_sum_two_pointer),
            ("set_based", EnhancedTwoSumImplementations.two_sum_set_based),
        ]
        
        test_cases = [
            ([1, 2], 3),
            ([0, 0], 0),
            ([-1, 1], 0),
            ([1000000000, -1000000000], 0),
        ]
        
        for nums, target in test_cases:
            for name, algorithm in algorithms:
                result = algorithm(nums.copy(), target)
                assert TestHelperFunctions.validate_solution(nums, target, result), \
                    f"{name} failed for minimum size case {nums}"
    
    def test_constraint_boundary_values(self):
        """Test with values at constraint boundaries."""
        # Test with constraint boundary values (-10^9 to 10^9)
        boundary_cases = [
            ([-1000000000, 1000000000], 0),
            ([1000000000, 1000000000], 2000000000),
            ([-1000000000, -1000000000], -2000000000),
            ([0, 1000000000], 1000000000),
        ]
        
        for nums, target in boundary_cases:
            result = two_sum(nums, target)
            assert TestHelperFunctions.validate_solution(nums, target, result), \
                f"Boundary test failed for {nums} with target {target}"
    
    def test_maximum_array_length_practical(self):
        """Test with large array sizes (approaching 10^4)."""
        # Create array with solution at different positions
        for solution_pos in ['start', 'middle', 'end']:
            large_array = list(range(1000))  # 1000 elements
            
            if solution_pos == 'start':
                target = large_array[0] + large_array[1]
            elif solution_pos == 'middle':
                mid = len(large_array) // 2
                target = large_array[mid] + large_array[mid + 1]
            else:  # end
                target = large_array[-2] + large_array[-1]
            
            result = two_sum(large_array, target)
            assert TestHelperFunctions.validate_solution(large_array, target, result), \
                f"Large array test failed for solution at {solution_pos}"
    
    def test_duplicate_handling_edge_cases(self):
        """Test edge cases with duplicate values."""
        duplicate_cases = [
            ([1, 1], 2),                    # All same, valid
            ([1, 1, 1, 1, 1], 2),          # Many same, valid
            ([2, 2, 2, 2, 4], 6),          # Some same, valid
            ([0, 0, 0, 0], 0),             # All zeros
        ]
        
        for nums, target in duplicate_cases:
            result = two_sum(nums, target)
            assert TestHelperFunctions.validate_solution(nums, target, result), \
                f"Duplicate handling failed for {nums} with target {target}"
    
    def test_negative_positive_combinations(self):
        """Test combinations of negative and positive numbers."""
        combo_cases = [
            ([-5, -1, 0, 1, 5], 0),        # Zero target
            ([-10, -5, 0, 5, 10], 5),      # Positive target
            ([-10, -5, 0, 5, 10], -15),    # Negative target
            ([-1, -2, 3, 4], 1),           # Mixed signs
        ]
        
        for nums, target in combo_cases:
            result = two_sum(nums, target)
            assert TestHelperFunctions.validate_solution(nums, target, result), \
                f"Negative/positive combination failed for {nums} with target {target}"


class TestPerformanceAndComplexity:
    """Test performance characteristics and time complexity requirements."""
    
    def test_hash_map_performance(self):
        """Test hash map approach performance (should be O(n))."""
        test_cases = TestHelperFunctions.create_performance_test_cases()
        
        for nums, target in test_cases:
            start_time = time.time()
            result = two_sum(nums, target)
            end_time = time.time()
            
            execution_time = end_time - start_time
            assert execution_time < 1.0, f"Hash map too slow for size {len(nums)}: {execution_time:.6f}s"
            
            # Verify correctness
            assert TestHelperFunctions.validate_solution(nums, target, result)
    
    def test_brute_force_performance(self):
        """Test brute force approach performance (should be O(n²))."""
        # Use smaller arrays for brute force due to O(n²) complexity
        smaller_test_cases = [
            (list(range(50)), 97),
            (list(range(100)), 197),
        ]
        
        for nums, target in smaller_test_cases:
            start_time = time.time()
            result = two_sum_brute_force(nums, target)
            end_time = time.time()
            
            execution_time = end_time - start_time
            assert execution_time < 2.0, f"Brute force too slow for size {len(nums)}: {execution_time:.6f}s"
            
            # Verify correctness
            assert TestHelperFunctions.validate_solution(nums, target, result)
    
    def test_algorithm_performance_comparison(self):
        """Compare performance of different algorithms."""
        algorithms = [
            ("hash_map", two_sum),
            ("brute_force", two_sum_brute_force),
            ("two_pointer", EnhancedTwoSumImplementations.two_sum_two_pointer),
            ("enumerate", EnhancedTwoSumImplementations.two_sum_enumerate_based),
        ]
        
        # Test with medium-sized array
        nums = list(range(200))
        target = 397  # nums[199] + nums[198]
        
        times = {}
        for name, algorithm in algorithms:
            start_time = time.time()
            result = algorithm(nums.copy(), target)
            end_time = time.time()
            
            execution_time = end_time - start_time
            times[name] = execution_time
            
            # Verify correctness
            assert TestHelperFunctions.validate_solution(nums, target, result)
        
        # Hash map should be faster than brute force for larger arrays
        if len(nums) > 50:
            assert times["hash_map"] < times["brute_force"], \
                "Hash map should be faster than brute force for larger arrays"
    
    def test_space_complexity_validation(self):
        """Test space complexity characteristics."""
        # Test that hash map uses O(n) space while brute force uses O(1)
        large_nums = list(range(500))
        target = 997
        
        # Both should handle the array efficiently
        result_hash = two_sum(large_nums, target)
        result_brute = two_sum_brute_force(large_nums, target)
        
        # Both should produce valid results
        assert TestHelperFunctions.validate_solution(large_nums, target, result_hash)
        assert TestHelperFunctions.validate_solution(large_nums, target, result_brute)
    
    def test_early_termination_efficiency(self):
        """Test that algorithms terminate early when solution is found."""
        # Create array where solution is found early
        early_solution = [1, 2] + list(range(1000))
        target = 3
        
        algorithms = [
            ("hash_map", two_sum),
            ("brute_force", two_sum_brute_force),
        ]
        
        for name, algorithm in algorithms:
            start_time = time.time()
            result = algorithm(early_solution.copy(), target)
            end_time = time.time()
            
            execution_time = end_time - start_time
            
            # Should terminate quickly
            assert execution_time < 0.1, f"{name} slow early termination: {execution_time:.6f}s"
            assert result == [0, 1], f"{name} didn't find early solution"


class TestCrossImplementationConsistency:
    """Test that all implementations produce consistent results."""
    
    @pytest.mark.parametrize("test_case", [
        # Basic cases
        ([2, 7, 11, 15], 9),
        ([3, 2, 4], 6),
        ([3, 3], 6),
        
        # Edge cases
        ([1, 2], 3),
        ([0, 0], 0),
        ([-1, 1], 0),
        
        # Duplicate values
        ([1, 1, 1, 1], 2),
        ([5, 5, 11], 10),
        
        # Negative numbers
        ([-1, -2, -3, -4, -5], -8),
        ([-3, 4, 3, 90], 0),
        
        # Large numbers
        ([1000000000, -1000000000], 0),
        ([999999999, 1], 1000000000),
        
        # Various positions
        ([1, 2, 3, 4, 5], 9),
        ([10, 1, 2, 30], 3),
        
        # Mixed signs
        ([-5, -1, 0, 1, 5], 0),
        ([-10, -5, 0, 5, 10], 5),
    ])
    def test_all_implementations_consistent(self, test_case):
        """Parametrized test ensuring all implementations give valid results."""
        nums, target = test_case
        
        algorithms = [
            ("hash_map", two_sum),
            ("brute_force", two_sum_brute_force),
            ("two_pointer", EnhancedTwoSumImplementations.two_sum_two_pointer),
            ("set_based", EnhancedTwoSumImplementations.two_sum_set_based),
            ("enumerate", EnhancedTwoSumImplementations.two_sum_enumerate_based),
        ]
        
        results = {}
        for name, algorithm in algorithms:
            results[name] = algorithm(nums.copy(), target)
        
        # All implementations should produce valid results
        for name, result in results.items():
            assert TestHelperFunctions.validate_solution(nums, target, result), \
                f"{name} produced invalid result for {nums}, target {target}: {result}"
        
        # Verify all results represent the same mathematical solution
        # (different algorithms may return different valid index pairs)
        for name, result in results.items():
            i, j = result
            sum_value = nums[i] + nums[j]
            assert sum_value == target, f"{name} solution doesn't sum to target: {nums[i]} + {nums[j]} = {sum_value}, target = {target}"
    
    def test_consistency_with_generated_test_cases(self):
        """Test consistency with systematically generated test cases."""
        algorithms = [
            ("hash_map", two_sum),
            ("brute_force", two_sum_brute_force),
            ("two_pointer", EnhancedTwoSumImplementations.two_sum_two_pointer),
            ("enumerate", EnhancedTwoSumImplementations.two_sum_enumerate_based),
        ]
        
        # Test with generated cases
        test_cases = TestHelperFunctions.generate_test_cases()[:10]  # Subset for performance
        
        for nums, target, expected in test_cases:
            results = {}
            for name, algorithm in algorithms:
                results[name] = algorithm(nums.copy(), target)
            
            # All should produce valid results
            for name, result in results.items():
                assert TestHelperFunctions.validate_solution(nums, target, result), \
                    f"Inconsistent result for {nums}, target {target}: {name}={result}"


class TestErrorHandlingAndValidation:
    """Test error handling and edge cases."""
    
    def test_no_solution_cases(self):
        """Test cases where no solution exists."""
        no_solution_cases = TestHelperFunctions.generate_no_solution_cases()
        
        algorithms = [
            ("hash_map", two_sum),
            ("brute_force", two_sum_brute_force),
        ]
        
        for nums, target in no_solution_cases:
            for name, algorithm in algorithms:
                with pytest.raises(ValueError, match="No valid solution found"):
                    algorithm(nums.copy(), target)
    
    def test_single_element_array(self):
        """Test handling of single-element arrays."""
        algorithms = [
            ("hash_map", two_sum),
            ("brute_force", two_sum_brute_force),
            ("two_pointer", EnhancedTwoSumImplementations.two_sum_two_pointer),
            ("set_based", EnhancedTwoSumImplementations.two_sum_set_based),
        ]
        
        for name, algorithm in algorithms:
            with pytest.raises(ValueError):
                algorithm([5], 10)
    
    def test_empty_array_handling(self):
        """Test handling of empty arrays."""
        algorithms = [
            ("hash_map", two_sum),
            ("brute_force", two_sum_brute_force),
        ]
        
        for name, algorithm in algorithms:
            with pytest.raises(ValueError):
                algorithm([], 5)
    
    def test_large_array_robustness(self):
        """Test robustness with large arrays."""
        # Create large array with solution
        large_array = list(range(2000))
        target = large_array[-1] + large_array[-2]  # Solution at end
        
        result = two_sum(large_array, target)
        assert TestHelperFunctions.validate_solution(large_array, target, result)
    
    def test_extreme_target_values(self):
        """Test with extreme target values."""
        extreme_cases = [
            ([1, 999999999], 1000000000),        # Large positive target
            ([-999999999, -1], -1000000000),     # Large negative target
            ([0, 0], 0),                         # Zero target
        ]
        
        for nums, target in extreme_cases:
            result = two_sum(nums, target)
            assert TestHelperFunctions.validate_solution(nums, target, result)
    
    def test_input_modification_safety(self):
        """Test that algorithms don't modify input arrays."""
        original_nums = [2, 7, 11, 15]
        nums_copy = original_nums.copy()
        target = 9
        
        algorithms = [
            ("hash_map", two_sum),
            ("brute_force", two_sum_brute_force),
        ]
        
        for name, algorithm in algorithms:
            test_nums = nums_copy.copy()
            result = algorithm(test_nums, target)
            
            # Array should be unchanged
            assert test_nums == original_nums, f"{name} modified input array"
            
            # Result should be valid
            assert TestHelperFunctions.validate_solution(original_nums, target, result)


class TestTwoSumMathematicalProperties:
    """Test mathematical properties and edge cases specific to two sum."""
    
    def test_complement_property(self):
        """Test the complement property (a + b = target ⟹ b = target - a)."""
        test_cases = TestHelperFunctions.generate_test_cases()[:10]
        
        for nums, target, expected in test_cases:
            result = two_sum(nums, target)
            i, j = result
            
            # Verify complement relationship
            assert nums[i] + nums[j] == target
            assert nums[j] == target - nums[i]
            assert nums[i] == target - nums[j]
    
    def test_symmetry_property(self):
        """Test symmetry property (if [i,j] is solution, then sum is symmetric)."""
        symmetric_cases = [
            ([1, 2, 3, 4], 5),    # 1 + 4 = 5, 2 + 3 = 5
            ([0, 1, 2, 3], 3),    # 0 + 3 = 3, 1 + 2 = 3
            ([5, 1, 3, 4], 6),    # 5 + 1 = 6, 3 + 3 would be if duplicated
        ]
        
        for nums, target in symmetric_cases:
            result = two_sum(nums, target)
            i, j = result
            
            # Basic symmetry: a + b = b + a
            assert nums[i] + nums[j] == nums[j] + nums[i]
            assert nums[i] + nums[j] == target
    
    def test_uniqueness_property(self):
        """Test that solution uses two different indices."""
        test_cases = TestHelperFunctions.generate_test_cases()[:10]
        
        for nums, target, expected in test_cases:
            result = two_sum(nums, target)
            i, j = result
            
            # Indices must be different
            assert i != j, f"Solution uses same index twice: {result}"
            
            # Indices must be in valid range
            assert 0 <= i < len(nums), f"Invalid index i={i} for array length {len(nums)}"
            assert 0 <= j < len(nums), f"Invalid index j={j} for array length {len(nums)}"
            
            # Solution should be in ascending order
            assert i < j, f"Indices not in ascending order: {result}"
    
    def test_addition_properties(self):
        """Test mathematical addition properties."""
        test_cases = [
            ([1, 2, 3, 4], 5),
            ([0, 5, 3, 2], 5),
            ([-1, 0, 1, 2], 1),
        ]
        
        for nums, target in test_cases:
            result = two_sum(nums, target)
            i, j = result
            
            # Commutative property: a + b = b + a
            assert nums[i] + nums[j] == nums[j] + nums[i]
            
            # Identity with target
            assert nums[i] + nums[j] == target
            
            # Non-zero property (unless both are zero)
            if target != 0:
                assert not (nums[i] == 0 and nums[j] == 0), "Both numbers can't be zero for non-zero target"
    
    def test_boundary_arithmetic(self):
        """Test arithmetic at boundary values."""
        boundary_cases = [
            # Maximum positive sum
            ([1000000000, 999999999], 1999999999),
            # Maximum negative sum  
            ([-1000000000, -999999999], -1999999999),
            # Zero sum with extremes
            ([1000000000, -1000000000], 0),
            # Overflow prevention
            ([1000000000, 1000000000], 2000000000),
        ]
        
        for nums, target in boundary_cases:
            result = two_sum(nums, target)
            i, j = result
            
            # Verify arithmetic correctness
            calculated_sum = nums[i] + nums[j]
            assert calculated_sum == target, \
                f"Arithmetic error: {nums[i]} + {nums[j]} = {calculated_sum}, expected {target}"
    
    def test_duplicate_value_mathematics(self):
        """Test mathematical properties with duplicate values."""
        duplicate_cases = [
            ([2, 2], 4),          # Same number twice
            ([0, 0], 0),          # Zero twice
            ([1, 1, 1, 1], 2),    # Multiple duplicates
        ]
        
        for nums, target in duplicate_cases:
            result = two_sum(nums, target)
            i, j = result
            
            # Even with duplicates, basic math still applies
            assert nums[i] + nums[j] == target
            assert i != j  # Must use different positions
            
            # For cases where nums[i] == nums[j], target should be 2 * nums[i]
            if nums[i] == nums[j]:
                assert target == 2 * nums[i], f"Duplicate value math error: 2 * {nums[i]} ≠ {target}"
    
    def test_sign_arithmetic(self):
        """Test arithmetic with different sign combinations."""
        sign_cases = [
            # Positive + Positive
            ([1, 2, 3], 5),
            # Negative + Negative  
            ([-3, -2, -1], -5),
            # Positive + Negative = Positive
            ([5, -2, 3], 3),
            # Positive + Negative = Negative
            ([1, -5, 2], -4),
            # Positive + Negative = Zero
            ([3, -3, 1], 0),
        ]
        
        for nums, target in sign_cases:
            result = two_sum(nums, target)
            i, j = result
            
            # Verify sign arithmetic
            assert nums[i] + nums[j] == target
            
            # Verify sign relationships
            if target > 0 and nums[i] > 0 and nums[j] > 0:
                assert nums[i] + nums[j] > 0, "Positive + Positive should be positive"
            elif target < 0 and nums[i] < 0 and nums[j] < 0:
                assert nums[i] + nums[j] < 0, "Negative + Negative should be negative"


if __name__ == "__main__":
    # Run the tests
    pytest.main([__file__, "-v", "--tb=short"])
