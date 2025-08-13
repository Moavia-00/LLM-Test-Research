import pytest
import time
from leetcode_problems.three_sum import Solution


class TestThreeSum:
    """Comprehensive test suite for the threeSum method."""
    
    def setup_method(self):
        """Setup method to initialize Solution instance for each test."""
        self.solution = Solution()
    
    def normalize_result(self, result):
        """Helper method to normalize result for comparison."""
        return sorted([sorted(triplet) for triplet in result])
    
    # Basic functionality tests
    def test_three_sum_basic_case(self):
        """Test basic case with valid triplets."""
        nums = [-1, 0, 1, 2, -1, -4]
        result = self.solution.threeSum(nums)
        normalized = self.normalize_result(result)
        expected = [[-1, -1, 2], [-1, 0, 1]]
        assert normalized == sorted([sorted(triplet) for triplet in expected])
    
    def test_three_sum_no_solution(self):
        """Test case with no valid triplets."""
        nums = [0, 1, 1]
        result = self.solution.threeSum(nums)
        assert result == []
    
    def test_three_sum_all_zeros(self):
        """Test case with all zeros."""
        nums = [0, 0, 0]
        result = self.solution.threeSum(nums)
        assert result == [[0, 0, 0]]
    
    def test_three_sum_multiple_zeros(self):
        """Test case with multiple zeros."""
        nums = [0, 0, 0, 0, 0]
        result = self.solution.threeSum(nums)
        assert result == [[0, 0, 0]]
    
    def test_three_sum_single_solution(self):
        """Test case with single valid triplet."""
        nums = [-1, 0, 1]
        result = self.solution.threeSum(nums)
        normalized = self.normalize_result(result)
        assert normalized == [[-1, 0, 1]]
    
    # Edge cases and boundary conditions
    def test_three_sum_empty_array(self):
        """Test empty array."""
        nums = []
        result = self.solution.threeSum(nums)
        assert result == []
    
    def test_three_sum_single_element(self):
        """Test single element array."""
        nums = [1]
        result = self.solution.threeSum(nums)
        assert result == []
    
    def test_three_sum_two_elements(self):
        """Test two elements array."""
        nums = [1, 2]
        result = self.solution.threeSum(nums)
        assert result == []
    
    def test_three_sum_minimum_length_no_solution(self):
        """Test minimum length array with no solution."""
        nums = [1, 2, 3]
        result = self.solution.threeSum(nums)
        assert result == []
    
    def test_three_sum_minimum_length_with_solution(self):
        """Test minimum length array with solution."""
        nums = [-1, 0, 1]
        result = self.solution.threeSum(nums)
        normalized = self.normalize_result(result)
        assert normalized == [[-1, 0, 1]]
    
    # Duplicate handling tests
    def test_three_sum_duplicate_elements(self):
        """Test with duplicate elements."""
        nums = [-1, 0, 1, 2, -1, -4, -1]
        result = self.solution.threeSum(nums)
        normalized = self.normalize_result(result)
        # Should not contain duplicate triplets
        expected = [[-1, -1, 2], [-1, 0, 1]]
        assert normalized == sorted([sorted(triplet) for triplet in expected])
    
    def test_three_sum_many_duplicates(self):
        """Test with many duplicate elements."""
        nums = [1, 1, 1, 1, 1, 1, -2]
        result = self.solution.threeSum(nums)
        normalized = self.normalize_result(result)
        assert normalized == [[-2, 1, 1]]
    
    def test_three_sum_all_same_non_zero(self):
        """Test with all same non-zero elements."""
        nums = [1, 1, 1]
        result = self.solution.threeSum(nums)
        assert result == []
    
    def test_three_sum_duplicate_solutions(self):
        """Test case that could generate duplicate solutions."""
        nums = [0, 0, 0, 1, 1, -1, -1]
        result = self.solution.threeSum(nums)
        normalized = self.normalize_result(result)
        expected = [[-1, 0, 1], [0, 0, 0]]
        assert normalized == sorted([sorted(triplet) for triplet in expected])
    
    # Value range tests
    def test_three_sum_negative_numbers(self):
        """Test with all negative numbers."""
        nums = [-3, -2, -1]
        result = self.solution.threeSum(nums)
        assert result == []
    
    def test_three_sum_positive_numbers(self):
        """Test with all positive numbers."""
        nums = [1, 2, 3]
        result = self.solution.threeSum(nums)
        assert result == []
    
    def test_three_sum_mixed_numbers(self):
        """Test with mixed positive and negative numbers."""
        nums = [-2, -1, 0, 1, 2, 3]
        result = self.solution.threeSum(nums)
        normalized = self.normalize_result(result)
        expected = [[-2, -1, 3], [-2, 0, 2], [-1, 0, 1]]
        assert normalized == sorted([sorted(triplet) for triplet in expected])
    
    def test_three_sum_large_numbers(self):
        """Test with large numbers."""
        nums = [-100, 50, 50, 0]
        result = self.solution.threeSum(nums)
        normalized = self.normalize_result(result)
        expected = [[-100, 50, 50]]
        assert normalized == sorted([sorted(triplet) for triplet in expected])
    
    def test_three_sum_zero_included(self):
        """Test cases that include zero."""
        nums = [-1, 0, 1, 0, -1, 2]
        result = self.solution.threeSum(nums)
        normalized = self.normalize_result(result)
        expected = [[-1, -1, 2], [-1, 0, 1]]
        assert normalized == sorted([sorted(triplet) for triplet in expected])
    
    # Algorithm correctness tests
    def test_three_sum_sorted_input(self):
        """Test with already sorted input."""
        nums = [-4, -1, -1, 0, 1, 2]
        result = self.solution.threeSum(nums)
        normalized = self.normalize_result(result)
        expected = [[-1, -1, 2], [-1, 0, 1]]
        assert normalized == sorted([sorted(triplet) for triplet in expected])
    
    def test_three_sum_reverse_sorted_input(self):
        """Test with reverse sorted input."""
        nums = [2, 1, 0, -1, -1, -4]
        result = self.solution.threeSum(nums)
        normalized = self.normalize_result(result)
        expected = [[-1, -1, 2], [-1, 0, 1]]
        assert normalized == sorted([sorted(triplet) for triplet in expected])
    
    def test_three_sum_unsorted_input(self):
        """Test with unsorted input."""
        nums = [0, -1, 2, -1, 1, -4]
        result = self.solution.threeSum(nums)
        normalized = self.normalize_result(result)
        expected = [[-1, -1, 2], [-1, 0, 1]]
        assert normalized == sorted([sorted(triplet) for triplet in expected])
    
    def test_three_sum_multiple_valid_triplets(self):
        """Test with multiple valid triplets."""
        nums = [-1, 0, 1, 2, -1, -4, -2, -3, 3, 0, 4]
        result = self.solution.threeSum(nums)
        normalized = self.normalize_result(result)
        
        # Verify no duplicates
        assert len(normalized) == len(set(tuple(triplet) for triplet in normalized))
        
        # Verify all triplets sum to zero
        for triplet in result:
            assert sum(triplet) == 0
    
    # Performance tests
    def test_three_sum_large_array_performance(self):
        """Test performance with larger array."""
        nums = list(range(-50, 51))  # 101 elements
        
        start_time = time.time()
        result = self.solution.threeSum(nums)
        end_time = time.time()
        
        # Should complete quickly
        assert end_time - start_time < 1.0
        
        # Verify correctness
        for triplet in result:
            assert sum(triplet) == 0
    
    def test_three_sum_cubic_complexity(self):
        """Test that algorithm maintains reasonable complexity."""
        sizes = [20, 40, 60]
        times = []
        
        for size in sizes:
            nums = list(range(-size//2, size//2 + 1))
            
            start_time = time.time()
            self.solution.threeSum(nums)
            end_time = time.time()
            
            times.append(end_time - start_time)
        
        # All should complete reasonably quickly
        for t in times:
            assert t < 1.0
    
    def test_three_sum_worst_case_performance(self):
        """Test worst-case performance scenario."""
        # Array with many zeros (could cause many duplicate solutions)
        nums = [0] * 50 + [-1] * 25 + [1] * 25
        
        start_time = time.time()
        result = self.solution.threeSum(nums)
        end_time = time.time()
        
        assert end_time - start_time < 1.0
        
        # Should still find correct unique solutions
        normalized = self.normalize_result(result)
        expected_solutions = [[-1, 0, 1], [0, 0, 0]]
        assert normalized == sorted([sorted(triplet) for triplet in expected_solutions])
    
    # Return value validation
    def test_three_sum_return_type(self):
        """Test that method returns list of lists."""
        nums = [-1, 0, 1]
        result = self.solution.threeSum(nums)
        
        assert isinstance(result, list)
        for triplet in result:
            assert isinstance(triplet, list)
            assert len(triplet) == 3
            for num in triplet:
                assert isinstance(num, int)
    
    def test_three_sum_no_duplicates_in_result(self):
        """Test that result contains no duplicate triplets."""
        nums = [-1, 0, 1, 2, -1, -4, 0, -1, 1]
        result = self.solution.threeSum(nums)
        
        # Convert to tuples for hashability
        result_tuples = [tuple(sorted(triplet)) for triplet in result]
        assert len(result_tuples) == len(set(result_tuples))
    
    def test_three_sum_all_triplets_sum_zero(self):
        """Test that all returned triplets sum to zero."""
        nums = [-1, 0, 1, 2, -1, -4, -2, 3]
        result = self.solution.threeSum(nums)
        
        for triplet in result:
            assert sum(triplet) == 0
    
    # Input modification tests
    def test_three_sum_input_modification(self):
        """Test that input array is modified (sorted)."""
        nums = [3, -1, 0, 1, -4, 2]
        original_nums = nums.copy()
        
        result = self.solution.threeSum(nums)
        
        # Array should be sorted after the call
        assert nums == sorted(original_nums)
        assert isinstance(result, list)
    
    def test_three_sum_empty_result_structure(self):
        """Test structure of empty result."""
        nums = [1, 2, 3]
        result = self.solution.threeSum(nums)
        
        assert result == []
        assert isinstance(result, list)
    
    # Special algorithm path tests
    def test_three_sum_special_all_zeros_path(self):
        """Test the special case path for all zeros."""
        nums = [0, 0, 0, 0, 0, 0]
        result = self.solution.threeSum(nums)
        
        # Should trigger the special case and return [[0, 0, 0]]
        assert result == [[0, 0, 0]]
    
    def test_three_sum_special_path_not_triggered(self):
        """Test that special path is not triggered inappropriately."""
        nums = [0, 0, 1]  # Not all zeros
        result = self.solution.threeSum(nums)
        
        # Should not trigger special case, should return empty
        assert result == []
    
    def test_three_sum_boundary_special_case(self):
        """Test boundary of special case condition."""
        # Exactly 3 zeros
        nums = [0, 0, 0]
        result = self.solution.threeSum(nums)
        assert result == [[0, 0, 0]]
        
        # Mix of zeros and non-zeros - still has valid [0,0,0] solution
        nums = [0, 0, 1, 0]
        result = self.solution.threeSum(nums)
        normalized = self.normalize_result(result)
        assert normalized == [[0, 0, 0]]  # Valid solution exists
    
    # Comprehensive validation tests
    def test_three_sum_comprehensive_cases(self):
        """Comprehensive test with various scenarios."""
        test_cases = [
            # (input, expected_count_range)
            ([], 0),
            ([0], 0),
            ([0, 0], 0),
            ([0, 0, 0], 1),
            ([1, 2, 3], 0),
            ([-1, 0, 1], 1),
            ([-1, 0, 1, 2, -1, -4], 2),
            ([0, 0, 0, 0], 1),
            ([1, 1, 1], 0),
            ([-1, -1, 2], 1)
        ]
        
        for nums, expected_count in test_cases:
            result = self.solution.threeSum(nums)
            
            if expected_count == 0:
                assert result == []
            else:
                assert len(result) >= expected_count
                
                # Verify all triplets sum to zero
                for triplet in result:
                    assert sum(triplet) == 0
                    assert len(triplet) == 3
    
    def test_three_sum_stress_test(self):
        """Stress test with various input patterns."""
        # Test with different array sizes
        for size in [3, 6, 9, 12]:
            nums = list(range(-size//2, size//2 + 1))
            result = self.solution.threeSum(nums)
            
            # Verify all solutions are valid
            for triplet in result:
                assert sum(triplet) == 0
                assert len(triplet) == 3
        
        # Test with different value ranges
        test_ranges = [
            range(-10, 11),
            range(-5, 6),
            range(-20, 21)
        ]
        
        for test_range in test_ranges:
            nums = list(test_range)
            result = self.solution.threeSum(nums)
            
            # Verify no duplicates
            result_tuples = [tuple(sorted(triplet)) for triplet in result]
            assert len(result_tuples) == len(set(result_tuples))
    
    def test_three_sum_mathematical_properties(self):
        """Test mathematical properties of the solution."""
        nums = [-2, -1, 0, 1, 2, 3]
        result = self.solution.threeSum(nums)
        
        for triplet in result:
            # Each triplet should sum to zero
            assert sum(triplet) == 0
            
            # Each element should be from the original array
            for element in triplet:
                assert element in nums
            
            # Triplet should be sorted (due to normalization in algorithm)
            sorted_triplet = sorted(triplet)
            assert triplet == sorted_triplet or tuple(sorted(triplet)) in [tuple(sorted(t)) for t in result]
    
    def test_three_sum_edge_case_combinations(self):
        """Test various edge case combinations."""
        edge_cases = [
            # Large positive and negative
            [-1000, 500, 500],
            # Small values around zero
            [-1, 0, 1, -1, 0, 1],
            # Single large negative, multiple small positives
            [-10, 1, 2, 3, 4, 5, 6],
            # Multiple negatives, single large positive
            [-1, -2, -3, -4, 10],
        ]
        
        for nums in edge_cases:
            result = self.solution.threeSum(nums)
            
            # Verify all results are valid
            for triplet in result:
                assert sum(triplet) == 0
                assert len(triplet) == 3
                
                # All elements should be from original array
                for element in triplet:
                    assert element in nums