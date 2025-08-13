import pytest
import time
from leetcode_problems.search_in_rotated_sorted_array import Solution


class TestHelpers:
    """Helper functions for creating and validating rotated sorted arrays"""
    
    @staticmethod
    def create_rotated_array(sorted_array, rotation_point):
        """Create a rotated array from a sorted array at given rotation point"""
        if not sorted_array or rotation_point == 0:
            return sorted_array[:]
        rotation_point = rotation_point % len(sorted_array)
        return sorted_array[rotation_point:] + sorted_array[:rotation_point]
    
    @staticmethod
    def create_sorted_array(start, end, step=1):
        """Create a sorted array with given range"""
        return list(range(start, end + 1, step))
    
    @staticmethod
    def find_rotation_point(nums):
        """Find the rotation point in a rotated sorted array"""
        if not nums or len(nums) <= 1:
            return 0
        
        for i in range(1, len(nums)):
            if nums[i] < nums[i-1]:
                return i
        return 0
    
    @staticmethod
    def is_rotated_sorted_array(nums):
        """Check if array is a valid rotated sorted array"""
        if not nums:
            return True
        
        rotation_point = TestHelpers.find_rotation_point(nums)
        
        # Check if both parts are sorted
        left_part = nums[:rotation_point] if rotation_point > 0 else []
        right_part = nums[rotation_point:]
        
        # Check left part is sorted
        for i in range(1, len(left_part)):
            if left_part[i] < left_part[i-1]:
                return False
                
        # Check right part is sorted
        for i in range(1, len(right_part)):
            if right_part[i] < right_part[i-1]:
                return False
                
        # Check rotation property: last element of right part <= first element of left part
        if left_part and right_part and right_part[-1] > left_part[0]:
            return False
            
        return True
    
    @staticmethod
    def generate_test_arrays():
        """Generate various test arrays for comprehensive testing"""
        return [
            # No rotation
            ([1, 2, 3, 4, 5], 0),
            ([1, 3, 5, 7, 9], 0),
            
            # Rotated arrays
            ([4, 5, 6, 7, 0, 1, 2], 4),
            ([2, 3, 4, 5, 6, 7, 1], 6),
            ([6, 7, 1, 2, 3, 4, 5], 2),
            
            # Edge cases
            ([], 0),
            ([1], 0),
            ([2, 1], 1),
            ([1, 2], 0),
            
            # Duplicates (if supported)
            ([1, 1, 1, 2, 1], 4),
            ([2, 2, 2, 3, 2], 4),
        ]


class TestSolutionClass:
    """Test the Solution class initialization and structure"""
    
    def test_solution_initialization(self):
        """Test Solution class initialization"""
        solution = Solution()
        assert hasattr(solution, 'search')
        assert callable(solution.search)
    
    def test_solution_multiple_instances(self):
        """Test that multiple Solution instances work independently"""
        solution1 = Solution()
        solution2 = Solution()
        
        # Both should work independently
        result1 = solution1.search([1, 2, 3], 2)
        result2 = solution2.search([1, 2, 3], 2)
        
        assert result1 == result2 == 1


class TestSearchBasicCases:
    """Test basic functionality of search method"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.solution = Solution()
        self.helpers = TestHelpers()
    
    def test_empty_array(self):
        """Test with empty array"""
        assert self.solution.search([], 1) == -1
        assert self.solution.search([], 0) == -1
        assert self.solution.search([], -1) == -1
    
    def test_single_element_found(self):
        """Test single element array where target is found"""
        assert self.solution.search([5], 5) == 0
        assert self.solution.search([0], 0) == 0
        assert self.solution.search([-1], -1) == 0
    
    def test_single_element_not_found(self):
        """Test single element array where target is not found"""
        assert self.solution.search([5], 3) == -1
        assert self.solution.search([0], 1) == -1
        assert self.solution.search([-1], 0) == -1
    
    def test_two_elements_no_rotation(self):
        """Test two element array with no rotation"""
        assert self.solution.search([1, 2], 1) == 0
        assert self.solution.search([1, 2], 2) == 1
        assert self.solution.search([1, 2], 0) == -1
        assert self.solution.search([1, 2], 3) == -1
    
    def test_two_elements_with_rotation(self):
        """Test two element array with rotation"""
        assert self.solution.search([2, 1], 1) == 1
        assert self.solution.search([2, 1], 2) == 0
        assert self.solution.search([2, 1], 0) == -1
        assert self.solution.search([2, 1], 3) == -1
    
    def test_sorted_array_no_rotation(self):
        """Test normal sorted array (no rotation)"""
        nums = [1, 2, 3, 4, 5, 6, 7]
        
        # Test all elements
        for i, target in enumerate(nums):
            assert self.solution.search(nums, target) == i
        
        # Test elements not in array
        assert self.solution.search(nums, 0) == -1
        assert self.solution.search(nums, 8) == -1
        assert self.solution.search(nums, -1) == -1


class TestSearchRotatedArrays:
    """Test search in various rotated arrays"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.solution = Solution()
        self.helpers = TestHelpers()
    
    def test_leetcode_example_1(self):
        """Test LeetCode example 1: [4,5,6,7,0,1,2], target = 0"""
        nums = [4, 5, 6, 7, 0, 1, 2]
        assert self.solution.search(nums, 0) == 4
    
    def test_leetcode_example_2(self):
        """Test LeetCode example 2: [4,5,6,7,0,1,2], target = 3"""
        nums = [4, 5, 6, 7, 0, 1, 2]
        assert self.solution.search(nums, 3) == -1
    
    def test_leetcode_example_3(self):
        """Test LeetCode example 3: [1], target = 0"""
        nums = [1]
        assert self.solution.search(nums, 0) == -1
    
    def test_rotation_at_beginning(self):
        """Test array rotated at the beginning (essentially no rotation)"""
        nums = [1, 2, 3, 4, 5]
        for i, target in enumerate(nums):
            assert self.solution.search(nums, target) == i
    
    def test_rotation_at_middle(self):
        """Test array rotated at middle"""
        nums = [4, 5, 6, 7, 1, 2, 3]  # Rotated at index 4
        expected_positions = {4: 0, 5: 1, 6: 2, 7: 3, 1: 4, 2: 5, 3: 6}
        
        for target, expected_idx in expected_positions.items():
            assert self.solution.search(nums, target) == expected_idx
    
    def test_rotation_at_end(self):
        """Test array rotated at end (one position)"""
        nums = [2, 3, 4, 5, 1]  # Rotated at index 4
        expected_positions = {2: 0, 3: 1, 4: 2, 5: 3, 1: 4}
        
        for target, expected_idx in expected_positions.items():
            assert self.solution.search(nums, target) == expected_idx
    
    def test_multiple_rotation_points(self):
        """Test arrays with different rotation points"""
        original = [1, 2, 3, 4, 5, 6, 7]
        
        for rotation in range(len(original)):
            rotated = self.helpers.create_rotated_array(original, rotation)
            
            for target in original:
                result = self.solution.search(rotated, target)
                assert result != -1, f"Target {target} not found in {rotated}"
                assert rotated[result] == target
    
    def test_large_rotation_values(self):
        """Test with large rotation values"""
        nums = [6, 7, 8, 9, 10, 1, 2, 3, 4, 5]
        
        # Test elements in both halves
        assert self.solution.search(nums, 6) == 0  # First element
        assert self.solution.search(nums, 10) == 4  # Last of first half
        assert self.solution.search(nums, 1) == 5  # First of second half
        assert self.solution.search(nums, 5) == 9  # Last element


class TestSearchEdgeCases:
    """Test edge cases and boundary conditions"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.solution = Solution()
        self.helpers = TestHelpers()
    
    def test_duplicate_elements(self):
        """Test arrays with duplicate elements"""
        # Note: This algorithm may not handle duplicates optimally
        nums = [1, 1, 1, 2, 1]
        result = self.solution.search(nums, 2)
        assert result == 3 or nums[result] == 2  # Should find 2 somewhere
        
        nums = [2, 2, 2, 3, 2]
        result = self.solution.search(nums, 3)
        assert result == 3 or nums[result] == 3  # Should find 3 somewhere
    
    def test_all_same_elements(self):
        """Test arrays where all elements are the same"""
        nums = [1, 1, 1, 1, 1]
        assert self.solution.search(nums, 1) != -1  # Should find 1
        assert self.solution.search(nums, 2) == -1  # Should not find 2
    
    def test_negative_numbers(self):
        """Test arrays with negative numbers"""
        nums = [-1, 0, 1, 2, -4, -3, -2]  # Rotated at index 4
        
        # Test finding negative numbers
        assert self.solution.search(nums, -1) == 0
        assert self.solution.search(nums, -4) == 4
        assert self.solution.search(nums, -2) == 6
        
        # Test finding positive numbers
        assert self.solution.search(nums, 0) == 1
        assert self.solution.search(nums, 2) == 3
    
    def test_large_numbers(self):
        """Test arrays with large numbers"""
        nums = [100000, 200000, 300000, 10000, 20000, 30000]
        
        assert self.solution.search(nums, 100000) == 0
        assert self.solution.search(nums, 300000) == 2
        assert self.solution.search(nums, 10000) == 3
        assert self.solution.search(nums, 30000) == 5
        assert self.solution.search(nums, 400000) == -1
    
    def test_zero_in_array(self):
        """Test arrays containing zero"""
        nums = [3, 4, 5, 0, 1, 2]
        assert self.solution.search(nums, 0) == 3
        
        nums = [0, 1, 2, 3, 4, 5]
        assert self.solution.search(nums, 0) == 0
        
        nums = [1, 2, 3, 4, 5, 0]
        assert self.solution.search(nums, 0) == 5
    
    def test_target_at_boundaries(self):
        """Test when target is at array boundaries"""
        nums = [4, 5, 6, 7, 0, 1, 2]
        
        # Test first element
        assert self.solution.search(nums, 4) == 0
        
        # Test last element
        assert self.solution.search(nums, 2) == 6
        
        # Test rotation point
        assert self.solution.search(nums, 0) == 4
        assert self.solution.search(nums, 7) == 3  # Element before rotation
    
    def test_target_not_in_array(self):
        """Test various targets not in array"""
        nums = [4, 5, 6, 7, 0, 1, 2]
        
        not_found_targets = [3, 8, -1, 10, 99]
        for target in not_found_targets:
            assert self.solution.search(nums, target) == -1


class TestSearchAlgorithmBehavior:
    """Test specific algorithm behavior and logic paths"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.solution = Solution()
        self.helpers = TestHelpers()
    
    def test_left_half_sorted_target_in_range(self):
        """Test when left half is sorted and target is in range"""
        nums = [4, 5, 6, 7, 0, 1, 2]
        
        # Left half [4,5,6,7] is sorted, target in range
        assert self.solution.search(nums, 5) == 1
        assert self.solution.search(nums, 6) == 2
    
    def test_left_half_sorted_target_out_of_range(self):
        """Test when left half is sorted but target is out of range"""
        nums = [4, 5, 6, 7, 0, 1, 2]
        
        # Left half [4,5,6,7] is sorted, but target in right half
        assert self.solution.search(nums, 0) == 4
        assert self.solution.search(nums, 1) == 5
    
    def test_right_half_sorted_target_in_range(self):
        """Test when right half is sorted and target is in range"""
        nums = [6, 7, 0, 1, 2, 3, 4]
        
        # When mid is in left unsorted part, right half becomes the focus
        assert self.solution.search(nums, 2) == 4
        assert self.solution.search(nums, 3) == 5
    
    def test_right_half_sorted_target_out_of_range(self):
        """Test when right half is sorted but target is out of range"""
        nums = [6, 7, 0, 1, 2, 3, 4]
        
        # Target in left half when right half is sorted
        assert self.solution.search(nums, 6) == 0
        assert self.solution.search(nums, 7) == 1
    
    def test_target_at_mid_position(self):
        """Test when target is found at mid position"""
        nums = [4, 5, 6, 7, 0, 1, 2]
        # Mid position would be index 3 (value 7)
        assert self.solution.search(nums, 7) == 3
        
        nums = [1, 2, 3, 4, 5]
        # Mid position would be index 2 (value 3)
        assert self.solution.search(nums, 3) == 2
    
    def test_binary_search_convergence(self):
        """Test that binary search properly converges"""
        nums = list(range(100, 110)) + list(range(90, 100))  # [100,101,...,109,90,91,...,99]
        
        # Test elements that require multiple iterations to find
        assert self.solution.search(nums, 109) == 9
        assert self.solution.search(nums, 90) == 10
        assert self.solution.search(nums, 99) == 19


class TestPerformanceConsiderations:
    """Test performance aspects of the search algorithm"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.solution = Solution()
        self.helpers = TestHelpers()
    
    def test_small_arrays_performance(self):
        """Test performance on small arrays"""
        test_arrays = [
            [1, 2],
            [2, 1],
            [1, 2, 3],
            [3, 1, 2],
            [2, 3, 1],
        ]
        
        for nums in test_arrays:
            for target in nums:
                start_time = time.time()
                result = self.solution.search(nums, target)
                execution_time = time.time() - start_time
                
                assert result != -1
                assert execution_time < 0.01, f"Too slow for small array: {execution_time}s"
    
    def test_medium_arrays_performance(self):
        """Test performance on medium-sized arrays"""
        # Create array of size 100
        original = list(range(100))
        nums = self.helpers.create_rotated_array(original, 50)
        
        start_time = time.time()
        result = self.solution.search(nums, 75)
        execution_time = time.time() - start_time
        
        assert result != -1
        assert execution_time < 0.1, f"Too slow for medium array: {execution_time}s"
    
    def test_large_arrays_performance(self):
        """Test performance on large arrays"""
        # Create array of size 1000
        original = list(range(1000))
        nums = self.helpers.create_rotated_array(original, 500)
        
        start_time = time.time()
        result = self.solution.search(nums, 750)
        execution_time = time.time() - start_time
        
        assert result != -1
        assert execution_time < 0.5, f"Too slow for large array: {execution_time}s"
    
    def test_worst_case_performance(self):
        """Test worst-case performance scenarios"""
        # Large array where target is at the end
        original = list(range(1000))
        nums = self.helpers.create_rotated_array(original, 1)
        
        start_time = time.time()
        result = self.solution.search(nums, 0)  # Target at end
        execution_time = time.time() - start_time
        
        assert result != -1
        assert execution_time < 1.0, f"Too slow for worst case: {execution_time}s"
    
    def test_not_found_performance(self):
        """Test performance when target is not found"""
        nums = list(range(0, 1000, 2))  # Even numbers only
        rotated = self.helpers.create_rotated_array(nums, 250)
        
        start_time = time.time()
        result = self.solution.search(rotated, 501)  # Odd number (not in array)
        execution_time = time.time() - start_time
        
        assert result == -1
        assert execution_time < 1.0, f"Too slow for not found case: {execution_time}s"


class TestErrorHandlingAndValidation:
    """Test error handling and input validation"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.solution = Solution()
        self.helpers = TestHelpers()
    
    def test_none_array(self):
        """Test behavior with None array"""
        result = self.solution.search(None, 1)
        assert result == -1
    
    def test_non_list_inputs(self):
        """Test behavior with non-list inputs"""
        with pytest.raises((TypeError, AttributeError)):
            self.solution.search("not a list", 1)
        
        with pytest.raises((TypeError, AttributeError)):
            self.solution.search(123, 1)
    
    def test_non_numeric_elements(self):
        """Test behavior with non-numeric elements"""
        # This depends on the implementation - should work with comparable elements
        try:
            result = self.solution.search(["a", "b", "c"], "b")
            assert isinstance(result, int)
        except TypeError:
            # If implementation doesn't support non-numeric, that's acceptable
            pass
    
    def test_float_elements(self):
        """Test with float elements"""
        nums = [1.5, 2.5, 3.5, 0.5, 1.0]
        
        try:
            result = self.solution.search(nums, 2.5)
            assert result == 1
        except (TypeError, ValueError):
            # If implementation doesn't support floats, that's acceptable
            pass
    
    def test_very_large_arrays(self):
        """Test with very large arrays (stress test)"""
        # Create a large array
        original = list(range(10000))
        nums = self.helpers.create_rotated_array(original, 5000)
        
        # Should complete without error, even if it takes time
        result = self.solution.search(nums, 7500)
        assert result != -1


class TestPythonCompatibility:
    """Test Python 2/3 compatibility issues"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.solution = Solution()
        self.helpers = TestHelpers()
    
    def test_integer_division_behavior(self):
        """Test that integer division works correctly"""
        # This tests the potential issue with line 12: mid = (left + right) / 2
        nums = [4, 5, 6, 7, 0, 1, 2]
        
        # This should work regardless of Python 2/3 division behavior
        result = self.solution.search(nums, 0)
        assert result == 4
        
        # Test with odd-length array
        nums = [3, 4, 5, 1, 2]
        result = self.solution.search(nums, 1)
        assert result == 3
    
    def test_large_indices_division(self):
        """Test integer division with large indices"""
        # Create array where left + right might cause division issues
        large_array = list(range(1000))
        rotated = self.helpers.create_rotated_array(large_array, 500)
        
        # This should work correctly
        result = self.solution.search(rotated, 750)
        assert result != -1


class TestArrayValidation:
    """Test validation of rotated sorted array properties"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.solution = Solution()
        self.helpers = TestHelpers()
    
    def test_helper_rotation_detection(self):
        """Test helper function for detecting rotation points"""
        test_cases = [
            ([1, 2, 3, 4, 5], 0),
            ([4, 5, 1, 2, 3], 2),
            ([3, 4, 5, 1, 2], 3),
            ([2, 3, 4, 5, 1], 4),
        ]
        
        for nums, expected_rotation in test_cases:
            actual_rotation = self.helpers.find_rotation_point(nums)
            assert actual_rotation == expected_rotation, f"Wrong rotation point for {nums}"
    
    def test_helper_array_validation(self):
        """Test helper function for validating rotated sorted arrays"""
        valid_arrays = [
            [1, 2, 3, 4, 5],
            [4, 5, 1, 2, 3],
            [3, 1, 2],
            [2, 1],
            [1],
            [],
        ]
        
        for nums in valid_arrays:
            assert self.helpers.is_rotated_sorted_array(nums), f"Should be valid: {nums}"
        
        invalid_arrays = [
            [1, 3, 2, 4],  # Not sorted
            [1, 2, 4, 3, 5],  # Not sorted
        ]
        
        for nums in invalid_arrays:
            assert not self.helpers.is_rotated_sorted_array(nums), f"Should be invalid: {nums}"
    
    def test_generated_arrays_validity(self):
        """Test that generated test arrays are valid"""
        test_arrays = self.helpers.generate_test_arrays()
        
        for nums, expected_rotation in test_arrays:
            if nums:  # Skip empty array
                assert self.helpers.is_rotated_sorted_array(nums), f"Generated invalid array: {nums}"
                actual_rotation = self.helpers.find_rotation_point(nums)
                assert actual_rotation == expected_rotation, f"Wrong rotation point for {nums}"


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v", "--tb=short"]) 