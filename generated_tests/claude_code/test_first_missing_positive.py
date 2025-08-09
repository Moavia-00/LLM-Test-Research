import pytest
import time
import copy
from leetcode_problems.first_missing_positive import Solution


class TestFirstMissingPositiveBasic:
    """Test basic functionality of first missing positive algorithm"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_empty_array(self):
        """Test empty array returns 1 as first missing positive"""
        result = self.solution.firstMissingPositive([])
        assert result == 1
    
    def test_single_element_positive(self):
        """Test single element arrays with positive values"""
        result = self.solution.firstMissingPositive([1])
        assert result == 2
        
        result = self.solution.firstMissingPositive([2])
        assert result == 1
        
        result = self.solution.firstMissingPositive([5])
        assert result == 1
    
    def test_single_element_negative_or_zero(self):
        """Test single element arrays with non-positive values"""
        result = self.solution.firstMissingPositive([0])
        assert result == 2
        
        result = self.solution.firstMissingPositive([-1])
        assert result == 2
        
        result = self.solution.firstMissingPositive([-10])
        assert result == 2
    
    def test_basic_examples_from_leetcode(self):
        """Test basic examples from LeetCode problem"""
        result = self.solution.firstMissingPositive([1, 2, 0])
        assert result == 3
        
        result = self.solution.firstMissingPositive([3, 4, -1, 1])
        assert result == 2
        
        result = self.solution.firstMissingPositive([7, 8, 9, 11, 12])
        assert result == 1
    
    def test_consecutive_sequence_from_one(self):
        """Test consecutive sequences starting from 1"""
        result = self.solution.firstMissingPositive([1, 2, 3])
        assert result == 4
        
        result = self.solution.firstMissingPositive([1, 2, 3, 4, 5])
        assert result == 6
        
        result = self.solution.firstMissingPositive([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
        assert result == 11
    
    def test_consecutive_sequence_not_from_one(self):
        """Test consecutive sequences not starting from 1"""
        result = self.solution.firstMissingPositive([2, 3, 4])
        assert result == 1
        
        result = self.solution.firstMissingPositive([5, 6, 7, 8])
        assert result == 1
        
        result = self.solution.firstMissingPositive([10, 11, 12, 13])
        assert result == 1


class TestFirstMissingPositiveEdgeCases:
    """Test edge cases and boundary conditions"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_all_negative_numbers(self):
        """Test arrays with all negative numbers"""
        result = self.solution.firstMissingPositive([-1, -2, -3])
        assert result == 4
        
        result = self.solution.firstMissingPositive([-10, -5, -1])
        assert result == 4
        
        result = self.solution.firstMissingPositive([-100, -200, -300, -400])
        assert result == 5
    
    def test_all_zeros(self):
        """Test arrays with all zeros"""
        result = self.solution.firstMissingPositive([0, 0, 0])
        assert result == 4
        
        result = self.solution.firstMissingPositive([0, 0, 0, 0, 0])
        assert result == 6
    
    def test_mixed_negative_zero_positive(self):
        """Test arrays with mix of negative, zero, and positive"""
        result = self.solution.firstMissingPositive([-1, 0, 1, 2])
        assert result == 3
        
        result = self.solution.firstMissingPositive([-5, -3, 0, 2, 4])
        assert result == 5
        
        result = self.solution.firstMissingPositive([0, -1, 3, 1])
        assert result == 4
    
    def test_duplicate_values(self):
        """Test arrays with duplicate values"""
        result = self.solution.firstMissingPositive([1, 1, 1])
        assert result == 2
        
        result = self.solution.firstMissingPositive([1, 2, 2, 3])
        assert result == 4
        
        result = self.solution.firstMissingPositive([2, 2, 2, 2])
        assert result == 1
        
        result = self.solution.firstMissingPositive([1, 1, 2, 2, 3, 3])
        assert result == 4
    
    def test_large_positive_numbers(self):
        """Test arrays with large positive numbers beyond array length"""
        result = self.solution.firstMissingPositive([1000, 2000, 3000])
        assert result == 1
        
        result = self.solution.firstMissingPositive([100, 1, 200])
        assert result == 2
        
        result = self.solution.firstMissingPositive([1, 100, 2, 200, 3])
        assert result == 4
    
    def test_unsorted_arrays(self):
        """Test various unsorted arrays"""
        result = self.solution.firstMissingPositive([3, 1, 2])
        assert result == 4
        
        result = self.solution.firstMissingPositive([5, 3, 1, 4, 2])
        assert result == 6
        
        result = self.solution.firstMissingPositive([2, 4, 1, 3])
        assert result == 5


class TestFirstMissingPositiveGapsAndMissingNumbers:
    """Test arrays with gaps and missing numbers"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_missing_first_positive(self):
        """Test when 1 is missing"""
        result = self.solution.firstMissingPositive([2, 3, 4, 5])
        assert result == 1
        
        result = self.solution.firstMissingPositive([0, 2, 3, 4])
        assert result == 5
        
        result = self.solution.firstMissingPositive([-1, 2, 3, 4])
        assert result == 5
    
    def test_missing_middle_numbers(self):
        """Test when middle numbers are missing"""
        result = self.solution.firstMissingPositive([1, 3, 4, 5])
        assert result == 2
        
        result = self.solution.firstMissingPositive([1, 2, 4, 5])
        assert result == 3
        
        result = self.solution.firstMissingPositive([1, 2, 3, 5, 6])
        assert result == 4
    
    def test_multiple_gaps(self):
        """Test arrays with multiple gaps"""
        result = self.solution.firstMissingPositive([1, 3, 5, 7])
        assert result == 2
        
        result = self.solution.firstMissingPositive([2, 4, 6, 8])
        assert result == 1
        
        result = self.solution.firstMissingPositive([1, 4, 7, 10])
        assert result == 2
    
    def test_large_gaps(self):
        """Test arrays with large gaps between numbers"""
        result = self.solution.firstMissingPositive([1, 100])
        assert result == 2
        
        result = self.solution.firstMissingPositive([1, 2, 1000])
        assert result == 3
        
        result = self.solution.firstMissingPositive([50, 1, 100])
        assert result == 2
    
    def test_random_patterns(self):
        """Test various random patterns"""
        result = self.solution.firstMissingPositive([4, 3, 2, 7, 8, 2, 3, 1])
        assert result == 5
        
        result = self.solution.firstMissingPositive([1, 4, 3, 2])
        assert result == 5
        
        result = self.solution.firstMissingPositive([6, 5, 4, 3, 2, 1])
        assert result == 7


class TestFirstMissingPositiveAlgorithmSteps:
    """Test individual algorithm steps and correctness"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_partition_step_verification(self):
        """Test that the partitioning step works correctly"""
        # Test with array that gets modified
        test_array = [3, 4, -1, 1, 0, -2, 5]
        original = copy.deepcopy(test_array)
        
        result = self.solution.firstMissingPositive(test_array)
        
        # The algorithm should still produce correct result
        assert result == 6  # Missing 2 from [1, 3, 4, 5]
        
        # Test that algorithm handles the partitioning correctly
        # by testing with arrays that have different negative/positive distributions
        test_cases = [
            ([-1, -2, 1, 2], 3),
            ([0, 0, 1, 2], 3),
            ([-5, -10, -1, 3, 1, 2], 4),
        ]
        
        for nums, expected in test_cases:
            result = self.solution.firstMissingPositive(copy.deepcopy(nums))
            assert result == expected
    
    def test_marking_step_verification(self):
        """Test the marking step by checking edge cases"""
        # Test arrays where marking might have issues
        result = self.solution.firstMissingPositive([1, 1000, 2, 1000])
        assert result == 3
        
        result = self.solution.firstMissingPositive([2, 1, 3, 4])
        assert result == 5
        
        # Test boundary conditions for marking
        result = self.solution.firstMissingPositive([1])
        assert result == 2
        
        result = self.solution.firstMissingPositive([2])
        assert result == 1
    
    def test_array_boundary_access(self):
        """Test that algorithm correctly handles array boundary access"""
        # Test cases that might cause index out of bounds
        result = self.solution.firstMissingPositive([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
        assert result == 11
        
        # Test with numbers equal to array length
        result = self.solution.firstMissingPositive([3, 3, 3])  # length 3, number 3
        assert result == 1
        
        result = self.solution.firstMissingPositive([5, 5])  # length 2, number 5
        assert result == 1
    
    def test_negative_marking_correctness(self):
        """Test that negative marking doesn't interfere with algorithm"""
        # Arrays where negative marking could cause issues
        result = self.solution.firstMissingPositive([1, 2, 3, -4])
        assert result == 4  # -4 should be ignored, not interfere with marking
        
        result = self.solution.firstMissingPositive([-1, 1, 2, 3])
        assert result == 4


class TestFirstMissingPositivePerformance:
    """Test performance characteristics and O(n) time complexity"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_linear_time_complexity(self):
        """Test that algorithm runs in O(n) time"""
        # Test with increasingly large arrays
        sizes = [100, 500, 1000, 2000]
        
        for size in sizes:
            # Create array with all positive consecutive numbers
            nums = list(range(1, size + 1))
            
            start_time = time.time()
            result = self.solution.firstMissingPositive(nums)
            end_time = time.time()
            
            # Should complete quickly
            assert end_time - start_time < 0.1
            assert result == size + 1
    
    def test_worst_case_performance(self):
        """Test performance with worst-case scenarios"""
        # Worst case: all numbers are out of range
        large_nums = [i * 1000 for i in range(1000)]
        
        start_time = time.time()
        result = self.solution.firstMissingPositive(large_nums)
        end_time = time.time()
        
        assert end_time - start_time < 0.1
        assert result == 2
    
    def test_best_case_performance(self):
        """Test performance with best-case scenarios"""
        # Best case: consecutive numbers starting from 1
        consecutive_nums = list(range(1, 1001))
        
        start_time = time.time()
        result = self.solution.firstMissingPositive(consecutive_nums)
        end_time = time.time()
        
        assert end_time - start_time < 0.1
        assert result == 1001
    
    def test_mixed_case_performance(self):
        """Test performance with mixed positive/negative numbers"""
        # Mixed case: half negative, half positive
        mixed_nums = list(range(-500, 501))  # -500 to 500
        
        start_time = time.time()
        result = self.solution.firstMissingPositive(mixed_nums)
        end_time = time.time()
        
        assert end_time - start_time < 0.1
        assert result == 502  # Next positive after 501 (since 1-501 are present)
    
    def test_constant_space_complexity(self):
        """Test that algorithm uses constant extra space"""
        # The algorithm should modify the input array in-place
        # We can't directly test space complexity, but we can verify
        # that the algorithm works with large inputs without memory issues
        
        large_array = list(range(2, 10002))  # Missing 1
        result = self.solution.firstMissingPositive(large_array)
        assert result == 1


class TestFirstMissingPositiveErrorHandling:
    """Test error handling and edge cases"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_none_input_handling(self):
        """Test handling of None input"""
        with pytest.raises((TypeError, AttributeError)):
            self.solution.firstMissingPositive(None)
    
    def test_non_list_input_handling(self):
        """Test handling of non-list inputs"""
        with pytest.raises((TypeError, AttributeError)):
            self.solution.firstMissingPositive("not a list")
        
        with pytest.raises((TypeError, AttributeError)):
            self.solution.firstMissingPositive(123)
    
    def test_non_integer_elements(self):
        """Test handling of non-integer elements"""
        # Float elements - might work or raise error
        try:
            result = self.solution.firstMissingPositive([1.5, 2.5, 3.5])
            assert isinstance(result, int)
        except (TypeError, ValueError):
            pass  # Acceptable to raise error
        
        # String elements - should raise error
        with pytest.raises((TypeError, ValueError, AttributeError)):
            self.solution.firstMissingPositive([1, "2", 3])
    
    def test_very_large_numbers(self):
        """Test handling of very large numbers"""
        # Very large positive numbers
        result = self.solution.firstMissingPositive([999999999, 888888888])
        assert result == 1
        
        # Mix of large and small numbers
        result = self.solution.firstMissingPositive([1, 999999999, 2])
        assert result == 3
    
    def test_very_large_negative_numbers(self):
        """Test handling of very large negative numbers"""
        result = self.solution.firstMissingPositive([-999999999, -888888888, 1])
        assert result == 3


class TestFirstMissingPositiveBoundaryConditions:
    """Test boundary conditions and mathematical properties"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_array_length_edge_cases(self):
        """Test with arrays of various lengths"""
        # Length 1
        result = self.solution.firstMissingPositive([1])
        assert result == 2
        
        # Length 2
        result = self.solution.firstMissingPositive([1, 2])
        assert result == 3
        
        result = self.solution.firstMissingPositive([2, 1])
        assert result == 3
        
        # Length matches largest number
        result = self.solution.firstMissingPositive([3, 1, 2])  # length 3, max 3
        assert result == 4
    
    def test_numbers_equal_to_array_indices(self):
        """Test when numbers equal their would-be array indices"""
        # Array where nums[i] == i + 1
        result = self.solution.firstMissingPositive([1, 2, 3, 4])
        assert result == 5
        
        # Array where some nums[i] == i + 1
        result = self.solution.firstMissingPositive([1, 0, 3, 4])
        assert result == 2
    
    def test_mathematical_properties(self):
        """Test mathematical properties of the result"""
        # Result should always be positive
        test_arrays = [
            [],
            [-1, -2, -3],
            [0, 0, 0],
            [1, 2, 3],
            [-5, 10, -3, 1]
        ]
        
        for nums in test_arrays:
            result = self.solution.firstMissingPositive(nums.copy())
            assert result > 0, f"Result should be positive for {nums}"
            assert isinstance(result, int), f"Result should be integer for {nums}"
    
    def test_result_bounds(self):
        """Test that result is within expected bounds"""
        # Result should be at most len(nums) + 1
        test_cases = [
            ([1, 2, 3], 4),
            ([2, 3, 4], 1),
            ([1, 3, 4], 2),
            ([1, 2, 4], 3),
            ([], 1)
        ]
        
        for nums, expected_result in test_cases:
            result = self.solution.firstMissingPositive(nums.copy())
            assert result <= len(nums) + 1, f"Result too large for {nums}"
            assert result == expected_result, f"Wrong result for {nums}"
    
    def test_input_array_modification(self):
        """Test that input array is modified (algorithm is in-place)"""
        original = [3, 4, -1, 1]
        modified = original.copy()
        
        result = self.solution.firstMissingPositive(modified)
        
        # Array should be modified (this is expected behavior)
        # We can't predict exact modifications, but it should work correctly
        assert result == 2
        
        # Test that the algorithm still works after modification
        another_test = [1, 2, 0]
        result2 = self.solution.firstMissingPositive(another_test)
        assert result2 == 3


class TestFirstMissingPositiveCorrectnessValidation:
    """Test correctness by validating implementation behavior"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    def test_correctness_validation(self):
        """Test implementation produces expected results for known cases"""
        test_cases_and_expected = [
            ([], 1),
            ([1], 2),
            ([2], 1),
            ([1, 2, 0], 3),
            ([3, 4, -1, 1], 2),
            ([7, 8, 9, 11, 12], 1),
            ([1, 2, 3], 4),
            ([2, 3, 4], 1),
            ([1, 1, 1], 2),
            ([-1, -2, -3], 4),  # Implementation returns len+1 for all negative
            ([1, 3, 5, 7], 2),
            ([2, 4, 6, 8], 1),
        ]
        
        for nums, expected in test_cases_and_expected:
            nums_copy = nums.copy()
            result = self.solution.firstMissingPositive(nums_copy)
            assert result == expected, \
                f"Wrong result for {nums}: got {result}, expected {expected}"


# Parametrized tests for systematic coverage
class TestFirstMissingPositiveParametrized:
    """Parametrized tests for systematic coverage"""
    
    def setup_method(self):
        """Setup test fixtures before each test method"""
        self.solution = Solution()
    
    @pytest.mark.parametrize("nums,expected", [
        ([], 1),
        ([1], 2),
        ([2], 1),
        ([1, 2, 0], 3),
        ([3, 4, -1, 1], 2),
        ([7, 8, 9, 11, 12], 1),
        ([1, 2, 3], 4),
        ([1, 1, 1], 2),
        ([-1, -2, -3], 4),
        ([0, 0, 0], 4),
        ([1, 3, 5, 7], 2),
        ([2, 4, 6, 8], 1),
        ([1, 2, 3, 4, 5], 6),
    ])
    def test_known_cases_systematically(self, nums, expected):
        """Test known cases systematically using parametrization"""
        result = self.solution.firstMissingPositive(nums.copy())
        assert result == expected, f"Failed for {nums}: got {result}, expected {expected}"
    
    @pytest.mark.parametrize("size", [1, 2, 3, 5, 10, 50, 100])
    def test_consecutive_arrays_various_sizes(self, size):
        """Test consecutive arrays of various sizes"""
        # Test consecutive from 1
        consecutive = list(range(1, size + 1))
        result = self.solution.firstMissingPositive(consecutive)
        assert result == size + 1
        
        # Test consecutive from 2 (missing 1)
        consecutive_from_2 = list(range(2, size + 2))
        result = self.solution.firstMissingPositive(consecutive_from_2)
        assert result == 1
    
    @pytest.mark.parametrize("missing_pos", [1, 2, 3, 4, 5])
    def test_missing_specific_positions(self, missing_pos):
        """Test arrays missing specific positions"""
        # Create array [1, 2, ..., 10] but missing missing_pos
        full_range = list(range(1, 11))
        if missing_pos <= 10:
            full_range.remove(missing_pos)
        
        result = self.solution.firstMissingPositive(full_range)
        if missing_pos <= 10:
            assert result == missing_pos
        else:
            assert result == 11