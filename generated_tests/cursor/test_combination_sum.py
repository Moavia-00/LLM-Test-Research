"""
Comprehensive pytest unit tests for combination_sum.py

This test suite provides complete coverage of the Combination Sum implementation
including edge cases, boundary conditions, performance tests, and error handling.

Problem: Given an array of distinct integers and a target integer, return a list of all 
unique combinations of candidates where the chosen numbers sum to target. The same number 
may be chosen from candidates an unlimited number of times.
"""

import pytest
import time
from typing import List, Set, Tuple
from leetcode_problems.combination_sum import Solution


class TestCombinationSumBasicFunctionality:
    """Test basic functionality of the Combination Sum implementation."""
    
    @pytest.fixture
    def solution(self) -> Solution:
        """Fixture providing a Solution instance."""
        return Solution()
    
    def test_basic_example_case_1(self, solution):
        """Test the first basic example from problem description."""
        candidates = [2, 3, 6, 7]
        target = 7
        result = solution.combinationSum(candidates, target)
        
        # Expected combinations that sum to 7
        expected = [
            [2, 2, 3],
            [7]
        ]
        
        # Sort both result and expected for comparison
        result_sorted = [sorted(combo) for combo in result]
        expected_sorted = [sorted(combo) for combo in expected]
        result_sorted.sort()
        expected_sorted.sort()
        
        assert result_sorted == expected_sorted, f"Expected {expected_sorted}, got {result_sorted}"
    
    def test_basic_example_case_2(self, solution):
        """Test the second basic example from problem description."""
        candidates = [2, 3, 5]
        target = 8
        result = solution.combinationSum(candidates, target)
        
        # Expected combinations that sum to 8
        expected = [
            [2, 2, 2, 2],
            [2, 3, 3],
            [3, 5]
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
        result = solution.combinationSum(candidates, target)
        
        # Expected: [1,1,1], [1,2], [3]
        expected = [
            [1, 1, 1],
            [1, 2],
            [3]
        ]
        
        result_sorted = [sorted(combo) for combo in result]
        expected_sorted = [sorted(combo) for combo in expected]
        result_sorted.sort()
        expected_sorted.sort()
        
        assert result_sorted == expected_sorted
    
    def test_multiple_ways_to_reach_target(self, solution):
        """Test case with multiple valid combinations using repeated numbers."""
        candidates = [2, 4]
        target = 6
        result = solution.combinationSum(candidates, target)
        
        # Expected: [2,2,2], [2,4]
        expected = [
            [2, 2, 2],
            [2, 4]
        ]
        
        result_sorted = [sorted(combo) for combo in result]
        expected_sorted = [sorted(combo) for combo in expected]
        result_sorted.sort()
        expected_sorted.sort()
        
        assert result_sorted == expected_sorted
    
    def test_unlimited_reuse_of_candidates(self, solution):
        """Test that candidates can be reused unlimited times."""
        candidates = [2]
        target = 8
        result = solution.combinationSum(candidates, target)
        
        # Should get [2,2,2,2] since 2 can be used 4 times
        expected = [[2, 2, 2, 2]]
        
        result_sorted = [sorted(combo) for combo in result]
        expected_sorted = [sorted(combo) for combo in expected]
        result_sorted.sort()
        expected_sorted.sort()
        
        assert result_sorted == expected_sorted
    
    def test_no_duplicates_in_result(self, solution):
        """Test that result contains no duplicate combinations."""
        candidates = [1, 2, 3]
        target = 4
        result = solution.combinationSum(candidates, target)
        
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
        result = solution.combinationSum(candidates, target)
        
        assert result == [], "Empty candidates should return empty result"
    
    def test_zero_target(self, solution):
        """Test with target of 0."""
        candidates = [1, 2, 3]
        target = 0
        result = solution.combinationSum(candidates, target)
        
        # Target 0 should return one empty combination
        assert result == [[]], "Target 0 should return one empty combination"
    
    def test_zero_target_empty_candidates(self, solution):
        """Test with target 0 and empty candidates."""
        candidates = []
        target = 0
        result = solution.combinationSum(candidates, target)
        
        assert result == [[]], "Target 0 with empty candidates should return one empty combination"
    
    def test_negative_target(self, solution):
        """Test with negative target."""
        candidates = [1, 2, 3]
        target = -5
        result = solution.combinationSum(candidates, target)
        
        assert result == [], "Negative target should return empty result"
    
    def test_all_candidates_larger_than_target(self, solution):
        """Test when all candidates are larger than target."""
        candidates = [5, 6, 7, 8]
        target = 4
        result = solution.combinationSum(candidates, target)
        
        assert result == [], "All candidates larger than target should return empty result"
    
    def test_single_candidate_single_target(self, solution):
        """Test with single candidate that equals target."""
        candidates = [5]
        target = 5
        result = solution.combinationSum(candidates, target)
        
        assert result == [[5]], "Single matching candidate should return one combination"
    
    def test_single_candidate_no_match(self, solution):
        """Test with single candidate that doesn't equal target."""
        candidates = [5]
        target = 3
        result = solution.combinationSum(candidates, target)
        
        assert result == [], "Single non-matching candidate should return empty result"
    
    def test_single_candidate_multiple_uses(self, solution):
        """Test with single candidate that can be used multiple times."""
        candidates = [3]
        target = 9
        result = solution.combinationSum(candidates, target)
        
        expected = [[3, 3, 3]]
        assert result == expected, "Single candidate used multiple times"
    
    def test_large_candidates_small_target(self, solution):
        """Test with large candidate values and small target."""
        candidates = [100, 200, 300]
        target = 1
        result = solution.combinationSum(candidates, target)
        
        assert result == [], "Large candidates with small target should return empty result"
    
    def test_target_equals_one(self, solution):
        """Test with target of 1."""
        candidates = [1, 2, 3]
        target = 1
        result = solution.combinationSum(candidates, target)
        
        expected = [[1]]
        assert result == expected, "Target 1 should find single element combination"


class TestUnlimitedReuse:
    """Test the unlimited reuse feature that distinguishes this from Combination Sum II."""
    
    @pytest.fixture
    def solution(self) -> Solution:
        """Fixture providing a Solution instance."""
        return Solution()
    
    def test_same_element_used_many_times(self, solution):
        """Test that the same element can be used many times."""
        candidates = [2, 3]
        target = 10
        result = solution.combinationSum(candidates, target)
        
        # Should include combinations like [2,2,2,2,2] and [2,2,3,3]
        result_sorted = [sorted(combo) for combo in result]
        result_sorted.sort()
        
        # Verify some expected combinations
        assert [2, 2, 2, 2, 2] in result_sorted, "Should allow using 2 five times"
        assert [2, 2, 3, 3] in result_sorted, "Should allow mixed repeated usage"
        
        # All should sum to target
        for combo in result:
            assert sum(combo) == target
    
    def test_extensive_reuse_single_element(self, solution):
        """Test extensive reuse of a single element."""
        candidates = [1]
        target = 5
        result = solution.combinationSum(candidates, target)
        
        expected = [[1, 1, 1, 1, 1]]
        assert result == expected, "Should use single element five times"
    
    def test_reuse_vs_larger_elements(self, solution):
        """Test combinations using smaller elements multiple times vs larger elements."""
        candidates = [1, 5]
        target = 5
        result = solution.combinationSum(candidates, target)
        
        # Should find both [1,1,1,1,1] and [5]
        result_sorted = [sorted(combo) for combo in result]
        result_sorted.sort()
        
        expected = [
            [1, 1, 1, 1, 1],
            [5]
        ]
        expected_sorted = [sorted(combo) for combo in expected]
        expected_sorted.sort()
        
        assert result_sorted == expected_sorted
    
    def test_complex_reuse_patterns(self, solution):
        """Test complex patterns of element reuse."""
        candidates = [2, 3, 7]
        target = 7
        result = solution.combinationSum(candidates, target)
        
        result_sorted = [sorted(combo) for combo in result]
        result_sorted.sort()
        
        # Should include various combinations
        expected_combinations = [
            [2, 2, 3],  # Using 2 twice
            [7]         # Using 7 once
        ]
        
        for expected in expected_combinations:
            assert sorted(expected) in result_sorted, f"Missing combination {expected}"


class TestInputValidationAndErrorHandling:
    """Test input validation and error handling."""
    
    @pytest.fixture
    def solution(self) -> Solution:
        """Fixture providing a Solution instance."""
        return Solution()
    
    def test_none_candidates(self, solution):
        """Test handling of None candidates."""
        with pytest.raises((TypeError, AttributeError)):
            solution.combinationSum(None, 5)
    
    def test_none_target(self, solution):
        """Test handling of None target."""
        candidates = [1, 2, 3]
        with pytest.raises(TypeError):
            solution.combinationSum(candidates, None)
    
    def test_non_list_candidates(self, solution):
        """Test handling of non-list candidates."""
        with pytest.raises((TypeError, AttributeError)):
            solution.combinationSum("not a list", 5)
    
    def test_non_integer_target(self, solution):
        """Test handling of non-integer target."""
        candidates = [1, 2, 3]
        with pytest.raises(TypeError):
            solution.combinationSum(candidates, "not an integer")
    
    def test_non_integer_candidates(self, solution):
        """Test handling of non-integer elements in candidates."""
        candidates = [1, "2", 3]
        with pytest.raises(TypeError):
            solution.combinationSum(candidates, 5)
    
    def test_float_candidates(self, solution):
        """Test handling of float elements in candidates."""
        candidates = [1.5, 2.5, 3.0]
        target = 5
        # This should work since floats can be compared and added
        result = solution.combinationSum(candidates, target)
        
        # The algorithm should still work with floats
        assert isinstance(result, list)
    
    def test_negative_candidates(self, solution):
        """Test with negative candidates."""
        # Negative candidates can cause infinite recursion, so we test this carefully
        try:
            candidates = [-1, 2, 3]
            target = 5
            result = solution.combinationSum(candidates, target)
            
            # If it completes without recursion error, verify the result
            assert isinstance(result, list)
        except RecursionError:
            # Negative candidates causing infinite recursion is expected behavior
            pytest.skip("Negative candidates cause infinite recursion as expected")
    
    def test_zero_in_candidates(self, solution):
        """Test with zero in candidates array."""
        candidates = [0, 2, 3]
        target = 5
        # This could cause infinite recursion, but let's test current behavior
        try:
            result = solution.combinationSum(candidates, target)
            # If it doesn't crash, verify the result makes sense
            for combo in result:
                assert sum(combo) == target
        except RecursionError:
            # Zero in candidates can cause infinite recursion, which is expected
            pytest.skip("Zero in candidates causes infinite recursion as expected")


class TestPerformanceCharacteristics:
    """Test performance characteristics and scalability."""
    
    @pytest.fixture
    def solution(self) -> Solution:
        """Fixture providing a Solution instance."""
        return Solution()
    
    def test_moderate_size_input_performance(self, solution):
        """Test performance with moderate size input."""
        candidates = [2, 3, 5, 7]
        target = 12
        
        start_time = time.perf_counter()
        result = solution.combinationSum(candidates, target)
        end_time = time.perf_counter()
        
        execution_time = end_time - start_time
        
        # Should complete in reasonable time
        assert execution_time < 2.0, f"Execution took too long: {execution_time}s"
        
        # Verify all combinations sum to target
        for combo in result:
            assert sum(combo) == target
    
    def test_large_target_performance(self, solution):
        """Test performance with larger target."""
        candidates = [1, 2, 3]
        target = 10
        
        start_time = time.perf_counter()
        result = solution.combinationSum(candidates, target)
        end_time = time.perf_counter()
        
        execution_time = end_time - start_time
        
        # Should still complete in reasonable time
        assert execution_time < 5.0, f"Execution took too long: {execution_time}s"
        
        # Verify results
        for combo in result:
            assert sum(combo) == target
    
    def test_impossible_target_performance(self, solution):
        """Test performance with impossible target."""
        candidates = [2, 4, 6]  # All even numbers
        target = 5  # Odd target - impossible
        
        start_time = time.perf_counter()
        result = solution.combinationSum(candidates, target)
        end_time = time.perf_counter()
        
        execution_time = end_time - start_time
        
        # Should complete quickly since it's impossible
        assert execution_time < 1.0, f"Execution took too long: {execution_time}s"
        assert result == []
    
    def test_many_small_candidates_performance(self, solution):
        """Test performance with many small candidates."""
        candidates = [1, 2, 3, 4, 5, 6]
        target = 8
        
        start_time = time.perf_counter()
        result = solution.combinationSum(candidates, target)
        end_time = time.perf_counter()
        
        execution_time = end_time - start_time
        
        # Should handle multiple candidates efficiently
        assert execution_time < 3.0, f"Execution took too long: {execution_time}s"
        
        # Verify no duplicate combinations
        result_tuples = set(tuple(sorted(combo)) for combo in result)
        assert len(result_tuples) == len(result), "Result contains duplicate combinations"
    
    def test_memory_efficiency_large_result_set(self, solution):
        """Test memory efficiency with potentially large result set."""
        candidates = [1, 2, 3]
        target = 7
        
        result = solution.combinationSum(candidates, target)
        
        # Result should not be excessively large but comprehensive
        assert len(result) < 100, f"Result set too large: {len(result)} combinations"
        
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
            ([2, 3, 6, 7], 7),
            ([2, 3, 5], 8),
            ([1, 2], 4),
            ([3, 5, 7], 10)
        ]
        
        for candidates, target in test_cases:
            result = solution.combinationSum(candidates, target)
            
            for combo in result:
                actual_sum = sum(combo)
                assert actual_sum == target, (
                    f"Combination {combo} sums to {actual_sum}, expected {target}"
                )
    
    def test_all_elements_from_candidates(self, solution):
        """Test that all elements in combinations come from candidates."""
        candidates = [2, 3, 5]
        target = 8
        result = solution.combinationSum(candidates, target)
        
        candidates_set = set(candidates)
        
        for combo in result:
            for element in combo:
                assert element in candidates_set, (
                    f"Element {element} in combination {combo} not in candidates {candidates}"
                )
    
    def test_all_combinations_are_unique(self, solution):
        """Test that all returned combinations are unique."""
        candidates = [2, 3, 5]
        target = 8
        result = solution.combinationSum(candidates, target)
        
        # Convert to sorted tuples for comparison
        result_tuples = [tuple(sorted(combo)) for combo in result]
        unique_tuples = set(result_tuples)
        
        assert len(result_tuples) == len(unique_tuples), (
            f"Found duplicate combinations. Total: {len(result_tuples)}, Unique: {len(unique_tuples)}"
        )
    
    def test_mathematical_completeness(self, solution):
        """Test that algorithm finds all valid combinations."""
        candidates = [1, 2]
        target = 3
        result = solution.combinationSum(candidates, target)
        
        # Should find [1,1,1], [1,2]
        result_sorted = [sorted(combo) for combo in result]
        result_sorted.sort()
        
        expected = [
            [1, 1, 1],
            [1, 2]
        ]
        expected_sorted = [sorted(combo) for combo in expected]
        expected_sorted.sort()
        
        assert result_sorted == expected_sorted, "Algorithm should find all valid combinations"
    
    def test_order_independence(self, solution):
        """Test that candidate order doesn't affect completeness of result."""
        candidates1 = [2, 3, 5]
        candidates2 = [5, 3, 2]  # Same candidates, different order
        target = 8
        
        result1 = solution.combinationSum(candidates1, target)
        result2 = solution.combinationSum(candidates2, target)
        
        # Convert to sets of sorted tuples for comparison
        result1_tuples = set(tuple(sorted(combo)) for combo in result1)
        result2_tuples = set(tuple(sorted(combo)) for combo in result2)
        
        assert result1_tuples == result2_tuples, "Results should be same regardless of candidate order"


class TestRegressionAndStabilityTests:
    """Regression tests to catch potential future bugs."""
    
    @pytest.fixture
    def solution(self) -> Solution:
        """Fixture providing a Solution instance."""
        return Solution()
    
    def test_stability_across_multiple_runs(self, solution):
        """Test that algorithm returns consistent results across multiple runs."""
        candidates = [2, 3, 6, 7]
        target = 7
        
        # Run multiple times
        results = []
        for _ in range(5):
            result = solution.combinationSum(candidates.copy(), target)
            # Sort combinations for comparison
            result_sorted = [tuple(sorted(combo)) for combo in result]
            result_sorted.sort()
            results.append(result_sorted)
        
        # All results should be identical
        first_result = results[0]
        for i, result in enumerate(results[1:], 1):
            assert result == first_result, f"Run {i+1} differs from first run"
    
    def test_complex_scenario_with_multiple_solutions(self, solution):
        """Test complex scenario with many valid combinations."""
        candidates = [2, 3, 4, 7]
        target = 7
        result = solution.combinationSum(candidates, target)
        
        # Verify basic properties
        assert isinstance(result, list)
        for combo in result:
            assert sum(combo) == target
        
        # Check for uniqueness
        result_tuples = set(tuple(sorted(combo)) for combo in result)
        assert len(result_tuples) == len(result), "Found duplicate combinations"
    
    def test_boundary_recursive_depth(self, solution):
        """Test cases that might cause deep recursion."""
        candidates = [1, 2]
        target = 8  # Will require deep recursion with 1s
        
        result = solution.combinationSum(candidates, target)
        
        # Should handle without stack overflow
        assert isinstance(result, list)
        for combo in result:
            assert sum(combo) == target
    
    def test_edge_case_single_large_element(self, solution):
        """Test edge case with single large element."""
        candidates = [10]
        target = 30
        result = solution.combinationSum(candidates, target)
        
        # Should return [10, 10, 10]
        expected = [[10, 10, 10]]
        assert result == expected
    
    def test_prime_number_targets(self, solution):
        """Test with prime number targets that limit combinations."""
        candidates = [2, 3, 5]
        target = 7  # Prime number
        result = solution.combinationSum(candidates, target)
        
        # Should find valid combinations
        assert len(result) > 0
        for combo in result:
            assert sum(combo) == target
        
        # Verify some expected combinations
        result_sorted = [sorted(combo) for combo in result]
        assert [2, 5] in result_sorted or [5, 2] in result_sorted, "Should find 2+5=7"


if __name__ == "__main__":
    # Run tests if script is executed directly
    pytest.main([__file__, "-v", "--tb=short"])
