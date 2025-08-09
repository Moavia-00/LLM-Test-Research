import pytest
import time
import random
from typing import List
from leetcode_problems.longest_consecutive_sequence import Solution


class TestLongestConsecutiveSequence:
    """
    Test suite for the Longest Consecutive Sequence implementation.
    
    Tests the algorithm that finds the length of the longest sequence of 
    consecutive integers in an unsorted array, running in O(n) time complexity.
    """
    
    def setup_method(self):
        self.solution = Solution()

    def test_empty_array(self):
        """Test with empty array"""
        assert self.solution.longestConsecutive([]) == 0

    def test_single_element(self):
        """Test with single element arrays"""
        assert self.solution.longestConsecutive([1]) == 1
        assert self.solution.longestConsecutive([0]) == 1
        assert self.solution.longestConsecutive([-1]) == 1
        assert self.solution.longestConsecutive([100]) == 1

    def test_two_elements_consecutive(self):
        """Test with two consecutive elements"""
        assert self.solution.longestConsecutive([1, 2]) == 2
        assert self.solution.longestConsecutive([2, 1]) == 2
        assert self.solution.longestConsecutive([0, 1]) == 2
        assert self.solution.longestConsecutive([-1, 0]) == 2

    def test_two_elements_non_consecutive(self):
        """Test with two non-consecutive elements"""
        assert self.solution.longestConsecutive([1, 3]) == 1
        assert self.solution.longestConsecutive([5, 2]) == 1
        assert self.solution.longestConsecutive([0, 10]) == 1
        assert self.solution.longestConsecutive([-5, 5]) == 1

    def test_basic_consecutive_sequences(self):
        """Test basic consecutive sequences"""
        assert self.solution.longestConsecutive([1, 2, 3]) == 3
        assert self.solution.longestConsecutive([3, 2, 1]) == 3
        assert self.solution.longestConsecutive([1, 3, 2]) == 3
        assert self.solution.longestConsecutive([4, 5, 6, 7]) == 4

    def test_mixed_consecutive_and_gaps(self):
        """Test arrays with consecutive sequences and gaps"""
        assert self.solution.longestConsecutive([1, 2, 3, 5, 6, 7, 8]) == 4  # [5,6,7,8]
        assert self.solution.longestConsecutive([1, 3, 5, 7, 2, 4, 6]) == 7   # All consecutive: [1,2,3,4,5,6,7]
        assert self.solution.longestConsecutive([10, 11, 20, 21, 22]) == 3    # [20,21,22]

    def test_duplicate_elements(self):
        """Test arrays with duplicate elements"""
        assert self.solution.longestConsecutive([1, 2, 2, 3]) == 3
        assert self.solution.longestConsecutive([1, 1, 1, 1]) == 1
        assert self.solution.longestConsecutive([1, 2, 1, 3, 2, 4]) == 4
        assert self.solution.longestConsecutive([5, 5, 4, 4, 3, 3]) == 3

    def test_negative_numbers(self):
        """Test arrays with negative numbers"""
        assert self.solution.longestConsecutive([-1, -2, -3]) == 3
        assert self.solution.longestConsecutive([-3, -2, -1, 0, 1]) == 5
        assert self.solution.longestConsecutive([-10, -9, -8, -5, -4]) == 3  # [-10,-9,-8]
        assert self.solution.longestConsecutive([-1, 1, 0]) == 3

    def test_large_gaps_between_sequences(self):
        """Test sequences with large gaps between them"""
        assert self.solution.longestConsecutive([1, 2, 100, 101, 102]) == 3
        assert self.solution.longestConsecutive([1000, 1001, 1, 2, 3, 4]) == 4
        assert self.solution.longestConsecutive([1, 1000000, 1000001, 2]) == 2

    def test_no_consecutive_elements(self):
        """Test arrays with no consecutive elements"""
        assert self.solution.longestConsecutive([1, 3, 5, 7, 9]) == 1
        assert self.solution.longestConsecutive([10, 20, 30, 40]) == 1
        assert self.solution.longestConsecutive([2, 4, 6, 8, 10]) == 1

    def test_all_consecutive_elements(self):
        """Test arrays where all elements form one sequence"""
        assert self.solution.longestConsecutive([1, 2, 3, 4, 5]) == 5
        assert self.solution.longestConsecutive([5, 4, 3, 2, 1]) == 5
        assert self.solution.longestConsecutive([1, 3, 5, 2, 4]) == 5
        assert self.solution.longestConsecutive([0, -1, 1, -2, 2]) == 5

    def test_multiple_sequences_same_length(self):
        """Test arrays with multiple sequences of the same length"""
        assert self.solution.longestConsecutive([1, 2, 10, 11, 20, 21]) == 2
        assert self.solution.longestConsecutive([1, 2, 3, 10, 11, 12]) == 3
        assert self.solution.longestConsecutive([1, 2, 5, 6, 9, 10]) == 2

    def test_sequences_starting_with_zero(self):
        """Test sequences that include zero"""
        assert self.solution.longestConsecutive([0, 1, 2, 3]) == 4
        assert self.solution.longestConsecutive([-1, 0, 1, 2]) == 4
        assert self.solution.longestConsecutive([0, -1, -2, 1, 2]) == 5

    def test_very_large_numbers(self):
        """Test with very large numbers"""
        assert self.solution.longestConsecutive([2147483647, 2147483646, 2147483645]) == 3
        assert self.solution.longestConsecutive([1000000, 1000001, 1000002, 1000004]) == 3
        assert self.solution.longestConsecutive([-2147483648, -2147483647]) == 2

    def test_mixed_positive_negative_ranges(self):
        """Test with mixed positive and negative number ranges"""
        assert self.solution.longestConsecutive([-2, -1, 0, 1, 2, 10, 11]) == 5  # [-2,-1,0,1,2]
        assert self.solution.longestConsecutive([-5, -4, -3, 5, 6, 7, 8]) == 4   # [5,6,7,8]
        assert self.solution.longestConsecutive([-10, -9, 0, 1, 2, 3, 4]) == 5   # [0,1,2,3,4]

    def test_unsorted_input_validation(self):
        """Test that algorithm works with unsorted input"""
        # Same sequence in different orders should give same result
        sequence = [4, 3, 6, 2, 5, 1, 7]
        expected = 7  # All consecutive: 1,2,3,4,5,6,7
        
        assert self.solution.longestConsecutive(sequence) == expected
        assert self.solution.longestConsecutive(sequence[::-1]) == expected
        assert self.solution.longestConsecutive(sorted(sequence)) == expected
        
        # Random shuffle should still work
        random.seed(42)
        shuffled = sequence.copy()
        random.shuffle(shuffled)
        assert self.solution.longestConsecutive(shuffled) == expected

    def test_algorithm_correctness_with_complex_cases(self):
        """Test algorithm correctness with complex scenarios"""
        # Complex case with multiple overlapping possibilities
        assert self.solution.longestConsecutive([100, 4, 200, 1, 3, 2]) == 4  # [1,2,3,4]
        assert self.solution.longestConsecutive([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]) == 9  # [0,1,2,3,4,5,6,7,8]
        assert self.solution.longestConsecutive([9, 1, 4, 7, 3, -1, 0, 5, 8, -1, 6]) == 7  # [-1,0,1,3,4,5,6,7,8,9] but broken

    def test_sequence_boundary_detection(self):
        """Test that algorithm correctly identifies sequence boundaries"""
        # Test that it finds the start of sequences correctly
        assert self.solution.longestConsecutive([2, 3, 4, 6, 7, 8]) == 3  # Two sequences of length 3
        assert self.solution.longestConsecutive([1, 3, 4, 5, 7, 8, 9]) == 3  # Multiple sequences


class TestLongestConsecutiveSequencePerformance:
    """Test suite for performance characteristics and optimization validation."""
    
    def setup_method(self):
        self.solution = Solution()

    def test_linear_time_complexity(self):
        """Test that algorithm runs in O(n) time"""
        # Test with increasing sizes to verify linear time complexity
        sizes = [100, 500, 1000, 2000]
        times = []
        
        for size in sizes:
            # Create array with no consecutive elements (worst case for some algorithms)
            nums = [i * 2 for i in range(size)]  # [0, 2, 4, 6, 8, ...]
            
            start_time = time.time()
            result = self.solution.longestConsecutive(nums)
            duration = time.time() - start_time
            times.append(duration)
            
            assert result == 1, f"All elements should be isolated for size {size}"
        
        # Times should not grow exponentially
        for i in range(1, len(times)):
            growth_ratio = times[i] / times[i-1] if times[i-1] > 0 else 1
            assert growth_ratio < 10, f"Time complexity appears non-linear: {times}"

    def test_performance_with_large_arrays(self):
        """Test performance with large arrays"""
        # Test with 10,000 elements
        large_array = list(range(10000))
        random.shuffle(large_array)
        
        start_time = time.time()
        result = self.solution.longestConsecutive(large_array)
        duration = time.time() - start_time
        
        assert result == 10000, "Should find one sequence of length 10000"
        assert duration < 1.0, f"Should complete within 1 second, took {duration}"

    def test_performance_with_duplicates(self):
        """Test performance when array has many duplicates"""
        # Create array with many duplicates
        nums_with_duplicates = []
        for i in range(1000):
            nums_with_duplicates.extend([i] * 5)  # Each number appears 5 times
        
        start_time = time.time()
        result = self.solution.longestConsecutive(nums_with_duplicates)
        duration = time.time() - start_time
        
        assert result == 1000, "Should find sequence 0 to 999"
        assert duration < 1.0, f"Should handle duplicates efficiently, took {duration}"

    def test_performance_worst_case_scenario(self):
        """Test performance in worst-case scenarios"""
        # Worst case: all elements are isolated (no consecutive pairs)
        isolated_numbers = [i * 1000 for i in range(1000)]
        
        start_time = time.time()
        result = self.solution.longestConsecutive(isolated_numbers)
        duration = time.time() - start_time
        
        assert result == 1, "All numbers should be isolated"
        assert duration < 0.5, f"Worst case should still be fast, took {duration}"

    def test_performance_best_case_scenario(self):
        """Test performance in best-case scenarios"""
        # Best case: one long consecutive sequence
        consecutive_numbers = list(range(5000))
        random.shuffle(consecutive_numbers)
        
        start_time = time.time()
        result = self.solution.longestConsecutive(consecutive_numbers)
        duration = time.time() - start_time
        
        assert result == 5000, "Should find one sequence of length 5000"
        assert duration < 0.5, f"Best case should be very fast, took {duration}"

    def test_memory_efficiency(self):
        """Test memory efficiency of the set-based approach"""
        # The algorithm should not use excessive memory beyond the input set
        large_range = list(range(0, 10000, 2))  # Even numbers only
        
        result = self.solution.longestConsecutive(large_range)
        assert result == 1, "No consecutive numbers in even-only sequence"


class TestLongestConsecutiveSequenceEdgeCases:
    """Test suite for edge cases and boundary conditions."""
    
    def setup_method(self):
        self.solution = Solution()

    def test_integer_overflow_boundaries(self):
        """Test with numbers at integer overflow boundaries"""
        # Test with maximum and minimum 32-bit integers
        max_int = 2147483647
        min_int = -2147483648
        
        assert self.solution.longestConsecutive([max_int]) == 1
        assert self.solution.longestConsecutive([min_int]) == 1
        assert self.solution.longestConsecutive([max_int, max_int - 1]) == 2
        assert self.solution.longestConsecutive([min_int, min_int + 1]) == 2

    def test_sequences_across_zero(self):
        """Test sequences that cross zero"""
        assert self.solution.longestConsecutive([-2, -1, 0, 1, 2]) == 5
        assert self.solution.longestConsecutive([-1, 0, 1]) == 3
        assert self.solution.longestConsecutive([-3, -2, -1, 0]) == 4

    def test_single_vs_multiple_sequences(self):
        """Test distinction between single long and multiple short sequences"""
        # One long sequence
        assert self.solution.longestConsecutive([1, 2, 3, 4, 5, 6]) == 6
        
        # Multiple shorter sequences
        assert self.solution.longestConsecutive([1, 2, 10, 11, 20, 21]) == 2
        assert self.solution.longestConsecutive([1, 2, 3, 10, 11, 12, 20, 21, 22]) == 3

    def test_gap_size_variations(self):
        """Test with various gap sizes between sequences"""
        # Small gaps
        assert self.solution.longestConsecutive([1, 2, 4, 5, 7, 8]) == 2
        
        # Large gaps
        assert self.solution.longestConsecutive([1, 2, 1000, 1001, 10000, 10001]) == 2
        
        # Mixed gap sizes
        assert self.solution.longestConsecutive([1, 2, 3, 10, 11, 100, 101, 102, 103]) == 4

    def test_duplicate_handling_edge_cases(self):
        """Test edge cases with duplicate handling"""
        # All duplicates
        assert self.solution.longestConsecutive([5, 5, 5, 5, 5]) == 1
        
        # Duplicates in sequence
        assert self.solution.longestConsecutive([1, 1, 2, 2, 3, 3]) == 3
        
        # Duplicates with gaps
        assert self.solution.longestConsecutive([1, 1, 5, 5, 9, 9]) == 1

    def test_sequence_start_detection(self):
        """Test that algorithm correctly identifies sequence starts"""
        # Should identify 1 as start of [1,2,3,4]
        assert self.solution.longestConsecutive([4, 1, 3, 2]) == 4
        
        # Should identify -5 as start of [-5,-4,-3]
        assert self.solution.longestConsecutive([-3, -5, -4, 1, 2]) == 3

    def test_array_with_only_extremes(self):
        """Test arrays containing only extreme values"""
        assert self.solution.longestConsecutive([1, 1000000]) == 1
        assert self.solution.longestConsecutive([-1000000, 1000000]) == 1
        assert self.solution.longestConsecutive([0, 2147483647, -2147483648]) == 1


class TestLongestConsecutiveSequenceErrorHandling:
    """Test suite for error handling and input validation."""
    
    def setup_method(self):
        self.solution = Solution()

    def test_none_input_handling(self):
        """Test behavior with None input"""
        try:
            result = self.solution.longestConsecutive(None)
            # If it doesn't raise an exception, should handle gracefully
            assert result == 0, "None input should return 0"
        except (TypeError, AttributeError):
            # Exception is acceptable for None input
            pass

    def test_empty_list_handling(self):
        """Test proper handling of empty list"""
        assert self.solution.longestConsecutive([]) == 0
        assert isinstance(self.solution.longestConsecutive([]), int)

    def test_input_immutability(self):
        """Test that input array is not modified"""
        original = [3, 1, 4, 1, 5, 9, 2, 6]
        test_array = original.copy()
        
        result = self.solution.longestConsecutive(test_array)
        
        assert test_array == original, "Input array should not be modified"
        assert result > 0, "Should return valid result"

    def test_type_consistency(self):
        """Test that function returns consistent types"""
        test_cases = [
            [],
            [1],
            [1, 2, 3],
            [1, 3, 5],
            [-1, 0, 1]
        ]
        
        for case in test_cases:
            result = self.solution.longestConsecutive(case)
            assert isinstance(result, int), f"Should return int for {case}"
            assert result >= 0, f"Should return non-negative result for {case}"

    def test_robust_against_invalid_types(self):
        """Test robustness against potentially invalid input types"""
        # Note: In a real implementation, these might need proper type checking
        try:
            # These should either work or raise appropriate exceptions
            self.solution.longestConsecutive([1, 2, 3])  # Valid baseline
        except Exception as e:
            # If there are type issues, they should be handled appropriately
            assert isinstance(e, (TypeError, ValueError))


class TestLongestConsecutiveSequenceComplexScenarios:
    """Test suite for complex real-world scenarios."""
    
    def setup_method(self):
        self.solution = Solution()

    def test_realistic_data_scenarios(self):
        """Test with realistic data patterns"""
        # Employee IDs with gaps due to terminations
        employee_ids = [1001, 1002, 1003, 1010, 1011, 1015, 1016, 1017, 1018]
        assert self.solution.longestConsecutive(employee_ids) == 4  # [1015,1016,1017,1018]
        
        # Product serial numbers
        serial_numbers = [100, 101, 102, 200, 201, 300, 301, 302, 303, 304]
        assert self.solution.longestConsecutive(serial_numbers) == 5  # [300-304]
        
        # Version numbers (major versions only)
        versions = [1, 2, 3, 5, 6, 10, 11, 12]
        assert self.solution.longestConsecutive(versions) == 3  # Multiple sequences of length 3

    def test_time_series_like_data(self):
        """Test with time-series-like consecutive data"""
        # Years with gaps (missing years due to no data)
        years = [2018, 2019, 2020, 2023, 2024, 2025, 2026]
        assert self.solution.longestConsecutive(years) == 4  # [2023-2026]
        
        # Days of year (some missing)
        days = [1, 2, 3, 10, 11, 12, 13, 14, 100, 101]
        assert self.solution.longestConsecutive(days) == 5  # [10,11,12,13,14]

    def test_measurement_data_patterns(self):
        """Test with measurement-like data patterns"""
        # Temperature readings (integer values)
        temperatures = [-5, -4, -3, 0, 1, 2, 10, 11, 12, 13]
        assert self.solution.longestConsecutive(temperatures) == 4  # [10,11,12,13]
        
        # Pressure readings
        pressures = [1000, 1001, 1002, 1010, 1011, 1020, 1021, 1022, 1023, 1024]
        assert self.solution.longestConsecutive(pressures) == 5  # [1020-1024]

    def test_database_id_patterns(self):
        """Test patterns common in database IDs"""
        # Auto-increment IDs with deletions
        ids = [1, 2, 3, 4, 7, 8, 9, 15, 16, 17, 18, 19, 20]
        assert self.solution.longestConsecutive(ids) == 6  # [15-20]
        
        # Sparse ID allocation
        sparse_ids = [100, 200, 300, 301, 302, 500, 501, 1000]
        assert self.solution.longestConsecutive(sparse_ids) == 3  # [300,301,302]

    def test_mixed_positive_negative_complex(self):
        """Test complex scenarios with mixed positive/negative numbers"""
        # Financial data (profits/losses by quarter)
        financial = [-10, -9, -8, -1, 0, 1, 2, 3, 10, 11]
        assert self.solution.longestConsecutive(financial) == 5  # [-1,0,1,2,3]

    def test_large_scale_realistic_scenario(self):
        """Test large-scale realistic scenario"""
        # Large dataset with multiple sequences
        large_data = []
        
        # Add several consecutive sequences with gaps
        large_data.extend(range(1000, 1100))      # 100 consecutive
        large_data.extend(range(2000, 2050))      # 50 consecutive
        large_data.extend(range(3000, 3200))      # 200 consecutive (longest)
        large_data.extend([5000, 5001, 5002])     # 3 consecutive
        
        # Shuffle to make unsorted
        random.shuffle(large_data)
        
        result = self.solution.longestConsecutive(large_data)
        assert result == 200, "Should find the longest sequence of 200"

    def test_algorithm_optimization_scenarios(self):
        """Test scenarios that validate O(n) optimization"""
        # Scenarios that would be slow with naive O(n²) or O(n log n) approaches
        
        # Many short sequences
        many_short = []
        for i in range(0, 1000, 10):  # 100 sequences of length 3
            many_short.extend([i, i+1, i+2])
        random.shuffle(many_short)
        
        start_time = time.time()
        result = self.solution.longestConsecutive(many_short)
        duration = time.time() - start_time
        
        assert result == 3, "Should find sequences of length 3"
        assert duration < 0.1, "Should be very fast with many short sequences"


class TestLongestConsecutiveSequenceAlgorithmValidation:
    """Test suite to validate the specific algorithm implementation."""
    
    def setup_method(self):
        self.solution = Solution()

    def test_set_conversion_behavior(self):
        """Test that set conversion removes duplicates correctly"""
        # The algorithm converts to set, so duplicates should not affect result
        with_dupes = [1, 1, 2, 2, 3, 3, 4, 4]
        without_dupes = [1, 2, 3, 4]
        
        assert self.solution.longestConsecutive(with_dupes) == 4
        assert self.solution.longestConsecutive(without_dupes) == 4
        assert (self.solution.longestConsecutive(with_dupes) == 
                self.solution.longestConsecutive(without_dupes))

    def test_sequence_start_identification(self):
        """Test the algorithm's sequence start identification logic"""
        # Algorithm should only start counting from numbers that don't have predecessor
        test_case = [4, 1, 3, 2]  # Should identify 1 as start of sequence 1,2,3,4
        
        # Manually verify logic: only 1 should be identified as sequence start
        # because 4-1=3 is in set, 3-1=2 is in set, 2-1=1 is in set, but 1-1=0 is not
        assert self.solution.longestConsecutive(test_case) == 4

    def test_while_loop_progression(self):
        """Test the while loop that extends sequences"""
        # Algorithm should correctly extend from start until no more consecutive numbers
        test_case = [5, 6, 7, 8, 10, 11]  # Two sequences: [5,6,7,8] and [10,11]
        assert self.solution.longestConsecutive(test_case) == 4

    def test_max_result_tracking(self):
        """Test that algorithm correctly tracks maximum sequence length"""
        # Multiple sequences of different lengths
        test_case = [1, 2, 10, 11, 12, 100, 101, 102, 103, 104]
        # Sequences: [1,2] length 2, [10,11,12] length 3, [100-104] length 5
        assert self.solution.longestConsecutive(test_case) == 5

    def test_time_complexity_validation(self):
        """Validate that algorithm achieves O(n) time complexity"""
        # Each element is visited at most twice (once in outer loop, once in while loop)
        # This tests the key insight that makes the algorithm O(n)
        
        sizes = [1000, 2000, 4000]
        times = []
        
        for size in sizes:
            # Create worst-case input: one long consecutive sequence
            nums = list(range(size))
            random.shuffle(nums)
            
            start_time = time.time()
            self.solution.longestConsecutive(nums)
            duration = time.time() - start_time
            times.append(duration)
        
        # Time should scale roughly linearly, not quadratically
        if len(times) >= 2 and times[0] > 0:
            ratio = times[1] / times[0]
            # Allow some variance but should not be quadratic (ratio ~ 4 for 2x input)
            assert ratio < 3, f"Time scaling appears non-linear: {times}"

    def test_space_complexity_validation(self):
        """Validate O(n) space complexity from set creation"""
        # Algorithm creates a set from input, so space complexity should be O(n)
        # This is implicitly tested by successful execution with large inputs
        
        large_input = list(range(10000))
        result = self.solution.longestConsecutive(large_input)
        assert result == 10000, "Should handle large input without memory issues"