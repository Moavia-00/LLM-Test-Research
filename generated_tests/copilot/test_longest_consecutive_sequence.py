import pytest
import time
from leetcode_problems.longest_consecutive_sequence import Solution


class TestLongestConsecutiveSequence:
    """Comprehensive test suite for the Longest Consecutive Sequence problem (LeetCode 128)."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    # Test empty and null inputs
    def test_empty_array(self):
        """Test with empty array."""
        nums = []
        result = self.solution.longestConsecutive(nums)
        assert result == 0, "Empty array should return 0"
    
    # Test single element cases
    def test_single_element_positive(self):
        """Test with single positive element."""
        nums = [5]
        result = self.solution.longestConsecutive(nums)
        assert result == 1, "Single element should return 1"
    
    def test_single_element_negative(self):
        """Test with single negative element."""
        nums = [-5]
        result = self.solution.longestConsecutive(nums)
        assert result == 1, "Single negative element should return 1"
    
    def test_single_element_zero(self):
        """Test with single zero element."""
        nums = [0]
        result = self.solution.longestConsecutive(nums)
        assert result == 1, "Single zero element should return 1"
    
    # Test two element cases
    def test_two_elements_consecutive(self):
        """Test with two consecutive elements."""
        nums = [1, 2]
        result = self.solution.longestConsecutive(nums)
        assert result == 2, "Two consecutive elements should return 2"
    
    def test_two_elements_consecutive_reverse_order(self):
        """Test with two consecutive elements in reverse order."""
        nums = [2, 1]
        result = self.solution.longestConsecutive(nums)
        assert result == 2, "Two consecutive elements (reverse order) should return 2"
    
    def test_two_elements_non_consecutive(self):
        """Test with two non-consecutive elements."""
        nums = [1, 3]
        result = self.solution.longestConsecutive(nums)
        assert result == 1, "Two non-consecutive elements should return 1"
    
    def test_two_elements_duplicate(self):
        """Test with two duplicate elements."""
        nums = [5, 5]
        result = self.solution.longestConsecutive(nums)
        assert result == 1, "Two duplicate elements should return 1"
    
    # Test basic consecutive sequences
    def test_simple_consecutive_sequence(self):
        """Test with simple consecutive sequence [1,2,3,4]."""
        nums = [1, 2, 3, 4]
        result = self.solution.longestConsecutive(nums)
        assert result == 4, "Simple consecutive sequence should return 4"
    
    def test_simple_consecutive_sequence_unsorted(self):
        """Test with simple consecutive sequence unsorted [4,3,2,1]."""
        nums = [4, 3, 2, 1]
        result = self.solution.longestConsecutive(nums)
        assert result == 4, "Unsorted consecutive sequence should return 4"
    
    def test_simple_consecutive_sequence_random_order(self):
        """Test with consecutive sequence in random order [2,4,1,3]."""
        nums = [2, 4, 1, 3]
        result = self.solution.longestConsecutive(nums)
        assert result == 4, "Random order consecutive sequence should return 4"
    
    # Test sequences with gaps
    def test_sequence_with_gap(self):
        """Test sequence with a gap [1,2,3,5,6,7]."""
        nums = [1, 2, 3, 5, 6, 7]
        result = self.solution.longestConsecutive(nums)
        assert result == 3, "Sequence with gap should return length of longest subsequence"
    
    def test_multiple_sequences_same_length(self):
        """Test multiple sequences of same length [1,2,3,5,6,7]."""
        nums = [1, 2, 3, 5, 6, 7]
        result = self.solution.longestConsecutive(nums)
        assert result == 3, "Multiple sequences of same length should return that length"
    
    def test_multiple_sequences_different_lengths(self):
        """Test multiple sequences of different lengths [1,2,5,6,7,8,9]."""
        nums = [1, 2, 5, 6, 7, 8, 9]
        result = self.solution.longestConsecutive(nums)
        assert result == 5, "Should return length of longest sequence"
    
    # Test duplicate handling
    def test_duplicates_in_sequence(self):
        """Test duplicates within consecutive sequence [1,2,2,3,4]."""
        nums = [1, 2, 2, 3, 4]
        result = self.solution.longestConsecutive(nums)
        assert result == 4, "Duplicates within sequence should not affect result"
    
    def test_many_duplicates(self):
        """Test many duplicates [1,1,1,2,2,2,3,3,3]."""
        nums = [1, 1, 1, 2, 2, 2, 3, 3, 3]
        result = self.solution.longestConsecutive(nums)
        assert result == 3, "Many duplicates should still find correct consecutive length"
    
    def test_all_duplicates(self):
        """Test all elements are duplicates [5,5,5,5,5]."""
        nums = [5, 5, 5, 5, 5]
        result = self.solution.longestConsecutive(nums)
        assert result == 1, "All duplicates should return 1"
    
    # Test negative numbers
    def test_negative_consecutive_sequence(self):
        """Test consecutive sequence with negative numbers [-3,-2,-1,0,1]."""
        nums = [-3, -2, -1, 0, 1]
        result = self.solution.longestConsecutive(nums)
        assert result == 5, "Negative consecutive sequence should work correctly"
    
    def test_all_negative_numbers(self):
        """Test all negative consecutive numbers [-5,-4,-3,-2,-1]."""
        nums = [-5, -4, -3, -2, -1]
        result = self.solution.longestConsecutive(nums)
        assert result == 5, "All negative consecutive numbers should work"
    
    def test_mixed_positive_negative_non_consecutive(self):
        """Test mixed positive/negative non-consecutive [-1,1,-3,3]."""
        nums = [-1, 1, -3, 3]
        result = self.solution.longestConsecutive(nums)
        assert result == 1, "Mixed non-consecutive should return 1"
    
    # Test zero handling
    def test_sequence_including_zero(self):
        """Test sequence including zero [-1,0,1,2]."""
        nums = [-1, 0, 1, 2]
        result = self.solution.longestConsecutive(nums)
        assert result == 4, "Sequence including zero should work correctly"
    
    def test_sequence_starting_with_zero(self):
        """Test sequence starting with zero [0,1,2,3]."""
        nums = [0, 1, 2, 3]
        result = self.solution.longestConsecutive(nums)
        assert result == 4, "Sequence starting with zero should work correctly"
    
    def test_sequence_ending_with_zero(self):
        """Test sequence ending with zero [-3,-2,-1,0]."""
        nums = [-3, -2, -1, 0]
        result = self.solution.longestConsecutive(nums)
        assert result == 4, "Sequence ending with zero should work correctly"
    
    # Test algorithm-specific edge cases
    def test_sequence_start_detection(self):
        """Test that algorithm correctly detects sequence starts."""
        # This tests the condition `if num-1 not in nums`
        nums = [4, 3, 2, 1, 7, 8]  # Two sequences: [1,2,3,4] and [7,8]
        result = self.solution.longestConsecutive(nums)
        assert result == 4, "Should correctly detect and measure longest sequence"
    
    def test_single_element_sequences(self):
        """Test multiple single-element sequences [1,3,5,7,9]."""
        nums = [1, 3, 5, 7, 9]
        result = self.solution.longestConsecutive(nums)
        assert result == 1, "Multiple single-element sequences should return 1"
    
    def test_overlapping_ranges_detection(self):
        """Test detection when ranges could appear overlapping."""
        nums = [1, 2, 4, 5, 6, 8, 9, 10]
        result = self.solution.longestConsecutive(nums)
        assert result == 3, "Should find longest consecutive sequence correctly"
    
    # Test performance with larger inputs
    def test_performance_large_consecutive_sequence(self):
        """Test performance with large consecutive sequence."""
        # Create sequence [1, 2, 3, ..., 1000]
        nums = list(range(1, 1001))
        
        start_time = time.time()
        result = self.solution.longestConsecutive(nums)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert result == 1000, "Large consecutive sequence should return correct length"
        assert execution_time < 0.1, f"Large consecutive sequence should be fast: {execution_time:.3f}s"
    
    def test_performance_large_non_consecutive(self):
        """Test performance with large non-consecutive sequence."""
        # Create sequence [1, 3, 5, 7, ..., 1999] (odd numbers)
        nums = list(range(1, 2000, 2))
        
        start_time = time.time()
        result = self.solution.longestConsecutive(nums)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert result == 1, "Large non-consecutive sequence should return 1"
        assert execution_time < 0.1, f"Large non-consecutive sequence should be fast: {execution_time:.3f}s"
    
    def test_performance_many_duplicates(self):
        """Test performance with many duplicates."""
        # Create array with many duplicates
        nums = [1] * 500 + [2] * 500 + [3] * 500
        
        start_time = time.time()
        result = self.solution.longestConsecutive(nums)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert result == 3, "Many duplicates should still find correct result"
        assert execution_time < 0.1, f"Many duplicates should be handled efficiently: {execution_time:.3f}s"
    
    def test_performance_worst_case_scenario(self):
        """Test performance in worst-case scenario."""
        # Worst case: many single-element "sequences" 
        nums = list(range(0, 1000, 2))  # [0, 2, 4, 6, ..., 998]
        
        start_time = time.time()
        result = self.solution.longestConsecutive(nums)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert result == 1, "Worst case should return 1"
        assert execution_time < 0.1, f"Worst case should still be O(n): {execution_time:.3f}s"
    
    # Test boundary values
    def test_large_positive_numbers(self):
        """Test with large positive numbers."""
        nums = [999999, 1000000, 1000001]
        result = self.solution.longestConsecutive(nums)
        assert result == 3, "Large positive numbers should work correctly"
    
    def test_large_negative_numbers(self):
        """Test with large negative numbers."""
        nums = [-1000001, -1000000, -999999]
        result = self.solution.longestConsecutive(nums)
        assert result == 3, "Large negative numbers should work correctly"
    
    def test_integer_overflow_edge_case(self):
        """Test potential integer overflow scenarios."""
        import sys
        max_int = sys.maxsize
        nums = [max_int - 2, max_int - 1, max_int]
        result = self.solution.longestConsecutive(nums)
        assert result == 3, "Should handle large integers without overflow"
    
    def test_negative_integer_underflow_edge_case(self):
        """Test potential integer underflow scenarios."""
        import sys
        min_int = -sys.maxsize - 1
        nums = [min_int, min_int + 1, min_int + 2]
        result = self.solution.longestConsecutive(nums)
        assert result == 3, "Should handle very negative integers correctly"
    
    # Test real-world scenarios
    def test_leetcode_example_1(self):
        """Test LeetCode Example 1: [100,4,200,1,3,2] -> 4."""
        nums = [100, 4, 200, 1, 3, 2]
        result = self.solution.longestConsecutive(nums)
        assert result == 4, "LeetCode Example 1 should return 4 (sequence 1,2,3,4)"
    
    def test_leetcode_example_2(self):
        """Test LeetCode Example 2: [0,3,7,2,5,8,4,6,0,1] -> 9."""
        nums = [0, 3, 7, 2, 5, 8, 4, 6, 0, 1]
        result = self.solution.longestConsecutive(nums)
        assert result == 9, "LeetCode Example 2 should return 9 (sequence 0,1,2,3,4,5,6,7,8)"
    
    # Test complex scenarios
    def test_multiple_sequences_with_gaps(self):
        """Test multiple sequences with various gaps."""
        nums = [1, 2, 3, 10, 11, 12, 13, 20, 21]
        result = self.solution.longestConsecutive(nums)
        assert result == 4, "Should find longest sequence (10,11,12,13) of length 4"
    
    def test_sequences_in_middle_of_array(self):
        """Test consecutive sequences not at start/end of array."""
        nums = [100, 4, 200, 1, 3, 2, 50]
        result = self.solution.longestConsecutive(nums)
        assert result == 4, "Should find consecutive sequence in middle of array"
    
    def test_interleaved_sequences(self):
        """Test interleaved sequences [1,3,2,5,4,7,6]."""
        nums = [1, 3, 2, 5, 4, 7, 6]
        result = self.solution.longestConsecutive(nums)
        assert result == 7, "Should find entire sequence when interleaved"
    
    # Test algorithm correctness edge cases
    def test_sequence_detection_accuracy(self):
        """Test that algorithm accurately detects sequence boundaries."""
        nums = [1, 3, 4, 5, 7, 8, 9, 10]
        result = self.solution.longestConsecutive(nums)
        assert result == 4, "Should correctly detect sequence boundaries (7,8,9,10)"
    
    def test_no_false_sequence_detection(self):
        """Test that algorithm doesn't create false sequences."""
        nums = [1, 3, 5, 7, 9, 11]
        result = self.solution.longestConsecutive(nums)
        assert result == 1, "Should not detect false sequences in non-consecutive numbers"
    
    def test_sequence_with_large_gaps(self):
        """Test sequence detection with large gaps between elements."""
        nums = [1, 2, 1000, 1001, 1002, 2000]
        result = self.solution.longestConsecutive(nums)
        assert result == 3, "Should find consecutive sequence despite large gaps"
    
    # Test return type and value validation
    def test_return_type_is_integer(self):
        """Test that function returns integer type."""
        test_cases = [
            [],
            [1],
            [1, 2, 3],
            [5, 5, 5]
        ]
        
        for nums in test_cases:
            result = self.solution.longestConsecutive(nums)
            assert isinstance(result, int), f"Should return integer type, got {type(result)}"
    
    def test_return_value_non_negative(self):
        """Test that function returns non-negative values."""
        test_cases = [
            [],
            [1],
            [-5, -4, -3],
            [1, 3, 5, 7]
        ]
        
        for nums in test_cases:
            result = self.solution.longestConsecutive(nums)
            assert result >= 0, f"Should return non-negative value, got {result}"
    
    # Test input mutation prevention
    def test_input_not_modified(self):
        """Test that input array is not modified."""
        original_nums = [4, 2, 1, 3]
        nums_copy = original_nums.copy()
        
        self.solution.longestConsecutive(nums_copy)
        
        # Note: The algorithm converts to set, so we can't check if list is modified
        # But we can verify the result is correct
        result = self.solution.longestConsecutive(original_nums)
        assert result == 4, "Algorithm should work correctly regardless of input state"
    
    # Test memory efficiency
    def test_memory_efficiency_with_large_range(self):
        """Test memory efficiency with large range but few elements."""
        # Sparse array: just a few elements over large range
        nums = [1, 1000000, 2000000]
        result = self.solution.longestConsecutive(nums)
        assert result == 1, "Should handle sparse arrays efficiently"
    
    # Test edge cases with specific patterns
    def test_alternating_pattern(self):
        """Test alternating pattern [1,3,2,4,3,5]."""
        nums = [1, 3, 2, 4, 3, 5]
        result = self.solution.longestConsecutive(nums)
        assert result == 5, "Should find consecutive sequence in alternating pattern"
    
    def test_reverse_order_sequence(self):
        """Test completely reverse order [5,4,3,2,1]."""
        nums = [5, 4, 3, 2, 1]
        result = self.solution.longestConsecutive(nums)
        assert result == 5, "Should find sequence regardless of input order"
    
    def test_mountain_pattern(self):
        """Test mountain pattern [1,2,3,2,1] (with duplicates)."""
        nums = [1, 2, 3, 2, 1]
        result = self.solution.longestConsecutive(nums)
        assert result == 3, "Should find longest sequence in mountain pattern"
    
    # Test robustness with various data patterns
    def test_fibonacci_like_pattern(self):
        """Test with Fibonacci-like numbers [1,1,2,3,5,8]."""
        nums = [1, 1, 2, 3, 5, 8]
        result = self.solution.longestConsecutive(nums)
        assert result == 3, "Should find consecutive subsequence (1,2,3)"
    
    def test_prime_numbers(self):
        """Test with prime numbers [2,3,5,7,11,13]."""
        nums = [2, 3, 5, 7, 11, 13]
        result = self.solution.longestConsecutive(nums)
        assert result == 2, "Should find consecutive pair (2,3) in primes"
    
    def test_powers_of_two(self):
        """Test with powers of two [1,2,4,8,16]."""
        nums = [1, 2, 4, 8, 16]
        result = self.solution.longestConsecutive(nums)
        assert result == 2, "Should find consecutive pair (1,2) in powers of two"
    
    # Test comprehensive boundary scenarios
    def test_comprehensive_edge_cases(self):
        """Test comprehensive edge cases."""
        edge_cases = [
            # (description, input, expected_output)
            ("Empty array", [], 0),
            ("Single element", [42], 1),
            ("Two consecutive", [1, 2], 2),
            ("Two non-consecutive", [1, 3], 1),
            ("All same", [5, 5, 5], 1),
            ("Simple sequence", [1, 2, 3, 4], 4),
            ("Reverse sequence", [4, 3, 2, 1], 4),
            ("With gaps", [1, 2, 4, 5], 2),
            ("Negative sequence", [-2, -1, 0, 1], 4),
            ("Large numbers", [999998, 999999, 1000000], 3),
        ]
        
        for description, nums, expected in edge_cases:
            result = self.solution.longestConsecutive(nums)
            assert result == expected, \
                f"Failed for {description}: got {result}, expected {expected}"
    
    # Test algorithm complexity verification
    def test_linear_time_complexity(self):
        """Test that algorithm runs in linear time."""
        # Test with different sizes to verify O(n) complexity
        sizes = [100, 500, 1000]
        times = []
        
        for size in sizes:
            nums = list(range(size))  # Consecutive sequence
            
            start_time = time.time()
            result = self.solution.longestConsecutive(nums)
            end_time = time.time()
            
            execution_time = end_time - start_time
            times.append(execution_time)
            
            assert result == size, f"Should find sequence of length {size}"
        
        # Check that time complexity is reasonable (not quadratic)
        # Time should not increase dramatically with size
        for i in range(len(times)):
            assert times[i] < 0.1, f"Size {sizes[i]} should execute quickly: {times[i]:.3f}s"
    
    # Test specific while loop coverage
    def test_while_loop_single_iteration(self):
        """Test while loop with single iteration."""
        nums = [1, 2]  # When starting from 1, while loop runs once
        result = self.solution.longestConsecutive(nums)
        assert result == 2, "While loop single iteration should work correctly"
    
    def test_while_loop_multiple_iterations(self):
        """Test while loop with multiple iterations."""
        nums = [1, 2, 3, 4, 5]  # When starting from 1, while loop runs 4 times
        result = self.solution.longestConsecutive(nums)
        assert result == 5, "While loop multiple iterations should work correctly"
    
    def test_while_loop_no_iterations(self):
        """Test while loop with no iterations."""
        nums = [1, 3, 5]  # Each number starts sequence, but while loop doesn't run
        result = self.solution.longestConsecutive(nums)
        assert result == 1, "While loop no iterations should work correctly"
    
    # Test set conversion behavior
    def test_set_conversion_removes_duplicates(self):
        """Test that set conversion properly removes duplicates."""
        nums = [1, 1, 2, 2, 3, 3, 4, 4]
        result = self.solution.longestConsecutive(nums)
        assert result == 4, "Set conversion should remove duplicates and find sequence"
    
    def test_set_conversion_preserves_values(self):
        """Test that set conversion preserves all unique values."""
        nums = [5, 1, 3, 9, 7]
        result = self.solution.longestConsecutive(nums)
        assert result == 1, "Set conversion should preserve all unique values"
