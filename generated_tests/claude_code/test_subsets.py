import pytest
import time
from unittest.mock import patch
from leetcode_problems.subsets import Solution


class TestSubsetsBasicFunctionality:
    def setup_method(self):
        self.solution = Solution()

    def test_empty_list(self):
        result = self.solution.subsets([])
        assert result == [[]]

    def test_single_element(self):
        result = self.solution.subsets([1])
        expected = [[], [1]]
        assert len(result) == len(expected)
        assert all(subset in expected for subset in result)
        assert all(subset in result for subset in expected)

    def test_two_elements(self):
        result = self.solution.subsets([1, 2])
        expected = [[], [1], [2], [1, 2]]
        assert len(result) == len(expected)
        assert all(subset in expected for subset in result)
        assert all(subset in result for subset in expected)

    def test_three_elements(self):
        result = self.solution.subsets([1, 2, 3])
        expected = [[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]]
        assert len(result) == len(expected)
        assert all(subset in expected for subset in result)
        assert all(subset in result for subset in expected)

    def test_correct_subset_count(self):
        for n in range(1, 6):
            nums = list(range(n))
            result = self.solution.subsets(nums)
            assert len(result) == 2**n, f"For {n} elements, expected {2**n} subsets, got {len(result)}"


class TestSubsetsEdgeCasesAndBoundaries:
    def setup_method(self):
        self.solution = Solution()

    def test_negative_numbers(self):
        result = self.solution.subsets([-1, -2])
        expected = [[], [-1], [-2], [-1, -2]]
        assert len(result) == len(expected)
        assert all(subset in expected for subset in result)

    def test_zero_included(self):
        result = self.solution.subsets([0, 1])
        expected = [[], [0], [1], [0, 1]]
        assert len(result) == len(expected)
        assert all(subset in expected for subset in result)

    def test_duplicate_numbers(self):
        result = self.solution.subsets([1, 1])
        expected = [[], [1], [1], [1, 1]]
        assert len(result) == len(expected)
        for subset in expected:
            assert subset in result

    def test_large_numbers(self):
        large_nums = [1000, 2000, 3000]
        result = self.solution.subsets(large_nums)
        assert len(result) == 8
        assert [] in result
        assert [1000, 2000, 3000] in result

    def test_reverse_sorted_order(self):
        result = self.solution.subsets([3, 2, 1])
        assert len(result) == 8
        assert [] in result
        assert [3, 2, 1] in result

    def test_maximum_constraint_boundary(self):
        nums = list(range(10))  # Maximum typical constraint
        result = self.solution.subsets(nums)
        assert len(result) == 2**10
        assert [] in result
        assert nums in result


class TestSubsetsOrderAndStructure:
    def setup_method(self):
        self.solution = Solution()

    def test_empty_subset_always_first(self):
        for test_case in [[], [1], [1, 2], [1, 2, 3]]:
            result = self.solution.subsets(test_case)
            assert result[0] == [], f"Empty subset should be first for input {test_case}"

    def test_subset_order_preservation(self):
        result = self.solution.subsets([1, 2, 3])
        for subset in result:
            if len(subset) > 1:
                original_order = [1, 2, 3]
                subset_indices = []
                for elem in subset:
                    subset_indices.append(original_order.index(elem))
                assert subset_indices == sorted(subset_indices), f"Order not preserved in subset {subset}"

    def test_all_subsets_are_lists(self):
        result = self.solution.subsets([1, 2, 3])
        for subset in result:
            assert isinstance(subset, list), f"Subset {subset} is not a list"

    def test_result_is_list_of_lists(self):
        result = self.solution.subsets([1, 2])
        assert isinstance(result, list), "Result should be a list"
        assert all(isinstance(subset, list) for subset in result), "All elements should be lists"


class TestSubsetsPerformanceAndScalability:
    def setup_method(self):
        self.solution = Solution()

    def test_time_complexity_exponential(self):
        times = []
        for n in range(1, 8):
            nums = list(range(n))
            start_time = time.time()
            result = self.solution.subsets(nums)
            end_time = time.time()
            times.append(end_time - start_time)
            assert len(result) == 2**n

        for i in range(1, len(times)):
            ratio = times[i] / times[i-1] if times[i-1] > 0 else float('inf')
            assert ratio < 10, f"Time complexity growth too steep: {ratio}x between n={i} and n={i+1}"

    def test_space_complexity_exponential(self):
        for n in range(1, 8):
            nums = list(range(n))
            result = self.solution.subsets(nums)
            total_elements = sum(len(subset) for subset in result)
            expected_elements = n * (2**(n-1))
            assert total_elements == expected_elements, f"Expected {expected_elements} total elements, got {total_elements}"

    def test_memory_usage_reasonable(self):
        nums = list(range(8))
        result = self.solution.subsets(nums)
        
        total_memory_items = len(result) + sum(len(subset) for subset in result)
        assert total_memory_items < 10000, f"Memory usage too high: {total_memory_items} items"

    def test_large_input_handling(self):
        nums = list(range(12))
        result = self.solution.subsets(nums)
        assert len(result) == 4096
        assert [] in result
        assert nums in result


class TestSubsetsAlgorithmCorrectness:
    def setup_method(self):
        self.solution = Solution()

    def test_subset_uniqueness_with_distinct_elements(self):
        result = self.solution.subsets([1, 2, 3, 4])
        unique_subsets = set(tuple(sorted(subset)) for subset in result)
        assert len(unique_subsets) == len(result), "All subsets should be unique for distinct elements"

    def test_power_set_mathematical_correctness(self):
        nums = [1, 2, 3]
        result = self.solution.subsets(nums)
        
        for size in range(len(nums) + 1):
            subsets_of_size = [s for s in result if len(s) == size]
            from math import comb
            expected_count = comb(len(nums), size)
            assert len(subsets_of_size) == expected_count, f"Expected {expected_count} subsets of size {size}, got {len(subsets_of_size)}"

    def test_all_elements_appear_correctly(self):
        nums = [1, 2, 3]
        result = self.solution.subsets(nums)
        
        for num in nums:
            subsets_with_num = [s for s in result if num in s]
            assert len(subsets_with_num) == 2**(len(nums)-1), f"Element {num} should appear in exactly half the subsets"

    def test_subset_containment_property(self):
        nums = [1, 2, 3]
        result = self.solution.subsets(nums)
        
        for subset in result:
            for element in subset:
                assert element in nums, f"Element {element} in subset {subset} not in original array"


class TestSubsetsErrorHandlingAndValidation:
    def setup_method(self):
        self.solution = Solution()

    def test_none_input_handling(self):
        with pytest.raises((TypeError, AttributeError)):
            self.solution.subsets(None)

    def test_non_list_input_handling(self):
        # Strings are iterable, so they work with the algorithm
        result = self.solution.subsets("ab")
        assert len(result) == 4
        assert [] in result
        assert ['a', 'b'] in result
        
        # Test with completely invalid input
        with pytest.raises(TypeError):
            self.solution.subsets(123)

    def test_non_integer_elements(self):
        result = self.solution.subsets([1.5, 2.5])
        assert len(result) == 4
        assert [] in result
        assert [1.5, 2.5] in result

    def test_string_elements(self):
        result = self.solution.subsets(['a', 'b'])
        expected = [[], ['a'], ['b'], ['a', 'b']]
        assert len(result) == len(expected)
        assert all(subset in expected for subset in result)

    def test_mixed_type_elements(self):
        result = self.solution.subsets([1, 'a', 2.5])
        assert len(result) == 8
        assert [] in result
        assert [1, 'a', 2.5] in result


class TestSubsetsRobustnessAndStability:
    def setup_method(self):
        self.solution = Solution()

    def test_multiple_calls_consistency(self):
        nums = [1, 2, 3]
        result1 = self.solution.subsets(nums)
        result2 = self.solution.subsets(nums)
        
        assert len(result1) == len(result2)
        assert all(subset in result2 for subset in result1)
        assert all(subset in result1 for subset in result2)

    def test_input_modification_safety(self):
        nums = [1, 2, 3]
        original_nums = nums.copy()
        result = self.solution.subsets(nums)
        
        assert nums == original_nums, "Original input should not be modified"
        
        nums.append(4)
        result2 = self.solution.subsets([1, 2, 3])
        assert len(result) == len(result2), "Previous result should not be affected by input changes"

    def test_result_modification_safety(self):
        nums = [1, 2]
        result = self.solution.subsets(nums)
        original_result_len = len(result)
        
        result.append([99])
        
        new_result = self.solution.subsets([1, 2])
        assert len(new_result) == original_result_len, "New results should not be affected by previous result modifications"

    def test_subset_modification_safety(self):
        nums = [1, 2]
        result = self.solution.subsets(nums)
        
        for subset in result:
            if subset:
                original_subset = subset.copy()
                subset.append(99)
                
                new_result = self.solution.subsets([1, 2])
                for new_subset in new_result:
                    if new_subset == original_subset:
                        assert 99 not in new_subset, "Subset modifications should not affect new results"


class TestSubsetsSpecialPatterns:
    def setup_method(self):
        self.solution = Solution()

    def test_sequential_numbers(self):
        result = self.solution.subsets([1, 2, 3, 4, 5])
        assert len(result) == 32
        assert [] in result
        assert [1, 2, 3, 4, 5] in result

    def test_fibonacci_sequence(self):
        fib = [1, 1, 2, 3, 5]
        result = self.solution.subsets(fib)
        assert len(result) == 32
        assert [1, 2, 3] in result
        assert [2, 3, 5] in result

    def test_powers_of_two(self):
        powers = [1, 2, 4, 8]
        result = self.solution.subsets(powers)
        assert len(result) == 16
        assert [1, 8] in result
        assert [2, 4] in result

    def test_all_same_elements(self):
        result = self.solution.subsets([5, 5, 5])
        assert len(result) == 8
        assert [5, 5, 5] in result
        expected_subsets = [[], [5], [5], [5, 5], [5], [5, 5], [5, 5], [5, 5, 5]]
        assert len(result) == len(expected_subsets)


class TestSubsetsIntegrationAndRegression:
    def setup_method(self):
        self.solution = Solution()

    def test_leetcode_example_1(self):
        result = self.solution.subsets([1, 2, 3])
        expected = [[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]]
        assert len(result) == len(expected)
        assert all(subset in expected for subset in result)

    def test_leetcode_example_2(self):
        result = self.solution.subsets([0])
        expected = [[], [0]]
        assert len(result) == len(expected)
        assert all(subset in expected for subset in result)

    def test_algorithm_step_by_step_verification(self):
        nums = [1, 2]
        solution = Solution()
        
        # Manually trace the algorithm
        result = [[]]  # Start with empty subset
        
        # Add 1
        for j in range(len(result)):
            result.append(result[j] + [1])
        # result should be [[], [1]]
        
        # Add 2
        temp_len = len(result)
        for j in range(temp_len):
            result.append(result[j] + [2])
        # result should be [[], [1], [2], [1, 2]]
        
        actual_result = solution.subsets(nums)
        assert len(actual_result) == len(result)
        assert all(subset in result for subset in actual_result)

    def test_boundary_constraint_values(self):
        # Test with constraint boundaries if known
        # Assuming nums.length can be up to 10 and -10 <= nums[i] <= 10
        
        # Maximum length
        max_nums = list(range(10))
        result = self.solution.subsets(max_nums)
        assert len(result) == 1024  # 2^10
        
        # Minimum and maximum values
        extreme_nums = [-10, 10]
        result = self.solution.subsets(extreme_nums)
        expected = [[], [-10], [10], [-10, 10]]
        assert len(result) == len(expected)
        assert all(subset in expected for subset in result)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])