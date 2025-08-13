import pytest
import time
import copy
from typing import List, Callable
from leetcode_problems.remove_duplicates_sorted_array import (
    remove_duplicates,
    remove_duplicates_alternative,
    remove_duplicates_set_approach,
    remove_duplicates_optimized
)


class TestRemoveDuplicatesBasicFunctionality:
    """Test basic functionality of all implementations."""
    
    def setup_method(self):
        """Setup test data for each test method."""
        self.implementations = [
            ("remove_duplicates", remove_duplicates),
            ("remove_duplicates_alternative", remove_duplicates_alternative),
            ("remove_duplicates_set_approach", remove_duplicates_set_approach),
            ("remove_duplicates_optimized", remove_duplicates_optimized)
        ]
    
    def test_empty_array(self):
        """Test all implementations with empty array."""
        for name, func in self.implementations:
            nums = []
            result = func(nums)
            assert result == 0, f"{name} failed for empty array"
            assert nums == [], f"{name} modified empty array"
    
    def test_single_element(self):
        """Test all implementations with single element array."""
        for name, func in self.implementations:
            nums = [5]
            original = nums.copy()
            result = func(nums)
            assert result == 1, f"{name} failed for single element"
            assert nums[0] == original[0], f"{name} modified single element incorrectly"
    
    def test_no_duplicates(self):
        """Test arrays with no duplicates."""
        test_cases = [
            [1, 2, 3, 4, 5],
            [0, 1, 2],
            [-100, -50, 0, 50, 100],
            [1, 3, 5, 7, 9]
        ]
        
        for test_case in test_cases:
            for name, func in self.implementations:
                nums = test_case.copy()
                expected_length = len(test_case)
                result = func(nums)
                
                assert result == expected_length, f"{name} failed for {test_case}"
                assert nums[:result] == test_case, f"{name} modified unique array incorrectly"
    
    def test_all_duplicates(self):
        """Test arrays where all elements are the same."""
        test_cases = [
            [1, 1],
            [5, 5, 5],
            [0, 0, 0, 0],
            [-1, -1, -1, -1, -1],
            [100] * 10
        ]
        
        for test_case in test_cases:
            for name, func in self.implementations:
                nums = test_case.copy()
                result = func(nums)
                
                assert result == 1, f"{name} failed for all duplicates {test_case}"
                assert nums[0] == test_case[0], f"{name} wrong value for all duplicates"
    
    def test_leetcode_examples(self):
        """Test official LeetCode examples."""
        # Example 1: [1,1,2] -> 2, [1,2,_]
        for name, func in self.implementations:
            nums1 = [1, 1, 2]
            result1 = func(nums1)
            assert result1 == 2, f"{name} failed LeetCode example 1 length"
            assert nums1[:2] == [1, 2], f"{name} failed LeetCode example 1 content"
        
        # Example 2: [0,0,1,1,1,2,2,3,3,4] -> 5, [0,1,2,3,4,_,_,_,_,_]
        for name, func in self.implementations:
            nums2 = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
            result2 = func(nums2)
            assert result2 == 5, f"{name} failed LeetCode example 2 length"
            assert nums2[:5] == [0, 1, 2, 3, 4], f"{name} failed LeetCode example 2 content"


class TestRemoveDuplicatesEdgeCases:
    """Test edge cases and boundary conditions."""
    
    def setup_method(self):
        self.implementations = [
            ("remove_duplicates", remove_duplicates),
            ("remove_duplicates_alternative", remove_duplicates_alternative),
            ("remove_duplicates_set_approach", remove_duplicates_set_approach),
            ("remove_duplicates_optimized", remove_duplicates_optimized)
        ]
    
    def test_two_elements_identical(self):
        """Test array with exactly two identical elements."""
        for name, func in self.implementations:
            nums = [3, 3]
            result = func(nums)
            assert result == 1, f"{name} failed for two identical elements"
            assert nums[0] == 3, f"{name} wrong value for two identical elements"
    
    def test_two_elements_different(self):
        """Test array with exactly two different elements."""
        for name, func in self.implementations:
            nums = [1, 2]
            result = func(nums)
            assert result == 2, f"{name} failed for two different elements"
            assert nums[:2] == [1, 2], f"{name} wrong content for two different elements"
    
    def test_duplicates_at_beginning(self):
        """Test duplicates at the beginning of array."""
        test_cases = [
            ([1, 1, 1, 2, 3], [1, 2, 3]),
            ([5, 5, 6, 7, 8], [5, 6, 7, 8]),
            ([0, 0, 0, 0, 1], [0, 1])
        ]
        
        for input_arr, expected in test_cases:
            for name, func in self.implementations:
                nums = input_arr.copy()
                result = func(nums)
                assert result == len(expected), f"{name} failed length for {input_arr}"
                assert nums[:result] == expected, f"{name} failed content for {input_arr}"
    
    def test_duplicates_at_end(self):
        """Test duplicates at the end of array."""
        test_cases = [
            ([1, 2, 3, 3, 3], [1, 2, 3]),
            ([1, 2, 5, 5], [1, 2, 5]),
            ([0, 1, 1], [0, 1])
        ]
        
        for input_arr, expected in test_cases:
            for name, func in self.implementations:
                nums = input_arr.copy()
                result = func(nums)
                assert result == len(expected), f"{name} failed length for {input_arr}"
                assert nums[:result] == expected, f"{name} failed content for {input_arr}"
    
    def test_duplicates_in_middle(self):
        """Test duplicates in the middle of array."""
        test_cases = [
            ([1, 2, 2, 2, 3], [1, 2, 3]),
            ([0, 5, 5, 5, 5, 10], [0, 5, 10]),
            ([1, 3, 3, 5], [1, 3, 5])
        ]
        
        for input_arr, expected in test_cases:
            for name, func in self.implementations:
                nums = input_arr.copy()
                result = func(nums)
                assert result == len(expected), f"{name} failed length for {input_arr}"
                assert nums[:result] == expected, f"{name} failed content for {input_arr}"
    
    def test_alternating_duplicates(self):
        """Test alternating patterns of duplicates."""
        test_cases = [
            ([1, 1, 2, 2, 3, 3], [1, 2, 3]),
            ([0, 0, 1, 1, 2, 2, 3, 3], [0, 1, 2, 3]),
            ([5, 5, 10, 10, 15, 15, 20, 20], [5, 10, 15, 20])
        ]
        
        for input_arr, expected in test_cases:
            for name, func in self.implementations:
                nums = input_arr.copy()
                result = func(nums)
                assert result == len(expected), f"{name} failed length for {input_arr}"
                assert nums[:result] == expected, f"{name} failed content for {input_arr}"
    
    def test_multiple_duplicate_groups(self):
        """Test multiple groups of different duplicates."""
        test_cases = [
            ([1, 1, 1, 2, 2, 3, 4, 4, 4], [1, 2, 3, 4]),
            ([0, 0, 5, 5, 5, 10, 15, 15], [0, 5, 10, 15]),
            ([1, 2, 2, 3, 3, 3, 4, 5, 5], [1, 2, 3, 4, 5])
        ]
        
        for input_arr, expected in test_cases:
            for name, func in self.implementations:
                nums = input_arr.copy()
                result = func(nums)
                assert result == len(expected), f"{name} failed length for {input_arr}"
                assert nums[:result] == expected, f"{name} failed content for {input_arr}"
    
    def test_constraint_boundary_values(self):
        """Test with constraint boundary values."""
        # Minimum and maximum values
        test_cases = [
            ([-100, -100, -50, 0, 50, 100, 100], [-100, -50, 0, 50, 100]),
            ([-100, -99, -98], [-100, -99, -98]),
            ([98, 99, 100], [98, 99, 100]),
            ([-100] * 5, [-100]),
            ([100] * 5, [100])
        ]
        
        for input_arr, expected in test_cases:
            for name, func in self.implementations:
                nums = input_arr.copy()
                result = func(nums)
                assert result == len(expected), f"{name} failed length for boundary {input_arr}"
                assert nums[:result] == expected, f"{name} failed content for boundary {input_arr}"
    
    def test_zero_values(self):
        """Test arrays containing zero values."""
        test_cases = [
            ([0], [0]),
            ([0, 0], [0]),
            ([-1, 0, 0, 1], [-1, 0, 1]),
            ([0, 0, 0, 0, 0], [0])
        ]
        
        for input_arr, expected in test_cases:
            for name, func in self.implementations:
                nums = input_arr.copy()
                result = func(nums)
                assert result == len(expected), f"{name} failed length for zeros {input_arr}"
                assert nums[:result] == expected, f"{name} failed content for zeros {input_arr}"
    
    def test_negative_values_only(self):
        """Test arrays with only negative values."""
        test_cases = [
            ([-10, -10, -5, -5, -1], [-10, -5, -1]),
            ([-100, -50, -25, -25], [-100, -50, -25]),
            ([-1, -1, -1], [-1])
        ]
        
        for input_arr, expected in test_cases:
            for name, func in self.implementations:
                nums = input_arr.copy()
                result = func(nums)
                assert result == len(expected), f"{name} failed length for negatives {input_arr}"
                assert nums[:result] == expected, f"{name} failed content for negatives {input_arr}"


class TestRemoveDuplicatesInPlaceModification:
    """Test that arrays are modified in-place correctly."""
    
    def setup_method(self):
        self.implementations = [
            ("remove_duplicates", remove_duplicates),
            ("remove_duplicates_alternative", remove_duplicates_alternative),
            ("remove_duplicates_set_approach", remove_duplicates_set_approach),
            ("remove_duplicates_optimized", remove_duplicates_optimized)
        ]
    
    def test_array_reference_preserved(self):
        """Test that the original array reference is preserved."""
        for name, func in self.implementations:
            nums = [1, 1, 2, 3, 3]
            original_id = id(nums)
            result = func(nums)
            assert id(nums) == original_id, f"{name} created new array instead of in-place"
    
    def test_first_k_elements_correct(self):
        """Test that first k elements contain the correct unique values."""
        test_cases = [
            ([1, 1, 2, 2, 3], [1, 2, 3]),
            ([5, 5, 5, 5], [5]),
            ([1, 2, 3, 4], [1, 2, 3, 4])
        ]
        
        for input_arr, expected in test_cases:
            for name, func in self.implementations:
                nums = input_arr.copy()
                result = func(nums)
                
                # Check that first k elements are correct
                assert nums[:result] == expected, f"{name} wrong first k elements"
                
                # Check that we don't care about elements beyond k
                # (they can be anything, so we don't assert on them)
                assert len(nums) == len(input_arr), f"{name} changed array length"
    
    def test_relative_order_preserved(self):
        """Test that relative order of unique elements is preserved."""
        test_cases = [
            [1, 1, 3, 3, 5, 5, 7],
            [10, 20, 20, 30, 30, 40],
            [-10, -5, -5, 0, 0, 5, 10, 10]
        ]
        
        for test_case in test_cases:
            expected_unique = []
            prev = None
            for num in test_case:
                if num != prev:
                    expected_unique.append(num)
                    prev = num
            
            for name, func in self.implementations:
                nums = test_case.copy()
                result = func(nums)
                assert nums[:result] == expected_unique, f"{name} wrong order for {test_case}"
    
    def test_no_unnecessary_moves(self):
        """Test efficiency by checking minimal modifications."""
        # For arrays with no duplicates, values shouldn't move
        no_dup_array = [1, 2, 3, 4, 5]
        for name, func in self.implementations:
            nums = no_dup_array.copy()
            original = nums.copy()
            result = func(nums)
            assert nums == original, f"{name} unnecessarily modified no-duplicate array"


class TestRemoveDuplicatesPerformance:
    """Test performance characteristics of all implementations."""
    
    def setup_method(self):
        self.implementations = [
            ("remove_duplicates", remove_duplicates),
            ("remove_duplicates_alternative", remove_duplicates_alternative),
            ("remove_duplicates_set_approach", remove_duplicates_set_approach),
            ("remove_duplicates_optimized", remove_duplicates_optimized)
        ]
    
    def test_large_array_performance(self):
        """Test performance with large arrays (within constraints)."""
        # Create large array with many duplicates
        large_array = []
        for i in range(1000):
            large_array.extend([i] * 3)  # Each number appears 3 times
        
        expected_length = 1000
        
        for name, func in self.implementations:
            nums = large_array.copy()
            start_time = time.time()
            result = func(nums)
            end_time = time.time()
            
            assert result == expected_length, f"{name} wrong result for large array"
            assert end_time - start_time < 1.0, f"{name} too slow for large array"
    
    def test_maximum_constraint_size(self):
        """Test with maximum constraint size (3 * 10^4)."""
        # Create array at maximum size with pattern
        max_size = 30000  # 3 * 10^4
        nums = []
        for i in range(max_size // 3):
            nums.extend([i, i, i])  # Each unique number appears 3 times
        
        expected_length = max_size // 3
        
        # Test only the more efficient implementations for this size
        efficient_impls = [
            ("remove_duplicates", remove_duplicates),
            ("remove_duplicates_optimized", remove_duplicates_optimized)
        ]
        
        for name, func in efficient_impls:
            test_nums = nums.copy()
            start_time = time.time()
            result = func(test_nums)
            end_time = time.time()
            
            assert result == expected_length, f"{name} wrong result for max size"
            assert end_time - start_time < 2.0, f"{name} too slow for max size"
    
    def test_worst_case_all_duplicates(self):
        """Test worst case: all elements are the same."""
        sizes = [1000, 5000, 10000]
        
        for size in sizes:
            worst_case = [42] * size
            
            for name, func in self.implementations:
                nums = worst_case.copy()
                start_time = time.time()
                result = func(nums)
                end_time = time.time()
                
                assert result == 1, f"{name} wrong result for all duplicates size {size}"
                # Even worst case should be reasonable
                expected_time = 0.5 if name == "remove_duplicates_set_approach" else 0.1
                assert end_time - start_time < expected_time, f"{name} too slow for size {size}"
    
    def test_best_case_no_duplicates(self):
        """Test best case: no duplicates."""
        sizes = [1000, 5000, 10000]
        
        for size in sizes:
            best_case = list(range(size))
            
            for name, func in self.implementations:
                nums = best_case.copy()
                start_time = time.time()
                result = func(nums)
                end_time = time.time()
                
                assert result == size, f"{name} wrong result for no duplicates size {size}"
                expected_time = 0.5 if name == "remove_duplicates_set_approach" else 0.1
                assert end_time - start_time < expected_time, f"{name} too slow for size {size}"
    
    def test_time_complexity_verification(self):
        """Verify that time complexity is linear O(n)."""
        sizes = [1000, 2000, 4000]
        times = {name: [] for name, _ in self.implementations}
        
        for size in sizes:
            # Create array with duplicates
            test_array = []
            for i in range(size // 2):
                test_array.extend([i, i])
            
            for name, func in self.implementations:
                nums = test_array.copy()
                start_time = time.time()
                func(nums)
                end_time = time.time()
                times[name].append(end_time - start_time)
        
        # Check that time doesn't grow exponentially
        for name in times:
            time_list = times[name]
            for i in range(1, len(time_list)):
                # Time shouldn't increase dramatically (allow some variance)
                ratio = time_list[i] / max(time_list[i-1], 0.001)  # Avoid division by zero
                assert ratio < 10, f"{name} time complexity seems non-linear: {time_list}"


class TestRemoveDuplicatesErrorHandling:
    """Test error handling and robustness."""
    
    def setup_method(self):
        self.implementations = [
            ("remove_duplicates", remove_duplicates),
            ("remove_duplicates_alternative", remove_duplicates_alternative),
            ("remove_duplicates_set_approach", remove_duplicates_set_approach),
            ("remove_duplicates_optimized", remove_duplicates_optimized)
        ]
    
    def test_empty_list_handling(self):
        """Test proper handling of empty lists."""
        for name, func in self.implementations:
            nums = []
            result = func(nums)
            assert result == 0, f"{name} failed for empty list"
            assert nums == [], f"{name} modified empty list"
    
    def test_type_annotations_compliance(self):
        """Test that functions work with proper type annotations."""
        for name, func in self.implementations:
            # Test with List[int] as expected
            nums: List[int] = [1, 1, 2, 3, 3]
            result: int = func(nums)
            assert isinstance(result, int), f"{name} didn't return int"
            assert isinstance(nums, list), f"{name} didn't preserve list type"
    
    def test_boundary_constraint_values(self):
        """Test with exact constraint boundary values."""
        # Test with minimum array size (1 element)
        for name, func in self.implementations:
            nums = [42]
            result = func(nums)
            assert result == 1, f"{name} failed for minimum size"
        
        # Test with minimum and maximum values
        for name, func in self.implementations:
            nums = [-100, -100, 100, 100]
            result = func(nums)
            assert result == 2, f"{name} failed for boundary values"
            assert nums[:2] == [-100, 100], f"{name} wrong content for boundary values"
    
    def test_sorted_array_assumption(self):
        """Test that functions work correctly with sorted arrays (as per constraint)."""
        # These are valid sorted arrays per the problem constraints
        sorted_arrays = [
            [1, 1, 2, 3, 3, 4],
            [-10, -5, -5, 0, 0, 5],
            [0, 0, 0, 1, 1, 1],
            list(range(-100, 101))  # All possible values
        ]
        
        for test_array in sorted_arrays:
            expected_unique = []
            prev = None
            for num in test_array:
                if num != prev:
                    expected_unique.append(num)
                    prev = num
            
            for name, func in self.implementations:
                nums = test_array.copy()
                result = func(nums)
                assert result == len(expected_unique), f"{name} failed for sorted {test_array}"
                assert nums[:result] == expected_unique, f"{name} wrong result for sorted array"


class TestRemoveDuplicatesAlgorithmComparison:
    """Compare all implementations to ensure consistency."""
    
    def setup_method(self):
        self.implementations = [
            ("remove_duplicates", remove_duplicates),
            ("remove_duplicates_alternative", remove_duplicates_alternative),
            ("remove_duplicates_set_approach", remove_duplicates_set_approach),
            ("remove_duplicates_optimized", remove_duplicates_optimized)
        ]
    
    def test_all_implementations_consistent(self):
        """Test that all implementations produce identical results."""
        test_cases = [
            [],
            [1],
            [1, 1],
            [1, 2],
            [1, 1, 2],
            [1, 1, 2, 2],
            [1, 1, 2, 3, 3],
            [0, 0, 1, 1, 1, 2, 2, 3, 3, 4],
            [-10, -10, -5, 0, 0, 5, 10, 10],
            [1, 2, 2, 3, 4, 4, 4, 5],
            [-100, -50, -50, 0, 50, 100, 100]
        ]
        
        for test_case in test_cases:
            results = []
            modified_arrays = []
            
            for name, func in self.implementations:
                nums = test_case.copy()
                result = func(nums)
                results.append(result)
                modified_arrays.append(nums[:result])
            
            # All implementations should return same length
            assert all(r == results[0] for r in results), f"Inconsistent lengths for {test_case}: {results}"
            
            # All implementations should produce same first k elements
            for i, arr in enumerate(modified_arrays):
                assert arr == modified_arrays[0], f"Implementation {i} differs for {test_case}"
    
    def test_space_complexity_comparison(self):
        """Compare space complexity of different approaches."""
        # Create properly sorted array with duplicates
        test_array = []
        for i in range(1, 5):  # Values 1, 2, 3, 4
            test_array.extend([i] * 200)  # Each value appears 200 times
        
        # The set approach should use more memory, but we can't easily test this
        # Instead, we verify all produce correct results
        for name, func in self.implementations:
            nums = test_array.copy()
            result = func(nums)
            expected_length = 4  # Only 4 unique values: 1, 2, 3, 4
            assert result == expected_length, f"{name} failed space complexity test"
    
    def test_implementation_efficiency_ranking(self):
        """Test relative efficiency of implementations."""
        # Create properly sorted array with each number appearing twice
        large_test = []
        for i in range(5000):
            large_test.extend([i, i])  # Each number appears twice, maintaining sort order
        times = {}
        
        for name, func in self.implementations:
            nums = large_test.copy()
            start_time = time.time()
            result = func(nums)
            end_time = time.time()
            times[name] = end_time - start_time
            assert result == 5000, f"{name} failed efficiency test"
        
        # Set approach should generally be slower due to set operations
        # But exact timing depends on system, so we just ensure all complete reasonably
        for name, exec_time in times.items():
            assert exec_time < 1.0, f"{name} took too long: {exec_time}s"


# ============================================================================
# PARAMETRIZED TESTS FOR COMPREHENSIVE COVERAGE
# ============================================================================

class TestParametrizedCases:
    """Parametrized tests for systematic coverage."""
    
    @pytest.mark.parametrize("nums_input,expected_length,expected_array", [
        # Basic cases
        ([], 0, []),
        ([1], 1, [1]),
        ([1, 2], 2, [1, 2]),
        ([1, 1], 1, [1]),
        
        # LeetCode examples
        ([1, 1, 2], 2, [1, 2]),
        ([0, 0, 1, 1, 1, 2, 2, 3, 3, 4], 5, [0, 1, 2, 3, 4]),
        
        # Edge cases
        ([1, 1, 1, 1], 1, [1]),
        ([1, 2, 2, 3], 3, [1, 2, 3]),
        ([1, 1, 2, 2, 3, 3], 3, [1, 2, 3]),
        
        # Boundary values
        ([-100, -100, 0, 0, 100, 100], 3, [-100, 0, 100]),
        ([-50, -25, 0, 25, 50], 5, [-50, -25, 0, 25, 50]),
        
        # Complex patterns
        ([1, 1, 1, 2, 3, 3, 3, 4, 5, 5], 5, [1, 2, 3, 4, 5]),
        ([0, 0, 1, 1, 1, 2, 2, 3], 4, [0, 1, 2, 3]),
    ])
    def test_all_implementations_parametrized(self, nums_input, expected_length, expected_array):
        """Test all implementations with parametrized cases."""
        implementations = [
            remove_duplicates,
            remove_duplicates_alternative,
            remove_duplicates_set_approach,
            remove_duplicates_optimized
        ]
        
        for func in implementations:
            nums = nums_input.copy()
            result = func(nums)
            assert result == expected_length, f"{func.__name__} failed length for {nums_input}"
            assert nums[:result] == expected_array, f"{func.__name__} failed content for {nums_input}"
    
    @pytest.mark.parametrize("size,duplicate_factor", [
        (10, 2),   # Small array, each element appears twice
        (50, 3),   # Medium array, each element appears 3 times
        (100, 5),  # Large array, each element appears 5 times
        (500, 10), # Very large array with many duplicates
    ])
    def test_performance_patterns_parametrized(self, size, duplicate_factor):
        """Test performance with different patterns of duplicates."""
        # Create array where each number appears duplicate_factor times
        nums_input = []
        for i in range(size):
            nums_input.extend([i] * duplicate_factor)
        
        expected_length = size
        expected_array = list(range(size))
        
        # Test more efficient implementations for larger sizes
        implementations = [remove_duplicates, remove_duplicates_optimized]
        if size <= 100:  # Only test all implementations for smaller sizes
            implementations.extend([remove_duplicates_alternative, remove_duplicates_set_approach])
        
        for func in implementations:
            nums = nums_input.copy()
            start_time = time.time()
            result = func(nums)
            end_time = time.time()
            
            assert result == expected_length, f"{func.__name__} failed for size {size}"
            assert nums[:result] == expected_array, f"{func.__name__} wrong content for size {size}"
            assert end_time - start_time < 2.0, f"{func.__name__} too slow for size {size}"


# ============================================================================
# STRESS TESTS AND INTEGRATION TESTS
# ============================================================================

class TestStressAndIntegration:
    """Stress tests and integration scenarios."""
    
    def test_maximum_constraint_compliance(self):
        """Test compliance with all problem constraints."""
        # Test maximum array length (3 * 10^4)
        max_length = 30000
        test_array = list(range(max_length))  # No duplicates, max length
        
        for func in [remove_duplicates, remove_duplicates_optimized]:
            nums = test_array.copy()
            result = func(nums)
            assert result == max_length, f"{func.__name__} failed max length test"
        
        # Test value range -100 to 100 (properly sorted)
        value_range_test = []
        for i in range(-100, 101):
            value_range_test.extend([i] * 10)  # Each value appears 10 times, maintaining sort order
        expected = list(range(-100, 101))
        
        for func in [remove_duplicates, remove_duplicates_optimized]:
            nums = value_range_test.copy()
            result = func(nums)
            assert result == len(expected), f"{func.__name__} failed value range test"
            assert nums[:result] == expected, f"{func.__name__} wrong content for value range"
    
    def test_real_world_scenarios(self):
        """Test scenarios that might occur in real applications."""
        # Scenario 1: Database IDs with duplicates
        db_ids = [1001, 1001, 1002, 1003, 1003, 1003, 1004, 1005, 1005]
        expected = [1001, 1002, 1003, 1004, 1005]
        
        for func in [remove_duplicates, remove_duplicates_optimized]:
            nums = db_ids.copy()
            result = func(nums)
            assert nums[:result] == expected, f"{func.__name__} failed DB IDs scenario"
        
        # Scenario 2: Sorted test scores with duplicates
        scores = [65, 65, 70, 75, 75, 80, 85, 85, 85, 90, 95, 95]
        expected = [65, 70, 75, 80, 85, 90, 95]
        
        for func in [remove_duplicates, remove_duplicates_optimized]:
            nums = scores.copy()
            result = func(nums)
            assert nums[:result] == expected, f"{func.__name__} failed scores scenario"
        
        # Scenario 3: Temperature readings
        temps = [-10, -10, -5, 0, 0, 0, 5, 10, 10, 15, 20, 20]
        expected = [-10, -5, 0, 5, 10, 15, 20]
        
        for func in [remove_duplicates, remove_duplicates_optimized]:
            nums = temps.copy()
            result = func(nums)
            assert nums[:result] == expected, f"{func.__name__} failed temps scenario"
    
    def test_edge_case_combinations(self):
        """Test combinations of edge cases."""
        edge_cases = [
            # Single value repeated many times
            ([42] * 1000, 1, [42]),
            
            # Alternating pattern with many groups
            ([i//2 for i in range(200)], 100, list(range(100))),
            
            # Large gaps between unique values
            ([-100] * 100 + [0] * 100 + [100] * 100, 3, [-100, 0, 100]),
            
            # Maximum range with minimal duplicates (properly sorted)
            ([i for i in range(-100, 101) for _ in range(2)], 201, list(range(-100, 101))),
        ]
        
        for input_arr, expected_len, expected_content in edge_cases:
            for func in [remove_duplicates, remove_duplicates_optimized]:
                nums = input_arr.copy()
                result = func(nums)
                assert result == expected_len, f"{func.__name__} failed edge case length"
                assert nums[:result] == expected_content, f"{func.__name__} failed edge case content"


if __name__ == "__main__":
    # Run the tests
    pytest.main([__file__, "-v"]) 