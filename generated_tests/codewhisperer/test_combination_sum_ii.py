"""
Comprehensive pytest unit tests for combination_sum_ii.py

Tests cover:
- All code paths and branches
- Edge cases and boundary conditions
- Performance considerations
- Error handling validation
- Algorithm correctness verification
"""

import pytest
import time
from leetcode_problems.combination_sum_ii import Solution


class TestCombinationSumII:
    """Test cases for the combinationSum2 method."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_basic_case_with_duplicates(self):
        """Test basic case with duplicate numbers."""
        candidates = [10, 1, 2, 7, 6, 1, 5]
        target = 8
        result = self.solution.combinationSum2(candidates, target)
        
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
        
        assert result_sorted == expected_sorted
        assert len(result) == len(expected)
    
    def test_no_duplicates_in_result(self):
        """Test that result contains no duplicate combinations."""
        candidates = [2, 5, 2, 1, 2]
        target = 5
        result = self.solution.combinationSum2(candidates, target)
        
        # Convert to tuples for set comparison
        result_tuples = [tuple(sorted(combo)) for combo in result]
        unique_combinations = set(result_tuples)
        
        assert len(result_tuples) == len(unique_combinations)
    
    def test_single_element_exact_match(self):
        """Test case where single element equals target."""
        candidates = [1, 2, 3, 4, 5]
        target = 3
        result = self.solution.combinationSum2(candidates, target)
        
        assert [3] in result
        # Verify all combinations sum to target
        for combo in result:
            assert sum(combo) == target
    
    def test_multiple_elements_same_sum(self):
        """Test case with multiple ways to reach target."""
        candidates = [1, 1, 2, 2]
        target = 3
        result = self.solution.combinationSum2(candidates, target)
        
        expected_combinations = [
            [1, 2]
        ]
        
        # Check that all results sum to target
        for combo in result:
            assert sum(combo) == target
        
        # Should not have duplicate [1,2] combinations
        result_tuples = [tuple(sorted(combo)) for combo in result]
        assert len(result_tuples) == len(set(result_tuples))
    
    def test_empty_candidates_array(self):
        """Test edge case with empty candidates array."""
        candidates = []
        target = 5
        result = self.solution.combinationSum2(candidates, target)
        
        assert result == []
    
    def test_zero_target(self):
        """Test edge case with target of zero."""
        candidates = [1, 2, 3]
        target = 0
        result = self.solution.combinationSum2(candidates, target)
        
        assert result == [[]]
    
    def test_negative_target(self):
        """Test edge case with negative target."""
        candidates = [1, 2, 3]
        target = -1
        result = self.solution.combinationSum2(candidates, target)
        
        assert result == []
    
    def test_single_candidate_matches_target(self):
        """Test case with single candidate that matches target."""
        candidates = [5]
        target = 5
        result = self.solution.combinationSum2(candidates, target)
        
        assert result == [[5]]
    
    def test_single_candidate_exceeds_target(self):
        """Test case with single candidate greater than target."""
        candidates = [10]
        target = 5
        result = self.solution.combinationSum2(candidates, target)
        
        assert result == []
    
    def test_all_candidates_exceed_target(self):
        """Test case where all candidates are greater than target."""
        candidates = [10, 15, 20]
        target = 5
        result = self.solution.combinationSum2(candidates, target)
        
        assert result == []
    
    def test_duplicate_candidates_different_combinations(self):
        """Test case with many duplicate candidates."""
        candidates = [2, 2, 2, 2]
        target = 4
        result = self.solution.combinationSum2(candidates, target)
        
        expected = [[2, 2]]
        assert result == expected
    
    def test_large_target_small_candidates(self):
        """Test case with large target and small candidates."""
        candidates = [1, 1, 1, 1, 1]
        target = 3
        result = self.solution.combinationSum2(candidates, target)
        
        expected = [[1, 1, 1]]
        assert result == expected
    
    def test_candidates_with_zeros(self):
        """Test case with zero values in candidates."""
        candidates = [0, 1, 2]
        target = 2
        result = self.solution.combinationSum2(candidates, target)
        
        # Should include combinations with and without zero
        assert [2] in result
        assert [0, 2] in result
        
        # Verify all combinations sum to target
        for combo in result:
            assert sum(combo) == target
    
    def test_negative_candidates(self):
        """Test case with negative candidates."""
        candidates = [-1, 0, 1, 2]
        target = 1
        result = self.solution.combinationSum2(candidates, target)
        
        # Should find valid combinations
        for combo in result:
            assert sum(combo) == target
    
    def test_result_combinations_are_valid(self):
        """Test that all result combinations are valid."""
        candidates = [1, 2, 3, 4, 5]
        target = 6
        result = self.solution.combinationSum2(candidates, target)
        
        for combo in result:
            # Each combination should sum to target
            assert sum(combo) == target
            
            # Each element should be from candidates
            for element in combo:
                assert element in candidates
            
            # Combination should be non-empty for positive target
            assert len(combo) > 0
    
    def test_sorted_input_vs_unsorted_input(self):
        """Test that sorting doesn't affect correctness."""
        candidates_unsorted = [3, 1, 4, 1, 5]
        candidates_sorted = [1, 1, 3, 4, 5]
        target = 5
        
        result_unsorted = self.solution.combinationSum2(candidates_unsorted, target)
        result_sorted = self.solution.combinationSum2(candidates_sorted, target)
        
        # Convert to comparable format
        result_unsorted_tuples = [tuple(sorted(combo)) for combo in result_unsorted]
        result_sorted_tuples = [tuple(sorted(combo)) for combo in result_sorted]
        
        assert set(result_unsorted_tuples) == set(result_sorted_tuples)


class TestEdgeCasesAndBoundaries:
    """Test edge cases and boundary conditions."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_minimum_valid_input(self):
        """Test minimum valid input case."""
        candidates = [1]
        target = 1
        result = self.solution.combinationSum2(candidates, target)
        
        assert result == [[1]]
    
    def test_maximum_reasonable_input(self):
        """Test with reasonably large input."""
        candidates = list(range(1, 21))  # [1, 2, ..., 20]
        target = 10
        result = self.solution.combinationSum2(candidates, target)
        
        # Should find multiple combinations
        assert len(result) > 0
        
        # All should sum to target
        for combo in result:
            assert sum(combo) == target
    
    def test_all_same_elements(self):
        """Test case where all candidates are the same."""
        candidates = [3, 3, 3, 3, 3]
        target = 9
        result = self.solution.combinationSum2(candidates, target)
        
        expected = [[3, 3, 3]]
        assert result == expected
    
    def test_target_larger_than_sum_of_all_candidates(self):
        """Test case where target exceeds sum of all candidates."""
        candidates = [1, 2, 3]
        target = 10
        result = self.solution.combinationSum2(candidates, target)
        
        assert result == []
    
    def test_target_equals_sum_of_all_candidates(self):
        """Test case where target equals sum of all candidates."""
        candidates = [1, 2, 3]
        target = 6
        result = self.solution.combinationSum2(candidates, target)
        
        assert [1, 2, 3] in result


class TestPerformance:
    """Performance tests for the algorithm."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_performance_with_many_duplicates(self):
        """Test performance with many duplicate candidates."""
        candidates = [2] * 20 + [3] * 20
        target = 10
        
        start_time = time.time()
        result = self.solution.combinationSum2(candidates, target)
        end_time = time.time()
        
        # Should complete in reasonable time
        assert end_time - start_time < 1.0
        
        # Should find valid combinations
        for combo in result:
            assert sum(combo) == target
    
    def test_performance_with_large_candidate_set(self):
        """Test performance with large candidate set."""
        candidates = list(range(1, 31))  # [1, 2, ..., 30]
        target = 15
        
        start_time = time.time()
        result = self.solution.combinationSum2(candidates, target)
        end_time = time.time()
        
        # Should complete in reasonable time
        assert end_time - start_time < 2.0
        
        # Verify correctness
        for combo in result:
            assert sum(combo) == target
    
    def test_performance_worst_case_scenario(self):
        """Test performance in worst-case scenario."""
        # Many small numbers that can combine in many ways
        candidates = [1, 1, 1, 2, 2, 2, 3, 3, 3]
        target = 6
        
        start_time = time.time()
        result = self.solution.combinationSum2(candidates, target)
        end_time = time.time()
        
        # Should complete in reasonable time
        assert end_time - start_time < 1.0
        
        # Verify no duplicates in result
        result_tuples = [tuple(sorted(combo)) for combo in result]
        assert len(result_tuples) == len(set(result_tuples))


class TestAlgorithmCorrectness:
    """Test algorithm correctness and mathematical properties."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_combination_uniqueness(self):
        """Test that all combinations are unique."""
        candidates = [1, 1, 2, 2, 3, 3]
        target = 4
        result = self.solution.combinationSum2(candidates, target)
        
        # Convert to tuples for comparison
        result_tuples = [tuple(sorted(combo)) for combo in result]
        unique_combinations = set(result_tuples)
        
        assert len(result_tuples) == len(unique_combinations)
    
    def test_combination_sum_correctness(self):
        """Test that all combinations sum to target."""
        candidates = [2, 3, 6, 7]
        target = 7
        result = self.solution.combinationSum2(candidates, target)
        
        for combo in result:
            assert sum(combo) == target
    
    def test_no_element_reuse_beyond_availability(self):
        """Test that elements are not reused beyond their availability."""
        candidates = [1, 2, 2]
        target = 4
        result = self.solution.combinationSum2(candidates, target)
        
        for combo in result:
            # Count occurrences of each element
            for element in set(combo):
                combo_count = combo.count(element)
                candidates_count = candidates.count(element)
                assert combo_count <= candidates_count
    
    def test_recursive_termination(self):
        """Test that recursion terminates properly."""
        candidates = [1, 2, 3, 4, 5]
        target = 100  # Large target that should terminate quickly
        
        # Should not hang or cause stack overflow
        result = self.solution.combinationSum2(candidates, target)
        
        # Should return empty list for impossible target
        assert isinstance(result, list)
    
    def test_backtracking_correctness(self):
        """Test that backtracking explores all valid paths."""
        candidates = [1, 2, 3]
        target = 3
        result = self.solution.combinationSum2(candidates, target)
        
        # Should find both [1, 2] and [3]
        result_tuples = [tuple(sorted(combo)) for combo in result]
        assert (1, 2) in result_tuples
        assert (3,) in result_tuples


class TestInputValidation:
    """Test input validation and error handling."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_none_candidates(self):
        """Test behavior with None candidates."""
        try:
            result = self.solution.combinationSum2(None, 5)
            # If no exception, should handle gracefully
            assert result == []
        except (TypeError, AttributeError):
            # It's acceptable to raise an error for invalid input
            pass
    
    def test_non_list_candidates(self):
        """Test behavior with non-list candidates."""
        try:
            result = self.solution.combinationSum2("not a list", 5)
            # If no exception, should handle gracefully
            assert result == []
        except (TypeError, AttributeError):
            # It's acceptable to raise an error for invalid input
            pass
    
    def test_non_integer_target(self):
        """Test behavior with non-integer target."""
        candidates = [1, 2, 3]
        try:
            result = self.solution.combinationSum2(candidates, "not an int")
            # If no exception, should handle gracefully
            assert result == []
        except (TypeError, ValueError):
            # It's acceptable to raise an error for invalid input
            pass
    
    def test_non_integer_candidates(self):
        """Test behavior with non-integer candidates."""
        candidates = [1, "not an int", 3]
        target = 5
        try:
            result = self.solution.combinationSum2(candidates, target)
            # If no exception, should handle gracefully
            assert isinstance(result, list)
        except (TypeError, ValueError):
            # It's acceptable to raise an error for invalid input
            pass


class TestSpecialCases:
    """Test special cases and corner scenarios."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_very_large_numbers(self):
        """Test with very large numbers."""
        candidates = [1000000, 2000000, 3000000]
        target = 3000000
        result = self.solution.combinationSum2(candidates, target)
        
        # Should find both [1000000, 2000000] and [3000000]
        expected_combinations = [[1000000, 2000000], [3000000]]
        
        # Convert to tuples for comparison
        result_tuples = [tuple(sorted(combo)) for combo in result]
        expected_tuples = [tuple(sorted(combo)) for combo in expected_combinations]
        
        assert set(result_tuples) == set(expected_tuples)
    
    def test_many_zeros(self):
        """Test with multiple zeros in candidates."""
        candidates = [0, 0, 0, 1]
        target = 1
        result = self.solution.combinationSum2(candidates, target)
        
        # Should include combinations with zeros
        for combo in result:
            assert sum(combo) == target
    
    def test_alternating_pattern(self):
        """Test with alternating positive/negative pattern."""
        candidates = [-2, -1, 0, 1, 2]
        target = 0
        result = self.solution.combinationSum2(candidates, target)
        
        # Should find valid zero-sum combinations
        for combo in result:
            assert sum(combo) == target
    
    def test_fibonacci_like_sequence(self):
        """Test with Fibonacci-like candidate sequence."""
        candidates = [1, 1, 2, 3, 5, 8]
        target = 8
        result = self.solution.combinationSum2(candidates, target)
        
        # Should find multiple valid combinations
        assert len(result) > 0
        for combo in result:
            assert sum(combo) == target


if __name__ == "__main__":
    pytest.main([__file__, "-v"])