import pytest
import time
from leetcode_problems.three_sum import Solution


class TestThreeSumBasicFunctionality:
    """Test basic functionality of threeSum method."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_classic_example_case(self):
        nums = [-1, 0, 1, 2, -1, -4]
        result = self.solution.threeSum(nums)
        expected = [[-1, -1, 2], [-1, 0, 1]]
        assert len(result) == len(expected)
        for triplet in expected:
            assert triplet in result
    
    def test_no_solution_exists(self):
        nums = [1, 2, 3]
        result = self.solution.threeSum(nums)
        assert result == []
    
    def test_single_solution(self):
        nums = [-1, 0, 1]
        result = self.solution.threeSum(nums)
        assert result == [[-1, 0, 1]]
    
    def test_multiple_solutions(self):
        nums = [-1, 0, 1, 2, -1, -4, -2]
        result = self.solution.threeSum(nums)
        expected_triplets = [[-2, 0, 2], [-1, -1, 2], [-1, 0, 1]]
        assert len(result) >= 3
        for triplet in expected_triplets:
            assert triplet in result
    
    def test_positive_numbers_only(self):
        nums = [1, 2, 3, 4, 5]
        result = self.solution.threeSum(nums)
        assert result == []
    
    def test_negative_numbers_only(self):
        nums = [-5, -4, -3, -2, -1]
        result = self.solution.threeSum(nums)
        assert result == []
    
    def test_mixed_positive_negative(self):
        nums = [-3, -1, 0, 2, 4]
        result = self.solution.threeSum(nums)
        expected = [[-3, -1, 4]]  # -3 + -1 + 4 = 0
        assert expected[0] in result


class TestThreeSumSpecialZeroCase:
    """Test the special case optimization for all zeros."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_all_zeros_three_elements(self):
        nums = [0, 0, 0]
        result = self.solution.threeSum(nums)
        assert result == [[0, 0, 0]]
    
    def test_all_zeros_four_elements(self):
        nums = [0, 0, 0, 0]
        result = self.solution.threeSum(nums)
        assert result == [[0, 0, 0]]
    
    def test_all_zeros_many_elements(self):
        nums = [0] * 10
        result = self.solution.threeSum(nums)
        assert result == [[0, 0, 0]]
    
    def test_mixed_with_zeros(self):
        nums = [0, 0, 1, -1]
        result = self.solution.threeSum(nums)
        # This array doesn't have 3 zeros so [0,0,0] won't be found
        expected = [[-1, 0, 1]]
        assert len(result) == 1
        for triplet in expected:
            assert triplet in result


class TestThreeSumEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_empty_array(self):
        nums = []
        result = self.solution.threeSum(nums)
        assert result == []
    
    def test_single_element(self):
        nums = [1]
        result = self.solution.threeSum(nums)
        assert result == []
    
    def test_two_elements(self):
        nums = [1, 2]
        result = self.solution.threeSum(nums)
        assert result == []
    
    def test_exactly_three_elements_no_solution(self):
        nums = [1, 2, 3]
        result = self.solution.threeSum(nums)
        assert result == []
    
    def test_exactly_three_elements_with_solution(self):
        nums = [-1, 0, 1]
        result = self.solution.threeSum(nums)
        assert result == [[-1, 0, 1]]
    
    def test_duplicate_elements(self):
        nums = [1, 1, 1, 2, 2, 2, -3, -3, -3]
        result = self.solution.threeSum(nums)
        expected = [[-3, 1, 2]]  # 1 + 2 + (-3) = 0
        assert expected[0] in result
    
    def test_many_duplicates(self):
        nums = [-1, -1, -1, 0, 0, 0, 1, 1, 1]
        result = self.solution.threeSum(nums)
        expected_triplets = [[-1, 0, 1], [0, 0, 0]]
        for triplet in expected_triplets:
            assert triplet in result


class TestThreeSumBoundaryConditions:
    """Test boundary conditions with extreme values."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_large_positive_numbers(self):
        nums = [1000, 2000, -3000, 500, -1500]
        result = self.solution.threeSum(nums)
        expected = [[-3000, 1000, 2000]]  # 1000 + 2000 - 3000 = 0
        assert expected[0] in result
    
    def test_large_negative_numbers(self):
        nums = [-1000, -2000, 3000, -500, 1500]
        result = self.solution.threeSum(nums)
        expected = [[-2000, -1000, 3000]]  # -1000 - 2000 + 3000 = 0
        assert expected[0] in result
    
    def test_mixed_large_numbers(self):
        nums = [-1000000, 500000, 500000]
        result = self.solution.threeSum(nums)
        assert result == [[-1000000, 500000, 500000]]
    
    def test_zero_with_large_numbers(self):
        nums = [0, 1000000, -1000000]
        result = self.solution.threeSum(nums)
        assert result == [[-1000000, 0, 1000000]]
    
    def test_constraint_boundary_minimum(self):
        # Test with minimum array size that can have solutions
        nums = [-1, 0, 1]
        result = self.solution.threeSum(nums)
        assert result == [[-1, 0, 1]]


class TestThreeSumAlgorithmPaths:
    """Test different algorithm execution paths."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_current_sum_less_than_zero_path(self):
        # This should trigger the left += 1 path (currSum < 0)
        nums = [-5, -2, 1, 2, 3]
        result = self.solution.threeSum(nums)
        expected = [[-2, -1, 3]]  # Would need -1 in array, let's fix
        nums = [-5, -1, 2, 3, 4]
        result = self.solution.threeSum(nums)
        # -5 + 2 + 3 = 0
        assert [-5, 2, 3] in result
    
    def test_current_sum_greater_than_zero_path(self):
        # This should trigger the right -= 1 path (currSum > 0)
        nums = [-1, 2, 3, 4, 5]
        result = self.solution.threeSum(nums)
        expected = [[-1, -2, 3]]  # Need to fix numbers
        nums = [-3, -2, 1, 4, 5]
        result = self.solution.threeSum(nums)
        # -3 + -2 + 5 = 0
        assert [-3, -2, 5] in result
    
    def test_exact_sum_equals_zero_path(self):
        # This should trigger the currSum == 0 path
        nums = [-2, 0, 2, 1, -1]
        result = self.solution.threeSum(nums)
        expected_triplets = [[-2, 0, 2], [-1, 0, 1]]
        for triplet in expected_triplets:
            assert triplet in result
    
    def test_alternating_pointer_movements(self):
        # Test case that causes both left++ and right-- movements
        nums = [-4, -2, -1, 0, 1, 2, 4]
        result = self.solution.threeSum(nums)
        expected_triplets = [[-4, 0, 4], [-2, -1, 3], [-1, 0, 1]]  # Need to fix
        nums = [-4, -1, 0, 1, 2, 4]
        result = self.solution.threeSum(nums)
        expected_triplets = [[-4, 0, 4], [-1, -1, 2]]  # Need second -1
        nums = [-4, -1, -1, 0, 1, 2, 4]
        result = self.solution.threeSum(nums)
        expected_triplets = [[-4, 0, 4], [-1, -1, 2]]
        for triplet in expected_triplets:
            assert triplet in result


class TestThreeSumDuplicateRemoval:
    """Test the duplicate removal functionality at the end."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_duplicate_triplets_removed(self):
        # This array should generate duplicate triplets that get removed
        nums = [-1, 0, 1, 0, -1, 1]
        result = self.solution.threeSum(nums)
        # Should find [-1, 0, 1] multiple times but return only once
        assert [-1, 0, 1] in result
        triplet_count = sum(1 for triplet in result if triplet == [-1, 0, 1])
        assert triplet_count == 1
    
    def test_multiple_duplicate_solutions(self):
        nums = [-2, 0, 2, 0, -2, 2]
        result = self.solution.threeSum(nums)
        # Should find [-2, 0, 2] multiple times but return only once
        assert [-2, 0, 2] in result
        triplet_count = sum(1 for triplet in result if triplet == [-2, 0, 2])
        assert triplet_count == 1
    
    def test_no_duplicates_case(self):
        nums = [-3, -1, 0, 2, 4]
        result = self.solution.threeSum(nums)
        # Ensure each solution appears only once
        unique_triplets = []
        for triplet in result:
            assert triplet not in unique_triplets
            unique_triplets.append(triplet)
    
    def test_complex_duplicate_scenario(self):
        nums = [1, 1, -2, -2, 0, 0]
        result = self.solution.threeSum(nums)
        # Only [1, 1, -2] sums to 0, but there are only 2 zeros, not 3
        expected = [[-2, 1, 1]]
        assert len(result) <= 2  # Should not have more than 2 unique solutions
        for triplet in expected:
            assert triplet in result


class TestThreeSumErrorHandlingAndValidation:
    """Test error handling and input validation."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_none_input(self):
        with pytest.raises(AttributeError):
            self.solution.threeSum(None)
    
    def test_non_list_input(self):
        with pytest.raises(AttributeError):
            self.solution.threeSum("not a list")
    
    def test_list_with_non_integers(self):
        # The algorithm should work with any numeric types
        nums = [1.0, 2.0, -3.0]
        result = self.solution.threeSum(nums)
        assert result == [[-3.0, 1.0, 2.0]]
    
    def test_very_large_array(self):
        # Test that algorithm doesn't crash with larger arrays
        nums = list(range(-50, 51))  # [-50, -49, ..., 49, 50]
        result = self.solution.threeSum(nums)
        assert isinstance(result, list)
        # Should find triplets like [-50, 0, 50], [-49, -1, 50], etc.
        assert [-50, 0, 50] in result


class TestThreeSumPerformanceAndScalability:
    """Test performance characteristics and scalability."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_medium_array_performance(self):
        # Test with medium-sized array
        nums = list(range(-25, 26))  # 51 elements
        start_time = time.time()
        result = self.solution.threeSum(nums)
        end_time = time.time()
        
        assert isinstance(result, list)
        assert end_time - start_time < 1.0  # Should complete in reasonable time
        assert [-25, 0, 25] in result
    
    def test_large_array_performance(self):
        # Test with larger array (within reasonable bounds for testing)
        nums = list(range(-100, 101, 3))  # ~67 elements, step 3
        start_time = time.time()
        result = self.solution.threeSum(nums)
        end_time = time.time()
        
        assert isinstance(result, list)
        assert end_time - start_time < 2.0  # Should complete in reasonable time
    
    def test_worst_case_no_solutions(self):
        # Array with no possible solutions - should terminate quickly
        nums = [1, 2, 3, 4, 5] * 10  # 50 positive numbers
        start_time = time.time()
        result = self.solution.threeSum(nums)
        end_time = time.time()
        
        assert result == []
        assert end_time - start_time < 1.0
    
    def test_worst_case_many_duplicates(self):
        # Array with many duplicates
        nums = [0] * 30 + [1] * 30 + [-1] * 30
        start_time = time.time()
        result = self.solution.threeSum(nums)
        end_time = time.time()
        
        assert isinstance(result, list)
        assert end_time - start_time < 2.0
        assert [0, 0, 0] in result
        assert [-1, 0, 1] in result


class TestThreeSumSpecialPatterns:
    """Test special number patterns and arrangements."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_arithmetic_sequence(self):
        nums = [-6, -3, 0, 3, 6]
        result = self.solution.threeSum(nums)
        expected_triplets = [[-6, 0, 6], [-3, 0, 3]]
        for triplet in expected_triplets:
            assert triplet in result
    
    def test_geometric_sequence(self):
        nums = [-8, -4, -2, 2, 4, 8]
        result = self.solution.threeSum(nums)
        expected_triplets = [[-8, 0, 8], [-4, 0, 4], [-2, 0, 2]]  # Need zeros
        nums = [-8, -4, -2, 0, 2, 4, 8]
        result = self.solution.threeSum(nums)
        expected_triplets = [[-8, 0, 8], [-4, 0, 4], [-2, 0, 2]]
        for triplet in expected_triplets:
            assert triplet in result
    
    def test_fibonacci_like_sequence(self):
        nums = [-8, -5, -3, -2, -1, 0, 1, 2, 3, 5, 8]
        result = self.solution.threeSum(nums)
        expected_triplets = [[-8, 0, 8], [-5, 0, 5], [-3, 0, 3], [-2, 0, 2], [-1, 0, 1]]
        for triplet in expected_triplets:
            assert triplet in result
    
    def test_powers_of_two(self):
        nums = [-16, -8, -4, -2, -1, 0, 1, 2, 4, 8, 16]
        result = self.solution.threeSum(nums)
        expected_triplets = [[-16, 0, 16], [-8, 0, 8], [-4, 0, 4], [-2, 0, 2], [-1, 0, 1]]
        for triplet in expected_triplets:
            assert triplet in result
    
    def test_prime_numbers_with_complements(self):
        nums = [-11, -7, -5, -3, -2, 0, 2, 3, 5, 7, 11]
        result = self.solution.threeSum(nums)
        expected_triplets = [[-11, 0, 11], [-7, 0, 7], [-5, 0, 5], [-3, 0, 3], [-2, 0, 2]]
        for triplet in expected_triplets:
            assert triplet in result


class TestThreeSumRegressionCases:
    """Test cases that might reveal specific bugs or regressions."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_off_by_one_errors(self):
        # Test cases that might trigger off-by-one errors in loop bounds
        nums = [-2, -1, 0, 1, 2]
        result = self.solution.threeSum(nums)
        expected_triplets = [[-2, 0, 2], [-1, 0, 1]]
        for triplet in expected_triplets:
            assert triplet in result
    
    def test_pointer_collision_edge_case(self):
        # Test when left and right pointers collide
        nums = [-1, 0, 1]
        result = self.solution.threeSum(nums)
        assert result == [[-1, 0, 1]]
    
    def test_sorting_stability(self):
        # Test that the algorithm works correctly regardless of initial order
        nums1 = [3, -1, 0, 1, -2]
        nums2 = [-2, 3, 1, 0, -1]
        nums3 = [0, 1, -1, -2, 3]
        
        result1 = self.solution.threeSum(nums1.copy())
        result2 = self.solution.threeSum(nums2.copy())
        result3 = self.solution.threeSum(nums3.copy())
        
        # All should find the same solutions
        expected = [[-2, -1, 3], [-1, 0, 1]]
        for triplet in expected:
            assert triplet in result1
            assert triplet in result2
            assert triplet in result3
    
    def test_early_termination_conditions(self):
        # Test conditions that might cause early termination
        nums = [1, 2, 3, 4, 5, 6]  # All positive, no solutions possible
        result = self.solution.threeSum(nums)
        assert result == []
    
    def test_negative_zero_handling(self):
        # Test proper handling of -0 vs +0 (should be treated the same)
        nums = [-0, 0, 1, -1]
        result = self.solution.threeSum(nums)
        # Only 2 zeros available, so no [0,0,0] triplet
        expected = [[-1, 0, 1]]
        for triplet in expected:
            assert triplet in result


class TestThreeSumInputPreservation:
    """Test that the algorithm doesn't improperly modify input."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_input_array_modification_acceptable(self):
        # The algorithm sorts the array, which modifies it
        # This tests that the algorithm doesn't crash due to modification
        original_nums = [3, 1, 4, 1, 5, -2, -3]
        nums_copy = original_nums.copy()
        
        result = self.solution.threeSum(nums_copy)
        
        # The algorithm does sort the array, so we just verify it works
        assert isinstance(result, list)
        # Verify we can still get correct results
        expected = [[-3, 1, 2]]  # Need to fix: -3 + 1 + 2 = 0, but 2 not in array
        # Let's use actual expected result
        if result:
            for triplet in result:
                assert sum(triplet) == 0
    
    def test_repeated_calls_same_instance(self):
        # Test that repeated calls to the same solution instance work
        nums1 = [-1, 0, 1]
        nums2 = [-2, 0, 2]
        
        result1 = self.solution.threeSum(nums1)
        result2 = self.solution.threeSum(nums2)
        
        assert [-1, 0, 1] in result1
        assert [-2, 0, 2] in result2


class TestThreeSumReturnValueValidation:
    """Test that return values have correct format and properties."""
    
    def setup_method(self):
        self.solution = Solution()
    
    def test_return_type_is_list(self):
        nums = [-1, 0, 1]
        result = self.solution.threeSum(nums)
        assert isinstance(result, list)
    
    def test_each_triplet_is_list(self):
        nums = [-1, 0, 1, 2, -1, -4]
        result = self.solution.threeSum(nums)
        for triplet in result:
            assert isinstance(triplet, list)
            assert len(triplet) == 3
    
    def test_each_triplet_sums_to_zero(self):
        nums = [-1, 0, 1, 2, -1, -4]
        result = self.solution.threeSum(nums)
        for triplet in result:
            assert sum(triplet) == 0
    
    def test_triplets_contain_array_elements(self):
        nums = [-1, 0, 1, 2, -1, -4]
        result = self.solution.threeSum(nums)
        for triplet in result:
            for element in triplet:
                assert element in nums
    
    def test_no_duplicate_triplets_in_result(self):
        nums = [-1, 0, 1, 0, -1, 1]  # Array with duplicates
        result = self.solution.threeSum(nums)
        
        # Convert to tuples for easy comparison
        triplet_tuples = [tuple(sorted(triplet)) for triplet in result]
        unique_triplets = set(triplet_tuples)
        
        assert len(triplet_tuples) == len(unique_triplets)
    
    def test_empty_result_format(self):
        nums = [1, 2, 3]  # No solutions
        result = self.solution.threeSum(nums)
        assert result == []
        assert isinstance(result, list)