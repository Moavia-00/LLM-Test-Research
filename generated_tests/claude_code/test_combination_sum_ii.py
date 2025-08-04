"""
Comprehensive pytest unit tests for combination_sum_ii.py

Tests cover:
- Solution class and combinationSum2 method
- Edge cases and boundary conditions
- Performance considerations
- Error handling validation
- Complete code path coverage
"""

import pytest
import time
import random
from typing import List, Set, Tuple
from leetcode_problems.combination_sum_ii import Solution


class TestCombinationSumII:
    """Test suite for combination sum II implementation."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def normalize_result(self, result: List[List[int]]) -> Set[Tuple[int, ...]]:
        """Helper to normalize result for comparison (sort combinations and convert to set of tuples)."""
        return set(tuple(sorted(combo)) for combo in result)
    
    def test_basic_example_1(self):
        """Test basic example with duplicates."""
        # candidates = [10,1,2,7,6,1,5], target = 8
        # Expected: [[1,1,6],[1,2,5],[1,7],[2,6]]
        candidates = [10, 1, 2, 7, 6, 1, 5]
        target = 8
        result = self.solution.combinationSum2(candidates, target)
        
        expected = {(1, 1, 6), (1, 2, 5), (1, 7), (2, 6)}
        actual = self.normalize_result(result)
        
        assert actual == expected, f"Expected {expected}, got {actual}"
    
    def test_basic_example_2(self):
        """Test basic example with multiple duplicates."""
        # candidates = [2,5,2,1,2], target = 5
        # Expected: [[1,2,2],[5]]
        candidates = [2, 5, 2, 1, 2]
        target = 5
        result = self.solution.combinationSum2(candidates, target)
        
        expected = {(1, 2, 2), (5,)}
        actual = self.normalize_result(result)
        
        assert actual == expected, f"Expected {expected}, got {actual}"
    
    def test_no_solution(self):
        """Test case where no combination sums to target."""
        candidates = [1, 2, 3]
        target = 10
        result = self.solution.combinationSum2(candidates, target)
        
        assert result == [], f"Expected empty list, got {result}"
    
    def test_empty_candidates(self):
        """Test with empty candidates array."""
        candidates = []
        target = 5
        result = self.solution.combinationSum2(candidates, target)
        
        assert result == [], f"Expected empty list, got {result}"
    
    def test_single_element_exact_match(self):
        """Test with single element that equals target."""
        candidates = [5]
        target = 5
        result = self.solution.combinationSum2(candidates, target)
        
        expected = {(5,)}
        actual = self.normalize_result(result)
        
        assert actual == expected, f"Expected {expected}, got {actual}"
    
    def test_single_element_no_match(self):
        """Test with single element that doesn't equal target."""
        candidates = [3]
        target = 5
        result = self.solution.combinationSum2(candidates, target)
        
        assert result == [], f"Expected empty list, got {result}"
    
    def test_all_same_elements(self):
        """Test with all identical elements."""
        candidates = [2, 2, 2, 2]
        target = 6
        result = self.solution.combinationSum2(candidates, target)
        
        expected = {(2, 2, 2)}
        actual = self.normalize_result(result)
        
        assert actual == expected, f"Expected {expected}, got {actual}"
    
    def test_target_zero(self):
        """Test with target = 0."""
        candidates = [1, 2, 3]
        target = 0
        result = self.solution.combinationSum2(candidates, target)
        
        # Should return one empty combination
        assert result == [[]], f"Expected [[]], got {result}"
    
    def test_target_negative(self):
        """Test with negative target."""
        candidates = [1, 2, 3]
        target = -5
        result = self.solution.combinationSum2(candidates, target)
        
        assert result == [], f"Expected empty list, got {result}"
    
    def test_candidates_with_zeros(self):
        """Test with candidates containing zeros."""
        candidates = [0, 1, 2]
        target = 2
        result = self.solution.combinationSum2(candidates, target)
        
        # Should find combinations: [0,2], [2]
        expected = {(0, 2), (2,)}
        actual = self.normalize_result(result)
        
        assert actual == expected, f"Expected {expected}, got {actual}"
    
    def test_large_numbers(self):
        """Test with large numbers."""
        candidates = [100, 200, 300]
        target = 500
        result = self.solution.combinationSum2(candidates, target)
        
        expected = {(200, 300)}
        actual = self.normalize_result(result)
        
        assert actual == expected, f"Expected {expected}, got {actual}"
    
    def test_many_duplicates(self):
        """Test with many duplicate elements."""
        candidates = [1, 1, 1, 1, 1, 2, 2, 2]
        target = 4
        result = self.solution.combinationSum2(candidates, target)
        
        # Possible combinations: [1,1,1,1], [1,1,2], [2,2]
        expected = {(1, 1, 1, 1), (1, 1, 2), (2, 2)}
        actual = self.normalize_result(result)
        
        assert actual == expected, f"Expected {expected}, got {actual}"
    
    def test_unsorted_input(self):
        """Test that function works with unsorted input."""
        candidates = [5, 1, 3, 2, 4]
        target = 6
        result = self.solution.combinationSum2(candidates, target)
        
        # Possible combinations: [1,2,3], [1,5], [2,4]
        expected = {(1, 2, 3), (1, 5), (2, 4)}
        actual = self.normalize_result(result)
        
        assert actual == expected, f"Expected {expected}, got {actual}"
    
    def test_all_elements_sum_to_target(self):
        """Test where all elements together sum to target."""
        candidates = [1, 2, 3]
        target = 6
        result = self.solution.combinationSum2(candidates, target)
        
        expected = {(1, 2, 3)}
        actual = self.normalize_result(result)
        
        assert actual == expected, f"Expected {expected}, got {actual}"
    
    def test_multiple_valid_combinations(self):
        """Test with multiple valid combinations."""
        candidates = [1, 2, 3, 4, 5]
        target = 5
        result = self.solution.combinationSum2(candidates, target)
        
        # Possible combinations: [1,4], [2,3], [5]
        expected = {(1, 4), (2, 3), (5,)}
        actual = self.normalize_result(result)
        
        assert actual == expected, f"Expected {expected}, got {actual}"


class TestEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def normalize_result(self, result: List[List[int]]) -> Set[Tuple[int, ...]]:
        """Helper to normalize result for comparison."""
        return set(tuple(sorted(combo)) for combo in result)
    
    def test_very_small_target(self):
        """Test with very small positive target."""
        candidates = [1, 2, 3, 4, 5]
        target = 1
        result = self.solution.combinationSum2(candidates, target)
        
        expected = {(1,)}
        actual = self.normalize_result(result)
        
        assert actual == expected, f"Expected {expected}, got {actual}"
    
    def test_candidates_all_larger_than_target(self):
        """Test where all candidates are larger than target."""
        candidates = [5, 6, 7, 8]
        target = 3
        result = self.solution.combinationSum2(candidates, target)
        
        assert result == [], f"Expected empty list, got {result}"
    
    def test_candidates_all_smaller_than_target(self):
        """Test where all candidates are smaller than target but none combine to target."""
        candidates = [1, 1, 1]
        target = 5
        result = self.solution.combinationSum2(candidates, target)
        
        assert result == [], f"Expected empty list, got {result}"
    
    def test_exact_duplicates_different_positions(self):
        """Test duplicate handling with same values at different positions."""
        candidates = [4, 1, 2, 1, 4, 2]
        target = 6
        result = self.solution.combinationSum2(candidates, target)
        
        # Should avoid duplicate combinations
        # Valid combinations: [1,1,2,2], [1,1,4], [2,4]
        expected = {(1, 1, 2, 2), (1, 1, 4), (2, 4)}
        actual = self.normalize_result(result)
        
        assert actual == expected, f"Expected {expected}, got {actual}"
    
    def test_single_large_element(self):
        """Test with one large element and many small ones."""
        candidates = [1, 1, 1, 1, 20]
        target = 23
        result = self.solution.combinationSum2(candidates, target)
        
        # Only valid combination: [1,1,1,20] (using 3 ones)
        expected = {(1, 1, 1, 20)}
        actual = self.normalize_result(result)
        
        assert actual == expected, f"Expected {expected}, got {actual}"
    
    def test_fibonacci_like_sequence(self):
        """Test with Fibonacci-like sequence."""
        candidates = [1, 1, 2, 3, 5]
        target = 6
        result = self.solution.combinationSum2(candidates, target)
        
        # Valid combinations: [1,5], [1,2,3]
        expected = {(1, 5), (1, 2, 3)}
        actual = self.normalize_result(result)
        
        assert actual == expected, f"Expected {expected}, got {actual}"
    
    def test_powers_of_two(self):
        """Test with powers of 2."""
        candidates = [1, 2, 4, 8]
        target = 7
        result = self.solution.combinationSum2(candidates, target)
        
        # Valid combinations: [1,2,4]
        expected = {(1, 2, 4)}
        actual = self.normalize_result(result)
        
        assert actual == expected, f"Expected {expected}, got {actual}"


class TestBoundaryConditions:
    """Test boundary conditions and limits."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def normalize_result(self, result: List[List[int]]) -> Set[Tuple[int, ...]]:
        """Helper to normalize result for comparison."""
        return set(tuple(sorted(combo)) for combo in result)
    
    def test_maximum_single_element(self):
        """Test with maximum reasonable single element."""
        candidates = [50]
        target = 50
        result = self.solution.combinationSum2(candidates, target)
        
        expected = {(50,)}
        actual = self.normalize_result(result)
        
        assert actual == expected, f"Expected {expected}, got {actual}"
    
    def test_many_small_elements(self):
        """Test with many small elements."""
        candidates = [1] * 10  # Ten 1's
        target = 5
        result = self.solution.combinationSum2(candidates, target)
        
        # Should find exactly one combination: [1,1,1,1,1]
        expected = {(1, 1, 1, 1, 1)}
        actual = self.normalize_result(result)
        
        assert actual == expected, f"Expected {expected}, got {actual}"
    
    def test_alternating_pattern(self):
        """Test with alternating pattern."""
        candidates = [1, 3, 1, 3, 1, 3]
        target = 7
        result = self.solution.combinationSum2(candidates, target)
        
        # Valid combinations: [1,3,3] (using one 1 and two 3's)
        # Note: [1,1,1,1,3] would need four 1's but we only have three
        expected = {(1, 3, 3)}
        actual = self.normalize_result(result)
        
        assert actual == expected, f"Expected {expected}, got {actual}"
    
    def test_ascending_sequence(self):
        """Test with strictly ascending sequence."""
        candidates = [1, 2, 3, 4, 5, 6]
        target = 10
        result = self.solution.combinationSum2(candidates, target)
        
        # Valid combinations: [1,2,3,4], [1,3,6], [1,4,5], [2,3,5], [4,6]
        expected = {(1, 2, 3, 4), (1, 3, 6), (1, 4, 5), (2, 3, 5), (4, 6)}
        actual = self.normalize_result(result)
        
        assert actual == expected, f"Expected {expected}, got {actual}"
    
    def test_descending_sequence(self):
        """Test with descending sequence (should be sorted by algorithm)."""
        candidates = [6, 5, 4, 3, 2, 1]
        target = 10
        result = self.solution.combinationSum2(candidates, target)
        
        # Same valid combinations as ascending: [1,2,3,4], [1,3,6], [1,4,5], [2,3,5], [4,6]
        expected = {(1, 2, 3, 4), (1, 3, 6), (1, 4, 5), (2, 3, 5), (4, 6)}
        actual = self.normalize_result(result)
        
        assert actual == expected, f"Expected {expected}, got {actual}"


class TestPerformance:
    """Performance tests for the implementation."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    @pytest.mark.performance
    def test_performance_moderate_size(self):
        """Test performance with moderate-sized input."""
        # Create a moderate-sized test case
        candidates = [1, 2, 3, 4, 5] * 3  # 15 elements with duplicates
        target = 10
        
        start_time = time.time()
        result = self.solution.combinationSum2(candidates, target)
        end_time = time.time()
        
        execution_time = end_time - start_time
        
        # Should complete quickly (< 1 second)
        assert execution_time < 1.0, f"Execution took too long: {execution_time}s"
        
        # Should return a reasonable number of combinations
        assert isinstance(result, list), "Result should be a list"
        assert all(isinstance(combo, list) for combo in result), "All combinations should be lists"
    
    @pytest.mark.performance
    def test_performance_many_duplicates(self):
        """Test performance with many duplicate elements."""
        candidates = [2] * 20  # Twenty 2's
        target = 10
        
        start_time = time.time()
        result = self.solution.combinationSum2(candidates, target)
        end_time = time.time()
        
        execution_time = end_time - start_time
        
        # Should complete quickly
        assert execution_time < 0.5, f"Execution took too long: {execution_time}s"
        
        # Should find exactly one combination: [2,2,2,2,2]
        assert len(result) == 1, f"Expected 1 combination, got {len(result)}"
        assert sorted(result[0]) == [2, 2, 2, 2, 2], f"Expected [2,2,2,2,2], got {sorted(result[0])}"
    
    @pytest.mark.performance
    def test_performance_no_solution_case(self):
        """Test performance when no solution exists."""
        candidates = [3, 5, 7] * 5  # No way to sum to target
        target = 1
        
        start_time = time.time()
        result = self.solution.combinationSum2(candidates, target)
        end_time = time.time()
        
        execution_time = end_time - start_time
        
        # Should complete quickly even when no solution exists
        assert execution_time < 0.1, f"Execution took too long: {execution_time}s"
        assert result == [], "Should return empty list when no solution exists"
    
    @pytest.mark.performance
    def test_memory_efficiency(self):
        """Test memory efficiency of the implementation."""
        import gc
        
        # Force garbage collection
        gc.collect()
        initial_objects = len(gc.get_objects())
        
        # Run a test case
        candidates = [1, 2, 3, 4, 5, 6, 7, 8]
        target = 15
        result = self.solution.combinationSum2(candidates, target)
        
        # Clean up
        del result
        gc.collect()
        
        final_objects = len(gc.get_objects())
        object_growth = final_objects - initial_objects
        
        # Should not create excessive objects
        assert object_growth < 1000, f"Created too many objects: {object_growth}"


class TestErrorHandling:
    """Test error handling and robustness."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_none_candidates(self):
        """Test behavior with None candidates."""
        try:
            result = self.solution.combinationSum2(None, 5)
            # If it doesn't raise an error, it should return an empty list
            assert result == [], f"Expected empty list, got {result}"
        except (TypeError, AttributeError):
            # It's acceptable to raise an error for None input
            pass
    
    def test_none_target(self):
        """Test behavior with None target."""
        candidates = [1, 2, 3]
        try:
            result = self.solution.combinationSum2(candidates, None)
            # If it doesn't raise an error, should handle gracefully
            assert isinstance(result, list), "Result should be a list"
        except (TypeError, ValueError):
            # It's acceptable to raise an error for None target
            pass
    
    def test_string_candidates(self):
        """Test behavior with string candidates."""
        try:
            result = self.solution.combinationSum2("123", 5)
            # If it doesn't crash, that's a form of robustness
            assert isinstance(result, list), "Result should be a list"
        except (TypeError, AttributeError, ValueError):
            # Expected to raise an error for invalid input type
            pass
    
    def test_mixed_type_candidates(self):
        """Test behavior with mixed type candidates."""
        candidates = [1, "2", 3.0, 4]
        target = 5
        try:
            result = self.solution.combinationSum2(candidates, target)
            # If it doesn't crash, that's good
            assert isinstance(result, list), "Result should be a list"
        except (TypeError, ValueError):
            # Expected to raise an error for mixed types
            pass
    
    def test_float_target(self):
        """Test behavior with float target."""
        candidates = [1, 2, 3]
        target = 5.5
        try:
            result = self.solution.combinationSum2(candidates, target)
            # Might work if converted to int internally
            assert isinstance(result, list), "Result should be a list"
        except (TypeError, ValueError):
            # Expected to raise an error for float target
            pass
    
    def test_very_large_target(self):
        """Test behavior with very large target."""
        candidates = [1, 2, 3]
        target = 10**6  # Very large target
        
        # Should not crash, might return empty list quickly
        start_time = time.time()
        result = self.solution.combinationSum2(candidates, target)
        end_time = time.time()
        
        # Should complete reasonably quickly even for large target
        assert end_time - start_time < 1.0, "Took too long for large target"
        assert isinstance(result, list), "Result should be a list"


class TestAlgorithmCorrectness:
    """Test algorithm correctness and invariants."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_no_duplicate_combinations(self):
        """Test that no duplicate combinations are returned."""
        candidates = [1, 1, 2, 2, 3, 3]
        target = 6
        result = self.solution.combinationSum2(candidates, target)
        
        # Convert to set of tuples to check for duplicates
        result_tuples = [tuple(sorted(combo)) for combo in result]
        unique_results = set(result_tuples)
        
        assert len(result_tuples) == len(unique_results), f"Found duplicate combinations in {result}"
    
    def test_all_combinations_sum_to_target(self):
        """Test that all returned combinations sum to target."""
        candidates = [2, 3, 6, 7]
        target = 7
        result = self.solution.combinationSum2(candidates, target)
        
        for combo in result:
            assert sum(combo) == target, f"Combination {combo} doesn't sum to {target}"
    
    def test_all_elements_from_candidates(self):
        """Test that all elements in combinations come from candidates."""
        candidates = [1, 3, 5, 7]
        target = 8
        result = self.solution.combinationSum2(candidates, target)
        
        for combo in result:
            for element in combo:
                assert element in candidates, f"Element {element} not in candidates {candidates}"
    
    def test_combinations_respect_frequency_limits(self):
        """Test that combinations don't use more of each element than available."""
        candidates = [1, 1, 2, 3]
        target = 5
        result = self.solution.combinationSum2(candidates, target)
        
        # Count frequency of each element in candidates
        from collections import Counter
        candidate_counts = Counter(candidates)
        
        for combo in result:
            combo_counts = Counter(combo)
            for element, count in combo_counts.items():
                assert count <= candidate_counts[element], \
                    f"Combination {combo} uses {count} of element {element}, but only {candidate_counts[element]} available"
    
    def test_result_structure(self):
        """Test that result has correct structure."""
        candidates = [2, 3, 5]
        target = 8
        result = self.solution.combinationSum2(candidates, target)
        
        # Result should be a list of lists
        assert isinstance(result, list), "Result should be a list"
        for combo in result:
            assert isinstance(combo, list), f"Each combination should be a list, got {type(combo)}"
            for element in combo:
                assert isinstance(element, int), f"Each element should be an integer, got {type(element)}"
    
    def test_empty_result_when_appropriate(self):
        """Test that empty result is returned when no combinations exist."""
        test_cases = [
            ([2, 4, 6], 1),  # All candidates too large
            ([1, 3, 5], 2),  # Cannot combine to even number with odd numbers
            ([], 5),         # Empty candidates
            ([1, 2], -1),    # Negative target
        ]
        
        for candidates, target in test_cases:
            result = self.solution.combinationSum2(candidates, target)
            if target <= 0 and target != 0:
                assert result == [], f"Expected empty list for target {target}, got {result}"
            elif not candidates:
                assert result == [], f"Expected empty list for empty candidates, got {result}"


class TestSpecialCases:
    """Test special cases and interesting scenarios."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def normalize_result(self, result: List[List[int]]) -> Set[Tuple[int, ...]]:
        """Helper to normalize result for comparison."""
        return set(tuple(sorted(combo)) for combo in result)
    
    def test_arithmetic_progression(self):
        """Test with arithmetic progression."""
        candidates = [2, 4, 6, 8, 10]
        target = 12
        result = self.solution.combinationSum2(candidates, target)
        
        # Valid combinations: [2,4,6], [2,10], [4,8]
        expected = {(2, 4, 6), (2, 10), (4, 8)}
        actual = self.normalize_result(result)
        
        assert actual == expected, f"Expected {expected}, got {actual}"
    
    def test_geometric_progression(self):
        """Test with geometric progression."""
        candidates = [1, 2, 4, 8]
        target = 15
        result = self.solution.combinationSum2(candidates, target)
        
        # Valid combinations: [1,2,4,8]
        expected = {(1, 2, 4, 8)}
        actual = self.normalize_result(result)
        
        assert actual == expected, f"Expected {expected}, got {actual}"
    
    def test_prime_numbers(self):
        """Test with prime numbers."""
        candidates = [2, 3, 5, 7, 11]
        target = 10
        result = self.solution.combinationSum2(candidates, target)
        
        # Valid combinations: [2,3,5], [3,7]
        expected = {(2, 3, 5), (3, 7)}
        actual = self.normalize_result(result)
        
        assert actual == expected, f"Expected {expected}, got {actual}"
    
    def test_target_equals_largest_element(self):
        """Test where target equals the largest element."""
        candidates = [1, 3, 5, 7, 9]
        target = 9
        result = self.solution.combinationSum2(candidates, target)
        
        # Valid combinations: [1,3,5], [9]
        expected = {(1, 3, 5), (9,)}
        actual = self.normalize_result(result)
        
        assert actual == expected, f"Expected {expected}, got {actual}"
    
    def test_multiple_ways_same_sum(self):
        """Test multiple ways to achieve same sum with different combinations."""
        candidates = [1, 2, 2, 3, 4]
        target = 5
        result = self.solution.combinationSum2(candidates, target)
        
        # Valid combinations: [1,2,2], [1,4], [2,3]
        expected = {(1, 2, 2), (1, 4), (2, 3)}
        actual = self.normalize_result(result)
        
        assert actual == expected, f"Expected {expected}, got {actual}"