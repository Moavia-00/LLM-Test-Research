import pytest
from leetcode_problems.longest_consecutive_sequence import Solution


class TestLongestConsecutiveSequence:
    """Test suite for Solution.longestConsecutive method"""
    
    def setup_method(self):
        """Setup test fixture"""
        self.solution = Solution()
    
    # Basic functionality tests
    def test_empty_array(self):
        """Test empty array returns 0"""
        result = self.solution.longestConsecutive([])
        assert result == 0
    
    def test_single_element(self):
        """Test single element returns 1"""
        test_cases = [0, 1, -1, 100, -100]
        for num in test_cases:
            result = self.solution.longestConsecutive([num])
            assert result == 1, f"Failed for single element {num}"
    
    def test_two_consecutive_elements(self):
        """Test two consecutive elements returns 2"""
        test_cases = [
            [1, 2],
            [2, 1],  # Order shouldn't matter
            [0, 1],
            [-1, 0],
            [100, 101],
            [-2, -1]
        ]
        
        for nums in test_cases:
            result = self.solution.longestConsecutive(nums)
            assert result == 2, f"Failed for consecutive pair {nums}"
    
    def test_two_non_consecutive_elements(self):
        """Test two non-consecutive elements returns 1"""
        test_cases = [
            [1, 3],
            [1, 100],
            [0, 2],
            [-1, 1],
            [10, 20]
        ]
        
        for nums in test_cases:
            result = self.solution.longestConsecutive(nums)
            assert result == 1, f"Failed for non-consecutive pair {nums}"
    
    def test_basic_consecutive_sequence(self):
        """Test basic consecutive sequences"""
        test_cases = [
            ([100, 4, 200, 1, 3, 2], 4),  # LeetCode example: [1,2,3,4]
            ([0, 3, 7, 2, 5, 8, 4, 6, 0, 1], 9),  # [0,1,2,3,4,5,6,7,8]
            ([1, 2, 3, 4, 5], 5),  # Already sorted consecutive
            ([5, 4, 3, 2, 1], 5),  # Reverse sorted consecutive
            ([1, 3, 5, 2, 4], 5)   # Unordered consecutive
        ]
        
        for nums, expected in test_cases:
            result = self.solution.longestConsecutive(nums)
            assert result == expected, f"Failed for {nums}, expected {expected}, got {result}"
    
    # Edge cases and boundary conditions
    def test_duplicate_elements(self):
        """Test arrays with duplicate elements"""
        test_cases = [
            ([1, 1, 1], 1),
            ([1, 2, 2, 3], 3),
            ([1, 1, 2, 2, 3, 3], 3),
            ([5, 5, 5, 5], 1),
            ([1, 2, 3, 1, 2, 3], 3)
        ]
        
        for nums, expected in test_cases:
            result = self.solution.longestConsecutive(nums)
            assert result == expected, f"Failed for duplicates {nums}"
    
    def test_negative_numbers(self):
        """Test arrays with negative numbers"""
        test_cases = [
            ([-1, -2, -3], 3),  # Consecutive negatives
            ([-3, -1, -2], 3),  # Unordered consecutive negatives
            ([-1, 0, 1], 3),    # Crossing zero
            ([-5, -4, -3, -1, 0, 1], 3),  # Multiple sequences with negatives
            ([-10, -9, -8, 5, 6, 7], 3)   # Two separate sequences
        ]
        
        for nums, expected in test_cases:
            result = self.solution.longestConsecutive(nums)
            assert result == expected, f"Failed for negatives {nums}"
    
    def test_zero_in_sequence(self):
        """Test sequences containing zero"""
        test_cases = [
            ([0], 1),
            ([-1, 0, 1], 3),
            ([0, 1, 2], 3),
            ([-2, -1, 0], 3),
            ([0, 0, 0], 1)
        ]
        
        for nums, expected in test_cases:
            result = self.solution.longestConsecutive(nums)
            assert result == expected, f"Failed for zero sequence {nums}"
    
    def test_large_gaps_between_numbers(self):
        """Test arrays with large gaps between numbers"""
        test_cases = [
            ([1, 1000000], 1),
            ([1, 2, 1000000, 1000001], 2),
            ([-1000000, -999999, 1000000], 2),
            ([1, 100, 200, 300], 1)
        ]
        
        for nums, expected in test_cases:
            result = self.solution.longestConsecutive(nums)
            assert result == expected, f"Failed for large gaps {nums}"
    
    def test_multiple_sequences_same_length(self):
        """Test arrays with multiple sequences of same length"""
        test_cases = [
            ([1, 2, 4, 5], 2),      # Two sequences of length 2
            ([1, 2, 3, 10, 11, 12], 3),  # Two sequences of length 3
            ([1, 3, 5, 7, 9], 1),   # All single elements
            ([1, 2, 5, 6, 9, 10], 2)     # Three sequences of length 2
        ]
        
        for nums, expected in test_cases:
            result = self.solution.longestConsecutive(nums)
            assert result == expected, f"Failed for multiple sequences {nums}"
    
    def test_overlapping_ranges(self):
        """Test that duplicates don't create false sequences"""
        test_cases = [
            ([1, 2, 3, 2, 3, 4], 4),  # [1,2,3,4] despite duplicates
            ([5, 4, 3, 4, 5, 6], 4),  # [3,4,5,6] despite duplicates
            ([1, 1, 2, 2, 3, 3, 4, 4], 4)  # [1,2,3,4] with all duplicates
        ]
        
        for nums, expected in test_cases:
            result = self.solution.longestConsecutive(nums)
            assert result == expected, f"Failed for overlapping ranges {nums}"
    
    # Performance considerations
    def test_large_array_no_sequence(self):
        """Test large array with no consecutive sequence"""
        # Create array with gaps of 2: [0, 2, 4, 6, 8, ...]
        nums = [i * 2 for i in range(1000)]
        result = self.solution.longestConsecutive(nums)
        assert result == 1
    
    def test_large_array_full_sequence(self):
        """Test large array that is fully consecutive"""
        nums = list(range(1000))
        result = self.solution.longestConsecutive(nums)
        assert result == 1000
    
    def test_large_array_with_duplicates(self):
        """Test large array with many duplicates"""
        nums = [i // 3 for i in range(3000)]  # Each number appears 3 times
        result = self.solution.longestConsecutive(nums)
        assert result == 1000  # 0 to 999 consecutive
    
    def test_performance_worst_case(self):
        """Test performance worst case scenario"""
        # Array where we need to check many starting points
        nums = list(range(500)) + list(range(1000, 1500))
        result = self.solution.longestConsecutive(nums)
        assert result == 500
    
    # Boundary value tests
    def test_minimum_values(self):
        """Test with minimum possible values"""
        test_cases = [
            ([-2**31, -2**31 + 1], 2),  # Minimum 32-bit integers
            ([-2**31], 1),
            ([-2**31, -2**31 + 2], 1)   # Gap in minimum range
        ]
        
        for nums, expected in test_cases:
            result = self.solution.longestConsecutive(nums)
            assert result == expected, f"Failed for minimum values {nums}"
    
    def test_maximum_values(self):
        """Test with maximum possible values"""
        test_cases = [
            ([2**31 - 2, 2**31 - 1], 2),  # Maximum 32-bit integers
            ([2**31 - 1], 1),
            ([2**31 - 3, 2**31 - 1], 1)   # Gap in maximum range
        ]
        
        for nums, expected in test_cases:
            result = self.solution.longestConsecutive(nums)
            assert result == expected, f"Failed for maximum values {nums}"
    
    def test_mixed_extreme_values(self):
        """Test with mix of extreme values"""
        test_cases = [
            ([-2**31, 2**31 - 1], 1),  # Min and max values
            ([-2**31, -2**31 + 1, 2**31 - 2, 2**31 - 1], 2),  # Two pairs at extremes
            ([0, -2**31, 2**31 - 1], 1)  # Zero with extremes
        ]
        
        for nums, expected in test_cases:
            result = self.solution.longestConsecutive(nums)
            assert result == expected, f"Failed for extreme values {nums}"
    
    # Algorithm-specific tests
    def test_set_conversion_behavior(self):
        """Test that set conversion works correctly"""
        # Test that duplicates are properly handled by set conversion
        nums = [1, 1, 1, 2, 2, 2, 3, 3, 3]
        result = self.solution.longestConsecutive(nums)
        assert result == 3
    
    def test_sequence_start_detection(self):
        """Test that sequence starts are correctly identified"""
        # Only 1, 4, and 7 should be sequence starts
        nums = [1, 2, 3, 4, 5, 6, 7, 8, 9]
        result = self.solution.longestConsecutive(nums)
        assert result == 9  # One long sequence
        
        # Multiple sequence starts
        nums = [1, 2, 5, 6, 10, 11, 12]
        result = self.solution.longestConsecutive(nums)
        assert result == 3  # [10, 11, 12]
    
    def test_sequence_extension_logic(self):
        """Test that sequences are extended correctly"""
        nums = [1, 3, 2, 4, 5]
        result = self.solution.longestConsecutive(nums)
        assert result == 5  # [1, 2, 3, 4, 5]
    
    # Stress tests
    def test_stress_many_small_sequences(self):
        """Test with many small sequences"""
        # Create 100 sequences of length 3: [0,1,2], [10,11,12], [20,21,22], ...
        nums = []
        for i in range(100):
            base = i * 10
            nums.extend([base, base + 1, base + 2])
        
        result = self.solution.longestConsecutive(nums)
        assert result == 3
    
    def test_stress_alternating_pattern(self):
        """Test with alternating pattern"""
        # Pattern: 1, 100, 2, 101, 3, 102, ... creates two sequences
        nums = []
        for i in range(50):
            nums.extend([i + 1, i + 100])
        
        result = self.solution.longestConsecutive(nums)
        assert result == 50  # Either [1..50] or [100..149]
    
    def test_stress_random_order_consecutive(self):
        """Test consecutive numbers in random order"""
        import random
        nums = list(range(100))
        random.shuffle(nums)
        
        result = self.solution.longestConsecutive(nums)
        assert result == 100
    
    # Edge cases for algorithm correctness
    def test_sequence_in_middle(self):
        """Test sequence that doesn't start at array beginning"""
        nums = [100, 4, 200, 1, 3, 2]  # LeetCode example
        result = self.solution.longestConsecutive(nums)
        assert result == 4  # [1, 2, 3, 4]
    
    def test_sequence_at_end(self):
        """Test sequence at the end of array"""
        nums = [100, 200, 300, 1, 2, 3, 4]
        result = self.solution.longestConsecutive(nums)
        assert result == 4  # [1, 2, 3, 4]
    
    def test_multiple_sequences_different_lengths(self):
        """Test multiple sequences of different lengths"""
        nums = [1, 2, 10, 11, 12, 13, 20, 21]  # Lengths: 2, 4, 2
        result = self.solution.longestConsecutive(nums)
        assert result == 4  # [10, 11, 12, 13]
    
    # Correctness validation tests
    def test_no_false_positives(self):
        """Test that non-consecutive numbers don't form sequences"""
        nums = [1, 3, 5, 7, 9, 11]  # All odd numbers with gaps
        result = self.solution.longestConsecutive(nums)
        assert result == 1
    
    def test_no_false_negatives(self):
        """Test that actual consecutive sequences are found"""
        nums = [5, 1, 3, 9, 4, 7, 2, 6, 8]  # [1..9] in random order
        result = self.solution.longestConsecutive(nums)
        assert result == 9
    
    def test_complex_mixed_scenario(self):
        """Test complex scenario with multiple patterns"""
        nums = [
            # Sequence 1: length 3
            10, 11, 12,
            # Sequence 2: length 5  
            1, 2, 3, 4, 5,
            # Isolated numbers
            100, 200,
            # Sequence 3: length 2
            50, 51,
            # Duplicates
            1, 2, 10, 11
        ]
        result = self.solution.longestConsecutive(nums)
        assert result == 5  # [1, 2, 3, 4, 5]
    
    # Time complexity validation
    def test_linear_time_complexity(self):
        """Test that algorithm runs in O(n) time"""
        # This is more of a conceptual test - the algorithm should handle
        # large inputs efficiently due to O(n) complexity
        nums = list(range(10000))
        result = self.solution.longestConsecutive(nums)
        assert result == 10000
    
    def test_space_complexity_validation(self):
        """Test space complexity with set conversion"""
        # Algorithm uses O(n) space for the set
        nums = [1] * 1000 + [2] * 1000  # Many duplicates
        result = self.solution.longestConsecutive(nums)
        assert result == 2  # [1, 2]
    
    # Additional edge cases
    def test_single_gap_in_sequence(self):
        """Test sequence with single gap"""
        nums = [1, 2, 3, 5, 6, 7]  # Missing 4
        result = self.solution.longestConsecutive(nums)
        assert result == 3  # Either [1,2,3] or [5,6,7]
    
    def test_arithmetic_progression_non_consecutive(self):
        """Test arithmetic progression that's not consecutive"""
        nums = [2, 4, 6, 8, 10]  # Arithmetic progression with difference 2
        result = self.solution.longestConsecutive(nums)
        assert result == 1  # No consecutive sequence
    
    def test_reverse_consecutive_order(self):
        """Test reverse consecutive order"""
        nums = [5, 4, 3, 2, 1]
        result = self.solution.longestConsecutive(nums)
        assert result == 5  # [1, 2, 3, 4, 5]