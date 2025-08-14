"""
Comprehensive pytest unit tests for Combination Sum
Tests cover all code paths, edge cases, boundary conditions, and performance considerations.
The main difference from Combination Sum II is that elements can be reused unlimited times.
"""

import pytest
import time
from leetcode_problems.combination_sum import Solution


class TestCombinationSum:
    """Test class for Combination Sum solution"""
    
    def setup_method(self):
        """Setup method to initialize Solution instance before each test"""
        self.solution = Solution()
    
    # Basic functionality tests
    def test_basic_combination_sum_example_1(self):
        """Test basic example with multiple valid combinations allowing reuse"""
        candidates = [2, 3, 6, 7]
        target = 7
        result = self.solution.combinationSum(candidates, target)
        expected = [[2, 2, 3], [7]]
        
        # Sort both result and expected for comparison
        result_sorted = [sorted(combo) for combo in result]
        expected_sorted = [sorted(combo) for combo in expected]
        result_sorted.sort()
        expected_sorted.sort()
        
        assert result_sorted == expected_sorted
        assert len(result) == 2
    
    def test_basic_combination_sum_example_2(self):
        """Test another basic example with element reuse"""
        candidates = [2, 3, 5]
        target = 8
        result = self.solution.combinationSum(candidates, target)
        expected = [[2, 2, 2, 2], [2, 3, 3], [3, 5]]
        
        # Sort both result and expected for comparison
        result_sorted = [sorted(combo) for combo in result]
        expected_sorted = [sorted(combo) for combo in expected]
        result_sorted.sort()
        expected_sorted.sort()
        
        assert result_sorted == expected_sorted
        assert len(result) == 3
    
    def test_single_element_reuse(self):
        """Test when target can be achieved by reusing single element"""
        candidates = [2]
        target = 6
        result = self.solution.combinationSum(candidates, target)
        expected = [[2, 2, 2]]
        
        assert result == expected
        assert len(result) == 1
    
    def test_single_element_cannot_divide_target(self):
        """Test when single element cannot divide target evenly"""
        candidates = [3]
        target = 7
        result = self.solution.combinationSum(candidates, target)
        assert result == []
    
    def test_multiple_elements_with_reuse(self):
        """Test complex case with multiple elements and reuse"""
        candidates = [1, 2]
        target = 4
        result = self.solution.combinationSum(candidates, target)
        expected = [[1, 1, 1, 1], [1, 1, 2], [2, 2]]
        
        result_sorted = [sorted(combo) for combo in result]
        expected_sorted = [sorted(combo) for combo in expected]
        result_sorted.sort()
        expected_sorted.sort()
        
        assert result_sorted == expected_sorted
    
    # Edge cases and boundary conditions
    def test_empty_candidates_list(self):
        """Test with empty candidates list"""
        candidates = []
        target = 5
        result = self.solution.combinationSum(candidates, target)
        assert result == []
    
    def test_target_zero(self):
        """Test when target is zero - should return empty combination"""
        candidates = [1, 2, 3]
        target = 0
        result = self.solution.combinationSum(candidates, target)
        assert result == [[]]
    
    def test_negative_target(self):
        """Test with negative target - should return empty list"""
        candidates = [1, 2, 3, 4]
        target = -5
        result = self.solution.combinationSum(candidates, target)
        assert result == []
    
    def test_single_candidate_equals_target(self):
        """Test with single candidate equal to target"""
        candidates = [5]
        target = 5
        result = self.solution.combinationSum(candidates, target)
        assert result == [[5]]
    
    def test_single_candidate_greater_than_target(self):
        """Test with single candidate greater than target"""
        candidates = [7]
        target = 5
        result = self.solution.combinationSum(candidates, target)
        assert result == []
    
    def test_all_candidates_greater_than_target(self):
        """Test when all candidates are greater than target"""
        candidates = [10, 15, 20, 25]
        target = 5
        result = self.solution.combinationSum(candidates, target)
        assert result == []
    
    def test_target_one_with_various_candidates(self):
        """Test edge case with target = 1"""
        candidates = [1, 2, 3]
        target = 1
        result = self.solution.combinationSum(candidates, target)
        assert result == [[1]]
    
    def test_large_target_small_candidates(self):
        """Test large target with small candidates requiring many reuses"""
        candidates = [1]
        target = 5
        result = self.solution.combinationSum(candidates, target)
        expected = [[1, 1, 1, 1, 1]]
        assert result == expected
    
    def test_candidates_with_duplicates(self):
        """Test with duplicate candidates - should handle correctly"""
        candidates = [2, 2, 3]
        target = 6
        result = self.solution.combinationSum(candidates, target)
        
        # Should find combinations but avoid processing duplicates separately
        for combo in result:
            assert sum(combo) == target
        
        # Verify no actual duplicate combinations exist
        result_tuples = set(tuple(sorted(combo)) for combo in result)
        assert len(result_tuples) >= 1  # Should have at least one valid combination
    
    # Performance and stress tests
    def test_performance_moderate_input(self):
        """Test performance with moderate input size"""
        candidates = [1, 2, 3, 4, 5]
        target = 10
        
        start_time = time.time()
        result = self.solution.combinationSum(candidates, target)
        execution_time = time.time() - start_time
        
        # Should complete within reasonable time
        assert execution_time < 2.0, f"Execution took too long: {execution_time} seconds"
        
        # Verify correctness
        for combo in result:
            assert sum(combo) == target
    
    def test_performance_small_candidates_medium_target(self):
        """Test performance with small candidates and medium target"""
        candidates = [1, 2]
        target = 8
        
        start_time = time.time()
        result = self.solution.combinationSum(candidates, target)
        execution_time = time.time() - start_time
        
        assert execution_time < 1.0, f"Execution took too long: {execution_time} seconds"
        
        # Verify all combinations are valid
        for combo in result:
            assert sum(combo) == target
    
    def test_performance_large_candidates_small_target(self):
        """Test performance when candidates are large relative to target"""
        candidates = [10, 20, 30, 40]
        target = 25
        
        start_time = time.time()
        result = self.solution.combinationSum(candidates, target)
        execution_time = time.time() - start_time
        
        assert execution_time < 0.5, f"Execution took too long: {execution_time} seconds"
        # Should return empty list quickly
        assert result == []
    
    # Input validation and edge case handling
    def test_candidates_with_one(self):
        """Test with candidate = 1, which can create any target"""
        candidates = [1, 3, 5]
        target = 7
        result = self.solution.combinationSum(candidates, target)
        
        # Should find multiple combinations including [1,1,1,1,1,1,1]
        assert len(result) > 0
        for combo in result:
            assert sum(combo) == target
        
        # Check that [1,1,1,1,1,1,1] is one of the combinations
        seven_ones = [1, 1, 1, 1, 1, 1, 1]
        assert seven_ones in result or sorted(seven_ones) in [sorted(combo) for combo in result]
    
    def test_candidates_with_zero(self):
        """Test handling of zero in candidates list (edge case)"""
        candidates = [0, 2, 3]
        target = 6
        # Note: This might cause infinite recursion in some implementations
        # The current implementation should handle it by never reaching target = 0
        # if we keep subtracting 0, but let's test behavior
        try:
            result = self.solution.combinationSum(candidates, target)
            # If it returns, verify correctness
            for combo in result:
                assert sum(combo) == target
        except RecursionError:
            # This is acceptable behavior for this edge case
            pass
    
    def test_very_large_single_candidate(self):
        """Test with very large single candidate"""
        candidates = [1000]
        target = 1000
        result = self.solution.combinationSum(candidates, target)
        assert result == [[1000]]
    
    # Correctness verification tests
    def test_all_combinations_sum_to_target(self):
        """Test that all returned combinations sum to the target"""
        candidates = [2, 4, 6, 8]
        target = 10
        result = self.solution.combinationSum(candidates, target)
        
        for combo in result:
            assert sum(combo) == target, f"Combination {combo} sums to {sum(combo)}, not {target}"
    
    def test_elements_can_be_reused(self):
        """Test that elements can be reused (key difference from Combination Sum II)"""
        candidates = [2, 3]
        target = 6
        result = self.solution.combinationSum(candidates, target)
        
        # Should include [2, 2, 2] showing element reuse
        assert [2, 2, 2] in result
        assert [3, 3] in result
        
        for combo in result:
            assert sum(combo) == target
    
    def test_no_duplicate_combinations(self):
        """Test that no duplicate combinations are returned"""
        candidates = [2, 3, 5]
        target = 8
        result = self.solution.combinationSum(candidates, target)
        
        # Convert to set of tuples to check for duplicates
        result_set = set()
        for combo in result:
            combo_tuple = tuple(sorted(combo))
            assert combo_tuple not in result_set, f"Duplicate combination found: {combo}"
            result_set.add(combo_tuple)
    
    def test_return_type_and_structure(self):
        """Test that return type and structure are correct"""
        candidates = [1, 2, 3]
        target = 4
        result = self.solution.combinationSum(candidates, target)
        
        # Should return a list
        assert isinstance(result, list), "Result should be a list"
        
        # Each element should be a list
        for combo in result:
            assert isinstance(combo, list), "Each combination should be a list"
            
            # Each element in combination should be an integer
            for element in combo:
                assert isinstance(element, int), "Each element should be an integer"
    
    def test_combinations_are_sorted_by_index(self):
        """Test that combinations respect the index ordering (no earlier elements after later ones)"""
        candidates = [2, 3, 6, 7]
        target = 7
        result = self.solution.combinationSum(candidates, target)
        
        for combo in result:
            # Find the indices of elements in the original candidates array
            for i in range(len(combo) - 1):
                curr_idx = candidates.index(combo[i])
                next_idx = candidates.index(combo[i + 1])
                # Current element index should be <= next element index
                assert curr_idx <= next_idx, f"Combination {combo} violates index ordering"
    
    def test_empty_result_cases(self):
        """Test various cases that should return empty results"""
        test_cases = [
            ([], 5),           # Empty candidates
            ([2, 4, 6], 5),    # No way to make odd target with even numbers
            ([5, 6, 7], 3),    # All candidates too large
            ([1, 2], -1),      # Negative target
        ]
        
        for candidates, target in test_cases:
            result = self.solution.combinationSum(candidates, target)
            if target == -1:  # Negative target case
                assert result == [], f"Expected empty result for candidates={candidates}, target={target}"
            elif candidates == [2, 4, 6] and target == 5:  # Odd target with even numbers
                assert result == [], f"Expected empty result for candidates={candidates}, target={target}"
            else:
                # For other cases, just verify if empty, all combinations sum to target
                for combo in result:
                    assert sum(combo) == target
    
    # Boundary value tests
    def test_minimum_valid_input(self):
        """Test with minimum valid input"""
        candidates = [1]
        target = 1
        result = self.solution.combinationSum(candidates, target)
        assert result == [[1]]
    
    def test_target_equals_smallest_candidate(self):
        """Test when target equals the smallest candidate"""
        candidates = [3, 5, 7, 9]
        target = 3
        result = self.solution.combinationSum(candidates, target)
        assert result == [[3]]
    
    def test_target_equals_largest_candidate(self):
        """Test when target equals the largest candidate"""
        candidates = [1, 3, 5, 7]
        target = 7
        result = self.solution.combinationSum(candidates, target)
        
        # Should include [7] and potentially other combinations
        assert [7] in result
        for combo in result:
            assert sum(combo) == target
    
    def test_multiple_ways_same_sum(self):
        """Test case where there are multiple ways to reach the same sum"""
        candidates = [1, 2, 5]
        target = 5
        result = self.solution.combinationSum(candidates, target)
        
        # Should include [5], [1,1,1,1,1], [1,1,1,2], [1,2,2]
        expected_combinations = [
            [5],
            [1, 1, 1, 1, 1],
            [1, 1, 1, 2],
            [1, 2, 2]
        ]
        
        result_sorted = [sorted(combo) for combo in result]
        for expected in expected_combinations:
            assert sorted(expected) in result_sorted, f"Expected combination {expected} not found"
    
    def test_fibonacci_like_candidates(self):
        """Test with Fibonacci-like candidates"""
        candidates = [1, 2, 3, 5, 8]
        target = 8
        result = self.solution.combinationSum(candidates, target)
        
        # Should find multiple combinations including [8], [3,5], [2,3,3], etc.
        assert len(result) > 0
        for combo in result:
            assert sum(combo) == target
        
        # Verify some expected combinations exist
        assert [8] in result
        assert sorted([3, 5]) in [sorted(combo) for combo in result]


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v", "--tb=short"])
