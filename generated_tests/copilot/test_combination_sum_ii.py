"""
Comprehensive pytest unit tests for Combination Sum II
Tests cover all code paths, edge cases, boundary conditions, and performance considerations.
"""

import pytest
import time
from leetcode_problems.combination_sum_ii import Solution


class TestCombinationSumII:
    """Test class for Combination Sum II solution"""
    
    def setup_method(self):
        """Setup method to initialize Solution instance before each test"""
        self.solution = Solution()
    
    # Basic functionality tests
    def test_basic_combination_sum_example_1(self):
        """Test basic example with multiple valid combinations"""
        candidates = [10, 1, 2, 7, 6, 1, 5]
        target = 8
        result = self.solution.combinationSum2(candidates, target)
        expected = [[1, 1, 6], [1, 2, 5], [1, 7], [2, 6]]
        
        # Sort both result and expected for comparison
        result_sorted = [sorted(combo) for combo in result]
        expected_sorted = [sorted(combo) for combo in expected]
        result_sorted.sort()
        expected_sorted.sort()
        
        assert result_sorted == expected_sorted
        assert len(result) == 4
    
    def test_basic_combination_sum_example_2(self):
        """Test another basic example with fewer combinations"""
        candidates = [2, 5, 2, 1, 2]
        target = 5
        result = self.solution.combinationSum2(candidates, target)
        expected = [[1, 2, 2], [5]]
        
        # Sort both result and expected for comparison
        result_sorted = [sorted(combo) for combo in result]
        expected_sorted = [sorted(combo) for combo in expected]
        result_sorted.sort()
        expected_sorted.sort()
        
        assert result_sorted == expected_sorted
        assert len(result) == 2
    
    def test_single_element_equals_target(self):
        """Test when a single element equals the target"""
        candidates = [1, 2, 3, 4, 5]
        target = 3
        result = self.solution.combinationSum2(candidates, target)
        expected = [[1, 2], [3]]
        
        result_sorted = [sorted(combo) for combo in result]
        expected_sorted = [sorted(combo) for combo in expected]
        result_sorted.sort()
        expected_sorted.sort()
        
        assert result_sorted == expected_sorted
    
    def test_multiple_same_elements(self):
        """Test with multiple identical elements"""
        candidates = [1, 1, 1, 1]
        target = 2
        result = self.solution.combinationSum2(candidates, target)
        expected = [[1, 1]]
        
        assert result == expected
        assert len(result) == 1
    
    # Edge cases and boundary conditions
    def test_empty_candidates_list(self):
        """Test with empty candidates list"""
        candidates = []
        target = 5
        result = self.solution.combinationSum2(candidates, target)
        assert result == []
    
    def test_target_zero(self):
        """Test when target is zero - should return empty combination"""
        candidates = [1, 2, 3]
        target = 0
        result = self.solution.combinationSum2(candidates, target)
        assert result == [[]]
    
    def test_negative_target(self):
        """Test with negative target - should return empty list"""
        candidates = [1, 2, 3, 4]
        target = -5
        result = self.solution.combinationSum2(candidates, target)
        assert result == []
    
    def test_target_larger_than_sum_of_all_candidates(self):
        """Test when target is larger than sum of all candidates"""
        candidates = [1, 2, 3]
        target = 10
        result = self.solution.combinationSum2(candidates, target)
        assert result == []
    
    def test_single_candidate_less_than_target(self):
        """Test with single candidate less than target"""
        candidates = [3]
        target = 5
        result = self.solution.combinationSum2(candidates, target)
        assert result == []
    
    def test_single_candidate_equals_target(self):
        """Test with single candidate equal to target"""
        candidates = [5]
        target = 5
        result = self.solution.combinationSum2(candidates, target)
        assert result == [[5]]
    
    def test_single_candidate_greater_than_target(self):
        """Test with single candidate greater than target"""
        candidates = [7]
        target = 5
        result = self.solution.combinationSum2(candidates, target)
        assert result == []
    
    def test_all_candidates_greater_than_target(self):
        """Test when all candidates are greater than target"""
        candidates = [10, 15, 20, 25]
        target = 5
        result = self.solution.combinationSum2(candidates, target)
        assert result == []
    
    def test_duplicate_elements_different_combinations(self):
        """Test with duplicates that create different valid combinations"""
        candidates = [4, 4, 2, 1, 4, 2, 2, 1, 1]
        target = 6
        result = self.solution.combinationSum2(candidates, target)
        
        # Verify no duplicate combinations exist
        result_tuples = set(tuple(sorted(combo)) for combo in result)
        assert len(result_tuples) == len(result), "Duplicate combinations found"
        
        # Verify all combinations sum to target
        for combo in result:
            assert sum(combo) == target, f"Combination {combo} doesn't sum to {target}"
    
    def test_large_target_with_small_numbers(self):
        """Test with large target and small candidate numbers"""
        candidates = [1, 1, 1, 1, 2, 2]
        target = 4
        result = self.solution.combinationSum2(candidates, target)
        
        # Verify all combinations sum to target
        for combo in result:
            assert sum(combo) == target
        
        # Verify no duplicates
        result_tuples = set(tuple(sorted(combo)) for combo in result)
        assert len(result_tuples) == len(result)
    
    def test_sorted_vs_unsorted_candidates(self):
        """Test that unsorted input produces same result as sorted"""
        candidates_unsorted = [7, 1, 10, 2, 6, 1, 5]
        candidates_sorted = [1, 1, 2, 5, 6, 7, 10]
        target = 8
        
        result_unsorted = self.solution.combinationSum2(candidates_unsorted, target)
        result_sorted = self.solution.combinationSum2(candidates_sorted, target)
        
        # Sort results for comparison
        result_unsorted_normalized = [sorted(combo) for combo in result_unsorted]
        result_sorted_normalized = [sorted(combo) for combo in result_sorted]
        result_unsorted_normalized.sort()
        result_sorted_normalized.sort()
        
        assert result_unsorted_normalized == result_sorted_normalized
    
    # Performance and stress tests
    def test_performance_large_input(self):
        """Test performance with larger input while ensuring reasonable execution time"""
        candidates = [1, 2, 3, 4, 5, 6, 7, 8] * 2  # 16 elements with duplicates
        target = 10
        
        start_time = time.time()
        result = self.solution.combinationSum2(candidates, target)
        execution_time = time.time() - start_time
        
        # Should complete within reasonable time (adjust threshold as needed)
        assert execution_time < 2.0, f"Execution took too long: {execution_time} seconds"
        
        # Verify correctness
        for combo in result:
            assert sum(combo) == target
        
        # Verify no duplicates
        result_tuples = set(tuple(sorted(combo)) for combo in result)
        assert len(result_tuples) == len(result)
    
    def test_performance_many_duplicates(self):
        """Test performance with many duplicate elements"""
        candidates = [2] * 10 + [1] * 5
        target = 6
        
        start_time = time.time()
        result = self.solution.combinationSum2(candidates, target)
        execution_time = time.time() - start_time
        
        assert execution_time < 1.0, f"Execution took too long: {execution_time} seconds"
        
        # Verify results
        for combo in result:
            assert sum(combo) == target
    
    # Input validation and error handling
    def test_candidates_with_zero(self):
        """Test handling of zero in candidates list"""
        candidates = [0, 1, 2, 3]
        target = 3
        result = self.solution.combinationSum2(candidates, target)
        
        # Should handle zero correctly
        for combo in result:
            assert sum(combo) == target
    
    def test_candidates_with_negative_numbers(self):
        """Test handling of negative numbers in candidates"""
        candidates = [-1, 2, 3, 4]
        target = 3
        result = self.solution.combinationSum2(candidates, target)
        
        # Verify all results sum to target
        for combo in result:
            assert sum(combo) == target
    
    def test_maximum_single_element(self):
        """Test with maximum reasonable single element"""
        candidates = [1000]
        target = 1000
        result = self.solution.combinationSum2(candidates, target)
        assert result == [[1000]]
    
    # Correctness verification tests
    def test_no_duplicate_combinations_complex(self):
        """Test that no duplicate combinations are returned in complex case"""
        candidates = [1, 1, 2, 2, 3, 3]
        target = 6
        result = self.solution.combinationSum2(candidates, target)
        
        # Convert to set of tuples to check for duplicates
        result_set = set()
        for combo in result:
            combo_tuple = tuple(sorted(combo))
            assert combo_tuple not in result_set, f"Duplicate combination found: {combo}"
            result_set.add(combo_tuple)
    
    def test_all_combinations_sum_to_target(self):
        """Test that all returned combinations sum to the target"""
        candidates = [2, 3, 6, 7]
        target = 7
        result = self.solution.combinationSum2(candidates, target)
        
        for combo in result:
            assert sum(combo) == target, f"Combination {combo} sums to {sum(combo)}, not {target}"
    
    def test_elements_used_at_most_once(self):
        """Test that each element from candidates is used at most once"""
        candidates = [1, 2, 3, 4, 5]
        target = 6
        result = self.solution.combinationSum2(candidates, target)
        
        for combo in result:
            # Count occurrences of each element in the combination
            from collections import Counter
            combo_count = Counter(combo)
            candidates_count = Counter(candidates)
            
            # Each element in combo should not exceed its count in candidates
            for element, count in combo_count.items():
                assert count <= candidates_count[element], \
                    f"Element {element} used {count} times, but only {candidates_count[element]} available"
    
    def test_return_type_and_structure(self):
        """Test that return type and structure are correct"""
        candidates = [1, 2, 3]
        target = 3
        result = self.solution.combinationSum2(candidates, target)
        
        # Should return a list
        assert isinstance(result, list), "Result should be a list"
        
        # Each element should be a list
        for combo in result:
            assert isinstance(combo, list), "Each combination should be a list"
            
            # Each element in combination should be an integer
            for element in combo:
                assert isinstance(element, int), "Each element should be an integer"
    
    def test_empty_result_cases(self):
        """Test various cases that should return empty results"""
        test_cases = [
            ([], 5),           # Empty candidates
            ([1, 2, 3], 10),   # Target too large
            ([5, 6, 7], 3),    # All candidates too large
            ([1, 2], -1),      # Negative target
        ]
        
        for candidates, target in test_cases:
            result = self.solution.combinationSum2(candidates, target)
            assert result == [], f"Expected empty result for candidates={candidates}, target={target}"
    
    # Boundary value tests
    def test_minimum_valid_input(self):
        """Test with minimum valid input"""
        candidates = [1]
        target = 1
        result = self.solution.combinationSum2(candidates, target)
        assert result == [[1]]
    
    def test_target_equals_smallest_candidate(self):
        """Test when target equals the smallest candidate"""
        candidates = [3, 5, 7, 9]
        target = 3
        result = self.solution.combinationSum2(candidates, target)
        assert result == [[3]]
    
    def test_target_equals_largest_candidate(self):
        """Test when target equals the largest candidate"""
        candidates = [1, 3, 5, 7]
        target = 7
        result = self.solution.combinationSum2(candidates, target)
        
        # Should include [7] and potentially other combinations
        assert [7] in result
        for combo in result:
            assert sum(combo) == target


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v", "--tb=short"])
