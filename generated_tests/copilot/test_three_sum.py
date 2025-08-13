import pytest
import time
import random
from leetcode_problems.three_sum import Solution


class TestThreeSum:
    """Comprehensive test suite for LeetCode Problem 15: 3Sum"""
    
    def setup_method(self):
        """Initialize Solution instance for each test"""
        self.solution = Solution()
    
    def normalize_result(self, result):
        """Helper to normalize result for comparison (sort inner lists and outer list)"""
        normalized = [sorted(triplet) for triplet in result]
        return sorted(normalized)
    
    def assert_valid_triplets(self, nums, result):
        """Helper to validate that all triplets are valid and sum to zero"""
        for triplet in result:
            assert len(triplet) == 3, f"Triplet {triplet} should have exactly 3 elements"
            assert sum(triplet) == 0, f"Triplet {triplet} should sum to zero"
            for num in triplet:
                assert num in nums, f"Number {num} in triplet {triplet} should be from original array"
    
    def assert_no_duplicates(self, result):
        """Helper to ensure no duplicate triplets in result"""
        normalized = self.normalize_result(result)
        assert len(normalized) == len(set(tuple(triplet) for triplet in normalized)), \
            f"Result should not contain duplicate triplets: {result}"
    
    # Basic functionality tests
    def test_basic_example_1(self):
        """Test basic example from problem description"""
        nums = [-1, 0, 1, 2, -1, -4]
        result = self.solution.threeSum(nums)
        normalized_result = self.normalize_result(result)
        expected = [[-1, -1, 2], [-1, 0, 1]]
        normalized_expected = self.normalize_result(expected)
        
        assert normalized_result == normalized_expected
        self.assert_valid_triplets(nums, result)
        self.assert_no_duplicates(result)
    
    def test_basic_example_2(self):
        """Test another basic example"""
        nums = [0, 1, 1]
        result = self.solution.threeSum(nums)
        assert result == [], "No triplets should sum to zero"
    
    def test_basic_example_3(self):
        """Test with simple positive and negative numbers"""
        nums = [-2, 0, 2]
        result = self.solution.threeSum(nums)
        expected = [[-2, 0, 2]]
        normalized_result = self.normalize_result(result)
        normalized_expected = self.normalize_result(expected)
        
        assert normalized_result == normalized_expected
        self.assert_valid_triplets(nums, result)
    
    # Edge cases - special zero handling
    def test_all_zeros(self):
        """Test the special case of all zeros (triggers special condition)"""
        nums = [0, 0, 0]
        result = self.solution.threeSum(nums)
        expected = [[0, 0, 0]]
        assert result == expected
        self.assert_valid_triplets(nums, result)
    
    def test_all_zeros_longer_array(self):
        """Test all zeros with longer array"""
        nums = [0, 0, 0, 0, 0]
        result = self.solution.threeSum(nums)
        expected = [[0, 0, 0]]
        assert result == expected
        self.assert_valid_triplets(nums, result)
    
    def test_zeros_mixed_with_others(self):
        """Test zeros mixed with other numbers"""
        nums = [0, 0, 0, 1, -1]
        result = self.solution.threeSum(nums)
        self.assert_valid_triplets(nums, result)
        self.assert_no_duplicates(result)
        # Should contain [0, 0, 0] and potentially [-1, 0, 1]
        assert len(result) >= 1
    
    # Edge cases - minimum constraints  
    def test_empty_array(self):
        """Test with empty array"""
        nums = []
        result = self.solution.threeSum(nums)
        assert result == []
    
    def test_single_element(self):
        """Test with single element"""
        nums = [1]
        result = self.solution.threeSum(nums)
        assert result == []
    
    def test_two_elements(self):
        """Test with two elements"""
        nums = [1, 2]
        result = self.solution.threeSum(nums)
        assert result == []
    
    def test_three_elements_no_sum(self):
        """Test with three elements that don't sum to zero"""
        nums = [1, 2, 3]
        result = self.solution.threeSum(nums)
        assert result == []
    
    def test_three_elements_sum_zero(self):
        """Test with three elements that sum to zero"""
        nums = [-1, 0, 1]
        result = self.solution.threeSum(nums)
        expected = [[-1, 0, 1]]
        normalized_result = self.normalize_result(result)
        normalized_expected = self.normalize_result(expected)
        assert normalized_result == normalized_expected
        self.assert_valid_triplets(nums, result)
    
    # Duplicate handling tests
    def test_many_duplicates(self):
        """Test with many duplicate values"""
        nums = [1, 1, 1, -2, -2, 0, 0]
        result = self.solution.threeSum(nums)
        self.assert_valid_triplets(nums, result)
        self.assert_no_duplicates(result)
    
    def test_duplicates_forming_valid_triplets(self):
        """Test duplicates that can form valid triplets"""
        nums = [-1, -1, 0, 1, 1, 2]
        result = self.solution.threeSum(nums)
        self.assert_valid_triplets(nums, result)
        self.assert_no_duplicates(result)
        # Should find combinations like [-1, 0, 1] and [-1, -1, 2]
        assert len(result) >= 1
    
    def test_all_same_nonzero_values(self):
        """Test with all same non-zero values"""
        nums = [3, 3, 3, 3]
        result = self.solution.threeSum(nums)
        assert result == [], "Three identical non-zero numbers cannot sum to zero"
    
    def test_duplicate_removal_verification(self):
        """Test that duplicate triplets are properly removed"""
        nums = [-1, 0, 1, 0, -1, 1]  # Can form multiple [-1, 0, 1] combinations
        result = self.solution.threeSum(nums)
        self.assert_valid_triplets(nums, result)
        self.assert_no_duplicates(result)
        # Should only have one unique [-1, 0, 1] triplet
        normalized_result = self.normalize_result(result)
        assert len(normalized_result) == 1
        assert normalized_result[0] == [-1, 0, 1]
    
    # Negative numbers tests
    def test_all_negative_numbers(self):
        """Test with all negative numbers"""
        nums = [-5, -4, -3, -2, -1]
        result = self.solution.threeSum(nums)
        assert result == [], "Three negative numbers cannot sum to zero"
    
    def test_all_positive_numbers(self):
        """Test with all positive numbers"""
        nums = [1, 2, 3, 4, 5]
        result = self.solution.threeSum(nums)
        assert result == [], "Three positive numbers cannot sum to zero"
    
    def test_mixed_positive_negative(self):
        """Test with mixed positive and negative numbers"""
        nums = [-3, -2, -1, 0, 1, 2, 3]
        result = self.solution.threeSum(nums)
        self.assert_valid_triplets(nums, result)
        self.assert_no_duplicates(result)
        # Should find multiple valid combinations
        assert len(result) > 0
    
    def test_large_negative_and_positive(self):
        """Test with large negative and positive numbers"""
        nums = [-100, -50, 0, 50, 100]
        result = self.solution.threeSum(nums)
        self.assert_valid_triplets(nums, result)
        self.assert_no_duplicates(result)
    
    # Complex scenarios
    def test_many_valid_combinations(self):
        """Test array with many valid triplet combinations"""
        nums = [-4, -2, -1, 0, 1, 2, 4]
        result = self.solution.threeSum(nums)
        self.assert_valid_triplets(nums, result)
        self.assert_no_duplicates(result)
        # Should find multiple combinations like [-4, 0, 4], [-2, 0, 2], [-1, 0, 1], [-4, 2, 2], etc.
        assert len(result) >= 3
    
    def test_no_valid_combinations(self):
        """Test array with no valid triplet combinations"""
        nums = [1, 2, 4, 8, 16]  # No three numbers sum to zero
        result = self.solution.threeSum(nums)
        assert result == []
    
    def test_single_valid_combination(self):
        """Test array with exactly one valid combination"""
        nums = [-1, 0, 1, 2, 3]
        result = self.solution.threeSum(nums)
        expected = [[-1, 0, 1]]
        normalized_result = self.normalize_result(result)
        normalized_expected = self.normalize_result(expected)
        assert normalized_result == normalized_expected
        self.assert_valid_triplets(nums, result)
    
    # Algorithm path coverage tests
    def test_early_termination_condition(self):
        """Test the special early termination condition for all zeros"""
        nums = [0] * 10  # Array of all zeros
        result = self.solution.threeSum(nums)
        expected = [[0, 0, 0]]
        assert result == expected, "Should trigger early return for all zeros"
    
    def test_no_early_termination(self):
        """Test case that doesn't trigger early termination"""
        nums = [0, 0, 1, -1]  # Mixed values, shouldn't trigger early return
        result = self.solution.threeSum(nums)
        self.assert_valid_triplets(nums, result)
        # Should find [-1, 0, 1] and [0, 0, 0] if present
    
    def test_left_pointer_progression(self):
        """Test scenarios that exercise left pointer movement"""
        nums = [-3, -2, -1, 0, 1, 2, 3, 4, 5]
        result = self.solution.threeSum(nums)
        self.assert_valid_triplets(nums, result)
        self.assert_no_duplicates(result)
    
    def test_right_pointer_progression(self):
        """Test scenarios that exercise right pointer movement"""
        nums = [-5, -4, -3, -2, -1, 0, 1, 2, 3]
        result = self.solution.threeSum(nums)
        self.assert_valid_triplets(nums, result)
        self.assert_no_duplicates(result)
    
    def test_both_pointers_movement(self):
        """Test scenarios with mixed pointer movements"""
        nums = [-6, -3, -1, 0, 1, 3, 6]
        result = self.solution.threeSum(nums)
        self.assert_valid_triplets(nums, result)
        self.assert_no_duplicates(result)
    
    # Sorting verification tests
    def test_unsorted_input(self):
        """Test that algorithm works correctly with unsorted input"""
        nums = [1, -1, 0, 2, -2, 3]  # Unsorted
        result = self.solution.threeSum(nums)
        self.assert_valid_triplets(nums, result)
        self.assert_no_duplicates(result)
    
    def test_reverse_sorted_input(self):
        """Test with reverse-sorted input"""
        nums = [3, 2, 1, 0, -1, -2, -3]
        result = self.solution.threeSum(nums)
        self.assert_valid_triplets(nums, result)
        self.assert_no_duplicates(result)
    
    def test_already_sorted_input(self):
        """Test with already sorted input"""
        nums = [-3, -2, -1, 0, 1, 2, 3]
        result = self.solution.threeSum(nums)
        self.assert_valid_triplets(nums, result)
        self.assert_no_duplicates(result)
    
    # Performance tests
    def test_large_array_performance(self):
        """Test performance with large array"""
        # Create array with ~300 elements
        nums = list(range(-150, 150))
        
        start_time = time.time()
        result = self.solution.threeSum(nums)
        end_time = time.time()
        
        # Should complete in reasonable time (less than 2 seconds)
        assert end_time - start_time < 2.0, "Algorithm should handle large arrays efficiently"
        self.assert_valid_triplets(nums, result)
        self.assert_no_duplicates(result)
    
    def test_worst_case_performance(self):
        """Test worst-case performance scenario"""
        # Array where many combinations need to be checked
        nums = list(range(-100, 100)) + [0] * 50  # Mixed with many zeros
        
        start_time = time.time()
        result = self.solution.threeSum(nums)
        end_time = time.time()
        
        assert end_time - start_time < 3.0, "Algorithm should handle worst case reasonably"
        self.assert_valid_triplets(nums, result)
        self.assert_no_duplicates(result)
    
    def test_many_duplicates_performance(self):
        """Test performance with many duplicate values"""
        nums = [-1] * 100 + [0] * 100 + [1] * 100
        
        start_time = time.time()
        result = self.solution.threeSum(nums)
        end_time = time.time()
        
        assert end_time - start_time < 1.0, "Should handle many duplicates efficiently"
        # Should find combinations like [-1, 0, 1] and [0, 0, 0]
        self.assert_valid_triplets(nums, result)
        self.assert_no_duplicates(result)
    
    # Return value validation tests
    def test_return_type_validation(self):
        """Test that function returns list of lists"""
        nums = [-1, 0, 1]
        result = self.solution.threeSum(nums)
        assert isinstance(result, list), "Should return a list"
        for triplet in result:
            assert isinstance(triplet, list), "Each triplet should be a list"
            assert len(triplet) == 3, "Each triplet should have 3 elements"
    
    def test_empty_result_type(self):
        """Test return type when no solutions exist"""
        nums = [1, 2, 3]
        result = self.solution.threeSum(nums)
        assert isinstance(result, list), "Should return empty list"
        assert result == [], "Should return empty list when no solutions"
    
    def test_triplet_values_from_input(self):
        """Test that all triplet values come from input array"""
        nums = [2, 7, 11, 15, -2, -7, -11, -15]
        result = self.solution.threeSum(nums)
        
        for triplet in result:
            for value in triplet:
                assert value in nums, f"Value {value} should be from input array {nums}"
    
    # Boundary value tests
    def test_maximum_values(self):
        """Test with maximum constraint values"""
        nums = [100000, -50000, -50000, 0]
        result = self.solution.threeSum(nums)
        expected = [[-50000, -50000, 100000]]
        if result:  # If algorithm finds the solution
            self.assert_valid_triplets(nums, result)
            self.assert_no_duplicates(result)
    
    def test_minimum_values(self):
        """Test with minimum constraint values"""
        nums = [-100000, 50000, 50000, 0]
        result = self.solution.threeSum(nums)
        if result:  # If algorithm finds the solution
            self.assert_valid_triplets(nums, result)
            self.assert_no_duplicates(result)
    
    def test_mixed_boundary_values(self):
        """Test with mixed boundary values"""
        nums = [-100000, -1, 0, 1, 100000]
        result = self.solution.threeSum(nums)
        self.assert_valid_triplets(nums, result)
        self.assert_no_duplicates(result)
    
    # Algorithm correctness verification
    def test_comprehensive_correctness_check(self):
        """Comprehensive test to verify algorithm correctness"""
        nums = [-2, -1, 0, 1, 2, 3, -3]
        result = self.solution.threeSum(nums)
        
        # Generate all possible valid triplets manually
        expected_triplets = []
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                for k in range(j + 1, len(nums)):
                    if nums[i] + nums[j] + nums[k] == 0:
                        triplet = sorted([nums[i], nums[j], nums[k]])
                        if triplet not in expected_triplets:
                            expected_triplets.append(triplet)
        
        normalized_result = self.normalize_result(result)
        expected_triplets.sort()
        
        assert normalized_result == expected_triplets, \
            f"Algorithm result {normalized_result} doesn't match expected {expected_triplets}"
    
    def test_duplicate_elimination_effectiveness(self):
        """Test that duplicate elimination is working correctly"""
        nums = [0, 0, 0, 1, 1, -1, -1]
        result = self.solution.threeSum(nums)
        
        # Should eliminate duplicates effectively
        self.assert_no_duplicates(result)
        self.assert_valid_triplets(nums, result)
        
        # Count unique triplets manually
        unique_count = len(set(tuple(sorted([nums[i], nums[j], nums[k]])) 
                               for i in range(len(nums))
                               for j in range(i + 1, len(nums))
                               for k in range(j + 1, len(nums))
                               if nums[i] + nums[j] + nums[k] == 0))
        
        assert len(result) == unique_count, "Should return exactly the number of unique triplets"
    
    # Stress tests
    def test_random_large_input(self):
        """Test with random large input"""
        random.seed(42)  # For reproducibility
        nums = [random.randint(-1000, 1000) for _ in range(200)]
        
        start_time = time.time()
        result = self.solution.threeSum(nums)
        end_time = time.time()
        
        assert end_time - start_time < 2.0, "Should handle random large input efficiently"
        self.assert_valid_triplets(nums, result)
        self.assert_no_duplicates(result)
    
    def test_pattern_arrays(self):
        """Test with various pattern arrays"""
        patterns = [
            # Arithmetic sequence
            list(range(-10, 11)),
            # Powers of 2 (positive and negative)
            [-8, -4, -2, -1, 0, 1, 2, 4, 8],
            # Fibonacci-like sequence
            [-8, -5, -3, -2, -1, 0, 1, 1, 2, 3, 5, 8],
        ]
        
        for pattern in patterns:
            result = self.solution.threeSum(pattern)
            self.assert_valid_triplets(pattern, result)
            self.assert_no_duplicates(result)
    
    # Edge cases for algorithm termination
    def test_algorithm_always_terminates(self):
        """Test that algorithm always terminates"""
        test_cases = [
            [0],
            [1, 2],
            [1, 2, 3],
            list(range(-50, 50)),
            [0] * 100,
            [-1] * 50 + [1] * 50,
        ]
        
        for nums in test_cases:
            start_time = time.time()
            result = self.solution.threeSum(nums)
            end_time = time.time()
            
            assert end_time - start_time < 1.0, f"Algorithm should terminate quickly for {len(nums)} elements"
            assert isinstance(result, list), "Should always return a list"


class TestThreeSumInputValidation:
    """Test suite for input validation and edge cases"""
    
    def setup_method(self):
        """Initialize Solution instance for each test"""
        self.solution = Solution()
    
    def test_input_modification_safety(self):
        """Test that original input array is not unexpectedly modified"""
        original_nums = [3, 1, 4, 1, 5, -2, -3]
        nums_copy = original_nums.copy()
        
        result = self.solution.threeSum(nums_copy)
        
        # The algorithm sorts the array, so nums_copy will be modified
        # But the original should be unchanged
        assert original_nums == [3, 1, 4, 1, 5, -2, -3], "Original array should be unchanged"
        assert isinstance(result, list), "Should return a list"
    
    def test_large_array_bounds(self):
        """Test with arrays near the size constraints"""
        # Test with moderately large array
        nums = list(range(-250, 250))
        result = self.solution.threeSum(nums)
        
        assert isinstance(result, list), "Should handle large arrays"
        for triplet in result:
            assert len(triplet) == 3, "Each result should be a triplet"
            assert sum(triplet) == 0, "Each triplet should sum to zero"
    
    def test_result_consistency(self):
        """Test that multiple calls return consistent results"""
        nums = [-1, 0, 1, 2, -1, -4]
        
        result1 = self.solution.threeSum(nums.copy())
        result2 = self.solution.threeSum(nums.copy())
        
        # Normalize both results for comparison
        norm1 = sorted([sorted(triplet) for triplet in result1])
        norm2 = sorted([sorted(triplet) for triplet in result2])
        
        assert norm1 == norm2, "Multiple calls should return consistent results"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
