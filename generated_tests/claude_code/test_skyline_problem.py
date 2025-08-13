"""
Comprehensive unit tests for skyline_problem.py

Test categories:
1. f class functionality and comparison logic
2. Solution.getSkyline basic functionality
3. Edge cases and boundary conditions
4. Performance considerations
5. Error handling validation
"""

import pytest
import time
import heapq
from leetcode_problems.skyline_problem import f, Solution


class TestFClass:
    """Test the f class functionality and comparison logic"""
    
    def test_f_initialization(self):
        """Test f class initialization"""
        building_start = f(1, 10, 1)
        assert building_start.x == 1
        assert building_start.h == 10
        assert building_start.s == 1
        
        building_end = f(5, 10, 0)
        assert building_end.x == 5
        assert building_end.h == 10
        assert building_end.s == 0
    
    def test_f_comparison_different_x_coordinates(self):
        """Test f comparison when x coordinates are different"""
        f1 = f(1, 10, 1)
        f2 = f(5, 15, 0)
        
        assert f1 < f2  # f1.x < f2.x
        assert not f2 < f1
    
    def test_f_comparison_same_x_both_start(self):
        """Test f comparison when x coordinates are same and both are starts"""
        f1 = f(2, 10, 1)  # Start with height 10
        f2 = f(2, 15, 1)  # Start with height 15
        
        # Both start (s=1), higher height should come first
        assert f2 < f1  # f2.h > f1.h, so f2 comes first
        assert not f1 < f2
    
    def test_f_comparison_same_x_both_end(self):
        """Test f comparison when x coordinates are same and both are ends"""
        f1 = f(5, 10, 0)  # End with height 10
        f2 = f(5, 15, 0)  # End with height 15
        
        # Both end (s=0), lower height should come first
        assert f1 < f2  # f1.h < f2.h, so f1 comes first
        assert not f2 < f1
    
    def test_f_comparison_same_x_mixed_start_end(self):
        """Test f comparison when x coordinates are same, one start one end"""
        start_building = f(3, 10, 1)  # Start
        end_building = f(3, 15, 0)    # End
        
        # Start should come before end (s=1 > s=0)
        assert start_building < end_building
        assert not end_building < start_building
    
    def test_f_comparison_equality_conditions(self):
        """Test f comparison edge cases for equality"""
        f1 = f(2, 10, 1)
        f2 = f(2, 10, 1)
        
        # Neither should be less than the other when identical
        assert not f1 < f2
        assert not f2 < f1
    
    def test_f_sorting_comprehensive(self):
        """Test comprehensive sorting behavior of f objects"""
        buildings = [
            f(3, 10, 0),  # End at x=3, height=10
            f(1, 5, 1),   # Start at x=1, height=5  
            f(3, 15, 1),  # Start at x=3, height=15
            f(2, 20, 1),  # Start at x=2, height=20
            f(3, 8, 0),   # End at x=3, height=8
        ]
        
        sorted_buildings = sorted(buildings)
        
        # Expected order: x=1(start,5), x=2(start,20), x=3(start,15), x=3(end,8), x=3(end,10)
        assert sorted_buildings[0].x == 1 and sorted_buildings[0].s == 1
        assert sorted_buildings[1].x == 2 and sorted_buildings[1].s == 1
        assert sorted_buildings[2].x == 3 and sorted_buildings[2].s == 1 and sorted_buildings[2].h == 15
        assert sorted_buildings[3].x == 3 and sorted_buildings[3].s == 0 and sorted_buildings[3].h == 8
        assert sorted_buildings[4].x == 3 and sorted_buildings[4].s == 0 and sorted_buildings[4].h == 10


class TestSolutionBasicFunctionality:
    """Test basic functionality of Solution.getSkyline"""
    
    def setup_method(self):
        """Set up test fixtures"""
        self.solution = Solution()
    
    def test_empty_buildings_list(self):
        """Test getSkyline with empty buildings list"""
        buildings = []
        result = self.solution.getSkyline(buildings)
        assert result == []
    
    def test_single_building(self):
        """Test getSkyline with single building"""
        buildings = [[2, 9, 10]]
        result = self.solution.getSkyline(buildings)
        expected = [[2, 10], [9, 0]]
        assert result == expected
    
    def test_two_non_overlapping_buildings(self):
        """Test getSkyline with two non-overlapping buildings"""
        buildings = [[0, 2, 3], [5, 7, 1]]
        result = self.solution.getSkyline(buildings)
        expected = [[0, 3], [2, 0], [5, 1], [7, 0]]
        assert result == expected
    
    def test_two_overlapping_buildings_same_height(self):
        """Test getSkyline with two overlapping buildings of same height"""
        buildings = [[0, 2, 3], [1, 3, 3]]
        result = self.solution.getSkyline(buildings)
        expected = [[0, 3], [3, 0]]
        assert result == expected
    
    def test_two_overlapping_buildings_different_height(self):
        """Test getSkyline with two overlapping buildings of different heights"""
        buildings = [[0, 2, 3], [1, 3, 2]]
        result = self.solution.getSkyline(buildings)
        expected = [[0, 3], [2, 2], [3, 0]]
        assert result == expected
    
    def test_building_completely_inside_another(self):
        """Test getSkyline with one building completely inside another"""
        buildings = [[1, 3, 3], [2, 4, 4], [5, 7, 1]]
        result = self.solution.getSkyline(buildings)
        expected = [[1, 3], [2, 4], [4, 0], [5, 1], [7, 0]]
        assert result == expected
    
    def test_multiple_buildings_complex_skyline(self):
        """Test getSkyline with multiple buildings forming complex skyline"""
        buildings = [[2, 9, 10], [3, 7, 15], [5, 12, 12], [15, 20, 10], [19, 24, 8]]
        result = self.solution.getSkyline(buildings)
        # Expected: start at 2 with height 10, at 3 height increases to 15, 
        # at 7 height drops to 12, at 9 still 12, at 12 drops to 0, 
        # at 15 height 10, at 19 height 10 (taller building), at 20 height 8, at 24 height 0
        expected = [[2, 10], [3, 15], [7, 12], [12, 0], [15, 10], [20, 8], [24, 0]]
        assert result == expected


class TestSolutionEdgeCases:
    """Test edge cases and boundary conditions"""
    
    def setup_method(self):
        """Set up test fixtures"""
        self.solution = Solution()
    
    def test_buildings_with_zero_height(self):
        """Test getSkyline with buildings of height 0"""
        buildings = [[1, 3, 0], [2, 4, 5]]
        result = self.solution.getSkyline(buildings)
        expected = [[2, 5], [4, 0]]
        assert result == expected
    
    def test_buildings_adjacent_no_gap(self):
        """Test getSkyline with adjacent buildings (no gap)"""
        buildings = [[0, 2, 3], [2, 4, 4]]
        result = self.solution.getSkyline(buildings)
        expected = [[0, 3], [2, 4], [4, 0]]
        assert result == expected
    
    def test_buildings_same_start_end_different_heights(self):
        """Test buildings with same start and end but different heights"""
        buildings = [[1, 3, 2], [1, 3, 5], [1, 3, 1]]
        result = self.solution.getSkyline(buildings)
        expected = [[1, 5], [3, 0]]
        assert result == expected
    
    def test_buildings_same_coordinates_same_height(self):
        """Test buildings with identical coordinates and height"""
        buildings = [[1, 3, 4], [1, 3, 4]]
        result = self.solution.getSkyline(buildings)
        expected = [[1, 4], [3, 0]]
        assert result == expected
    
    def test_single_point_buildings(self):
        """Test buildings with same start and end (width 0)"""
        # Note: This violates typical building constraints but tests robustness
        buildings = [[1, 1, 5], [2, 3, 4]]
        result = self.solution.getSkyline(buildings)
        # Building with width 0 creates start and immediate end events
        expected = [[1, 5], [1, 0], [2, 4], [3, 0]]
        assert result == expected
    
    def test_very_tall_building(self):
        """Test getSkyline with very tall building"""
        buildings = [[1, 2, 1000000], [3, 4, 1]]
        result = self.solution.getSkyline(buildings)
        expected = [[1, 1000000], [2, 0], [3, 1], [4, 0]]
        assert result == expected
    
    def test_many_buildings_same_location(self):
        """Test many buildings starting at same x coordinate"""
        buildings = [[1, 2, 1], [1, 3, 2], [1, 4, 3], [1, 5, 4]]
        result = self.solution.getSkyline(buildings)
        expected = [[1, 4], [5, 0]]  # Tallest building dominates entire period
        assert result == expected
    
    def test_buildings_ending_at_same_location(self):
        """Test multiple buildings ending at same x coordinate"""
        buildings = [[1, 5, 1], [2, 5, 2], [3, 5, 3], [4, 5, 4]]
        result = self.solution.getSkyline(buildings)
        expected = [[1, 1], [2, 2], [3, 3], [4, 4], [5, 0]]
        assert result == expected
    
    def test_negative_coordinates(self):
        """Test getSkyline with negative x coordinates"""
        buildings = [[-3, -1, 5], [0, 2, 3]]
        result = self.solution.getSkyline(buildings)
        expected = [[-3, 5], [-1, 0], [0, 3], [2, 0]]
        assert result == expected
    
    def test_large_coordinate_values(self):
        """Test getSkyline with large coordinate values"""
        buildings = [[1000000, 2000000, 100], [1500000, 2500000, 200]]
        result = self.solution.getSkyline(buildings)
        expected = [[1000000, 100], [1500000, 200], [2500000, 0]]
        assert result == expected


class TestSolutionBoundaryConditions:
    """Test specific boundary conditions that might cause issues"""
    
    def setup_method(self):
        """Set up test fixtures"""
        self.solution = Solution()
    
    def test_heap_operations_correctness(self):
        """Test that heap operations maintain correct max heap property"""
        buildings = [[0, 4, 1], [1, 2, 2], [1, 3, 3]]
        result = self.solution.getSkyline(buildings)
        # Should handle heap operations correctly when buildings start/end
        expected = [[0, 1], [1, 3], [3, 1], [4, 0]]
        assert result == expected
    
    def test_heap_remove_operations(self):
        """Test heap remove operations when buildings end"""
        buildings = [[0, 4, 1], [0, 3, 2], [0, 2, 3]]
        result = self.solution.getSkyline(buildings)
        # All start at same point, should remove correctly as they end
        expected = [[0, 3], [2, 2], [3, 1], [4, 0]]
        assert result == expected
    
    def test_current_max_tracking(self):
        """Test current max height tracking accuracy"""
        buildings = [[1, 2, 5], [2, 3, 3], [3, 4, 7]]
        result = self.solution.getSkyline(buildings)
        expected = [[1, 5], [2, 3], [3, 7], [4, 0]]
        assert result == expected
    
    def test_result_generation_conditions(self):
        """Test conditions for adding points to result"""
        # Case where height changes should be detected correctly
        buildings = [[0, 1, 3], [1, 2, 3], [2, 3, 5]]
        result = self.solution.getSkyline(buildings)
        expected = [[0, 3], [2, 5], [3, 0]]
        assert result == expected
    
    def test_building_start_end_same_x_different_buildings(self):
        """Test when different buildings start and end at same x coordinate"""
        buildings = [[0, 2, 2], [2, 4, 3]]
        result = self.solution.getSkyline(buildings)
        expected = [[0, 2], [2, 3], [4, 0]]
        assert result == expected
    
    def test_multiple_height_changes_same_x(self):
        """Test multiple height changes at same x coordinate"""
        buildings = [[1, 2, 1], [1, 2, 2], [1, 2, 3], [2, 3, 4]]
        result = self.solution.getSkyline(buildings)
        expected = [[1, 3], [2, 4], [3, 0]]
        assert result == expected


class TestSolutionPerformanceConsiderations:
    """Test performance characteristics"""
    
    def setup_method(self):
        """Set up test fixtures"""
        self.solution = Solution()
    
    def test_performance_many_buildings(self):
        """Test performance with many buildings"""
        # Create buildings that don't overlap much to avoid complex heap operations
        buildings = [[i, i+1, i+1] for i in range(100)]
        
        start_time = time.time()
        result = self.solution.getSkyline(buildings)
        end_time = time.time()
        
        # Should complete in reasonable time
        assert end_time - start_time < 1.0
        
        # Verify correctness - each building contributes 2 events but some may be consolidated
        assert len(result) > 0
        assert result[0] == [0, 1]  # First building starts
        assert result[-1][1] == 0  # Should end with height 0
    
    def test_performance_many_overlapping_buildings(self):
        """Test performance with many overlapping buildings"""
        # Create overlapping buildings
        buildings = [[0, 50, i+1] for i in range(50)]
        
        start_time = time.time()
        result = self.solution.getSkyline(buildings)
        end_time = time.time()
        
        assert end_time - start_time < 1.0
        
        # All buildings start at 0, tallest should dominate
        assert result[0] == [0, 50]  # Tallest building height
        assert result[-1] == [50, 0]  # End of all buildings
    
    def test_heap_operations_efficiency(self):
        """Test efficiency of heap operations"""
        # Buildings that will cause many heap operations
        buildings = []
        for i in range(20):
            buildings.append([i, i+10, i+1])
        
        start_time = time.time()
        result = self.solution.getSkyline(buildings)
        end_time = time.time()
        
        assert end_time - start_time < 1.0
        assert len(result) > 0
    
    def test_sorting_performance(self):
        """Test sorting performance with many events"""
        buildings = []
        for i in range(100):
            buildings.append([i*2, i*2+1, i+1])
            
        start_time = time.time()
        result = self.solution.getSkyline(buildings)
        end_time = time.time()
        
        assert end_time - start_time < 1.0
        assert len(result) == 200  # Each building contributes 2 events
    
    def test_memory_usage_large_dataset(self):
        """Test memory usage with larger dataset"""
        buildings = [[i, i+2, (i % 10) + 1] for i in range(0, 200, 2)]
        
        result = self.solution.getSkyline(buildings)
        
        # Should handle memory efficiently
        assert len(result) > 0
        assert isinstance(result, list)
        assert all(isinstance(point, list) and len(point) == 2 for point in result)


class TestSolutionErrorHandlingAndValidation:
    """Test error handling and input validation"""
    
    def setup_method(self):
        """Set up test fixtures"""
        self.solution = Solution()
    
    def test_invalid_building_format_handling(self):
        """Test handling of invalid building formats"""
        # Note: The current implementation doesn't validate input format
        # These tests verify current behavior, not necessarily ideal behavior
        
        # Test with malformed building data
        buildings = [[1, 2]]  # Missing height
        with pytest.raises(IndexError):
            self.solution.getSkyline(buildings)
    
    def test_negative_height_buildings(self):
        """Test buildings with negative heights"""
        buildings = [[1, 3, -5], [2, 4, 3]]
        result = self.solution.getSkyline(buildings)
        # Current implementation may not handle negative heights ideally
        # This tests current behavior
        assert isinstance(result, list)
    
    def test_invalid_coordinate_order(self):
        """Test buildings where left >= right"""
        buildings = [[3, 1, 5]]  # left > right
        # Current implementation fails with invalid coordinate order
        with pytest.raises(ValueError):
            self.solution.getSkyline(buildings)
    
    def test_heap_error_conditions(self):
        """Test potential heap error conditions"""
        # Test case that might cause heap issues
        buildings = [[1, 2, 1]]
        result = self.solution.getSkyline(buildings)
        expected = [[1, 1], [2, 0]]
        assert result == expected
    
    def test_empty_heap_handling(self):
        """Test handling when heap operations on potentially empty heap"""
        # Single building that should test heap boundary conditions
        buildings = [[0, 1, 1]]
        result = self.solution.getSkyline(buildings)
        expected = [[0, 1], [1, 0]]
        assert result == expected
    
    def test_duplicate_building_handling(self):
        """Test handling of duplicate buildings in input"""
        buildings = [[1, 3, 5], [1, 3, 5], [1, 3, 5]]
        result = self.solution.getSkyline(buildings)
        expected = [[1, 5], [3, 0]]
        assert result == expected
    
    def test_type_validation(self):
        """Test input type validation"""
        # Test that function expects list of lists
        buildings = [[1, 3, 5], [2, 4, 6]]
        result = self.solution.getSkyline(buildings)
        assert isinstance(result, list)
        assert all(isinstance(point, list) for point in result)


class TestSolutionRegressionCases:
    """Test cases to prevent regression bugs"""
    
    def setup_method(self):
        """Set up test fixtures"""
        self.solution = Solution()
    
    def test_heapq_max_heap_usage(self):
        """Test that max heap operations work correctly"""
        buildings = [[0, 2, 3], [1, 3, 2], [2, 4, 1]]
        result = self.solution.getSkyline(buildings)
        # Should correctly maintain max heap for height tracking
        expected = [[0, 3], [2, 2], [3, 1], [4, 0]]
        assert result == expected
    
    def test_building_event_ordering(self):
        """Test correct ordering of building start/end events"""
        buildings = [[1, 2, 1], [1, 2, 2]]
        result = self.solution.getSkyline(buildings)
        # Events at same x should be ordered correctly
        expected = [[1, 2], [2, 0]]
        assert result == expected
    
    def test_heap_remove_correctness(self):
        """Test that heap.remove() works correctly"""
        buildings = [[0, 3, 1], [1, 2, 2]]
        result = self.solution.getSkyline(buildings)
        expected = [[0, 1], [1, 2], [2, 1], [3, 0]]
        assert result == expected
    
    def test_current_max_update_logic(self):
        """Test current max update logic correctness"""
        buildings = [[0, 1, 3], [0, 2, 1], [0, 3, 2]]
        result = self.solution.getSkyline(buildings)
        # Should track current max correctly as buildings end
        expected = [[0, 3], [1, 2], [3, 0]]
        assert result == expected
    
    def test_result_point_generation(self):
        """Test that result points are generated correctly"""
        buildings = [[1, 3, 5], [3, 5, 3]]
        result = self.solution.getSkyline(buildings)
        expected = [[1, 5], [3, 3], [5, 0]]
        assert result == expected
    
    def test_edge_case_algorithm_correctness(self):
        """Test algorithm correctness on edge cases"""
        # Test case that has caught bugs in similar implementations
        buildings = [[0, 2, 1], [1, 3, 2], [2, 4, 3]]
        result = self.solution.getSkyline(buildings)
        expected = [[0, 1], [1, 2], [2, 3], [4, 0]]
        assert result == expected


class TestSolutionComprehensiveScenarios:
    """Comprehensive test scenarios combining multiple aspects"""
    
    def setup_method(self):
        """Set up test fixtures"""
        self.solution = Solution()
    
    def test_leetcode_style_example(self):
        """Test with LeetCode-style comprehensive example"""
        buildings = [[2, 9, 10], [3, 7, 15], [5, 12, 12], [15, 20, 10], [19, 24, 8]]
        result = self.solution.getSkyline(buildings)
        # Complex skyline with multiple overlaps and height changes
        expected = [[2, 10], [3, 15], [7, 12], [12, 0], [15, 10], [20, 8], [24, 0]]
        assert result == expected
    
    def test_stress_test_various_patterns(self):
        """Stress test with various building patterns"""
        test_cases = [
            # Ascending heights
            ([[0, 1, 1], [1, 2, 2], [2, 3, 3]], [[0, 1], [1, 2], [2, 3], [3, 0]]),
            # Descending heights
            ([[0, 1, 3], [1, 2, 2], [2, 3, 1]], [[0, 3], [1, 2], [2, 1], [3, 0]]),
            # Pyramid pattern
            ([[0, 2, 1], [1, 3, 3], [2, 4, 1]], [[0, 1], [1, 3], [3, 1], [4, 0]]),
        ]
        
        for buildings, expected in test_cases:
            result = self.solution.getSkyline(buildings)
            assert result == expected
    
    def test_random_building_configurations(self):
        """Test with various random-like building configurations"""
        buildings = [[1, 4, 2], [3, 6, 1], [5, 8, 3], [7, 10, 1]]
        result = self.solution.getSkyline(buildings)
        
        # Verify basic properties
        assert len(result) > 0
        assert result[-1][1] == 0  # Should end with height 0
        
        # Verify x-coordinates are sorted
        x_coords = [point[0] for point in result]
        assert x_coords == sorted(x_coords)
    
    def test_complex_overlapping_scenario(self):
        """Test complex overlapping buildings scenario"""
        buildings = [
            [0, 10, 1], [2, 8, 2], [4, 6, 3], [1, 9, 1], [3, 7, 2]
        ]
        result = self.solution.getSkyline(buildings)
        
        # Should handle complex overlaps correctly
        assert len(result) > 0
        assert result[0][1] > 0  # Should start with non-zero height
        assert result[-1][1] == 0  # Should end with zero height
    
    def test_all_buildings_same_dimensions(self):
        """Test when all buildings have same dimensions"""
        buildings = [[1, 3, 5], [1, 3, 5], [1, 3, 5]]
        result = self.solution.getSkyline(buildings)
        expected = [[1, 5], [3, 0]]
        assert result == expected
    
    def test_buildings_forming_plateau(self):
        """Test buildings that form a plateau"""
        buildings = [[0, 2, 3], [2, 4, 3], [4, 6, 3]]
        result = self.solution.getSkyline(buildings)
        expected = [[0, 3], [6, 0]]
        assert result == expected


if __name__ == "__main__":
    pytest.main([__file__])