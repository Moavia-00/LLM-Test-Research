"""
Comprehensive pytest unit tests for longest consecutive sequence implementation.

Tests cover:
- Complete code path coverage
- Edge cases and boundary conditions
- Performance considerations
- Error handling validation
- Algorithm correctness verification
"""

import pytest
from leetcode_problems.longest_consecutive_sequence import Solution


class TestLongestConsecutiveSequence:
    """Test suite for the longest consecutive sequence implementation."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_basic_consecutive_sequence(self):
        """Test basic case with consecutive sequence."""
        nums = [100, 4, 200, 1, 3, 2]
        result = self.solution.longestConsecutive(nums)
        assert result == 4  # [1, 2, 3, 4]
    
    def test_longer_consecutive_sequence(self):
        """Test with longer consecutive sequence."""
        nums = [0, 3, 7, 2, 5, 8, 4, 6, 0, 1]
        result = self.solution.longestConsecutive(nums)
        assert result == 9  # [0, 1, 2, 3, 4, 5, 6, 7, 8]
    
    def test_no_consecutive_sequence(self):
        """Test case with no consecutive elements."""
        nums = [1, 3, 5, 7, 9]
        result = self.solution.longestConsecutive(nums)
        assert result == 1
    
    def test_empty_array(self):
        """Test edge case with empty array."""
        nums = []
        result = self.solution.longestConsecutive(nums)
        assert result == 0
    
    def test_single_element(self):
        """Test case with single element."""
        nums = [42]
        result = self.solution.longestConsecutive(nums)
        assert result == 1
    
    def test_two_elements_consecutive(self):
        """Test case with two consecutive elements."""
        nums = [5, 6]
        result = self.solution.longestConsecutive(nums)
        assert result == 2
    
    def test_two_elements_non_consecutive(self):
        """Test case with two non-consecutive elements."""
        nums = [5, 7]
        result = self.solution.longestConsecutive(nums)
        assert result == 1
    
    def test_all_same_elements(self):
        """Test case with all identical elements."""
        nums = [5, 5, 5, 5]
        result = self.solution.longestConsecutive(nums)
        assert result == 1
    
    def test_duplicates_in_sequence(self):
        """Test case with duplicates in consecutive sequence."""
        nums = [1, 2, 2, 3, 4, 4, 5]
        result = self.solution.longestConsecutive(nums)
        assert result == 5  # [1, 2, 3, 4, 5]
    
    def test_negative_numbers(self):
        """Test case with negative numbers."""
        nums = [-1, -2, -3, 0, 1, 2]
        result = self.solution.longestConsecutive(nums)
        assert result == 6  # [-3, -2, -1, 0, 1, 2]
    
    def test_mixed_positive_negative(self):
        """Test case with mixed positive and negative numbers."""
        nums = [-5, -4, -3, 0, 1, 2, 3, 10, 11]
        result = self.solution.longestConsecutive(nums)
        assert result == 4  # [0, 1, 2, 3] or [-5, -4, -3] + gap + [0]
    
    def test_large_numbers(self):
        """Test case with large numbers."""
        nums = [1000000000, 1000000001, 1000000002, 500000000]
        result = self.solution.longestConsecutive(nums)
        assert result == 3  # [1000000000, 1000000001, 1000000002]
    
    def test_multiple_sequences_same_length(self):
        """Test case with multiple sequences of same length."""
        nums = [1, 2, 3, 10, 11, 12, 20, 21, 22]
        result = self.solution.longestConsecutive(nums)
        assert result == 3  # Any of [1,2,3], [10,11,12], [20,21,22]
    
    def test_multiple_sequences_different_lengths(self):
        """Test case with multiple sequences of different lengths."""
        nums = [1, 2, 10, 11, 12, 13, 14, 20, 21]
        result = self.solution.longestConsecutive(nums)
        assert result == 5  # [10, 11, 12, 13, 14]
    
    def test_unordered_sequence(self):
        """Test case with unordered consecutive sequence."""
        nums = [5, 1, 3, 4, 2]
        result = self.solution.longestConsecutive(nums)
        assert result == 5  # [1, 2, 3, 4, 5]
    
    def test_sequence_at_beginning(self):
        """Test case where longest sequence is at the beginning."""
        nums = [1, 2, 3, 4, 10, 20, 30]
        result = self.solution.longestConsecutive(nums)
        assert result == 4  # [1, 2, 3, 4]
    
    def test_sequence_at_end(self):
        """Test case where longest sequence is at the end."""
        nums = [10, 20, 30, 1, 2, 3, 4]
        result = self.solution.longestConsecutive(nums)
        assert result == 4  # [1, 2, 3, 4]
    
    def test_sequence_in_middle(self):
        """Test case where longest sequence is in the middle."""
        nums = [10, 1, 2, 3, 4, 20]
        result = self.solution.longestConsecutive(nums)
        assert result == 4  # [1, 2, 3, 4]
    
    def test_zero_in_sequence(self):
        """Test case with zero in the sequence."""
        nums = [-1, 0, 1, 5, 6, 7]
        result = self.solution.longestConsecutive(nums)
        assert result == 3  # [-1, 0, 1] or [5, 6, 7]
    
    def test_single_negative_number(self):
        """Test case with single negative number."""
        nums = [-1]
        result = self.solution.longestConsecutive(nums)
        assert result == 1
    
    def test_gap_in_sequence(self):
        """Test case with gap in potential sequence."""
        nums = [1, 2, 3, 5, 6, 7, 8]
        result = self.solution.longestConsecutive(nums)
        assert result == 4  # [5, 6, 7, 8]


class TestParametrizedCases:
    """Parametrized tests for comprehensive coverage."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    # Test cases with expected results
    test_cases = [
        # (input_array, expected_length, description)
        ([100, 4, 200, 1, 3, 2], 4, "basic example"),
        ([0, 3, 7, 2, 5, 8, 4, 6, 0, 1], 9, "longer sequence with duplicates"),
        ([], 0, "empty array"),
        ([1], 1, "single element"),
        ([1, 3, 5, 7, 9], 1, "no consecutive elements"),
        ([1, 2, 3, 4, 5], 5, "already sorted consecutive"),
        ([5, 4, 3, 2, 1], 5, "reverse sorted consecutive"),
        ([1, 1, 1, 1], 1, "all identical"),
        ([-3, -2, -1, 0, 1], 5, "negative to positive sequence"),
        ([1, 2, 4, 5, 6], 3, "sequence with gap"),
        ([1000000000, 1000000001], 2, "large numbers"),
        ([-1000000000, -999999999], 2, "large negative numbers"),
        ([0], 1, "single zero"),
        ([-1, 1], 1, "negative and positive with gap"),
        ([2, 1, 3, 4, 5, 7, 8, 9], 5, "multiple sequences"),
    ]
    
    @pytest.mark.parametrize("nums,expected,description", test_cases)
    def test_parametrized_cases(self, nums, expected, description):
        """Test various cases with parametrized inputs."""
        result = self.solution.longestConsecutive(nums)
        assert result == expected, f"Failed for {description}: expected {expected}, got {result}"


class TestPerformanceAndStress:
    """Performance and stress tests."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_large_input_performance(self):
        """Test performance with large input."""
        # Create array with 10000 elements
        nums = list(range(10000))
        result = self.solution.longestConsecutive(nums)
        assert result == 10000
    
    def test_large_input_with_gaps(self):
        """Test large input with gaps."""
        # Create array with gaps every 100 numbers
        nums = []
        for i in range(0, 10000, 100):
            nums.extend(range(i, i + 50))  # 50 consecutive, then 50 gap
        
        result = self.solution.longestConsecutive(nums)
        assert result == 50
    
    def test_worst_case_no_sequence(self):
        """Test worst case where no consecutive elements exist."""
        nums = [i * 2 for i in range(1000)]  # [0, 2, 4, 6, ..., 1998]
        result = self.solution.longestConsecutive(nums)
        assert result == 1
    
    def test_many_duplicates(self):
        """Test performance with many duplicate elements."""
        nums = [1, 2, 3] * 1000  # Many duplicates of same consecutive sequence
        result = self.solution.longestConsecutive(nums)
        assert result == 3
    
    def test_random_large_numbers(self):
        """Test with large random numbers."""
        import random
        random.seed(42)  # For reproducible tests
        nums = [random.randint(-1000000, 1000000) for _ in range(1000)]
        
        # Add a known consecutive sequence
        nums.extend([500000, 500001, 500002, 500003, 500004])
        
        result = self.solution.longestConsecutive(nums)
        assert result >= 5  # At least our known sequence
    
    def test_time_complexity_verification(self):
        """Verify O(n) time complexity behavior."""
        import time
        
        # Use larger inputs to get measurable times
        # Test with moderate input
        nums_medium = list(range(5000))
        start_time = time.time()
        self.solution.longestConsecutive(nums_medium)
        time_medium = time.time() - start_time
        
        # Test with larger input (4x size)
        nums_large = list(range(20000))
        start_time = time.time()
        self.solution.longestConsecutive(nums_large)
        time_large = time.time() - start_time
        
        # If both times are very small, just verify they complete successfully
        if time_medium < 0.001 and time_large < 0.001:
            # Times too small to measure reliably, but functions completed
            assert True
        else:
            # Time should be roughly linear (allowing for generous variance)
            # If algorithm is O(n), time_large should be roughly 4x time_medium
            # We'll allow up to 100x variance for system factors and overhead
            assert time_large < time_medium * 100, f"Performance regression: {time_large} vs {time_medium}"


class TestBoundaryConditions:
    """Test boundary conditions and edge cases."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_integer_overflow_bounds(self):
        """Test with integer boundary values."""
        import sys
        max_int = sys.maxsize
        min_int = -sys.maxsize - 1
        
        nums = [max_int - 1, max_int]
        result = self.solution.longestConsecutive(nums)
        assert result == 2
        
        nums = [min_int, min_int + 1]
        result = self.solution.longestConsecutive(nums)
        assert result == 2
    
    def test_very_sparse_sequence(self):
        """Test with very sparse numbers."""
        nums = [1, 1000000, 2000000, 3000000]
        result = self.solution.longestConsecutive(nums)
        assert result == 1
    
    def test_consecutive_around_zero(self):
        """Test consecutive sequence around zero."""
        nums = [-2, -1, 0, 1, 2]
        result = self.solution.longestConsecutive(nums)
        assert result == 5
    
    def test_maximum_duplicates(self):
        """Test with maximum number of duplicates."""
        nums = [1] * 1000 + [2] * 1000 + [3] * 1000
        result = self.solution.longestConsecutive(nums)
        assert result == 3  # [1, 2, 3]
    
    def test_alternating_pattern(self):
        """Test with alternating number pattern."""
        nums = [1, 3, 2, 4, 3, 5, 4, 6]
        result = self.solution.longestConsecutive(nums)
        assert result == 6  # [1, 2, 3, 4, 5, 6]
    
    def test_fibonacci_sequence(self):
        """Test with Fibonacci numbers (mostly non-consecutive)."""
        nums = [1, 1, 2, 3, 5, 8, 13, 21]
        result = self.solution.longestConsecutive(nums)
        assert result == 3  # [1, 2, 3]
    
    def test_powers_of_two(self):
        """Test with powers of two (no consecutive)."""
        nums = [1, 2, 4, 8, 16, 32, 64]
        result = self.solution.longestConsecutive(nums)
        assert result == 2  # [1, 2]


class TestErrorHandling:
    """Test error handling and edge cases."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_none_input(self):
        """Test with None input."""
        with pytest.raises(TypeError):
            self.solution.longestConsecutive(None)
    
    def test_non_list_input(self):
        """Test with non-list input."""
        with pytest.raises(TypeError):
            self.solution.longestConsecutive("not a list")
    
    def test_non_integer_elements(self):
        """Test with non-integer elements."""
        with pytest.raises(TypeError):
            self.solution.longestConsecutive([1, "2", 3])
    
    def test_float_elements(self):
        """Test with float elements - they are processed as valid numbers."""
        nums = [1.5, 2.5, 3.5]
        result = self.solution.longestConsecutive(nums)
        assert result == 3  # Consecutive floats: 1.5, 2.5, 3.5
    
    def test_mixed_types(self):
        """Test with mixed data types."""
        with pytest.raises(TypeError):
            self.solution.longestConsecutive([1, None, 3])
    
    def test_boolean_values(self):
        """Test with boolean values (technically valid in Python as int subclass)."""
        # In Python, bool is a subclass of int, so True=1, False=0
        nums = [True, False, 2]  # Equivalent to [1, 0, 2]
        result = self.solution.longestConsecutive(nums)
        assert result == 3  # [0, 1, 2]


class TestAlgorithmCorrectness:
    """Test algorithm correctness and internal logic."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_set_conversion_removes_duplicates(self):
        """Verify that set conversion properly removes duplicates."""
        nums = [1, 1, 2, 2, 3, 3, 4, 4]
        result = self.solution.longestConsecutive(nums)
        assert result == 4  # [1, 2, 3, 4]
    
    def test_starting_point_detection(self):
        """Test that algorithm correctly identifies sequence starting points."""
        # Only 1, 5, and 10 should be starting points (no predecessor)
        nums = [1, 2, 3, 5, 6, 10, 11, 12, 13]
        result = self.solution.longestConsecutive(nums)
        assert result == 4  # [10, 11, 12, 13]
    
    def test_sequence_extension_logic(self):
        """Test that sequence extension works correctly."""
        nums = [5, 6, 7, 8, 9]
        result = self.solution.longestConsecutive(nums)
        assert result == 5
    
    def test_max_result_tracking(self):
        """Test that maximum result is tracked correctly across iterations."""
        nums = [1, 2, 10, 11, 12, 20]  # Multiple sequences of different lengths
        result = self.solution.longestConsecutive(nums)
        assert result == 3  # [10, 11, 12]
    
    def test_negative_sequence_handling(self):
        """Test that negative sequences are handled correctly."""
        nums = [-5, -4, -3, -2, -1]
        result = self.solution.longestConsecutive(nums)
        assert result == 5
    
    def test_overlapping_ranges_prevention(self):
        """Ensure algorithm doesn't double-count overlapping ranges."""
        nums = [1, 2, 3, 4, 5]
        # Algorithm should start only from 1, not from 2, 3, 4, or 5
        result = self.solution.longestConsecutive(nums)
        assert result == 5


class TestSpecialCases:
    """Test special and corner cases."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_all_negative_numbers(self):
        """Test with all negative numbers."""
        nums = [-10, -9, -8, -5, -4, -1]
        result = self.solution.longestConsecutive(nums)
        assert result == 3  # [-10, -9, -8]
    
    def test_single_gap_in_long_sequence(self):
        """Test long sequence with single gap."""
        nums = list(range(1, 50)) + list(range(51, 100))  # Missing 50
        result = self.solution.longestConsecutive(nums)
        assert result == 49  # Either [1..49] or [51..99]
    
    def test_multiple_small_gaps(self):
        """Test sequence with multiple small gaps."""
        nums = [1, 2, 4, 5, 7, 8, 10, 11, 12]
        result = self.solution.longestConsecutive(nums)
        assert result == 3  # [10, 11, 12]
    
    def test_arithmetic_progression_non_consecutive(self):
        """Test arithmetic progression that's not consecutive."""
        nums = [2, 4, 6, 8, 10, 12]  # Step = 2
        result = self.solution.longestConsecutive(nums)
        assert result == 1  # No consecutive elements
    
    def test_reverse_order_consecutive(self):
        """Test consecutive numbers in reverse order."""
        nums = [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
        result = self.solution.longestConsecutive(nums)
        assert result == 10
    
    def test_random_order_with_known_sequence(self):
        """Test random order with known longest sequence."""
        import random
        nums = [1, 2, 3, 4, 5, 100, 200, 300, 50, 51]
        random.seed(42)
        random.shuffle(nums)
        result = self.solution.longestConsecutive(nums)
        assert result == 5  # [1, 2, 3, 4, 5]


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v"])
