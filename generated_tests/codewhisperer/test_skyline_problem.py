"""
Comprehensive pytest unit tests for skyline_problem.py

Tests cover:
- All code paths and branches
- Edge cases and boundary conditions
- Performance considerations
- Error handling validation
"""

import pytest
from leetcode_problems.skyline_problem import Solution, f


class TestSkylineProblem:
    """Test class for skyline problem solution."""

    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()

    def test_empty_buildings(self):
        """Test with empty buildings list."""
        buildings = []
        result = self.solution.getSkyline(buildings)
        assert result == []

    def test_single_building(self):
        """Test with single building."""
        buildings = [[2, 9, 10]]
        result = self.solution.getSkyline(buildings)
        expected = [[2, 10], [9, 0]]
        assert result == expected

    def test_two_non_overlapping_buildings(self):
        """Test with two non-overlapping buildings."""
        buildings = [[0, 2, 3], [5, 7, 1]]
        result = self.solution.getSkyline(buildings)
        expected = [[0, 3], [2, 0], [5, 1], [7, 0]]
        assert result == expected

    def test_two_overlapping_buildings_same_height(self):
        """Test with two overlapping buildings of same height."""
        buildings = [[0, 2, 3], [1, 3, 3]]
        result = self.solution.getSkyline(buildings)
        expected = [[0, 3], [3, 0]]
        assert result == expected

    def test_two_overlapping_buildings_different_heights(self):
        """Test with two overlapping buildings of different heights."""
        buildings = [[0, 2, 3], [1, 3, 2]]
        result = self.solution.getSkyline(buildings)
        expected = [[0, 3], [2, 2], [3, 0]]
        assert result == expected

    def test_building_completely_inside_another(self):
        """Test when one building is completely inside another."""
        buildings = [[0, 4, 2], [1, 3, 4]]
        result = self.solution.getSkyline(buildings)
        expected = [[0, 2], [1, 4], [3, 2], [4, 0]]
        assert result == expected

    def test_taller_building_inside_shorter(self):
        """Test when taller building is inside shorter building."""
        buildings = [[0, 4, 2], [1, 3, 5]]
        result = self.solution.getSkyline(buildings)
        expected = [[0, 2], [1, 5], [3, 2], [4, 0]]
        assert result == expected

    def test_multiple_buildings_complex_skyline(self):
        """Test complex skyline with multiple buildings."""
        buildings = [[2, 9, 10], [3, 7, 15], [5, 12, 12], [15, 20, 10], [19, 24, 8]]
        result = self.solution.getSkyline(buildings)
        expected = [[2, 10], [3, 15], [7, 12], [12, 0], [15, 10], [20, 8], [24, 0]]
        assert result == expected

    def test_buildings_with_same_start_point(self):
        """Test buildings that start at the same x-coordinate."""
        buildings = [[0, 2, 3], [0, 4, 2], [0, 3, 1]]
        result = self.solution.getSkyline(buildings)
        expected = [[0, 3], [2, 2], [4, 0]]
        assert result == expected

    def test_buildings_with_same_end_point(self):
        """Test buildings that end at the same x-coordinate."""
        buildings = [[0, 4, 3], [1, 4, 2], [2, 4, 1]]
        result = self.solution.getSkyline(buildings)
        expected = [[0, 3], [4, 0]]
        assert result == expected

    def test_adjacent_buildings_same_height(self):
        """Test adjacent buildings with same height."""
        buildings = [[0, 2, 3], [2, 4, 3]]
        result = self.solution.getSkyline(buildings)
        expected = [[0, 3], [4, 0]]
        assert result == expected

    def test_adjacent_buildings_different_heights(self):
        """Test adjacent buildings with different heights."""
        buildings = [[0, 2, 3], [2, 4, 5]]
        result = self.solution.getSkyline(buildings)
        expected = [[0, 3], [2, 5], [4, 0]]
        assert result == expected

    def test_three_overlapping_buildings(self):
        """Test three overlapping buildings."""
        buildings = [[0, 3, 3], [1, 4, 4], [2, 5, 1]]
        result = self.solution.getSkyline(buildings)
        expected = [[0, 3], [1, 4], [4, 1], [5, 0]]
        assert result == expected

    def test_buildings_with_zero_height(self):
        """Test buildings with zero height (edge case)."""
        buildings = [[0, 2, 0], [1, 3, 1]]
        result = self.solution.getSkyline(buildings)
        expected = [[1, 1], [3, 0]]
        assert result == expected

    def test_single_point_buildings(self):
        """Test buildings with width of 1."""
        buildings = [[0, 1, 3], [2, 3, 2]]
        result = self.solution.getSkyline(buildings)
        expected = [[0, 3], [1, 0], [2, 2], [3, 0]]
        assert result == expected

    def test_buildings_in_descending_height_order(self):
        """Test buildings arranged in descending height order."""
        buildings = [[0, 2, 5], [2, 4, 4], [4, 6, 3], [6, 8, 2], [8, 10, 1]]
        result = self.solution.getSkyline(buildings)
        expected = [[0, 5], [2, 4], [4, 3], [6, 2], [8, 1], [10, 0]]
        assert result == expected

    def test_buildings_in_ascending_height_order(self):
        """Test buildings arranged in ascending height order."""
        buildings = [[0, 2, 1], [2, 4, 2], [4, 6, 3], [6, 8, 4], [8, 10, 5]]
        result = self.solution.getSkyline(buildings)
        expected = [[0, 1], [2, 2], [4, 3], [6, 4], [8, 5], [10, 0]]
        assert result == expected

    def test_large_coordinates(self):
        """Test with large coordinate values."""
        buildings = [[1000, 2000, 100], [1500, 2500, 150]]
        result = self.solution.getSkyline(buildings)
        expected = [[1000, 100], [1500, 150], [2500, 0]]
        assert result == expected

    def test_negative_coordinates(self):
        """Test with negative coordinates."""
        buildings = [[-5, -2, 3], [-1, 2, 4]]
        result = self.solution.getSkyline(buildings)
        expected = [[-5, 3], [-2, 0], [-1, 4], [2, 0]]
        assert result == expected

    def test_mixed_positive_negative_coordinates(self):
        """Test with mix of positive and negative coordinates."""
        buildings = [[-2, 1, 3], [0, 3, 2]]
        result = self.solution.getSkyline(buildings)
        expected = [[-2, 3], [1, 2], [3, 0]]
        assert result == expected

    def test_buildings_with_same_coordinates(self):
        """Test buildings with identical coordinates but different heights."""
        buildings = [[0, 2, 3], [0, 2, 5]]
        result = self.solution.getSkyline(buildings)
        expected = [[0, 5], [2, 0]]
        assert result == expected

    def test_many_small_buildings(self):
        """Test with many small buildings."""
        buildings = []
        for i in range(5):  # Reduced for simpler test
            buildings.append([i * 2, i * 2 + 1, i + 1])
        
        result = self.solution.getSkyline(buildings)
        
        # Non-overlapping buildings should have start/end pairs
        expected = [[0, 1], [1, 0], [2, 2], [3, 0], [4, 3], [5, 0], [6, 4], [7, 0], [8, 5], [9, 0]]
        assert result == expected

    def test_performance_large_number_of_buildings(self):
        """Test performance with large number of buildings."""
        # Create 100 non-overlapping buildings
        buildings = []
        for i in range(100):
            buildings.append([i * 2, i * 2 + 1, i + 1])
        
        result = self.solution.getSkyline(buildings)
        
        # Should have 200 key points (start and end for each building)
        assert len(result) == 200
        
        # Verify first and last points
        assert result[0] == [0, 1]
        assert result[-1] == [199, 0]

    def test_overlapping_buildings_stress_test(self):
        """Test with many overlapping buildings."""
        buildings = []
        # Create overlapping buildings with increasing heights
        for i in range(10):
            buildings.append([0, 10 - i, i + 1])
        
        result = self.solution.getSkyline(buildings)
        
        # Should start with highest building
        assert result[0] == [0, 10]
        # Should end at ground level
        assert result[-1][1] == 0


class TestBuildingClass:
    """Test class for the building helper class 'f'."""

    def test_building_creation(self):
        """Test building object creation."""
        building = f(5, 10, 1)
        assert building.x == 5
        assert building.h == 10
        assert building.s == 1

    def test_building_comparison_different_x(self):
        """Test building comparison with different x coordinates."""
        b1 = f(3, 10, 1)
        b2 = f(5, 10, 1)
        assert b1 < b2
        assert not (b2 < b1)

    def test_building_comparison_same_x_both_start(self):
        """Test building comparison with same x, both start points."""
        b1 = f(5, 10, 1)  # Start point, height 10
        b2 = f(5, 8, 1)   # Start point, height 8
        assert b1 < b2  # Higher building should come first for start points

    def test_building_comparison_same_x_both_end(self):
        """Test building comparison with same x, both end points."""
        b1 = f(5, 8, 0)   # End point, height 8
        b2 = f(5, 10, 0)  # End point, height 10
        assert b1 < b2  # Lower building should come first for end points

    def test_building_comparison_same_x_mixed_start_end(self):
        """Test building comparison with same x, mixed start/end points."""
        b1 = f(5, 10, 1)  # Start point
        b2 = f(5, 10, 0)  # End point
        assert b1 < b2  # Start point should come before end point

    def test_building_comparison_same_x_end_before_start(self):
        """Test building comparison with same x, end before start."""
        b1 = f(5, 10, 0)  # End point
        b2 = f(5, 10, 1)  # Start point
        assert not (b1 < b2)  # End point should not come before start point
        assert b2 < b1  # Start point should come before end point

    def test_building_equality_case(self):
        """Test building comparison for equal buildings."""
        b1 = f(5, 10, 1)
        b2 = f(5, 10, 1)
        # Neither should be less than the other
        assert not (b1 < b2)
        assert not (b2 < b1)


class TestEdgeCasesAndErrorHandling:
    """Test edge cases and error handling scenarios."""

    def setup_method(self):
        """Set up test fixtures."""
        self.solution = Solution()

    def test_buildings_with_very_large_heights(self):
        """Test buildings with very large heights."""
        buildings = [[0, 2, 1000000], [1, 3, 999999]]
        result = self.solution.getSkyline(buildings)
        expected = [[0, 1000000], [2, 999999], [3, 0]]
        assert result == expected

    def test_buildings_with_very_wide_span(self):
        """Test buildings with very wide spans."""
        buildings = [[0, 1000000, 5]]
        result = self.solution.getSkyline(buildings)
        expected = [[0, 5], [1000000, 0]]
        assert result == expected

    def test_duplicate_buildings(self):
        """Test with duplicate building entries."""
        buildings = [[0, 2, 3], [0, 2, 3]]
        result = self.solution.getSkyline(buildings)
        expected = [[0, 3], [2, 0]]
        assert result == expected

    def test_buildings_touching_at_single_point(self):
        """Test buildings that touch at a single point."""
        buildings = [[0, 1, 3], [1, 2, 4]]
        result = self.solution.getSkyline(buildings)
        expected = [[0, 3], [1, 4], [2, 0]]
        assert result == expected

    def test_result_ordering(self):
        """Test that result is properly ordered by x-coordinate."""
        buildings = [[5, 7, 1], [0, 2, 3], [3, 4, 2]]
        result = self.solution.getSkyline(buildings)
        
        # Verify x-coordinates are in ascending order
        x_coords = [point[0] for point in result]
        assert x_coords == sorted(x_coords)

    def test_no_redundant_points(self):
        """Test that result contains no redundant points."""
        buildings = [[0, 4, 3], [1, 2, 3], [2, 3, 3]]
        result = self.solution.getSkyline(buildings)
        
        # Should not have consecutive points with same height
        for i in range(len(result) - 1):
            assert result[i][1] != result[i + 1][1], f"Redundant points found: {result[i]} and {result[i + 1]}"

    def test_skyline_starts_and_ends_correctly(self):
        """Test that skyline starts with building height and ends with 0."""
        buildings = [[2, 5, 3], [7, 10, 4]]
        result = self.solution.getSkyline(buildings)
        
        # Should start with first building height
        assert result[0][1] > 0
        # Should end with height 0
        assert result[-1][1] == 0

    def test_memory_efficiency(self):
        """Test memory efficiency with reasonable input size."""
        buildings = []
        for i in range(50):
            buildings.append([i, i + 2, i % 10 + 1])
        
        result = self.solution.getSkyline(buildings)
        
        # Result should be reasonable size (not exponential)
        assert len(result) <= len(buildings) * 4  # Conservative upper bound


if __name__ == "__main__":
    pytest.main([__file__, "-v"])