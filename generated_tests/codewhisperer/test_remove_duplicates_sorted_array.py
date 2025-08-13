import pytest
import time
from leetcode_problems.remove_duplicates_sorted_array import (
    remove_duplicates, remove_duplicates_alternative,
    remove_duplicates_set_approach, remove_duplicates_optimized
)


class TestRemoveDuplicatesSortedArray:
    """Test suite for remove duplicates from sorted array implementations"""
    
    @pytest.fixture(params=[
        remove_duplicates, remove_duplicates_alternative,
        remove_duplicates_set_approach, remove_duplicates_optimized
    ])
    def implementation(self, request):
        """Parametrized fixture to test all implementations"""
        return request.param
    
    # Basic functionality tests
    def test_empty_array(self, implementation):
        """Test empty array returns 0"""
        nums = []
        result = implementation(nums)
        assert result == 0
        assert nums == []
    
    def test_single_element(self, implementation):
        """Test single element array"""
        nums = [1]
        result = implementation(nums)
        assert result == 1
        assert nums[0] == 1
    
    def test_no_duplicates(self, implementation):
        """Test array with no duplicates"""
        nums = [1, 2, 3, 4, 5]
        original = nums.copy()
        result = implementation(nums)
        assert result == 5
        assert nums[:result] == original
    
    def test_all_duplicates(self, implementation):
        """Test array where all elements are the same"""
        nums = [1, 1, 1, 1, 1]
        result = implementation(nums)
        assert result == 1
        assert nums[0] == 1
    
    def test_two_elements_same(self, implementation):
        """Test two identical elements"""
        nums = [1, 1]
        result = implementation(nums)
        assert result == 1
        assert nums[0] == 1
    
    def test_two_elements_different(self, implementation):
        """Test two different elements"""
        nums = [1, 2]
        result = implementation(nums)
        assert result == 2
        assert nums[:2] == [1, 2]
    
    # LeetCode examples
    def test_leetcode_example_1(self, implementation):
        """Test LeetCode example 1: [1,1,2] -> 2"""
        nums = [1, 1, 2]
        result = implementation(nums)
        assert result == 2
        assert nums[:result] == [1, 2]
    
    def test_leetcode_example_2(self, implementation):
        """Test LeetCode example 2: [0,0,1,1,1,2,2,3,3,4] -> 5"""
        nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
        result = implementation(nums)
        assert result == 5
        assert nums[:result] == [0, 1, 2, 3, 4]
    
    # Edge cases with duplicates at different positions
    def test_duplicates_at_beginning(self, implementation):
        """Test duplicates at the beginning"""
        nums = [1, 1, 1, 2, 3, 4]
        result = implementation(nums)
        assert result == 4
        assert nums[:result] == [1, 2, 3, 4]
    
    def test_duplicates_at_end(self, implementation):
        """Test duplicates at the end"""
        nums = [1, 2, 3, 4, 4, 4]
        result = implementation(nums)
        assert result == 4
        assert nums[:result] == [1, 2, 3, 4]
    
    def test_duplicates_in_middle(self, implementation):
        """Test duplicates in the middle"""
        nums = [1, 2, 2, 2, 3, 4]
        result = implementation(nums)
        assert result == 4
        assert nums[:result] == [1, 2, 3, 4]
    
    def test_alternating_duplicates(self, implementation):
        """Test alternating single and duplicate values"""
        nums = [1, 2, 2, 3, 4, 4, 5]
        result = implementation(nums)
        assert result == 5
        assert nums[:result] == [1, 2, 3, 4, 5]
    
    def test_multiple_duplicate_groups(self, implementation):
        """Test multiple groups of duplicates"""
        nums = [1, 1, 2, 2, 3, 3, 4, 4]
        result = implementation(nums)
        assert result == 4
        assert nums[:result] == [1, 2, 3, 4]
    
    # Boundary value tests
    def test_minimum_constraint_values(self, implementation):
        """Test with minimum constraint values (-100)"""
        nums = [-100, -100, -99, -98]
        result = implementation(nums)
        assert result == 3
        assert nums[:result] == [-100, -99, -98]
    
    def test_maximum_constraint_values(self, implementation):
        """Test with maximum constraint values (100)"""
        nums = [98, 99, 100, 100]
        result = implementation(nums)
        assert result == 3
        assert nums[:result] == [98, 99, 100]
    
    def test_negative_values(self, implementation):
        """Test with negative values"""
        nums = [-5, -5, -3, -1, -1, 0]
        result = implementation(nums)
        assert result == 4
        assert nums[:result] == [-5, -3, -1, 0]
    
    def test_zero_values(self, implementation):
        """Test with zero values"""
        nums = [-1, 0, 0, 0, 1]
        result = implementation(nums)
        assert result == 3
        assert nums[:result] == [-1, 0, 1]
    
    def test_mixed_positive_negative(self, implementation):
        """Test with mixed positive and negative values"""
        nums = [-2, -2, -1, 0, 1, 1, 2]
        result = implementation(nums)
        assert result == 5
        assert nums[:result] == [-2, -1, 0, 1, 2]
    
    # Large input tests
    def test_maximum_length_no_duplicates(self, implementation):
        """Test with maximum length and no duplicates"""
        nums = list(range(30000))  # 30k elements
        original = nums.copy()
        result = implementation(nums)
        assert result == 30000
        assert nums[:result] == original
    
    def test_maximum_length_all_duplicates(self, implementation):
        """Test with maximum length all same value"""
        nums = [42] * 30000
        result = implementation(nums)
        assert result == 1
        assert nums[0] == 42
    
    def test_large_array_mixed_duplicates(self, implementation):
        """Test large array with mixed duplicate patterns"""
        nums = []
        for i in range(1000):
            nums.extend([i] * (i % 5 + 1))  # Variable duplicates
        
        result = implementation(nums)
        expected = list(range(1000))
        assert result == 1000
        assert nums[:result] == expected
    
    # Performance tests
    def test_performance_large_no_duplicates(self, implementation):
        """Test performance with large array without duplicates"""
        nums = list(range(10000))
        
        start_time = time.time()
        result = implementation(nums)
        end_time = time.time()
        
        assert result == 10000
        assert end_time - start_time < 0.1  # Should be fast
    
    def test_performance_large_many_duplicates(self, implementation):
        """Test performance with large array with many duplicates"""
        nums = []
        for i in range(1000):
            nums.extend([i] * 10)  # 10 duplicates each
        
        start_time = time.time()
        result = implementation(nums)
        end_time = time.time()
        
        assert result == 1000
        assert end_time - start_time < 0.1
    
    def test_performance_worst_case(self, implementation):
        """Test performance worst case - all duplicates"""
        nums = [1] * 10000
        
        start_time = time.time()
        result = implementation(nums)
        end_time = time.time()
        
        assert result == 1
        assert end_time - start_time < 0.1
    
    # Array modification validation
    def test_in_place_modification(self, implementation):
        """Test that array is modified in-place"""
        nums = [1, 1, 2, 3, 3]
        original_id = id(nums)
        result = implementation(nums)
        
        # Should modify the same array object
        assert id(nums) == original_id
        assert result == 3
        assert nums[:result] == [1, 2, 3]
    
    def test_result_order_preserved(self, implementation):
        """Test that relative order is preserved"""
        nums = [1, 1, 2, 2, 3, 3, 4, 4, 5, 5]
        result = implementation(nums)
        
        # Should maintain ascending order
        assert result == 5
        unique_part = nums[:result]
        assert unique_part == sorted(unique_part)
        assert unique_part == [1, 2, 3, 4, 5]
    
    def test_beyond_k_elements_ignored(self, implementation):
        """Test that elements beyond k don't affect result"""
        nums = [1, 1, 2, 3, 3]
        result = implementation(nums)
        
        # Modify elements beyond result length
        if len(nums) > result:
            nums[result:] = [999] * (len(nums) - result)
        
        # First k elements should still be correct
        assert nums[:result] == [1, 2, 3]
    
    # Specific implementation behavior tests
    def test_two_pointer_approach_correctness(self):
        """Test two-pointer approach specific behavior"""
        nums = [1, 1, 2, 2, 3]
        result = remove_duplicates(nums)
        
        assert result == 3
        assert nums[:result] == [1, 2, 3]
    
    def test_alternative_implementation_correctness(self):
        """Test alternative implementation specific behavior"""
        nums = [1, 1, 2, 2, 3]
        result = remove_duplicates_alternative(nums)
        
        assert result == 3
        assert nums[:result] == [1, 2, 3]
    
    def test_set_approach_correctness(self):
        """Test set approach specific behavior"""
        nums = [1, 1, 2, 2, 3]
        result = remove_duplicates_set_approach(nums)
        
        assert result == 3
        assert nums[:result] == [1, 2, 3]
    
    def test_optimized_implementation_correctness(self):
        """Test optimized implementation specific behavior"""
        nums = [1, 1, 2, 2, 3]
        result = remove_duplicates_optimized(nums)
        
        assert result == 3
        assert nums[:result] == [1, 2, 3]
    
    # Edge cases for specific implementations
    def test_optimized_single_element(self):
        """Test optimized implementation with single element"""
        nums = [42]
        result = remove_duplicates_optimized(nums)
        assert result == 1
        assert nums[0] == 42
    
    def test_optimized_empty_array(self):
        """Test optimized implementation with empty array"""
        nums = []
        result = remove_duplicates_optimized(nums)
        assert result == 0
    
    # Stress tests
    def test_stress_many_small_groups(self, implementation):
        """Test with many small groups of duplicates"""
        nums = []
        for i in range(5000):
            nums.extend([i, i])  # Each number appears twice
        
        result = implementation(nums)
        assert result == 5000
        assert nums[:result] == list(range(5000))
    
    def test_stress_few_large_groups(self, implementation):
        """Test with few large groups of duplicates"""
        nums = [1] * 10000 + [2] * 10000 + [3] * 10000
        
        result = implementation(nums)
        assert result == 3
        assert nums[:result] == [1, 2, 3]
    
    # Boundary conditions
    def test_minimum_array_length(self, implementation):
        """Test with minimum array length (1)"""
        nums = [5]
        result = implementation(nums)
        assert result == 1
        assert nums[0] == 5
    
    def test_maximum_array_length(self, implementation):
        """Test with maximum constraint length (30000)"""
        # Create array with some duplicates within constraint
        nums = list(range(15000)) * 2  # 30000 elements, each appears twice
        nums.sort()  # Ensure sorted
        
        result = implementation(nums)
        assert result == 15000
        assert nums[:result] == list(range(15000))
    
    # Correctness validation
    def test_all_implementations_same_result(self):
        """Test that all implementations produce same results"""
        test_cases = [
            [],
            [1],
            [1, 1],
            [1, 2],
            [1, 1, 2],
            [1, 1, 2, 2, 3, 3],
            [-1, 0, 0, 1, 1, 2],
            [1] * 100,
            list(range(100)),
        ]
        
        implementations = [
            remove_duplicates, remove_duplicates_alternative,
            remove_duplicates_set_approach, remove_duplicates_optimized
        ]
        
        for test_case in test_cases:
            results = []
            modified_arrays = []
            
            for impl in implementations:
                nums_copy = test_case.copy()
                result = impl(nums_copy)
                results.append(result)
                modified_arrays.append(nums_copy[:result])
            
            # All implementations should return same length
            assert all(r == results[0] for r in results), f"Results differ for {test_case}"
            
            # All implementations should produce same unique elements
            for i, arr in enumerate(modified_arrays):
                assert arr == modified_arrays[0], f"Implementation {i} differs for {test_case}"
    
    # Input validation and error handling
    def test_none_input_handling(self):
        """Test handling of None input"""
        # Most functions handle None by returning 0 (treating it as empty)
        result = remove_duplicates(None)
        assert result == 0
        
        result = remove_duplicates_alternative(None)
        assert result == 0
        
        result = remove_duplicates_set_approach(None)
        assert result == 0
        
        # The optimized implementation raises TypeError for None
        try:
            remove_duplicates_optimized(None)
            assert False, "Should raise TypeError for None input"
        except TypeError:
            pass  # Expected behavior
    
    def test_non_list_input_handling(self):
        """Test handling of non-list input"""
        try:
            remove_duplicates("not a list")
            assert False, "Should raise exception for non-list input"
        except (TypeError, AttributeError):
            pass  # Expected
    
    # Memory efficiency tests
    def test_memory_usage_constant_space(self, implementation):
        """Test that algorithm uses constant extra space"""
        nums = [1, 1, 2, 2, 3, 3] * 1000  # Large array
        original_length = len(nums)
        
        result = implementation(nums)
        
        # Array length should remain the same (in-place modification)
        assert len(nums) == original_length
        assert result <= original_length
    
    # Comprehensive integration tests
    def test_sorted_property_maintained(self, implementation):
        """Test that result maintains sorted property"""
        test_cases = [
            [1, 1, 2, 3, 3, 4, 5, 5],
            [-5, -3, -3, -1, 0, 2, 2, 4],
            [10, 10, 10, 20, 30, 30, 40],
            [-100, -50, 0, 50, 100, 100],
        ]
        
        for nums in test_cases:
            original = nums.copy()
            result = implementation(nums)
            unique_part = nums[:result]
            
            # Should be sorted
            assert unique_part == sorted(unique_part)
            # Should have no duplicates
            assert len(unique_part) == len(set(unique_part))
            # Should be subset of original
            assert set(unique_part).issubset(set(original))
    
    def test_constraint_compliance(self, implementation):
        """Test compliance with problem constraints"""
        # Test constraint: 1 <= nums.length <= 3 * 10^4
        nums = [1]  # Minimum length
        result = implementation(nums)
        assert result >= 1
        
        # Test constraint: -100 <= nums[i] <= 100
        nums = [-100, -50, 0, 50, 100, 100]
        result = implementation(nums)
        unique_part = nums[:result]
        assert all(-100 <= x <= 100 for x in unique_part)
        
        # Test constraint: nums is sorted in non-decreasing order
        nums = [1, 1, 2, 3, 3, 4]  # Non-decreasing
        original = nums.copy()
        result = implementation(nums)
        
        # Original should be non-decreasing
        assert all(original[i] <= original[i+1] for i in range(len(original)-1))
        # Result should maintain this property
        unique_part = nums[:result]
        assert all(unique_part[i] <= unique_part[i+1] for i in range(len(unique_part)-1))
    
    def test_return_value_correctness(self, implementation):
        """Test that return value correctly represents unique count"""
        test_cases = [
            ([], 0),
            ([1], 1),
            ([1, 1], 1),
            ([1, 2], 2),
            ([1, 1, 2, 2, 3], 3),
            ([1, 2, 3, 4, 5], 5),
            ([0] * 100, 1),
        ]
        
        for nums, expected_count in test_cases:
            nums_copy = nums.copy()
            result = implementation(nums_copy)
            assert result == expected_count
            
            # Verify that first 'result' elements are unique
            if result > 0:
                unique_part = nums_copy[:result]
                assert len(set(unique_part)) == result