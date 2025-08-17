"""
Comprehensive pytest unit tests for combination_sum_ii.py

This test suite provides complete coverage of the Combination Sum II implementation
including edge cases, boundary conditions, performance tests, and error handling.

Problem: Given a collection of candidate numbers and a target number, find all unique 
combinations in candidates where the candidate numbers sum to target. Each number in 
candidates may only be used once in the combination.
"""

import pytest
import time
from typing import List, Set, Tuple
from leetcode_problems.combination_sum_ii import Solution


class TestCombinationSumIIBasicFunctionality:
    """Test basic functionality of the Combination Sum II implementation."""
    
    @pytest.fixture
    def solution(self) -> Solution:
        """Fixture providing a Solution instance."""
        return Solution()
    
    def test_basic_example_case_1(self, solution):
        """Test the first basic example from problem description."""
        candidates = [10, 1, 2, 7, 6, 1, 5]
        target = 8
        result = solution.combinationSum2(candidates, target)
        
        # Expected combinations that sum to 8
        expected = [
            [1, 1, 6],
            [1, 2, 5],
            [1, 7],
            [2, 6]
        ]
        
        # Sort both result and expected for comparison
        result_sorted = [sorted(combo) for combo in result]
        expected_sorted = [sorted(combo) for combo in expected]
        result_sorted.sort()
        expected_sorted.sort()
        
        assert result_sorted == expected_sorted, f"Expected {expected_sorted}, got {result_sorted}"
    
    def test_basic_example_case_2(self, solution):
        """Test the second basic example from problem description."""
        candidates = [2, 5, 2, 1, 2]
        target = 5
        result = solution.combinationSum2(candidates, target)
        
        # Expected combinations that sum to 5
        expected = [
            [1, 2, 2],
            [5]
        ]
        
        # Sort both result and expected for comparison
        result_sorted = [sorted(combo) for combo in result]
        expected_sorted = [sorted(combo) for combo in expected]
        result_sorted.sort()
        expected_sorted.sort()
        
        assert result_sorted == expected_sorted, f"Expected {expected_sorted}, got {result_sorted}"
    
    def test_single_element_exact_match(self, solution):
        """Test case where single element equals target."""
        candidates = [1, 2, 3, 4, 5]
        target = 3
        result = solution.combinationSum2(candidates, target)
        
        # Both [1,2] and [3] sum to 3
        expected = [[1, 2], [3]]
        result_sorted = [sorted(combo) for combo in result]
        expected_sorted = [sorted(combo) for combo in expected]
        result_sorted.sort()
        expected_sorted.sort()
        
        assert result_sorted == expected_sorted
    
    def test_multiple_combinations_same_sum(self, solution):
        """Test case with multiple valid combinations."""
        candidates = [1, 2, 3, 4]
        target = 4
        result = solution.combinationSum2(candidates, target)
        
        expected = [
            [1, 3],
            [4]
        ]
        
        result_sorted = [sorted(combo) for combo in result]
        expected_sorted = [sorted(combo) for combo in expected]
        result_sorted.sort()
        expected_sorted.sort()
        
        assert result_sorted == expected_sorted
    
    def test_no_duplicates_in_result(self, solution):
        """Test that result contains no duplicate combinations."""
        candidates = [1, 1, 2, 2, 3]
        target = 4
        result = solution.combinationSum2(candidates, target)
        
        # Convert combinations to tuples for set comparison
        result_tuples = set(tuple(sorted(combo)) for combo in result)
        
        # Check that number of unique combinations equals result length
        assert len(result_tuples) == len(result), "Result contains duplicate combinations"
        
        # Verify all combinations sum to target
        for combo in result:
            assert sum(combo) == target, f"Combination {combo} does not sum to {target}"


class TestEdgeCasesAndBoundaryConditions:
    """Test edge cases and boundary conditions."""
    
    @pytest.fixture
    def solution(self) -> Solution:
        """Fixture providing a Solution instance."""
        return Solution()
    
    def test_empty_candidates_array(self, solution):
        """Test with empty candidates array."""
        candidates = []
        target = 5
        result = solution.combinationSum2(candidates, target)
        
        assert result == [], "Empty candidates should return empty result"
    
    def test_zero_target(self, solution):
        """Test with target of 0."""
        candidates = [1, 2, 3]
        target = 0
        result = solution.combinationSum2(candidates, target)
        
        # Target 0 should return one empty combination
        assert result == [[]], "Target 0 should return one empty combination"
    
    def test_zero_target_empty_candidates(self, solution):
        """Test with target 0 and empty candidates."""
        candidates = []
        target = 0
        result = solution.combinationSum2(candidates, target)
        
        assert result == [[]], "Target 0 with empty candidates should return one empty combination"
    
    def test_negative_target(self, solution):
        """Test with negative target."""
        candidates = [1, 2, 3]
        target = -5
        result = solution.combinationSum2(candidates, target)
        
        assert result == [], "Negative target should return empty result"
    
    def test_impossible_target_too_large(self, solution):
        """Test when target is larger than sum of all candidates."""
        candidates = [1, 2, 3]
        target = 10  # Sum of candidates is only 6
        result = solution.combinationSum2(candidates, target)
        
        assert result == [], "Impossible target should return empty result"
    
    def test_all_candidates_larger_than_target(self, solution):
        """Test when all candidates are larger than target."""
        candidates = [5, 6, 7, 8]
        target = 4
        result = solution.combinationSum2(candidates, target)
        
        assert result == [], "All candidates larger than target should return empty result"
    
    def test_single_candidate_single_target(self, solution):
        """Test with single candidate that equals target."""
        candidates = [5]
        target = 5
        result = solution.combinationSum2(candidates, target)
        
        assert result == [[5]], "Single matching candidate should return one combination"
    
    def test_single_candidate_no_match(self, solution):
        """Test with single candidate that doesn't equal target."""
        candidates = [5]
        target = 3
        result = solution.combinationSum2(candidates, target)
        
        assert result == [], "Single non-matching candidate should return empty result"
    
    def test_all_duplicates(self, solution):
        """Test with array of all duplicate values."""
        candidates = [2, 2, 2, 2, 2]
        target = 6
        result = solution.combinationSum2(candidates, target)
        
        # Only one way: [2, 2, 2]
        expected = [[2, 2, 2]]
        
        result_sorted = [sorted(combo) for combo in result]
        expected_sorted = [sorted(combo) for combo in expected]
        result_sorted.sort()
        expected_sorted.sort()
        
        assert result_sorted == expected_sorted
    
    def test_large_candidates_small_target(self, solution):
        """Test with large candidate values and small target."""
        candidates = [100, 200, 300]
        target = 1
        result = solution.combinationSum2(candidates, target)
        
        assert result == [], "Large candidates with small target should return empty result"


class TestDuplicateHandling:
    """Test handling of duplicate elements in candidates array."""
    
    @pytest.fixture
    def solution(self) -> Solution:
        """Fixture providing a Solution instance."""
        return Solution()
    
    def test_consecutive_duplicates(self, solution):
        """Test handling of consecutive duplicate elements."""
        candidates = [1, 1, 2, 2, 3, 3]
        target = 4
        result = solution.combinationSum2(candidates, target)
        
        # Expected: [1,1,2], [1,3], [2,2]
        expected = [
            [1, 1, 2],
            [1, 3],
            [2, 2]
        ]
        
        result_sorted = [sorted(combo) for combo in result]
        expected_sorted = [sorted(combo) for combo in expected]
        result_sorted.sort()
        expected_sorted.sort()
        
        assert result_sorted == expected_sorted
    
    def test_multiple_duplicate_groups(self, solution):
        """Test with multiple groups of duplicates."""
        candidates = [1, 1, 1, 2, 2, 3]
        target = 5
        result = solution.combinationSum2(candidates, target)
        
        # Expected combinations
        expected = [
            [1, 1, 1, 2],
            [1, 1, 3],
            [1, 2, 2],
            [2, 3]
        ]
        
        result_sorted = [sorted(combo) for combo in result]
        expected_sorted = [sorted(combo) for combo in expected]
        result_sorted.sort()
        expected_sorted.sort()
        
        assert result_sorted == expected_sorted
    
    def test_duplicates_not_consecutive_after_sort(self, solution):
        """Test duplicates that aren't consecutive in original array."""
        candidates = [2, 1, 2, 1, 3]
        target = 4
        result = solution.combinationSum2(candidates, target)
        
        # After sorting: [1, 1, 2, 2, 3]
        # Expected: [1,1,2], [1,3], [2,2]
        expected = [
            [1, 1, 2],
            [1, 3],
            [2, 2]
        ]
        
        result_sorted = [sorted(combo) for combo in result]
        expected_sorted = [sorted(combo) for combo in expected]
        result_sorted.sort()
        expected_sorted.sort()
        
        assert result_sorted == expected_sorted
    
    def test_no_duplicates_used_beyond_available(self, solution):
        """Test that duplicates aren't used more than available."""
        candidates = [1, 1, 2]
        target = 4
        result = solution.combinationSum2(candidates, target)
        
        # Only way is [1,1,2] - can't use more than 2 ones
        expected = [[1, 1, 2]]
        
        result_sorted = [sorted(combo) for combo in result]
        expected_sorted = [sorted(combo) for combo in expected]
        result_sorted.sort()
        expected_sorted.sort()
        
        assert result_sorted == expected_sorted


class TestInputValidationAndErrorHandling:
    """Test input validation and error handling."""
    
    @pytest.fixture
    def solution(self) -> Solution:
        """Fixture providing a Solution instance."""
        return Solution()
    
    def test_none_candidates(self, solution):
        """Test handling of None candidates."""
        with pytest.raises((TypeError, AttributeError)):
            solution.combinationSum2(None, 5)
    
    def test_none_target(self, solution):
        """Test handling of None target."""
        candidates = [1, 2, 3]
        with pytest.raises(TypeError):
            solution.combinationSum2(candidates, None)
    
    def test_non_list_candidates(self, solution):
        """Test handling of non-list candidates."""
        with pytest.raises((TypeError, AttributeError)):
            solution.combinationSum2("not a list", 5)
    
    def test_non_integer_target(self, solution):
        """Test handling of non-integer target."""
        candidates = [1, 2, 3]
        with pytest.raises(TypeError):
            solution.combinationSum2(candidates, "not an integer")
    
    def test_non_integer_candidates(self, solution):
        """Test handling of non-integer elements in candidates."""
        candidates = [1, "2", 3]
        with pytest.raises(TypeError):
            solution.combinationSum2(candidates, 5)
    
    def test_float_candidates(self, solution):
        """Test handling of float elements in candidates."""
        candidates = [1.5, 2.5, 3.0]
        target = 5
        # This should work since floats can be compared and added
        result = solution.combinationSum2(candidates, target)
        
        # The algorithm should still work with floats
        assert isinstance(result, list)
    
    def test_mixed_positive_negative_candidates(self, solution):
        """Test with mixed positive and negative candidates."""
        candidates = [-1, 2, -3, 4]
        target = 1
        result = solution.combinationSum2(candidates, target)
        
        # Should find combinations like [-3, 4] = 1
        assert isinstance(result, list)
        for combo in result:
            assert sum(combo) == target


class TestPerformanceCharacteristics:
    """Test performance characteristics and scalability."""
    
    @pytest.fixture
    def solution(self) -> Solution:
        """Fixture providing a Solution instance."""
        return Solution()
    
    def test_moderate_size_input_performance(self, solution):
        """Test performance with moderate size input."""
        candidates = list(range(1, 21))  # [1, 2, ..., 20]
        target = 15
        
        start_time = time.perf_counter()
        result = solution.combinationSum2(candidates, target)
        end_time = time.perf_counter()
        
        execution_time = end_time - start_time
        
        # Should complete in reasonable time
        assert execution_time < 5.0, f"Execution took too long: {execution_time}s"
        
        # Verify all combinations sum to target
        for combo in result:
            assert sum(combo) == target
    
    def test_large_target_small_candidates(self, solution):
        """Test performance with large target and small candidates."""
        candidates = [1, 2, 3, 4, 5]
        target = 100  # Impossible target
        
        start_time = time.perf_counter()
        result = solution.combinationSum2(candidates, target)
        end_time = time.perf_counter()
        
        execution_time = end_time - start_time
        
        # Should complete quickly since it's impossible
        assert execution_time < 1.0, f"Execution took too long: {execution_time}s"
        assert result == []
    
    def test_many_duplicates_performance(self, solution):
        """Test performance with many duplicate values."""
        candidates = [2] * 15 + [3] * 5  # Many duplicates
        target = 10
        
        start_time = time.perf_counter()
        result = solution.combinationSum2(candidates, target)
        end_time = time.perf_counter()
        
        execution_time = end_time - start_time
        
        # Should handle duplicates efficiently
        assert execution_time < 2.0, f"Execution took too long: {execution_time}s"
        
        # Verify no duplicate combinations
        result_tuples = set(tuple(sorted(combo)) for combo in result)
        assert len(result_tuples) == len(result), "Result contains duplicate combinations"
    
    def test_memory_efficiency_large_result_set(self, solution):
        """Test memory efficiency with potentially large result set."""
        candidates = [1, 2, 3, 4, 5, 6]
        target = 10
        
        result = solution.combinationSum2(candidates, target)
        
        # Result should not be excessively large
        assert len(result) < 1000, f"Result set too large: {len(result)} combinations"
        
        # All combinations should be valid
        for combo in result:
            assert sum(combo) == target
            assert len(combo) > 0


class TestAlgorithmCorrectness:
    """Test algorithm correctness and mathematical properties."""
    
    @pytest.fixture
    def solution(self) -> Solution:
        """Fixture providing a Solution instance."""
        return Solution()
    
    def test_all_combinations_sum_to_target(self, solution):
        """Test that all returned combinations sum to target."""
        test_cases = [
            ([1, 2, 3, 4, 5], 8),
            ([2, 3, 6, 7], 7),
            ([1, 1, 2, 2, 3], 5),
            ([10, 1, 2, 7, 6, 1, 5], 8)
        ]
        
        for candidates, target in test_cases:
            result = solution.combinationSum2(candidates, target)
            
            for combo in result:
                actual_sum = sum(combo)
                assert actual_sum == target, (
                    f"Combination {combo} sums to {actual_sum}, expected {target}"
                )
    
    def test_no_element_used_more_than_available(self, solution):
        """Test that no element is used more times than it appears in candidates."""
        candidates = [1, 1, 2, 3, 3, 3]
        target = 8
        result = solution.combinationSum2(candidates, target)
        
        # Count occurrences in original
        from collections import Counter
        original_counts = Counter(candidates)
        
        for combo in result:
            combo_counts = Counter(combo)
            for num, count in combo_counts.items():
                assert count <= original_counts[num], (
                    f"Element {num} used {count} times but only appears {original_counts[num]} times"
                )
    
    def test_all_combinations_are_unique(self, solution):
        """Test that all returned combinations are unique."""
        candidates = [1, 1, 2, 2, 3, 3]
        target = 5
        result = solution.combinationSum2(candidates, target)
        
        # Convert to sorted tuples for comparison
        result_tuples = [tuple(sorted(combo)) for combo in result]
        unique_tuples = set(result_tuples)
        
        assert len(result_tuples) == len(unique_tuples), (
            f"Found duplicate combinations. Total: {len(result_tuples)}, Unique: {len(unique_tuples)}"
        )
    
    def test_candidates_sorting_preservation(self, solution):
        """Test that original candidates array is handled correctly."""
        original_candidates = [3, 1, 4, 1, 5]
        candidates_copy = original_candidates.copy()
        target = 6
        
        result = solution.combinationSum2(candidates_copy, target)
        
        # Original array might be modified (sorted), but results should be correct
        for combo in result:
            assert sum(combo) == target
    
    def test_mathematical_subset_property(self, solution):
        """Test that all combinations are valid subsets of candidates."""
        candidates = [1, 2, 3, 4, 5]
        target = 7
        result = solution.combinationSum2(candidates, target)
        
        candidates_set = set(candidates)
        
        for combo in result:
            combo_set = set(combo)
            assert combo_set.issubset(candidates_set), (
                f"Combination {combo} contains elements not in candidates {candidates}"
            )


class TestRegressionAndStabilityTests:
    """Regression tests to catch potential future bugs."""
    
    @pytest.fixture
    def solution(self) -> Solution:
        """Fixture providing a Solution instance."""
        return Solution()
    
    def test_stability_across_multiple_runs(self, solution):
        """Test that algorithm returns consistent results across multiple runs."""
        candidates = [1, 1, 2, 5, 6, 7, 10]
        target = 8
        
        # Run multiple times
        results = []
        for _ in range(5):
            result = solution.combinationSum2(candidates.copy(), target)
            # Sort combinations for comparison
            result_sorted = [tuple(sorted(combo)) for combo in result]
            result_sorted.sort()
            results.append(result_sorted)
        
        # All results should be identical
        first_result = results[0]
        for i, result in enumerate(results[1:], 1):
            assert result == first_result, f"Run {i+1} differs from first run"
    
    def test_complex_duplicate_scenario(self, solution):
        """Test complex scenario with multiple duplicates and overlapping sums."""
        candidates = [1, 1, 1, 2, 2, 3, 3, 4]
        target = 6
        result = solution.combinationSum2(candidates, target)
        
        # Verify basic properties
        assert isinstance(result, list)
        for combo in result:
            assert sum(combo) == target
        
        # Check for uniqueness
        result_tuples = set(tuple(sorted(combo)) for combo in result)
        assert len(result_tuples) == len(result), "Found duplicate combinations"
    
    def test_boundary_recursive_depth(self, solution):
        """Test cases that might cause deep recursion."""
        # Long array with small values and moderate target
        candidates = [1] * 10 + [2] * 5
        target = 15
        
        result = solution.combinationSum2(candidates, target)
        
        # Should handle without stack overflow
        assert isinstance(result, list)
        for combo in result:
            assert sum(combo) == target
    
    def test_edge_case_all_same_value(self, solution):
        """Test edge case where all candidates are the same value."""
        candidates = [3, 3, 3, 3, 3]
        target = 9
        result = solution.combinationSum2(candidates, target)
        
        # Should return exactly one combination: [3, 3, 3]
        expected = [[3, 3, 3]]
        
        result_sorted = [sorted(combo) for combo in result]
        expected_sorted = [sorted(combo) for combo in expected]
        result_sorted.sort()
        expected_sorted.sort()
        
        assert result_sorted == expected_sorted


if __name__ == "__main__":
    # Run tests if script is executed directly
    pytest.main([__file__, "-v", "--tb=short"])
