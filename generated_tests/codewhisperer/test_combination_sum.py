"""
Comprehensive pytest unit tests for combination_sum.py

Tests cover:
- All code paths and branches
- Edge cases and boundary conditions
- Performance considerations
- Error handling validation
- Algorithm correctness verification
"""

import pytest
import time
from leetcode_problems.combination_sum import Solution


class TestCombinationSum:
    """Test cases for the combinationSum method."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_basic_case_multiple_combinations(self):
        """Test basic case with multiple valid combinations."""
        candidates = [2, 3, 6, 7]
        target = 7
        result = self.solution.combinationSum(candidates, target)
        
        expected = [[2, 2, 3], [7]]
        
        # Convert to tuples for comparison
        result_tuples = [tuple(sorted(combo)) for combo in result]
        expected_tuples = [tuple(sorted(combo)) for combo in expected]
        
        assert set(result_tuples) == set(expected_tuples)
        assert len(result) == len(expected)
    
    def test_single_element_repeated_use(self):
        """Test case where single element can be used multiple times."""
        candidates = [2]
        target = 8
        result = self.solution.combinationSum(candidates, target)
        
        expected = [[2, 2, 2, 2]]
        assert result == expected
    
    def test_multiple_ways_same_elements(self):
        """Test case with multiple ways using same elements."""
        candidates = [2, 3, 5]
        target = 8
        result = self.solution.combinationSum(candidates, target)
        
        # Should find combinations like [2,2,2,2], [2,3,3], [3,5]
        for combo in result:
            assert sum(combo) == target
        
        # Verify no duplicates
        result_tuples = [tuple(sorted(combo)) for combo in result]
        assert len(result_tuples) == len(set(result_tuples))
    
    def test_single_element_exact_match(self):
        """Test case where single element equals target."""
        candidates = [1, 2, 3, 4, 5]
        target = 3
        result = self.solution.combinationSum(candidates, target)
        
        # Should include [3] and [1,1,1] and [1,2]
        assert [3] in result
        for combo in result:
            assert sum(combo) == target
    
    def test_empty_candidates_array(self):
        """Test edge case with empty candidates array."""
        candidates = []
        target = 5
        result = self.solution.combinationSum(candidates, target)
        
        assert result == []
    
    def test_zero_target(self):
        """Test edge case with target of zero."""
        candidates = [1, 2, 3]
        target = 0
        result = self.solution.combinationSum(candidates, target)
        
        assert result == [[]]
    
    def test_negative_target(self):
        """Test edge case with negative target."""
        candidates = [1, 2, 3]
        target = -1
        result = self.solution.combinationSum(candidates, target)
        
        assert result == []
    
    def test_single_candidate_matches_target(self):
        """Test case with single candidate that matches target."""
        candidates = [5]
        target = 5
        result = self.solution.combinationSum(candidates, target)
        
        assert result == [[5]]
    
    def test_single_candidate_exceeds_target(self):
        """Test case with single candidate greater than target."""
        candidates = [10]
        target = 5
        result = self.solution.combinationSum(candidates, target)
        
        assert result == []
    
    def test_all_candidates_exceed_target(self):
        """Test case where all candidates are greater than target."""
        candidates = [10, 15, 20]
        target = 5
        result = self.solution.combinationSum(candidates, target)
        
        assert result == []
    
    def test_repeated_small_numbers(self):
        """Test case with small numbers that can be repeated many times."""
        candidates = [1]
        target = 5
        result = self.solution.combinationSum(candidates, target)
        
        expected = [[1, 1, 1, 1, 1]]
        assert result == expected
    
    def test_large_target_small_candidates(self):
        """Test case with large target and small candidates."""
        candidates = [2, 3]
        target = 7
        result = self.solution.combinationSum(candidates, target)
        
        # Should find [2,2,3] and other combinations
        for combo in result:
            assert sum(combo) == target
        
        assert len(result) > 0
    
    def test_candidates_with_one(self):
        """Test case with 1 in candidates (can reach any target)."""
        candidates = [1, 3, 4]
        target = 6
        result = self.solution.combinationSum(candidates, target)
        
        # Should find multiple combinations including [1,1,1,1,1,1], [1,1,4], [3,3]
        for combo in result:
            assert sum(combo) == target
        
        assert len(result) > 1
    
    def test_result_combinations_are_valid(self):
        """Test that all result combinations are valid."""
        candidates = [2, 3, 5]
        target = 8
        result = self.solution.combinationSum(candidates, target)
        
        for combo in result:
            # Each combination should sum to target
            assert sum(combo) == target
            
            # Each element should be from candidates
            for element in combo:
                assert element in candidates
            
            # Combination should be non-empty for positive target
            assert len(combo) > 0
    
    def test_sorted_vs_unsorted_candidates(self):
        """Test that candidate order doesn't affect correctness."""
        candidates_unsorted = [7, 3, 2, 6]
        candidates_sorted = [2, 3, 6, 7]
        target = 7
        
        result_unsorted = self.solution.combinationSum(candidates_unsorted, target)
        result_sorted = self.solution.combinationSum(candidates_sorted, target)
        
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
        result = self.solution.combinationSum(candidates, target)
        
        assert result == [[1]]
    
    def test_maximum_reasonable_input(self):
        """Test with reasonably large input."""
        candidates = [2, 3, 5, 7]
        target = 20
        result = self.solution.combinationSum(candidates, target)
        
        # Should find multiple combinations
        assert len(result) > 0
        
        # All should sum to target
        for combo in result:
            assert sum(combo) == target
    
    def test_prime_numbers_only(self):
        """Test case with only prime number candidates."""
        candidates = [2, 3, 5, 7, 11]
        target = 10
        result = self.solution.combinationSum(candidates, target)
        
        # Should find combinations like [2,2,2,2,2], [2,3,5], [3,7]
        for combo in result:
            assert sum(combo) == target
        
        assert len(result) > 0
    
    def test_target_larger_than_largest_candidate(self):
        """Test case where target is larger than largest candidate."""
        candidates = [2, 3, 4]
        target = 10
        result = self.solution.combinationSum(candidates, target)
        
        # Should find valid combinations
        for combo in result:
            assert sum(combo) == target
        
        assert len(result) > 0
    
    def test_target_equals_largest_candidate(self):
        """Test case where target equals largest candidate."""
        candidates = [2, 3, 5]
        target = 5
        result = self.solution.combinationSum(candidates, target)
        
        # Should include [5] and other combinations
        assert [5] in result
        for combo in result:
            assert sum(combo) == target


class TestPerformance:
    """Performance tests for the algorithm."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_performance_with_small_candidates(self):
        """Test performance with small candidates that can be repeated many times."""
        candidates = [1, 2, 3]
        target = 10
        
        start_time = time.time()
        result = self.solution.combinationSum(candidates, target)
        end_time = time.time()
        
        # Should complete in reasonable time
        assert end_time - start_time < 1.0
        
        # Should find valid combinations
        for combo in result:
            assert sum(combo) == target
    
    def test_performance_with_large_target(self):
        """Test performance with large target."""
        candidates = [5, 10, 15]
        target = 30
        
        start_time = time.time()
        result = self.solution.combinationSum(candidates, target)
        end_time = time.time()
        
        # Should complete in reasonable time
        assert end_time - start_time < 1.0
        
        # Verify correctness
        for combo in result:
            assert sum(combo) == target
    
    def test_performance_many_candidates(self):
        """Test performance with many candidates."""
        candidates = [2, 3, 5, 7, 11, 13, 17, 19]
        target = 15
        
        start_time = time.time()
        result = self.solution.combinationSum(candidates, target)
        end_time = time.time()
        
        # Should complete in reasonable time
        assert end_time - start_time < 2.0
        
        # Verify no duplicates in result
        result_tuples = [tuple(sorted(combo)) for combo in result]
        assert len(result_tuples) == len(set(result_tuples))
    
    def test_performance_worst_case_scenario(self):
        """Test performance in worst-case scenario with 1 in candidates."""
        candidates = [1, 2, 3]
        target = 8
        
        start_time = time.time()
        result = self.solution.combinationSum(candidates, target)
        end_time = time.time()
        
        # Should complete in reasonable time even with many possible combinations
        assert end_time - start_time < 1.0
        
        # Should find many combinations
        assert len(result) > 5


class TestAlgorithmCorrectness:
    """Test algorithm correctness and mathematical properties."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_combination_sum_correctness(self):
        """Test that all combinations sum to target."""
        candidates = [2, 3, 6, 7]
        target = 7
        result = self.solution.combinationSum(candidates, target)
        
        for combo in result:
            assert sum(combo) == target
    
    def test_element_reuse_allowed(self):
        """Test that elements can be reused multiple times."""
        candidates = [2, 3]
        target = 6
        result = self.solution.combinationSum(candidates, target)
        
        # Should find [2,2,2], [3,3]
        result_tuples = [tuple(sorted(combo)) for combo in result]
        assert (2, 2, 2) in result_tuples
        assert (3, 3) in result_tuples
    
    def test_no_duplicate_combinations(self):
        """Test that result contains no duplicate combinations."""
        candidates = [2, 3, 5]
        target = 8
        result = self.solution.combinationSum(candidates, target)
        
        # Convert to tuples for comparison
        result_tuples = [tuple(sorted(combo)) for combo in result]
        unique_combinations = set(result_tuples)
        
        assert len(result_tuples) == len(unique_combinations)
    
    def test_recursive_termination(self):
        """Test that recursion terminates properly."""
        candidates = [1, 2, 3, 4, 5]
        target = 100  # Large target
        
        # Should not hang or cause stack overflow
        result = self.solution.combinationSum(candidates, target)
        
        # Should return valid results
        assert isinstance(result, list)
        for combo in result:
            assert sum(combo) == target
    
    def test_backtracking_explores_all_paths(self):
        """Test that backtracking explores all valid paths."""
        candidates = [2, 3]
        target = 6
        result = self.solution.combinationSum(candidates, target)
        
        # Should find both [2,2,2] and [3,3]
        result_tuples = [tuple(sorted(combo)) for combo in result]
        assert (2, 2, 2) in result_tuples
        assert (3, 3) in result_tuples
        assert len(result) == 2


class TestInputValidation:
    """Test input validation and error handling."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_none_candidates(self):
        """Test behavior with None candidates."""
        try:
            result = self.solution.combinationSum(None, 5)
            # If no exception, should handle gracefully
            assert result == []
        except (TypeError, AttributeError):
            # It's acceptable to raise an error for invalid input
            pass
    
    def test_non_list_candidates(self):
        """Test behavior with non-list candidates."""
        try:
            result = self.solution.combinationSum("not a list", 5)
            # If no exception, should handle gracefully
            assert result == []
        except (TypeError, AttributeError):
            # It's acceptable to raise an error for invalid input
            pass
    
    def test_non_integer_target(self):
        """Test behavior with non-integer target."""
        candidates = [1, 2, 3]
        try:
            result = self.solution.combinationSum(candidates, "not an int")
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
            result = self.solution.combinationSum(candidates, target)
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
        candidates = [1000, 2000]
        target = 3000
        result = self.solution.combinationSum(candidates, target)
        
        expected = [[1000, 1000, 1000], [1000, 2000]]
        result_tuples = [tuple(sorted(combo)) for combo in result]
        expected_tuples = [tuple(sorted(combo)) for combo in expected]
        
        assert set(result_tuples) == set(expected_tuples)
    
    def test_fibonacci_like_sequence(self):
        """Test with Fibonacci-like candidate sequence."""
        candidates = [1, 2, 3, 5, 8]
        target = 8
        result = self.solution.combinationSum(candidates, target)
        
        # Should find multiple valid combinations including [8]
        assert [8] in result
        for combo in result:
            assert sum(combo) == target
    
    def test_powers_of_two(self):
        """Test with powers of two as candidates."""
        candidates = [1, 2, 4, 8]
        target = 7
        result = self.solution.combinationSum(candidates, target)
        
        # Should find combinations like [1,2,4], [1,1,1,4], etc.
        for combo in result:
            assert sum(combo) == target
        
        assert len(result) > 0
    
    def test_single_large_candidate(self):
        """Test with single large candidate."""
        candidates = [100]
        target = 300
        result = self.solution.combinationSum(candidates, target)
        
        expected = [[100, 100, 100]]
        assert result == expected
    
    def test_candidates_with_duplicates(self):
        """Test with duplicate values in candidates array."""
        candidates = [2, 2, 3, 3]
        target = 6
        result = self.solution.combinationSum(candidates, target)
        
        # Should still work correctly despite duplicates in input
        for combo in result:
            assert sum(combo) == target
        
        # The algorithm may produce duplicate combinations due to duplicate candidates
        # Just verify that valid combinations exist
        result_tuples = [tuple(sorted(combo)) for combo in result]
        unique_combinations = set(result_tuples)
        
        # Should have at least the valid unique combinations
        assert (2, 2, 2) in unique_combinations
        assert (3, 3) in unique_combinations
        assert len(unique_combinations) >= 2


class TestMathematicalProperties:
    """Test mathematical properties of the algorithm."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_commutative_property(self):
        """Test that order of candidates doesn't affect result set."""
        candidates1 = [2, 3, 5]
        candidates2 = [5, 3, 2]
        target = 8
        
        result1 = self.solution.combinationSum(candidates1, target)
        result2 = self.solution.combinationSum(candidates2, target)
        
        # Convert to comparable format
        result1_tuples = [tuple(sorted(combo)) for combo in result1]
        result2_tuples = [tuple(sorted(combo)) for combo in result2]
        
        assert set(result1_tuples) == set(result2_tuples)
    
    def test_subset_property(self):
        """Test that removing candidates only reduces possible combinations."""
        candidates_full = [2, 3, 5, 7]
        candidates_subset = [2, 3, 5]
        target = 10
        
        result_full = self.solution.combinationSum(candidates_full, target)
        result_subset = self.solution.combinationSum(candidates_subset, target)
        
        # Subset result should be contained in full result
        result_full_tuples = [tuple(sorted(combo)) for combo in result_full]
        result_subset_tuples = [tuple(sorted(combo)) for combo in result_subset]
        
        assert set(result_subset_tuples).issubset(set(result_full_tuples))
    
    def test_scaling_property(self):
        """Test behavior when scaling candidates and target."""
        candidates = [2, 3, 5]
        target = 8
        result1 = self.solution.combinationSum(candidates, target)
        
        # Scale by 2
        candidates_scaled = [4, 6, 10]
        target_scaled = 16
        result2 = self.solution.combinationSum(candidates_scaled, target_scaled)
        
        # Results should have same structure when scaled back
        assert len(result1) == len(result2)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])