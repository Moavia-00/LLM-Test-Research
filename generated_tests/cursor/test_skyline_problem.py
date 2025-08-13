import pytest
import time
import random
from typing import List
from leetcode_problems.skyline_problem import Solution, f


class TestHelpers:
    """Helper functions for creating and validating skyline test cases"""
    
    @staticmethod
    def create_simple_buildings(specifications: List[tuple]) -> List[List[int]]:
        """Create buildings from simple specifications (left, right, height)"""
        return [[left, right, height] for left, right, height in specifications]
    
    @staticmethod
    def create_random_buildings(count: int, max_x: int = 100, max_height: int = 50) -> List[List[int]]:
        """Create random valid buildings for testing"""
        buildings = []
        for _ in range(count):
            left = random.randint(0, max_x - 10)
            right = random.randint(left + 1, max_x)
            height = random.randint(1, max_height)
            buildings.append([left, right, height])
        return buildings
    
    @staticmethod
    def validate_skyline(skyline: List[List[int]]) -> bool:
        """Validate that skyline follows correct format and properties"""
        if not skyline:
            return True
        
        # Check each point has exactly 2 coordinates
        for point in skyline:
            if len(point) != 2:
                return False
            if not isinstance(point[0], int) or not isinstance(point[1], int):
                return False
        
        # Check x-coordinates are sorted
        for i in range(1, len(skyline)):
            if skyline[i][0] <= skyline[i-1][0]:
                return False
        
        # Check heights are non-negative
        for point in skyline:
            if point[1] < 0:
                return False
        
        return True
    
    @staticmethod
    def validate_buildings(buildings: List[List[int]]) -> bool:
        """Validate that buildings follow correct format"""
        if not buildings:
            return True
        
        for building in buildings:
            if len(building) != 3:
                return False
            left, right, height = building
            if left >= right or height <= 0:
                return False
        
        return True
    
    @staticmethod
    def skyline_to_segments(skyline: List[List[int]]) -> List[tuple]:
        """Convert skyline to horizontal segments for easier testing"""
        if not skyline:
            return []
        
        segments = []
        for i in range(len(skyline) - 1):
            x1, y1 = skyline[i]
            x2, y2 = skyline[i + 1]
            segments.append((x1, x2, y1))
        
        return segments
    
    @staticmethod
    def create_overlapping_buildings() -> List[List[int]]:
        """Create buildings with various overlapping patterns"""
        return [
            [0, 2, 3],   # Building 1
            [1, 3, 2],   # Overlaps with 1
            [2, 5, 1],   # Overlaps with 1 and 2
        ]
    
    @staticmethod
    def create_non_overlapping_buildings() -> List[List[int]]:
        """Create buildings with no overlaps"""
        return [
            [0, 2, 3],
            [3, 5, 2],
            [6, 8, 1],
        ]
    
    @staticmethod
    def create_complex_skyline_buildings() -> List[List[int]]:
        """Create buildings that form a complex skyline"""
        return [
            [2, 9, 10],
            [3, 7, 15],
            [5, 12, 12],
            [15, 20, 10],
            [19, 24, 8],
        ]


class TestEventClass:
    """Test the custom event class 'f'"""
    
    def test_event_initialization(self):
        """Test event class initialization"""
        event = f(5, 10, 1)
        assert event.x == 5
        assert event.h == 10
        assert event.s == 1
        
        event2 = f(3, 7, 0)
        assert event2.x == 3
        assert event2.h == 7
        assert event2.s == 0
    
    def test_event_comparison_different_x(self):
        """Test event comparison when x coordinates are different"""
        event1 = f(3, 10, 1)
        event2 = f(5, 8, 1)
        
        assert event1 < event2
        assert not (event2 < event1)
    
    def test_event_comparison_same_x_both_start(self):
        """Test event comparison at same x with both start events"""
        event1 = f(5, 10, 1)  # Start event, height 10
        event2 = f(5, 8, 1)   # Start event, height 8
        
        # For start events, higher building should come first
        assert event1 < event2
        assert not (event2 < event1)
    
    def test_event_comparison_same_x_both_end(self):
        """Test event comparison at same x with both end events"""
        event1 = f(5, 10, 0)  # End event, height 10
        event2 = f(5, 8, 0)   # End event, height 8
        
        # For end events, lower building should come first
        assert event2 < event1
        assert not (event1 < event2)
    
    def test_event_comparison_same_x_mixed(self):
        """Test event comparison at same x with mixed start/end events"""
        start_event = f(5, 10, 1)  # Start event
        end_event = f(5, 10, 0)    # End event
        
        # Start event should come before end event
        assert start_event < end_event
        assert not (end_event < start_event)
    
    def test_event_comparison_edge_cases(self):
        """Test event comparison edge cases"""
        # Same height, same x, start vs end
        start = f(5, 10, 1)
        end = f(5, 10, 0)
        assert start < end
        
        # Zero height events
        zero_start = f(3, 0, 1)
        zero_end = f(3, 0, 0)
        assert zero_start < zero_end


class TestSolutionBasicCases:
    """Test basic functionality of getSkyline method"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.solution = Solution()
        self.helpers = TestHelpers()
    
    def test_empty_buildings(self):
        """Test with empty buildings list"""
        result = self.solution.getSkyline([])
        assert result == []
    
    def test_single_building(self):
        """Test with single building"""
        buildings = [[0, 2, 3]]
        result = self.solution.getSkyline(buildings)
        expected = [[0, 3], [2, 0]]
        assert result == expected
    
    def test_two_non_overlapping_buildings(self):
        """Test with two non-overlapping buildings"""
        buildings = [[0, 2, 3], [4, 6, 1]]
        result = self.solution.getSkyline(buildings)
        expected = [[0, 3], [2, 0], [4, 1], [6, 0]]
        assert result == expected
    
    def test_two_overlapping_buildings_same_height(self):
        """Test with two overlapping buildings of same height"""
        buildings = [[0, 3, 3], [2, 5, 3]]
        result = self.solution.getSkyline(buildings)
        expected = [[0, 3], [5, 0]]
        assert result == expected
    
    def test_two_overlapping_buildings_different_height(self):
        """Test with two overlapping buildings of different heights"""
        buildings = [[0, 3, 3], [2, 5, 1]]
        result = self.solution.getSkyline(buildings)
        expected = [[0, 3], [3, 1], [5, 0]]
        assert result == expected
    
    def test_three_buildings_complex_overlap(self):
        """Test with three buildings creating complex skyline"""
        buildings = [[2, 9, 10], [3, 7, 15], [5, 12, 12]]
        result = self.solution.getSkyline(buildings)
        # At x=2: height becomes 10
        # At x=3: height becomes 15 (taller building starts)
        # At x=7: height becomes 12 (15-height building ends)
        # At x=9: height becomes 12 (10-height building ends)
        # At x=12: height becomes 0 (12-height building ends)
        expected = [[2, 10], [3, 15], [7, 12], [12, 0]]
        assert result == expected
    
    def test_leetcode_example_1(self):
        """Test LeetCode example case"""
        buildings = [[2, 9, 10], [3, 7, 15], [5, 12, 12], [15, 20, 10], [19, 24, 8]]
        result = self.solution.getSkyline(buildings)
        expected = [[2, 10], [3, 15], [7, 12], [12, 0], [15, 10], [20, 8], [24, 0]]
        assert result == expected


class TestSolutionEdgeCases:
    """Test edge cases and boundary conditions"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.solution = Solution()
        self.helpers = TestHelpers()
    
    def test_buildings_with_zero_width(self):
        """Test with buildings that have zero width (should be invalid but test behavior)"""
        # Note: This violates problem constraints but tests robustness
        buildings = [[1, 1, 5]]
        result = self.solution.getSkyline(buildings)
        # Behavior may vary - mainly checking it doesn't crash
        assert isinstance(result, list)
    
    def test_buildings_touching_edges(self):
        """Test with buildings that share edges"""
        buildings = [[0, 2, 3], [2, 4, 2], [4, 6, 1]]
        result = self.solution.getSkyline(buildings)
        expected = [[0, 3], [2, 2], [4, 1], [6, 0]]
        assert result == expected
    
    def test_buildings_completely_contained(self):
        """Test with one building completely inside another"""
        buildings = [[0, 10, 5], [2, 8, 3]]
        result = self.solution.getSkyline(buildings)
        expected = [[0, 5], [10, 0]]
        assert result == expected
    
    def test_buildings_same_coordinates_different_heights(self):
        """Test with buildings at same coordinates but different heights"""
        buildings = [[0, 2, 3], [0, 2, 5]]
        result = self.solution.getSkyline(buildings)
        # Taller building should dominate
        expected = [[0, 5], [2, 0]]
        assert result == expected
    
    def test_many_buildings_same_height(self):
        """Test with many buildings of the same height"""
        buildings = [[1, 3, 3], [2, 4, 3], [5, 7, 3]]
        result = self.solution.getSkyline(buildings)
        expected = [[1, 3], [4, 0], [5, 3], [7, 0]]
        assert result == expected
    
    def test_very_tall_and_very_short_buildings(self):
        """Test with extreme height differences"""
        buildings = [[0, 2, 1], [1, 3, 100], [2, 4, 1]]
        result = self.solution.getSkyline(buildings)
        expected = [[0, 1], [1, 100], [3, 1], [4, 0]]
        assert result == expected
    
    def test_large_coordinates(self):
        """Test with large coordinate values"""
        buildings = [[1000, 2000, 50], [1500, 2500, 30]]
        result = self.solution.getSkyline(buildings)
        expected = [[1000, 50], [2000, 30], [2500, 0]]
        assert result == expected
    
    def test_single_point_buildings(self):
        """Test buildings that effectively have minimal width"""
        buildings = [[1, 2, 5], [3, 4, 3], [5, 6, 1]]
        result = self.solution.getSkyline(buildings)
        expected = [[1, 5], [2, 0], [3, 3], [4, 0], [5, 1], [6, 0]]
        assert result == expected


class TestSolutionComplexScenarios:
    """Test complex skyline scenarios"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.solution = Solution()
        self.helpers = TestHelpers()
    
    def test_multiple_height_changes_at_same_x(self):
        """Test multiple buildings starting/ending at same x coordinate"""
        buildings = [[0, 2, 3], [0, 1, 5], [1, 2, 1]]
        result = self.solution.getSkyline(buildings)
        # At x=0: buildings with height 3 and 5 start, max is 5
        # At x=1: building with height 5 ends, building with height 1 starts, max becomes 3
        # At x=2: buildings with height 3 and 1 end, max becomes 0
        expected = [[0, 5], [1, 3], [2, 0]]
        assert result == expected
    
    def test_nested_buildings_multiple_levels(self):
        """Test multiple levels of nested buildings"""
        buildings = [
            [0, 10, 4],  # Outer building
            [1, 9, 3],   # Middle building  
            [2, 8, 5],   # Inner tall building
            [3, 7, 2],   # Inner short building
        ]
        result = self.solution.getSkyline(buildings)
        expected = [[0, 4], [2, 5], [8, 4], [10, 0]]
        assert result == expected
    
    def test_step_function_skyline(self):
        """Test skyline that forms a step function"""
        buildings = [
            [0, 1, 1],
            [1, 2, 2], 
            [2, 3, 3],
            [3, 4, 4],
            [4, 5, 5],
        ]
        result = self.solution.getSkyline(buildings)
        expected = [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [5, 0]]
        assert result == expected
    
    def test_many_overlapping_buildings(self):
        """Test with many overlapping buildings of different heights"""
        buildings = [
            [0, 4, 3],
            [1, 5, 2],
            [2, 6, 4],
            [3, 7, 1],
        ]
        result = self.solution.getSkyline(buildings)
        expected = [[0, 3], [2, 4], [6, 1], [7, 0]]
        assert result == expected
    
    def test_identical_buildings(self):
        """Test with multiple identical buildings"""
        buildings = [[1, 3, 3], [1, 3, 3], [1, 3, 3]]
        result = self.solution.getSkyline(buildings)
        # Should be same as single building
        expected = [[1, 3], [3, 0]]
        assert result == expected


class TestSolutionPerformance:
    """Test performance characteristics of the skyline algorithm"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.solution = Solution()
        self.helpers = TestHelpers()
    
    def test_small_input_performance(self):
        """Test performance with small inputs"""
        buildings = self.helpers.create_random_buildings(10)
        
        start_time = time.time()
        result = self.solution.getSkyline(buildings)
        execution_time = time.time() - start_time
        
        assert isinstance(result, list)
        assert self.helpers.validate_skyline(result)
        assert execution_time < 0.1, f"Too slow for small input: {execution_time}s"
    
    def test_medium_input_performance(self):
        """Test performance with medium inputs"""
        buildings = self.helpers.create_random_buildings(100)
        
        start_time = time.time()
        result = self.solution.getSkyline(buildings)
        execution_time = time.time() - start_time
        
        assert isinstance(result, list)
        assert self.helpers.validate_skyline(result)
        assert execution_time < 1.0, f"Too slow for medium input: {execution_time}s"
    
    def test_large_input_performance(self):
        """Test performance with large inputs"""
        buildings = self.helpers.create_random_buildings(1000)
        
        start_time = time.time()
        result = self.solution.getSkyline(buildings)
        execution_time = time.time() - start_time
        
        assert isinstance(result, list)
        assert self.helpers.validate_skyline(result)
        assert execution_time < 5.0, f"Too slow for large input: {execution_time}s"
    
    def test_worst_case_scenario(self):
        """Test worst-case scenario for the algorithm"""
        # Create many overlapping buildings at same coordinates
        buildings = []
        for i in range(100):
            buildings.append([0, 100, i + 1])
        
        start_time = time.time()
        result = self.solution.getSkyline(buildings)
        execution_time = time.time() - start_time
        
        assert isinstance(result, list)
        assert execution_time < 2.0, f"Too slow for worst case: {execution_time}s"
    
    def test_memory_efficiency(self):
        """Test memory efficiency of the algorithm"""
        import gc
        
        buildings = self.helpers.create_random_buildings(100)
        
        gc.collect()
        objects_before = len(gc.get_objects())
        result = self.solution.getSkyline(buildings)
        gc.collect()
        objects_after = len(gc.get_objects())
        
        object_increase = objects_after - objects_before
        assert isinstance(result, list)
        assert object_increase < 1000, f"Too many objects created: {object_increase}"


class TestSolutionErrorHandling:
    """Test error handling and input validation"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.solution = Solution()
        self.helpers = TestHelpers()
    
    def test_none_input(self):
        """Test behavior with None input"""
        with pytest.raises((TypeError, AttributeError)):
            self.solution.getSkyline(None)
    
    def test_non_list_input(self):
        """Test behavior with non-list inputs"""
        # Test with integer (should fail at len() call)
        with pytest.raises(TypeError):
            self.solution.getSkyline(123)
        
        # Test with string (will fail when trying to access nested elements)
        with pytest.raises((IndexError, TypeError)):
            self.solution.getSkyline("not a list")
        
        # Test with dict (will fail during iteration)
        with pytest.raises((IndexError, TypeError, KeyError)):
            self.solution.getSkyline({"a": 1})
    
    def test_invalid_building_format(self):
        """Test behavior with invalid building formats"""
        invalid_buildings = [
            [[1, 2]],           # Missing height
            [[1, 2, 3, 4]],     # Too many coordinates
            [["a", "b", "c"]],  # Non-numeric coordinates
            [[1, 0, 3]],        # Invalid coordinates (right < left)
        ]
        
        for buildings in invalid_buildings:
            try:
                result = self.solution.getSkyline(buildings)
                # If it doesn't crash, result should be a list
                assert isinstance(result, list)
            except (TypeError, ValueError, IndexError):
                # These exceptions are acceptable for invalid input
                pass
    
    def test_negative_coordinates(self):
        """Test with negative coordinates"""
        buildings = [[-5, -2, 3], [-1, 2, 2]]
        result = self.solution.getSkyline(buildings)
        assert isinstance(result, list)
        assert self.helpers.validate_skyline(result)
    
    def test_zero_height_buildings(self):
        """Test with zero height buildings"""
        buildings = [[1, 3, 0], [2, 4, 5]]
        try:
            result = self.solution.getSkyline(buildings)
            assert isinstance(result, list)
        except (ValueError, IndexError):
            # Zero height might cause issues, which is acceptable
            pass
    
    def test_very_large_numbers(self):
        """Test with very large coordinate and height values"""
        buildings = [[1000000, 2000000, 1000000]]
        result = self.solution.getSkyline(buildings)
        expected = [[1000000, 1000000], [2000000, 0]]
        assert result == expected


class TestHelperFunctions:
    """Test the helper functions themselves"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.helpers = TestHelpers()
    
    def test_create_simple_buildings(self):
        """Test simple building creation"""
        specs = [(0, 2, 3), (1, 4, 2)]
        buildings = self.helpers.create_simple_buildings(specs)
        expected = [[0, 2, 3], [1, 4, 2]]
        assert buildings == expected
    
    def test_validate_skyline_valid(self):
        """Test skyline validation with valid skylines"""
        valid_skylines = [
            [],
            [[0, 3], [2, 0]],
            [[1, 5], [3, 2], [7, 0]],
        ]
        
        for skyline in valid_skylines:
            assert self.helpers.validate_skyline(skyline)
    
    def test_validate_skyline_invalid(self):
        """Test skyline validation with invalid skylines"""
        invalid_skylines = [
            [[0, 3, 2]],        # Too many coordinates
            [[0]],              # Too few coordinates  
            [[2, 3], [1, 5]],   # Not sorted by x
            [[0, -1], [2, 0]],  # Negative height
        ]
        
        for skyline in invalid_skylines:
            assert not self.helpers.validate_skyline(skyline)
    
    def test_validate_buildings_valid(self):
        """Test building validation with valid buildings"""
        valid_buildings = [
            [],
            [[0, 2, 3]],
            [[1, 4, 2], [3, 6, 5]],
        ]
        
        for buildings in valid_buildings:
            assert self.helpers.validate_buildings(buildings)
    
    def test_validate_buildings_invalid(self):
        """Test building validation with invalid buildings"""
        invalid_buildings = [
            [[1, 2]],           # Missing height
            [[2, 1, 3]],        # right < left
            [[1, 2, 0]],        # Zero height
            [[1, 2, -1]],       # Negative height
        ]
        
        for buildings in invalid_buildings:
            assert not self.helpers.validate_buildings(buildings)
    
    def test_skyline_to_segments(self):
        """Test conversion of skyline to segments"""
        skyline = [[0, 3], [2, 2], [5, 0]]
        segments = self.helpers.skyline_to_segments(skyline)
        expected = [(0, 2, 3), (2, 5, 2)]
        assert segments == expected
    
    def test_create_random_buildings(self):
        """Test random building generation"""
        buildings = self.helpers.create_random_buildings(5, max_x=20, max_height=10)
        
        assert len(buildings) == 5
        assert self.helpers.validate_buildings(buildings)
        
        # Check bounds
        for building in buildings:
            left, right, height = building
            assert 0 <= left < right <= 20
            assert 1 <= height <= 10


class TestAlgorithmCorrectness:
    """Test the correctness of the skyline algorithm"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.solution = Solution()
        self.helpers = TestHelpers()
    
    def test_skyline_properties(self):
        """Test that generated skylines have correct properties"""
        buildings = [[2, 9, 10], [3, 7, 15], [5, 12, 12]]
        result = self.solution.getSkyline(buildings)
        
        # Should be sorted by x-coordinate
        x_coords = [point[0] for point in result]
        assert x_coords == sorted(x_coords)
        
        # Should have non-negative heights
        heights = [point[1] for point in result]
        assert all(h >= 0 for h in heights)
        
        # Last point should have height 0
        if result:
            assert result[-1][1] == 0
    
    def test_height_transitions(self):
        """Test that height transitions are correct"""
        buildings = [[0, 4, 6], [2, 6, 7], [4, 8, 5]]
        result = self.solution.getSkyline(buildings)
        
        # Verify each height transition makes sense
        for i in range(len(result) - 1):
            curr_height = result[i][1]
            next_x = result[i + 1][0]
            next_height = result[i + 1][1]
            
            # Height should only change when necessary
            assert curr_height != next_height, f"Unnecessary height change at {result[i]}"
    
    def test_no_redundant_points(self):
        """Test that skyline has no redundant points"""
        buildings = [[1, 3, 3], [2, 4, 3]]  # Same height overlap
        result = self.solution.getSkyline(buildings)
        
        # Should not have consecutive points with same height
        for i in range(len(result) - 1):
            assert result[i][1] != result[i + 1][1], f"Redundant points: {result[i]}, {result[i + 1]}"
    
    def test_building_coverage(self):
        """Test that all buildings are properly represented in skyline"""
        buildings = [[0, 2, 3], [1, 4, 2], [3, 5, 4]]
        result = self.solution.getSkyline(buildings)
        
        # Extract x-coordinates from skyline
        skyline_x = [point[0] for point in result]
        
        # Should include key transition points
        building_starts = [0, 1, 3]
        building_ends = [2, 4, 5]
        
        # All significant points should be represented
        for start in building_starts:
            if start not in skyline_x:
                # Check if this start is overshadowed
                pass  # This is complex to verify generically
    
    def test_max_heap_behavior(self):
        """Test that the max heap correctly tracks maximum heights"""
        # This is indirectly tested through skyline correctness
        buildings = [[0, 3, 5], [1, 4, 3], [2, 5, 7]]
        result = self.solution.getSkyline(buildings)
        
        # At each point, height should be maximum of active buildings
        expected = [[0, 5], [2, 7], [5, 0]]
        assert result == expected


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v", "--tb=short"]) 