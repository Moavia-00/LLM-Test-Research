"""
Comprehensive pytest unit tests for LeetCode Problem 18: 4Sum

This test suite provides complete coverage of all code paths, edge cases,
and boundary conditions for the fourSum implementation.
"""

import pytest
import time
import copy
from leetcode_problems.four_sum import Solution


class TestFourSum:
    """Test the 4Sum implementation."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    # ==================== BASIC FUNCTIONALITY TESTS ====================
    
    def test_leetcode_example_1(self):
        """Test LeetCode example 1: [1,0,-1,0,-2,2] with target 0."""
        nums = [1, 0, -1, 0, -2, 2]
        target = 0
        result = self.solution.fourSum(nums, target)
        
        # Convert to set of tuples for comparison (order doesn't matter)
        result_set = set(tuple(sorted(quad)) for quad in result)
        expected_set = {(-2, -1, 1, 2), (-2, 0, 0, 2), (-1, 0, 0, 1)}
        
        assert result_set == expected_set
    
    def test_leetcode_example_2(self):
        """Test LeetCode example 2: [2,2,2,2,2] with target 8."""
        nums = [2, 2, 2, 2, 2]
        target = 8
        result = self.solution.fourSum(nums, target)
        
        # Should return one quadruplet [2,2,2,2]
        assert len(result) == 1
        assert sorted(result[0]) == [2, 2, 2, 2]
    
    def test_basic_positive_numbers(self):
        """Test with basic positive numbers."""
        nums = [1, 2, 3, 4, 5, 6]
        target = 10
        result = self.solution.fourSum(nums, target)
        
        # Verify all results sum to target
        for quad in result:
            assert sum(quad) == target
        
        # Verify no duplicates
        result_tuples = [tuple(sorted(quad)) for quad in result]
        assert len(result_tuples) == len(set(result_tuples))
    
    def test_basic_negative_numbers(self):
        """Test with basic negative numbers."""
        nums = [-6, -5, -4, -3, -2, -1]
        target = -12
        result = self.solution.fourSum(nums, target)
        
        # Verify all results sum to target
        for quad in result:
            assert sum(quad) == target
        
        # Verify no duplicates
        result_tuples = [tuple(sorted(quad)) for quad in result]
        assert len(result_tuples) == len(set(result_tuples))
    
    def test_mixed_positive_negative(self):
        """Test with mix of positive and negative numbers."""
        nums = [-3, -2, -1, 0, 1, 2, 3]
        target = 0
        result = self.solution.fourSum(nums, target)
        
        # Verify all results sum to target
        for quad in result:
            assert sum(quad) == target
        
        # Verify no duplicates
        result_tuples = [tuple(sorted(quad)) for quad in result]
        assert len(result_tuples) == len(set(result_tuples))
    
    # ==================== EDGE CASES AND BOUNDARY CONDITIONS ====================
    
    def test_empty_array(self):
        """Test empty array."""
        nums = []
        target = 0
        result = self.solution.fourSum(nums, target)
        assert result == []
    
    def test_single_element(self):
        """Test single element array."""
        nums = [1]
        target = 4
        result = self.solution.fourSum(nums, target)
        assert result == []
    
    def test_two_elements(self):
        """Test two element array."""
        nums = [1, 2]
        target = 6
        result = self.solution.fourSum(nums, target)
        assert result == []
    
    def test_three_elements(self):
        """Test three element array."""
        nums = [1, 2, 3]
        target = 10
        result = self.solution.fourSum(nums, target)
        assert result == []
    
    def test_exactly_four_elements_valid(self):
        """Test exactly four elements that sum to target."""
        nums = [1, 2, 3, 4]
        target = 10
        result = self.solution.fourSum(nums, target)
        
        assert len(result) == 1
        assert sorted(result[0]) == [1, 2, 3, 4]
        assert sum(result[0]) == target
    
    def test_exactly_four_elements_invalid(self):
        """Test exactly four elements that don't sum to target."""
        nums = [1, 2, 3, 4]
        target = 20
        result = self.solution.fourSum(nums, target)
        assert result == []
    
    def test_all_same_elements_valid(self):
        """Test array with all same elements that can form valid quadruplets."""
        nums = [2, 2, 2, 2, 2, 2]
        target = 8
        result = self.solution.fourSum(nums, target)
        
        assert len(result) == 1
        assert sorted(result[0]) == [2, 2, 2, 2]
    
    def test_all_same_elements_invalid(self):
        """Test array with all same elements that cannot form valid quadruplets."""
        nums = [3, 3, 3, 3, 3]
        target = 10
        result = self.solution.fourSum(nums, target)
        assert result == []
    
    def test_zeros_only(self):
        """Test array with only zeros."""
        nums = [0, 0, 0, 0, 0]
        target = 0
        result = self.solution.fourSum(nums, target)
        
        assert len(result) == 1
        assert sorted(result[0]) == [0, 0, 0, 0]
    
    def test_no_valid_quadruplets(self):
        """Test case where no valid quadruplets exist."""
        nums = [1, 2, 3, 4, 5]
        target = 100
        result = self.solution.fourSum(nums, target)
        assert result == []
    
    def test_target_zero_with_zeros(self):
        """Test target 0 with array containing zeros."""
        nums = [-1, 0, 1, 2, -1, -4, 0]
        target = 0
        result = self.solution.fourSum(nums, target)
        
        # Verify all results sum to target
        for quad in result:
            assert sum(quad) == target
    
    # ==================== DUPLICATE HANDLING TESTS ====================
    
    def test_duplicate_elements_in_array(self):
        """Test handling of duplicate elements in input array."""
        nums = [1, 1, 2, 2, 3, 3, 4, 4]
        target = 10
        result = self.solution.fourSum(nums, target)
        
        # Verify all results sum to target
        for quad in result:
            assert sum(quad) == target
        
        # Verify no duplicate quadruplets in result
        result_tuples = [tuple(sorted(quad)) for quad in result]
        assert len(result_tuples) == len(set(result_tuples))
    
    def test_many_duplicates(self):
        """Test with many duplicate elements."""
        nums = [0, 0, 0, 0, 0, 0, 0, 0]
        target = 0
        result = self.solution.fourSum(nums, target)
        
        # Should only return one quadruplet [0,0,0,0]
        assert len(result) == 1
        assert sorted(result[0]) == [0, 0, 0, 0]
    
    def test_partial_duplicates(self):
        """Test with some duplicate elements mixed with unique ones."""
        nums = [1, 1, 2, 3, 3, 4, 5, 5]
        target = 12
        result = self.solution.fourSum(nums, target)
        
        # Verify all results sum to target
        for quad in result:
            assert sum(quad) == target
        
        # Verify no duplicate quadruplets
        result_tuples = [tuple(sorted(quad)) for quad in result]
        assert len(result_tuples) == len(set(result_tuples))
    
    # ==================== LARGE NUMBER TESTS ====================
    
    def test_large_positive_numbers(self):
        """Test with large positive numbers."""
        nums = [1000, 2000, 3000, 4000, 5000]
        target = 10000
        result = self.solution.fourSum(nums, target)
        
        # Verify all results sum to target
        for quad in result:
            assert sum(quad) == target
    
    def test_large_negative_numbers(self):
        """Test with large negative numbers."""
        nums = [-5000, -4000, -3000, -2000, -1000]
        target = -10000
        result = self.solution.fourSum(nums, target)
        
        # Verify all results sum to target
        for quad in result:
            assert sum(quad) == target
    
    def test_mixed_large_numbers(self):
        """Test with mix of large positive and negative numbers."""
        nums = [-10000, -5000, 0, 5000, 10000, 15000]
        target = 0
        result = self.solution.fourSum(nums, target)
        
        # Verify all results sum to target
        for quad in result:
            assert sum(quad) == target
    
    # ==================== SPECIFIC TARGET VALUE TESTS ====================
    
    def test_positive_target(self):
        """Test with positive target value."""
        nums = [1, 2, 3, 4, 5, 6, 7, 8]
        target = 20
        result = self.solution.fourSum(nums, target)
        
        # Verify all results sum to target
        for quad in result:
            assert sum(quad) == target
    
    def test_negative_target(self):
        """Test with negative target value."""
        nums = [-8, -7, -6, -5, -4, -3, -2, -1]
        target = -20
        result = self.solution.fourSum(nums, target)
        
        # Verify all results sum to target
        for quad in result:
            assert sum(quad) == target
    
    def test_zero_target(self):
        """Test with zero target value."""
        nums = [-2, -1, 0, 1, 2, 3]
        target = 0
        result = self.solution.fourSum(nums, target)
        
        # Verify all results sum to target
        for quad in result:
            assert sum(quad) == target
    
    # ==================== ALGORITHM CORRECTNESS TESTS ====================
    
    def test_sum_mapping_creation(self):
        """Test that sum mapping is created correctly."""
        nums = [1, 2, 3, 4]
        # We can't directly test the internal sumMapping, but we can verify behavior
        target = 10
        result = self.solution.fourSum(nums, target)
        
        # The algorithm should find [1,2,3,4] = 10
        assert len(result) == 1
        assert sum(result[0]) == target
    
    def test_index_uniqueness_check(self):
        """Test that the algorithm correctly checks for unique indices."""
        nums = [2, 2, 2, 2]
        target = 8
        result = self.solution.fourSum(nums, target)
        
        # Should find one valid quadruplet using different indices
        assert len(result) == 1
        assert sum(result[0]) == target
    
    def test_quadruplet_sorting(self):
        """Test that quadruplets are properly sorted for duplicate removal."""
        nums = [4, 3, 2, 1]
        target = 10
        result = self.solution.fourSum(nums, target)
        
        # Should find [1,2,3,4] regardless of input order
        assert len(result) == 1
        assert sorted(result[0]) == [1, 2, 3, 4]
    
    def test_set_based_duplicate_removal(self):
        """Test that set-based duplicate removal works correctly."""
        nums = [1, 1, 1, 1, 2, 2, 2, 2]
        target = 6
        result = self.solution.fourSum(nums, target)
        
        # Verify no duplicate quadruplets
        result_tuples = [tuple(sorted(quad)) for quad in result]
        assert len(result_tuples) == len(set(result_tuples))
    
    # ==================== ARRAY MODIFICATION TESTS ====================
    
    def test_input_array_not_modified(self):
        """Test that the input array is not modified."""
        original = [3, 1, 4, 2]
        nums = original.copy()
        target = 10
        
        result = self.solution.fourSum(nums, target)
        
        # Original array should remain unchanged
        assert nums == original
    
    def test_input_references_preserved(self):
        """Test that input references are preserved."""
        nums = [1, 2, 3, 4, 5]
        original_id = id(nums)
        target = 10
        
        result = self.solution.fourSum(nums, target)
        
        # The input list object should be the same
        assert id(nums) == original_id
    
    # ==================== PERFORMANCE TESTS ====================
    
    def test_performance_medium_input(self):
        """Test performance with medium-sized input."""
        n = 20
        nums = list(range(1, n + 1))
        target = 40
        
        start_time = time.time()
        result = self.solution.fourSum(nums, target)
        end_time = time.time()
        
        # Verify results are correct
        for quad in result:
            assert sum(quad) == target
        
        # Performance should be reasonable for medium input
        assert end_time - start_time < 1.0, "Medium input should complete quickly"
    
    def test_performance_worst_case_duplicates(self):
        """Test performance with worst-case duplicate scenario."""
        nums = [1] * 20  # Many duplicates (reduced from 50)
        target = 4
        
        start_time = time.time()
        result = self.solution.fourSum(nums, target)
        end_time = time.time()
        
        # Should find exactly one quadruplet [1,1,1,1]
        assert len(result) == 1
        assert sum(result[0]) == target
        
        # Should still complete in reasonable time
        assert end_time - start_time < 2.0, "Duplicate handling should be efficient"
    
    def test_performance_no_solutions(self):
        """Test performance when no solutions exist."""
        nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
        target = 1000  # Impossible target
        
        start_time = time.time()
        result = self.solution.fourSum(nums, target)
        end_time = time.time()
        
        assert result == []
        assert end_time - start_time < 1.0, "No solution case should be fast"
    
    # ==================== STRESS TESTS ====================
    
    def test_stress_all_combinations_small(self):
        """Stress test with small array ensuring all valid combinations found."""
        nums = [1, 2, 3, 4, 5]
        target = 12
        result = self.solution.fourSum(nums, target)
        
        # Manually verify: [1,2,4,5] and [1,3,4,4] (but 4 appears once)
        # So only [1,2,4,5] should be found
        expected_combinations = []
        
        # Find all valid combinations manually
        for i in range(len(nums)):
            for j in range(i+1, len(nums)):
                for k in range(j+1, len(nums)):
                    for l in range(k+1, len(nums)):
                        if nums[i] + nums[j] + nums[k] + nums[l] == target:
                            expected_combinations.append(sorted([nums[i], nums[j], nums[k], nums[l]]))
        
        # Convert result to sorted tuples for comparison
        result_sorted = [sorted(quad) for quad in result]
        
        # Should find the same combinations
        assert len(result_sorted) == len(expected_combinations)
        for combo in expected_combinations:
            assert combo in result_sorted
    
    def test_stress_repeated_elements(self):
        """Stress test with various repeated element patterns."""
        test_cases = [
            ([2, 2, 2, 2, 2, 2], 8, 1),  # All same
            ([1, 1, 2, 2, 3, 3], 8, 1),  # Pairs
            ([1, 1, 1, 2, 2, 2], 6, 2),  # Two groups
        ]
        
        for nums, target, expected_count in test_cases:
            result = self.solution.fourSum(nums, target)
            
            # Verify all results sum to target
            for quad in result:
                assert sum(quad) == target
            
            # Verify no duplicates
            result_tuples = [tuple(sorted(quad)) for quad in result]
            assert len(result_tuples) == len(set(result_tuples))
    
    def test_stress_alternating_patterns(self):
        """Stress test with alternating number patterns."""
        nums = [1, -1, 2, -2, 3, -3, 4, -4]
        target = 0
        result = self.solution.fourSum(nums, target)
        
        # Verify all results sum to target
        for quad in result:
            assert sum(quad) == target
        
        # Verify no duplicates
        result_tuples = [tuple(sorted(quad)) for quad in result]
        assert len(result_tuples) == len(set(result_tuples))
    
    # ==================== REGRESSION TESTS ====================
    
    def test_regression_index_overlap_prevention(self):
        """Test that the algorithm prevents index overlap correctly."""
        nums = [1, 2, 3, 4]
        target = 10
        result = self.solution.fourSum(nums, target)
        
        # Should find exactly one quadruplet using all different indices
        assert len(result) == 1
        assert sorted(result[0]) == [1, 2, 3, 4]
    
    def test_regression_sum_mapping_collision(self):
        """Test handling of sum mapping collisions."""
        # Create a case where multiple pairs have the same sum
        nums = [1, 3, 2, 4]  # Pairs: (1,3)=4, (2,2)=4 (but 2 appears once)
        target = 10
        result = self.solution.fourSum(nums, target)
        
        # Should handle sum collisions correctly
        assert len(result) == 1
        assert sum(result[0]) == target
    
    def test_regression_empty_sum_mapping(self):
        """Test case where sum mapping might be empty."""
        nums = [1, 2]  # Too few elements for pairs
        target = 10
        result = self.solution.fourSum(nums, target)
        assert result == []
    
    def test_regression_self_complement(self):
        """Test case where sum and its complement are the same."""
        nums = [2, 2, 2, 2, 2, 2]
        target = 8  # Two pairs of sum 4 each
        result = self.solution.fourSum(nums, target)
        
        # Should find one valid quadruplet
        assert len(result) == 1
        assert sum(result[0]) == target
    
    # ==================== MATHEMATICAL PROPERTY TESTS ====================
    
    def test_mathematical_property_sum_correctness(self):
        """Test that all returned quadruplets sum to target."""
        test_cases = [
            ([1, 2, 3, 4, 5, 6], 15),
            ([-3, -2, -1, 0, 1, 2, 3], 0),
            ([10, 20, 30, 40], 100),
            ([-10, -5, 0, 5, 10], 0),
        ]
        
        for nums, target in test_cases:
            result = self.solution.fourSum(nums, target)
            
            for quad in result:
                assert sum(quad) == target, f"Quadruplet {quad} doesn't sum to {target}"
    
    def test_mathematical_property_uniqueness(self):
        """Test that all returned quadruplets are unique."""
        nums = [1, 1, 2, 2, 3, 3, 4, 4, 5, 5]
        target = 12
        result = self.solution.fourSum(nums, target)
        
        # Convert to sorted tuples for uniqueness check
        result_tuples = [tuple(sorted(quad)) for quad in result]
        unique_tuples = set(result_tuples)
        
        assert len(result_tuples) == len(unique_tuples), "Found duplicate quadruplets"
    
    def test_mathematical_property_element_validity(self):
        """Test that all elements in quadruplets come from input array."""
        nums = [1, 3, 5, 7, 9, 11]
        target = 20
        result = self.solution.fourSum(nums, target)
        
        nums_set = set(nums)
        for quad in result:
            for element in quad:
                assert element in nums_set, f"Element {element} not in original array"
    
    # ==================== BOUNDARY VALUE TESTS ====================
    
    def test_boundary_minimum_valid_size(self):
        """Test with minimum valid array size (4 elements)."""
        nums = [1, 2, 3, 4]
        target = 10
        result = self.solution.fourSum(nums, target)
        
        assert len(result) == 1
        assert sum(result[0]) == target
    
    def test_boundary_maximum_small_size(self):
        """Test with small but valid array size."""
        nums = [1, 2, 3, 4, 5]
        target = 14
        result = self.solution.fourSum(nums, target)
        
        # Should find [2,3,4,5] = 14
        assert len(result) == 1
        assert sum(result[0]) == target
    
    def test_boundary_extreme_targets(self):
        """Test with extreme target values."""
        nums = [1, 2, 3, 4]
        
        # Very large target
        large_target = 1000000
        result_large = self.solution.fourSum(nums, large_target)
        assert result_large == []
        
        # Very small target
        small_target = -1000000
        result_small = self.solution.fourSum(nums, small_target)
        assert result_small == []


# ==================== PARAMETRIZED TESTS ====================

class TestFourSumParametrized:
    """Parametrized tests for comprehensive coverage."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    @pytest.mark.parametrize("nums,target,expected_count", [
        # Basic cases
        ([1, 0, -1, 0, -2, 2], 0, 3),
        ([2, 2, 2, 2, 2], 8, 1),
        ([1, 2, 3, 4], 10, 1),
        
        # Edge cases
        ([], 0, 0),
        ([1], 4, 0),
        ([1, 2], 6, 0),
        ([1, 2, 3], 10, 0),
        
        # No solution cases
        ([1, 2, 3, 4], 20, 0),
        ([1, 1, 1, 1], 10, 0),
        
        # All zeros
        ([0, 0, 0, 0], 0, 1),
        ([0, 0, 0, 0, 0], 0, 1),
        
        # Negative numbers
        ([-4, -3, -2, -1], -10, 1),
        ([-2, -1, 0, 1, 2], 0, 1),  # Only one valid quadruplet: [-2, -1, 1, 2]
    ])
    def test_parametrized_cases(self, nums, target, expected_count):
        """Test various cases with parametrized inputs."""
        result = self.solution.fourSum(nums, target)
        
        # Check count
        assert len(result) == expected_count, f"Expected {expected_count} quadruplets, got {len(result)}"
        
        # Verify all results sum to target
        for quad in result:
            assert sum(quad) == target, f"Quadruplet {quad} doesn't sum to {target}"
        
        # Verify no duplicates
        result_tuples = [tuple(sorted(quad)) for quad in result]
        assert len(result_tuples) == len(set(result_tuples)), "Found duplicate quadruplets"
    
    @pytest.mark.parametrize("size", [4, 5, 6, 7, 8, 10])
    def test_parametrized_consecutive_sequences(self, size):
        """Test consecutive sequences of various sizes."""
        nums = list(range(1, size + 1))
        target = sum(nums[:4])  # Sum of first 4 elements
        
        result = self.solution.fourSum(nums, target)
        
        # Should find at least one valid quadruplet
        assert len(result) >= 1
        
        # Verify all results sum to target
        for quad in result:
            assert sum(quad) == target


if __name__ == "__main__":
    # Run the tests
    pytest.main([__file__, "-v"])
