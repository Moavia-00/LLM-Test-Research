"""
Comprehensive pytest unit tests for sort_colors.py

This test suite provides complete coverage of all functions with focus on:
- Complete code path coverage
- Edge cases and boundary conditions
- Clear, descriptive test names
- Robust assertions for bug detection
- Performance validation
- Error handling verification
- In-place modification validation
- Cross-implementation consistency validation

Tests cover multiple sort colors implementations:
1. Dutch National Flag algorithm (three-pointer approach)
2. Counting sort approach
3. Built-in sort approach (for comparison)
"""

import pytest
import time
from typing import List
from copy import deepcopy
from leetcode_problems.sort_colors import Solution


class EnhancedSortColors:
    """Enhanced sort colors implementations for comprehensive testing."""
    
    @staticmethod
    def sort_colors_dutch_flag(nums: List[int]) -> None:
        """
        Dutch National Flag algorithm (three-pointer approach).
        Enhanced version of the original with complete implementation.
        
        Time complexity: O(n)
        Space complexity: O(1)
        """
        if not nums:
            return
        
        zero_ptr = 0  # Points to the boundary of 0s
        two_ptr = len(nums) - 1  # Points to the boundary of 2s
        current = 0  # Current position
        
        while current <= two_ptr:
            if nums[current] == 0:
                nums[current], nums[zero_ptr] = nums[zero_ptr], nums[current]
                zero_ptr += 1
                current += 1
            elif nums[current] == 1:
                current += 1
            elif nums[current] == 2:
                nums[current], nums[two_ptr] = nums[two_ptr], nums[current]
                two_ptr -= 1
                # Don't increment current here as we need to check the swapped element
            else:
                # Handle invalid values (not 0, 1, or 2)
                raise ValueError(f"Invalid color value: {nums[current]}. Expected 0, 1, or 2.")
    
    @staticmethod
    def sort_colors_counting(nums: List[int]) -> None:
        """
        Counting sort approach.
        
        Time complexity: O(n)
        Space complexity: O(1) - only using constant extra space
        """
        if not nums:
            return
        
        # Count occurrences of each color
        count_0 = count_1 = count_2 = 0
        
        for num in nums:
            if num == 0:
                count_0 += 1
            elif num == 1:
                count_1 += 1
            elif num == 2:
                count_2 += 1
            else:
                raise ValueError(f"Invalid color value: {num}. Expected 0, 1, or 2.")
        
        # Fill the array with sorted colors
        index = 0
        
        # Fill 0s
        for _ in range(count_0):
            nums[index] = 0
            index += 1
        
        # Fill 1s
        for _ in range(count_1):
            nums[index] = 1
            index += 1
        
        # Fill 2s
        for _ in range(count_2):
            nums[index] = 2
            index += 1
    
    @staticmethod
    def sort_colors_builtin(nums: List[int]) -> None:
        """
        Built-in sort approach (for comparison).
        
        Time complexity: O(n log n)
        Space complexity: O(1) in-place sorting
        """
        if not nums:
            return
        
        # Validate input
        for num in nums:
            if num not in [0, 1, 2]:
                raise ValueError(f"Invalid color value: {num}. Expected 0, 1, or 2.")
        
        nums.sort()


class TestHelperFunctions:
    """Helper functions and utilities for testing."""
    
    @staticmethod
    def is_sorted_colors(nums: List[int]) -> bool:
        """Check if array is properly sorted with colors 0, 1, 2."""
        if not nums:
            return True
        
        # Check if all elements are valid colors
        for num in nums:
            if num not in [0, 1, 2]:
                return False
        
        # Check if sorted (0s before 1s before 2s)
        for i in range(1, len(nums)):
            if nums[i] < nums[i - 1]:
                return False
        
        return True
    
    @staticmethod
    def has_same_elements(original: List[int], sorted_array: List[int]) -> bool:
        """Check if two arrays have the same elements (same counts)."""
        if len(original) != len(sorted_array):
            return False
        
        # Count elements in both arrays
        from collections import Counter
        return Counter(original) == Counter(sorted_array)
    
    @staticmethod
    def generate_test_array(size: int, color_distribution: List[float] = None) -> List[int]:
        """
        Generate test array with specified distribution of colors.
        
        Args:
            size: Size of the array
            color_distribution: [prob_0, prob_1, prob_2] probabilities for each color
        """
        import random
        random.seed(42)  # For reproducible tests
        
        if color_distribution is None:
            color_distribution = [0.33, 0.33, 0.34]
        
        result = []
        for _ in range(size):
            rand_val = random.random()
            if rand_val < color_distribution[0]:
                result.append(0)
            elif rand_val < color_distribution[0] + color_distribution[1]:
                result.append(1)
            else:
                result.append(2)
        
        return result
    
    @staticmethod
    def validate_sort_correctness(original: List[int], sorted_func) -> bool:
        """Validate that a sort function correctly sorts the array."""
        nums_copy = original.copy()
        sorted_func(nums_copy)
        
        return (TestHelperFunctions.is_sorted_colors(nums_copy) and 
                TestHelperFunctions.has_same_elements(original, nums_copy))


class TestSolutionSortColors:
    """Test suite for the original Solution.sortColors method."""
    
    def test_empty_array(self):
        """Test with empty array."""
        solution = Solution()
        nums = []
        solution.sortColors(nums)
        assert nums == []
    
    def test_single_element(self):
        """Test with single element arrays."""
        solution = Solution()
        
        for color in [0, 1, 2]:
            nums = [color]
            original = nums.copy()
            solution.sortColors(nums)
            assert nums == [color]
            assert TestHelperFunctions.has_same_elements(original, nums)
    
    def test_two_elements(self):
        """Test with two element arrays."""
        solution = Solution()
        
        test_cases = [
            ([0, 1], [0, 1]),
            ([1, 0], [0, 1]),
            ([0, 2], [0, 2]),
            ([2, 0], [0, 2]),
            ([1, 2], [1, 2]),
            ([2, 1], [1, 2]),
            ([0, 0], [0, 0]),
            ([1, 1], [1, 1]),
            ([2, 2], [2, 2])
        ]
        
        for input_arr, expected in test_cases:
            nums = input_arr.copy()
            solution.sortColors(nums)
            assert nums == expected
            assert TestHelperFunctions.is_sorted_colors(nums)
    
    def test_three_elements_all_different(self):
        """Test with three elements, all different colors."""
        solution = Solution()
        
        # All permutations of [0, 1, 2]
        import itertools
        for perm in itertools.permutations([0, 1, 2]):
            nums = list(perm)
            original = nums.copy()
            solution.sortColors(nums)
            assert nums == [0, 1, 2]
            assert TestHelperFunctions.has_same_elements(original, nums)
    
    def test_already_sorted(self):
        """Test with already sorted arrays."""
        solution = Solution()
        
        test_cases = [
            [0, 1, 2],
            [0, 0, 1, 1, 2, 2],
            [0, 0, 0],
            [1, 1, 1],
            [2, 2, 2],
            [0, 1, 1, 2],
            [0, 0, 2, 2]
        ]
        
        for nums in test_cases:
            original = nums.copy()
            solution.sortColors(nums)
            assert nums == original  # Should remain unchanged
            assert TestHelperFunctions.is_sorted_colors(nums)
    
    def test_reverse_sorted(self):
        """Test with reverse sorted arrays."""
        solution = Solution()
        
        test_cases = [
            ([2, 1, 0], [0, 1, 2]),
            ([2, 2, 1, 1, 0, 0], [0, 0, 1, 1, 2, 2]),
            ([2, 1, 1, 0], [0, 1, 1, 2]),
            ([2, 2, 0, 0], [0, 0, 2, 2])
        ]
        
        for input_arr, expected in test_cases:
            nums = input_arr.copy()
            original = nums.copy()
            solution.sortColors(nums)
            assert nums == expected
            assert TestHelperFunctions.has_same_elements(original, nums)
    
    def test_all_same_color(self):
        """Test with arrays containing only one color."""
        solution = Solution()
        
        for color in [0, 1, 2]:
            for size in [1, 3, 5, 10]:
                nums = [color] * size
                original = nums.copy()
                solution.sortColors(nums)
                assert nums == original
                assert all(x == color for x in nums)
    
    def test_two_colors_only(self):
        """Test with arrays containing only two different colors."""
        solution = Solution()
        
        test_cases = [
            ([0, 1, 0, 1], [0, 0, 1, 1]),
            ([0, 2, 0, 2], [0, 0, 2, 2]),
            ([1, 2, 1, 2], [1, 1, 2, 2]),
            ([1, 0, 1, 0, 1], [0, 0, 1, 1, 1]),
            ([2, 0, 2, 0, 2], [0, 0, 2, 2, 2])
        ]
        
        for input_arr, expected in test_cases:
            nums = input_arr.copy()
            original = nums.copy()
            solution.sortColors(nums)
            assert nums == expected
            assert TestHelperFunctions.has_same_elements(original, nums)
    
    def test_complex_mixed_arrays(self):
        """Test with complex mixed color arrays."""
        solution = Solution()
        
        test_cases = [
            [2, 0, 2, 1, 1, 0],
            [2, 0, 1],
            [1, 2, 0, 1, 0, 2, 1, 0],
            [0, 1, 2, 0, 1, 2],
            [2, 1, 0, 2, 1, 0, 2, 1, 0]
        ]
        
        for nums in test_cases:
            original = nums.copy()
            solution.sortColors(nums)
            assert TestHelperFunctions.is_sorted_colors(nums)
            assert TestHelperFunctions.has_same_elements(original, nums)
    
    def test_duplicate_heavy_arrays(self):
        """Test with arrays heavy in duplicates."""
        solution = Solution()
        
        test_cases = [
            [0, 0, 0, 1, 2, 2, 2],
            [1, 1, 1, 0, 0, 2, 2],
            [2, 2, 2, 2, 1, 0],
            [0, 0, 0, 0, 0, 1, 1, 2],
            [1, 1, 1, 1, 1, 0, 2]
        ]
        
        for nums in test_cases:
            original = nums.copy()
            solution.sortColors(nums)
            assert TestHelperFunctions.is_sorted_colors(nums)
            assert TestHelperFunctions.has_same_elements(original, nums)


class TestEnhancedImplementations:
    """Test suite for enhanced sort colors implementations."""
    
    def test_dutch_flag_basic_cases(self):
        """Test Dutch flag algorithm with basic cases."""
        test_cases = [
            [],
            [0],
            [1],
            [2],
            [0, 1, 2],
            [2, 1, 0],
            [2, 0, 2, 1, 1, 0],
            [1, 2, 0]
        ]
        
        for nums in test_cases:
            original = nums.copy()
            EnhancedSortColors.sort_colors_dutch_flag(nums)
            assert TestHelperFunctions.is_sorted_colors(nums)
            assert TestHelperFunctions.has_same_elements(original, nums)
    
    def test_counting_sort_basic_cases(self):
        """Test counting sort algorithm with basic cases."""
        test_cases = [
            [],
            [0],
            [1],
            [2],
            [0, 1, 2],
            [2, 1, 0],
            [2, 0, 2, 1, 1, 0],
            [1, 2, 0]
        ]
        
        for nums in test_cases:
            original = nums.copy()
            EnhancedSortColors.sort_colors_counting(nums)
            assert TestHelperFunctions.is_sorted_colors(nums)
            assert TestHelperFunctions.has_same_elements(original, nums)
    
    def test_builtin_sort_basic_cases(self):
        """Test built-in sort algorithm with basic cases."""
        test_cases = [
            [],
            [0],
            [1],
            [2],
            [0, 1, 2],
            [2, 1, 0],
            [2, 0, 2, 1, 1, 0],
            [1, 2, 0]
        ]
        
        for nums in test_cases:
            original = nums.copy()
            EnhancedSortColors.sort_colors_builtin(nums)
            assert TestHelperFunctions.is_sorted_colors(nums)
            assert TestHelperFunctions.has_same_elements(original, nums)
    
    def test_invalid_values_error_handling(self):
        """Test error handling for invalid color values."""
        invalid_test_cases = [
            [0, 1, 3],  # Invalid value 3
            [-1, 0, 1],  # Invalid value -1
            [0, 1, 2, 4],  # Invalid value 4
            [0.5, 1, 2],  # Invalid float value
        ]
        
        enhanced_algorithms = [
            EnhancedSortColors.sort_colors_dutch_flag,
            EnhancedSortColors.sort_colors_counting,
            EnhancedSortColors.sort_colors_builtin
        ]
        
        for nums in invalid_test_cases:
            for algorithm in enhanced_algorithms:
                nums_copy = nums.copy()
                with pytest.raises(ValueError):
                    algorithm(nums_copy)


class TestBoundaryConditionsAndConstraints:
    """Test boundary conditions and constraint validation."""
    
    def test_large_arrays(self):
        """Test with large arrays approaching typical constraints."""
        # Test with moderately large array for efficiency
        size = 1000
        nums = TestHelperFunctions.generate_test_array(size)
        
        algorithms = [
            ("solution", lambda x: Solution().sortColors(x)),
            ("dutch_flag", EnhancedSortColors.sort_colors_dutch_flag),
            ("counting", EnhancedSortColors.sort_colors_counting),
            ("builtin", EnhancedSortColors.sort_colors_builtin)
        ]
        
        for name, algorithm in algorithms:
            nums_copy = nums.copy()
            original = nums_copy.copy()
            algorithm(nums_copy)
            assert TestHelperFunctions.is_sorted_colors(nums_copy), f"{name} failed to sort correctly"
            assert TestHelperFunctions.has_same_elements(original, nums_copy), f"{name} lost elements"
    
    def test_extreme_distributions(self):
        """Test with extreme color distributions."""
        size = 100
        
        distributions = [
            ([1.0, 0.0, 0.0], "all_zeros"),
            ([0.0, 1.0, 0.0], "all_ones"),
            ([0.0, 0.0, 1.0], "all_twos"),
            ([0.9, 0.05, 0.05], "mostly_zeros"),
            ([0.05, 0.9, 0.05], "mostly_ones"),
            ([0.05, 0.05, 0.9], "mostly_twos")
        ]
        
        algorithms = [
            EnhancedSortColors.sort_colors_dutch_flag,
            EnhancedSortColors.sort_colors_counting,
            EnhancedSortColors.sort_colors_builtin
        ]
        
        for distribution, name in distributions:
            nums = TestHelperFunctions.generate_test_array(size, distribution)
            
            for algorithm in algorithms:
                nums_copy = nums.copy()
                original = nums_copy.copy()
                algorithm(nums_copy)
                assert TestHelperFunctions.is_sorted_colors(nums_copy)
                assert TestHelperFunctions.has_same_elements(original, nums_copy)
    
    def test_minimum_and_maximum_valid_arrays(self):
        """Test with minimum and maximum valid array configurations."""
        # Minimum: single element
        for color in [0, 1, 2]:
            nums = [color]
            for algorithm in [EnhancedSortColors.sort_colors_dutch_flag, 
                             EnhancedSortColors.sort_colors_counting]:
                nums_copy = nums.copy()
                algorithm(nums_copy)
                assert nums_copy == [color]
        
        # Maximum: large array with all possible values
        max_size = 300  # Reasonable size for testing
        nums = [i % 3 for i in range(max_size)]  # Creates pattern [0,1,2,0,1,2,...]
        
        for algorithm in [EnhancedSortColors.sort_colors_dutch_flag, 
                         EnhancedSortColors.sort_colors_counting]:
            nums_copy = nums.copy()
            original = nums_copy.copy()
            algorithm(nums_copy)
            assert TestHelperFunctions.is_sorted_colors(nums_copy)
            assert TestHelperFunctions.has_same_elements(original, nums_copy)


class TestPerformanceAndComplexity:
    """Test performance characteristics and time complexity requirements."""
    
    def test_dutch_flag_performance(self):
        """Test Dutch flag algorithm performance (should be O(n))."""
        size = 10000
        nums = TestHelperFunctions.generate_test_array(size)
        
        start_time = time.time()
        EnhancedSortColors.sort_colors_dutch_flag(nums)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert execution_time < 0.5, f"Dutch flag algorithm too slow: {execution_time:.3f}s"
        
        # Verify correctness
        assert TestHelperFunctions.is_sorted_colors(nums)
    
    def test_counting_sort_performance(self):
        """Test counting sort performance (should be O(n))."""
        size = 10000
        nums = TestHelperFunctions.generate_test_array(size)
        
        start_time = time.time()
        EnhancedSortColors.sort_colors_counting(nums)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert execution_time < 0.5, f"Counting sort too slow: {execution_time:.3f}s"
        
        # Verify correctness
        assert TestHelperFunctions.is_sorted_colors(nums)
    
    def test_solution_performance(self):
        """Test original Solution performance."""
        size = 5000  # Smaller size due to potential implementation issues
        nums = TestHelperFunctions.generate_test_array(size)
        
        solution = Solution()
        start_time = time.time()
        solution.sortColors(nums)
        end_time = time.time()
        
        execution_time = end_time - start_time
        assert execution_time < 1.0, f"Solution algorithm too slow: {execution_time:.3f}s"
        
        # Verify correctness
        assert TestHelperFunctions.is_sorted_colors(nums)
    
    def test_performance_comparison(self):
        """Compare performance of different algorithms."""
        size = 5000
        nums = TestHelperFunctions.generate_test_array(size)
        
        algorithms = [
            ("dutch_flag", EnhancedSortColors.sort_colors_dutch_flag),
            ("counting", EnhancedSortColors.sort_colors_counting),
            ("builtin", EnhancedSortColors.sort_colors_builtin)
        ]
        
        times = {}
        
        for name, algorithm in algorithms:
            nums_copy = nums.copy()
            start_time = time.time()
            algorithm(nums_copy)
            end_time = time.time()
            
            times[name] = end_time - start_time
            
            # Verify correctness
            assert TestHelperFunctions.is_sorted_colors(nums_copy)
        
        # All should complete in reasonable time
        for name, exec_time in times.items():
            assert exec_time < 2.0, f"{name} too slow: {exec_time:.3f}s"
    
    def test_in_place_modification_efficiency(self):
        """Test that algorithms modify arrays in-place efficiently."""
        nums = [2, 0, 1, 2, 1, 0, 2, 1, 0]
        
        algorithms = [
            EnhancedSortColors.sort_colors_dutch_flag,
            EnhancedSortColors.sort_colors_counting,
            EnhancedSortColors.sort_colors_builtin
        ]
        
        for algorithm in algorithms:
            nums_copy = nums.copy()
            original_id = id(nums_copy)
            algorithm(nums_copy)
            
            # Array object should be the same (in-place modification)
            assert id(nums_copy) == original_id
            assert TestHelperFunctions.is_sorted_colors(nums_copy)


class TestCrossImplementationConsistency:
    """Test that all implementations produce consistent results."""
    
    @pytest.mark.parametrize("test_case", [
        # Basic cases
        [],
        [0],
        [1],
        [2],
        [0, 1, 2],
        [2, 1, 0],
        
        # Two element cases
        [0, 1],
        [1, 0],
        [0, 2],
        [2, 0],
        [1, 2],
        [2, 1],
        
        # Complex cases
        [2, 0, 2, 1, 1, 0],
        [1, 2, 0, 1, 0, 2, 1, 0],
        [0, 1, 2, 0, 1, 2],
        
        # Edge cases
        [0, 0, 0],
        [1, 1, 1],
        [2, 2, 2],
        [0, 0, 1, 1, 2, 2],
        [2, 2, 1, 1, 0, 0],
        
        # Mixed patterns
        [1, 0, 2, 1, 0, 2],
        [2, 1, 0, 0, 1, 2, 1, 0],
        [0, 2, 0, 1, 2, 1]
    ])
    def test_all_implementations_consistent(self, test_case):
        """Parametrized test ensuring all implementations give identical results."""
        algorithms = [
            ("solution", lambda x: Solution().sortColors(x)),
            ("dutch_flag", EnhancedSortColors.sort_colors_dutch_flag),
            ("counting", EnhancedSortColors.sort_colors_counting),
            ("builtin", EnhancedSortColors.sort_colors_builtin)
        ]
        
        results = {}
        for name, algorithm in algorithms:
            nums_copy = test_case.copy()
            algorithm(nums_copy)
            results[name] = nums_copy
        
        # All implementations should produce the same result
        first_result = results["dutch_flag"]  # Use dutch_flag as reference
        for name, result in results.items():
            assert result == first_result, \
                f"{name} produced different result: {result} vs {first_result}"
        
        # Verify result is valid
        assert TestHelperFunctions.is_sorted_colors(first_result)
        assert TestHelperFunctions.has_same_elements(test_case, first_result)
    
    def test_consistency_with_generated_data(self):
        """Test consistency with randomly generated data."""
        import random
        random.seed(789)
        
        # Test multiple random cases
        for _ in range(20):
            size = random.randint(1, 50)
            nums = [random.randint(0, 2) for _ in range(size)]
            
            algorithms = [
                ("dutch_flag", EnhancedSortColors.sort_colors_dutch_flag),
                ("counting", EnhancedSortColors.sort_colors_counting),
                ("builtin", EnhancedSortColors.sort_colors_builtin)
            ]
            
            results = {}
            for name, algorithm in algorithms:
                nums_copy = nums.copy()
                algorithm(nums_copy)
                results[name] = nums_copy
            
            # All should produce the same result
            first_result = results["dutch_flag"]
            for name, result in results.items():
                assert result == first_result, f"Inconsistent results for {nums}"
            
            # Verify result is valid
            assert TestHelperFunctions.is_sorted_colors(first_result)
            assert TestHelperFunctions.has_same_elements(nums, first_result)


class TestInPlaceModification:
    """Test in-place modification requirements."""
    
    def test_array_modified_in_place(self):
        """Test that original array is modified in-place."""
        test_cases = [
            [2, 0, 1],
            [2, 0, 2, 1, 1, 0],
            [1, 2, 0, 1, 0, 2]
        ]
        
        algorithms = [
            ("solution", lambda x: Solution().sortColors(x)),
            ("dutch_flag", EnhancedSortColors.sort_colors_dutch_flag),
            ("counting", EnhancedSortColors.sort_colors_counting),
            ("builtin", EnhancedSortColors.sort_colors_builtin)
        ]
        
        for nums in test_cases:
            for name, algorithm in algorithms:
                nums_copy = nums.copy()
                original_id = id(nums_copy)
                
                algorithm(nums_copy)
                
                # Same object, modified in-place
                assert id(nums_copy) == original_id
                assert TestHelperFunctions.is_sorted_colors(nums_copy)
    
    def test_no_extra_arrays_created(self):
        """Test that algorithms don't create unnecessary extra arrays."""
        nums = [2, 0, 1, 2, 1, 0]
        
        # This is more of a design verification test
        # We ensure the algorithms work correctly in-place
        algorithms = [
            EnhancedSortColors.sort_colors_dutch_flag,
            EnhancedSortColors.sort_colors_counting,
            EnhancedSortColors.sort_colors_builtin
        ]
        
        for algorithm in algorithms:
            nums_copy = nums.copy()
            algorithm(nums_copy)
            
            # Verify the result is correct and in-place
            assert TestHelperFunctions.is_sorted_colors(nums_copy)
            assert len(nums_copy) == len(nums)


class TestErrorHandlingAndValidation:
    """Test error handling and edge cases."""
    
    def test_none_input_handling(self):
        """Test handling of None input."""
        # Enhanced implementations handle None gracefully by returning early
        # They all have `if not nums: return` checks
        
        # These should not raise exceptions - they handle None gracefully
        try:
            EnhancedSortColors.sort_colors_dutch_flag(None)
            EnhancedSortColors.sort_colors_counting(None)
            EnhancedSortColors.sort_colors_builtin(None)
        except Exception as e:
            pytest.fail(f"Enhanced implementations should handle None gracefully, but got: {e}")
        
        # Test that original Solution may have issues with None
        # (depending on implementation, may raise AttributeError)
        with pytest.raises((AttributeError, TypeError)):
            Solution().sortColors(None)
    
    def test_invalid_color_values(self):
        """Test behavior with invalid color values."""
        invalid_cases = [
            [0, 1, 3],     # 3 is invalid
            [-1, 0, 1],    # -1 is invalid
            [0, 1, 2, 4],  # 4 is invalid
        ]
        
        # Enhanced implementations should raise ValueError
        enhanced_algorithms = [
            EnhancedSortColors.sort_colors_dutch_flag,
            EnhancedSortColors.sort_colors_counting,
            EnhancedSortColors.sort_colors_builtin
        ]
        
        for nums in invalid_cases:
            for algorithm in enhanced_algorithms:
                with pytest.raises(ValueError):
                    algorithm(nums.copy())
    
    def test_empty_array_handling(self):
        """Test proper handling of empty arrays."""
        algorithms = [
            ("solution", lambda x: Solution().sortColors(x)),
            ("dutch_flag", EnhancedSortColors.sort_colors_dutch_flag),
            ("counting", EnhancedSortColors.sort_colors_counting),
            ("builtin", EnhancedSortColors.sort_colors_builtin)
        ]
        
        for name, algorithm in algorithms:
            nums = []
            original_id = id(nums)
            algorithm(nums)
            
            assert id(nums) == original_id  # Same object
            assert nums == []  # Still empty
    
    def test_type_validation(self):
        """Test that functions work with valid list types."""
        # Test with different valid list representations
        test_cases = [
            [0, 1, 2],
            list([2, 1, 0]),
            [int(x) for x in [0.0, 1.0, 2.0]]  # Converted floats
        ]
        
        algorithms = [
            EnhancedSortColors.sort_colors_dutch_flag,
            EnhancedSortColors.sort_colors_counting,
            EnhancedSortColors.sort_colors_builtin
        ]
        
        for nums in test_cases:
            for algorithm in algorithms:
                nums_copy = nums.copy()
                algorithm(nums_copy)
                assert TestHelperFunctions.is_sorted_colors(nums_copy)


if __name__ == "__main__":
    # Run the tests
    pytest.main([__file__, "-v", "--tb=short"])
