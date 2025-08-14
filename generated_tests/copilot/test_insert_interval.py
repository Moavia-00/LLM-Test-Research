import pytest
from leetcode_problems.insert_interval import Solution, Interval


class TestInsertInterval:
    """Comprehensive test suite for the Insert Interval problem (LeetCode 57)."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def create_interval(self, start, end):
        """Helper method to create an Interval object."""
        return Interval(start, end)
    
    def create_intervals_list(self, intervals_data):
        """Helper method to create a list of Interval objects from tuples."""
        return [self.create_interval(start, end) for start, end in intervals_data]
    
    def intervals_to_tuples(self, intervals):
        """Helper method to convert Interval objects to tuples for easy comparison."""
        return [(interval.start, interval.end) for interval in intervals]
    
    # Test basic functionality - no overlaps
    def test_insert_no_overlap_at_beginning(self):
        """Test inserting interval at the beginning with no overlap."""
        intervals = self.create_intervals_list([(3, 5), (6, 7), (8, 10)])
        new_interval = self.create_interval(1, 2)
        result = self.solution.insert(intervals, new_interval)
        expected = [(1, 2), (3, 5), (6, 7), (8, 10)]
        assert self.intervals_to_tuples(result) == expected
    
    def test_insert_no_overlap_in_middle(self):
        """Test inserting interval in the middle with no overlap."""
        intervals = self.create_intervals_list([(1, 3), (6, 9)])
        new_interval = self.create_interval(4, 5)
        result = self.solution.insert(intervals, new_interval)
        expected = [(1, 3), (4, 5), (6, 9)]
        assert self.intervals_to_tuples(result) == expected
    
    def test_insert_no_overlap_at_end(self):
        """Test inserting interval at the end with no overlap."""
        intervals = self.create_intervals_list([(1, 3), (6, 9)])
        new_interval = self.create_interval(10, 12)
        result = self.solution.insert(intervals, new_interval)
        expected = [(1, 3), (6, 9), (10, 12)]
        assert self.intervals_to_tuples(result) == expected
    
    # Test overlapping intervals - single overlap
    def test_insert_overlap_with_one_interval_start(self):
        """Test inserting interval that overlaps with one interval at the start."""
        intervals = self.create_intervals_list([(1, 3), (6, 9)])
        new_interval = self.create_interval(2, 5)
        result = self.solution.insert(intervals, new_interval)
        expected = [(1, 5), (6, 9)]
        assert self.intervals_to_tuples(result) == expected
    
    def test_insert_overlap_with_one_interval_end(self):
        """Test inserting interval that overlaps with one interval at the end."""
        intervals = self.create_intervals_list([(1, 3), (6, 9)])
        new_interval = self.create_interval(8, 10)
        result = self.solution.insert(intervals, new_interval)
        expected = [(1, 3), (6, 10)]
        assert self.intervals_to_tuples(result) == expected
    
    def test_insert_overlap_completely_contained(self):
        """Test inserting interval that is completely contained within existing interval."""
        intervals = self.create_intervals_list([(1, 5), (8, 12)])
        new_interval = self.create_interval(2, 4)
        result = self.solution.insert(intervals, new_interval)
        expected = [(1, 5), (8, 12)]
        assert self.intervals_to_tuples(result) == expected
    
    def test_insert_overlap_completely_contains_existing(self):
        """Test inserting interval that completely contains an existing interval."""
        intervals = self.create_intervals_list([(3, 5), (8, 10)])
        new_interval = self.create_interval(1, 6)
        result = self.solution.insert(intervals, new_interval)
        expected = [(1, 6), (8, 10)]
        assert self.intervals_to_tuples(result) == expected
    
    # Test overlapping intervals - multiple overlaps
    def test_insert_overlap_with_multiple_intervals(self):
        """Test inserting interval that overlaps with multiple existing intervals."""
        intervals = self.create_intervals_list([(1, 3), (6, 9), (10, 12), (15, 18)])
        new_interval = self.create_interval(5, 13)
        result = self.solution.insert(intervals, new_interval)
        expected = [(1, 3), (5, 13), (15, 18)]
        assert self.intervals_to_tuples(result) == expected
    
    def test_insert_overlap_spans_all_intervals(self):
        """Test inserting interval that spans all existing intervals."""
        intervals = self.create_intervals_list([(1, 3), (6, 9), (10, 12)])
        new_interval = self.create_interval(0, 15)
        result = self.solution.insert(intervals, new_interval)
        expected = [(0, 15)]
        assert self.intervals_to_tuples(result) == expected
    
    def test_insert_overlap_with_consecutive_intervals(self):
        """Test inserting interval that merges consecutive intervals."""
        intervals = self.create_intervals_list([(1, 2), (3, 5), (6, 7), (8, 10), (12, 16)])
        new_interval = self.create_interval(4, 8)
        result = self.solution.insert(intervals, new_interval)
        expected = [(1, 2), (3, 10), (12, 16)]
        assert self.intervals_to_tuples(result) == expected
    
    # Test boundary conditions - exact touches
    def test_insert_touching_at_start(self):
        """Test inserting interval that exactly touches at the start."""
        intervals = self.create_intervals_list([(3, 5), (8, 10)])
        new_interval = self.create_interval(1, 3)
        result = self.solution.insert(intervals, new_interval)
        expected = [(1, 5), (8, 10)]
        assert self.intervals_to_tuples(result) == expected
    
    def test_insert_touching_at_end(self):
        """Test inserting interval that exactly touches at the end."""
        intervals = self.create_intervals_list([(1, 3), (8, 10)])
        new_interval = self.create_interval(3, 5)
        result = self.solution.insert(intervals, new_interval)
        expected = [(1, 5), (8, 10)]
        assert self.intervals_to_tuples(result) == expected
    
    def test_insert_touching_both_sides(self):
        """Test inserting interval that touches intervals on both sides."""
        intervals = self.create_intervals_list([(1, 2), (5, 6)])
        new_interval = self.create_interval(2, 5)
        result = self.solution.insert(intervals, new_interval)
        expected = [(1, 6)]
        assert self.intervals_to_tuples(result) == expected
    
    # Test edge cases - empty and single intervals
    def test_insert_into_empty_list(self):
        """Test inserting interval into empty intervals list."""
        intervals = []
        new_interval = self.create_interval(5, 7)
        result = self.solution.insert(intervals, new_interval)
        expected = [(5, 7)]
        assert self.intervals_to_tuples(result) == expected
    
    def test_insert_into_single_interval_no_overlap(self):
        """Test inserting interval into list with single interval, no overlap."""
        intervals = self.create_intervals_list([(3, 5)])
        new_interval = self.create_interval(1, 2)
        result = self.solution.insert(intervals, new_interval)
        expected = [(1, 2), (3, 5)]
        assert self.intervals_to_tuples(result) == expected
    
    def test_insert_into_single_interval_with_overlap(self):
        """Test inserting interval into list with single interval, with overlap."""
        intervals = self.create_intervals_list([(3, 5)])
        new_interval = self.create_interval(2, 6)
        result = self.solution.insert(intervals, new_interval)
        expected = [(2, 6)]
        assert self.intervals_to_tuples(result) == expected
    
    # Test boundary values - zero and negative
    def test_insert_with_zero_values(self):
        """Test inserting intervals with zero values."""
        intervals = self.create_intervals_list([(0, 2), (5, 7)])
        new_interval = self.create_interval(0, 1)
        result = self.solution.insert(intervals, new_interval)
        expected = [(0, 2), (5, 7)]
        assert self.intervals_to_tuples(result) == expected
    
    def test_insert_with_negative_values(self):
        """Test inserting intervals with negative values."""
        intervals = self.create_intervals_list([(-5, -2), (1, 3)])
        new_interval = self.create_interval(-3, 0)
        result = self.solution.insert(intervals, new_interval)
        expected = [(-5, 0), (1, 3)]
        assert self.intervals_to_tuples(result) == expected
    
    # Test identical intervals
    def test_insert_identical_interval(self):
        """Test inserting interval identical to existing interval."""
        intervals = self.create_intervals_list([(1, 3), (6, 9)])
        new_interval = self.create_interval(1, 3)
        result = self.solution.insert(intervals, new_interval)
        expected = [(1, 3), (6, 9)]
        assert self.intervals_to_tuples(result) == expected
    
    def test_insert_identical_intervals_multiple(self):
        """Test inserting interval when multiple identical intervals exist."""
        intervals = self.create_intervals_list([(1, 3), (5, 7), (5, 7)])
        new_interval = self.create_interval(5, 7)
        result = self.solution.insert(intervals, new_interval)
        expected = [(1, 3), (5, 7)]
        assert self.intervals_to_tuples(result) == expected
    
    # Test single point intervals
    def test_insert_single_point_interval(self):
        """Test inserting single point interval (start == end)."""
        intervals = self.create_intervals_list([(1, 3), (6, 9)])
        new_interval = self.create_interval(4, 4)
        result = self.solution.insert(intervals, new_interval)
        expected = [(1, 3), (4, 4), (6, 9)]
        assert self.intervals_to_tuples(result) == expected
    
    def test_insert_into_single_point_intervals(self):
        """Test inserting interval into list of single point intervals."""
        intervals = self.create_intervals_list([(1, 1), (3, 3), (5, 5)])
        new_interval = self.create_interval(2, 4)
        result = self.solution.insert(intervals, new_interval)
        # The algorithm merges with (3,3) since 2 <= 3, but doesn't reach (5,5) since 4 < 5
        expected = [(1, 1), (2, 4), (5, 5)]
        assert self.intervals_to_tuples(result) == expected
    
    # Test large intervals
    def test_insert_large_intervals(self):
        """Test inserting with large interval values."""
        intervals = self.create_intervals_list([(1000000, 2000000), (5000000, 6000000)])
        new_interval = self.create_interval(1500000, 5500000)
        result = self.solution.insert(intervals, new_interval)
        expected = [(1000000, 6000000)]
        assert self.intervals_to_tuples(result) == expected
    
    # Performance test
    def test_insert_performance_large_list(self):
        """Test performance with large number of intervals."""
        # Create 1000 non-overlapping intervals
        intervals_data = [(i * 10, i * 10 + 5) for i in range(1000)]
        intervals = self.create_intervals_list(intervals_data)
        new_interval = self.create_interval(5000, 5002)  # Insert in middle
        
        result = self.solution.insert(intervals, new_interval)
        
        # Verify result length and that it's still sorted
        assert len(result) == 1000  # Should merge with one existing interval
        result_tuples = self.intervals_to_tuples(result)
        assert result_tuples == sorted(result_tuples)
    
    # Edge case: Invalid intervals (for error handling validation)
    def test_interval_creation_with_defaults(self):
        """Test Interval class creation with default values."""
        interval = Interval()
        assert interval.start == 0
        assert interval.end == 0
    
    def test_interval_creation_with_custom_values(self):
        """Test Interval class creation with custom values."""
        interval = Interval(5, 10)
        assert interval.start == 5
        assert interval.end == 10
    
    # Complex scenarios
    def test_insert_complex_scenario_1(self):
        """Test complex scenario with multiple types of overlaps."""
        intervals = self.create_intervals_list([(1, 2), (3, 5), (6, 7), (8, 10), (12, 16)])
        new_interval = self.create_interval(4, 8)
        result = self.solution.insert(intervals, new_interval)
        expected = [(1, 2), (3, 10), (12, 16)]
        assert self.intervals_to_tuples(result) == expected
    
    def test_insert_complex_scenario_2(self):
        """Test complex scenario with overlapping at boundaries."""
        intervals = self.create_intervals_list([(1, 4), (5, 8), (9, 12)])
        new_interval = self.create_interval(4, 9)
        result = self.solution.insert(intervals, new_interval)
        expected = [(1, 12)]
        assert self.intervals_to_tuples(result) == expected
    
    def test_insert_complex_scenario_3(self):
        """Test scenario where new interval doesn't merge with any existing."""
        intervals = self.create_intervals_list([(1, 2), (4, 5), (7, 8), (10, 11)])
        new_interval = self.create_interval(12, 13)
        result = self.solution.insert(intervals, new_interval)
        expected = [(1, 2), (4, 5), (7, 8), (10, 11), (12, 13)]
        assert self.intervals_to_tuples(result) == expected
    
    # Regression tests for specific edge cases found in the implementation
    def test_regression_merge_condition_boundary(self):
        """Test the specific merge condition in the algorithm."""
        # This tests the condition: newInterval.start <= interval.end or newInterval.end >= interval.start
        intervals = self.create_intervals_list([(2, 3)])
        new_interval = self.create_interval(1, 2)  # Should merge because 1 <= 3
        result = self.solution.insert(intervals, new_interval)
        expected = [(1, 3)]
        assert self.intervals_to_tuples(result) == expected
    
    def test_regression_no_early_termination(self):
        """Test that algorithm processes all intervals when overlaps occur."""
        intervals = self.create_intervals_list([(1, 3), (4, 6), (8, 10)])
        new_interval = self.create_interval(2, 9)
        result = self.solution.insert(intervals, new_interval)
        expected = [(1, 10)]
        assert self.intervals_to_tuples(result) == expected
    
    # Property-based testing helpers
    def test_result_is_sorted(self):
        """Test that result is always sorted when input is sorted (as per problem constraints)."""
        intervals = self.create_intervals_list([(1, 3), (6, 7), (8, 10)])  # Properly sorted input
        new_interval = self.create_interval(4, 5)
        result = self.solution.insert(intervals, new_interval)
        result_tuples = self.intervals_to_tuples(result)
        assert result_tuples == sorted(result_tuples)
    
    def test_no_overlapping_intervals_in_result(self):
        """Test that result contains no overlapping intervals."""
        intervals = self.create_intervals_list([(1, 3), (6, 9)])
        new_interval = self.create_interval(2, 5)
        result = self.solution.insert(intervals, new_interval)
        
        # Check no overlaps in result
        for i in range(len(result) - 1):
            assert result[i].end < result[i + 1].start, f"Overlap found between {result[i].end} and {result[i + 1].start}"
    
    # Additional edge case tests discovered during testing
    def test_insert_touching_single_point_exact(self):
        """Test inserting interval that exactly touches a single point interval."""
        intervals = self.create_intervals_list([(2, 2), (5, 7)])
        new_interval = self.create_interval(1, 2)
        result = self.solution.insert(intervals, new_interval)
        expected = [(1, 2), (5, 7)]
        assert self.intervals_to_tuples(result) == expected
    
    def test_insert_overlapping_single_point_boundary(self):
        """Test edge case where newInterval overlaps with single point at boundary."""
        intervals = self.create_intervals_list([(3, 3), (6, 8)])
        new_interval = self.create_interval(2, 3)
        result = self.solution.insert(intervals, new_interval)
        expected = [(2, 3), (6, 8)]
        assert self.intervals_to_tuples(result) == expected
    
    def test_algorithm_assumes_sorted_input(self):
        """Test demonstrating the algorithm assumes sorted input per problem constraints."""
        # This documents expected behavior - algorithm processes intervals in order
        intervals = self.create_intervals_list([(1, 3), (6, 8)])  # Correctly sorted
        new_interval = self.create_interval(4, 5)
        result = self.solution.insert(intervals, new_interval)
        expected = [(1, 3), (4, 5), (6, 8)]
        assert self.intervals_to_tuples(result) == expected
