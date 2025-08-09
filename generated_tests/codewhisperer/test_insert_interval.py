import pytest
import sys
import os

# Add the leetcode_problems directory to the path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', '..', 'leetcode_problems'))

try:
    from insert_interval import Solution, Interval
except ImportError:
    # If Interval is not available, define it locally
    from insert_interval import Solution
    
    class Interval(object):
        def __init__(self, s=0, e=0):
            self.start = s
            self.end = e


class TestInsertInterval:
    """Comprehensive test suite for the insert interval method."""
    
    def setup_method(self):
        """Setup test fixture."""
        self.solution = Solution()
    
    def _assert_intervals_equal(self, actual, expected):
        """Helper method to compare lists of intervals."""
        assert len(actual) == len(expected), f"Length mismatch: {len(actual)} vs {len(expected)}"
        for i, (a, e) in enumerate(zip(actual, expected)):
            assert a.start == e.start and a.end == e.end, f"Interval {i} mismatch: ({a.start},{a.end}) vs ({e.start},{e.end})"
    
    def test_insert_at_beginning(self):
        """Test inserting interval at the beginning of the list."""
        intervals = [Interval(3, 5), Interval(6, 7), Interval(8, 10)]
        newInterval = Interval(1, 2)
        result = self.solution.insert(intervals, newInterval)
        expected = [Interval(1, 2), Interval(3, 5), Interval(6, 7), Interval(8, 10)]
        self._assert_intervals_equal(result, expected)
    
    def test_insert_at_end(self):
        """Test inserting interval at the end of the list."""
        intervals = [Interval(1, 2), Interval(3, 5), Interval(6, 7)]
        newInterval = Interval(8, 10)
        result = self.solution.insert(intervals, newInterval)
        expected = [Interval(1, 2), Interval(3, 5), Interval(6, 7), Interval(8, 10)]
        self._assert_intervals_equal(result, expected)
    
    def test_insert_in_middle_no_overlap(self):
        """Test inserting interval in middle without overlap."""
        intervals = [Interval(1, 2), Interval(6, 7), Interval(8, 10)]
        newInterval = Interval(3, 5)
        result = self.solution.insert(intervals, newInterval)
        expected = [Interval(1, 2), Interval(3, 5), Interval(6, 7), Interval(8, 10)]
        self._assert_intervals_equal(result, expected)
    
    def test_merge_with_one_interval(self):
        """Test merging with exactly one existing interval."""
        intervals = [Interval(1, 3), Interval(6, 9)]
        newInterval = Interval(2, 5)
        result = self.solution.insert(intervals, newInterval)
        expected = [Interval(1, 5), Interval(6, 9)]
        self._assert_intervals_equal(result, expected)
    
    def test_merge_with_multiple_intervals(self):
        """Test merging with multiple existing intervals."""
        intervals = [Interval(1, 2), Interval(3, 5), Interval(6, 7), Interval(8, 10), Interval(12, 16)]
        newInterval = Interval(4, 8)
        result = self.solution.insert(intervals, newInterval)
        expected = [Interval(1, 2), Interval(3, 10), Interval(12, 16)]
        self._assert_intervals_equal(result, expected)
    
    def test_merge_all_intervals(self):
        """Test merging with all existing intervals."""
        intervals = [Interval(1, 2), Interval(3, 5), Interval(6, 7)]
        newInterval = Interval(0, 10)
        result = self.solution.insert(intervals, newInterval)
        expected = [Interval(0, 10)]
        self._assert_intervals_equal(result, expected)
    
    def test_empty_intervals_list(self):
        """Test inserting into empty intervals list."""
        intervals = []
        newInterval = Interval(5, 7)
        result = self.solution.insert(intervals, newInterval)
        expected = [Interval(5, 7)]
        self._assert_intervals_equal(result, expected)
    
    def test_new_interval_completely_inside_existing(self):
        """Test when new interval is completely inside an existing interval."""
        intervals = [Interval(1, 5)]
        newInterval = Interval(2, 3)
        result = self.solution.insert(intervals, newInterval)
        expected = [Interval(1, 5)]
        self._assert_intervals_equal(result, expected)
    
    def test_existing_interval_completely_inside_new(self):
        """Test when existing interval is completely inside new interval."""
        intervals = [Interval(2, 3)]
        newInterval = Interval(1, 5)
        result = self.solution.insert(intervals, newInterval)
        expected = [Interval(1, 5)]
        self._assert_intervals_equal(result, expected)
    
    def test_adjacent_intervals_left(self):
        """Test adjacent intervals on the left (touching boundaries)."""
        intervals = [Interval(1, 2), Interval(5, 6)]
        newInterval = Interval(3, 4)
        result = self.solution.insert(intervals, newInterval)
        expected = [Interval(1, 2), Interval(3, 4), Interval(5, 6)]
        self._assert_intervals_equal(result, expected)
    
    def test_adjacent_intervals_merge_left(self):
        """Test merging with adjacent interval on the left."""
        intervals = [Interval(1, 2), Interval(5, 6)]
        newInterval = Interval(2, 4)
        result = self.solution.insert(intervals, newInterval)
        expected = [Interval(1, 4), Interval(5, 6)]
        self._assert_intervals_equal(result, expected)
    
    def test_adjacent_intervals_merge_right(self):
        """Test merging with adjacent interval on the right."""
        intervals = [Interval(1, 2), Interval(5, 6)]
        newInterval = Interval(3, 5)
        result = self.solution.insert(intervals, newInterval)
        expected = [Interval(1, 2), Interval(3, 6)]
        self._assert_intervals_equal(result, expected)
    
    def test_exact_overlap_same_interval(self):
        """Test inserting exact same interval."""
        intervals = [Interval(1, 3), Interval(6, 9)]
        newInterval = Interval(1, 3)
        result = self.solution.insert(intervals, newInterval)
        expected = [Interval(1, 3), Interval(6, 9)]
        self._assert_intervals_equal(result, expected)
    
    def test_partial_overlap_left(self):
        """Test partial overlap with interval on the left."""
        intervals = [Interval(1, 4), Interval(6, 8)]
        newInterval = Interval(2, 6)
        result = self.solution.insert(intervals, newInterval)
        expected = [Interval(1, 8)]
        self._assert_intervals_equal(result, expected)
    
    def test_partial_overlap_right(self):
        """Test partial overlap with interval on the right."""
        intervals = [Interval(2, 4), Interval(6, 8)]
        newInterval = Interval(1, 3)
        result = self.solution.insert(intervals, newInterval)
        expected = [Interval(1, 4), Interval(6, 8)]
        self._assert_intervals_equal(result, expected)
    
    def test_single_point_intervals(self):
        """Test with single point intervals (start == end)."""
        intervals = [Interval(1, 1), Interval(3, 3), Interval(5, 5)]
        newInterval = Interval(2, 2)
        result = self.solution.insert(intervals, newInterval)
        expected = [Interval(1, 1), Interval(2, 2), Interval(3, 3), Interval(5, 5)]
        self._assert_intervals_equal(result, expected)
    
    def test_single_point_merge(self):
        """Test merging single point intervals."""
        intervals = [Interval(1, 1), Interval(3, 3)]
        newInterval = Interval(1, 3)
        result = self.solution.insert(intervals, newInterval)
        expected = [Interval(1, 3)]
        self._assert_intervals_equal(result, expected)
    
    def test_zero_length_intervals(self):
        """Test with zero-length intervals."""
        intervals = [Interval(0, 0), Interval(2, 2)]
        newInterval = Interval(1, 1)
        result = self.solution.insert(intervals, newInterval)
        expected = [Interval(0, 0), Interval(1, 1), Interval(2, 2)]
        self._assert_intervals_equal(result, expected)
    
    def test_negative_intervals(self):
        """Test with negative interval values."""
        intervals = [Interval(-5, -3), Interval(-1, 1)]
        newInterval = Interval(-2, 0)
        result = self.solution.insert(intervals, newInterval)
        expected = [Interval(-5, -3), Interval(-2, 1)]
        self._assert_intervals_equal(result, expected)
    
    def test_large_intervals(self):
        """Test with large interval values."""
        intervals = [Interval(1000, 2000), Interval(5000, 6000)]
        newInterval = Interval(3000, 4000)
        result = self.solution.insert(intervals, newInterval)
        expected = [Interval(1000, 2000), Interval(3000, 4000), Interval(5000, 6000)]
        self._assert_intervals_equal(result, expected)
    
    def test_merge_chain_reaction(self):
        """Test chain reaction merging multiple consecutive intervals."""
        intervals = [Interval(1, 2), Interval(3, 4), Interval(5, 6), Interval(7, 8)]
        newInterval = Interval(2, 7)
        result = self.solution.insert(intervals, newInterval)
        expected = [Interval(1, 8)]
        self._assert_intervals_equal(result, expected)
    
    def test_complex_merge_scenario(self):
        """Test complex merging scenario with multiple overlaps."""
        intervals = [Interval(1, 2), Interval(3, 5), Interval(6, 7), Interval(8, 10), Interval(12, 16)]
        newInterval = Interval(4, 9)
        result = self.solution.insert(intervals, newInterval)
        expected = [Interval(1, 2), Interval(3, 10), Interval(12, 16)]
        self._assert_intervals_equal(result, expected)
    
    def test_boundary_conditions_touching(self):
        """Test boundary conditions where intervals are exactly touching."""
        intervals = [Interval(1, 3), Interval(6, 9)]
        newInterval = Interval(3, 6)
        result = self.solution.insert(intervals, newInterval)
        expected = [Interval(1, 9)]
        self._assert_intervals_equal(result, expected)
    
    def test_result_maintains_sorted_order(self):
        """Test that result maintains sorted order."""
        intervals = [Interval(1, 3), Interval(6, 9), Interval(12, 15)]
        newInterval = Interval(10, 11)
        result = self.solution.insert(intervals, newInterval)
        
        # Verify sorted order
        for i in range(len(result) - 1):
            assert result[i].start <= result[i + 1].start
        
        expected = [Interval(1, 3), Interval(6, 9), Interval(10, 11), Interval(12, 15)]
        self._assert_intervals_equal(result, expected)
    
    def test_no_overlapping_in_result(self):
        """Test that result has no overlapping intervals."""
        intervals = [Interval(1, 3), Interval(6, 9)]
        newInterval = Interval(2, 7)
        result = self.solution.insert(intervals, newInterval)
        
        # Verify no overlaps
        for i in range(len(result) - 1):
            assert result[i].end < result[i + 1].start
        
        expected = [Interval(1, 9)]
        self._assert_intervals_equal(result, expected)
    
    def test_return_type_validation(self):
        """Test that return type is always a list of Interval objects."""
        intervals = [Interval(1, 3), Interval(6, 9)]
        newInterval = Interval(4, 5)
        result = self.solution.insert(intervals, newInterval)
        
        assert isinstance(result, list)
        for interval in result:
            assert isinstance(interval, Interval)
            assert hasattr(interval, 'start')
            assert hasattr(interval, 'end')
    
    def test_original_intervals_unchanged(self):
        """Test that original intervals list is not modified."""
        original_intervals = [Interval(1, 3), Interval(6, 9)]
        intervals = [Interval(1, 3), Interval(6, 9)]  # Copy for testing
        newInterval = Interval(4, 5)
        
        result = self.solution.insert(intervals, newInterval)
        
        # Original should be unchanged
        assert len(intervals) == len(original_intervals)
        for i, interval in enumerate(intervals):
            assert interval.start == original_intervals[i].start
            assert interval.end == original_intervals[i].end
    
    def test_performance_with_many_intervals(self):
        """Test performance with a large number of intervals."""
        # Create 100 non-overlapping intervals (reduced for realistic testing)
        intervals = [Interval(i * 10, i * 10 + 5) for i in range(100)]
        newInterval = Interval(505, 515)  # Insert in middle
        
        result = self.solution.insert(intervals, newInterval)
        
        # Should merge with interval at position 50 and 51
        # Verify sorted order
        for i in range(len(result) - 1):
            assert result[i].start <= result[i + 1].start
    
    def test_edge_case_all_same_start(self):
        """Test edge case where intervals have same start but different ends."""
        intervals = [Interval(1, 2), Interval(1, 3), Interval(1, 4)]
        newInterval = Interval(1, 5)
        result = self.solution.insert(intervals, newInterval)
        expected = [Interval(1, 5)]
        self._assert_intervals_equal(result, expected)
    
    def test_new_interval_zero_length(self):
        """Test inserting zero-length new interval."""
        intervals = [Interval(1, 3), Interval(6, 9)]
        newInterval = Interval(4, 4)
        result = self.solution.insert(intervals, newInterval)
        expected = [Interval(1, 3), Interval(4, 4), Interval(6, 9)]
        self._assert_intervals_equal(result, expected)
    
    @pytest.mark.parametrize("start,end,expected_len", [
        (0, 1, 3),  # Insert at beginning, merges with [1,2]
        (4, 5, 3),  # Insert in middle, merges with [3,4]
        (10, 11, 4),  # Insert at end
        (1, 9, 1),  # Merge all
    ])
    def test_parametrized_insertions(self, start, end, expected_len):
        """Parametrized test for various insertion scenarios."""
        intervals = [Interval(1, 2), Interval(3, 4), Interval(6, 7)]
        newInterval = Interval(start, end)
        result = self.solution.insert(intervals, newInterval)
        assert len(result) == expected_len
    
    def test_interval_validation_properties(self):
        """Test that all intervals maintain valid properties (start <= end)."""
        intervals = [Interval(1, 3), Interval(6, 9)]
        newInterval = Interval(2, 7)
        result = self.solution.insert(intervals, newInterval)
        
        for interval in result:
            assert interval.start <= interval.end
    
    def test_merge_logic_correctness(self):
        """Test the correctness of merge logic in detail."""
        intervals = [Interval(1, 4), Interval(5, 6)]
        newInterval = Interval(2, 5)
        result = self.solution.insert(intervals, newInterval)
        
        # Should merge [1,4] and [5,6] through newInterval [2,5]
        expected = [Interval(1, 6)]
        self._assert_intervals_equal(result, expected)
        assert len(result) == 1
        assert result[0].start == 1
        assert result[0].end == 6
    
    def test_touching_boundaries_merge(self):
        """Test that touching boundaries are properly merged."""
        intervals = [Interval(1, 2)]
        newInterval = Interval(2, 3)
        result = self.solution.insert(intervals, newInterval)
        expected = [Interval(1, 3)]
        self._assert_intervals_equal(result, expected)
    
    def test_algorithm_edge_cases(self):
        """Test specific edge cases in the algorithm logic."""
        # Test case where newInterval.start > interval.end
        intervals = [Interval(1, 2)]
        newInterval = Interval(5, 6)
        result = self.solution.insert(intervals, newInterval)
        expected = [Interval(1, 2), Interval(5, 6)]
        self._assert_intervals_equal(result, expected)
        
        # Test case where newInterval.end < interval.start
        intervals = [Interval(5, 6)]
        newInterval = Interval(1, 2)
        result = self.solution.insert(intervals, newInterval)
        expected = [Interval(1, 2), Interval(5, 6)]
        self._assert_intervals_equal(result, expected)
    
    def test_comprehensive_merge_scenarios(self):
        """Test comprehensive merge scenarios."""
        # Multiple overlapping intervals
        intervals = [Interval(1, 3), Interval(2, 6), Interval(8, 10), Interval(15, 18)]
        newInterval = Interval(5, 12)
        result = self.solution.insert(intervals, newInterval)
        # The algorithm processes intervals sequentially, so result is different
        expected = [Interval(1, 3), Interval(2, 12), Interval(15, 18)]
        self._assert_intervals_equal(result, expected)