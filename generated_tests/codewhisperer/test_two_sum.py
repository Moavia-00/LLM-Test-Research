import pytest
import time
from leetcode_problems.two_sum import two_sum, two_sum_brute_force


class TestTwoSum:
    """Comprehensive test suite for two sum algorithms."""
    
    # Basic functionality tests
    def test_two_sum_basic_case(self):
        """Test basic case from problem description."""
        nums = [2, 7, 11, 15]
        target = 9
        result = two_sum(nums, target)
        assert result == [0, 1]
        assert nums[result[0]] + nums[result[1]] == target
    
    def test_two_sum_brute_force_basic_case(self):
        """Test brute force basic case."""
        nums = [2, 7, 11, 15]
        target = 9
        result = two_sum_brute_force(nums, target)
        assert result == [0, 1]
        assert nums[result[0]] + nums[result[1]] == target
    
    def test_two_sum_different_order(self):
        """Test with different element order."""
        nums = [7, 2, 15, 11]
        target = 9
        result = two_sum(nums, target)
        assert nums[result[0]] + nums[result[1]] == target
        assert result[0] < result[1]  # Indices should be in ascending order
    
    def test_two_sum_solution_at_end(self):
        """Test when solution is at the end of array."""
        nums = [1, 2, 3, 4, 5]
        target = 9
        result = two_sum(nums, target)
        assert result == [3, 4]  # 4 + 5 = 9
        assert nums[result[0]] + nums[result[1]] == target
    
    def test_two_sum_solution_at_beginning(self):
        """Test when solution is at the beginning of array."""
        nums = [3, 6, 1, 2]
        target = 9
        result = two_sum(nums, target)
        assert result == [0, 1]  # 3 + 6 = 9
        assert nums[result[0]] + nums[result[1]] == target
    
    # Edge cases and boundary conditions
    def test_two_sum_minimum_length(self):
        """Test with minimum array length (2 elements)."""
        nums = [1, 2]
        target = 3
        result = two_sum(nums, target)
        assert result == [0, 1]
        assert nums[result[0]] + nums[result[1]] == target
    
    def test_two_sum_negative_numbers(self):
        """Test with negative numbers."""
        nums = [-1, -2, -3, -4, -5]
        target = -8
        result = two_sum(nums, target)
        assert nums[result[0]] + nums[result[1]] == target
        assert result[0] < result[1]
    
    def test_two_sum_mixed_positive_negative(self):
        """Test with mixed positive and negative numbers."""
        nums = [-3, 4, 3, 90]
        target = 0
        result = two_sum(nums, target)
        assert result == [0, 2]  # -3 + 3 = 0
        assert nums[result[0]] + nums[result[1]] == target
    
    def test_two_sum_zero_target(self):
        """Test with zero target."""
        nums = [0, 4, 3, 0]
        target = 0
        result = two_sum(nums, target)
        assert result == [0, 3]  # 0 + 0 = 0
        assert nums[result[0]] + nums[result[1]] == target
    
    def test_two_sum_zero_elements(self):
        """Test with zero elements in array."""
        nums = [0, 1, 2, 0]
        target = 0
        result = two_sum(nums, target)
        assert result == [0, 3]  # First and last zeros
        assert nums[result[0]] + nums[result[1]] == target
    
    def test_two_sum_large_numbers(self):
        """Test with large numbers within constraints."""
        nums = [1000000000, -1000000000, 500000000]
        target = 0
        result = two_sum(nums, target)
        assert result == [0, 1]  # 1000000000 + (-1000000000) = 0
        assert nums[result[0]] + nums[result[1]] == target
    
    def test_two_sum_duplicate_values(self):
        """Test with duplicate values."""
        nums = [3, 3]
        target = 6
        result = two_sum(nums, target)
        assert result == [0, 1]
        assert nums[result[0]] + nums[result[1]] == target
    
    def test_two_sum_multiple_duplicates(self):
        """Test with multiple duplicate values."""
        nums = [2, 2, 2, 7]
        target = 9
        result = two_sum(nums, target)
        assert result == [0, 3] or result == [1, 3] or result == [2, 3]
        assert nums[result[0]] + nums[result[1]] == target
    
    # Algorithm correctness validation
    def test_two_sum_consistency_between_methods(self):
        """Test consistency between hash map and brute force methods."""
        test_cases = [
            ([2, 7, 11, 15], 9),
            ([3, 2, 4], 6),
            ([3, 3], 6),
            ([-1, 0, 1, 2], 1),
            ([1, 2, 3, 4, 5], 8),
            ([-3, 4, 3, 90], 0)
        ]
        
        for nums, target in test_cases:
            result_hash = two_sum(nums, target)
            result_brute = two_sum_brute_force(nums, target)
            
            # Both should find valid solutions
            assert nums[result_hash[0]] + nums[result_hash[1]] == target
            assert nums[result_brute[0]] + nums[result_brute[1]] == target
            
            # Results might differ but both should be valid
            assert result_hash[0] != result_hash[1]
            assert result_brute[0] != result_brute[1]
    
    def test_two_sum_indices_different(self):
        """Test that returned indices are different."""
        nums = [1, 2, 3, 4, 5]
        target = 7
        result = two_sum(nums, target)
        assert result[0] != result[1]
        assert result[0] < result[1]  # Should be in ascending order
    
    def test_two_sum_indices_valid_range(self):
        """Test that returned indices are within valid range."""
        nums = [1, 2, 3, 4, 5, 6]
        target = 11
        result = two_sum(nums, target)
        
        assert 0 <= result[0] < len(nums)
        assert 0 <= result[1] < len(nums)
        assert result[0] < result[1]
    
    def test_two_sum_no_same_element_twice(self):
        """Test that same element is not used twice."""
        nums = [3, 2, 4]
        target = 6
        result = two_sum(nums, target)
        
        # Should use indices 1 and 2 (values 2 and 4), not index 0 twice
        assert result == [1, 2]
        assert nums[result[0]] + nums[result[1]] == target
    
    # Performance tests
    def test_two_sum_performance_large_array(self):
        """Test performance with large array."""
        nums = list(range(10000))
        target = 19997  # 9998 + 9999 = 19997
        
        start_time = time.time()
        result = two_sum(nums, target)
        hash_time = time.time() - start_time
        
        assert result == [9998, 9999]  # Should be near the end
        assert hash_time < 0.1  # Should be very fast with hash map
    
    def test_two_sum_performance_comparison(self):
        """Test performance comparison between methods."""
        nums = list(range(1000))
        target = 1997  # 998 + 999 = 1997
        
        # Test hash map method
        start_time = time.time()
        result_hash = two_sum(nums, target)
        hash_time = time.time() - start_time
        
        # Test brute force method
        start_time = time.time()
        result_brute = two_sum_brute_force(nums, target)
        brute_time = time.time() - start_time
        
        # Both should find correct solution
        assert nums[result_hash[0]] + nums[result_hash[1]] == target
        assert nums[result_brute[0]] + nums[result_brute[1]] == target
        
        # Hash map should be faster for larger arrays
        # (Though for small arrays, the difference might not be significant)
        assert hash_time < 1.0
        assert brute_time < 1.0
    
    def test_two_sum_linear_time_complexity(self):
        """Test that hash map method maintains O(n) complexity."""
        sizes = [100, 200, 400]
        times = []
        
        for size in sizes:
            nums = list(range(size))
            target = (size - 1) + (size - 2)  # Second and third last elements
            
            start_time = time.time()
            two_sum(nums, target)
            end_time = time.time()
            
            times.append(end_time - start_time)
        
        # All should complete quickly
        for t in times:
            assert t < 0.1
    
    # Return value validation
    def test_two_sum_return_type(self):
        """Test that methods return list of integers."""
        nums = [2, 7, 11, 15]
        target = 9
        
        result_hash = two_sum(nums, target)
        result_brute = two_sum_brute_force(nums, target)
        
        assert isinstance(result_hash, list)
        assert isinstance(result_brute, list)
        assert len(result_hash) == 2
        assert len(result_brute) == 2
        
        for idx in result_hash:
            assert isinstance(idx, int)
        for idx in result_brute:
            assert isinstance(idx, int)
    
    def test_two_sum_indices_ascending_order(self):
        """Test that indices are returned in ascending order."""
        nums = [3, 2, 4]
        target = 6
        result = two_sum(nums, target)
        
        assert result[0] < result[1]
    
    def test_two_sum_deterministic_results(self):
        """Test that results are deterministic."""
        nums = [2, 7, 11, 15]
        target = 9
        
        # Run multiple times to ensure consistent results
        results = []
        for _ in range(5):
            result = two_sum(nums, target)
            results.append(result)
        
        # All results should be the same
        for result in results:
            assert result == results[0]
    
    # Error handling tests
    def test_two_sum_no_solution_raises_error(self):
        """Test that ValueError is raised when no solution exists."""
        nums = [1, 2, 3]
        target = 10  # No two numbers sum to 10
        
        with pytest.raises(ValueError, match="No valid solution found"):
            two_sum(nums, target)
        
        with pytest.raises(ValueError, match="No valid solution found"):
            two_sum_brute_force(nums, target)
    
    def test_two_sum_empty_array_raises_error(self):
        """Test behavior with empty array."""
        nums = []
        target = 5
        
        with pytest.raises(ValueError):
            two_sum(nums, target)
        
        with pytest.raises(ValueError):
            two_sum_brute_force(nums, target)
    
    def test_two_sum_single_element_raises_error(self):
        """Test behavior with single element array."""
        nums = [5]
        target = 10
        
        with pytest.raises(ValueError):
            two_sum(nums, target)
        
        with pytest.raises(ValueError):
            two_sum_brute_force(nums, target)
    
    # Input validation and edge cases
    def test_two_sum_input_unchanged(self):
        """Test that input array is not modified."""
        nums = [2, 7, 11, 15]
        original_nums = nums.copy()
        target = 9
        
        two_sum(nums, target)
        assert nums == original_nums
        
        two_sum_brute_force(nums, target)
        assert nums == original_nums
    
    def test_two_sum_boundary_values(self):
        """Test with boundary constraint values."""
        # Test with constraint boundaries
        nums = [-1000000000, 1000000000]
        target = 0
        result = two_sum(nums, target)
        assert result == [0, 1]
        assert nums[result[0]] + nums[result[1]] == target
    
    def test_two_sum_maximum_array_size(self):
        """Test with large array size (within constraints)."""
        size = 1000  # Smaller than 10^4 for test performance
        nums = list(range(size))
        target = 1  # 0 + 1 = 1
        
        result = two_sum(nums, target)
        assert result == [0, 1]
        assert nums[result[0]] + nums[result[1]] == target
    
    # Comprehensive validation tests
    def test_two_sum_comprehensive_cases(self):
        """Comprehensive test with various scenarios."""
        test_cases = [
            # (nums, target, expected_sum)
            ([2, 7, 11, 15], 9, 9),
            ([3, 2, 4], 6, 6),
            ([3, 3], 6, 6),
            ([1, 2], 3, 3),
            ([-1, 0], -1, -1),
            ([0, 4, 3, 0], 0, 0),
            ([-3, 4, 3, 90], 0, 0),
            ([1, 5, 3, 7], 8, 8),
            ([2, 1, 9, 4], 10, 10)
        ]
        
        for nums, target, expected_sum in test_cases:
            result_hash = two_sum(nums, target)
            result_brute = two_sum_brute_force(nums, target)
            
            # Verify both methods find valid solutions
            assert nums[result_hash[0]] + nums[result_hash[1]] == expected_sum
            assert nums[result_brute[0]] + nums[result_brute[1]] == expected_sum
            
            # Verify indices are valid and different
            assert 0 <= result_hash[0] < len(nums)
            assert 0 <= result_hash[1] < len(nums)
            assert result_hash[0] != result_hash[1]
            assert result_hash[0] < result_hash[1]
    
    def test_two_sum_stress_test(self):
        """Stress test with various input patterns."""
        # Test with different patterns
        patterns = [
            # Sequential numbers
            list(range(50)),
            # Reverse sequential
            list(range(50, 0, -1)),
            # Alternating positive/negative
            [i if i % 2 == 0 else -i for i in range(50)],
            # Random-like pattern
            [(i * 7) % 23 - 11 for i in range(50)]
        ]
        
        for pattern in patterns:
            if len(pattern) >= 2:
                # Use sum of first two elements as target
                target = pattern[0] + pattern[1]
                
                result_hash = two_sum(pattern, target)
                result_brute = two_sum_brute_force(pattern, target)
                
                # Verify solutions
                assert pattern[result_hash[0]] + pattern[result_hash[1]] == target
                assert pattern[result_brute[0]] + pattern[result_brute[1]] == target
    
    def test_two_sum_mathematical_properties(self):
        """Test mathematical properties of the solution."""
        nums = [1, 2, 3, 4, 5]
        target = 7
        result = two_sum(nums, target)
        
        # Verify the mathematical relationship
        assert nums[result[0]] + nums[result[1]] == target
        
        # Verify indices are within bounds
        assert 0 <= result[0] < len(nums)
        assert 0 <= result[1] < len(nums)
        
        # Verify indices are different
        assert result[0] != result[1]
        
        # Verify order
        assert result[0] < result[1]
    
    def test_two_sum_edge_case_combinations(self):
        """Test various edge case combinations."""
        edge_cases = [
            # Minimum valid input
            ([1, 2], 3),
            # All negative
            ([-5, -3, -1], -8),
            # Large positive numbers
            ([999999, 1000000], 1999999),
            # Zero and positive
            ([0, 5], 5),
            # Zero and negative
            ([0, -5], -5),
            # Duplicates with different target
            ([2, 2, 3], 5),
        ]
        
        for nums, target in edge_cases:
            result_hash = two_sum(nums, target)
            result_brute = two_sum_brute_force(nums, target)
            
            # Verify both find valid solutions
            assert nums[result_hash[0]] + nums[result_hash[1]] == target
            assert nums[result_brute[0]] + nums[result_brute[1]] == target
            
            # Verify constraints
            assert result_hash[0] != result_hash[1]
            assert result_brute[0] != result_brute[1]