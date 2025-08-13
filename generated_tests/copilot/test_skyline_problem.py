import pytest
import time
import copy
from leetcode_problems.skyline_problem import f, Solution


class TestBuildingEvent:
    """Test the f class (building event) functionality."""
    
    def test_building_event_initialization(self):
        """Test building event object creation."""
        event = f(1, 3, 1)  # x=1, height=3, start=1
        assert event.x == 1
        assert event.h == 3
        assert event.s == 1
    
    def test_building_event_comparison_different_x(self):
        """Test comparison when x coordinates are different."""
        event1 = f(1, 3, 1)
        event2 = f(2, 5, 0)
        assert event1 < event2
        assert not event2 < event1
    
    def test_building_event_comparison_same_x_both_start(self):
        """Test comparison when x is same and both are start events."""
        # When both are start events, higher building should come first
        event1 = f(1, 3, 1)  # height 3, start
        event2 = f(1, 5, 1)  # height 5, start
        assert event2 < event1  # higher height comes first
        assert not event1 < event2
    
    def test_building_event_comparison_same_x_both_end(self):
        """Test comparison when x is same and both are end events."""
        # When both are end events, lower building should come first
        event1 = f(1, 3, 0)  # height 3, end
        event2 = f(1, 5, 0)  # height 5, end
        assert event1 < event2  # lower height comes first
        assert not event2 < event1
    
    def test_building_event_comparison_same_x_mixed(self):
        """Test comparison when x is same and events are mixed."""
        # Start event should come before end event at same x
        start_event = f(1, 3, 1)
        end_event = f(1, 5, 0)
        assert start_event < end_event
        assert not end_event < start_event
    
    def test_building_event_comparison_same_x_same_height_mixed(self):
        """Test comparison when x and height are same but different event types."""
        start_event = f(1, 3, 1)
        end_event = f(1, 3, 0)
        assert start_event < end_event
        assert not end_event < start_event


class TestSolution:
    """Test the Solution class and getSkyline method."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_empty_buildings_list(self):
        """Test with empty buildings list."""
        buildings = []
        result = self.solution.getSkyline(buildings)
        assert result == []
    
    def test_single_building(self):
        """Test with single building."""
        buildings = [[2, 9, 10]]
        expected = [[2, 10], [9, 0]]
        result = self.solution.getSkyline(buildings)
        assert result == expected
    
    def test_two_non_overlapping_buildings(self):
        """Test with two non-overlapping buildings."""
        buildings = [[1, 3, 3], [4, 6, 2]]
        expected = [[1, 3], [3, 0], [4, 2], [6, 0]]
        result = self.solution.getSkyline(buildings)
        assert result == expected
    
    def test_two_overlapping_buildings_different_heights(self):
        """Test with two overlapping buildings of different heights."""
        buildings = [[1, 4, 3], [2, 5, 4]]
        expected = [[1, 3], [2, 4], [5, 0]]
        result = self.solution.getSkyline(buildings)
        assert result == expected
    
    def test_two_overlapping_buildings_same_height(self):
        """Test with two overlapping buildings of same height."""
        buildings = [[1, 4, 3], [2, 5, 3]]
        expected = [[1, 3], [5, 0]]
        result = self.solution.getSkyline(buildings)
        assert result == expected
    
    def test_building_completely_inside_another(self):
        """Test with one building completely inside another."""
        buildings = [[1, 6, 2], [2, 5, 4]]
        expected = [[1, 2], [2, 4], [5, 2], [6, 0]]
        result = self.solution.getSkyline(buildings)
        assert result == expected
    
    def test_identical_buildings(self):
        """Test with identical buildings."""
        buildings = [[1, 4, 3], [1, 4, 3]]
        expected = [[1, 3], [4, 0]]
        result = self.solution.getSkyline(buildings)
        assert result == expected
    
    def test_buildings_same_start_different_end(self):
        """Test buildings with same start but different end points."""
        buildings = [[1, 3, 2], [1, 5, 3]]
        expected = [[1, 3], [5, 0]]
        result = self.solution.getSkyline(buildings)
        assert result == expected
    
    def test_buildings_same_end_different_start(self):
        """Test buildings with same end but different start points."""
        buildings = [[1, 4, 2], [2, 4, 3]]
        expected = [[1, 2], [2, 3], [4, 0]]
        result = self.solution.getSkyline(buildings)
        assert result == expected
    
    def test_three_buildings_cascading_heights(self):
        """Test three buildings with cascading heights."""
        buildings = [[1, 3, 1], [2, 4, 2], [3, 5, 3]]
        expected = [[1, 1], [2, 2], [3, 3], [5, 0]]
        result = self.solution.getSkyline(buildings)
        assert result == expected
    
    def test_multiple_buildings_complex_skyline(self):
        """Test complex skyline with multiple buildings."""
        buildings = [[2, 9, 10], [3, 7, 15], [5, 12, 12], [15, 20, 10], [19, 24, 8]]
        expected = [[2, 10], [3, 15], [7, 12], [12, 0], [15, 10], [20, 8], [24, 0]]
        result = self.solution.getSkyline(buildings)
        assert result == expected
    
    def test_buildings_touching_at_endpoints(self):
        """Test buildings that touch at endpoints."""
        buildings = [[1, 3, 5], [3, 5, 4]]
        expected = [[1, 5], [3, 4], [5, 0]]
        result = self.solution.getSkyline(buildings)
        assert result == expected
    
    def test_buildings_with_zero_height(self):
        """Test buildings with zero height (edge case)."""
        buildings = [[1, 3, 0], [2, 4, 5]]
        expected = [[2, 5], [4, 0]]
        result = self.solution.getSkyline(buildings)
        assert result == expected


class TestEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.solution = Solution()
    
    def test_building_with_same_start_and_end(self):
        """Test building with same start and end coordinates."""
        buildings = [[1, 1, 5]]
        expected = [[1, 5], [1, 0]]
        result = self.solution.getSkyline(buildings)
        assert result == expected
    
    def test_buildings_all_same_height(self):
        """Test multiple buildings with same height."""
        buildings = [[1, 2, 3], [3, 4, 3], [5, 6, 3]]
        expected = [[1, 3], [2, 0], [3, 3], [4, 0], [5, 3], [6, 0]]
        result = self.solution.getSkyline(buildings)
        assert result == expected
    
    def test_buildings_with_large_coordinates(self):
        """Test buildings with large coordinates."""
        buildings = [[100000, 200000, 50000]]
        expected = [[100000, 50000], [200000, 0]]
        result = self.solution.getSkyline(buildings)
        assert result == expected
    
    def test_buildings_with_negative_coordinates(self):
        """Test buildings with negative coordinates."""
        buildings = [[-5, -1, 3], [-3, 2, 2]]
        expected = [[-5, 3], [-1, 2], [2, 0]]
        result = self.solution.getSkyline(buildings)
        assert result == expected
    
    def test_many_buildings_same_position(self):
        """Test many buildings starting at same position with different heights."""
        buildings = [[1, 3, 1], [1, 4, 2], [1, 5, 3], [1, 6, 4]]
        expected = [[1, 4], [6, 0]]
        result = self.solution.getSkyline(buildings)
        assert result == expected
    
    def test_many_buildings_ending_same_position(self):
        """Test many buildings ending at same position."""
        buildings = [[1, 5, 1], [2, 5, 2], [3, 5, 3], [4, 5, 4]]
        expected = [[1, 1], [2, 2], [3, 3], [4, 4], [5, 0]]
        result = self.solution.getSkyline(buildings)
        assert result == expected
    
    def test_step_down_skyline(self):
        """Test skyline that steps down."""
        buildings = [[1, 2, 4], [2, 3, 3], [3, 4, 2], [4, 5, 1]]
        expected = [[1, 4], [2, 3], [3, 2], [4, 1], [5, 0]]
        result = self.solution.getSkyline(buildings)
        assert result == expected
    
    def test_step_up_skyline(self):
        """Test skyline that steps up."""
        buildings = [[1, 2, 1], [2, 3, 2], [3, 4, 3], [4, 5, 4]]
        expected = [[1, 1], [2, 2], [3, 3], [4, 4], [5, 0]]
        result = self.solution.getSkyline(buildings)
        assert result == expected


class TestPerformance:
    """Test performance characteristics."""
    
    def setup_method(self):
        """Set up test fixtures for performance tests."""
        self.solution = Solution()
    
    def test_performance_many_buildings(self):
        """Test performance with many buildings."""
        # Create 1000 non-overlapping buildings
        buildings = []
        for i in range(1000):
            buildings.append([i * 2, i * 2 + 1, i + 1])
        
        start_time = time.time()
        result = self.solution.getSkyline(buildings)
        elapsed = time.time() - start_time
        
        # Should complete within reasonable time
        assert elapsed < 5.0
        # Should have correct number of key points (2 per building)
        assert len(result) == 2000
    
    def test_performance_overlapping_buildings(self):
        """Test performance with many overlapping buildings."""
        # Create buildings that all overlap
        buildings = []
        for i in range(100):
            buildings.append([0, 200, i + 1])
        
        start_time = time.time()
        result = self.solution.getSkyline(buildings)
        elapsed = time.time() - start_time
        
        # Should complete within reasonable time
        assert elapsed < 1.0
        # Should only have start and end points
        assert len(result) == 2
        assert result == [[0, 100], [200, 0]]  # Highest building is height 100
    
    def test_performance_complex_skyline(self):
        """Test performance with complex overlapping pattern."""
        buildings = []
        # Create a complex pattern of overlapping buildings
        for i in range(50):
            for j in range(50):
                start = i * 10 + j
                end = start + 20
                height = (i + j) % 20 + 1
                buildings.append([start, end, height])
        
        start_time = time.time()
        result = self.solution.getSkyline(buildings)
        elapsed = time.time() - start_time
        
        # Should complete within reasonable time
        assert elapsed < 2.0
        # Result should be a list of lists
        assert isinstance(result, list)
        for point in result:
            assert isinstance(point, list)
            assert len(point) == 2


class TestInputValidation:
    """Test input validation and error handling."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_buildings_with_invalid_format(self):
        """Test that solution handles malformed building data gracefully."""
        # These tests check if the code handles edge cases gracefully
        # Note: The current implementation doesn't have explicit validation
        
        # Building with only 2 elements (missing height)
        with pytest.raises(IndexError):
            buildings = [[1, 3]]
            self.solution.getSkyline(buildings)
    
    def test_buildings_with_extra_elements(self):
        """Test buildings with more than 3 elements."""
        # Should work fine, just ignore extra elements
        buildings = [[1, 3, 5, 999]]
        expected = [[1, 5], [3, 0]]
        result = self.solution.getSkyline(buildings)
        assert result == expected
    
    def test_buildings_invalid_coordinates(self):
        """Test buildings with left >= right coordinates."""
        # Building where left >= right
        buildings = [[3, 1, 5]]  # Invalid: left > right
        # This should raise a ValueError when trying to remove height that was never added
        with pytest.raises(ValueError, match="list.remove\\(x\\): x not in list"):
            self.solution.getSkyline(buildings)
    
    def test_buildings_with_floating_point_values(self):
        """Test buildings with floating point coordinates."""
        # The algorithm should work with float values too
        buildings = [[1.5, 3.5, 5]]
        expected = [[1.5, 5], [3.5, 0]]
        result = self.solution.getSkyline(buildings)
        assert result == expected


class TestDataIntegrity:
    """Test that the solution doesn't modify input data."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_input_preservation(self):
        """Test that input buildings list is not modified."""
        buildings = [[2, 9, 10], [3, 7, 15], [5, 12, 12]]
        original = copy.deepcopy(buildings)
        
        self.solution.getSkyline(buildings)
        
        assert buildings == original
    
    def test_multiple_calls_same_input(self):
        """Test that multiple calls with same input produce same result."""
        buildings = [[1, 3, 3], [2, 4, 4], [5, 7, 1]]
        
        result1 = self.solution.getSkyline(copy.deepcopy(buildings))
        result2 = self.solution.getSkyline(copy.deepcopy(buildings))
        
        assert result1 == result2


class TestSpecialPatterns:
    """Test special building patterns and skyline configurations."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_pyramid_pattern(self):
        """Test pyramid-like building pattern."""
        buildings = [
            [1, 5, 1],
            [2, 4, 2], 
            [3, 3, 3]
        ]
        expected = [[1, 1], [2, 2], [3, 3], [3, 2], [4, 1], [5, 0]]
        result = self.solution.getSkyline(buildings)
        assert result == expected
    
    def test_inverse_pyramid_pattern(self):
        """Test inverse pyramid-like building pattern."""
        buildings = [
            [2, 4, 3],
            [1, 5, 2],
            [0, 6, 1]
        ]
        expected = [[0, 1], [1, 2], [2, 3], [4, 2], [5, 1], [6, 0]]
        result = self.solution.getSkyline(buildings)
        assert result == expected
    
    def test_interleaved_buildings(self):
        """Test interleaved building pattern."""
        buildings = [
            [1, 3, 2],
            [2, 4, 3],
            [3, 5, 1],
            [4, 6, 4]
        ]
        expected = [[1, 2], [2, 3], [4, 4], [6, 0]]
        result = self.solution.getSkyline(buildings)
        assert result == expected
    
    def test_nested_buildings(self):
        """Test nested building pattern."""
        buildings = [
            [1, 10, 1],
            [2, 9, 2],
            [3, 8, 3],
            [4, 7, 4]
        ]
        expected = [[1, 1], [2, 2], [3, 3], [4, 4], [7, 3], [8, 2], [9, 1], [10, 0]]
        result = self.solution.getSkyline(buildings)
        assert result == expected


class TestResultProperties:
    """Test properties of the skyline result."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()
    
    def test_result_x_coordinates_sorted(self):
        """Test that result x-coordinates are sorted."""
        buildings = [[5, 7, 1], [1, 3, 3], [4, 6, 2]]
        result = self.solution.getSkyline(buildings)
        
        x_coords = [point[0] for point in result]
        assert x_coords == sorted(x_coords)
    
    def test_result_no_consecutive_same_height(self):
        """Test that result doesn't have consecutive points with same height."""
        buildings = [[1, 3, 5], [2, 4, 5]]
        result = self.solution.getSkyline(buildings)
        
        for i in range(len(result) - 1):
            assert result[i][1] != result[i + 1][1], f"Consecutive same heights at {result[i]} and {result[i + 1]}"
    
    def test_result_ends_with_zero_height(self):
        """Test that result ends with zero height (when not empty)."""
        buildings = [[1, 3, 5]]
        result = self.solution.getSkyline(buildings)
        
        if result:  # If not empty
            assert result[-1][1] == 0, f"Last point should have height 0, got {result[-1]}"
    
    def test_result_no_duplicate_x_coordinates(self):
        """Test that result doesn't have duplicate x-coordinates."""
        buildings = [[1, 3, 2], [2, 4, 3], [3, 5, 1]]
        result = self.solution.getSkyline(buildings)
        
        x_coords = [point[0] for point in result]
        assert len(x_coords) == len(set(x_coords)), f"Duplicate x-coordinates in result: {result}"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
