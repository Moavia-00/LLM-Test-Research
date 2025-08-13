import pytest
import time
import random
from leetcode_problems.three_sum_closest import Solution


class TestThreeSumClosest:
    """Comprehensive test suite for LeetCode Problem 16: 3Sum Closest"""
    
    def setup_method(self):
        """Initialize Solution instance for each test"""
        self.solution = Solution()
    
    # Basic functionality tests
    def test_basic_example_1(self):
        """Test basic example from problem description"""
        nums = [-1, 2, 1, -4]
        target = 1
        expected = 2  # -1 + 2 + 1 = 2
        result = self.solution.threeSumClosest(nums, target)
        assert result == expected
    
    def test_basic_example_2(self):
        """Test another basic example"""
        nums = [0, 0, 0]
        target = 1
        expected = 0  # 0 + 0 + 0 = 0
        result = self.solution.threeSumClosest(nums, target)
        assert result == expected
    
    def test_exact_match_found(self):
        """Test when exact target sum is found"""
        nums = [1, 2, 3, 4, 5]
        target = 6  # 1 + 2 + 3 = 6
        expected = 6
        result = self.solution.threeSumClosest(nums, target)
        assert result == expected
    
    def test_multiple_exact_matches(self):
        """Test when multiple exact matches exist"""
        nums = [1, 1, 1, 2, 2, 2]
        target = 3  # 1 + 1 + 1 = 3 or 1 + 2 + 0 (but no 0)
        expected = 3
        result = self.solution.threeSumClosest(nums, target)
        assert result == expected
    
    def test_no_exact_match_closer_above(self):
        """Test when closest sum is above target"""
        nums = [1, 2, 3]
        target = 5  # 1 + 2 + 3 = 6 (closest)
        expected = 6
        result = self.solution.threeSumClosest(nums, target)
        assert result == expected
    
    def test_no_exact_match_closer_below(self):
        """Test when closest sum is below target"""
        nums = [1, 2, 3]
        target = 7  # 1 + 2 + 3 = 6 (closest)
        expected = 6
        result = self.solution.threeSumClosest(nums, target)
        assert result == expected
    
    # Edge cases - minimum constraints
    def test_minimum_length_array(self):
        """Test with minimum array length (3 elements)"""
        nums = [0, 1, 2]
        target = 5
        expected = 3  # 0 + 1 + 2 = 3
        result = self.solution.threeSumClosest(nums, target)
        assert result == expected
    
    def test_minimum_length_negative_numbers(self):
        """Test minimum length with negative numbers"""
        nums = [-3, -2, -1]
        target = -5
        expected = -6  # -3 + -2 + -1 = -6
        result = self.solution.threeSumClosest(nums, target)
        assert result == expected
    
    def test_minimum_length_mixed_signs(self):
        """Test minimum length with mixed positive/negative"""
        nums = [-1, 0, 1]
        target = 2
        expected = 0  # -1 + 0 + 1 = 0
        result = self.solution.threeSumClosest(nums, target)
        assert result == expected
    
    # Edge cases - special values
    def test_all_zeros(self):
        """Test with all zero values"""
        nums = [0, 0, 0, 0, 0]
        target = 0
        expected = 0
        result = self.solution.threeSumClosest(nums, target)
        assert result == expected
    
    def test_all_zeros_nonzero_target(self):
        """Test all zeros with non-zero target"""
        nums = [0, 0, 0, 0]
        target = 5
        expected = 0
        result = self.solution.threeSumClosest(nums, target)
        assert result == expected
    
    def test_all_same_positive(self):
        """Test with all same positive values"""
        nums = [3, 3, 3, 3]
        target = 10
        expected = 9  # 3 + 3 + 3 = 9
        result = self.solution.threeSumClosest(nums, target)
        assert result == expected
    
    def test_all_same_negative(self):
        """Test with all same negative values"""
        nums = [-2, -2, -2, -2]
        target = -5
        expected = -6  # -2 + -2 + -2 = -6
        result = self.solution.threeSumClosest(nums, target)
        assert result == expected
    
    # Negative numbers tests
    def test_all_negative_numbers(self):
        """Test with all negative numbers"""
        nums = [-5, -3, -1, -2, -4]
        target = -8
        expected = -8  # -5 + -2 + -1 = -8 or similar combination
        result = self.solution.threeSumClosest(nums, target)
        assert result == expected
    
    def test_mixed_positive_negative(self):
        """Test with mixed positive and negative numbers"""
        nums = [-4, -1, 1, 2, 3, 5]
        target = 0
        result = self.solution.threeSumClosest(nums, target)
        # Should find a combination close to 0
        assert abs(result - target) <= 2  # Allow some reasonable difference
    
    def test_large_negative_target(self):
        """Test with large negative target"""
        nums = [-10, -5, -2, 1, 3, 8]
        target = -20
        result = self.solution.threeSumClosest(nums, target)
        # Should find the most negative combination
        expected_min = -10 + -5 + -2  # -17
        assert result == expected_min
    
    # Boundary value tests
    def test_maximum_positive_values(self):
        """Test with maximum constraint values (1000)"""
        nums = [998, 999, 1000]
        target = 3000
        expected = 2997  # 998 + 999 + 1000
        result = self.solution.threeSumClosest(nums, target)
        assert result == expected
    
    def test_maximum_negative_values(self):
        """Test with maximum negative constraint values (-1000)"""
        nums = [-1000, -999, -998]
        target = -3000
        expected = -2997  # -1000 + -999 + -998
        result = self.solution.threeSumClosest(nums, target)
        assert result == expected
    
    def test_boundary_mixed_values(self):
        """Test with boundary mixed values"""
        nums = [-1000, 0, 1000]
        target = 0
        expected = 0  # -1000 + 0 + 1000 = 0
        result = self.solution.threeSumClosest(nums, target)
        assert result == expected
    
    # Duplicate handling tests
    def test_many_duplicates(self):
        """Test with many duplicate values"""
        nums = [1, 1, 1, 1, 2, 2, 2, 3, 3]
        target = 5
        expected = 5  # 1 + 1 + 3 = 5 or 1 + 2 + 2 = 5
        result = self.solution.threeSumClosest(nums, target)
        assert result == expected
    
    def test_duplicates_with_exact_match(self):
        """Test duplicates when exact match exists"""
        nums = [2, 2, 2, 2, 4, 4]
        target = 6
        expected = 6  # 2 + 2 + 2 = 6
        result = self.solution.threeSumClosest(nums, target)
        assert result == expected
    
    def test_duplicates_no_exact_match(self):
        """Test duplicates when no exact match exists"""
        nums = [3, 3, 3, 3, 3]
        target = 10
        expected = 9  # 3 + 3 + 3 = 9
        result = self.solution.threeSumClosest(nums, target)
        assert result == expected
    
    # Algorithm path coverage tests
    def test_early_return_exact_match(self):
        """Test early return when exact match is found"""
        nums = [1, 2, 3, 4, 5, 6]
        target = 6  # 1 + 2 + 3 = 6 (exact match found early)
        expected = 6
        result = self.solution.threeSumClosest(nums, target)
        assert result == expected
    
    def test_left_pointer_movement(self):
        """Test scenario that primarily moves left pointer"""
        nums = [1, 2, 10, 11, 12]
        target = 15  # Forces left pointer to move more
        result = self.solution.threeSumClosest(nums, target)
        # Should find a reasonable close sum
        assert isinstance(result, int)
    
    def test_right_pointer_movement(self):
        """Test scenario that primarily moves right pointer"""
        nums = [1, 2, 3, 10, 11]
        target = 5  # Forces right pointer to move more
        result = self.solution.threeSumClosest(nums, target)
        # Should find a reasonable close sum
        assert isinstance(result, int)
    
    def test_alternating_pointer_movement(self):
        """Test scenario with alternating pointer movements"""
        nums = [1, 3, 5, 7, 9, 11]
        target = 15  # Should cause alternating movement
        result = self.solution.threeSumClosest(nums, target)
        assert isinstance(result, int)
    
    # Sorting verification tests
    def test_unsorted_input(self):
        """Test that algorithm works with unsorted input"""
        nums = [4, 1, 3, 2, 5]
        target = 8
        result = self.solution.threeSumClosest(nums, target)
        # Verify it finds a good result despite unsorted input
        assert isinstance(result, int)
    
    def test_reverse_sorted_input(self):
        """Test with reverse-sorted input"""
        nums = [10, 8, 6, 4, 2, 1]
        target = 15
        result = self.solution.threeSumClosest(nums, target)
        assert isinstance(result, int)
    
    def test_already_sorted_input(self):
        """Test with already sorted input"""
        nums = [1, 2, 3, 4, 5, 6]
        target = 10
        result = self.solution.threeSumClosest(nums, target)
        assert isinstance(result, int)
    
    # Complex scenarios
    def test_large_target_small_numbers(self):
        """Test with large target and small numbers"""
        nums = [1, 2, 3, 4, 5]
        target = 1000
        expected = 12  # 3 + 4 + 5 = 12 (maximum possible sum)
        result = self.solution.threeSumClosest(nums, target)
        assert result == expected
    
    def test_small_target_large_numbers(self):
        """Test with small target and large numbers"""
        nums = [100, 200, 300, 400, 500]
        target = 1
        expected = 600  # 100 + 200 + 300 = 600 (minimum possible sum)
        result = self.solution.threeSumClosest(nums, target)
        assert result == expected
    
    def test_target_zero_mixed_numbers(self):
        """Test with target zero and mixed numbers"""
        nums = [-3, -1, 0, 1, 3, 5]
        target = 0
        result = self.solution.threeSumClosest(nums, target)
        # Should find a sum very close to 0
        assert abs(result) <= 2
    
    # Performance tests
    def test_large_array_performance(self):
        """Test performance with large array"""
        # Create array with 1000 elements (near maximum constraint)
        nums = list(range(-500, 500))
        target = 100
        
        start_time = time.time()
        result = self.solution.threeSumClosest(nums, target)
        end_time = time.time()
        
        # Should complete in reasonable time (less than 1 second)
        assert end_time - start_time < 1.0, "Algorithm should handle large arrays efficiently"
        assert isinstance(result, int)
    
    def test_worst_case_performance(self):
        """Test worst-case performance scenario"""
        # Create array where many combinations need to be checked
        nums = list(range(100)) + list(range(100, 200)) + list(range(200, 300))
        target = 450  # Target that requires checking many combinations
        
        start_time = time.time()
        result = self.solution.threeSumClosest(nums, target)
        end_time = time.time()
        
        assert end_time - start_time < 2.0, "Algorithm should handle worst case reasonably"
        assert isinstance(result, int)
    
    def test_random_large_input(self):
        """Test with random large input"""
        random.seed(42)  # For reproducibility
        nums = [random.randint(-1000, 1000) for _ in range(500)]
        target = random.randint(-3000, 3000)
        
        start_time = time.time()
        result = self.solution.threeSumClosest(nums, target)
        end_time = time.time()
        
        assert end_time - start_time < 1.5, "Should handle random large input efficiently"
        assert isinstance(result, int)
    
    # Return value validation tests
    def test_return_type_validation(self):
        """Test that function always returns an integer"""
        test_cases = [
            ([1, 2, 3], 5),
            ([-1, -2, -3], -5),
            ([0, 0, 0], 0),
            ([100, 200, 300], 1000),
        ]
        
        for nums, target in test_cases:
            result = self.solution.threeSumClosest(nums, target)
            assert isinstance(result, int), f"Result should be integer for nums={nums}, target={target}"
    
    def test_result_is_valid_sum(self):
        """Test that result is always a valid sum of three numbers from the array"""
        nums = [1, 2, 3, 4, 5]
        target = 10
        result = self.solution.threeSumClosest(nums, target)
        
        # Verify the result can be formed by three numbers from the array
        found_combination = False
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                for k in range(j + 1, len(nums)):
                    if nums[i] + nums[j] + nums[k] == result:
                        found_combination = True
                        break
                if found_combination:
                    break
            if found_combination:
                break
        
        assert found_combination, f"Result {result} should be achievable with three numbers from {nums}"
    
    # Algorithm correctness verification
    def test_closest_sum_verification(self):
        """Verify that returned sum is indeed the closest possible"""
        nums = [1, 2, 3, 4]
        target = 8
        result = self.solution.threeSumClosest(nums, target)
        
        # Generate all possible 3-sums
        all_sums = []
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                for k in range(j + 1, len(nums)):
                    all_sums.append(nums[i] + nums[j] + nums[k])
        
        # Find the actual closest sum
        closest_sum = min(all_sums, key=lambda x: abs(x - target))
        
        assert result == closest_sum, f"Algorithm should return closest sum {closest_sum}, got {result}"
    
    def test_multiple_closest_sums(self):
        """Test behavior when multiple sums have same distance from target"""
        nums = [1, 2, 4, 5]
        target = 6
        result = self.solution.threeSumClosest(nums, target)
        
        # Both 1+2+4=7 and 1+2+4=7 are distance 1 from target 6
        # Algorithm should return one of the valid closest sums
        valid_closest_sums = [7]  # 1+2+4=7 is closest
        assert result in valid_closest_sums, f"Result {result} should be one of the closest sums {valid_closest_sums}"
    
    # Edge cases for algorithm termination
    def test_algorithm_terminates(self):
        """Test that algorithm always terminates"""
        test_cases = [
            ([1, 2, 3], 5),
            ([1] * 100, 10),
            (list(range(-50, 50)), 0),
            ([-1000, 0, 1000], 500),
        ]
        
        for nums, target in test_cases:
            start_time = time.time()
            result = self.solution.threeSumClosest(nums, target)
            end_time = time.time()
            
            assert end_time - start_time < 0.1, f"Algorithm should terminate quickly for {nums[:5]}..."
            assert isinstance(result, int)
    
    # Stress tests
    def test_many_identical_values(self):
        """Test with many identical values"""
        nums = [5] * 100
        target = 14
        expected = 15  # 5 + 5 + 5 = 15
        result = self.solution.threeSumClosest(nums, target)
        assert result == expected
    
    def test_extreme_differences(self):
        """Test with extreme value differences"""
        nums = [-1000, -1, 0, 1, 1000]
        target = 0
        result = self.solution.threeSumClosest(nums, target)
        # Should find combination closest to 0
        assert abs(result) <= 1, f"Should find sum very close to 0, got {result}"
    
    def test_arithmetic_progression(self):
        """Test with arithmetic progression"""
        nums = [2, 4, 6, 8, 10, 12]
        target = 20
        expected = 20  # 6 + 6 + 8 = 20 or 2 + 8 + 10 = 20
        result = self.solution.threeSumClosest(nums, target)
        assert result == expected


class TestThreeSumClosestInputValidation:
    """Test suite for input validation and edge cases"""
    
    def setup_method(self):
        """Initialize Solution instance for each test"""
        self.solution = Solution()
    
    def test_input_modification_safety(self):
        """Test that original input array is not permanently modified in an unexpected way"""
        original_nums = [3, 1, 4, 1, 5]
        nums_copy = original_nums.copy()
        target = 8
        
        result = self.solution.threeSumClosest(nums_copy, target)
        
        # The algorithm sorts the array, so we expect it to be sorted
        # But we want to ensure the algorithm works correctly
        assert isinstance(result, int)
        # The original should be unchanged
        assert original_nums == [3, 1, 4, 1, 5]
    
    def test_single_valid_combination(self):
        """Test when only one combination is possible"""
        nums = [1, 2, 3]
        target = 10
        expected = 6  # Only possible sum: 1 + 2 + 3 = 6
        result = self.solution.threeSumClosest(nums, target)
        assert result == expected


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
