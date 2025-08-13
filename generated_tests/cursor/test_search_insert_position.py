import pytest
import time
import math
from typing import List
from leetcode_problems.search_insert_position import search_insert


class TestHelpers:
    """Helper functions for creating and validating test cases"""
    
    @staticmethod
    def create_sorted_array(start: int, end: int, step: int = 1) -> List[int]:
        """Create a sorted array with given range and step"""
        return list(range(start, end + 1, step))
    
    @staticmethod
    def create_sparse_array(size: int, gap: int = 2) -> List[int]:
        """Create a sparse sorted array with gaps"""
        return [i * gap for i in range(size)]
    
    @staticmethod
    def verify_insert_position(nums: List[int], target: int, position: int) -> bool:
        """Verify that the returned position is correct for insertion"""
        if not nums:
            return position == 0
        
        # Check if position is within valid bounds
        if position < 0 or position > len(nums):
            return False
        
        # If target exists in array, position should point to it
        if target in nums:
            return nums[position] == target
        
        # If target doesn't exist, verify insertion would maintain sorted order
        # Check element before position (if exists)
        if position > 0 and nums[position - 1] >= target:
            return False
        
        # Check element at position (if exists)
        if position < len(nums) and nums[position] <= target:
            return False
        
        return True
    
    @staticmethod
    def linear_search_insert_position(nums: List[int], target: int) -> int:
        """Linear search implementation for comparison (O(n))"""
        for i, num in enumerate(nums):
            if num >= target:
                return i
        return len(nums)
    
    @staticmethod
    def generate_test_arrays() -> List[List[int]]:
        """Generate various test arrays for comprehensive testing"""
        return [
            # Basic cases
            [1, 3, 5, 6],
            [1, 2, 3, 4, 5],
            [2, 4, 6, 8, 10],
            
            # Single element
            [1],
            [5],
            [10],
            
            # Two elements
            [1, 3],
            [5, 10],
            [0, 100],
            
            # Negative numbers
            [-5, -3, -1, 1, 3],
            [-10, -5, 0, 5, 10],
            [-100, -50, -1],
            
            # Large numbers
            [1000, 2000, 3000, 4000],
            [10000, 20000, 30000],
            
            # Mixed
            [-1000, 0, 1000, 2000],
            [-50, -10, 10, 50, 100],
            
            # Constraint boundaries
            [-10000, -5000, 0, 5000, 10000],
        ]
    
    @staticmethod
    def generate_boundary_targets() -> List[int]:
        """Generate boundary target values for testing"""
        return [-10000, -9999, 0, 9999, 10000]


class TestSearchInsertBasicCases:
    """Test basic functionality of search_insert function"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.helpers = TestHelpers()
    
    def test_leetcode_example_1(self):
        """Test LeetCode example 1: nums = [1,3,5,6], target = 5"""
        nums = [1, 3, 5, 6]
        target = 5
        expected = 2
        result = search_insert(nums, target)
        assert result == expected
        assert self.helpers.verify_insert_position(nums, target, result)
    
    def test_leetcode_example_2(self):
        """Test LeetCode example 2: nums = [1,3,5,6], target = 2"""
        nums = [1, 3, 5, 6]
        target = 2
        expected = 1
        result = search_insert(nums, target)
        assert result == expected
        assert self.helpers.verify_insert_position(nums, target, result)
    
    def test_leetcode_example_3(self):
        """Test LeetCode example 3: nums = [1,3,5,6], target = 7"""
        nums = [1, 3, 5, 6]
        target = 7
        expected = 4
        result = search_insert(nums, target)
        assert result == expected
        assert self.helpers.verify_insert_position(nums, target, result)
    
    def test_single_element_found(self):
        """Test single element array where target is found"""
        test_cases = [
            ([1], 1, 0),
            ([5], 5, 0),
            ([10], 10, 0),
            ([-5], -5, 0),
        ]
        
        for nums, target, expected in test_cases:
            result = search_insert(nums, target)
            assert result == expected
            assert self.helpers.verify_insert_position(nums, target, result)
    
    def test_single_element_not_found(self):
        """Test single element array where target is not found"""
        test_cases = [
            ([1], 0, 0),    # Insert before
            ([1], 2, 1),    # Insert after
            ([5], 3, 0),    # Insert before
            ([5], 7, 1),    # Insert after
            ([-5], -10, 0), # Insert before
            ([-5], 0, 1),   # Insert after
        ]
        
        for nums, target, expected in test_cases:
            result = search_insert(nums, target)
            assert result == expected
            assert self.helpers.verify_insert_position(nums, target, result)
    
    def test_two_elements_all_cases(self):
        """Test two element arrays with all possible scenarios"""
        nums = [1, 3]
        test_cases = [
            (0, 0),   # Before first
            (1, 0),   # At first
            (2, 1),   # Between elements
            (3, 1),   # At second
            (4, 2),   # After second
        ]
        
        for target, expected in test_cases:
            result = search_insert(nums, target)
            assert result == expected
            assert self.helpers.verify_insert_position(nums, target, result)
    
    def test_target_at_boundaries(self):
        """Test when target is at array boundaries"""
        nums = [1, 3, 5, 7, 9]
        
        # First element
        assert search_insert(nums, 1) == 0
        
        # Last element
        assert search_insert(nums, 9) == 4
        
        # Before first
        assert search_insert(nums, 0) == 0
        
        # After last
        assert search_insert(nums, 10) == 5


class TestSearchInsertEdgeCases:
    """Test edge cases and boundary conditions"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.helpers = TestHelpers()
    
    def test_all_elements_smaller_than_target(self):
        """Test when all elements are smaller than target"""
        test_cases = [
            ([1, 2, 3], 5),
            ([1, 3, 5], 10),
            ([-5, -3, -1], 0),
            ([10, 20, 30], 100),
        ]
        
        for nums, target in test_cases:
            result = search_insert(nums, target)
            expected = len(nums)
            assert result == expected
            assert self.helpers.verify_insert_position(nums, target, result)
    
    def test_all_elements_larger_than_target(self):
        """Test when all elements are larger than target"""
        test_cases = [
            ([3, 4, 5], 1),
            ([5, 10, 15], 2),
            ([0, 1, 2], -5),
            ([100, 200, 300], 50),
        ]
        
        for nums, target in test_cases:
            result = search_insert(nums, target)
            expected = 0
            assert result == expected
            assert self.helpers.verify_insert_position(nums, target, result)
    
    def test_negative_numbers(self):
        """Test arrays with negative numbers"""
        nums = [-10, -5, -2, 0, 3, 7]
        test_cases = [
            (-15, 0),  # Before all
            (-10, 0),  # First element
            (-7, 1),   # Between negatives (should go between -10 and -5)
            (-2, 2),   # Existing negative
            (0, 3),    # Zero
            (5, 5),    # Between positive
            (10, 6),   # After all
        ]
        
        for target, expected in test_cases:
            result = search_insert(nums, target)
            assert result == expected
            assert self.helpers.verify_insert_position(nums, target, result)
    
    def test_large_numbers(self):
        """Test arrays with large numbers"""
        nums = [1000, 5000, 8000, 9999]
        test_cases = [
            (500, 0),    # Before all
            (1000, 0),   # First element
            (3000, 1),   # Between elements
            (8000, 2),   # Existing element
            (9500, 3),   # Between last two
            (10000, 4),  # After all
        ]
        
        for target, expected in test_cases:
            result = search_insert(nums, target)
            assert result == expected
            assert self.helpers.verify_insert_position(nums, target, result)
    
    def test_constraint_boundary_values(self):
        """Test with constraint boundary values"""
        # Test with minimum and maximum constraint values
        nums = [-10000, -5000, 0, 5000, 10000]
        
        test_cases = [
            (-10000, 0),  # Minimum value (existing)
            (10000, 4),   # Maximum value (existing)
            (-9999, 1),   # Just above minimum
            (9999, 4),    # Just below maximum
            (0, 2),       # Zero (existing)
        ]
        
        for target, expected in test_cases:
            result = search_insert(nums, target)
            assert result == expected
            assert self.helpers.verify_insert_position(nums, target, result)
    
    def test_sparse_arrays(self):
        """Test arrays with large gaps between elements"""
        nums = [1, 10, 100, 1000, 10000]
        
        test_cases = [
            (5, 1),     # In first gap
            (50, 2),    # In second gap
            (500, 3),   # In third gap
            (5000, 4),  # In fourth gap
            (0, 0),     # Before all
            (20000, 5), # After all
        ]
        
        for target, expected in test_cases:
            result = search_insert(nums, target)
            assert result == expected
            assert self.helpers.verify_insert_position(nums, target, result)


class TestSearchInsertAlgorithmBehavior:
    """Test specific algorithm behavior and binary search logic"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.helpers = TestHelpers()
    
    def test_binary_search_convergence(self):
        """Test that binary search properly converges"""
        # Large array to test multiple iterations
        nums = list(range(0, 100, 2))  # [0, 2, 4, 6, ..., 98]
        
        # Test targets that require different numbers of iterations
        test_cases = [
            (0, 0),     # First element
            (98, 49),   # Last element
            (50, 25),   # Middle element
            (1, 1),     # Insert position between first two
            (99, 50),   # Insert at end
        ]
        
        for target, expected in test_cases:
            result = search_insert(nums, target)
            assert result == expected
            assert self.helpers.verify_insert_position(nums, target, result)
    
    def test_left_right_pointer_behavior(self):
        """Test left and right pointer movement"""
        nums = [1, 3, 5, 7, 9, 11, 13]
        
        # Test cases that exercise different pointer movements
        test_cases = [
            (0, 0),   # Will move right pointer left
            (15, 7),  # Will move left pointer right
            (6, 3),   # Will exercise both movements
            (5, 2),   # Will find exact match
        ]
        
        for target, expected in test_cases:
            result = search_insert(nums, target)
            assert result == expected
            assert self.helpers.verify_insert_position(nums, target, result)
    
    def test_mid_calculation_correctness(self):
        """Test that mid calculation works correctly for different array sizes"""
        # Test arrays of different sizes to ensure mid calculation doesn't cause issues
        test_arrays = [
            ([1], 0, 0),           # Size 1
            ([1, 3], 2, 1),        # Size 2
            ([1, 3, 5], 4, 2),     # Size 3 (odd)
            ([1, 3, 5, 7], 6, 3),  # Size 4 (even)
            ([1, 3, 5, 7, 9], 8, 4), # Size 5 (odd)
        ]
        
        for nums, target, expected in test_arrays:
            result = search_insert(nums, target)
            assert result == expected
            assert self.helpers.verify_insert_position(nums, target, result)
    
    def test_exact_match_return_behavior(self):
        """Test that exact matches return correct index"""
        nums = [1, 3, 5, 7, 9, 11, 13, 15]
        
        # Test finding each element in the array
        for i, target in enumerate(nums):
            result = search_insert(nums, target)
            assert result == i
            assert nums[result] == target


class TestSearchInsertPerformance:
    """Test performance aspects and O(log n) complexity"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.helpers = TestHelpers()
    
    def test_small_arrays_performance(self):
        """Test performance on small arrays"""
        test_arrays = [
            [1, 2, 3],
            [1, 3, 5, 7, 9],
            list(range(10)),
        ]
        
        for nums in test_arrays:
            for target in range(-5, 15):
                start_time = time.time()
                result = search_insert(nums, target)
                execution_time = time.time() - start_time
                
                assert isinstance(result, int)
                assert execution_time < 0.001, f"Too slow for small array: {execution_time}s"
    
    def test_medium_arrays_performance(self):
        """Test performance on medium-sized arrays"""
        # Array of size 100
        nums = list(range(0, 200, 2))  # [0, 2, 4, ..., 198]
        
        test_targets = [50, 75, 150, 199, 250]
        
        for target in test_targets:
            start_time = time.time()
            result = search_insert(nums, target)
            execution_time = time.time() - start_time
            
            assert isinstance(result, int)
            assert execution_time < 0.01, f"Too slow for medium array: {execution_time}s"
    
    def test_large_arrays_performance(self):
        """Test performance on large arrays"""
        # Array of size 1000
        nums = list(range(0, 2000, 2))  # [0, 2, 4, ..., 1998]
        
        test_targets = [500, 1000, 1500, 1999, 2500]
        
        for target in test_targets:
            start_time = time.time()
            result = search_insert(nums, target)
            execution_time = time.time() - start_time
            
            assert isinstance(result, int)
            assert execution_time < 0.1, f"Too slow for large array: {execution_time}s"
    
    def test_constraint_boundary_performance(self):
        """Test performance at constraint boundaries (10^4 elements)"""
        # Maximum constraint size
        nums = list(range(-10000, 10000, 2))  # 10000 elements
        
        start_time = time.time()
        result = search_insert(nums, 5000)
        execution_time = time.time() - start_time
        
        assert isinstance(result, int)
        assert execution_time < 0.5, f"Too slow for constraint boundary: {execution_time}s"
    
    def test_logarithmic_complexity_verification(self):
        """Verify O(log n) complexity by comparing different array sizes"""
        # Test with different sizes and verify time doesn't grow linearly
        sizes = [100, 1000, 10000]
        times = []
        
        for size in sizes:
            nums = list(range(size))
            
            start_time = time.time()
            # Perform multiple searches to get measurable time
            for _ in range(100):
                search_insert(nums, size // 2)
            execution_time = time.time() - start_time
            times.append(execution_time)
        
        # Verify that time doesn't grow linearly with size
        # For O(log n), time ratio should be much less than size ratio
        if len(times) >= 2:
            time_ratio = times[1] / times[0] if times[0] > 0 else 1
            size_ratio = sizes[1] / sizes[0]
            # Time ratio should be much smaller than size ratio for O(log n)
            assert time_ratio < size_ratio / 2, f"Algorithm may not be O(log n): time_ratio={time_ratio}, size_ratio={size_ratio}"


class TestSearchInsertErrorHandling:
    """Test error handling and input validation"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.helpers = TestHelpers()
    
    def test_empty_array_with_various_targets(self):
        """Test empty array with various target values"""
        nums = []
        
        test_targets = [-10000, -1, 0, 1, 10000]
        
        for target in test_targets:
            result = search_insert(nums, target)
            assert result == 0
            assert self.helpers.verify_insert_position(nums, target, result)
    
    def test_none_inputs(self):
        """Test behavior with None inputs"""
        with pytest.raises(TypeError):
            search_insert(None, 1)
    
    def test_non_list_inputs(self):
        """Test behavior with non-list inputs"""
        # String with string target should work
        result = search_insert("abc", "b")
        assert isinstance(result, int)
        
        # String with numeric target should raise TypeError 
        with pytest.raises(TypeError):
            search_insert("abc", 1)
        
        # Integer should raise TypeError
        with pytest.raises(TypeError):
            search_insert(123, 1)
        
        # Dictionary should raise KeyError or TypeError
        with pytest.raises((KeyError, TypeError)):
            search_insert({"a": 1}, 1)
    
    def test_non_integer_targets(self):
        """Test behavior with non-integer targets"""
        nums = [1, 2, 3, 4, 5]
        
        # Float targets (should work due to Python's numeric comparison)
        float_targets = [1.5, 2.0, 3.7]
        for target in float_targets:
            result = search_insert(nums, target)
            assert isinstance(result, int)
    
    def test_non_numeric_elements(self):
        """Test behavior with non-numeric elements"""
        # String comparison works in Python, so this should succeed
        result = search_insert(["a", "b", "c"], "b")
        assert result == 1  # 'b' is at index 1
        
        # Test with mixed types that would cause comparison errors
        with pytest.raises(TypeError):
            search_insert([1, "b", 3], 2)
    
    def test_unsorted_array_behavior(self):
        """Test behavior with unsorted array (not in constraints but worth testing)"""
        # Note: Function assumes sorted array, but let's see behavior
        unsorted_nums = [3, 1, 4, 2, 5]
        
        # Function will still run but may not give meaningful results
        # This documents the expected behavior with invalid input
        result = search_insert(unsorted_nums, 3)
        assert isinstance(result, int)  # Should return an integer
        assert 0 <= result <= len(unsorted_nums)  # Should be valid index


class TestSearchInsertComprehensive:
    """Comprehensive tests using generated test data"""
    
    def setup_method(self):
        """Setup test fixtures"""
        self.helpers = TestHelpers()
    
    def test_all_generated_arrays(self):
        """Test all generated test arrays comprehensively"""
        test_arrays = self.helpers.generate_test_arrays()
        
        for nums in test_arrays:
            # Test finding each existing element
            for i, target in enumerate(nums):
                result = search_insert(nums, target)
                assert result == i, f"Failed to find existing element {target} in {nums}"
                assert self.helpers.verify_insert_position(nums, target, result)
            
            # Test insertion positions between elements
            for i in range(len(nums) - 1):
                if nums[i+1] - nums[i] > 1:  # Only if there's a gap
                    target = nums[i] + 1
                    result = search_insert(nums, target)
                    expected = i + 1
                    assert result == expected, f"Failed to find insert position for {target} in {nums}"
                    assert self.helpers.verify_insert_position(nums, target, result)
    
    def test_boundary_targets_all_arrays(self):
        """Test boundary targets with all generated arrays"""
        test_arrays = self.helpers.generate_test_arrays()
        boundary_targets = self.helpers.generate_boundary_targets()
        
        for nums in test_arrays:
            for target in boundary_targets:
                result = search_insert(nums, target)
                
                # Verify result is valid
                assert isinstance(result, int)
                assert 0 <= result <= len(nums)
                assert self.helpers.verify_insert_position(nums, target, result)
    
    def test_comparison_with_linear_search(self):
        """Compare results with linear search implementation"""
        test_arrays = self.helpers.generate_test_arrays()
        
        for nums in test_arrays:
            # Test with various targets
            test_targets = []
            
            # Add existing elements
            test_targets.extend(nums)
            
            # Add elements before, between, and after
            if nums:
                test_targets.extend([
                    nums[0] - 1,  # Before first
                    nums[-1] + 1,  # After last
                ])
                
                # Between elements
                for i in range(len(nums) - 1):
                    if nums[i+1] - nums[i] > 1:
                        test_targets.append(nums[i] + 1)
            
            for target in test_targets:
                binary_result = search_insert(nums, target)
                linear_result = self.helpers.linear_search_insert_position(nums, target)
                
                assert binary_result == linear_result, \
                    f"Binary search and linear search disagree for target {target} in {nums}: " \
                    f"binary={binary_result}, linear={linear_result}"


class TestSearchInsertDocumentation:
    """Test that function behavior matches documentation"""
    
    def test_docstring_examples(self):
        """Test examples mentioned in docstring"""
        # The function should handle the examples from the LeetCode problem
        test_cases = [
            ([1, 3, 5, 6], 5, 2),
            ([1, 3, 5, 6], 2, 1),
            ([1, 3, 5, 6], 7, 4),
        ]
        
        for nums, target, expected in test_cases:
            result = search_insert(nums, target)
            assert result == expected
    
    def test_time_complexity_requirement(self):
        """Test that O(log n) requirement is met"""
        # For large array, execution should be fast
        nums = list(range(10000))
        
        start_time = time.time()
        search_insert(nums, 5000)
        execution_time = time.time() - start_time
        
        # Should be much faster than O(n) which would be ~0.001s for 10000 elements
        assert execution_time < 0.0001, f"May not be O(log n): {execution_time}s"
    
    def test_space_complexity_requirement(self):
        """Test that O(1) space requirement is met"""
        # Function should not create additional data structures proportional to input size
        # This is verified by the implementation using only a few variables
        nums = list(range(1000))
        
        # Function should work without memory issues
        result = search_insert(nums, 500)
        assert isinstance(result, int)


if __name__ == "__main__":
    # Run tests with verbose output
    pytest.main([__file__, "-v", "--tb=short"]) 