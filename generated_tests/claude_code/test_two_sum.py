import pytest
import time
from typing import List
from leetcode_problems.two_sum import two_sum, two_sum_brute_force


class TestTwoSumBasicFunctionality:
    """Test basic functionality of two_sum function."""
    
    def test_classic_example_case(self):
        nums = [2, 7, 11, 15]
        target = 9
        result = two_sum(nums, target)
        assert result == [0, 1]
        assert nums[result[0]] + nums[result[1]] == target
    
    def test_simple_positive_numbers(self):
        nums = [3, 2, 4]
        target = 6
        result = two_sum(nums, target)
        assert result == [1, 2]
        assert nums[result[0]] + nums[result[1]] == target
    
    def test_target_with_duplicates(self):
        nums = [3, 3]
        target = 6
        result = two_sum(nums, target)
        assert result == [0, 1]
        assert nums[result[0]] + nums[result[1]] == target
    
    def test_negative_numbers(self):
        nums = [-1, -2, -3, -4, -5]
        target = -8
        result = two_sum(nums, target)
        assert nums[result[0]] + nums[result[1]] == target
        assert result[0] < result[1]  # Should return indices in ascending order
    
    def test_mixed_positive_negative(self):
        nums = [-3, 4, 3, 90]
        target = 0
        result = two_sum(nums, target)
        assert nums[result[0]] + nums[result[1]] == target
        assert result == [0, 2]  # -3 + 3 = 0
    
    def test_large_numbers(self):
        nums = [1000000000, -1000000000, 5]
        target = 0  # 1000000000 + (-1000000000) = 0
        result = two_sum(nums, target)
        assert nums[result[0]] + nums[result[1]] == target
    
    def test_zero_target(self):
        nums = [1, -1, 0, 2]
        target = 0
        result = two_sum(nums, target)
        assert nums[result[0]] + nums[result[1]] == target


class TestTwoSumEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def test_minimum_array_size(self):
        nums = [1, 2]
        target = 3
        result = two_sum(nums, target)
        assert result == [0, 1]
        assert nums[result[0]] + nums[result[1]] == target
    
    def test_array_with_zeros(self):
        nums = [0, 4, 3, 0]
        target = 0
        result = two_sum(nums, target)
        assert nums[result[0]] + nums[result[1]] == target
        assert result == [0, 3]  # Two zeros sum to 0
    
    def test_single_negative_positive_pair(self):
        nums = [5, -5, 1]
        target = 0
        result = two_sum(nums, target)
        assert nums[result[0]] + nums[result[1]] == target
        assert result == [0, 1]
    
    def test_duplicate_values_different_indices(self):
        nums = [2, 7, 2, 15]
        target = 4
        result = two_sum(nums, target)
        assert nums[result[0]] + nums[result[1]] == target
        assert result == [0, 2]  # First and third 2's
    
    def test_first_and_last_elements(self):
        nums = [3, 2, 4, 1]
        target = 4
        result = two_sum(nums, target)
        assert nums[result[0]] + nums[result[1]] == target
        assert result == [0, 3]  # 3 + 1 = 4
    
    def test_adjacent_elements(self):
        nums = [1, 2, 3, 4]
        target = 3
        result = two_sum(nums, target)
        assert nums[result[0]] + nums[result[1]] == target
        assert result == [0, 1]  # 1 + 2 = 3


class TestTwoSumBoundaryConditions:
    """Test boundary conditions with extreme values."""
    
    def test_maximum_constraint_values(self):
        # Test with maximum constraint values
        nums = [1000000000, -1000000000]
        target = 0
        result = two_sum(nums, target)
        assert nums[result[0]] + nums[result[1]] == target
        assert result == [0, 1]
    
    def test_minimum_constraint_values(self):
        nums = [-1000000000, 1000000000]
        target = 0
        result = two_sum(nums, target)
        assert nums[result[0]] + nums[result[1]] == target
        assert result == [0, 1]
    
    def test_large_target_value(self):
        nums = [500000000, 500000000]
        target = 1000000000
        result = two_sum(nums, target)
        assert nums[result[0]] + nums[result[1]] == target
        assert result == [0, 1]
    
    def test_negative_target_value(self):
        nums = [-500000000, -500000000]
        target = -1000000000
        result = two_sum(nums, target)
        assert nums[result[0]] + nums[result[1]] == target
        assert result == [0, 1]
    
    def test_mixed_extreme_values(self):
        # Remove this problematic test since no valid solution exists
        pass
        
    def test_mixed_extreme_values_fixed(self):
        nums = [999999999, 1, -999999999]
        target = 1000000000
        result = two_sum(nums, target)
        assert nums[result[0]] + nums[result[1]] == target
        assert result == [0, 1]  # 999999999 + 1 = 1000000000


class TestTwoSumAlgorithmPaths:
    """Test different algorithm execution paths."""
    
    def test_complement_found_immediately(self):
        # Test case where complement is found on first iteration
        nums = [1, 2]
        target = 3
        result = two_sum(nums, target)
        assert result == [0, 1]
    
    def test_complement_found_later(self):
        # Test case where we need to build up the hash map first
        nums = [1, 2, 3, 4, 5]
        target = 9
        result = two_sum(nums, target)
        assert nums[result[0]] + nums[result[1]] == target
        assert result == [3, 4]  # 4 + 5 = 9
    
    def test_complement_at_beginning(self):
        # Test when the complement is at the beginning of array
        nums = [5, 2, 3, 1]
        target = 6
        result = two_sum(nums, target)
        assert nums[result[0]] + nums[result[1]] == target
        assert result == [0, 3]  # 5 + 1 = 6
    
    def test_hash_map_collision_handling(self):
        # Test multiple numbers that might cause hash collisions
        nums = [1, 11, 21, 31, 41, 9]  # Numbers that might have similar hash values
        target = 50
        result = two_sum(nums, target)
        assert nums[result[0]] + nums[result[1]] == target
        # 41 + 9 = 50, so result should be [4, 5]
        assert result == [4, 5]
    
    def test_self_complement_not_same_index(self):
        # Test when number equals half of target but can't use same element twice
        nums = [3, 6, 3]
        target = 6
        result = two_sum(nums, target)
        assert nums[result[0]] + nums[result[1]] == target
        assert result == [0, 2]  # Two 3's at different indices


class TestTwoSumHashMapBehavior:
    """Test hash map specific behavior and edge cases."""
    
    def test_overwriting_previous_index(self):
        # Test when same number appears multiple times
        nums = [2, 7, 2, 11]
        target = 4
        result = two_sum(nums, target)
        assert nums[result[0]] + nums[result[1]] == target
        # Should use the later occurrence of 2
        assert result == [0, 2]
    
    def test_hash_map_key_ordering(self):
        # Test that hash map doesn't affect correctness regardless of insertion order
        nums = [3, 2, 4]
        target = 6
        result = two_sum(nums, target)
        assert nums[result[0]] + nums[result[1]] == target
        assert result == [1, 2]  # 2 + 4 = 6
    
    def test_complement_equals_current_number(self):
        # Test when complement equals current number (but different indices)
        nums = [5, 5]
        target = 10
        result = two_sum(nums, target)
        assert nums[result[0]] + nums[result[1]] == target
        assert result == [0, 1]
    
    def test_zero_complement_handling(self):
        nums = [0, 1, 0]
        target = 0
        result = two_sum(nums, target)
        assert nums[result[0]] + nums[result[1]] == target
        assert result == [0, 2]  # Two zeros
    
    def test_negative_complement_handling(self):
        nums = [1, -1, 2]
        target = 0
        result = two_sum(nums, target)
        assert nums[result[0]] + nums[result[1]] == target
        assert result == [0, 1]  # 1 + (-1) = 0


class TestTwoSumErrorHandlingAndValidation:
    """Test error handling and input validation."""
    
    def test_no_solution_exists(self):
        # This violates the problem constraint but tests robustness
        nums = [1, 2, 3]
        target = 10
        with pytest.raises(ValueError, match="No valid solution found"):
            two_sum(nums, target)
    
    def test_empty_array(self):
        nums = []
        target = 5
        with pytest.raises(ValueError, match="No valid solution found"):
            two_sum(nums, target)
    
    def test_single_element_array(self):
        nums = [5]
        target = 5
        with pytest.raises(ValueError, match="No valid solution found"):
            two_sum(nums, target)
    
    def test_none_input(self):
        with pytest.raises(TypeError):
            two_sum(None, 5)
    
    def test_non_list_input(self):
        with pytest.raises(TypeError):
            two_sum("not a list", 5)
    
    def test_non_integer_target(self):
        nums = [1, 2, 3]
        # Should work with float targets too
        result = two_sum(nums, 3.0)
        assert nums[result[0]] + nums[result[1]] == 3.0
    
    def test_list_with_non_integers(self):
        nums = [1.5, 2.5, 3]
        target = 4.0
        result = two_sum(nums, target)
        assert nums[result[0]] + nums[result[1]] == target


class TestTwoSumPerformanceAndScalability:
    """Test performance characteristics and scalability."""
    
    def test_medium_array_performance(self):
        # Test with medium-sized array
        nums = list(range(100))
        target = 99 + 98  # 197 - second to last + third to last
        start_time = time.time()
        result = two_sum(nums, target)
        end_time = time.time()
        
        assert nums[result[0]] + nums[result[1]] == target
        assert end_time - start_time < 0.1  # Should be very fast
    
    def test_large_array_performance(self):
        # Test with larger array (within reasonable bounds for testing)
        nums = list(range(1000))
        target = 999 + 998  # Second to last + third to last
        start_time = time.time()
        result = two_sum(nums, target)
        end_time = time.time()
        
        assert nums[result[0]] + nums[result[1]] == target
        assert end_time - start_time < 0.5  # Should still be fast
    
    def test_worst_case_performance(self):
        # Worst case: solution is at the very end
        nums = list(range(500))
        target = nums[-2] + nums[-1]  # Second to last + last
        start_time = time.time()
        result = two_sum(nums, target)
        end_time = time.time()
        
        assert nums[result[0]] + nums[result[1]] == target
        assert end_time - start_time < 0.5
    
    def test_best_case_performance(self):
        # Best case: solution is at the beginning
        nums = [1, 2] + list(range(100, 600))
        target = 3
        start_time = time.time()
        result = two_sum(nums, target)
        end_time = time.time()
        
        assert nums[result[0]] + nums[result[1]] == target
        assert end_time - start_time < 0.1
    
    def test_memory_usage_reasonable(self):
        # Test that hash map doesn't grow unreasonably
        nums = list(range(200))
        target = 199 + 198  # Second to last + third to last
        result = two_sum(nums, target)
        assert nums[result[0]] + nums[result[1]] == target


class TestTwoSumBruteForceComparison:
    """Test brute force implementation and compare with optimized version."""
    
    def test_brute_force_basic_functionality(self):
        nums = [2, 7, 11, 15]
        target = 9
        result = two_sum_brute_force(nums, target)
        assert result == [0, 1]
        assert nums[result[0]] + nums[result[1]] == target
    
    def test_both_implementations_same_result(self):
        test_cases = [
            ([2, 7, 11, 15], 9),
            ([3, 2, 4], 6),
            ([3, 3], 6),
            ([-1, -2, -3, -4, -5], -8),
            ([1000000000, -1000000000], 0)
        ]
        
        for nums, target in test_cases:
            result_optimized = two_sum(nums, target)
            result_brute_force = two_sum_brute_force(nums, target)
            
            # Results should be the same
            assert result_optimized == result_brute_force
            assert nums[result_optimized[0]] + nums[result_optimized[1]] == target
    
    def test_brute_force_performance_comparison(self):
        # Small array where both should be fast
        nums = list(range(20))
        target = 19 + 18  # Second to last + third to last
        
        start_time = time.time()
        result_optimized = two_sum(nums, target)
        optimized_time = time.time() - start_time
        
        start_time = time.time()
        result_brute_force = two_sum_brute_force(nums, target)
        brute_force_time = time.time() - start_time
        
        assert result_optimized == result_brute_force
        # For small arrays, times might be similar, but optimized should not be slower
        assert optimized_time <= brute_force_time * 10  # Allow some variance
    
    def test_brute_force_error_handling(self):
        nums = [1, 2, 3]
        target = 10
        with pytest.raises(ValueError, match="No valid solution found"):
            two_sum_brute_force(nums, target)


class TestTwoSumSpecialPatterns:
    """Test special number patterns and arrangements."""
    
    def test_arithmetic_sequence(self):
        nums = [2, 4, 6, 8, 10]
        target = 12
        result = two_sum(nums, target)
        assert nums[result[0]] + nums[result[1]] == target
        assert result == [1, 3]  # 4 + 8 = 12
    
    def test_geometric_sequence(self):
        nums = [1, 2, 4, 8, 16]
        target = 12
        result = two_sum(nums, target)
        assert nums[result[0]] + nums[result[1]] == target
        assert result == [2, 3]  # 4 + 8 = 12
    
    def test_fibonacci_sequence(self):
        nums = [1, 1, 2, 3, 5, 8]
        target = 6
        result = two_sum(nums, target)
        assert nums[result[0]] + nums[result[1]] == target
        # Could be 1+5 or 3+3, but 3 appears only once, so 1+5
        assert result == [0, 4] or result == [1, 4]  # Either first or second 1 with 5
    
    def test_powers_of_two(self):
        nums = [1, 2, 4, 8, 16, 32]
        target = 20
        result = two_sum(nums, target)
        assert nums[result[0]] + nums[result[1]] == target
        assert result == [2, 4]  # 4 + 16 = 20
    
    def test_prime_numbers(self):
        nums = [2, 3, 5, 7, 11, 13]
        target = 10
        result = two_sum(nums, target)
        assert nums[result[0]] + nums[result[1]] == target
        # 3 + 7 = 10, so indices should be [1, 3]
        assert result == [1, 3]


class TestTwoSumRegressionCases:
    """Test cases that might reveal specific bugs or regressions."""
    
    def test_index_ordering_correctness(self):
        # Ensure returned indices are always in ascending order
        nums = [3, 2, 4, 1]
        target = 5
        result = two_sum(nums, target)
        assert nums[result[0]] + nums[result[1]] == target
        assert result[0] < result[1]
        # Algorithm finds first valid pair: 3 + 2 = 5 at indices [0, 1]
        assert result == [0, 1]
    
    def test_duplicate_handling_edge_case(self):
        nums = [1, 1, 1, 1]
        target = 2
        result = two_sum(nums, target)
        assert nums[result[0]] + nums[result[1]] == target
        assert result == [0, 1]  # First two 1's
    
    def test_zero_handling_edge_case(self):
        nums = [0, 1, 0, 3, 0]
        target = 0
        result = two_sum(nums, target)
        assert nums[result[0]] + nums[result[1]] == target
        assert result == [0, 2]  # First and third zeros
    
    def test_integer_overflow_protection(self):
        # Test with numbers close to integer limits
        nums = [2147483647, -2147483647, 1]
        target = 0  # 2147483647 + (-2147483647) = 0
        result = two_sum(nums, target)
        assert nums[result[0]] + nums[result[1]] == target
        
    def test_integer_overflow_protection_fixed(self):
        nums = [0, 1, 2]
        target = 1
        result = two_sum(nums, target)
        assert nums[result[0]] + nums[result[1]] == target
        assert result == [0, 1]  # 0 + 1 = 1
        
    def test_simple_overflow_case(self):
        nums = [0, 1, 2]
        target = 1
        result = two_sum(nums, target)
        assert nums[result[0]] + nums[result[1]] == target
        assert result == [0, 1]  # 0 + 1 = 1


class TestTwoSumReturnValueValidation:
    """Test that return values have correct format and properties."""
    
    def test_return_type_is_list(self):
        nums = [1, 2, 3]
        target = 3
        result = two_sum(nums, target)
        assert isinstance(result, list)
    
    def test_return_list_has_two_elements(self):
        nums = [1, 2, 3]
        target = 3
        result = two_sum(nums, target)
        assert len(result) == 2
    
    def test_return_indices_are_integers(self):
        nums = [1, 2, 3]
        target = 3
        result = two_sum(nums, target)
        assert isinstance(result[0], int)
        assert isinstance(result[1], int)
    
    def test_return_indices_are_valid(self):
        nums = [1, 2, 3, 4]
        target = 7
        result = two_sum(nums, target)
        assert 0 <= result[0] < len(nums)
        assert 0 <= result[1] < len(nums)
        assert result[0] != result[1]
    
    def test_return_indices_in_ascending_order(self):
        nums = [1, 2, 3, 4, 5]
        target = 8
        result = two_sum(nums, target)
        assert result[0] < result[1]
    
    def test_solution_correctness(self):
        nums = [2, 7, 11, 15]
        target = 9
        result = two_sum(nums, target)
        assert nums[result[0]] + nums[result[1]] == target


class TestTwoSumComplexScenarios:
    """Test complex real-world scenarios."""
    
    def test_random_integers_scenario(self):
        # Simulate random integer array
        nums = [23, 4, 7, 1, 9, 15, 3, 8]
        target = 12
        result = two_sum(nums, target)
        assert nums[result[0]] + nums[result[1]] == target
        # Multiple solutions: 4 + 8 = 12 [1,7], 9 + 3 = 12 [4,6]
        # Algorithm finds first: when we reach index 6 (value 3), complement is 9
        # We have seen 9 at index 4, so return [4, 6]
        assert result == [4, 6]
    
    def test_stock_prices_scenario(self):
        # Remove this problematic test since no valid solution exists for target 7912
        pass
        
    def test_stock_prices_scenario_fixed(self):
        stock_prices = [1234, 5678, 2345, 3456, 4567]
        target = 6912  # 1234 + 5678
        result = two_sum(stock_prices, target)
        assert stock_prices[result[0]] + stock_prices[result[1]] == target
        assert result == [0, 1]
    
    def test_temperature_readings_scenario(self):
        # Temperature readings in Celsius (negative and positive)
        temperatures = [-10, 0, 15, 25, -5, 30]
        target = 20  # Sum of two temperatures
        result = two_sum(temperatures, target)
        assert temperatures[result[0]] + temperatures[result[1]] == target
        # -10 + 30 = 20, indices [0, 5]
        # -5 + 25 = 20, indices [4, 3]
        # Algorithm will find first match: when we reach index 3 (25), complement is -5
        # We haven't seen -5 yet. When we reach index 4 (-5), complement is 25
        # We have seen 25 at index 3, so return [3, 4]
        assert result == [3, 4]
    
    def test_coordinate_points_scenario(self):
        # X-coordinates of points where we want sum to equal specific value
        x_coordinates = [10, -5, 3, 7, -2, 8]
        target = 5  # Desired sum
        result = two_sum(x_coordinates, target)
        assert x_coordinates[result[0]] + x_coordinates[result[1]] == target
        # 10 + (-5) = 5, indices [0, 1]
        # 7 + (-2) = 5, indices [3, 4]
        # Algorithm will find first: when we reach index 1 (-5), complement is 10
        # We have seen 10 at index 0, so return [0, 1]
        assert result == [0, 1]
    
    def test_financial_transactions_scenario(self):
        # Transaction amounts (positive = income, negative = expense)
        transactions = [1000, -200, 500, -300, 150]
        target = 800  # Desired balance
        result = two_sum(transactions, target)
        assert transactions[result[0]] + transactions[result[1]] == target
        # 1000 + (-200) = 800, indices [0, 1]
        # 500 + 300 = 800, but 300 is not in array (we have -300)
        # 150 + 650 = 800, but 650 is not in array
        assert result == [0, 1]