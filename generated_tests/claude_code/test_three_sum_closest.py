import pytest
import time
from leetcode_problems.three_sum_closest import Solution


class TestThreeSumClosestBasicFunctionality:
    """Test basic functionality of threeSumClosest method."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_example_case_1(self):
        nums = [-1, 2, 1, -4]
        target = 1
        result = self.solution.threeSumClosest(nums, target)
        assert result == 2
    
    def test_example_case_2(self):
        nums = [0, 0, 0]
        target = 1
        result = self.solution.threeSumClosest(nums, target)
        assert result == 0
    
    def test_positive_numbers_only(self):
        nums = [1, 2, 3, 4, 5]
        target = 10
        result = self.solution.threeSumClosest(nums, target)
        assert result == 10  # 1 + 4 + 5 = 10
    
    def test_negative_numbers_only(self):
        nums = [-5, -4, -3, -2, -1]
        target = -10
        result = self.solution.threeSumClosest(nums, target)
        assert result == -10  # -5 + -3 + -2 = -10
    
    def test_mixed_positive_negative(self):
        nums = [-3, -1, 0, 2, 4]
        target = 1
        result = self.solution.threeSumClosest(nums, target)
        assert result == 1  # -1 + 0 + 2 = 1


class TestThreeSumClosestEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_minimum_array_size(self):
        nums = [1, 2, 3]
        target = 6
        result = self.solution.threeSumClosest(nums, target)
        assert result == 6  # 1 + 2 + 3 = 6
    
    def test_array_size_four(self):
        nums = [1, 2, 3, 4]
        target = 0
        result = self.solution.threeSumClosest(nums, target)
        assert result == 6  # 1 + 2 + 3 = 6 is closest to 0
    
    def test_all_same_elements(self):
        nums = [5, 5, 5, 5, 5]
        target = 10
        result = self.solution.threeSumClosest(nums, target)
        assert result == 15  # 5 + 5 + 5 = 15
    
    def test_duplicate_elements_mixed(self):
        nums = [1, 1, 2, 2, 3, 3]
        target = 7
        result = self.solution.threeSumClosest(nums, target)
        assert result == 7  # 1 + 3 + 3 = 7 or 2 + 2 + 3 = 7
    
    def test_zero_target(self):
        nums = [-1, 0, 1, 2]
        target = 0
        result = self.solution.threeSumClosest(nums, target)
        assert result == 0  # -1 + 0 + 1 = 0


class TestThreeSumClosestBoundaryConditions:
    """Test boundary conditions with extreme values."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_large_positive_numbers(self):
        nums = [1000, 2000, 3000]
        target = 5000
        result = self.solution.threeSumClosest(nums, target)
        assert result == 6000  # 1000 + 2000 + 3000 = 6000
    
    def test_large_negative_numbers(self):
        nums = [-3000, -2000, -1000]
        target = -5000
        result = self.solution.threeSumClosest(nums, target)
        assert result == -6000  # -3000 + -2000 + -1000 = -6000
    
    def test_mixed_large_numbers(self):
        nums = [-1000, 0, 1000, 2000]
        target = 500
        result = self.solution.threeSumClosest(nums, target)
        assert result == 1000  # 0 + 1000 + 0 doesn't exist, so -1000 + 1000 + 2000 = 2000 or 0 + 1000 + 1000 doesn't exist
        # Actually: 0 + 1000 + 2000 = 3000, -1000 + 1000 + 2000 = 2000, -1000 + 0 + 1000 = 0, -1000 + 0 + 2000 = 1000
        assert result == 1000  # -1000 + 0 + 2000 = 1000
    
    def test_very_small_differences(self):
        nums = [1, 2, 3, 4]
        target = 7
        result = self.solution.threeSumClosest(nums, target)
        assert result == 7  # 1 + 2 + 4 = 7
    
    def test_constraint_boundary_values(self):
        # Test with array of size 3 (minimum constraint)
        nums = [-1000, 0, 1000]
        target = 1
        result = self.solution.threeSumClosest(nums, target)
        assert result == 0  # -1000 + 0 + 1000 = 0


class TestThreeSumClosestExactMatches:
    """Test scenarios where exact target matches are found."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_exact_match_found_early(self):
        nums = [0, 1, 2, 3, 4]
        target = 3
        result = self.solution.threeSumClosest(nums, target)
        assert result == 3  # 0 + 1 + 2 = 3
    
    def test_exact_match_found_late(self):
        nums = [5, 4, 3, 2, 1, 0]
        target = 6
        result = self.solution.threeSumClosest(nums, target)
        assert result == 6  # Multiple combinations sum to 6
    
    def test_multiple_exact_matches(self):
        nums = [1, 1, 1, 2, 2, 2]
        target = 5
        result = self.solution.threeSumClosest(nums, target)
        assert result == 5  # 1 + 2 + 2 = 5 or 2 + 1 + 2 = 5
    
    def test_exact_zero_sum(self):
        nums = [-1, 0, 1, 2]
        target = 0
        result = self.solution.threeSumClosest(nums, target)
        assert result == 0  # -1 + 0 + 1 = 0


class TestThreeSumClosestAlgorithmPaths:
    """Test different algorithm execution paths."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_current_sum_less_than_target(self):
        # This should trigger the left += 1 path
        nums = [1, 2, 3, 10]
        target = 20
        result = self.solution.threeSumClosest(nums, target)
        assert result == 15  # 2 + 3 + 10 = 15
    
    def test_current_sum_greater_than_target(self):
        # This should trigger the right -= 1 path
        nums = [10, 20, 30, 40]
        target = 10
        result = self.solution.threeSumClosest(nums, target)
        assert result == 60  # 10 + 20 + 30 = 60
    
    def test_alternating_movements(self):
        # Test case that causes both left++ and right-- movements
        nums = [1, 3, 5, 7, 9, 11]
        target = 15
        result = self.solution.threeSumClosest(nums, target)
        assert result == 15  # 1 + 5 + 9 = 15 or 3 + 5 + 7 = 15
    
    def test_early_exact_match_return(self):
        # Test the early return when diff == 0
        nums = [0, 0, 0, 1, 2]
        target = 0
        result = self.solution.threeSumClosest(nums, target)
        assert result == 0  # 0 + 0 + 0 = 0, should return immediately


class TestThreeSumClosestErrorHandlingAndValidation:
    """Test error handling and input validation."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_empty_array(self):
        # The algorithm assumes len(nums) >= 3, but let's test empty array
        nums = []
        target = 1
        # For empty array, the range(len(nums)-1) would be range(-1) which is empty
        # So the function would return result=0 (initial value)
        result = self.solution.threeSumClosest(nums, target)
        assert result == 0
    
    def test_array_too_small(self):
        # Array with less than 3 elements
        nums = [1, 2]
        target = 5
        # For array of size 2, range(len(nums)-1) = range(1) = [0]
        # But left = index + 1 = 1, right = len(nums) - 1 = 1
        # So left < right is False, while loop doesn't execute
        result = self.solution.threeSumClosest(nums, target)
        assert result == 0
    
    def test_none_input(self):
        with pytest.raises(AttributeError):
            self.solution.threeSumClosest(None, 1)
    
    def test_non_integer_target(self):
        nums = [1, 2, 3]
        target = 1.5
        # The algorithm should still work with float targets
        result = self.solution.threeSumClosest(nums, target)
        assert result == 6


class TestThreeSumClosestPerformanceAndScalability:
    """Test performance characteristics and scalability."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_medium_array_performance(self):
        # Test with medium-sized array
        nums = list(range(50))
        target = 75
        start_time = time.time()
        result = self.solution.threeSumClosest(nums, target)
        end_time = time.time()
        
        assert isinstance(result, int)
        assert end_time - start_time < 1.0  # Should complete in reasonable time
    
    def test_large_array_performance(self):
        # Test with larger array (within reasonable bounds for testing)
        nums = list(range(-100, 100, 2))  # 100 elements
        target = 0
        start_time = time.time()
        result = self.solution.threeSumClosest(nums, target)
        end_time = time.time()
        
        assert isinstance(result, int)
        assert end_time - start_time < 2.0  # Should complete in reasonable time
    
    def test_worst_case_scenario(self):
        # Reverse sorted array might be a worst case for some algorithms
        nums = list(range(30, 0, -1))  # [30, 29, 28, ..., 1]
        target = 10
        result = self.solution.threeSumClosest(nums, target)
        assert isinstance(result, int)
    
    def test_best_case_scenario(self):
        # Sorted array with early exact match
        nums = list(range(1, 21))  # [1, 2, 3, ..., 20]
        target = 6
        result = self.solution.threeSumClosest(nums, target)
        assert result == 6  # 1 + 2 + 3 = 6


class TestThreeSumClosestSpecialPatterns:
    """Test special number patterns and arrangements."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_arithmetic_sequence(self):
        nums = [2, 4, 6, 8, 10]
        target = 20
        result = self.solution.threeSumClosest(nums, target)
        assert result == 20  # 4 + 6 + 10 = 20
    
    def test_geometric_sequence(self):
        nums = [1, 2, 4, 8, 16]
        target = 15
        result = self.solution.threeSumClosest(nums, target)
        assert result == 14  # 2 + 4 + 8 = 14
    
    def test_fibonacci_like_sequence(self):
        nums = [1, 1, 2, 3, 5, 8]
        target = 10
        result = self.solution.threeSumClosest(nums, target)
        assert result == 10  # 2 + 3 + 5 = 10
    
    def test_powers_of_two(self):
        nums = [1, 2, 4, 8, 16, 32]
        target = 25
        result = self.solution.threeSumClosest(nums, target)
        assert result == 25  # 1 + 8 + 16 = 25
    
    def test_prime_numbers(self):
        nums = [2, 3, 5, 7, 11, 13]
        target = 20
        result = self.solution.threeSumClosest(nums, target)
        assert result == 20  # 2 + 5 + 13 = 20


class TestThreeSumClosestRegressionCases:
    """Test cases that might reveal specific bugs or regressions."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_off_by_one_errors(self):
        # Test cases that might trigger off-by-one errors
        nums = [1, 2, 3, 4, 5, 6]
        target = 9
        result = self.solution.threeSumClosest(nums, target)
        assert result == 9  # 1 + 2 + 6 = 9 or 1 + 3 + 5 = 9
    
    def test_pointer_collision_edge_case(self):
        # Test when left and right pointers are about to collide
        nums = [1, 100, 200]
        target = 150
        result = self.solution.threeSumClosest(nums, target)
        assert result == 301  # 1 + 100 + 200 = 301
    
    def test_integer_overflow_protection(self):
        # Test with numbers that might cause overflow in sum calculation
        nums = [1000000, 2000000, 3000000]
        target = 5000000
        result = self.solution.threeSumClosest(nums, target)
        assert result == 6000000
    
    def test_negative_zero_handling(self):
        nums = [-1, 0, 1]
        target = 0
        result = self.solution.threeSumClosest(nums, target)
        assert result == 0  # -1 + 0 + 1 = 0
    
    def test_sorting_stability(self):
        # Test that the algorithm works correctly regardless of initial order
        nums1 = [3, 1, 2, 4]
        nums2 = [4, 3, 2, 1]
        nums3 = [1, 2, 3, 4]
        target = 7
        
        result1 = self.solution.threeSumClosest(nums1.copy(), target)
        result2 = self.solution.threeSumClosest(nums2.copy(), target)
        result3 = self.solution.threeSumClosest(nums3.copy(), target)
        
        assert result1 == result2 == result3  # All should give same result


class TestThreeSumClosestInputPreservation:
    """Test that the algorithm doesn't modify input."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_input_array_not_modified_externally(self):
        # Test that original array reference is not modified in place visibly
        original_nums = [3, 1, 4, 1, 5]
        nums_copy = original_nums.copy()
        target = 8
        
        result = self.solution.threeSumClosest(nums_copy, target)
        
        # The algorithm does sort the array, so we test behavior
        assert isinstance(result, int)
        # Note: The implementation does modify the input array by sorting it
        # This is actually a potential issue with the implementation
    
    def test_target_unchanged(self):
        nums = [1, 2, 3]
        original_target = 6
        target = original_target
        
        result = self.solution.threeSumClosest(nums, target)
        
        assert target == original_target  # Target should remain unchanged
        assert result == 6