"""
Comprehensive pytest test suite for combination_sum.py

Tests cover all code paths, edge cases, boundary conditions, performance,
and error handling for the combinationSum algorithm that allows reusing elements.
"""

import pytest
import time
import sys
from leetcode_problems.combination_sum import Solution


class TestCombinationSum:
    """Test basic functionality of the combinationSum method."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def normalize_result(self, result):
        """Convert result to set of sorted tuples for comparison."""
        return set(tuple(sorted(combination)) for combination in result)
    
    def test_basic_case(self):
        """Test basic combination sum with multiple solutions."""
        candidates = [2, 3, 6, 7]
        target = 7
        result = self.solution.combinationSum(candidates, target)
        expected = [[2, 2, 3], [7]]
        assert self.normalize_result(result) == self.normalize_result(expected)
    
    def test_multiple_combinations(self):
        """Test case with multiple valid combinations."""
        candidates = [2, 3, 5]
        target = 8
        result = self.solution.combinationSum(candidates, target)
        expected = [[2, 2, 2, 2], [2, 3, 3], [3, 5]]
        assert self.normalize_result(result) == self.normalize_result(expected)
    
    def test_single_element_repeated(self):
        """Test using single element multiple times."""
        candidates = [2]
        target = 6
        result = self.solution.combinationSum(candidates, target)
        expected = [[2, 2, 2]]
        assert self.normalize_result(result) == self.normalize_result(expected)
    
    def test_exact_target_match(self):
        """Test when candidate exactly matches target."""
        candidates = [1, 2, 3]
        target = 3
        result = self.solution.combinationSum(candidates, target)
        expected = [[1, 1, 1], [1, 2], [3]]
        assert self.normalize_result(result) == self.normalize_result(expected)


class TestEdgeCases:
    """Test edge cases and special scenarios."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def normalize_result(self, result):
        return set(tuple(sorted(combination)) for combination in result)
    
    def test_empty_candidates(self):
        """Test with empty candidates list."""
        candidates = []
        target = 1
        result = self.solution.combinationSum(candidates, target)
        assert result == []
    
    def test_zero_target(self):
        """Test with target of zero."""
        candidates = [1, 2, 3]
        target = 0
        result = self.solution.combinationSum(candidates, target)
        expected = [[]]
        assert result == expected
    
    def test_no_solution_exists(self):
        """Test when no combination can reach target."""
        candidates = [3, 5, 7]
        target = 1
        result = self.solution.combinationSum(candidates, target)
        assert result == []
    
    def test_target_smaller_than_min_candidate(self):
        """Test when target is smaller than smallest candidate."""
        candidates = [5, 10, 15]
        target = 3
        result = self.solution.combinationSum(candidates, target)
        assert result == []
    
    def test_single_candidate_exact_match(self):
        """Test single candidate that exactly matches target."""
        candidates = [7]
        target = 7
        result = self.solution.combinationSum(candidates, target)
        expected = [[7]]
        assert result == expected
    
    def test_single_candidate_no_match(self):
        """Test single candidate that cannot reach target."""
        candidates = [4]
        target = 7
        result = self.solution.combinationSum(candidates, target)
        assert result == []
    
    def test_large_candidates_small_target(self):
        """Test when all candidates are larger than target."""
        candidates = [10, 20, 30]
        target = 5
        result = self.solution.combinationSum(candidates, target)
        assert result == []


class TestBoundaryConditions:
    """Test boundary conditions and limit cases."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def normalize_result(self, result):
        return set(tuple(sorted(combination)) for combination in result)
    
    def test_target_one(self):
        """Test with target value of 1."""
        candidates = [1, 2, 3]
        target = 1
        result = self.solution.combinationSum(candidates, target)
        expected = [[1]]
        assert self.normalize_result(result) == self.normalize_result(expected)
    
    def test_large_target_value(self):
        """Test with moderately large target value."""
        candidates = [2, 3, 5]
        target = 15
        result = self.solution.combinationSum(candidates, target)
        # Should include combinations like [5,5,5], [3,3,3,3,3], [2,2,2,3,3,3], etc.
        assert len(result) > 0
        for combination in result:
            assert sum(combination) == target
    
    def test_single_large_candidate(self):
        """Test with single large candidate."""
        candidates = [25]
        target = 100
        result = self.solution.combinationSum(candidates, target)
        expected = [[25, 25, 25, 25]]
        assert self.normalize_result(result) == self.normalize_result(expected)
    
    def test_many_small_candidates(self):
        """Test with many small candidates."""
        candidates = [1, 2, 3, 4, 5, 6, 7, 8, 9]
        target = 10
        result = self.solution.combinationSum(candidates, target)
        assert len(result) > 0
        for combination in result:
            assert sum(combination) == target
            for num in combination:
                assert num in candidates
    
    def test_duplicate_candidates(self):
        """Test behavior with duplicate candidates in input."""
        candidates = [2, 2, 3, 3]
        target = 6
        result = self.solution.combinationSum(candidates, target)
        # Should handle duplicates properly
        assert len(result) > 0
        for combination in result:
            assert sum(combination) == target


class TestPerformance:
    """Test performance characteristics and execution time."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_execution_time_moderate_input(self):
        """Test execution time with moderate input size."""
        candidates = [2, 3, 5, 7]
        target = 20
        
        start_time = time.time()
        result = self.solution.combinationSum(candidates, target)
        execution_time = time.time() - start_time
        
        assert execution_time < 1.0  # Should complete within 1 second
        assert len(result) > 0
        for combination in result:
            assert sum(combination) == target
    
    def test_memory_efficiency(self):
        """Test memory usage doesn't grow excessively."""
        candidates = [1, 2]
        target = 10
        
        initial_size = sys.getsizeof([])
        result = self.solution.combinationSum(candidates, target)
        result_size = sys.getsizeof(result)
        
        # Memory should be reasonable for this size
        assert result_size < initial_size * 1000
        assert len(result) > 0
    
    def test_large_combination_count(self):
        """Test case that generates many combinations."""
        candidates = [1, 2, 3]
        target = 8
        result = self.solution.combinationSum(candidates, target)
        
        # Verify all results are valid
        assert len(result) > 5  # Should have multiple combinations
        for combination in result:
            assert sum(combination) == target
            for num in combination:
                assert num in candidates


class TestErrorHandling:
    """Test error handling and invalid inputs."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_none_candidates(self):
        """Test with None candidates."""
        try:
            result = self.solution.combinationSum(None, 5)
            # If no exception, should return empty list or handle gracefully
            assert result == [] or result is None
        except (TypeError, AttributeError):
            # Expected behavior for None input
            pass
    
    def test_none_target(self):
        """Test with None target."""
        try:
            result = self.solution.combinationSum([1, 2, 3], None)
            # Should handle gracefully or raise appropriate error
            assert result == [] or result is None
        except (TypeError, AttributeError):
            pass
    
    def test_negative_target(self):
        """Test with negative target."""
        candidates = [1, 2, 3]
        target = -5
        result = self.solution.combinationSum(candidates, target)
        assert result == []
    
    def test_negative_candidates(self):
        """Test with negative candidates."""
        candidates = [-1, 2, 3]
        target = 5
        try:
            result = self.solution.combinationSum(candidates, target)
            # Should handle negative numbers appropriately
            assert isinstance(result, list)
        except RecursionError:
            # Expected behavior for negative candidates causing infinite recursion
            pass
    
    def test_zero_candidates(self):
        """Test with zero in candidates."""
        candidates = [0, 1, 2]
        target = 3
        try:
            result = self.solution.combinationSum(candidates, target)
            # Should either handle or avoid infinite recursion
            assert isinstance(result, list)
        except (RecursionError, ValueError):
            # Acceptable to fail on zero candidates due to infinite recursion
            pass


class TestAlgorithmCorrectness:
    """Test algorithm correctness and mathematical properties."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def normalize_result(self, result):
        return set(tuple(sorted(combination)) for combination in result)
    
    def test_sum_validation(self):
        """Verify all returned combinations sum to target."""
        candidates = [2, 3, 6, 7]
        target = 7
        result = self.solution.combinationSum(candidates, target)
        
        for combination in result:
            assert sum(combination) == target
            for num in combination:
                assert num in candidates
    
    def test_no_duplicate_combinations(self):
        """Verify no duplicate combinations in result."""
        candidates = [2, 3, 5]
        target = 8
        result = self.solution.combinationSum(candidates, target)
        
        normalized = self.normalize_result(result)
        assert len(normalized) == len(result)  # No duplicates
    
    def test_all_elements_from_candidates(self):
        """Verify all elements in combinations come from candidates."""
        candidates = [3, 5, 7]
        target = 15
        result = self.solution.combinationSum(candidates, target)
        
        for combination in result:
            for num in combination:
                assert num in candidates
    
    def test_increasing_order_property(self):
        """Test that algorithm respects index ordering to avoid duplicates."""
        candidates = [2, 3, 5]
        target = 5
        result = self.solution.combinationSum(candidates, target)
        expected = [[2, 3], [5]]
        assert self.normalize_result(result) == self.normalize_result(expected)


class TestSpecialCases:
    """Test special mathematical cases and patterns."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def normalize_result(self, result):
        return set(tuple(sorted(combination)) for combination in result)
    
    def test_powers_of_two(self):
        """Test with powers of 2."""
        candidates = [1, 2, 4, 8]
        target = 7
        result = self.solution.combinationSum(candidates, target)
        expected = [[1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 2], [1, 1, 1, 2, 2], [1, 1, 1, 4], [1, 2, 2, 2], [1, 2, 4]]
        assert self.normalize_result(result) == self.normalize_result(expected)
    
    def test_fibonacci_sequence(self):
        """Test with Fibonacci numbers."""
        candidates = [1, 1, 2, 3, 5]
        target = 6
        result = self.solution.combinationSum(candidates, target)
        
        assert len(result) > 0
        for combination in result:
            assert sum(combination) == target
    
    def test_prime_numbers(self):
        """Test with prime number candidates."""
        candidates = [2, 3, 5, 7]
        target = 12
        result = self.solution.combinationSum(candidates, target)
        expected = [[2, 2, 2, 2, 2, 2], [2, 2, 2, 3, 3], [2, 2, 3, 5], [2, 3, 7], [2, 5, 5], [3, 3, 3, 3], [5, 7]]
        assert self.normalize_result(result) == self.normalize_result(expected)
    
    def test_geometric_progression(self):
        """Test with geometric progression."""
        candidates = [1, 3, 9, 27]
        target = 13
        result = self.solution.combinationSum(candidates, target)
        
        assert len(result) > 0
        for combination in result:
            assert sum(combination) == target
            for num in combination:
                assert num in candidates
    
    def test_large_single_use(self):
        """Test case where large number is used once."""
        candidates = [1, 5, 10, 25]
        target = 30
        result = self.solution.combinationSum(candidates, target)
        
        # Should include [5, 25] among others
        found_5_25 = any(sorted(combo) == [5, 25] for combo in result)
        assert found_5_25
        
        for combination in result:
            assert sum(combination) == target