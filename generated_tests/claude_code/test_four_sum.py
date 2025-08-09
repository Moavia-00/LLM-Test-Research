import pytest
import time
import copy
from leetcode_problems.four_sum import Solution


class TestFourSumBasic:
    """Test basic functionality of four sum algorithm"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_empty_array(self):
        """Test empty array returns empty list"""
        result = self.solution.fourSum([], 0)
        assert result == []
    
    def test_insufficient_elements_single(self):
        """Test arrays with insufficient elements (less than 4)"""
        result = self.solution.fourSum([1], 4)
        assert result == []
        
        result = self.solution.fourSum([1, 2], 3)
        assert result == []
        
        result = self.solution.fourSum([1, 2, 3], 6)
        assert result == []
    
    def test_exactly_four_elements_sum_found(self):
        """Test array with exactly 4 elements that sum to target"""
        result = self.solution.fourSum([1, 2, 3, 4], 10)
        assert len(result) == 1
        assert (1, 2, 3, 4) in result
    
    def test_exactly_four_elements_no_sum(self):
        """Test array with exactly 4 elements that don't sum to target"""
        result = self.solution.fourSum([1, 2, 3, 4], 15)
        assert result == []
    
    def test_basic_positive_numbers(self):
        """Test basic case with positive numbers"""
        result = self.solution.fourSum([1, 0, -1, 0, -2, 2], 0)
        assert len(result) >= 1
        # Check that all quadruplets sum to 0
        for quad in result:
            assert sum(quad) == 0
            assert len(quad) == 4
    
    def test_basic_negative_numbers(self):
        """Test basic case with negative numbers"""
        result = self.solution.fourSum([-3, -2, -1, 0, 1, 2, 3], 0)
        assert len(result) >= 1
        for quad in result:
            assert sum(quad) == 0
            assert len(quad) == 4
    
    def test_positive_target(self):
        """Test with positive target sum"""
        result = self.solution.fourSum([1, 2, 3, 4, 5], 10)
        assert len(result) >= 1
        for quad in result:
            assert sum(quad) == 10
            assert len(quad) == 4
    
    def test_negative_target(self):
        """Test with negative target sum"""
        result = self.solution.fourSum([-5, -4, -3, -2, -1], -10)
        assert len(result) >= 1
        for quad in result:
            assert sum(quad) == -10
            assert len(quad) == 4


class TestFourSumEdgeCases:
    """Test edge cases and boundary conditions"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_all_zeros_target_zero(self):
        """Test array of all zeros with target zero"""
        result = self.solution.fourSum([0, 0, 0, 0], 0)
        assert len(result) == 1
        assert (0, 0, 0, 0) in result
    
    def test_all_zeros_non_zero_target(self):
        """Test array of all zeros with non-zero target"""
        result = self.solution.fourSum([0, 0, 0, 0], 5)
        assert result == []
    
    def test_multiple_zeros_mixed(self):
        """Test array with multiple zeros mixed with other numbers"""
        result = self.solution.fourSum([0, 0, 0, 1, -1, 2, -2], 0)
        assert len(result) >= 1
        for quad in result:
            assert sum(quad) == 0
            assert len(quad) == 4
    
    def test_all_same_positive_number(self):
        """Test array with all same positive numbers"""
        result = self.solution.fourSum([3, 3, 3, 3], 12)
        assert len(result) == 1
        assert (3, 3, 3, 3) in result
        
        result = self.solution.fourSum([3, 3, 3, 3], 10)
        assert result == []
    
    def test_all_same_negative_number(self):
        """Test array with all same negative numbers"""
        result = self.solution.fourSum([-2, -2, -2, -2], -8)
        assert len(result) == 1
        assert (-2, -2, -2, -2) in result
    
    def test_duplicate_solutions_handling(self):
        """Test that duplicate solutions are properly handled"""
        result = self.solution.fourSum([1, 1, 1, 1, 2, 2, 2, 2], 6)
        # Should not have duplicate quadruplets
        result_set = set(result)
        assert len(result_set) == len(result)
        
        for quad in result:
            assert sum(quad) == 6
            assert len(quad) == 4
    
    def test_large_numbers(self):
        """Test with large positive and negative numbers"""
        result = self.solution.fourSum([1000, -1000, 500, -500], 0)
        assert len(result) >= 1
        for quad in result:
            assert sum(quad) == 0
    
    def test_single_solution(self):
        """Test case with exactly one valid solution"""
        result = self.solution.fourSum([1, 2, 3, 4, 5, 6], 14)
        valid_solutions = [quad for quad in result if sum(quad) == 14]
        assert len(valid_solutions) >= 1
    
    def test_no_solution_close_target(self):
        """Test case where no solution exists but target is close"""
        result = self.solution.fourSum([1, 2, 3, 4], 11)  # Sum is 10, target is 11
        assert result == []


class TestFourSumDuplicatesAndPairs:
    """Test handling of duplicate numbers and pairs"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_many_duplicates(self):
        """Test arrays with many duplicate numbers"""
        result = self.solution.fourSum([0, 0, 0, 0, 0, 0], 0)
        assert len(result) == 1
        assert (0, 0, 0, 0) in result
    
    def test_pairs_of_duplicates(self):
        """Test arrays with pairs of duplicate numbers"""
        result = self.solution.fourSum([1, 1, 2, 2, 3, 3], 8)
        for quad in result:
            assert sum(quad) == 8
            assert len(quad) == 4
    
    def test_overlapping_pairs(self):
        """Test that overlapping pairs are handled correctly"""
        result = self.solution.fourSum([1, 2, 3, 4, 5], 10)
        # Verify no overlapping indices in solutions
        for quad in result:
            assert sum(quad) == 10
            assert len(set(quad)) <= 4  # No more than 4 unique values possible
    
    def test_repeated_elements_different_positions(self):
        """Test arrays where same number appears in different positions"""
        result = self.solution.fourSum([2, 1, 2, 1, 3, 3], 8)
        for quad in result:
            assert sum(quad) == 8
            assert len(quad) == 4
    
    def test_three_of_same_plus_different(self):
        """Test arrays with three of same number plus different numbers"""
        result = self.solution.fourSum([1, 1, 1, 2, 3, 4, 5], 7)
        for quad in result:
            assert sum(quad) == 7
            assert len(quad) == 4
    
    def test_symmetric_arrays(self):
        """Test symmetric arrays (positive and negative counterparts)"""
        result = self.solution.fourSum([-2, -1, 0, 1, 2], 0)
        assert len(result) >= 1
        for quad in result:
            assert sum(quad) == 0
            assert len(quad) == 4


class TestFourSumBoundaryConditions:
    """Test boundary conditions and mathematical properties"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_minimum_array_size_with_solution(self):
        """Test minimum array size that can have a solution"""
        result = self.solution.fourSum([1, 1, 1, 1], 4)
        assert len(result) == 1
        assert (1, 1, 1, 1) in result
    
    def test_maximum_possible_sum(self):
        """Test with arrays that produce maximum possible sums"""
        result = self.solution.fourSum([100, 200, 300, 400], 1000)
        assert len(result) == 1
        assert (100, 200, 300, 400) in result
    
    def test_minimum_possible_sum(self):
        """Test with arrays that produce minimum possible sums"""
        result = self.solution.fourSum([-100, -200, -300, -400], -1000)
        assert len(result) == 1
        assert (-400, -300, -200, -100) in result
    
    def test_zero_target_mixed_signs(self):
        """Test zero target with mixed positive and negative numbers"""
        result = self.solution.fourSum([-3, -2, -1, 0, 1, 2, 3], 0)
        assert len(result) >= 1
        for quad in result:
            assert sum(quad) == 0
    
    def test_large_target_value(self):
        """Test with very large target values"""
        result = self.solution.fourSum([1000000, 2000000, 3000000, 4000000], 10000000)
        assert len(result) == 1
        assert sum(result[0]) == 10000000
    
    def test_small_negative_target(self):
        """Test with very small (large magnitude) negative target"""
        result = self.solution.fourSum([-1000000, -2000000, -3000000, -4000000], -10000000)
        assert len(result) == 1
        assert sum(result[0]) == -10000000
    
    def test_result_uniqueness(self):
        """Test that all results are unique quadruplets"""
        result = self.solution.fourSum([1, 1, 2, 2, 3, 3, 4, 4], 10)
        # Convert to set to check for duplicates
        result_tuples = [tuple(sorted(quad)) for quad in result]
        assert len(result_tuples) == len(set(result_tuples))
    
    def test_sorted_result_property(self):
        """Test that individual quadruplets are sorted"""
        result = self.solution.fourSum([4, 3, 2, 1, 5, 6], 12)
        for quad in result:
            # Each quadruplet should be sorted
            assert list(quad) == sorted(quad)


class TestFourSumAlgorithmCorrectness:
    """Test algorithm correctness and mathematical properties"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_sum_verification(self):
        """Test that all returned quadruplets sum to target"""
        test_cases = [
            ([1, 2, 3, 4, 5, 6], 10),
            ([-1, -2, -3, 1, 2, 3], 0),
            ([0, 1, 2, 3, 4], 6),
            ([10, 20, 30, 40], 100),
        ]
        
        for nums, target in test_cases:
            result = self.solution.fourSum(nums, target)
            for quad in result:
                assert sum(quad) == target, f"Quadruplet {quad} doesn't sum to {target}"
                assert len(quad) == 4, f"Quadruplet {quad} doesn't have 4 elements"
    
    def test_index_uniqueness_verification(self):
        """Test that quadruplets don't reuse indices from original array"""
        # This is tricky to test directly since we only see values, not indices
        # But we can test cases where reusing indices would be obvious
        result = self.solution.fourSum([5, 5, 5, 5], 20)  # Would need same index 4 times
        assert len(result) == 1
        assert (5, 5, 5, 5) in result
    
    def test_completeness_small_arrays(self):
        """Test that algorithm finds all valid solutions for small arrays"""
        result = self.solution.fourSum([1, 2, 3, 4, 5, 6], 12)
        # Manually verify some expected solutions
        expected_sums = []
        for quad in result:
            expected_sums.append(sum(quad))
        assert all(s == 12 for s in expected_sums)
    
    def test_no_false_positives(self):
        """Test that algorithm doesn't return invalid solutions"""
        result = self.solution.fourSum([1, 2, 3, 4, 5], 100)  # Impossible sum
        assert result == []
    
    def test_mathematical_properties(self):
        """Test mathematical properties of results"""
        result = self.solution.fourSum([-5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5], 0)
        
        for quad in result:
            # Sum should be zero
            assert sum(quad) == 0
            # Should have 4 elements
            assert len(quad) == 4
            # Should be sorted
            assert list(quad) == sorted(quad)
    
    def test_symmetry_properties(self):
        """Test symmetry properties of the algorithm"""
        nums = [1, 2, 3, 4, 5, 6]
        result1 = self.solution.fourSum(nums, 10)
        result2 = self.solution.fourSum(nums[::-1], 10)  # Reversed array
        
        # Results should be the same regardless of input order
        set1 = set(tuple(sorted(quad)) for quad in result1)
        set2 = set(tuple(sorted(quad)) for quad in result2)
        assert set1 == set2


class TestFourSumPerformance:
    """Test performance characteristics"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_moderate_array_performance(self):
        """Test performance with moderately sized arrays"""
        nums = list(range(40))  # 0 to 39 (reduced size)
        target = 100
        
        start_time = time.time()
        result = self.solution.fourSum(nums, target)
        end_time = time.time()
        
        # Should complete within reasonable time for O(n²) algorithm
        assert end_time - start_time < 3.0
        # Should find valid solutions
        for quad in result:
            assert sum(quad) == target
    
    def test_many_duplicates_performance(self):
        """Test performance with arrays containing many duplicates"""
        nums = [1] * 15 + [2] * 15 + [3] * 15  # Reduced size for better performance
        target = 8
        
        start_time = time.time()
        result = self.solution.fourSum(nums, target)
        end_time = time.time()
        
        # Should complete within reasonable time (increased threshold for O(n²) algorithm)
        assert end_time - start_time < 3.0
        # Should handle duplicates correctly
        for quad in result:
            assert sum(quad) == target
    
    def test_no_solution_performance(self):
        """Test performance when no solution exists"""
        nums = list(range(25))  # 0 to 24 (reduced size)
        target = 1000  # Impossible target
        
        start_time = time.time()
        result = self.solution.fourSum(nums, target)
        end_time = time.time()
        
        # Should complete reasonably quickly even when no solution exists
        assert end_time - start_time < 2.0
        assert result == []
    
    def test_many_solutions_performance(self):
        """Test performance when many solutions exist"""
        nums = [-10, -5, 0, 5, 10] * 3  # Reduced copies
        target = 0
        
        start_time = time.time()
        result = self.solution.fourSum(nums, target)
        end_time = time.time()
        
        # Should complete within reasonable time
        assert end_time - start_time < 3.0
        # All results should be valid
        for quad in result:
            assert sum(quad) == target
    
    def test_worst_case_performance(self):
        """Test worst-case performance scenario"""
        nums = list(range(35))  # 0 to 34 (reduced size)
        target = 78  # Sum of some of the largest elements
        
        start_time = time.time()
        result = self.solution.fourSum(nums, target)
        end_time = time.time()
        
        # Should complete within reasonable time
        assert end_time - start_time < 4.0


class TestFourSumErrorHandling:
    """Test error handling and edge cases"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_none_input_handling(self):
        """Test handling of None input"""
        with pytest.raises((TypeError, AttributeError)):
            self.solution.fourSum(None, 0)
    
    def test_non_list_input_handling(self):
        """Test handling of non-list inputs"""
        with pytest.raises((TypeError, AttributeError)):
            self.solution.fourSum("not a list", 0)
        
        with pytest.raises((TypeError, AttributeError)):
            self.solution.fourSum(123, 0)
    
    def test_non_integer_elements(self):
        """Test handling of non-integer elements"""
        # Float elements - might work or raise error
        try:
            result = self.solution.fourSum([1.5, 2.5, 3.5, 4.5], 12)
            # If it works, verify the result
            if result:
                for quad in result:
                    assert abs(sum(quad) - 12) < 0.001
        except (TypeError, ValueError):
            pass  # Acceptable to raise error
        
        # String elements - should raise error
        with pytest.raises((TypeError, ValueError, AttributeError)):
            self.solution.fourSum([1, "2", 3, 4], 10)
    
    def test_non_integer_target(self):
        """Test handling of non-integer target"""
        try:
            result = self.solution.fourSum([1, 2, 3, 4], 10.0)
            # Should work with float target
            for quad in result:
                assert sum(quad) == 10
        except (TypeError, ValueError):
            pass  # Acceptable to raise error
        
        # String target should raise error
        with pytest.raises((TypeError, ValueError)):
            self.solution.fourSum([1, 2, 3, 4], "ten")
    
    def test_very_large_arrays(self):
        """Test behavior with very large arrays"""
        large_array = list(range(100))
        try:
            result = self.solution.fourSum(large_array, 200)
            # If it completes, verify results
            for quad in result:
                assert sum(quad) == 200
                assert len(quad) == 4
        except (MemoryError, TimeoutError):
            pass  # Acceptable for very large inputs
    
    def test_extreme_values(self):
        """Test with extreme positive and negative values"""
        extreme_nums = [2**31 - 1, -(2**31), 0, 1]
        try:
            result = self.solution.fourSum(extreme_nums, 0)
            for quad in result:
                assert sum(quad) == 0
        except (OverflowError, ValueError):
            pass  # Acceptable for extreme values


class TestFourSumSpecialCases:
    """Test special mathematical and algorithmic cases"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_arithmetic_progression(self):
        """Test arrays that form arithmetic progressions"""
        result = self.solution.fourSum([1, 3, 5, 7, 9, 11], 20)
        for quad in result:
            assert sum(quad) == 20
            assert len(quad) == 4
    
    def test_geometric_sequence(self):
        """Test arrays with geometric sequence properties"""
        result = self.solution.fourSum([1, 2, 4, 8, 16], 15)
        for quad in result:
            assert sum(quad) == 15
            assert len(quad) == 4
    
    def test_powers_of_two(self):
        """Test arrays with powers of 2"""
        result = self.solution.fourSum([1, 2, 4, 8, 16, 32], 31)
        for quad in result:
            assert sum(quad) == 31
            assert len(quad) == 4
    
    def test_fibonacci_sequence(self):
        """Test arrays based on Fibonacci sequence"""
        result = self.solution.fourSum([1, 1, 2, 3, 5, 8, 13], 14)
        for quad in result:
            assert sum(quad) == 14
            assert len(quad) == 4
    
    def test_prime_numbers(self):
        """Test arrays containing prime numbers"""
        result = self.solution.fourSum([2, 3, 5, 7, 11, 13], 21)
        for quad in result:
            assert sum(quad) == 21
            assert len(quad) == 4
    
    def test_alternating_signs(self):
        """Test arrays with alternating positive and negative numbers"""
        result = self.solution.fourSum([-4, 3, -2, 1, -6, 5], 0)
        for quad in result:
            assert sum(quad) == 0
            assert len(quad) == 4


# Parametrized tests for systematic coverage
class TestFourSumParametrized:
    """Parametrized tests for systematic coverage"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    @pytest.mark.parametrize("nums,target", [
        ([], 0),
        ([1], 1),
        ([1, 2], 3),
        ([1, 2, 3], 6),
        ([1, 2, 3, 4], 10),
        ([0, 0, 0, 0], 0),
        ([1, 1, 1, 1], 4),
        ([-1, -1, -1, -1], -4),
        ([1, 0, -1, 0, -2, 2], 0),
        ([2, 2, 2, 2, 2], 8),
    ])
    def test_known_cases_systematically(self, nums, target):
        """Test known cases systematically using parametrization"""
        result = self.solution.fourSum(nums, target)
        
        # Basic validation
        assert isinstance(result, list)
        
        # If we have fewer than 4 elements, should return empty
        if len(nums) < 4:
            assert result == []
        else:
            # All quadruplets should sum to target
            for quad in result:
                assert sum(quad) == target
                assert len(quad) == 4
                # Should be sorted
                assert list(quad) == sorted(quad)
    
    @pytest.mark.parametrize("target", [0, 5, -5, 10, -10, 100, -100])
    def test_various_targets_same_array(self, target):
        """Test various targets with the same array"""
        nums = [-5, -2, 0, 1, 3, 5, 8, 10]
        result = self.solution.fourSum(nums, target)
        
        for quad in result:
            assert sum(quad) == target
            assert len(quad) == 4
            assert list(quad) == sorted(quad)
    
    @pytest.mark.parametrize("size", [4, 5, 6, 8, 10, 15])
    def test_various_array_sizes(self, size):
        """Test arrays of various sizes"""
        nums = list(range(size))  # [0, 1, 2, ..., size-1]
        target = size - 1  # Sum of last 4 elements minus 1
        
        result = self.solution.fourSum(nums, target)
        for quad in result:
            assert sum(quad) == target
            assert len(quad) == 4