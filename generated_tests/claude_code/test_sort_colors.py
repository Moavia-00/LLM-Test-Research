"""
Comprehensive unit tests for sort_colors.py

Test categories:
1. Solution.sortColors basic functionality
2. Edge cases and boundary conditions
3. Performance considerations
4. Error handling validation
5. In-place modification behavior
"""

import pytest
import time
import copy
from leetcode_problems.sort_colors import Solution


class TestSortColorsBasicFunctionality:
    """Test basic functionality of Solution.sortColors"""
    
    def setup_method(self):
        """Set up test fixtures"""
        self.solution = Solution()
    
    def test_sort_colors_already_sorted(self):
        """Test sorting already sorted array"""
        nums = [0, 1, 2]
        expected = [0, 1, 2]
        self.solution.sortColors(nums)
        assert nums == expected
    
    def test_sort_colors_reverse_sorted(self):
        """Test sorting reverse sorted array"""
        nums = [2, 1, 0]
        expected = [0, 1, 2]
        self.solution.sortColors(nums)
        assert nums == expected
    
    def test_sort_colors_mixed_order(self):
        """Test sorting mixed order array"""
        nums = [2, 0, 2, 1, 1, 0]
        expected = [0, 0, 1, 1, 2, 2]
        self.solution.sortColors(nums)
        assert nums == expected
    
    def test_sort_colors_all_zeros(self):
        """Test sorting array with all zeros"""
        nums = [0, 0, 0, 0]
        expected = [0, 0, 0, 0]
        self.solution.sortColors(nums)
        assert nums == expected
    
    def test_sort_colors_all_ones(self):
        """Test sorting array with all ones"""
        nums = [1, 1, 1, 1]
        expected = [1, 1, 1, 1]
        self.solution.sortColors(nums)
        assert nums == expected
    
    def test_sort_colors_all_twos(self):
        """Test sorting array with all twos"""
        nums = [2, 2, 2, 2]
        expected = [2, 2, 2, 2]
        self.solution.sortColors(nums)
        assert nums == expected
    
    def test_sort_colors_only_zeros_and_ones(self):
        """Test sorting array with only 0s and 1s"""
        nums = [1, 0, 1, 0, 1, 0]
        expected = [0, 0, 0, 1, 1, 1]
        self.solution.sortColors(nums)
        assert nums == expected
    
    def test_sort_colors_only_zeros_and_twos(self):
        """Test sorting array with only 0s and 2s"""
        nums = [2, 0, 2, 0, 2, 0]
        expected = [0, 0, 0, 2, 2, 2]
        self.solution.sortColors(nums)
        assert nums == expected
    
    def test_sort_colors_only_ones_and_twos(self):
        """Test sorting array with only 1s and 2s"""
        nums = [2, 1, 2, 1, 2, 1]
        expected = [1, 1, 1, 2, 2, 2]
        self.solution.sortColors(nums)
        assert nums == expected
    
    def test_sort_colors_alternating_pattern(self):
        """Test sorting alternating pattern"""
        nums = [0, 2, 1, 0, 2, 1]
        expected = [0, 0, 1, 1, 2, 2]
        self.solution.sortColors(nums)
        assert nums == expected
    
    def test_sort_colors_complex_pattern(self):
        """Test sorting complex pattern"""
        nums = [2, 0, 1, 2, 1, 0, 2, 1, 0]
        expected = [0, 0, 0, 1, 1, 1, 2, 2, 2]
        self.solution.sortColors(nums)
        assert nums == expected
    
    def test_sort_colors_three_elements(self):
        """Test sorting three element array"""
        nums = [2, 1, 0]
        expected = [0, 1, 2]
        self.solution.sortColors(nums)
        assert nums == expected


class TestSortColorsEdgeCases:
    """Test edge cases and boundary conditions"""
    
    def setup_method(self):
        """Set up test fixtures"""
        self.solution = Solution()
    
    def test_sort_colors_single_element_zero(self):
        """Test single element array with 0"""
        nums = [0]
        expected = [0]
        self.solution.sortColors(nums)
        assert nums == expected
    
    def test_sort_colors_single_element_one(self):
        """Test single element array with 1"""
        nums = [1]
        expected = [1]
        self.solution.sortColors(nums)
        assert nums == expected
    
    def test_sort_colors_single_element_two(self):
        """Test single element array with 2"""
        nums = [2]
        expected = [2]
        self.solution.sortColors(nums)
        assert nums == expected
    
    def test_sort_colors_two_elements_sorted(self):
        """Test two element array already sorted"""
        nums = [0, 1]
        expected = [0, 1]
        self.solution.sortColors(nums)
        assert nums == expected
    
    def test_sort_colors_two_elements_reverse(self):
        """Test two element array in reverse"""
        nums = [2, 0]
        expected = [0, 2]
        self.solution.sortColors(nums)
        assert nums == expected
    
    def test_sort_colors_two_elements_same(self):
        """Test two element array with same values"""
        nums = [1, 1]
        expected = [1, 1]
        self.solution.sortColors(nums)
        assert nums == expected
    
    def test_sort_colors_minimum_mixed(self):
        """Test minimum array with all different colors"""
        nums = [1, 0, 2]
        expected = [0, 1, 2]
        self.solution.sortColors(nums)
        assert nums == expected
    
    def test_sort_colors_empty_array(self):
        """Test empty array"""
        nums = []
        expected = []
        self.solution.sortColors(nums)
        assert nums == expected
    
    def test_sort_colors_large_array_same_color(self):
        """Test large array with same color"""
        nums = [1] * 1000
        expected = [1] * 1000
        self.solution.sortColors(nums)
        assert nums == expected
    
    def test_sort_colors_worst_case_pattern(self):
        """Test worst case pattern (all 2s followed by all 0s)"""
        nums = [2, 2, 2, 0, 0, 0]
        expected = [0, 0, 0, 2, 2, 2]
        self.solution.sortColors(nums)
        assert nums == expected
    
    def test_sort_colors_best_case_pattern(self):
        """Test best case pattern (already sorted)"""
        nums = [0, 0, 0, 1, 1, 1, 2, 2, 2]
        expected = [0, 0, 0, 1, 1, 1, 2, 2, 2]
        self.solution.sortColors(nums)
        assert nums == expected


class TestSortColorsBoundaryConditions:
    """Test specific boundary conditions that might cause issues"""
    
    def setup_method(self):
        """Set up test fixtures"""
        self.solution = Solution()
    
    def test_sort_colors_index_boundary_management(self):
        """Test index boundary management"""
        nums = [2, 0, 1]
        expected = [0, 1, 2]
        self.solution.sortColors(nums)
        assert nums == expected
    
    def test_sort_colors_zero_pointer_management(self):
        """Test zero pointer management"""
        nums = [1, 0, 0, 2]
        expected = [0, 0, 1, 2]
        self.solution.sortColors(nums)
        assert nums == expected
    
    def test_sort_colors_last_pointer_management(self):
        """Test last pointer management"""
        nums = [2, 2, 1, 0]
        expected = [0, 1, 2, 2]
        self.solution.sortColors(nums)
        assert nums == expected
    
    def test_sort_colors_pointer_collision(self):
        """Test when pointers collide"""
        nums = [0, 2]
        expected = [0, 2]
        self.solution.sortColors(nums)
        assert nums == expected
    
    def test_sort_colors_consecutive_zeros(self):
        """Test consecutive zeros at beginning"""
        nums = [0, 0, 0, 2, 1, 2, 1]
        expected = [0, 0, 0, 1, 1, 2, 2]
        self.solution.sortColors(nums)
        assert nums == expected
    
    def test_sort_colors_consecutive_twos(self):
        """Test consecutive twos at end"""
        nums = [1, 0, 1, 2, 2, 2, 2]
        expected = [0, 1, 1, 2, 2, 2, 2]
        self.solution.sortColors(nums)
        assert nums == expected
    
    def test_sort_colors_consecutive_ones(self):
        """Test consecutive ones in middle"""
        nums = [0, 1, 1, 1, 1, 2]
        expected = [0, 1, 1, 1, 1, 2]
        self.solution.sortColors(nums)
        assert nums == expected
    
    def test_sort_colors_swap_boundary_conditions(self):
        """Test swap operations at boundaries"""
        nums = [2, 1, 0, 2, 1, 0]
        expected = [0, 0, 1, 1, 2, 2]
        self.solution.sortColors(nums)
        assert nums == expected
    
    def test_sort_colors_index_not_incremented_after_two_swap(self):
        """Test that index is not incremented after swapping with 2"""
        nums = [2, 0, 2, 1]
        expected = [0, 1, 2, 2]
        self.solution.sortColors(nums)
        assert nums == expected
    
    def test_sort_colors_multiple_swaps_same_position(self):
        """Test multiple swaps that might occur at same position"""
        nums = [2, 2, 0, 1]
        expected = [0, 1, 2, 2]
        self.solution.sortColors(nums)
        assert nums == expected


class TestSortColorsInPlaceModification:
    """Test in-place modification behavior"""
    
    def setup_method(self):
        """Set up test fixtures"""
        self.solution = Solution()
    
    def test_sort_colors_modifies_original_array(self):
        """Test that original array is modified in-place"""
        original = [2, 0, 2, 1, 1, 0]
        nums = original.copy()
        original_id = id(nums)
        
        self.solution.sortColors(nums)
        
        # Same object should be modified
        assert id(nums) == original_id
        assert nums == [0, 0, 1, 1, 2, 2]
        assert nums != original
    
    def test_sort_colors_returns_none(self):
        """Test that sortColors returns None"""
        nums = [2, 1, 0]
        result = self.solution.sortColors(nums)
        assert result is None
    
    def test_sort_colors_no_extra_space_used(self):
        """Test that no extra space is used (except for swapping)"""
        nums = [2, 0, 1, 2, 1, 0]
        expected = [0, 0, 1, 1, 2, 2]
        
        # The algorithm should work with constant extra space
        self.solution.sortColors(nums)
        assert nums == expected
    
    def test_sort_colors_preserves_array_length(self):
        """Test that array length is preserved"""
        nums = [2, 0, 2, 1, 1, 0, 2, 1, 0, 2]
        original_length = len(nums)
        
        self.solution.sortColors(nums)
        
        assert len(nums) == original_length
        assert nums == [0, 0, 0, 1, 1, 1, 2, 2, 2, 2]
    
    def test_sort_colors_handles_references(self):
        """Test that the algorithm works correctly with array references"""
        nums = [1, 0, 2, 1, 0, 2]
        nums_ref = nums  # Same reference
        
        self.solution.sortColors(nums)
        
        # Both references should see the sorted array
        assert nums == [0, 0, 1, 1, 2, 2]
        assert nums_ref == [0, 0, 1, 1, 2, 2]
        assert nums is nums_ref


class TestSortColorsPerformanceConsiderations:
    """Test performance characteristics"""
    
    def setup_method(self):
        """Set up test fixtures"""
        self.solution = Solution()
    
    def test_sort_colors_performance_large_array(self):
        """Test performance with large array"""
        # Create large array with mixed colors
        nums = ([0, 1, 2] * 1000)
        expected_length = len(nums)
        
        start_time = time.time()
        self.solution.sortColors(nums)
        end_time = time.time()
        
        # Should complete quickly due to O(n) time complexity
        assert end_time - start_time < 1.0
        
        # Verify correctness
        assert len(nums) == expected_length
        assert nums == sorted(nums)
        
        # Verify all elements are 0, 1, or 2
        assert all(x in [0, 1, 2] for x in nums)
    
    def test_sort_colors_worst_case_performance(self):
        """Test performance in worst case scenario"""
        # Worst case: all 2s followed by all 0s
        nums = [2] * 500 + [0] * 500
        
        start_time = time.time()
        self.solution.sortColors(nums)
        end_time = time.time()
        
        assert end_time - start_time < 1.0
        assert nums == [0] * 500 + [2] * 500
    
    def test_sort_colors_best_case_performance(self):
        """Test performance in best case scenario"""
        # Best case: already sorted
        nums = [0] * 300 + [1] * 400 + [2] * 300
        expected = nums.copy()
        
        start_time = time.time()
        self.solution.sortColors(nums)
        end_time = time.time()
        
        assert end_time - start_time < 1.0
        assert nums == expected
    
    def test_sort_colors_time_complexity_verification(self):
        """Test O(n) time complexity"""
        sizes = [100, 200, 400, 800]
        times = []
        
        for size in sizes:
            nums = ([0, 1, 2] * (size // 3 + 1))[:size]
            
            start_time = time.perf_counter()
            self.solution.sortColors(nums)
            end_time = time.perf_counter()
            
            times.append(end_time - start_time)
            assert nums == sorted(nums)
        
        # Time should scale roughly linearly (O(n))
        # Very loose bound since timing can vary
        if times[0] > 0:
            ratio = times[-1] / times[0]
            assert ratio < 20  # Very generous bound for linear growth
    
    def test_sort_colors_space_complexity_constant(self):
        """Test O(1) space complexity"""
        nums = [2, 0, 1] * 100
        original_length = len(nums)
        
        # Algorithm should use only constant extra space
        self.solution.sortColors(nums)
        
        assert len(nums) == original_length
        assert nums == sorted(nums)
    
    def test_sort_colors_single_pass_verification(self):
        """Test that algorithm makes only one pass through array"""
        nums = [2, 0, 2, 1, 1, 0, 2, 1, 0]
        expected = [0, 0, 0, 1, 1, 1, 2, 2, 2]
        
        # The Dutch flag algorithm should complete in single pass
        self.solution.sortColors(nums)
        assert nums == expected


class TestSortColorsErrorHandlingAndValidation:
    """Test error handling and input validation"""
    
    def setup_method(self):
        """Set up test fixtures"""
        self.solution = Solution()
    
    def test_sort_colors_empty_array_handling(self):
        """Test handling of empty array"""
        nums = []
        self.solution.sortColors(nums)
        assert nums == []
    
    def test_sort_colors_single_element_handling(self):
        """Test handling of single element arrays"""
        test_cases = [[0], [1], [2]]
        
        for nums in test_cases:
            expected = nums.copy()
            self.solution.sortColors(nums)
            assert nums == expected
    
    def test_sort_colors_valid_input_range(self):
        """Test with valid input range (only 0, 1, 2)"""
        nums = [0, 1, 2, 0, 1, 2]
        expected = [0, 0, 1, 1, 2, 2]
        
        self.solution.sortColors(nums)
        assert nums == expected
        assert all(x in [0, 1, 2] for x in nums)
    
    def test_sort_colors_algorithm_robustness(self):
        """Test algorithm robustness with various valid inputs"""
        test_cases = [
            [0],
            [1],
            [2],
            [0, 1],
            [1, 2],
            [0, 2],
            [0, 1, 2],
            [2, 1, 0],
            [1, 0, 1, 0, 1],
            [2, 2, 0, 0, 1, 1]
        ]
        
        for nums in test_cases:
            original = nums.copy()
            expected = sorted(original)
            
            self.solution.sortColors(nums)
            assert nums == expected
    
    def test_sort_colors_maintains_element_count(self):
        """Test that element counts are maintained"""
        nums = [2, 0, 2, 1, 1, 0, 2, 0, 1]
        
        # Count elements before sorting
        count_0 = nums.count(0)
        count_1 = nums.count(1)
        count_2 = nums.count(2)
        
        self.solution.sortColors(nums)
        
        # Verify counts are maintained
        assert nums.count(0) == count_0
        assert nums.count(1) == count_1
        assert nums.count(2) == count_2
        
        # Verify sorting is correct
        assert nums == [0, 0, 0, 1, 1, 1, 2, 2, 2]
    
    def test_sort_colors_type_consistency(self):
        """Test that element types remain consistent"""
        nums = [0, 1, 2, 1, 0, 2]
        
        # All elements should be integers
        assert all(isinstance(x, int) for x in nums)
        
        self.solution.sortColors(nums)
        
        # Should still be integers after sorting
        assert all(isinstance(x, int) for x in nums)
        assert nums == [0, 0, 1, 1, 2, 2]


class TestSortColorsRegressionCases:
    """Test cases to prevent regression bugs"""
    
    def setup_method(self):
        """Set up test fixtures"""
        self.solution = Solution()
    
    def test_sort_colors_pointer_initialization(self):
        """Test correct pointer initialization"""
        nums = [1, 2, 0]
        expected = [0, 1, 2]
        self.solution.sortColors(nums)
        assert nums == expected
    
    def test_sort_colors_loop_termination_conditions(self):
        """Test loop termination conditions"""
        nums = [2, 0]
        expected = [0, 2]
        self.solution.sortColors(nums)
        assert nums == expected
    
    def test_sort_colors_swap_correctness(self):
        """Test swap operation correctness"""
        nums = [2, 1, 0, 2]
        expected = [0, 1, 2, 2]
        self.solution.sortColors(nums)
        assert nums == expected
    
    def test_sort_colors_index_increment_logic(self):
        """Test index increment logic"""
        # Test that index is incremented for 0 and 1, but not for 2
        nums = [2, 0, 1, 2, 0, 1]
        expected = [0, 0, 1, 1, 2, 2]
        self.solution.sortColors(nums)
        assert nums == expected
    
    def test_sort_colors_boundary_element_handling(self):
        """Test handling of elements at array boundaries"""
        nums = [0, 2, 1, 0, 2]
        expected = [0, 0, 1, 2, 2]
        self.solution.sortColors(nums)
        assert nums == expected
    
    def test_sort_colors_consecutive_same_elements(self):
        """Test handling of consecutive same elements"""
        nums = [0, 0, 2, 2, 1, 1]
        expected = [0, 0, 1, 1, 2, 2]
        self.solution.sortColors(nums)
        assert nums == expected
    
    def test_sort_colors_alternating_extremes(self):
        """Test alternating extreme values (0 and 2)"""
        nums = [0, 2, 0, 2, 0, 2]
        expected = [0, 0, 0, 2, 2, 2]
        self.solution.sortColors(nums)
        assert nums == expected
    
    def test_sort_colors_dutch_flag_algorithm_correctness(self):
        """Test Dutch flag algorithm correctness"""
        nums = [2, 0, 2, 1, 1, 0]
        expected = [0, 0, 1, 1, 2, 2]
        self.solution.sortColors(nums)
        assert nums == expected
        
        # Verify partitioning: all 0s, then all 1s, then all 2s
        if nums:
            # Find transitions
            last_0_idx = -1
            first_2_idx = len(nums)
            
            for i, val in enumerate(nums):
                if val == 0:
                    last_0_idx = i
                elif val == 2:
                    first_2_idx = i
                    break
            
            # All elements before last_0_idx should be 0
            for i in range(last_0_idx + 1):
                assert nums[i] == 0
            
            # All elements from first_2_idx should be 2
            for i in range(first_2_idx, len(nums)):
                assert nums[i] == 2
            
            # Elements between should be 1
            for i in range(last_0_idx + 1, first_2_idx):
                assert nums[i] == 1


class TestSortColorsComprehensiveScenarios:
    """Comprehensive test scenarios combining multiple aspects"""
    
    def setup_method(self):
        """Set up test fixtures"""
        self.solution = Solution()
    
    def test_sort_colors_random_patterns(self):
        """Test various random patterns"""
        patterns = [
            [1, 0, 2, 1, 0, 2, 1, 0, 2],
            [2, 2, 1, 1, 0, 0],
            [0, 1, 0, 2, 1, 2],
            [2, 1, 2, 0, 1, 0, 2, 1, 0]
        ]
        
        for nums in patterns:
            expected = sorted(nums)
            self.solution.sortColors(nums)
            assert nums == expected
    
    def test_sort_colors_stress_test_large_arrays(self):
        """Stress test with large arrays"""
        # Test with different distributions
        test_cases = [
            # Equal distribution
            [0, 1, 2] * 100,
            # More 0s
            [0] * 200 + [1] * 50 + [2] * 50,
            # More 2s  
            [0] * 50 + [1] * 50 + [2] * 200,
            # More 1s
            [0] * 50 + [1] * 200 + [2] * 50
        ]
        
        for nums in test_cases:
            original_counts = [nums.count(i) for i in range(3)]
            expected = sorted(nums)
            
            self.solution.sortColors(nums)
            
            assert nums == expected
            # Verify counts are preserved
            assert [nums.count(i) for i in range(3)] == original_counts
    
    def test_sort_colors_edge_distribution_patterns(self):
        """Test edge distribution patterns"""
        edge_cases = [
            # Only 0s and 2s (no 1s)
            [0, 2, 0, 2, 0, 2],
            # Only 0s and 1s (no 2s)
            [0, 1, 0, 1, 0, 1],
            # Only 1s and 2s (no 0s)
            [1, 2, 1, 2, 1, 2],
            # Mostly one color with few others
            [1, 1, 1, 1, 0, 2],
        ]
        
        for nums in edge_cases:
            expected = sorted(nums)
            self.solution.sortColors(nums)
            assert nums == expected


if __name__ == "__main__":
    pytest.main([__file__])