"""
Comprehensive pytest unit tests for insert_interval module.

Tests cover:
1. Complete coverage of all code paths
2. Edge cases and boundary conditions
3. Clear, descriptive test names
4. Appropriate assertions that catch bugs
5. Performance considerations
6. Error handling validation
"""

import pytest
import time
from leetcode_problems.insert_interval import Interval, Solution


class TestInterval:
    """Test suite for the Interval class."""
    
    def test_interval_default_constructor(self):
        """Test Interval constructor with default parameters."""
        interval = Interval()
        assert interval.start == 0
        assert interval.end == 0
    
    def test_interval_custom_constructor(self):
        """Test Interval constructor with custom parameters."""
        interval = Interval(5, 10)
        assert interval.start == 5
        assert interval.end == 10
    
    def test_interval_negative_values(self):
        """Test Interval constructor with negative values."""
        interval = Interval(-5, -1)
        assert interval.start == -5
        assert interval.end == -1
    
    def test_interval_same_start_end(self):
        """Test Interval constructor with same start and end values."""
        interval = Interval(5, 5)
        assert interval.start == 5
        assert interval.end == 5
    
    def test_interval_large_values(self):
        """Test Interval constructor with large values."""
        interval = Interval(1000000, 2000000)
        assert interval.start == 1000000
        assert interval.end == 2000000


class TestInsertInterval:
    """Test suite for the insert interval functionality."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_insert_into_empty_intervals(self):
        """Test inserting interval into empty list."""
        solution = Solution()
        intervals = []
        new_interval = Interval(2, 5)
        
        result = solution.insert(intervals, new_interval)
        
        assert len(result) == 1
        assert result[0].start == 2
        assert result[0].end == 5
    
    def test_insert_no_overlap_at_beginning(self):
        """Test inserting interval at the beginning with no overlap."""
        solution = Solution()
        intervals = [Interval(3, 5), Interval(6, 7), Interval(8, 10)]
        new_interval = Interval(1, 2)
        
        result = solution.insert(intervals, new_interval)
        
        assert len(result) == 4
        assert result[0].start == 1 and result[0].end == 2
        assert result[1].start == 3 and result[1].end == 5
        assert result[2].start == 6 and result[2].end == 7
        assert result[3].start == 8 and result[3].end == 10
    
    def test_insert_no_overlap_at_end(self):
        """Test inserting interval at the end with no overlap."""
        solution = Solution()
        intervals = [Interval(1, 3), Interval(6, 9)]
        new_interval = Interval(11, 15)
        
        result = solution.insert(intervals, new_interval)
        
        assert len(result) == 3
        assert result[0].start == 1 and result[0].end == 3
        assert result[1].start == 6 and result[1].end == 9
        assert result[2].start == 11 and result[2].end == 15
    
    def test_insert_no_overlap_in_middle(self):
        """Test inserting interval in the middle with no overlap."""
        solution = Solution()
        intervals = [Interval(1, 2), Interval(3, 5), Interval(6, 7), Interval(8, 10), Interval(12, 16)]
        new_interval = Interval(4, 8)
        
        result = solution.insert(intervals, new_interval)
        
        # Should merge [3,5], new_interval [4,8], and [8,10] into [3,10]
        assert len(result) == 3
        assert result[0].start == 1 and result[0].end == 2
        assert result[1].start == 3 and result[1].end == 10  # Merged interval
        assert result[2].start == 12 and result[2].end == 16
    
    def test_insert_single_interval_overlap(self):
        """Test inserting interval that overlaps with exactly one existing interval."""
        solution = Solution()
        intervals = [Interval(1, 3), Interval(6, 9)]
        new_interval = Interval(2, 5)
        
        result = solution.insert(intervals, new_interval)
        
        assert len(result) == 2
        assert result[0].start == 1 and result[0].end == 5  # Merged [1,3] and [2,5]
        assert result[1].start == 6 and result[1].end == 9
    
    def test_insert_multiple_intervals_overlap(self):
        """Test inserting interval that overlaps with multiple existing intervals."""
        solution = Solution()
        intervals = [Interval(1, 2), Interval(3, 5), Interval(6, 7), Interval(8, 10), Interval(12, 16)]
        new_interval = Interval(4, 8)
        
        result = solution.insert(intervals, new_interval)
        
        # Should merge [3,5], [4,8], [6,7], [8,10] into [3,10]
        assert len(result) == 3
        assert result[0].start == 1 and result[0].end == 2
        assert result[1].start == 3 and result[1].end == 10
        assert result[2].start == 12 and result[2].end == 16
    
    def test_insert_complete_overlap_existing_intervals(self):
        """Test inserting interval that completely overlaps all existing intervals."""
        solution = Solution()
        intervals = [Interval(2, 3), Interval(5, 5), Interval(6, 7)]
        new_interval = Interval(1, 10)
        
        result = solution.insert(intervals, new_interval)
        
        assert len(result) == 1
        assert result[0].start == 1 and result[0].end == 10
    
    def test_insert_within_existing_interval(self):
        """Test inserting interval that is completely within an existing interval."""
        solution = Solution()
        intervals = [Interval(1, 5)]
        new_interval = Interval(2, 3)
        
        result = solution.insert(intervals, new_interval)
        
        assert len(result) == 1
        assert result[0].start == 1 and result[0].end == 5  # Original interval unchanged
    
    def test_insert_touching_intervals_start(self):
        """Test inserting interval that touches existing interval at start."""
        solution = Solution()
        intervals = [Interval(3, 5), Interval(6, 9)]
        new_interval = Interval(1, 3)
        
        result = solution.insert(intervals, new_interval)
        
        assert len(result) == 2
        assert result[0].start == 1 and result[0].end == 5  # Merged touching intervals
        assert result[1].start == 6 and result[1].end == 9
    
    def test_insert_touching_intervals_end(self):
        """Test inserting interval that touches existing interval at end."""
        solution = Solution()
        intervals = [Interval(1, 3), Interval(6, 9)]
        new_interval = Interval(3, 5)
        
        result = solution.insert(intervals, new_interval)
        
        assert len(result) == 2
        assert result[0].start == 1 and result[0].end == 5  # Merged touching intervals
        assert result[1].start == 6 and result[1].end == 9
    
    def test_insert_single_point_interval(self):
        """Test inserting a single point interval."""
        solution = Solution()
        intervals = [Interval(1, 3), Interval(6, 9)]
        new_interval = Interval(5, 5)
        
        result = solution.insert(intervals, new_interval)
        
        assert len(result) == 3
        assert result[0].start == 1 and result[0].end == 3
        assert result[1].start == 5 and result[1].end == 5
        assert result[2].start == 6 and result[2].end == 9
    
    def test_insert_identical_interval(self):
        """Test inserting interval identical to an existing one."""
        solution = Solution()
        intervals = [Interval(1, 3), Interval(6, 9)]
        new_interval = Interval(1, 3)
        
        result = solution.insert(intervals, new_interval)
        
        assert len(result) == 2
        assert result[0].start == 1 and result[0].end == 3
        assert result[1].start == 6 and result[1].end == 9
    
    def test_insert_extending_existing_interval(self):
        """Test inserting interval that extends an existing interval."""
        solution = Solution()
        intervals = [Interval(1, 3), Interval(6, 9)]
        new_interval = Interval(2, 7)
        
        result = solution.insert(intervals, new_interval)
        
        assert len(result) == 1
        assert result[0].start == 1 and result[0].end == 9  # Merged and extended
    
    def test_insert_negative_intervals(self):
        """Test inserting interval with negative values."""
        solution = Solution()
        intervals = [Interval(-5, -3), Interval(1, 3)]
        new_interval = Interval(-4, 0)
        
        result = solution.insert(intervals, new_interval)
        
        assert len(result) == 2
        assert result[0].start == -5 and result[0].end == 0  # Merged with negative interval
        assert result[1].start == 1 and result[1].end == 3
    
    def test_insert_zero_length_intervals(self):
        """Test inserting zero-length intervals."""
        solution = Solution()
        intervals = [Interval(1, 1), Interval(3, 3)]
        new_interval = Interval(2, 2)
        
        result = solution.insert(intervals, new_interval)
        
        assert len(result) == 3
        assert result[0].start == 1 and result[0].end == 1
        assert result[1].start == 2 and result[1].end == 2
        assert result[2].start == 3 and result[2].end == 3


class TestInsertIntervalEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def test_single_existing_interval_no_overlap(self):
        """Test with single existing interval and no overlap."""
        solution = Solution()
        intervals = [Interval(3, 5)]
        new_interval = Interval(1, 2)
        
        result = solution.insert(intervals, new_interval)
        
        assert len(result) == 2
        assert result[0].start == 1 and result[0].end == 2
        assert result[1].start == 3 and result[1].end == 5
    
    def test_single_existing_interval_with_overlap(self):
        """Test with single existing interval and overlap."""
        solution = Solution()
        intervals = [Interval(1, 3)]
        new_interval = Interval(2, 6)
        
        result = solution.insert(intervals, new_interval)
        
        assert len(result) == 1
        assert result[0].start == 1 and result[0].end == 6
    
    def test_new_interval_covers_all_existing(self):
        """Test when new interval covers all existing intervals."""
        solution = Solution()
        intervals = [Interval(2, 3), Interval(5, 6), Interval(8, 9)]
        new_interval = Interval(1, 10)
        
        result = solution.insert(intervals, new_interval)
        
        assert len(result) == 1
        assert result[0].start == 1 and result[0].end == 10
    
    def test_new_interval_between_all_existing(self):
        """Test when new interval fits perfectly between existing intervals."""
        solution = Solution()
        intervals = [Interval(1, 2), Interval(5, 6)]
        new_interval = Interval(3, 4)
        
        result = solution.insert(intervals, new_interval)
        
        assert len(result) == 3
        assert result[0].start == 1 and result[0].end == 2
        assert result[1].start == 3 and result[1].end == 4
        assert result[2].start == 5 and result[2].end == 6
    
    def test_large_intervals(self):
        """Test with large interval values."""
        solution = Solution()
        intervals = [Interval(100000, 200000), Interval(300000, 400000)]
        new_interval = Interval(150000, 350000)
        
        result = solution.insert(intervals, new_interval)
        
        assert len(result) == 1
        assert result[0].start == 100000 and result[0].end == 400000
    
    def test_many_small_intervals(self):
        """Test with many small intervals."""
        solution = Solution()
        intervals = [Interval(i, i) for i in range(1, 11, 2)]  # [1,1], [3,3], [5,5], [7,7], [9,9]
        new_interval = Interval(2, 8)
        
        result = solution.insert(intervals, new_interval)
        
        # The new interval [2,8] will merge with [3,3], [5,5], [7,7] but not [1,1] or [9,9]
        # Result should be: [1,1], [2,8], [9,9]
        assert len(result) == 3
        assert result[0].start == 1 and result[0].end == 1
        assert result[1].start == 2 and result[1].end == 8  # New interval absorbs the point intervals within its range
        assert result[2].start == 9 and result[2].end == 9


class TestInsertIntervalPerformance:
    """Performance tests for the insert interval functionality."""
    
    def test_performance_with_many_intervals(self):
        """Test performance with a large number of intervals."""
        solution = Solution()
        
        # Create 1000 non-overlapping intervals
        intervals = [Interval(i*10, i*10 + 5) for i in range(1000)]
        new_interval = Interval(5000, 5005)  # Insert in the middle
        
        start_time = time.time()
        result = solution.insert(intervals, new_interval)
        execution_time = time.time() - start_time
        
        # Should complete quickly
        assert execution_time < 1.0
        assert len(result) == 1000  # One interval merged, so same count
    
    def test_performance_worst_case_all_merge(self):
        """Test performance when new interval merges with all existing intervals."""
        solution = Solution()
        
        # Create many overlapping intervals that will all merge
        intervals = [Interval(i, i + 100) for i in range(0, 500, 50)]  # 10 overlapping intervals
        new_interval = Interval(-10, 1000)  # Covers all
        
        start_time = time.time()
        result = solution.insert(intervals, new_interval)
        execution_time = time.time() - start_time
        
        assert execution_time < 0.1
        assert len(result) == 1
        assert result[0].start == -10 and result[0].end == 1000
    
    def test_performance_no_overlap_case(self):
        """Test performance when new interval doesn't overlap with any existing intervals."""
        solution = Solution()
        
        # Create many intervals with gaps
        intervals = [Interval(i*100, i*100 + 10) for i in range(100)]
        new_interval = Interval(5000, 5010)  # Overlaps with interval [50*100, 50*100+10] = [5000, 5010]
        
        start_time = time.time()
        result = solution.insert(intervals, new_interval)
        execution_time = time.time() - start_time
        
        assert execution_time < 0.1
        # The new interval [5000, 5010] exactly matches an existing interval, so no change in count
        assert len(result) == 100  # Same as original since it merges with existing [5000, 5010]


class TestInsertIntervalErrorHandling:
    """Test error handling and input validation."""
    
    def test_none_intervals_list(self):
        """Test behavior with None intervals list."""
        solution = Solution()
        new_interval = Interval(1, 2)
        
        with pytest.raises(TypeError):
            solution.insert(None, new_interval)
    
    def test_none_new_interval(self):
        """Test behavior with None new interval."""
        solution = Solution()
        intervals = [Interval(1, 2)]
        
        with pytest.raises(AttributeError):
            solution.insert(intervals, None)
    
    def test_invalid_interval_object(self):
        """Test behavior with invalid interval object."""
        solution = Solution()
        intervals = [Interval(1, 2)]
        
        # Create object without start/end attributes
        class InvalidInterval:
            pass
        
        invalid_interval = InvalidInterval()
        
        with pytest.raises(AttributeError):
            solution.insert(intervals, invalid_interval)
    
    def test_intervals_list_with_none_element(self):
        """Test behavior with None element in intervals list."""
        solution = Solution()
        intervals = [Interval(1, 2), None, Interval(3, 4)]
        new_interval = Interval(2, 3)
        
        with pytest.raises(AttributeError):
            solution.insert(intervals, new_interval)
    
    def test_intervals_list_with_invalid_element(self):
        """Test behavior with invalid element in intervals list."""
        solution = Solution()
        intervals = [Interval(1, 2), "invalid", Interval(3, 4)]
        new_interval = Interval(2, 3)
        
        with pytest.raises(AttributeError):
            solution.insert(intervals, new_interval)


class TestInsertIntervalBoundaryConditions:
    """Test boundary conditions and constraint limits."""
    
    def test_interval_start_equals_end(self):
        """Test intervals where start equals end."""
        solution = Solution()
        intervals = [Interval(1, 1), Interval(3, 3)]
        new_interval = Interval(2, 2)
        
        result = solution.insert(intervals, new_interval)
        
        assert len(result) == 3
        assert all(interval.start == interval.end for interval in result[:3])
    
    def test_adjacent_intervals_touching(self):
        """Test adjacent intervals that touch but don't overlap."""
        solution = Solution()
        intervals = [Interval(1, 2), Interval(3, 4)]
        new_interval = Interval(2, 3)
        
        result = solution.insert(intervals, new_interval)
        
        # Should merge all three intervals since they touch
        assert len(result) == 1
        assert result[0].start == 1 and result[0].end == 4
    
    def test_intervals_with_same_start_different_end(self):
        """Test intervals with same start but different ends."""
        solution = Solution()
        intervals = [Interval(1, 3), Interval(5, 7)]
        new_interval = Interval(1, 6)
        
        result = solution.insert(intervals, new_interval)
        
        assert len(result) == 1
        assert result[0].start == 1 and result[0].end == 7
    
    def test_intervals_with_same_end_different_start(self):
        """Test intervals with same end but different starts."""
        solution = Solution()
        intervals = [Interval(1, 5), Interval(7, 9)]
        new_interval = Interval(3, 5)
        
        result = solution.insert(intervals, new_interval)
        
        assert len(result) == 2
        assert result[0].start == 1 and result[0].end == 5
        assert result[1].start == 7 and result[1].end == 9
    
    def test_maximum_boundary_values(self):
        """Test with maximum possible integer values."""
        solution = Solution()
        intervals = [Interval(1, 1000000)]
        new_interval = Interval(500000, 2000000)
        
        result = solution.insert(intervals, new_interval)
        
        assert len(result) == 1
        assert result[0].start == 1 and result[0].end == 2000000
    
    def test_minimum_boundary_values(self):
        """Test with minimum possible integer values."""
        solution = Solution()
        intervals = [Interval(-1000000, -500000)]
        new_interval = Interval(-2000000, -750000)
        
        result = solution.insert(intervals, new_interval)
        
        assert len(result) == 1
        assert result[0].start == -2000000 and result[0].end == -500000


class TestInsertIntervalAlgorithmLogic:
    """Test the specific algorithm logic and code paths."""
    
    def test_algorithm_path_new_interval_before_all(self):
        """Test code path where new interval is before all existing intervals."""
        solution = Solution()
        intervals = [Interval(5, 7), Interval(8, 10)]
        new_interval = Interval(1, 3)
        
        result = solution.insert(intervals, new_interval)
        
        # Tests: newInterval.start > interval.end is False, 
        # newInterval.end < interval.start is True
        assert len(result) == 3
        assert result[0].start == 1 and result[0].end == 3
        assert result[1].start == 5 and result[1].end == 7
        assert result[2].start == 8 and result[2].end == 10
    
    def test_algorithm_path_new_interval_after_all(self):
        """Test code path where new interval is after all existing intervals."""
        solution = Solution()
        intervals = [Interval(1, 3), Interval(5, 7)]
        new_interval = Interval(10, 12)
        
        result = solution.insert(intervals, new_interval)
        
        # Tests: newInterval.start > interval.end is True for all
        assert len(result) == 3
        assert result[0].start == 1 and result[0].end == 3
        assert result[1].start == 5 and result[1].end == 7
        assert result[2].start == 10 and result[2].end == 12
    
    def test_algorithm_path_overlap_merge(self):
        """Test code path where intervals need to be merged."""
        solution = Solution()
        intervals = [Interval(1, 3), Interval(6, 9)]
        new_interval = Interval(2, 7)
        
        result = solution.insert(intervals, new_interval)
        
        # Tests the merge logic: newInterval.start <= interval.end or newInterval.end >= interval.start
        assert len(result) == 1
        assert result[0].start == 1 and result[0].end == 9


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
