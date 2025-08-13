"""
Comprehensive pytest unit tests for permutations implementation.
Tests the recursive algorithm that generates all permutations of a given array.

Problem: Given an array nums of distinct integers, return all the possible permutations.
You can return the answer in any order.
"""

import pytest
import time
from typing import List, Set
from leetcode_problems.permutations import Solution


class TestSolutionInitialization:
    """Test the Solution class initialization."""
    
    def test_solution_creation(self):
        """Test Solution class can be instantiated."""
        solution = Solution()
        assert hasattr(solution, 'permute')
        assert callable(solution.permute)


class TestPermuteBasicCases:
    """Test basic functionality of permute method."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_empty_list(self):
        """Test permutations of empty list."""
        assert self.solution.permute([]) == []
    
    def test_single_element(self):
        """Test permutations of single element."""
        assert self.solution.permute([1]) == [[1]]
        assert self.solution.permute([5]) == [[5]]
        assert self.solution.permute([-1]) == [[-1]]
    
    def test_two_elements(self):
        """Test permutations of two elements."""
        result = self.solution.permute([1, 2])
        expected = [[1, 2], [2, 1]]
        assert len(result) == 2
        assert all(perm in expected for perm in result)
        assert all(perm in result for perm in expected)
    
    def test_three_elements(self):
        """Test permutations of three elements."""
        result = self.solution.permute([1, 2, 3])
        expected = [
            [1, 2, 3], [1, 3, 2], [2, 1, 3], 
            [2, 3, 1], [3, 1, 2], [3, 2, 1]
        ]
        assert len(result) == 6  # 3! = 6
        assert all(perm in expected for perm in result)
        assert all(perm in result for perm in expected)
    
    def test_four_elements(self):
        """Test permutations of four elements."""
        result = self.solution.permute([1, 2, 3, 4])
        assert len(result) == 24  # 4! = 24
        
        # Check all permutations are unique
        result_tuples = [tuple(perm) for perm in result]
        assert len(set(result_tuples)) == 24
        
        # Check all permutations contain same elements
        for perm in result:
            assert sorted(perm) == [1, 2, 3, 4]
    
    def test_negative_numbers(self):
        """Test permutations with negative numbers."""
        result = self.solution.permute([-1, 0, 1])
        assert len(result) == 6  # 3! = 6
        
        # Check all permutations contain same elements
        for perm in result:
            assert sorted(perm) == [-1, 0, 1]
    
    def test_mixed_positive_negative(self):
        """Test permutations with mixed positive and negative numbers."""
        result = self.solution.permute([-2, 1, 3])
        assert len(result) == 6  # 3! = 6
        
        # Verify each permutation is valid
        for perm in result:
            assert len(perm) == 3
            assert sorted(perm) == [-2, 1, 3]


class TestPermuteCorrectnessValidation:
    """Test correctness of generated permutations."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def factorial(self, n: int) -> int:
        """Helper method to calculate factorial."""
        if n <= 1:
            return 1
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result
    
    def test_correct_count(self):
        """Test that correct number of permutations are generated."""
        test_cases = [
            ([], 0),  # Special case: empty list has 0 permutations in this implementation
            ([1], 1),
            ([1, 2], 2),
            ([1, 2, 3], 6),
            ([1, 2, 3, 4], 24),
            ([1, 2, 3, 4, 5], 120)
        ]
        
        for nums, expected_count in test_cases:
            result = self.solution.permute(nums)
            if nums:  # Non-empty case
                expected_count = self.factorial(len(nums))
            assert len(result) == expected_count, f"Expected {expected_count} permutations for {nums}, got {len(result)}"
    
    def test_all_permutations_unique(self):
        """Test that all generated permutations are unique."""
        test_cases = [
            [1],
            [1, 2],
            [1, 2, 3],
            [1, 2, 3, 4],
            [-1, 0, 1]
        ]
        
        for nums in test_cases:
            result = self.solution.permute(nums)
            result_tuples = [tuple(perm) for perm in result]
            assert len(result_tuples) == len(set(result_tuples)), f"Found duplicate permutations for {nums}"
    
    def test_permutation_validity(self):
        """Test that each permutation contains all original elements exactly once."""
        test_cases = [
            [1],
            [1, 2],
            [1, 2, 3],
            [-1, 0, 1],
            [5, 3, 1, 4]
        ]
        
        for nums in test_cases:
            result = self.solution.permute(nums)
            original_sorted = sorted(nums)
            
            for perm in result:
                assert len(perm) == len(nums), f"Permutation {perm} has wrong length"
                assert sorted(perm) == original_sorted, f"Permutation {perm} doesn't contain same elements as {nums}"
    
    def test_permutation_structure(self):
        """Test that each permutation has correct structure."""
        test_cases = [
            [1, 2, 3],
            [4, 5, 6, 7],
            [-2, -1, 0, 1, 2]
        ]
        
        for nums in test_cases:
            result = self.solution.permute(nums)
            
            for perm in result:
                # Should be a list
                assert isinstance(perm, list), f"Permutation should be list, got {type(perm)}"
                
                # Should contain only integers
                assert all(isinstance(x, int) for x in perm), f"All elements should be integers in {perm}"
                
                # Should have same length as input
                assert len(perm) == len(nums), f"Permutation {perm} should have length {len(nums)}"


class TestPermuteCompletenesss:
    """Test completeness of permutation generation."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_all_permutations_generated(self):
        """Test that all possible permutations are generated."""
        # Use itertools as reference for small cases
        from itertools import permutations
        
        test_cases = [
            [1],
            [1, 2],
            [1, 2, 3],
            [4, 5, 6]
        ]
        
        for nums in test_cases:
            result = self.solution.permute(nums)
            result_set = set(tuple(perm) for perm in result)
            
            expected = set(permutations(nums))
            
            assert result_set == expected, f"Generated permutations don't match expected for {nums}"
    
    def test_permutation_coverage(self):
        """Test that each element appears in each position."""
        nums = [1, 2, 3]
        result = self.solution.permute(nums)
        
        # Count occurrences of each element in each position
        position_counts = [{} for _ in range(len(nums))]
        
        for perm in result:
            for pos, element in enumerate(perm):
                if element not in position_counts[pos]:
                    position_counts[pos][element] = 0
                position_counts[pos][element] += 1
        
        # Each element should appear in each position the same number of times
        expected_count = len(result) // len(nums)  # 6/3 = 2 for [1,2,3]
        
        for pos in range(len(nums)):
            for element in nums:
                actual_count = position_counts[pos].get(element, 0)
                assert actual_count == expected_count, \
                    f"Element {element} should appear {expected_count} times in position {pos}, got {actual_count}"


class TestPermuteEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_empty_list_edge_case(self):
        """Test empty list as edge case."""
        result = self.solution.permute([])
        assert result == [], "Empty list should return empty list"
    
    def test_single_element_various_values(self):
        """Test single element with various values."""
        test_values = [0, 1, -1, 100, -100]
        
        for val in test_values:
            result = self.solution.permute([val])
            assert result == [[val]], f"Single element {val} should return [[{val}]]"
    
    def test_two_element_all_combinations(self):
        """Test all two-element combinations."""
        test_pairs = [
            ([1, 2], [[1, 2], [2, 1]]),
            ([0, 1], [[0, 1], [1, 0]]),
            ([-1, 1], [[-1, 1], [1, -1]]),
            ([5, 3], [[5, 3], [3, 5]])
        ]
        
        for nums, expected in test_pairs:
            result = self.solution.permute(nums)
            assert len(result) == 2, f"Two elements should generate 2 permutations for {nums}"
            
            result_set = set(tuple(perm) for perm in result)
            expected_set = set(tuple(perm) for perm in expected)
            assert result_set == expected_set, f"Permutations for {nums} don't match expected"
    
    def test_ascending_sequence(self):
        """Test ascending sequence."""
        nums = [1, 2, 3, 4]
        result = self.solution.permute(nums)
        
        assert len(result) == 24  # 4!
        assert [1, 2, 3, 4] in result  # Original sequence should be included
        assert [4, 3, 2, 1] in result  # Reverse should be included
    
    def test_descending_sequence(self):
        """Test descending sequence."""
        nums = [4, 3, 2, 1]
        result = self.solution.permute(nums)
        
        assert len(result) == 24  # 4!
        assert [4, 3, 2, 1] in result  # Original sequence should be included
        assert [1, 2, 3, 4] in result  # Reverse should be included
    
    def test_identical_absolute_values(self):
        """Test with numbers that have identical absolute values."""
        nums = [-2, 2, -1, 1]
        result = self.solution.permute(nums)
        
        assert len(result) == 24  # 4!
        
        # Verify all permutations contain the original elements
        for perm in result:
            assert sorted(perm) == sorted(nums)
    
    def test_large_single_values(self):
        """Test with large single values."""
        large_values = [1000000, -1000000, 999999]
        for val in large_values:
            result = self.solution.permute([val])
            assert result == [[val]]


class TestPermutePerformanceAndScalability:
    """Test performance characteristics and scalability."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def benchmark_implementation(self, nums: List[int]) -> tuple[List[List[int]], float]:
        """Benchmark the implementation and return result and execution time."""
        start_time = time.time()
        result = self.solution.permute(nums)
        end_time = time.time()
        return result, end_time - start_time
    
    def factorial(self, n: int) -> int:
        """Helper method to calculate factorial."""
        if n <= 1:
            return 1
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result
    
    def test_small_input_performance(self):
        """Test performance with small inputs."""
        test_cases = [
            [],
            [1],
            [1, 2],
            [1, 2, 3]
        ]
        
        for nums in test_cases:
            result, exec_time = self.benchmark_implementation(nums)
            assert exec_time < 0.1, f"Small input {nums} took too long: {exec_time}s"
            
            if nums:  # Non-empty case
                expected_count = self.factorial(len(nums))
                assert len(result) == expected_count, f"Wrong count for {nums}"
    
    def test_medium_input_performance(self):
        """Test performance with medium inputs."""
        test_cases = [
            [1, 2, 3, 4],
            [1, 2, 3, 4, 5]
        ]
        
        for nums in test_cases:
            result, exec_time = self.benchmark_implementation(nums)
            
            # Performance should be reasonable for medium inputs
            expected_time_limit = len(nums) * 0.5  # Generous limit
            assert exec_time < expected_time_limit, f"Medium input {nums} took too long: {exec_time}s"
            
            expected_count = self.factorial(len(nums))
            assert len(result) == expected_count, f"Wrong count for {nums}"
    
    def test_performance_scalability(self):
        """Test performance scalability with increasing input size."""
        sizes_and_limits = [
            (1, 0.01),
            (2, 0.01),
            (3, 0.1),
            (4, 1.0),
            (5, 5.0)  # 5! = 120 permutations
        ]
        
        for size, time_limit in sizes_and_limits:
            nums = list(range(1, size + 1))
            result, exec_time = self.benchmark_implementation(nums)
            
            assert exec_time < time_limit, f"Size {size} took {exec_time}s, limit was {time_limit}s"
            
            expected_count = self.factorial(size) if size > 0 else 0
            actual_count = len(result)
            assert actual_count == expected_count, f"Size {size}: expected {expected_count}, got {actual_count}"
    
    def test_factorial_growth_awareness(self):
        """Test awareness of factorial growth in execution time."""
        # This test documents the factorial growth behavior
        execution_times = []
        
        for n in range(1, 6):
            nums = list(range(1, n + 1))
            result, exec_time = self.benchmark_implementation(nums)
            execution_times.append(exec_time)
            
            # Verify correctness
            expected_count = self.factorial(n)
            assert len(result) == expected_count
        
        # Execution time should generally increase (though small variations are OK)
        # This is more of a documentation test than a strict requirement
        assert execution_times[-1] > execution_times[0], "Execution time should increase with input size"
    
    def test_memory_usage_awareness(self):
        """Test awareness of memory usage growth."""
        # This algorithm stores all permutations in memory
        for n in range(1, 6):
            nums = list(range(1, n + 1))
            result, exec_time = self.benchmark_implementation(nums)
            
            expected_count = self.factorial(n)
            memory_per_perm = n * 8  # Rough estimate: n integers per permutation
            estimated_memory = expected_count * memory_per_perm
            
            # This is more of a documentation than a strict test
            # Just verify we can handle reasonable sizes
            assert len(result) == expected_count
            assert exec_time < 10.0, f"Size {n} should complete within 10 seconds"


class TestPermuteErrorHandlingAndRobustness:
    """Test error handling and robustness."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_return_type_consistency(self):
        """Test that return type is always list of lists."""
        test_cases = [
            [],
            [1],
            [1, 2],
            [1, 2, 3],
            [-1, 0, 1]
        ]
        
        for nums in test_cases:
            result = self.solution.permute(nums)
            assert isinstance(result, list), f"Result should be list for {nums}"
            
            for perm in result:
                assert isinstance(perm, list), f"Each permutation should be list for {nums}"
                for element in perm:
                    assert isinstance(element, int), f"Each element should be int in permutation {perm}"
    
    def test_input_immutability(self):
        """Test that input list is not modified."""
        test_cases = [
            [1, 2, 3],
            [4, 5, 6, 7],
            [-1, 0, 1]
        ]
        
        for nums in test_cases:
            original = nums.copy()
            result = self.solution.permute(nums)
            
            assert nums == original, f"Input list {original} was modified to {nums}"
    
    def test_repeated_calls_consistency(self):
        """Test that repeated calls give consistent results."""
        test_cases = [
            [],
            [1],
            [1, 2],
            [1, 2, 3]
        ]
        
        for nums in test_cases:
            results = [self.solution.permute(nums) for _ in range(3)]
            
            # Convert to sets of tuples for comparison
            result_sets = [set(tuple(perm) for perm in result) for result in results]
            
            # All results should be identical
            for i in range(1, len(result_sets)):
                assert result_sets[0] == result_sets[i], f"Inconsistent results for {nums}"
    
    def test_function_purity(self):
        """Test that function is pure (no side effects)."""
        nums = [1, 2, 3]
        
        # Call function multiple times
        result1 = self.solution.permute(nums)
        result2 = self.solution.permute(nums)
        
        # Results should be identical
        result1_set = set(tuple(perm) for perm in result1)
        result2_set = set(tuple(perm) for perm in result2)
        
        assert result1_set == result2_set, "Function should be pure (no side effects)"
    
    def test_empty_list_robustness(self):
        """Test robustness with empty list input."""
        result = self.solution.permute([])
        assert result == [], "Empty list should return empty result"
        assert isinstance(result, list), "Result should be list even for empty input"
    
    def test_boundary_values(self):
        """Test boundary values thoroughly."""
        # Test with various integer boundary values
        boundary_values = [0, 1, -1]
        
        for val in boundary_values:
            result = self.solution.permute([val])
            assert result == [[val]], f"Boundary value {val} failed"
            
            # Test in combination
            result = self.solution.permute(boundary_values[:2])
            assert len(result) == 2, f"Boundary combination failed"


class TestPermuteMathematicalProperties:
    """Test mathematical properties of permutation generation."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def factorial(self, n: int) -> int:
        """Helper method to calculate factorial."""
        if n <= 1:
            return 1
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result
    
    def test_permutation_count_formula(self):
        """Test that permutation count follows n! formula."""
        for n in range(1, 6):
            nums = list(range(1, n + 1))
            result = self.solution.permute(nums)
            
            expected_count = self.factorial(n)
            actual_count = len(result)
            
            assert actual_count == expected_count, f"Count for n={n}: expected {expected_count}, got {actual_count}"
    
    def test_element_position_frequency(self):
        """Test that each element appears in each position with equal frequency."""
        nums = [1, 2, 3]
        result = self.solution.permute(nums)
        
        # Count how many times each element appears in each position
        position_counts = [{} for _ in range(len(nums))]
        
        for perm in result:
            for pos, element in enumerate(perm):
                if element not in position_counts[pos]:
                    position_counts[pos][element] = 0
                position_counts[pos][element] += 1
        
        # Each element should appear in each position exactly (n-1)! times
        expected_frequency = self.factorial(len(nums) - 1)
        
        for pos in range(len(nums)):
            for element in nums:
                actual_frequency = position_counts[pos].get(element, 0)
                assert actual_frequency == expected_frequency, \
                    f"Element {element} in position {pos}: expected {expected_frequency}, got {actual_frequency}"
    
    def test_symmetry_properties(self):
        """Test symmetry properties of permutations."""
        nums = [1, 2, 3]
        result = self.solution.permute(nums)
        
        # Convert to set for easier lookup
        result_set = set(tuple(perm) for perm in result)
        
        # If a permutation exists, its reverse should also exist
        for perm in result:
            reverse_perm = tuple(reversed(perm))
            assert reverse_perm in result_set, f"Reverse of {perm} not found in results"
    
    def test_invariant_properties(self):
        """Test invariant properties maintained across all permutations."""
        test_cases = [
            [1, 2, 3],
            [4, 5, 6, 7],
            [-1, 0, 1, 2]
        ]
        
        for nums in test_cases:
            result = self.solution.permute(nums)
            original_sum = sum(nums)
            original_set = set(nums)
            
            for perm in result:
                # Sum should be preserved
                assert sum(perm) == original_sum, f"Sum not preserved in permutation {perm}"
                
                # Set of elements should be preserved
                assert set(perm) == original_set, f"Elements not preserved in permutation {perm}"
                
                # Length should be preserved
                assert len(perm) == len(nums), f"Length not preserved in permutation {perm}"
    
    def test_permutation_completeness_small_cases(self):
        """Test completeness for small cases by exhaustive verification."""
        # Manually verify small cases
        test_cases = [
            ([1], [[1]]),
            ([1, 2], [[1, 2], [2, 1]]),
            ([1, 2, 3], [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]])
        ]
        
        for nums, expected in test_cases:
            result = self.solution.permute(nums)
            
            result_set = set(tuple(perm) for perm in result)
            expected_set = set(tuple(perm) for perm in expected)
            
            assert result_set == expected_set, f"Permutations for {nums} don't match expected"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])